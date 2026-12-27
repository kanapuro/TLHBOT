import os
from threading import Thread

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Bot is alive", 200


def start_healthcheck_server() -> None:
    port = int(os.getenv("PORT", "5000"))
    server = Thread(
        target=app.run,
        kwargs={
            "host": "0.0.0.0",
            "port": port,
            "threaded": True,
            "use_reloader": False,
        },
        name="healthcheck-server",
        daemon=True,
    )
    server.start()
