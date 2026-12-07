"""Small, inspectable Notes API for the Cloud Engineering 101 course."""

from __future__ import annotations

import json
import logging
import os
import sqlite3
import time
import uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock
from typing import Any
from urllib.parse import urlparse


LOGGER = logging.getLogger("reliable-notes-api")


class ValidationError(ValueError):
    """Raised when a request body does not satisfy the API contract."""


class NotesStore:
    """SQLite-backed storage with one short-lived connection per operation."""

    def __init__(self, path: str) -> None:
        self.path = path
        self._lock = Lock()
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self) -> None:
        with self._lock, self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    @staticmethod
    def _as_dict(row: sqlite3.Row) -> dict[str, Any]:
        return dict(row)

    def list_notes(self) -> list[dict[str, Any]]:
        with self._lock, self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM notes ORDER BY id DESC"
            ).fetchall()
        return [self._as_dict(row) for row in rows]

    def get_note(self, note_id: int) -> dict[str, Any] | None:
        with self._lock, self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM notes WHERE id = ?", (note_id,)
            ).fetchone()
        return self._as_dict(row) if row else None

    def create_note(self, title: str, content: str) -> dict[str, Any]:
        with self._lock, self._connect() as connection:
            cursor = connection.execute(
                "INSERT INTO notes (title, content) VALUES (?, ?)",
                (title, content),
            )
            note_id = cursor.lastrowid
        note = self.get_note(int(note_id))
        if note is None:
            raise RuntimeError("created note could not be read back")
        return note

    def update_note(self, note_id: int, changes: dict[str, str]) -> dict[str, Any] | None:
        assignments = ", ".join(f"{field} = ?" for field in changes)
        values = [changes[field] for field in changes]
        values.append(note_id)
        with self._lock, self._connect() as connection:
            cursor = connection.execute(
                f"UPDATE notes SET {assignments}, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                values,
            )
            if cursor.rowcount == 0:
                return None
        return self.get_note(note_id)

    def delete_note(self, note_id: int) -> bool:
        with self._lock, self._connect() as connection:
            cursor = connection.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        return cursor.rowcount == 1


class Metrics:
    """Small in-process counters used to teach observability."""

    def __init__(self) -> None:
        self._lock = Lock()
        self.requests = 0
        self.errors = 0

    def record(self, status: int) -> None:
        with self._lock:
            self.requests += 1
            if status >= 400:
                self.errors += 1

    def render(self) -> str:
        with self._lock:
            return (
                "# TYPE notes_api_requests_total counter\n"
                f"notes_api_requests_total {self.requests}\n"
                "# TYPE notes_api_errors_total counter\n"
                f"notes_api_errors_total {self.errors}\n"
            )


def validate_note_payload(payload: Any, *, partial: bool = False) -> dict[str, str]:
    if not isinstance(payload, dict):
        raise ValidationError("request body must be a JSON object")
    allowed = {"title", "content"}
    unknown = set(payload) - allowed
    if unknown:
        raise ValidationError(f"unknown fields: {', '.join(sorted(unknown))}")
    if not partial and set(payload) != allowed:
        raise ValidationError("title and content are required")
    if partial and not payload:
        raise ValidationError("at least one field is required")

    result: dict[str, str] = {}
    for field in allowed.intersection(payload):
        value = payload[field]
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(f"{field} must be a non-empty string")
        limit = 200 if field == "title" else 10_000
        if len(value) > limit:
            raise ValidationError(f"{field} must be at most {limit} characters")
        result[field] = value.strip()
    return result


