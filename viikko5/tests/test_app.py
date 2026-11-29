import os

os.environ.setdefault("FLASK_SECRET_KEY", "test-secret")
os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_NAME", "test")

import app


def test_health():
    client = app.app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_chat(monkeypatch):
    messages = []

    class FakeCursor:
        def execute(self, query, values=None):
            if query.strip().startswith("INSERT"):
                messages.append({
                    "role": values[1],
                    "content": values[2]
                })

        def fetchall(self):
            return messages.copy()

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def close(self):
            pass

    monkeypatch.setattr(app, "get_db", lambda: FakeConnection())
    monkeypatch.setattr(
        app, "ask_model", lambda prompt: "Hello! I am working."
    )

    client = app.app.test_client()

    response = client.post(
        "/",
        data={"message": "Hello"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert len(messages) == 2
    assert messages[0]["role"] == "user"
    assert messages[1]["role"] == "assistant"

def test_intentional_failure():
    assert False
