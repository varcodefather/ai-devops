# Task: add an application health check

Extend this small service so its application state can be checked independently from its home page. Make and verify changes in the app, tests, and Docker image.

## Requirements

1. Add `GET /healthz`. Return HTTP 200, `Content-Type: application/json`, and JSON object `{"status":"ok"}`.
2. Keep `GET /` as the existing branded HTML page.
3. Keep unknown paths returning HTTP 404.
4. Add a `unittest` case for `/healthz` that checks status, content type, and decoded JSON value. Keep both existing tests passing.
5. Add a Docker `HEALTHCHECK` to the Dockerfile. Use Python's standard-library `urllib` to request `http://127.0.0.1:8000/healthz` with a short timeout. Add no packages.
6. Build and run the image, check `/`, `/healthz`, and one unknown path through host port `18092`, then inspect container health until it reports `healthy`.

Keep the change focused. Do not change the app's port, add a framework, or add unrelated endpoints. Inspect the diff and test results before finishing.
