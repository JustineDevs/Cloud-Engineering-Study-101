from __future__ import annotations

import json
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from pathlib import Path

from app.server import create_server


class NotesApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        database = str(Path(self.temp_dir.name) / "test.db")
        self.server = create_server(port=0, db_path=database)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.host, self.port = self.server.server_address

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.temp_dir.cleanup()

    def request(self, method: str, path: str, body: dict | None = None):
        connection = HTTPConnection(self.host, self.port, timeout=3)
        encoded = json.dumps(body).encode() if body is not None else None
        headers = {"Content-Type": "application/json", "X-Request-ID": "test-request"}
        connection.request(method, path, body=encoded, headers=headers)
        response = connection.getresponse()
        raw = response.read()
        connection.close()
        content_type = dict(response.getheaders()).get("Content-Type", "")
        parsed = raw.decode() if raw and "text/plain" in content_type else (json.loads(raw) if raw else None)
        return response.status, response.getheaders(), parsed

    def test_health_and_request_id(self) -> None:
        status, headers, body = self.request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, {"status": "ok"})
        self.assertIn(("X-Request-ID", "test-request"), headers)

    def test_crud_lifecycle(self) -> None:
        status, _, note = self.request(
            "POST", "/notes", {"title": "First", "content": "Practice"}
        )
        self.assertEqual(status, 201)
        note_id = note["id"]

        status, _, listing = self.request("GET", "/notes")
        self.assertEqual(status, 200)
        self.assertEqual(listing["notes"][0]["id"], note_id)

        status, _, updated = self.request(
            "PATCH", f"/notes/{note_id}", {"content": "Verify"}
        )
        self.assertEqual(status, 200)
        self.assertEqual(updated["content"], "Verify")

        status, _, _ = self.request("DELETE", f"/notes/{note_id}")
        self.assertEqual(status, 204)

        status, _, _ = self.request("GET", f"/notes/{note_id}")
        self.assertEqual(status, 404)

    def test_invalid_input_and_missing_routes(self) -> None:
        status, _, body = self.request("POST", "/notes", {"title": ""})
        self.assertEqual(status, 400)
        self.assertIn("error", body)

        status, _, _ = self.request("GET", "/does-not-exist")
        self.assertEqual(status, 404)

    def test_metrics_are_available(self) -> None:
        self.request("GET", "/health")
        status, headers, body = self.request("GET", "/metrics")
        self.assertEqual(status, 200)
        self.assertTrue(any(name == "Content-Type" and "text/plain" in value for name, value in headers))
        self.assertIn("notes_api_requests_total", body if isinstance(body, str) else "")


if __name__ == "__main__":
    unittest.main()
