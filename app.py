import os
import socket

from datetime import datetime

from flask import Flask, jsonify

app = Flask(__name__)
app.json.compact = False


def process_uptime() -> int:
    now = int(datetime.now().strftime("%s"))
    process_start_time = int(os.stat("/proc/self").st_ctime)
    return now - process_start_time


@app.route("/")
def index():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)

    return jsonify(
        {
            "hostname": hostname,
            "ip": ip,
            "uptime": process_uptime(),
            "pid": os.getpid(),
            "ppid": os.getppid(),
            "uid": os.getuid(),
        }
    )


@app.route("/livez")
def live():
    max_uptime = int(os.getenv("MAX_UPTIME", 0))
    if max_uptime > 0 and process_uptime() > max_uptime:
        return jsonify({"error": "uptime exceeded"}), 500
    else:
        return jsonify({})


@app.route("/readyz")
def ready():
    return jsonify({})
