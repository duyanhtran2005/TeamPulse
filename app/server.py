import argparse
import base64
import binascii
import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import time
from contextlib import closing
from dataclasses import replace
from datetime import date, datetime, timedelta, timezone
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit
from coordinator import Coordination
from document_input import (DOCUMENT_TYPES, MAX_DOCUMENT_BYTES, MAX_DOCUMENT_UPLOAD,
                            DocumentError, document_text)

from integrations import (AI_TYPES, EMAIL, MAX_AI_CHARS, MAX_AI_FILES, Mail,
                          ServiceError, Suggestion, ai_configured, blue_configured,
                          default_model, load_env, mail_configured, models, openrouter_configured)
from project_input import (PROJECT_CONTEXT_BYTES, PROJECT_MAX_CANDIDATES, PROJECT_MAX_DOCS,
                           PROJECT_MAX_FILE, PROJECT_MAX_UPLOAD, contains_credential,
                           path_exclusion, priority, project_path, project_policy)

ROOT = Path(__file__).resolve().parent
SESSION = "teampulse_merged"
SESSION_AGE = 7 * 24 * 60 * 60
MAX_ATTACHMENT = 5 * 1024 * 1024
AVATAR_RE = re.compile(r"^data:image/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$")
STATUSES = ("todo", "in_progress", "in_review", "changes_requested", "blocked", "confirmed", "cancelled")
EDITABLE_STATUSES = ("todo", "in_progress", "changes_requested", "blocked")
STATIC = {
    "/": ("index.html", "text/html"),
    "/app.js": ("app.js", "text/javascript"),
    "/styles.css": ("styles.css", "text/css"),
    "/assets/teampulse-mark-v2.svg": ("assets/teampulse-mark-v2.svg", "image/svg+xml"),
    "/assets/teampulse-mark-cutout-v3.png": ("assets/teampulse-mark-cutout-v3.png", "image/png"),
    "/assets/teampulse-logo-v2.svg": ("assets/teampulse-logo-v2.svg", "image/svg+xml"),
    "/assets/teampulse-logo-v2-light.svg": ("assets/teampulse-logo-v2-light.svg", "image/svg+xml"),
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, username TEXT UNIQUE NOT NULL,
    salt TEXT NOT NULL, password TEXT NOT NULL,
    email TEXT NOT NULL DEFAULT '', email_verified INTEGER NOT NULL DEFAULT 0,
    avatar TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS sessions (
    token TEXT PRIMARY KEY, user_id INTEGER REFERENCES users(id), expires INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS teams (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, creator_id INTEGER REFERENCES users(id),
    invite TEXT UNIQUE NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    due TEXT NOT NULL DEFAULT '', upload_revision INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS members (
    team_id INTEGER REFERENCES teams(id), user_id INTEGER REFERENCES users(id),
    role TEXT NOT NULL CHECK(role IN ('lead', 'member')), PRIMARY KEY(team_id, user_id)
);
CREATE UNIQUE INDEX IF NOT EXISTS one_lead ON members(team_id) WHERE role = 'lead';
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY, team_id INTEGER REFERENCES teams(id), title TEXT NOT NULL,
    assignee INTEGER REFERENCES users(id),
    reviewer INTEGER REFERENCES users(id),
    status TEXT NOT NULL DEFAULT 'todo' CHECK(status IN (
        'todo', 'in_progress', 'in_review', 'changes_requested', 'blocked', 'confirmed', 'cancelled'
    )),
    description TEXT NOT NULL DEFAULT '',
    scope TEXT NOT NULL DEFAULT '',
    due TEXT NOT NULL DEFAULT '',
    weight INTEGER NOT NULL DEFAULT 1,
    completed_at TEXT,
    source TEXT NOT NULL DEFAULT '',
    depends_on INTEGER REFERENCES tasks(id),
    parent_id INTEGER REFERENCES tasks(id),
    source_document_id INTEGER REFERENCES source_documents(id),
    step_order INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS evidence (
    id INTEGER PRIMARY KEY, team_id INTEGER NOT NULL REFERENCES teams(id),
    user_id INTEGER NOT NULL REFERENCES users(id), task_id INTEGER REFERENCES tasks(id),
    event_id INTEGER REFERENCES task_events(id),
    title TEXT NOT NULL, url TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS task_events (
    id INTEGER PRIMARY KEY, task_id INTEGER NOT NULL REFERENCES tasks(id),
    user_id INTEGER NOT NULL REFERENCES users(id), action TEXT NOT NULL,
    note TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY, team_id INTEGER NOT NULL REFERENCES teams(id),
    version INTEGER NOT NULL, snapshot TEXT NOT NULL,
    invalidated INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, UNIQUE(team_id, version)
);
CREATE TABLE IF NOT EXISTS report_votes (
    report_id INTEGER NOT NULL REFERENCES reports(id), user_id INTEGER NOT NULL REFERENCES users(id),
    decision TEXT NOT NULL CHECK(decision IN ('confirm','object')), note TEXT NOT NULL,
    PRIMARY KEY(report_id,user_id)
);
CREATE TABLE IF NOT EXISTS attachments (
    id INTEGER PRIMARY KEY, evidence_id INTEGER NOT NULL REFERENCES evidence(id),
    filename TEXT NOT NULL, body BLOB NOT NULL
);
CREATE INDEX IF NOT EXISTS evidence_attachments ON attachments(evidence_id,id);
CREATE TABLE IF NOT EXISTS saved_drafts (
    user_id INTEGER NOT NULL REFERENCES users(id), scope_id INTEGER NOT NULL,
    draft_key TEXT NOT NULL, payload TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY(user_id,scope_id,draft_key)
);
CREATE TABLE IF NOT EXISTS ai_history (
    id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id),
    scope_id INTEGER NOT NULL, kind TEXT NOT NULL, result TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS source_documents (
    id INTEGER PRIMARY KEY, team_id INTEGER REFERENCES teams(id),
    user_id INTEGER NOT NULL REFERENCES users(id), path TEXT NOT NULL,
    body BLOB NOT NULL, text TEXT NOT NULL, content_hash TEXT NOT NULL,
    active INTEGER NOT NULL DEFAULT 1, archived INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS email_codes (
    user_id INTEGER PRIMARY KEY REFERENCES users(id), email TEXT NOT NULL,
    code_hash TEXT NOT NULL, issued INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS cooldowns (
    user_id INTEGER REFERENCES users(id), action TEXT NOT NULL,
    scope INTEGER NOT NULL, sent INTEGER NOT NULL, PRIMARY KEY(user_id,action,scope)
);
CREATE TABLE IF NOT EXISTS notifications (
    id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id),
    team_id INTEGER NOT NULL REFERENCES teams(id), message TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, read_at TEXT
);
CREATE INDEX IF NOT EXISTS notifications_by_user ON notifications(user_id, id);
CREATE TABLE IF NOT EXISTS handovers (
    id INTEGER PRIMARY KEY, team_id INTEGER NOT NULL REFERENCES teams(id),
    user_id INTEGER NOT NULL REFERENCES users(id), name TEXT NOT NULL,
    reason TEXT NOT NULL, checkpoint TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


class Problem(Exception):
    def __init__(self, status, message):
        self.status = status
        self.message = message


def require(condition, message, status=400):
    if not condition:
        raise Problem(status, message)


def field(data, key, limit, minimum=1):
    value = data.get(key)
    require(isinstance(value, str) and minimum <= len(value.strip()) <= limit,
            f"Kiểm tra lại trường {key} ({minimum}–{limit} ký tự).")
    return value.strip()


def password_hash(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 300_000).hex()


def token_key(token):
    return hashlib.sha256(token.encode()).hexdigest()


def one(db, sql, *args):
    return db.execute(sql, args).fetchone()


def rows(db, sql, *args):
    return [dict(row) for row in db.execute(sql, args)]


def notify(db, tid, user_id, message):
    if user_id:
        db.execute("INSERT INTO notifications(user_id,team_id,message) VALUES(?,?,?)",
                   (user_id, tid, message))


def optional(data, key, limit):
    value = data.get(key, "")
    if value is None:
        value = ""
    require(isinstance(value, str) and len(value.strip()) <= limit, f"{key} tối đa {limit} ký tự.")
    return value.strip()


def iso_date(data, key):
    due = optional(data, key, 10)
    if due:
        try:
            require(date.fromisoformat(due).isoformat() == due, "Ngày không hợp lệ.")
        except ValueError:
            raise Problem(400, "Ngày không hợp lệ.") from None
    return due


def web_link(data, key):
    url = optional(data, key, 1000)
    if url:
        parsed = urlsplit(url)
        require(parsed.scheme in ("http", "https") and parsed.hostname,
                "Link phải bắt đầu bằng http:// hoặc https://.")
    return url


def upload(data, max_bytes):
    require(isinstance(data, dict), "File tải lên không hợp lệ.")
    name = field(data, "name", 180)
    require(not any(ord(ch) < 32 or ch in "/\\" for ch in name), "Tên file không hợp lệ.")
    encoded = data.get("body")
    require(isinstance(encoded, str) and len(encoded) <= ((max_bytes + 2) // 3) * 4,
            "File vượt dung lượng cho phép.", 413)
    try:
        body = base64.b64decode(encoded, validate=True)
    except (ValueError, binascii.Error):
        raise Problem(400, "Không đọc được file tải lên.") from None
    require(0 < len(body) <= max_bytes, "File rỗng hoặc vượt dung lượng cho phép.", 413)
    return name, body


def add_attachment(db, evidence_id, data):
    filename, body = upload(data, MAX_ATTACHMENT)
    db.execute("INSERT INTO attachments(evidence_id,filename,body) VALUES(?,?,?)",
               (evidence_id, filename, body))


def email_address(data, key="Email"):
    email = field(data, key, 254).casefold()
    require(EMAIL.fullmatch(email), "Địa chỉ email không hợp lệ.")
    return email


def cooldown(db, uid, action, scope, seconds):
    now = int(time.time())
    last = one(db, "SELECT sent FROM cooldowns WHERE user_id=? AND action=? AND scope=?", uid, action, scope)
    require(not last or last["sent"] + seconds <= now, "Bạn vừa thực hiện thao tác này. Hãy chờ rồi thử lại.", 429)
    db.execute("""INSERT INTO cooldowns VALUES(?,?,?,?) ON CONFLICT(user_id,action,scope)
                  DO UPDATE SET sent=excluded.sent""", (uid, action, scope, now))


def team_lead_id(db, tid):
    row = one(db, "SELECT user_id FROM members WHERE team_id=? AND role='lead'", tid)
    return row["user_id"] if row else None


def team_member_count(db, tid):
    return one(db, "SELECT COUNT(*) AS n FROM members WHERE team_id=?", tid)["n"]


def effective_reviewer(db, tid, task):
    rev = task["reviewer"]
    if rev and one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", tid, rev):
        return rev
    return team_lead_id(db, tid)


def validate_reviewer(db, tid, assignee, reviewer):
    if reviewer is not None:
        require(type(reviewer) is int and one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", tid, reviewer),
                "Người duyệt phải là thành viên trong nhóm.")
    if assignee is not None and reviewer is not None and assignee == reviewer and team_member_count(db, tid) > 1:
        raise Problem(400, "Người duyệt cần khác người phụ trách trong nhóm nhiều thành viên.")


def suggestion(data):
    model = optional(data, "model", 180) or default_model()
    require(all(ch.isascii() and (ch.isalnum() or ch in "-._/:") for ch in model),
            "ID model không hợp lệ.")
    note = optional(data, "note", 4000)
    files = data.get("files") or []
    if data.get("project") is True:
        return project_suggestion(model, files, note=note)
    if not files and note:
        require(len(note) >= 10, "Ghi chú cần tối thiểu 10 ký tự khi không đính kèm file.")
        return Suggestion(model, [{"filename": "Ghi chú người dùng", "text": note}], note=note)
    require(isinstance(files, list) and 1 <= len(files) <= MAX_AI_FILES,
            f"Chọn từ 1 đến {MAX_AI_FILES} file hoặc nhập ghi chú đề bài.")
    docs, size, uploaded = [], 0, 0
    for item in files:
        name, body = upload(item, MAX_DOCUMENT_BYTES)
        extension = Path(name).suffix.lower()
        require(extension in AI_TYPES, "Chọn TXT, Markdown, CSV, PDF hoặc Word (.docx). Tệp .doc cần lưu thành .docx.")
        require(extension in DOCUMENT_TYPES or len(body) <= 64 * 1024, "File văn bản tối đa 64 KiB.", 413)
        uploaded += len(body)
        require(uploaded <= MAX_DOCUMENT_UPLOAD, "Tổng dung lượng file tối đa 8 MiB.", 413)
        try:
            content = document_text(name, body, MAX_AI_CHARS)
        except DocumentError as error:
            raise Problem(error.status, str(error)) from None
        size += len(content)
        require(size <= MAX_AI_CHARS, f"Tổng nội dung tối đa {MAX_AI_CHARS:,} ký tự.", 413)
        docs.append({"filename": name, "text": content})
    return Suggestion(model, docs, note=note)


def project_suggestion(model, files, note="", store_all=False):
    require(isinstance(files, list) and 1 <= len(files) <= PROJECT_MAX_CANDIDATES,
            f"Mỗi lượt nhận tối đa {PROJECT_MAX_CANDIDATES} file đã lọc.")
    skipped = {"ignored": 0, "sensitive_name": 0, "secret_content": 0,
               "unsupported": 0, "unreadable": 0, "budget": 0}
    documents, candidates, used, uploaded, truncated = [], [], 0, 0, 0
    configured = [os.getenv(key, "") for key in ("BLUE_LLM_KEY", "OPENROUTER_API_KEY", "SMTP_PASSWORD", "GITHUB_TOKEN")]
    seen = set()
    for item in files:
        try:
            path = project_path(item.get("path")) if isinstance(item, dict) else project_path(None)
        except ValueError:
            skipped["unreadable"] += 1
            continue
        if path in seen:
            skipped["ignored"] += 1
            continue
        seen.add(path)
        reason = path_exclusion(path)
        if reason:
            skipped[reason] += 1
            continue
        if contains_credential(str(path), configured):
            skipped["secret_content"] += 1
            continue
        try:
            _, body = upload({"name": path.name, "body": item.get("body")}, PROJECT_MAX_FILE)
            content = document_text(path.name, body, PROJECT_CONTEXT_BYTES)
        except (Problem, DocumentError):
            skipped["unreadable"] += 1
            continue
        uploaded += len(body)
        require(uploaded <= PROJECT_MAX_UPLOAD, "Tổng file đã lọc vượt 3 MiB.", 413)
        if not content or "\x00" in content:
            skipped["unreadable"] += 1
        elif contains_credential(content, configured):
            skipped["secret_content"] += 1
        else:
            candidates.append((path, content))
    if store_all:
        require(candidates, "Folder không có tài liệu đọc được sau khi lọc.", 422)
        return Suggestion(model, [{"filename": str(path), "text": content}
                                 for path, content in sorted(candidates, key=lambda entry: priority(entry[0]))],
                          {"received": len(files), "skipped": skipped, "truncated": 0}, note=note)
    for path, content in sorted(candidates, key=lambda entry: priority(entry[0])):
        remaining = PROJECT_CONTEXT_BYTES - used
        if len(documents) >= PROJECT_MAX_DOCS or remaining < 256:
            skipped["budget"] += 1
            continue
        raw = content.encode("utf-8")
        limit = min(remaining, 16 * 1024 if priority(path)[0] < 2 else 5 * 1024)
        excerpt = raw[:limit].decode("utf-8", errors="ignore").strip()
        if not excerpt:
            skipped["budget"] += 1
            continue
        truncated += int(len(raw) > limit)
        used += len(excerpt.encode("utf-8"))
        documents.append({"filename": str(path), "text": excerpt})
    require(documents, "Không còn file văn bản phù hợp sau khi lọc folder.", 422)
    return Suggestion(model, documents, {"received": len(files), "skipped": skipped,
                                         "truncated": truncated, "context_bytes": used}, note=note)


def team_content(db, tid):
    members = rows(db, """SELECT u.id,u.name,u.username,u.email,u.avatar,m.role FROM members m JOIN users u
                       ON u.id=m.user_id WHERE m.team_id=? ORDER BY m.role,u.id""", tid)
    tasks = rows(db, """SELECT t.id,t.title,t.assignee,t.reviewer,t.status,t.description,t.scope,t.due,t.weight,
                        t.completed_at,t.source,t.depends_on,t.parent_id,t.source_document_id,t.step_order,
                        (SELECT e.created_at FROM task_events e WHERE e.task_id=t.id AND e.action='submit'
                         ORDER BY e.id DESC LIMIT 1) AS submitted_at
                        FROM tasks t WHERE t.team_id=? ORDER BY t.step_order,t.id""", tid)
    evidence = rows(db, """SELECT e.id,e.user_id,e.task_id,e.event_id,e.title,e.url,e.created_at,
                        a.id AS attachment_id,a.filename,LENGTH(a.body) AS size FROM evidence e
                        LEFT JOIN attachments a ON a.id=(SELECT MAX(id) FROM attachments WHERE evidence_id=e.id)
                        WHERE e.team_id=? ORDER BY e.id DESC""", tid)
    handovers = rows(db, "SELECT user_id,name,reason,checkpoint,created_at FROM handovers WHERE team_id=? ORDER BY id DESC", tid)
    for record in handovers:
        record["checkpoint"] = json.loads(record["checkpoint"])
    return {"members": members, "tasks": tasks, "evidence": evidence, "handovers": handovers}


def source_list(db, tid, uid):
    return rows(db, """SELECT id,path,LENGTH(body) AS size,active,created_at FROM source_documents
                       WHERE archived=0 AND (team_id=? OR (team_id IS NULL AND user_id=? AND ?=0))
                       ORDER BY active DESC,id DESC""", tid, uid, tid)


def source_scope(db, uid, raw_scope):
    require(str(raw_scope).isdigit(), "Nhóm không hợp lệ.")
    tid = int(raw_scope)
    require(not tid or one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", tid, uid),
            "Bạn chưa tham gia nhóm này.", 403)
    return tid


def validate_source(db, tid, doc_id):
    require(doc_id is None or type(doc_id) is int and one(db,
            "SELECT 1 FROM source_documents WHERE id=? AND team_id=?", doc_id, tid),
            "Tài liệu nguồn phải thuộc đồ án này.", 403)
    return doc_id


def store_sources(db, tid, uid, request, files):
    request.check_input()
    original = {item.get("path") or item.get("name"): item for item in files}
    sources = {}
    for document in request.documents:
        path = document["filename"]
        item = original.get(path)
        body = base64.b64decode(item["body"], validate=True) if item else document["text"].encode("utf-8")
        digest = hashlib.sha256(body).hexdigest()
        old = one(db, """SELECT id FROM source_documents WHERE (team_id=? OR
                        (team_id IS NULL AND user_id=? AND ?=0)) AND path=? AND content_hash=?""",
                  tid, uid, tid, path, digest)
        db.execute("""UPDATE source_documents SET active=0 WHERE (team_id=? OR
                      (team_id IS NULL AND user_id=? AND ?=0)) AND path=?""", (tid, uid, tid, path))
        if old:
            doc_id = old["id"]
            db.execute("UPDATE source_documents SET active=1,archived=0 WHERE id=?", (doc_id,))
        else:
            doc_id = db.execute("""INSERT INTO source_documents(team_id,user_id,path,body,text,content_hash)
                                   VALUES(?,?,?,?,?,?)""",
                                (tid or None, uid, path, body, document["text"], digest)).lastrowid
        sources[path] = doc_id
    return sources


def stored_suggestion(db, tid, uid, data):
    ids = data.get("document_ids")
    require(isinstance(ids, list) and 1 <= len(ids) <= 24 and all(type(value) is int for value in ids),
            "Chọn từ 1 đến 24 tài liệu đã lưu.")
    documents, mapping, size = [], {}, 0
    for doc_id in dict.fromkeys(ids):
        doc = one(db, """SELECT id,path,text FROM source_documents WHERE id=? AND archived=0 AND
                        (team_id=? OR (team_id IS NULL AND user_id=? AND ?=0))""", doc_id, tid, uid, tid)
        require(doc, "Không tìm thấy tài liệu trong đồ án này.", 404)
        size += len(doc["text"].encode("utf-8"))
        require(size <= PROJECT_CONTEXT_BYTES, "Tổng tài liệu vượt ngân sách đọc 96 KiB. Hãy chọn ít tài liệu hơn.", 413)
        name = f"{doc['path']} [#{doc['id']}]"
        documents.append({"filename": name, "text": doc["text"]})
        mapping[name] = doc_id
    request = Suggestion(optional(data, "model", 180) or default_model(), documents,
                         note=optional(data, "note", 4000))
    return replace(request, source_documents=mapping)


def save_handover(db, tid, uid, reason):
    team = team_content(db, tid)
    user = next(person for person in team["members"] if person["id"] == uid)
    checkpoint = []
    for task in team["tasks"]:
        if task["assignee"] != uid:
            continue
        last = one(db, """SELECT action,note,created_at FROM task_events
                          WHERE task_id=? AND action IN ('submit','return','approve','block','cancel','reopen')
                          ORDER BY id DESC LIMIT 1""", task["id"])
        evidence = [item for item in team["evidence"] if item["task_id"] == task["id"] and item["user_id"] == uid]
        checkpoint.append({"id": task["id"], "title": task["title"], "status": task["status"],
                           "due": task["due"], "last_review": dict(last) if last else None, "evidence": evidence})
    db.execute("INSERT INTO handovers(team_id,user_id,name,reason,checkpoint) VALUES(?,?,?,?,?)",
               (tid, uid, user["name"], reason, json.dumps(checkpoint, ensure_ascii=False)))
    db.execute("UPDATE tasks SET assignee=NULL,status='todo' WHERE team_id=? AND assignee=? AND status NOT IN ('confirmed','cancelled')", (tid, uid))
    db.execute("UPDATE tasks SET reviewer=NULL WHERE team_id=? AND reviewer=? AND status NOT IN ('confirmed','cancelled')", (tid, uid))
    db.execute("DELETE FROM members WHERE team_id=? AND user_id=?", (tid, uid))
    return user["name"], sum(task["status"] not in ("confirmed", "cancelled") for task in checkpoint)


def prerequisite_done(db, task):
    dep = task["depends_on"]
    return not dep or bool(one(db, "SELECT 1 FROM tasks WHERE id=? AND status='confirmed'", dep))


def validate_dependency(db, tid, task_id, dep):
    require(dep is None or type(dep) is int, "Việc phụ thuộc không hợp lệ.")
    seen = {task_id} if task_id is not None else set()
    while dep is not None:
        require(dep not in seen, "Không thể tạo vòng lặp phụ thuộc.")
        seen.add(dep)
        row = one(db, "SELECT depends_on,status FROM tasks WHERE team_id=? AND id=?", tid, dep)
        require(row, "Việc phụ thuộc phải cùng nhóm.")
        require(row["status"] != "cancelled", "Không thể phụ thuộc vào việc đã hủy.")
        dep = row["depends_on"]


def validate_parent(db, tid, task_id, parent):
    require(parent is None or type(parent) is int, "Công việc cha không hợp lệ.")
    seen = {task_id} if task_id is not None else set()
    while parent is not None:
        require(parent not in seen, "Không thể tạo vòng lặp công việc cha–con.")
        seen.add(parent)
        row = one(db, "SELECT parent_id,status FROM tasks WHERE team_id=? AND id=?", tid, parent)
        require(row, "Công việc cha phải cùng nhóm.")
        require(row["status"] in EDITABLE_STATUSES,
                "Hãy rút duyệt hoặc mở lại công việc cha trước khi thay đổi việc con.", 409)
        parent = row["parent_id"]


def validate_work_graph(db, tid):
    graph = {}
    for task in rows(db, "SELECT id,parent_id,depends_on FROM tasks WHERE team_id=?", tid):
        graph.setdefault(task["id"], set())
        if task["depends_on"] is not None:
            graph[task["id"]].add(task["depends_on"])
        if task["parent_id"] is not None:
            graph.setdefault(task["parent_id"], set()).add(task["id"])
    # Remove nodes without prerequisites. Any remainder contains a circular wait.
    dependents = {task_id: set() for task_id in graph}
    for task_id, prerequisites in graph.items():
        for prerequisite in prerequisites:
            dependents[prerequisite].add(task_id)
    ready = [task_id for task_id, prerequisites in graph.items() if not prerequisites]
    resolved = 0
    while ready:
        task_id = ready.pop()
        resolved += 1
        for dependent in dependents[task_id]:
            graph[dependent].remove(task_id)
            if not graph[dependent]:
                ready.append(dependent)
    require(resolved == len(graph), "Quan hệ cha–con và phụ thuộc tạo vòng chờ lẫn nhau.")


def children_done(db, task_id):
    return not one(db, "SELECT 1 FROM tasks WHERE parent_id=? AND status NOT IN ('confirmed','cancelled')", task_id)


def snapshot(content):
    # Keep UI metadata and empty optional links out of contribution snapshots so
    # an upgrade does not invalidate an unchanged report or its existing votes.
    tasks = []
    for task in content["tasks"]:
        item = task.copy()
        item.pop("submitted_at", None)
        item.pop("step_order", None)
        for field_name in ("parent_id", "source_document_id"):
            if item.get(field_name) is None:
                item.pop(field_name, None)
        tasks.append(item)
    return json.dumps({**content, "tasks": tasks}, ensure_ascii=False, sort_keys=True)


def latest_report(db, tid):
    return one(db, "SELECT * FROM reports WHERE team_id=? ORDER BY version DESC LIMIT 1", tid)


def invalidate_report_if_changed(db, tid):
    report = latest_report(db, tid)
    if report and not report["invalidated"] and report["snapshot"] != snapshot(team_content(db, tid)):
        db.execute("UPDATE reports SET invalidated=1 WHERE id=?", (report["id"],))


def report_state(db, tid, uid, content):
    report = latest_report(db, tid)
    if not report:
        return None
    votes = rows(db, "SELECT user_id,decision,note FROM report_votes WHERE report_id=? ORDER BY user_id",
                 report["id"])
    confirmed = [vote["user_id"] for vote in votes if vote["decision"] == "confirm"]
    objections = sorted(vote["note"] for vote in votes if vote["decision"] == "object")
    stale = bool(report["invalidated"]) or report["snapshot"] != snapshot(content)
    return {
        "version": report["version"], "created_at": report["created_at"].replace(" ", "T") + "Z",
        "content": json.loads(report["snapshot"]), "confirmed": confirmed, "objections": objections,
        "own_vote": next((vote["decision"] for vote in votes if vote["user_id"] == uid), None),
        "stale": stale,
        "ready": not stale and not objections and set(confirmed) == {m["id"] for m in content["members"]},
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def send_bytes(self, status, data, mime, cookie=None, filename=None):
        self.send_response(status)
        self.send_header("Content-Type", mime if filename or mime.startswith("image/") else mime + "; charset=utf-8")
        if filename:
            self.send_header("Content-Disposition", "attachment; filename*=UTF-8''" + quote(filename, safe=""))
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        if cookie is not None:
            age = SESSION_AGE if cookie else 0
            self.send_header("Set-Cookie",
                             f"{SESSION}={cookie}; Path=/; Max-Age={age}; HttpOnly; SameSite=Lax")
        self.end_headers()
        self.wfile.write(data)

    def send_json(self, status, data, cookie=None):
        self.send_bytes(status, json.dumps(data, ensure_ascii=False).encode(),
                        "application/json", cookie)

    def session_token(self):
        cookies = SimpleCookie(self.headers.get("Cookie", ""))
        return cookies[SESSION].value if SESSION in cookies else ""

    def do_GET(self):
        self.handle_request(False)

    def do_POST(self):
        self.handle_request(True)

    def handle_request(self, write):
        target = urlsplit(self.path)
        if not write and target.path in STATIC:
            name, mime = STATIC[target.path]
            self.send_bytes(200, (ROOT / name).read_bytes(), mime)
            return
        try:
            data = {}
            if write:
                origin = self.headers.get("Origin")
                expected = "http://" + self.headers.get("Host", "")
                require(not origin or origin == expected, "Nguồn yêu cầu không hợp lệ.", 403)
                require(self.headers.get_content_type() == "application/json",
                        "Yêu cầu phải dùng JSON.", 415)
                length = int(self.headers.get("Content-Length", "0"))
                limit = (7_100_000 if target.path in ("/api/evidence", "/api/evidence-edit", "/api/review")
                         else 11_300_000 if target.path in ("/api/suggest", "/api/draft", "/api/documents")
                         else 350_000 if target.path == "/api/profile" else 65_536)
                require(0 < length <= limit, "Dữ liệu gửi lên vượt giới hạn.", 413)
                data = json.loads(self.rfile.read(length))
                require(isinstance(data, dict), "Dữ liệu gửi lên không hợp lệ.")
            with closing(sqlite3.connect(self.server.database, timeout=5)) as db, db:
                db.row_factory = sqlite3.Row
                db.execute("PRAGMA foreign_keys=ON")
                db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
                session = self.session_token()
                user = one(db, """SELECT u.id, u.name, u.username, u.email, u.email_verified, u.avatar FROM users u
                           JOIN sessions s ON s.user_id=u.id WHERE s.token=? AND s.expires>?""",
                           token_key(session), int(time.time()))
                result, cookie = self.route(db, user, session, target, data, write)
            if isinstance(result, sqlite3.Row):
                self.send_bytes(200, result["body"], "application/octet-stream", filename=result["filename"])
                return
            history_kind = None
            if isinstance(result, Mail):
                result = result.send()
            elif isinstance(result, Suggestion):
                sources = result.source_documents or {}
                result = result.generate()
                for task in result.get("tasks", []):
                    task["source_document_id"] = sources.get(task.get("source"))
                result["document_ids"] = list(sources.values())
                history_kind = "suggestion"
            elif isinstance(result, Coordination):
                team_id = result.key[1]
                result = result.generate()
                with closing(sqlite3.connect(self.server.database, timeout=5)) as db:
                    require(one(db, """SELECT 1 FROM members m JOIN sessions s ON s.user_id=m.user_id
                                      WHERE m.team_id=? AND s.token=? AND s.expires>?""",
                                team_id, token_key(session), int(time.time())),
                            "Phiên đăng nhập hoặc quyền truy cập nhóm đã thay đổi.", 403)
                history_kind = "coordination"
            elif result is models:
                result = models()
            if history_kind:
                scope = data.get("team") or 0
                with closing(sqlite3.connect(self.server.database, timeout=5)) as db, db:
                    require(one(db, "SELECT 1 FROM sessions WHERE token=? AND user_id=? AND expires>?",
                                token_key(session), user["id"], int(time.time())), "Phiên đăng nhập đã hết hạn.", 401)
                    require(not scope or one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", scope, user["id"]),
                            "Bạn chưa tham gia nhóm này.", 403)
                    db.execute("INSERT INTO ai_history(user_id,scope_id,kind,result) VALUES(?,?,?,?)",
                               (user["id"], scope, history_kind, json.dumps(result, ensure_ascii=False)))
                    db.execute("""DELETE FROM ai_history WHERE user_id=? AND scope_id=? AND kind=?
                                  AND id NOT IN (SELECT id FROM ai_history WHERE user_id=? AND scope_id=?
                                  AND kind=? ORDER BY id DESC LIMIT 20)""",
                               (user["id"], scope, history_kind, user["id"], scope, history_kind))
            self.send_json(200, result, cookie)
        except ServiceError as err:
            self.send_json(err.status, {"error": str(err)})
        except Problem as err:
            self.send_json(err.status, {"error": err.message})
        except (ValueError, UnicodeError):
            self.send_json(400, {"error": "Dữ liệu gửi lên không hợp lệ."})
        except sqlite3.OperationalError:
            self.send_json(503, {"error": "Không đọc được dữ liệu. Hãy thử lại."})
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            return

    def route(self, db, user, session, target, data, write):
        path = target.path
        if write and path == "/api/document-remove":
            require(user, "Bạn cần đăng nhập.", 401)
            tid = source_scope(db, user["id"], data.get("team", 0))
            require(not tid or one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=? AND role='lead'", tid, user["id"]),
                    "Chỉ trưởng nhóm được gỡ tài liệu khỏi kho.", 403)
            doc_id = data.get("document")
            require(type(doc_id) is int, "Tài liệu không hợp lệ.")
            doc = one(db, """SELECT id FROM source_documents WHERE id=? AND archived=0 AND
                            (team_id=? OR (team_id IS NULL AND user_id=? AND ?=0))""", doc_id, tid, user["id"], tid)
            require(doc, "Không tìm thấy tài liệu trong đồ án này.", 404)
            db.execute("UPDATE source_documents SET active=0,archived=1 WHERE id=?", (doc_id,))
            return {"ok": True}, None
        if path == "/api/documents":
            require(user, "Bạn cần đăng nhập.", 401)
            params = data if write else {key: values[0] for key, values in parse_qs(target.query).items()}
            tid = source_scope(db, user["id"], params.get("team", 0))
            if write:
                request = project_suggestion(default_model(), data.get("files"), store_all=True) if data.get("project") is True else suggestion(data)
                mapping = store_sources(db, tid, user["id"], request, data.get("files") or [])
                return {"documents": source_list(db, tid, user["id"]), "document_ids": list(mapping.values())}, None
            return {"documents": source_list(db, tid, user["id"])}, None
        if not write and path.startswith("/api/source-file/"):
            require(user, "Bạn cần đăng nhập.", 401)
            doc = one(db, """SELECT d.body,d.path AS filename FROM source_documents d
                             WHERE d.id=? AND ((d.team_id IS NULL AND d.user_id=?) OR EXISTS
                             (SELECT 1 FROM members m WHERE m.team_id=d.team_id AND m.user_id=?))""",
                      path.rsplit("/", 1)[-1], user["id"], user["id"])
            require(doc, "Không tìm thấy tài liệu trong các nhóm của bạn.", 404)
            return doc, None
        if path in ("/api/draft", "/api/ai-history"):
            require(user, "Bạn cần đăng nhập.", 401)
            params = data if write else {key: values[0] for key, values in parse_qs(target.query).items()}
            raw_scope = params.get("team", 0)
            require(str(raw_scope).isdigit(), "Nhóm không hợp lệ.")
            scope = int(raw_scope)
            require(not scope or one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", scope, user["id"]),
                    "Bạn chưa tham gia nhóm này.", 403)
            if path == "/api/ai-history":
                require(not write, "Chỉ đọc lịch sử AI.")
                kind = params.get("kind")
                require(kind in ("suggestion", "coordination"), "Loại lịch sử không hợp lệ.")
                history = rows(db, """SELECT id,result,created_at FROM ai_history WHERE user_id=?
                                      AND scope_id=? AND kind=? ORDER BY id DESC LIMIT 20""", user["id"], scope, kind)
                for item in history:
                    item["result"] = json.loads(item["result"])
                return {"items": history}, None
            key = params.get("key")
            require(isinstance(key, str) and re.fullmatch(r"[a-z0-9:_-]{1,120}", key), "Bản nháp không hợp lệ.")
            if not write:
                draft = one(db, "SELECT payload,updated_at FROM saved_drafts WHERE user_id=? AND scope_id=? AND draft_key=?",
                            user["id"], scope, key)
                return {"draft": json.loads(draft["payload"]) if draft else None}, None
            if data.get("delete") is True:
                db.execute("DELETE FROM saved_drafts WHERE user_id=? AND scope_id=? AND draft_key=?", (user["id"], scope, key))
            else:
                payload = data.get("draft")
                require(isinstance(payload, dict), "Nội dung bản nháp không hợp lệ.")
                db.execute("""INSERT INTO saved_drafts(user_id,scope_id,draft_key,payload) VALUES(?,?,?,?)
                              ON CONFLICT(user_id,scope_id,draft_key) DO UPDATE SET
                              payload=excluded.payload,updated_at=CURRENT_TIMESTAMP""",
                           (user["id"], scope, key, json.dumps(payload, ensure_ascii=False)))
            return {"ok": True}, None
        if not write and path == "/api/state":
            params = parse_qs(target.query)
            invitation = params.get("invite", [""])[0]
            team_id = params.get("team", [""])[0]
            return self.state(db, user, invitation, team_id), None
        if not write and path == "/api/models":
            require(user, "Bạn cần đăng nhập.", 401)
            return models, None
        if not write and path.startswith("/api/attachment/"):
            require(user, "Bạn cần đăng nhập.", 401)
            attachment = one(db, """SELECT a.body,a.filename FROM attachments a
                             JOIN evidence e ON e.id=a.evidence_id
                             JOIN members m ON m.team_id=e.team_id
                             WHERE a.id=? AND m.user_id=?""", path.rsplit("/", 1)[-1], user["id"])
            require(attachment, "Không tìm thấy file trong các nhóm của bạn.", 404)
            return attachment, None
        require(write, "Không tìm thấy đường dẫn.", 404)
        if path in ("/api/login", "/api/register"):
            password = field(data, "Mật khẩu", 128, 6)
            if path == "/api/register":
                username = field(data, "Tài khoản", 40, 3).casefold()
                email = email_address(data)
                require(not one(db, "SELECT 1 FROM users WHERE username=?", username),
                        "Tài khoản đã tồn tại. Hãy đăng nhập.", 409)
                require(not one(db, "SELECT 1 FROM users WHERE email<>'' AND LOWER(email)=?", email),
                        "Email này đã được sử dụng. Hãy đăng nhập.", 409)
                name = field(data, "Tên hiển thị", 60)
                salt = secrets.token_hex(16)
                user_id = db.execute(
                    "INSERT INTO users(name,username,salt,password,email) VALUES(?,?,?,?,?)",
                    (name, username, salt, password_hash(password, salt), email),
                ).lastrowid
            else:
                identifier = field(data, "Tài khoản", 254, 3).casefold()
                account = one(db, "SELECT * FROM users WHERE username=? OR (email<>'' AND LOWER(email)=?)",
                              identifier, identifier)
                require(account and hmac.compare_digest(account["password"],
                        password_hash(password, account["salt"])), "Sai tài khoản/email hoặc mật khẩu.", 401)
                user_id = account["id"]
            token = secrets.token_urlsafe(32)
            db.execute("DELETE FROM sessions WHERE token=? OR expires<=?",
                       (token_key(session), int(time.time())))
            db.execute("INSERT INTO sessions VALUES(?,?,?)",
                       (token_key(token), user_id, int(time.time()) + SESSION_AGE))
            return {"ok": True}, token
        require(user, "Bạn cần đăng nhập.", 401)
        uid = user["id"]
        if path == "/api/profile":
            name = field(data, "Tên hiển thị", 60)
            email = email_address(data)
            require(not one(db, "SELECT 1 FROM users WHERE id<>? AND email<>'' AND LOWER(email)=?", uid, email),
                    "Email này đã được tài khoản khác sử dụng.", 409)
            avatar = user["avatar"]
            if data.get("remove_avatar") is True:
                avatar = ""
            elif "avatar" in data and data["avatar"]:
                raw_avatar = data["avatar"]
                require(isinstance(raw_avatar, str) and len(raw_avatar) <= 300_000 and AVATAR_RE.fullmatch(raw_avatar),
                        "Ảnh đại diện không hợp lệ.")
                avatar = raw_avatar
            new_pw = optional(data, "Mật khẩu mới", 128)
            if new_pw:
                require(len(new_pw) >= 6, "Mật khẩu mới tối thiểu 6 ký tự.")
                current_pw = field(data, "Mật khẩu hiện tại", 128, 1)
                acc = one(db, "SELECT salt, password FROM users WHERE id=?", uid)
                require(hmac.compare_digest(acc["password"], password_hash(current_pw, acc["salt"])),
                        "Mật khẩu hiện tại chưa đúng.", 401)
                salt = secrets.token_hex(16)
                db.execute("UPDATE users SET name=?,email=?,avatar=?,salt=?,password=? WHERE id=?",
                           (name, email, avatar, salt, password_hash(new_pw, salt), uid))
            else:
                db.execute("UPDATE users SET name=?,email=?,avatar=? WHERE id=?", (name, email, avatar, uid))
            return {"ok": True}, None
        if path == "/api/notification-read":
            if data.get("all") is True:
                db.execute("UPDATE notifications SET read_at=COALESCE(read_at,CURRENT_TIMESTAMP) WHERE user_id=?", (uid,))
                return {"ok": True}, None
            nid = data.get("id")
            require(type(nid) is int, "Thông báo không hợp lệ.")
            updated = db.execute("""UPDATE notifications SET read_at=COALESCE(read_at,CURRENT_TIMESTAMP)
                                    WHERE id=? AND user_id=?""", (nid, uid))
            require(updated.rowcount, "Không tìm thấy thông báo.", 404)
            return {"ok": True}, None
        if path == "/api/coordinate":
            tid = data.get("team")
            require(type(tid) is int, "Nhóm không hợp lệ.")
            require(one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", tid, uid),
                    "Bạn chưa tham gia nhóm này.", 403)
            docs = rows(db, "SELECT id,path,text FROM source_documents WHERE team_id=? AND active=1 ORDER BY id DESC LIMIT 3", tid)
            request = Coordination(self.server.database, tid, team_content(db, tid)["tasks"], docs)
            if request.context["priorities"]:
                require(blue_configured(), "Hãy điền BLUE_LLM_KEY trong app/.env rồi khởi động lại demo.", 503)
            cooldown(db, uid, "coordinate", tid, 10)
            return request, None
        if path == "/api/suggest":
            require(ai_configured(), "Máy chủ chưa cấu hình BLUE_LLM_KEY hoặc OPENROUTER_API_KEY.", 503)
            scope = data.get("team")
            require(scope is None or type(scope) is int and one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", scope, uid),
                    "Bạn chưa tham gia nhóm này.", 403)
            if data.get("document_ids"):
                request = stored_suggestion(db, scope or 0, uid, data)
            else:
                request = suggestion(data)
                request = replace(request, source_documents=store_sources(db, scope or 0, uid, request, data.get("files") or []))
            cooldown(db, uid, "suggest", 0, 10)
            return request, None
        if path == "/api/email-code":
            require(mail_configured(), "Máy chủ chưa cấu hình SMTP.", 503)
            email = email_address(data)
            cooldown(db, uid, "email-code", 0, 60)
            code = secrets.token_hex(6)
            db.execute("INSERT OR REPLACE INTO email_codes VALUES(?,?,?,?)",
                       (uid, email, token_key(code), int(time.time())))
            return Mail(email, "TeamPulse · Xác minh email",
                        f"Mã xác minh: {code}\nMã có hiệu lực 15 phút. Nếu bạn không yêu cầu, hãy bỏ qua thư này."), None
        if path == "/api/email-verify":
            code = field(data, "Mã xác minh", 12, 12).lower()
            pending = one(db, "SELECT * FROM email_codes WHERE user_id=?", uid)
            require(pending and pending["issued"] + 900 >= int(time.time())
                    and hmac.compare_digest(pending["code_hash"], token_key(code)), "Mã sai hoặc đã hết hạn.")
            require(not one(db, "SELECT 1 FROM users WHERE id<>? AND email=? AND email_verified=1",
                            uid, pending["email"]), "Địa chỉ này đã được xác minh cho tài khoản khác.", 409)
            db.execute("UPDATE users SET email=?,email_verified=1 WHERE id=?", (pending["email"], uid))
            db.execute("DELETE FROM email_codes WHERE user_id=?", (uid,))
            return {"ok": True}, None
        if path == "/api/logout":
            db.execute("DELETE FROM sessions WHERE token=?", (token_key(session),))
            return {"ok": True}, ""
        if path == "/api/teams":
            name = field(data, "Tên nhóm", 80)
            description = optional(data, "Mô tả nhóm", 400)
            due = iso_date(data, "Hạn dự án")
            tasks = data.get("tasks", [])
            source_ids = data.get("document_ids") or []
            require(isinstance(source_ids, list) and all(type(value) is int for value in source_ids), "Tài liệu không hợp lệ.")
            for doc_id in source_ids:
                require(one(db, "SELECT 1 FROM source_documents WHERE id=? AND team_id IS NULL AND user_id=?", doc_id, uid),
                        "Tài liệu chưa gắn nhóm không thuộc tài khoản của bạn.", 403)
            require(isinstance(tasks, list) and len(tasks) <= 25, "Chỉ nhập tối đa 25 việc.")
            sequential = data.get("sequential", False)
            require(type(sequential) is bool, "Thứ tự công việc không hợp lệ.")
            entries = []
            for task in tasks:
                if isinstance(task, str):
                    task = {"title": task}
                require(isinstance(task, dict), "Việc không hợp lệ.")
                doc_id = task.get("source_document_id")
                require(doc_id is None or type(doc_id) is int and doc_id in source_ids,
                        "Tài liệu của việc chưa thuộc bộ tài liệu tạo nhóm.", 403)
                entries.append((field(task, "title", 120), optional(task, "description", 800), doc_id))
            team = db.execute("INSERT INTO teams(name,creator_id,invite,description,due) VALUES(?,?,?,?,?)",
                              (name, uid, secrets.token_urlsafe(24), description, due)).lastrowid
            db.execute("INSERT INTO members VALUES(?,?,'lead')", (team, uid))
            previous = None
            for index, (title, desc, doc_id) in enumerate(entries, 1):
                previous = db.execute("""INSERT INTO tasks(team_id,title,description,reviewer,depends_on,step_order,source_document_id)
                                         VALUES(?,?,?,?,?,?,?)""",
                                      (team, title, desc, uid, previous if sequential else None, index, doc_id)).lastrowid
            for doc_id in source_ids:
                db.execute("UPDATE source_documents SET team_id=? WHERE id=?", (team, doc_id))
            return {"team": team}, None
        if path == "/api/join":
            code = field(data, "invite", 100)
            team = one(db, "SELECT id FROM teams WHERE invite=?", code)
            require(team, "Link mời không hợp lệ.", 404)
            tid = team["id"]
            existing = one(db, "SELECT role FROM members WHERE team_id=? AND user_id=?", tid, uid)
            role = existing["role"] if existing else "member"
            if not existing:
                require(not one(db, "SELECT 1 FROM handovers WHERE team_id=? AND user_id=? AND reason='removed'",
                                tid, uid), "Tài khoản đã bị mời ra và không thể dùng lại link mời.", 403)
                lead = one(db, "SELECT 1 FROM members WHERE team_id=? AND role='lead'", tid)
                if not lead and data.get("role") == "lead":
                    role = "lead"
                db.execute("INSERT INTO members VALUES(?,?,?)", (tid, uid, role))
                invalidate_report_if_changed(db, tid)
            return {"team": tid, "role": role}, None
        require(path in ("/api/tasks", "/api/tasks-batch", "/api/assign", "/api/review", "/api/task-details",
                         "/api/evidence", "/api/evidence-edit", "/api/report", "/api/report-vote",
                         "/api/remind", "/api/remind-email", "/api/membership", "/api/team-settings",
                         "/api/team-delete", "/api/workflow-order", "/api/tasks-delete"),
                "Không tìm thấy đường dẫn.", 404)
        tid = data.get("team")
        require(type(tid) is int, "Nhóm không hợp lệ.")
        member = one(db, "SELECT role FROM members WHERE team_id=? AND user_id=?", tid, uid)
        require(member, "Bạn chưa tham gia nhóm này.", 403)
        is_lead = member["role"] == "lead"
        if path == "/api/tasks-delete":
            require(is_lead, "Chỉ trưởng nhóm được xóa công việc.", 403)
            ids = data.get("task_ids")
            require(isinstance(ids, list) and 1 <= len(ids) <= 1000
                    and all(type(value) is int and value > 0 for value in ids)
                    and len(ids) == len(set(ids)), "Chọn từ 1 đến 1000 công việc khác nhau để xóa.")
            current = rows(db, "SELECT id,title,depends_on,parent_id FROM tasks WHERE team_id=?", tid)
            by_id = {task["id"]: task for task in current}
            removed = set(ids)
            require(removed <= by_id.keys(), "Danh sách công việc đã thay đổi hoặc không thuộc nhóm này. Hãy tải lại.", 409)
            delete_all = data.get("all", False)
            require(type(delete_all) is bool, "Lựa chọn xóa tất cả không hợp lệ.")
            require(not delete_all or removed == by_id.keys(),
                    "Danh sách đã thay đổi. Hãy xem lại trước khi xóa tất cả.", 409)
            def surviving_link(link, field_name):
                seen = set()
                while link in removed:
                    require(link not in seen, "Quan hệ công việc không hợp lệ.", 409)
                    seen.add(link)
                    link = by_id[link][field_name]
                return link
            adjusted = 0
            for task in current:
                if task["id"] in removed:
                    continue
                dep = surviving_link(task["depends_on"], "depends_on")
                parent = surviving_link(task["parent_id"], "parent_id")
                if (dep, parent) != (task["depends_on"], task["parent_id"]):
                    db.execute("UPDATE tasks SET depends_on=?,parent_id=? WHERE id=?", (dep, parent, task["id"]))
                    adjusted += 1
            marks = ",".join("?" for _ in ids)
            evidence_ids = [item["id"] for item in rows(db, f"""SELECT id FROM evidence WHERE team_id=? AND
                            (task_id IN ({marks}) OR event_id IN (SELECT id FROM task_events WHERE task_id IN ({marks})))""",
                            tid, *ids, *ids)]
            attachment_count = 0
            if evidence_ids:
                ev_marks = ",".join("?" for _ in evidence_ids)
                attachment_count = db.execute(f"DELETE FROM attachments WHERE evidence_id IN ({ev_marks})", evidence_ids).rowcount
                db.execute(f"DELETE FROM evidence WHERE id IN ({ev_marks})", evidence_ids)
            db.execute(f"DELETE FROM task_events WHERE task_id IN ({marks})", ids)
            db.execute(f"UPDATE tasks SET depends_on=NULL,parent_id=NULL WHERE id IN ({marks})", ids)
            db.execute(f"DELETE FROM tasks WHERE team_id=? AND id IN ({marks})", [tid, *ids])
            for task_id in ids:
                db.execute("DELETE FROM notifications WHERE team_id=? AND instr(message,?)>0", (tid, f"“{by_id[task_id]['title']}”"))
            for draft in rows(db, "SELECT user_id,draft_key FROM saved_drafts WHERE scope_id=?", tid):
                parts = draft["draft_key"].split(":")
                if "workflow-form" in parts or any(str(task_id) in parts for task_id in ids):
                    db.execute("DELETE FROM saved_drafts WHERE user_id=? AND scope_id=? AND draft_key=?", (draft["user_id"], tid, draft["draft_key"]))
            validate_work_graph(db, tid)
            invalidate_report_if_changed(db, tid)
            return {"ok": True, "deleted": len(ids), "task_ids": ids, "evidence_deleted": len(evidence_ids),
                    "attachments_deleted": attachment_count, "links_updated": adjusted}, None
        if path == "/api/workflow-order":
            require(is_lead, "Chỉ trưởng nhóm được sắp xếp quy trình.", 403)
            ids = data.get("task_ids")
            current = rows(db, "SELECT id,status,depends_on,parent_id FROM tasks WHERE team_id=? AND status<>'cancelled'", tid)
            require(isinstance(ids, list) and all(type(value) is int for value in ids)
                    and len(ids) == len(set(ids)) and set(ids) == {task["id"] for task in current},
                    "Danh sách bước phải chứa đủ các việc chưa hủy của nhóm.")
            require(all(task["status"] in EDITABLE_STATUSES for task in current),
                    "Hãy rút duyệt hoặc mở lại các việc đã chốt trước khi đổi quy trình.", 409)
            source_id = validate_source(db, tid, data.get("source_document_id"))
            previous = None
            for index, task_id in enumerate(ids, 1):
                db.execute("""UPDATE tasks SET depends_on=?,parent_id=NULL,step_order=?,
                              source_document_id=COALESCE(source_document_id,?) WHERE id=?""",
                           (previous, index, source_id, task_id))
                note = f"Bước {index}. Chờ việc #{previous} được xác nhận." if previous else "Bước 1. Điểm bắt đầu của quy trình."
                db.execute("INSERT INTO task_events(task_id,user_id,action,note) VALUES(?,?,'plan',?)",
                           (task_id, uid, note))
                previous = task_id
            validate_work_graph(db, tid)
            invalidate_report_if_changed(db, tid)
            return {"ok": True}, None
        if path == "/api/team-delete":
            require(is_lead, "Chỉ trưởng nhóm mới có quyền xóa nhóm.", 403)
            db.execute("DELETE FROM report_votes WHERE report_id IN (SELECT id FROM reports WHERE team_id=?)", (tid,))
            db.execute("DELETE FROM reports WHERE team_id=?", (tid,))
            db.execute("DELETE FROM attachments WHERE evidence_id IN (SELECT id FROM evidence WHERE team_id=?)", (tid,))
            db.execute("DELETE FROM evidence WHERE team_id=?", (tid,))
            db.execute("DELETE FROM task_events WHERE task_id IN (SELECT id FROM tasks WHERE team_id=?)", (tid,))
            db.execute("UPDATE tasks SET depends_on=NULL WHERE team_id=?", (tid,))
            db.execute("DELETE FROM tasks WHERE team_id=?", (tid,))
            db.execute("DELETE FROM source_documents WHERE team_id=?", (tid,))
            db.execute("DELETE FROM notifications WHERE team_id=?", (tid,))
            db.execute("DELETE FROM handovers WHERE team_id=?", (tid,))
            db.execute("DELETE FROM members WHERE team_id=?", (tid,))
            db.execute("DELETE FROM teams WHERE id=?", (tid,))
            return {"ok": True}, None
        if path == "/api/team-settings":
            require(is_lead, "Chỉ trưởng nhóm được sửa thông tin nhóm.", 403)
            name = field(data, "Tên nhóm", 80)
            description = optional(data, "Mô tả nhóm", 400)
            due = iso_date(data, "Hạn dự án")
            db.execute("UPDATE teams SET name=?,description=?,due=? WHERE id=?", (name, description, due, tid))
        elif path == "/api/membership":
            action = data.get("action")
            require(action in ("leave", "remove", "transfer"), "Thao tác thành viên không hợp lệ.")
            if action == "leave":
                require(not is_lead, "Hãy chuyển vai trò trưởng nhóm trước khi rời.", 409)
                target_uid = uid
            else:
                require(is_lead, "Chỉ trưởng nhóm được thực hiện thao tác này.", 403)
                target_uid = data.get("user")
                require(type(target_uid) is int and one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=? AND role='member'",
                                                       tid, target_uid), "Hãy chọn một thành viên trong nhóm.")
            if action == "transfer":
                db.execute("UPDATE members SET role='member' WHERE team_id=? AND user_id=?", (tid, uid))
                db.execute("UPDATE members SET role='lead' WHERE team_id=? AND user_id=?", (tid, target_uid))
                notify(db, tid, target_uid, "Bạn đã được chuyển vai trò Trưởng nhóm.")
            else:
                name, pending = save_handover(db, tid, target_uid, "removed" if action == "remove" else "left")
                leader = one(db, "SELECT user_id FROM members WHERE team_id=? AND role='lead'", tid)
                if leader:
                    wording = "đã bị mời ra" if action == "remove" else "đã rời nhóm"
                    notify(db, tid, leader["user_id"],
                           f"{name} {wording}. Có {pending} việc cần xem lại trong mục Bàn giao thành viên.")
        elif path in ("/api/report", "/api/report-vote"):
            report = latest_report(db, tid)
            current = snapshot(team_content(db, tid))
            if path == "/api/report":
                require(is_lead, "Chỉ trưởng nhóm được gửi báo cáo.", 403)
                require(not report or report["invalidated"] or report["snapshot"] != current,
                        "Bản hiện tại đã được gửi.", 409)
                version = report["version"] + 1 if report else 1
                db.execute("INSERT INTO reports(team_id,version,snapshot) VALUES(?,?,?)",
                           (tid, version, current))
            else:
                require(report and not report["invalidated"] and report["snapshot"] == current
                        and report["version"] == data.get("version"),
                        "Bản báo cáo đã thay đổi. Hãy mở bản mới.", 409)
                decision = data.get("decision")
                require(decision in ("confirm", "object"), "Chọn phản hồi hợp lệ.")
                note = field(data, "Lý do", 500) if decision == "object" else ""
                db.execute("""INSERT INTO report_votes VALUES(?,?,?,?)
                              ON CONFLICT(report_id,user_id) DO UPDATE SET decision=excluded.decision,
                              note=excluded.note""", (report["id"], uid, decision, note))
        elif path in ("/api/evidence", "/api/evidence-edit"):
            title = field(data, "Tên bằng chứng", 160)
            url = web_link(data, "Link bằng chứng")
            if path == "/api/evidence-edit":
                evidence_id = data.get("evidence")
                require(type(evidence_id) is int, "Bằng chứng không hợp lệ.")
                item = one(db, "SELECT user_id FROM evidence WHERE team_id=? AND id=?", tid, evidence_id)
                require(item and item["user_id"] == uid, "Chỉ người tải lên được sửa bằng chứng.", 403)
                db.execute("UPDATE evidence SET title=?,url=? WHERE id=?", (title, url, evidence_id))
            else:
                task_id = data.get("task")
                if task_id is not None:
                    require(type(task_id) is int, "Việc không hợp lệ.")
                    own = one(db, "SELECT assignee,status FROM tasks WHERE team_id=? AND id=?", tid, task_id)
                    require(own and own["assignee"] == uid, "Chỉ người được giao mới thêm bằng chứng vào việc.", 403)
                    require(own["status"] in EDITABLE_STATUSES, "Việc đang chờ duyệt, đã xác nhận hoặc đã hủy.", 409)
                evidence_id = db.execute("INSERT INTO evidence(team_id,user_id,task_id,title,url) VALUES(?,?,?,?,?)",
                                         (tid, uid, task_id, title, url)).lastrowid
            if data.get("file") is not None:
                add_attachment(db, evidence_id, data["file"])
        elif path == "/api/tasks":
            require(is_lead, "Chỉ trưởng nhóm được thêm việc.", 403)
            title = field(data, "Tên việc", 120)
            description = optional(data, "Mô tả", 800)
            scope = optional(data, "Phạm vi", 200)
            due = iso_date(data, "Hạn chót")
            weight = data.get("weight", 1)
            require(type(weight) is int and 1 <= weight <= 10, "Trọng số từ 1 đến 10.")
            source = web_link(data, "Link tài liệu")
            assignee = data.get("assignee")
            if assignee is not None:
                require(type(assignee) is int and one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", tid, assignee),
                        "Người phụ trách phải là thành viên trong nhóm.")
            reviewer = data.get("reviewer") if "reviewer" in data else team_lead_id(db, tid)
            if reviewer == assignee and team_member_count(db, tid) > 1:
                other = one(db, "SELECT user_id FROM members WHERE team_id=? AND user_id<>? ORDER BY role,user_id LIMIT 1", tid, assignee)
                reviewer = other["user_id"] if other else reviewer
            validate_reviewer(db, tid, assignee, reviewer)
            dep = data.get("depends_on")
            validate_dependency(db, tid, None, dep)
            parent = data.get("parent_id")
            validate_parent(db, tid, None, parent)
            doc_id = validate_source(db, tid, data.get("source_document_id"))
            db.execute("""INSERT INTO tasks(team_id,title,description,scope,due,weight,source,assignee,reviewer,depends_on,parent_id,source_document_id)
                          VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
                       (tid, title, description, scope, due, weight, source, assignee, reviewer, dep, parent, doc_id))
            validate_work_graph(db, tid)
            db.execute("UPDATE tasks SET step_order=id WHERE team_id=? AND step_order=0", (tid,))
            if assignee is not None and assignee != uid:
                notify(db, tid, assignee, f"Bạn được giao việc “{title}”.")
        elif path == "/api/tasks-batch":
            require(is_lead, "Chỉ trưởng nhóm được thêm việc.", 403)
            items = data.get("tasks")
            require(isinstance(items, list) and 1 <= len(items) <= 25, "Chọn từ 1 đến 25 công việc.")
            lead = team_lead_id(db, tid)
            sequential = data.get("sequential", False)
            require(type(sequential) is bool, "Thứ tự công việc không hợp lệ.")
            previous = None
            order = one(db, "SELECT COALESCE(MAX(step_order),0) AS value FROM tasks WHERE team_id=?", tid)["value"]
            for item in items:
                require(isinstance(item, dict), "Công việc không hợp lệ.")
                title = field(item, "title", 120)
                desc = optional(item, "description", 800)
                doc_id = validate_source(db, tid, item.get("source_document_id"))
                order += 1
                new_id = db.execute("""INSERT INTO tasks(team_id,title,description,reviewer,source_document_id,depends_on,step_order)
                                       VALUES(?,?,?,?,?,?,?)""",
                                    (tid, title, desc, lead, doc_id, previous if sequential else None, order)).lastrowid
                previous = new_id
        else:
            task_id = data.get("task")
            require(type(task_id) is int, "Việc không hợp lệ.")
            task = one(db, "SELECT * FROM tasks WHERE team_id=? AND id=?", tid, task_id)
            require(task, "Không tìm thấy việc trong nhóm.", 404)
            if path == "/api/remind":
                require(is_lead, "Chỉ trưởng nhóm được nhắc việc.", 403)
                require(task["status"] in EDITABLE_STATUSES, "Chỉ nhắc việc chưa hoàn thành.", 409)
                recipient = one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", tid, task["assignee"])
                require(recipient, "Hãy giao việc trước khi nhắc.", 409)
                cooldown(db, uid, "remind-app", task_id, 60)
                notify(db, tid, task["assignee"], f"{user['name']} nhắc bạn về việc “{task['title']}”.")
                return {"ok": True}, None
            elif path == "/api/remind-email":
                require(is_lead, "Chỉ trưởng nhóm được gửi email nhắc việc.", 403)
                require(mail_configured(), "Máy chủ chưa cấu hình SMTP.", 503)
                require(task["status"] in EDITABLE_STATUSES, "Chỉ nhắc việc chưa hoàn thành.", 409)
                recipient = one(db, """SELECT u.email FROM users u JOIN members m ON m.user_id=u.id
                                WHERE m.team_id=? AND u.id=? AND u.email_verified=1""", tid, task["assignee"])
                require(recipient and recipient["email"], "Người phụ trách chưa xác minh địa chỉ email.", 409)
                cooldown(db, uid, "remind", task_id, 1800)
                group = one(db, "SELECT name FROM teams WHERE id=?", tid)["name"]
                due = f"\nHạn chót: {task['due']}" if task["due"] else ""
                return Mail(recipient["email"], "TeamPulse · Nhắc công việc",
                            f"{user['name']} nhắc việc trong nhóm {group}:\n{task['title']}{due}"), None
            elif path == "/api/assign":
                require(is_lead, "Chỉ trưởng nhóm được giao việc.", 403)
                require(task["status"] in EDITABLE_STATUSES, "Rút duyệt hoặc mở lại việc trước khi đổi người.", 409)
                assignee = data.get("assignee")
                require(assignee is None or type(assignee) is int and one(db,
                        "SELECT 1 FROM members WHERE team_id=? AND user_id=?",
                        tid, assignee), "Hãy chọn một thành viên trong nhóm.")
                reviewer = data["reviewer"] if "reviewer" in data else task["reviewer"]
                if reviewer is None:
                    reviewer = team_lead_id(db, tid)
                if assignee is not None and reviewer == assignee and team_member_count(db, tid) > 1:
                    other = one(db, "SELECT user_id FROM members WHERE team_id=? AND user_id<>? ORDER BY role,user_id LIMIT 1", tid, assignee)
                    reviewer = other["user_id"] if other else reviewer
                validate_reviewer(db, tid, assignee, reviewer)
                db.execute("UPDATE tasks SET assignee=?,reviewer=? WHERE id=?", (assignee, reviewer, task["id"]))
                if assignee is not None and assignee != task["assignee"]:
                    notify(db, tid, assignee, f"Bạn được giao việc “{task['title']}”.")
            elif path == "/api/task-details":
                require(is_lead, "Chỉ trưởng nhóm được sửa chi tiết việc.", 403)
                require(task["status"] in EDITABLE_STATUSES, "Rút duyệt hoặc mở lại việc trước khi sửa chi tiết.", 409)
                due = iso_date(data, "Hạn chót")
                weight = data.get("weight", task["weight"])
                require(type(weight) is int and 1 <= weight <= 10, "Trọng số từ 1 đến 10.")
                dep = data.get("depends_on", task["depends_on"])
                validate_dependency(db, tid, task_id, dep)
                parent = data.get("parent_id", task["parent_id"])
                validate_parent(db, tid, task_id, parent)
                if parent != task["parent_id"]:
                    validate_parent(db, tid, task_id, task["parent_id"])
                assignee = data["assignee"] if "assignee" in data else task["assignee"]
                if assignee is not None:
                    require(type(assignee) is int and one(db, "SELECT 1 FROM members WHERE team_id=? AND user_id=?", tid, assignee),
                            "Người phụ trách phải là thành viên trong nhóm.")
                reviewer = data["reviewer"] if "reviewer" in data else task["reviewer"]
                if reviewer is None:
                    reviewer = team_lead_id(db, tid)
                validate_reviewer(db, tid, assignee, reviewer)
                doc_id = validate_source(db, tid, data.get("source_document_id", task["source_document_id"]))
                db.execute("""UPDATE tasks SET title=?,description=?,scope=?,due=?,weight=?,source=?,
                              depends_on=?,assignee=?,reviewer=?,parent_id=?,source_document_id=? WHERE id=?""",
                           (field(data, "Tên việc", 120), optional(data, "Mô tả", 800),
                            optional(data, "Phạm vi", 200), due, weight,
                            web_link(data, "Link tài liệu"), dep, assignee, reviewer, parent, doc_id, task_id))
                validate_work_graph(db, tid)
                if assignee is not None and assignee != task["assignee"]:
                    notify(db, tid, assignee, f"Bạn được giao việc “{field(data, 'Tên việc', 120)}”.")
            else:
                action = data.get("action")
                status = task["status"]
                rev_uid = effective_reviewer(db, tid, task)
                is_assignee = task["assignee"] == uid
                is_reviewer = rev_uid == uid
                require(action in ("start", "submit", "withdraw", "approve", "return",
                                   "block", "reopen", "cancel", "feedback"), "Thao tác không hợp lệ.")
                if action == "start":
                    require(is_assignee or is_lead, "Chỉ người phụ trách hoặc trưởng nhóm được bắt đầu việc.", 403)
                    require(task["assignee"] is not None, "Hãy giao việc cho thành viên trước.", 409)
                    require(status in ("todo", "changes_requested", "blocked"), "Trạng thái hiện tại không thể chuyển sang Đang thực hiện.", 409)
                    require(prerequisite_done(db, task), "Bước trước chưa được xác nhận. Hãy hoàn tất bước trước rồi bắt đầu việc này.", 409)
                    status = "in_progress"
                elif action == "submit":
                    require(is_assignee, "Chỉ người được giao mới gửi duyệt.", 403)
                    require(status in ("todo", "in_progress", "changes_requested"), "Việc hiện không ở trạng thái có thể gửi duyệt.", 409)
                    require(prerequisite_done(db, task), "Việc trước chưa được xác nhận.", 409)
                    require(children_done(db, task_id), "Hãy xác nhận hoặc hủy các việc con trước khi gửi duyệt việc cha.", 409)
                    status = "in_review"
                elif action == "withdraw":
                    require(is_assignee, "Chỉ người gửi mới được rút yêu cầu duyệt.", 403)
                    require(status == "in_review", "Việc không ở trạng thái chờ duyệt.", 409)
                    status = "in_progress"
                elif action in ("approve", "return"):
                    require(status == "in_review", "Việc chưa ở trạng thái chờ duyệt.", 409)
                    require(is_reviewer or is_lead, "Chỉ người duyệt hoặc trưởng nhóm có quyền xác nhận hoặc trả lại việc này.", 403)
                    if task["assignee"] == uid and team_member_count(db, tid) > 1:
                        raise Problem(403, "Không thể tự duyệt việc của chính mình trong nhóm nhiều thành viên.")
                    if action == "approve":
                        require(children_done(db, task_id), "Còn việc con chưa hoàn thành.", 409)
                    status = "confirmed" if action == "approve" else "changes_requested"
                elif action == "block":
                    require(is_assignee or is_lead, "Chỉ người phụ trách hoặc trưởng nhóm được báo bị chặn.", 403)
                    require(status in ("todo", "in_progress", "changes_requested"), "Không thể báo bị chặn ở trạng thái này.", 409)
                    status = "blocked"
                elif action == "reopen":
                    require(is_assignee or is_lead, "Chỉ người phụ trách hoặc trưởng nhóm được mở lại việc.", 403)
                    require(status == "confirmed", "Chỉ mở lại được việc đã xác nhận.", 409)
                    validate_parent(db, tid, task_id, task["parent_id"])
                    status = "in_progress"
                elif action == "cancel":
                    require(is_lead, "Chỉ trưởng nhóm được hủy việc.", 403)
                    require(status in EDITABLE_STATUSES, "Không thể hủy việc đang chờ duyệt hoặc đã xác nhận.", 409)
                    require(not one(db, "SELECT 1 FROM tasks WHERE depends_on=? AND status NOT IN ('confirmed','cancelled')", task_id),
                            "Có việc khác đang phụ thuộc vào việc này. Hãy bỏ phụ thuộc trước khi hủy.", 409)
                    require(children_done(db, task_id), "Hãy hoàn tất hoặc hủy các việc con trước khi hủy việc cha.", 409)
                    status = "cancelled"
                elif action == "feedback":
                    require(uid != task["assignee"] or task["assignee"] is None, "Hãy dùng mục bằng chứng cho việc của chính bạn.", 403)
                need_note = action in ("return", "block", "reopen", "cancel", "feedback")
                note = field(data, "Ghi chú", 600) if need_note else optional(data, "Ghi chú", 600)
                if action != "feedback":
                    completed = datetime.now(timezone.utc).isoformat() if status == "confirmed" else None
                    db.execute("UPDATE tasks SET status=?,completed_at=? WHERE id=?", (status, completed, task_id))
                event_id = db.execute("INSERT INTO task_events(task_id,user_id,action,note) VALUES(?,?,?,?)",
                                      (task_id, uid, action, note)).lastrowid
                if action == "submit":
                    for recipient in {rev_uid, team_lead_id(db, tid)} - {None, uid}:
                        notify(db, tid, recipient, f"{user['name']} đã gửi duyệt việc “{task['title']}”.")
                elif action == "approve":
                    if task["assignee"] and task["assignee"] != uid:
                        notify(db, tid, task["assignee"], f"Việc “{task['title']}” đã được {user['name']} xác nhận.")
                    for item in rows(db, """SELECT t.assignee,t.title FROM tasks t JOIN members m
                                           ON m.team_id=t.team_id AND m.user_id=t.assignee
                                           WHERE t.depends_on=? AND t.status IN ('todo','in_progress','changes_requested','blocked')""", task_id):
                        notify(db, tid, item["assignee"], f"Đến lượt bạn làm việc “{item['title']}”.")
                elif action == "return":
                    notify(db, tid, task["assignee"], f"Việc “{task['title']}” cần chỉnh sửa: {note[:120]}")
                elif action == "block":
                    lead_id = team_lead_id(db, tid)
                    if lead_id and lead_id != uid:
                        notify(db, tid, lead_id, f"{user['name']} báo bị chặn ở việc “{task['title']}”.")
                elif action == "feedback":
                    if task["assignee"] and task["assignee"] != uid:
                        notify(db, tid, task["assignee"], f"{user['name']} đã phản hồi việc “{task['title']}”.")
                link = web_link(data, "Link bằng chứng")
                if data.get("file") is not None or link:
                    evidence_id = db.execute("""INSERT INTO evidence(team_id,user_id,task_id,title,url,event_id)
                                                VALUES(?,?,?,?,?,?)""",
                                             (tid, uid, task_id, "Tài liệu kèm phản hồi", link, event_id)).lastrowid
                    if data.get("file") is not None:
                        add_attachment(db, evidence_id, data["file"])
        if path not in ("/api/report", "/api/report-vote"):
            invalidate_report_if_changed(db, tid)
        return {"ok": True}, None

    def state(self, db, user, code, team_id):
        invite = None
        if code:
            row = one(db, "SELECT id,name FROM teams WHERE invite=?", code)
            require(row, "Link mời không hợp lệ.", 404)
            invite = dict(row)
            invite["has_lead"] = bool(one(db,
                "SELECT 1 FROM members WHERE team_id=? AND role='lead'", row["id"]))
        result = {"user": dict(user) if user else None, "invitation": invite, "teams": [], "team": None,
                  "services": {"ai": ai_configured(),
                               "ai_providers": {"blue": blue_configured(), "openrouter": openrouter_configured()},
                               "mail": mail_configured(),
                               "project_upload": project_policy()}}
        if not user:
            return result
        uid = user["id"]
        result["notifications"] = rows(db, """SELECT n.id,n.team_id,n.message,n.created_at,n.read_at,t.name AS team_name
                                            FROM notifications n JOIN teams t ON t.id=n.team_id
                                            JOIN members m ON m.team_id=n.team_id AND m.user_id=n.user_id
                                            WHERE n.user_id=? ORDER BY n.id DESC LIMIT 40""", uid)
        result["teams"] = [dict(row) for row in db.execute(
            """SELECT t.id,t.name,t.description,t.due,m.role FROM teams t JOIN members m ON m.team_id=t.id
               WHERE m.user_id=? ORDER BY t.id DESC""", (uid,))]
        if not team_id and result["teams"]:
            team_id = str(result["teams"][0]["id"])
        if team_id:
            team = one(db, """SELECT t.*,m.role FROM teams t JOIN members m ON m.team_id=t.id
                         WHERE t.id=? AND m.user_id=?""", team_id, uid)
            if team:
                content = team_content(db, team["id"])
                result["team"] = {
                    "id": team["id"], "name": team["name"],
                    "description": team["description"], "due": team["due"],
                    "role": team["role"],
                    "invite": team["invite"] if team["role"] == "lead" or not any(m["role"] == "lead" for m in content["members"]) and team["creator_id"] == uid else None,
                    **content, "documents": source_list(db, team["id"], uid), "upload_revision": team["upload_revision"],
                    "report": report_state(db, team["id"], uid, content),
                    "events": rows(db, """SELECT e.id,e.task_id,e.user_id,e.action,e.note,e.created_at,u.name,t.title AS task_title
                                          FROM task_events e
                                          JOIN tasks t ON t.id=e.task_id JOIN users u ON u.id=e.user_id
                                          WHERE t.team_id=? ORDER BY e.id DESC LIMIT 80""", team["id"]),
                }
        return result


def initialize_database(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as db:
        db.executescript(SCHEMA)
        for table, name, definition in (
            ("users", "email", "TEXT NOT NULL DEFAULT ''"),
            ("users", "email_verified", "INTEGER NOT NULL DEFAULT 0"),
            ("users", "avatar", "TEXT NOT NULL DEFAULT ''"),
            ("teams", "description", "TEXT NOT NULL DEFAULT ''"),
            ("teams", "due", "TEXT NOT NULL DEFAULT ''"),
            ("tasks", "reviewer", "INTEGER REFERENCES users(id)"),
            ("tasks", "scope", "TEXT NOT NULL DEFAULT ''"),
            ("tasks", "description", "TEXT NOT NULL DEFAULT ''"),
            ("tasks", "due", "TEXT NOT NULL DEFAULT ''"),
            ("tasks", "weight", "INTEGER NOT NULL DEFAULT 1"),
            ("tasks", "completed_at", "TEXT"),
            ("tasks", "source", "TEXT NOT NULL DEFAULT ''"),
            ("tasks", "depends_on", "INTEGER REFERENCES tasks(id)"),
            ("tasks", "parent_id", "INTEGER REFERENCES tasks(id)"),
            ("tasks", "source_document_id", "INTEGER REFERENCES source_documents(id)"),
            ("tasks", "step_order", "INTEGER NOT NULL DEFAULT 0"),
            ("teams", "upload_revision", "INTEGER NOT NULL DEFAULT 0"),
            ("source_documents", "archived", "INTEGER NOT NULL DEFAULT 0"),
            ("reports", "invalidated", "INTEGER NOT NULL DEFAULT 0"),
            ("evidence", "event_id", "INTEGER REFERENCES task_events(id)"),
            ("evidence", "created_at", "TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP"),
        ):
            if name not in {column[1] for column in db.execute(f"PRAGMA table_info({table})")}:
                db.execute(f"ALTER TABLE {table} ADD COLUMN {name} {definition}")
        db.execute("CREATE INDEX IF NOT EXISTS task_children ON tasks(parent_id)")
        db.execute("UPDATE tasks SET step_order=id WHERE step_order=0")
        db.execute("CREATE INDEX IF NOT EXISTS task_submission_events ON task_events(task_id,action,id)")
        db.commit()


def seed_demo(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        if one(db, "SELECT 1 FROM users LIMIT 1") or one(db, "SELECT 1 FROM teams LIMIT 1"):
            return

        today = date.today()
        users = {}
        for username, name, role in (("demo_khanh", "Khánh", "lead"),
                                     ("demo_duy", "Duy", "member"), ("demo_mai", "Mai", "member")):
            salt = secrets.token_hex(16)
            uid = db.execute("INSERT INTO users(name,username,salt,password,email) VALUES(?,?,?,?,?)",
                             (name, username, salt, password_hash("TeamPulse@123", salt),
                              username + "@example.invalid")).lastrowid
            users[username] = (uid, role)

        tid = db.execute("INSERT INTO teams(name,creator_id,invite,description,due) VALUES(?,?,?,?,?)",
                         ("Nhóm minh họa TeamPulse", users["demo_khanh"][0], secrets.token_urlsafe(24),
                          "Thử công việc cha–con, lịch deadline và quy trình duyệt.",
                          (today + timedelta(days=14)).isoformat())).lastrowid
        db.executemany("INSERT INTO members VALUES(?,?,?)",
                       ((tid, uid, role) for uid, role in users.values()))

        def add_task(title, owner, reviewer, days, status="todo", parent=None):
            due = (today + timedelta(days=days)).isoformat() if days is not None else ""
            return db.execute("""INSERT INTO tasks(team_id,title,assignee,reviewer,due,status,parent_id)
                                 VALUES(?,?,?,?,?,?,?)""",
                              (tid, title, users[owner][0], users[reviewer][0], due, status, parent)).lastrowid

        parent = add_task("Hoàn thiện báo cáo", "demo_khanh", "demo_duy", 7, "in_progress")
        waiting = add_task("Tổng hợp kết quả khảo sát", "demo_mai", "demo_khanh", 2, "in_review", parent)
        add_task("Viết phần kết luận", "demo_duy", "demo_khanh", 5, parent=parent)
        add_task("Rà soát tài liệu tham khảo", "demo_duy", "demo_mai", -1, "in_progress")
        add_task("Chuẩn bị vòng thử tiếp theo", "demo_khanh", "demo_duy", None)
        db.execute("INSERT INTO task_events(task_id,user_id,action,note,created_at) VALUES(?,?,'submit',?,?)",
                   (waiting, users["demo_mai"][0], "Dữ liệu minh họa thời gian chờ duyệt.",
                    (datetime.now(timezone.utc) - timedelta(hours=50)).isoformat()))


def main():
    load_env(ROOT / ".env")
    parser = argparse.ArgumentParser(description="TeamPulse Merged Demo")
    parser.add_argument("--port", type=int, default=8767)
    parser.add_argument("--db", type=Path)
    parser.add_argument("--sample", action="store_true", help="Chạy với nhóm và tài khoản minh họa.")
    args = parser.parse_args()
    db_name = "teampulse_demo.sqlite3" if args.sample else "teampulse_merged.sqlite3"
    database = args.db or ROOT / "data" / db_name
    initialize_database(database)
    if args.sample:
        seed_demo(database)
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        server.database = database
        print(f"TeamPulse merged: http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
