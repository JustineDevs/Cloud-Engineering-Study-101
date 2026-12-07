# Reliable Notes API

This is the small application used throughout Cloud Engineering 101. It is deliberately built with Python's standard library so the behavior is easy to inspect before adding AWS services.

## What it does

| Request | Purpose |
|---|---|
| `GET /health` | Confirm the service is running |
| `GET /notes` | List notes |
| `POST /notes` | Create a note |
| `GET /notes/{id}` | Read one note |
| `PATCH /notes/{id}` | Change a note |
| `DELETE /notes/{id}` | Delete a note |
| `GET /metrics` | View simple request counters |

The local version stores data in SQLite. It is a learning application, not a production-ready public service. Authentication, authorization, TLS, rate limiting, and managed storage are introduced later in the curriculum.

## Run it

```text
python3 -m app.server
```

In another terminal:

```text
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/notes \
  -H 'Content-Type: application/json' \
  -d '{"title":"First note","content":"Practice before adding AWS."}'
curl http://127.0.0.1:8000/notes
```

The default database is `notes.db`. Set `NOTES_DB_PATH` to use another file.

## Check it

```text
make verify
```

The check covers the health endpoint, CRUD behavior, invalid input, missing notes, request IDs, and metrics. It does not prove that the service is secure for public internet use.

## Learning evidence

For each change, record:

- what you expected;
- what you changed;
- the verification command and result;
- whether the result was local, Floci, or AWS-verified; and
- what you will try next.

See the [course activities](../../curriculum/activities/README.md) and [daily check-in template](../../notes/check-ins/TEMPLATE.md).
