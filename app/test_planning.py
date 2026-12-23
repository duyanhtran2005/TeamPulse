"""Local integration tests. No .env, provider calls or user database required."""
import json
import sqlite3
import tempfile
import threading
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, build_opener, HTTPCookieProcessor, ProxyHandler

import integrations
import server


class PlanningTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "demo.sqlite3"
        server.initialize_database(self.path)
        server.seed_demo(self.path)
        http = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        http.database = self.path
        self.addCleanup(http.server_close)
        threading.Thread(target=http.serve_forever, args=(0.03,), daemon=True).start()
        self.addCleanup(http.shutdown)
        self.url = f"http://127.0.0.1:{http.server_port}/api/"
        self.clients = {}
        for name in ("khanh", "duy", "mai"):
            self.clients[name] = build_opener(ProxyHandler({}), HTTPCookieProcessor())
            self.api(name, "login", {"Tài khoản": "demo_" + name, "Mật khẩu": "TeamPulse@123"})

    def api(self, user, path, data=None, status=200):
        body = json.dumps(data).encode() if data is not None else None
        req = Request(self.url + path, body, {"Content-Type": "application/json"})
        try:
            response = self.clients[user].open(req, timeout=5)
        except HTTPError as error:
            response = error
        with response:
            result = json.load(response)
            self.assertEqual(response.code, status, result)
            return result

    def team(self, team=1):
        return self.api("khanh", f"state?team={team}")["team"]

    def act(self, user, task, action, status=200):
        self.api(user, "review", {"team": 1, "task": task, "action": action, "Ghi chú": "test"}, status)

    def test_nested_tasks_and_cycles(self):
        server.seed_demo(self.path)
        self.assertEqual(len(self.team()["tasks"]), 5)
        new = {"team": 1, "Tên việc": "Nested", "parent_id": 3}
        self.api("duy", "tasks", new, 403)
        self.api("khanh", "tasks", {**new, "depends_on": 1}, 400)
        self.assertEqual(len(self.team()["tasks"]), 5)
        self.api("khanh", "tasks", new)
        self.api("khanh", "task-details", {**new, "task": 1, "parent_id": 6}, 400)
        self.act("duy", 3, "submit", 409)
        self.act("khanh", 1, "cancel", 409)
        self.act("khanh", 6, "cancel")
        self.act("duy", 3, "submit")

    def test_review_and_evidence(self):
        self.act("khanh", 1, "submit", 409)
        old = self.team()["tasks"][1]["submitted_at"]
        self.act("khanh", 2, "return")
        self.api("mai", "evidence", {"team": 1, "task": 2, "Tên bằng chứng": "Summary",
                                    "Link bằng chứng": "https://example.org/report"})
        self.act("mai", 2, "submit")
        self.assertNotEqual(old, self.team()["tasks"][1]["submitted_at"])
        self.act("duy", 2, "approve", 403)
        self.act("khanh", 2, "approve")
        self.act("duy", 3, "submit")
        self.act("khanh", 3, "approve")
        self.act("khanh", 1, "submit")
        self.act("mai", 2, "reopen", 409)
        self.act("duy", 1, "approve")
        self.assertEqual(self.team()["tasks"][0]["status"], "confirmed")

    def test_legacy_report_and_reparenting(self):
        tid = self.api("khanh", "teams", {"Tên nhóm": "Legacy", "tasks": ["A", "B"]})["team"]
        self.api("duy", "join", {"invite": self.team(tid)["invite"]})
        with closing(sqlite3.connect(self.path)) as db, db:
            db.row_factory = sqlite3.Row
            content = server.team_content(db, tid)
            first, second = content["tasks"]
            db.execute("INSERT INTO task_events(task_id,user_id,action,note) VALUES(?,1,'submit','old')",
                       (first["id"],))
            for task in content["tasks"]:
                # Match snapshots made before planning/document metadata existed.
                for name in ("parent_id", "submitted_at", "step_order", "source_document_id"):
                    task.pop(name, None)
            legacy = json.dumps(content, ensure_ascii=False, sort_keys=True)
            rid = db.execute("INSERT INTO reports(team_id,version,snapshot) VALUES(?,1,?)",
                             (tid, legacy)).lastrowid
            db.execute("INSERT INTO report_votes VALUES(?,1,'confirm','')", (rid,))
        server.initialize_database(self.path)
        self.api("duy", "report-vote", {"team": tid, "version": 1, "decision": "confirm"})
        self.assertTrue(self.team(tid)["report"]["ready"])
        self.api("khanh", "report", {"team": tid}, 409)
        self.api("khanh", "task-details", {"team": tid, "task": second["id"],
                                          "Tên việc": "B", "parent_id": first["id"]})
        self.assertTrue(self.team(tid)["report"]["stale"])

    def test_suggestion_does_not_create_tasks(self):
        note = "Viết báo cáo tổng kết dự án"
        draft = {"title": "Báo cáo", "description": "Bản tổng kết", "document": 1, "evidence": note}
        chain = [("test", "offline")]
        with patch.object(server, "ai_configured", return_value=True), \
             patch.object(integrations, "scope_chain", return_value=chain), \
             patch.object(integrations, "task_chain", return_value=chain), \
             patch.object(server.Suggestion, "check_scope", return_value={1: note}), \
             patch.object(server.Suggestion, "structured", return_value={"tasks": [draft]}):
            response = self.api("khanh", "suggest", {"note": note})
        self.assertEqual(response["tasks"][0]["quote"], note)
        self.assertEqual(len(self.team()["tasks"]), 5)
