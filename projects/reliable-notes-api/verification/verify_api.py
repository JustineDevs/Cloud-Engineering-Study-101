"""Terminal verification for the learner's first runnable service."""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from pathlib import Path

from app.server import create_server


class Verification(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.server = create_server(
            port=0,
            db_path=str(Path(self.temp_dir.name) / "verify.db"),
        )
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.temp_dir.cleanup()

    def request(self, method: str, path: str, body: dict | None = None):
        host, port = self.server.server_address
        connection = HTTPConnection(host, port, timeout=3)
        payload = json.dumps(body).encode() if body is not None else None
        connection.request(method, path, body=payload, headers={"Content-Type": "application/json"})
        response = connection.getresponse()
        raw = response.read()
        connection.close()
        return response.status, json.loads(raw) if raw else None

    def test_workflow(self) -> None:
        status, body = self.request("GET", "/health")
        self.assertEqual((status, body), (200, {"status": "ok"}))

        status, note = self.request(
            "POST", "/notes", {"title": "Verification", "content": "Pass"}
        )
        self.assertEqual(status, 201)
        status, fetched = self.request("GET", f"/notes/{note['id']}")
        self.assertEqual(status, 200)
        self.assertEqual(fetched["title"], "Verification")

        status, _ = self.request("POST", "/notes", {"title": ""})
        self.assertEqual(status, 400)
        status, _ = self.request("DELETE", f"/notes/{note['id']}")
        self.assertEqual(status, 204)


if __name__ == "__main__":
    unittest.main(verbosity=2)
