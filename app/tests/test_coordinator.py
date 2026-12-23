import http.cookiejar
import json
import os
import sqlite3
import sys
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import HTTPCookieProcessor, Request, build_opener

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import coordinator
import server


def model_reply(url, payload, timeout):
    context = json.loads(payload["messages"][1]["content"])
    return {"choices": [{"finish_reason": "stop", "message": {"content": json.dumps({
        "summary": "Nhóm cần xử lý các điểm nghẽn.",
        "priorities": [{"task_id": task["task_id"], "reason": "Cần theo dõi tình trạng bàn giao.",
                        "next_step": "Mở công việc để xem chi tiết."} for task in context["priorities"]],
    })}}]}


class CoordinationTests(unittest.TestCase):
    def setUp(self):
        coordinator._cache.clear()
        coordinator._inflight.clear()
        self.temp = tempfile.TemporaryDirectory()
        self.database = Path(self.temp.name) / "test.sqlite3"
        server.initialize_database(self.database)
        server.seed_demo(self.database)
        self.env = patch.dict(os.environ, {"BLUE_LLM_KEY": "test-only"})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.temp.cleanup()

    def tasks(self):
        with closing(sqlite3.connect(self.database)) as db:
            db.row_factory = sqlite3.Row
            return server.team_content(db, 1)["tasks"]

    def test_priority_order_and_bounded_payload(self):
        tasks = self.tasks()
        # Stable dates make the ranking independent of the day of the test.
        for task in tasks:
            task["due"] = ""
            task["submitted_at"] = None
        tasks[1]["submitted_at"] = "2026-12-01 00:00:00"
        tasks[3]["due"] = "2026-12-01"
        context = coordinator.planning_context(tasks, datetime(2026, 12, 5, tzinfo=timezone.utc))
        self.assertEqual([task["task_id"] for task in context["priorities"][:2]],
                         [tasks[3]["id"], tasks[1]["id"]])
        self.assertEqual(len(context["priorities"]), 3)
        self.assertNotIn("email", json.dumps(context))

    def test_cache_invalidation_and_one_call(self):
        tasks = self.tasks()
        with patch.object(coordinator, "blue_request", side_effect=model_reply) as call:
            self.assertFalse(coordinator.Coordination(self.database, 1, tasks).generate()["cached"])
            self.assertTrue(coordinator.Coordination(self.database, 1, tasks).generate()["cached"])
            self.assertEqual(call.call_count, 1)
            tasks[0]["title"] = "Changed task"
            coordinator.Coordination(self.database, 1, tasks).generate()
            self.assertEqual(call.call_count, 2)
            self.assertEqual(call.call_args.args[1]["model"], "gemini-3.8-flash")
            self.assertEqual(call.call_args.args[1]["max_tokens"], 2048)

    def test_invalid_response_not_cached_and_empty_group(self):
        with patch.object(coordinator, "blue_request", return_value={"choices": []}) as call:
            with self.assertRaises(coordinator.ServiceError):
                coordinator.Coordination(self.database, 1, self.tasks()).generate()
            self.assertEqual(call.call_count, 1)
            self.assertFalse(coordinator._cache)
        with patch.object(coordinator, "blue_request") as call:
            self.assertEqual(coordinator.Coordination(self.database, 1, []).generate()["priorities"], [])
            call.assert_not_called()

    def test_truncated_response_rejected_without_retry(self):
        truncated = {"choices": [{"finish_reason": "length", "message": {"content": '{"summary":'}}]}
        with patch.object(coordinator, "blue_request", return_value=truncated) as call:
            with self.assertRaises(coordinator.ServiceError):
                coordinator.Coordination(self.database, 1, self.tasks()).generate()
            self.assertEqual(call.call_count, 1)
            self.assertFalse(coordinator._cache)

    def test_placeholder_key_is_not_ready(self):
        with patch.dict(os.environ, {"BLUE_LLM_KEY": "YOUR_KEY"}):
            with self.assertRaises(coordinator.ServiceError) as raised:
                coordinator.Coordination(self.database, 1, self.tasks()).generate()
            self.assertEqual(raised.exception.status, 503)

    def test_provider_failure_returns_rules_and_can_retry(self):
        request = coordinator.Coordination(self.database, 1, self.tasks(),
                                          [{"id": 7, "path": "assignment.txt", "text": "Build a dashboard."}])
        with patch.object(coordinator, "blue_request", side_effect=coordinator.ServiceError("Provider unavailable", 503)):
            result = request.generate()
        self.assertEqual(result["mode"], "rules")
        self.assertEqual(result["source_document_ids"], [7])
        self.assertFalse(coordinator._cache)
        with patch.object(coordinator, "blue_request", side_effect=model_reply) as call:
            retried = request.generate()
            self.assertEqual(call.call_count, 1)
            self.assertNotIn("mode", retried)
            sent = json.loads(call.call_args.args[1]["messages"][1]["content"])
            self.assertEqual(sent["documents"][0]["path"], "assignment.txt")

    def test_concurrent_requests_share_no_duplicate_call(self):
        entered, release = threading.Event(), threading.Event()

        def delayed_reply(*args, **kwargs):
            entered.set()
            release.wait(3)
            return model_reply(*args, **kwargs)

        request = coordinator.Coordination(self.database, 1, self.tasks())
        with patch.object(coordinator, "blue_request", side_effect=delayed_reply) as call:
            with ThreadPoolExecutor(max_workers=2) as pool:
                future = pool.submit(request.generate)
                self.assertTrue(entered.wait(2))
                try:
                    with self.assertRaises(coordinator.ServiceError) as raised:
                        request.generate()
                    self.assertEqual(raised.exception.status, 429)
                finally:
                    release.set()
                future.result()
            self.assertEqual(call.call_count, 1)

    def test_http_permissions_cooldown_and_read_only(self):
        httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        httpd.database = self.database
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        client = build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))
        base = f"http://127.0.0.1:{httpd.server_port}"

        def post(route, data):
            request = Request(base + "/api/" + route, data=json.dumps(data).encode(),
                              headers={"Content-Type": "application/json"})
            try:
                response = client.open(request, timeout=5)
            except HTTPError as error:
                response = error
            with response:
                return response.status, json.load(response)

        try:
            with patch.object(coordinator, "blue_request", side_effect=model_reply) as call:
                self.assertEqual(post("coordinate", {"team": 1})[0], 401)
                self.assertEqual(post("login", {"Tài khoản": "demo_khanh", "Mật khẩu": "TeamPulse@123"})[0], 200)
                self.assertEqual(post("coordinate", {"team": 999})[0], 403)
                before = self.tasks()
                status, body = post("coordinate", {"team": 1})
                self.assertEqual(status, 200)
                self.assertEqual(len(body["priorities"]), 3)
                self.assertEqual(self.tasks(), before)
                self.assertEqual(post("coordinate", {"team": 1})[0], 429)
                self.assertEqual(call.call_count, 1)
        finally:
            httpd.shutdown()
            thread.join()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