def make_handler(store: NotesStore, metrics: Metrics) -> type[BaseHTTPRequestHandler]:
    class NotesHandler(BaseHTTPRequestHandler):
        server_version = "ReliableNotes/1.0"

        def _request_id(self) -> str:
            supplied = self.headers.get("X-Request-ID", "").strip()
            return supplied[:100] or str(uuid.uuid4())

        def _send_json(self, status: int, body: Any, request_id: str) -> None:
            data = json.dumps(body, separators=(",", ":")).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Request-ID", request_id)
            self.end_headers()
            self.wfile.write(data)

        def _send_empty(self, status: int, request_id: str) -> None:
            self.send_response(status)
            self.send_header("Content-Length", "0")
            self.send_header("X-Request-ID", request_id)
            self.end_headers()

        def _read_json(self) -> Any:
            length = int(self.headers.get("Content-Length", "0"))
            if length > 1_048_576:
                raise ValidationError("request body is too large")
            raw = self.rfile.read(length)
            try:
                return json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                raise ValidationError("request body must be valid JSON") from error

        def _note_id(self, path: str) -> int | None:
            parts = path.strip("/").split("/")
            if len(parts) != 2 or parts[0] != "notes":
                return None
            try:
                return int(parts[1])
            except ValueError:
                return None

        def _finish(self, status: int, request_id: str) -> None:
            metrics.record(status)
            LOGGER.info(
                "request_id=%s method=%s path=%s status=%s duration_ms=%d",
                request_id,
                self.command,
                self.path,
                status,
                0,
            )

        def _handle(self, method: str) -> None:
            started = time.monotonic()
            request_id = self._request_id()
            path = urlparse(self.path).path
            status = HTTPStatus.OK
            try:
                if method == "GET" and path == "/health":
                    self._send_json(HTTPStatus.OK, {"status": "ok"}, request_id)
                elif method == "GET" and path == "/metrics":
                    body = metrics.render().encode("utf-8")
                    self.send_response(HTTPStatus.OK)
                    self.send_header("Content-Type", "text/plain; version=0.0.4")
                    self.send_header("Content-Length", str(len(body)))
                    self.send_header("X-Request-ID", request_id)
                    self.end_headers()
                    self.wfile.write(body)
                elif method == "GET" and path == "/notes":
                    self._send_json(HTTPStatus.OK, {"notes": store.list_notes()}, request_id)
                elif method == "POST" and path == "/notes":
                    note = validate_note_payload(self._read_json())
                    self._send_json(HTTPStatus.CREATED, store.create_note(**note), request_id)
                    status = HTTPStatus.CREATED
                elif method == "GET" and self._note_id(path) is not None:
                    note = store.get_note(self._note_id(path) or 0)
                    if note is None:
                        raise LookupError("note not found")
                    self._send_json(HTTPStatus.OK, note, request_id)
                elif method == "PATCH" and self._note_id(path) is not None:
                    note = validate_note_payload(self._read_json(), partial=True)
                    updated = store.update_note(self._note_id(path) or 0, note)
                    if updated is None:
                        raise LookupError("note not found")
                    self._send_json(HTTPStatus.OK, updated, request_id)
                elif method == "DELETE" and self._note_id(path) is not None:
                    if not store.delete_note(self._note_id(path) or 0):
                        raise LookupError("note not found")
                    self._send_empty(HTTPStatus.NO_CONTENT, request_id)
                    status = HTTPStatus.NO_CONTENT
                else:
                    raise LookupError("route not found")
            except ValidationError as error:
                status = HTTPStatus.BAD_REQUEST
                self._send_json(status, {"error": str(error)}, request_id)
            except LookupError as error:
                status = HTTPStatus.NOT_FOUND
                self._send_json(status, {"error": str(error)}, request_id)
            except Exception:
                status = HTTPStatus.INTERNAL_SERVER_ERROR
                LOGGER.exception("request_id=%s unexpected failure", request_id)
                self._send_json(status, {"error": "internal server error"}, request_id)
            finally:
                metrics.record(int(status))
                duration_ms = int((time.monotonic() - started) * 1000)
                LOGGER.info(
                    "request_id=%s method=%s path=%s status=%s duration_ms=%s",
                    request_id,
                    method,
                    path,
                    status,
                    duration_ms,
                )

        def do_GET(self) -> None:  # noqa: N802
            self._handle("GET")

        def do_POST(self) -> None:  # noqa: N802
            self._handle("POST")

        def do_PATCH(self) -> None:  # noqa: N802
            self._handle("PATCH")

        def do_DELETE(self) -> None:  # noqa: N802
            self._handle("DELETE")

        def log_message(self, format: str, *args: Any) -> None:
            return

    return NotesHandler


def create_server(host: str = "127.0.0.1", port: int = 8000, db_path: str = "notes.db") -> ThreadingHTTPServer:
    store = NotesStore(db_path)
    metrics = Metrics()
    return ThreadingHTTPServer((host, port), make_handler(store, metrics))


def main() -> None:
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
    server = create_server(
        host=os.getenv("NOTES_HOST", "127.0.0.1"),
        port=int(os.getenv("NOTES_PORT", "8000")),
        db_path=os.getenv("NOTES_DB_PATH", "notes.db"),
    )
    LOGGER.info("listening on http://%s:%s", *server.server_address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        LOGGER.info("shutting down")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
