import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)
app.json.compact = False


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def index(path):
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)

    return jsonify(
        {
            "hostname": hostname,
            "ip": ip,
            "path": path,
            "pid": os.getpid(),
            "ppid": os.getppid(),
            "uid": os.getuid(),
        }
    )
