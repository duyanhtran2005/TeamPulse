import http.cookiejar
import base64
import json
import sqlite3
import sys
import tempfile
import threading
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import HTTPCookieProcessor, Request, build_opener

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import server


class PersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.database = Path(self.temp.name) / "test.sqlite3"
        server.initialize_database(self.database)
        server.seed_demo(self.database)
        self.http = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        self.http.database = self.database
        self.thread = threading.Thread(target=self.http.serve_forever, daemon=True)
        self.thread.start()
        self.client = build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))
        self.request("login", {"Tài khoản": "demo_khanh", "Mật khẩu": "TeamPulse@123"})

    def tearDown(self):
        self.http.shutdown()
        self.thread.join()
        self.http.server_close()
        self.temp.cleanup()

    def request(self, path, data=None, expected=200):
        request = Request(f"http://127.0.0.1:{self.http.server_port}/api/" + path,
                          data=json.dumps(data).encode() if data is not None else None,
                          headers={"Content-Type": "application/json"})
        try:
            response = self.client.open(request, timeout=5)
        except HTTPError as error:
            response = error
        with response:
            body = json.load(response)
            self.assertEqual(response.status, expected, body)
            return body

    def test_draft_survives_login_and_is_private(self):
        payload = {"fields": [{"id": "tf-title", "value": "Bản đang viết"}],
                   "files": [{"id": "ef-file", "files": [{"name": "sample.txt", "body": "dGVzdA=="}]}],
                   "updated": 1}
        self.request("draft", {"team": 1, "key": "task-form:::::", "draft": payload})
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_duy", "Mật khẩu": "TeamPulse@123"})
        self.assertIsNone(self.request("draft?team=1&key=task-form:::::")["draft"])
        self.request("draft?team=999&key=task-form:::::", expected=403)
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_khanh", "Mật khẩu": "TeamPulse@123"})
        self.assertEqual(self.request("draft?team=1&key=task-form:::::")["draft"], payload)
        with closing(sqlite3.connect(self.database)) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM saved_drafts").fetchone()[0], 1)
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        self.request("draft", {"team": 1, "key": "task-form:::::", "delete": True})
        self.assertIsNone(self.request("draft?team=1&key=task-form:::::")["draft"])

    def test_ai_result_history_survives_and_is_private(self):
        result = {"tasks": [{"title": "Thu thập dữ liệu", "description": "Mục tiêu: lấy bình luận. Hướng làm: nhập CSV. Bàn giao: bộ dữ liệu sạch."}]}
        with patch.object(server, "ai_configured", return_value=True), patch.object(server.Suggestion, "generate", return_value=result):
            self.request("suggest", {"team": 1, "note": "Xây dựng ứng dụng phân tích bình luận."})
        history = self.request("ai-history?team=1&kind=suggestion")["items"]
        self.assertEqual(history[0]["result"], result)
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_duy", "Mật khẩu": "TeamPulse@123"})
        self.assertEqual(self.request("ai-history?team=1&kind=suggestion")["items"], [])

    def test_sources_versions_and_download_survive_ai_failure(self):
        def file(text):
            return {"name": "assignment.txt", "body": base64.b64encode(text.encode()).decode()}
        first = self.request("documents", {"team": 1, "files": [file("Build a comments dashboard.")]})
        first_id = first["document_ids"][0]
        duplicate = self.request("documents", {"team": 1, "files": [file("Build a comments dashboard.")]})
        self.assertEqual(duplicate["document_ids"], [first_id])
        second = self.request("documents", {"team": 1, "files": [file("Build a comments dashboard with charts.")]})
        self.assertEqual(len(second["documents"]), 2)
        self.assertEqual(sum(doc["active"] for doc in second["documents"]), 1)
        with self.client.open(f"http://127.0.0.1:{self.http.server_port}/api/source-file/{first_id}") as response:
            self.assertEqual(response.read(), b"Build a comments dashboard.")
        with patch.object(server, "ai_configured", return_value=True), patch.object(
                server.Suggestion, "generate", side_effect=server.ServiceError("Provider unavailable")):
            self.request("suggest", {"team": 1, "files": [
                {"name": "extra.txt", "body": base64.b64encode(b"Add a report feature.").decode()}]}, expected=502)
        self.assertEqual(len(self.request("documents?team=1")["documents"]), 3)
        self.request("documents?team=999", expected=403)

    def test_saved_sources_task_provenance_and_group_boundary(self):
        uploaded = self.request("documents", {"team": 1, "files": [
            {"name": "assignment.txt", "body": base64.b64encode(b"Build a comments dashboard.").decode()}]})
        doc_id = uploaded["document_ids"][0]
        def reply(request):
            return {"tasks": [{"title": "Dashboard", "description": "Build a dashboard.",
                               "source": next(iter(request.source_documents))}]}
        with patch.object(server, "ai_configured", return_value=True), patch.object(server.Suggestion, "generate", reply):
            result = self.request("suggest", {"team": 1, "document_ids": [doc_id]})
        self.assertEqual(result["tasks"][0]["source_document_id"], doc_id)
        self.request("tasks-batch", {"team": 1, "tasks": result["tasks"]})
        state = self.request("state?team=1")
        self.assertEqual(state["team"]["tasks"][-1]["source_document_id"], doc_id)
        other = self.request("teams", {"Tên nhóm": "Another project", "tasks": []})["team"]
        self.request("tasks-batch", {"team": other, "tasks": result["tasks"]}, expected=403)
        with patch.object(server, "ai_configured", return_value=True):
            self.request("suggest", {"team": other, "document_ids": [doc_id]}, expected=404)

    def test_ordered_workflow_and_lead_approval_with_other_reviewer(self):
        tid = self.request("teams", {"Tên nhóm": "Ordered workflow", "tasks": []})["team"]
        with closing(sqlite3.connect(self.database)) as db, db:
            db.executemany("INSERT INTO members VALUES(?,?,'member')", [(tid, 2), (tid, 3)])
        self.request("tasks-batch", {"team": tid, "sequential": True,
                                     "tasks": [{"title": "Collect"}, {"title": "Analyze"}]})
        tasks = self.request(f"state?team={tid}")["team"]["tasks"]
        first, second = tasks
        self.assertIsNone(first["depends_on"])
        self.assertEqual(second["depends_on"], first["id"])
        self.request("workflow-order", {"team": tid, "task_ids": [first["id"], second["id"]]})
        for task in tasks:
            self.request("assign", {"team": tid, "task": task["id"], "assignee": 2, "reviewer": 3})
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_duy", "Mật khẩu": "TeamPulse@123"})
        self.request("review", {"team": tid, "task": second["id"], "action": "start"}, expected=409)
        self.request("review", {"team": tid, "task": second["id"], "action": "submit"}, expected=409)
        self.request("review", {"team": tid, "task": first["id"], "action": "start"})
        self.request("review", {"team": tid, "task": first["id"], "action": "submit"})
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_khanh", "Mật khẩu": "TeamPulse@123"})
        state = self.request(f"state?team={tid}")
        self.assertTrue(any("Collect" in note["message"] for note in state["notifications"]))
        with closing(sqlite3.connect(self.database)) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM notifications WHERE team_id=? AND user_id=3", (tid,)).fetchone()[0], 1)
        self.request("review", {"team": tid, "task": first["id"], "action": "approve"})
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_duy", "Mật khẩu": "TeamPulse@123"})
        self.request("review", {"team": tid, "task": second["id"], "action": "start"})

    def test_folder_library_keeps_more_than_ai_context_limit(self):
        files = [{"path": f"docs/part-{index}.md", "body": base64.b64encode(
            f"Project documentation chapter {index}.".encode()).decode()} for index in range(30)]
        saved = self.request("documents", {"team": 1, "project": True, "files": files})
        self.assertEqual(len(saved["documents"]), 30)
        self.assertEqual(len(saved["document_ids"]), 30)

    def test_remove_and_restore_source_preserves_task_reference(self):
        payload = {"team": 1, "files": [{"name": "assignment.txt", "body": base64.b64encode(b"Build a dashboard.").decode()}]}
        saved = self.request("documents", payload)
        doc_id = saved["document_ids"][0]
        self.request("tasks-batch", {"team": 1, "tasks": [{"title": "Use source", "source_document_id": doc_id}]})
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_duy", "Mật khẩu": "TeamPulse@123"})
        self.request("document-remove", {"team": 1, "document": doc_id}, expected=403)
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_khanh", "Mật khẩu": "TeamPulse@123"})
        self.request("document-remove", {"team": 1, "document": doc_id})
        self.assertEqual(self.request("documents?team=1")["documents"], [])
        self.assertEqual(self.request("state?team=1")["team"]["tasks"][-1]["source_document_id"], doc_id)
        with self.client.open(f"http://127.0.0.1:{self.http.server_port}/api/source-file/{doc_id}") as response:
            self.assertEqual(response.read(), b"Build a dashboard.")
        restored = self.request("documents", payload)
        self.assertEqual(restored["document_ids"], [doc_id])
        self.assertEqual(len(restored["documents"]), 1)
        self.assertEqual(restored["documents"][0]["active"], 1)

    def new_delete_group(self, count=3, sequential=True):
        tid = self.request("teams", {"Tên nhóm": "Delete workflow", "tasks": []})["team"]
        with closing(sqlite3.connect(self.database)) as db, db:
            db.execute("INSERT INTO members VALUES(?,2,'member')", (tid,))
        self.request("tasks-batch", {"team": tid, "sequential": sequential,
                                     "tasks": [{"title": f"Step {i}"} for i in range(count)]})
        return tid, self.request(f"state?team={tid}")["team"]["tasks"]

    def test_delete_middle_task_cleans_evidence_and_relinks_workflow(self):
        tid, (first, middle, last) = self.new_delete_group()
        saved = self.request("documents", {"team": tid, "files": [
            {"name": "spec.txt", "body": base64.b64encode(b"Build a dashboard.").decode()}]})
        doc_id = saved["document_ids"][0]
        with closing(sqlite3.connect(self.database)) as db, db:
            db.execute("UPDATE tasks SET status='confirmed',assignee=2 WHERE id=?", (first["id"],))
            db.execute("UPDATE tasks SET assignee=2,source_document_id=? WHERE id=?", (doc_id, middle["id"]))
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_duy", "Mật khẩu": "TeamPulse@123"})
        self.request("evidence", {"team": tid, "task": middle["id"], "Tên bằng chứng": "Fake file",
                                 "file": {"name": "proof.txt", "body": base64.b64encode(b"test evidence").decode()}})
        self.request("tasks-delete", {"team": tid, "task_ids": [middle["id"]]}, expected=403)
        self.request("logout", {})
        self.request("login", {"Tài khoản": "demo_khanh", "Mật khẩu": "TeamPulse@123"})
        self.request("review", {"team": tid, "task": middle["id"], "action": "feedback", "Ghi chú": "Review attachment",
                               "file": {"name": "feedback.txt", "body": base64.b64encode(b"feedback").decode()}})
        self.request("report", {"team": tid})
        result = self.request("tasks-delete", {"team": tid, "task_ids": [middle["id"]]})
        self.assertEqual(result["deleted"], 1)
        self.assertEqual(result["attachments_deleted"], 2)
        self.assertEqual(result["links_updated"], 1)
        state = self.request(f"state?team={tid}")["team"]
        self.assertEqual([task["id"] for task in state["tasks"]], [first["id"], last["id"]])
        self.assertEqual(state["tasks"][1]["depends_on"], first["id"])
        self.assertTrue(state["report"]["stale"])
        self.assertEqual(len(state["documents"]), 1)
        self.assertEqual(state["evidence"], [])
        with closing(sqlite3.connect(self.database)) as db:
            self.assertFalse(db.execute("PRAGMA foreign_key_check").fetchall())
            self.assertEqual(db.execute("SELECT count(*) FROM task_events WHERE task_id=?", (middle["id"],)).fetchone()[0], 0)

    def test_delete_validation_is_atomic_and_all_uses_exact_snapshot(self):
        tid, tasks = self.new_delete_group(2)
        ids = [task["id"] for task in tasks]
        other = self.request("state?team=1")["team"]["tasks"][0]["id"]
        for bad in ([], [True], [ids[0], ids[0]]):
            self.request("tasks-delete", {"team": tid, "task_ids": bad}, expected=400)
        self.request("tasks-delete", {"team": tid, "task_ids": [ids[0], other]}, expected=409)
        self.request("tasks-delete", {"team": tid, "task_ids": [ids[0]], "all": True}, expected=409)
        self.assertEqual(len(self.request(f"state?team={tid}")["team"]["tasks"]), 2)
        self.request("tasks-batch", {"team": tid, "tasks": [{"title": "Added after confirmation"}]})
        self.request("tasks-delete", {"team": tid, "task_ids": ids, "all": True}, expected=409)
        current = self.request(f"state?team={tid}")["team"]["tasks"]
        self.request("tasks-delete", {"team": tid, "task_ids": [task["id"] for task in current], "all": True})
        self.assertEqual(self.request(f"state?team={tid}")["team"]["tasks"], [])
        self.assertTrue(self.request("state?team=1")["team"]["tasks"])

    def test_delete_multiple_steps_bridges_chain_and_parent_promotes_child(self):
        tid, tasks = self.new_delete_group(4)
        self.request("tasks-delete", {"team": tid, "task_ids": [tasks[1]["id"], tasks[2]["id"]]})
        remaining = self.request(f"state?team={tid}")["team"]["tasks"]
        self.assertEqual(remaining[1]["depends_on"], remaining[0]["id"])
        self.request("tasks-delete", {"team": tid, "task_ids": [tasks[0]["id"]]})
        self.assertIsNone(self.request(f"state?team={tid}")["team"]["tasks"][0]["depends_on"])
        tid, (grandparent, parent, child) = self.new_delete_group(sequential=False)
        with closing(sqlite3.connect(self.database)) as db, db:
            db.execute("UPDATE tasks SET parent_id=? WHERE id=?", (grandparent["id"], parent["id"]))
            db.execute("UPDATE tasks SET parent_id=? WHERE id=?", (parent["id"], child["id"]))
        self.request("tasks-delete", {"team": tid, "task_ids": [parent["id"]]})
        remaining = self.request(f"state?team={tid}")["team"]["tasks"]
        self.assertEqual(remaining[1]["parent_id"], grandparent["id"])
