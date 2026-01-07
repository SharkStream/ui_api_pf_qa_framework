# ui_api_pf_qa_framework
# Mock Server

This is a lightweight mock server for local testing. It exposes three endpoints and a simple token-based authentication scheme.

Endpoints
- `POST /login` - body JSON `{ "username": "admin", "password": "password123" }` returns `{ "token": "..." }` on success
- `GET /get/list` - protected; returns a list of items
- `GET /get/list/<id>` - protected; returns one item by id

Authentication
- Include header: `Authorization: Bearer <token>`
- Tokens are issued by `/login` and stored in-memory (expires after 1 hour)

Run (from project root)

1. Create and activate a virtualenv (or use your existing `env/`):

```bash
python3 -m venv env
source env/bin/activate
pip install -r server/requirements.txt
```

2. Run the server:

```bash
python server/app.py
```

3. Example requests:

Login:

```bash
curl -s -X POST http://localhost:6000/login -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password123"}'
```

Use returned token for protected endpoints:

```bash
curl -H "Authorization: Bearer <token>" http://localhost:6000/get/list
curl -H "Authorization: Bearer <token>" http://localhost:6000/get/list/1
```

Notes
- This is a simple in-memory mock — tokens and data are not persisted between runs.
