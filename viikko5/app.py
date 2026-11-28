import json
import os
import urllib.request
import uuid

import pymysql
from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session, url_for
from werkzeug.middleware.proxy_fix import ProxyFix

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ["FLASK_SECRET_KEY"]
app.wsgi_app = ProxyFix(app.wsgi_app, x_prefix=1)

MODEL = "smollm2:360m"
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"


def get_db():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


def ask_model(prompt):
    data = json.dumps({
        "model": MODEL,
        "prompt": "Vastaa suomeksi. Käytä selkeetä kieltä.\n.\n" +  prompt,
        "stream": False
    }).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(req, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["response"]


@app.route("/", methods=["GET", "POST"])
def chat():
    if "chat_id" not in session:
        session["chat_id"] = str(uuid.uuid4())

    chat_id = session["chat_id"]

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if message:
            connection = get_db()
            try:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO messages (chat_id, role, content) VALUES (%s, %s, %s)",
                        (chat_id, "user", message)
                    )

                    cursor.execute(
                        "SELECT role, content FROM messages WHERE chat_id = %s ORDER BY id",
                        (chat_id,)
                    )
                    history = cursor.fetchall()

                prompt = "\n".join(
                    f"{item['role']}: {item['content']}"
                    for item in history
                )
                prompt += "\nassistant:"

                answer = ask_model(prompt)

                with connection.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO messages (chat_id, role, content) VALUES (%s, %s, %s)",
                        (chat_id, "assistant", answer)
                    )
            finally:
                connection.close()

        return redirect(url_for("chat"))

    connection = get_db()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT role, content FROM messages WHERE chat_id = %s ORDER BY id",
                (chat_id,)
            )
            history = cursor.fetchall()
    finally:
        connection.close()

    return render_template("chat.html", history=history)


@app.route("/health")
def health():
    return {
        "status": "ok",
        "commit": os.environ.get("GITHUB_SHA", "development")
    }


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8002)
