import os
import socket

from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return f"Hello from {socket.gethostname()}\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ["APP_PORT"]))
