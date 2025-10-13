import os
import socket
import subprocess

from datetime import datetime

from flask import Flask, jsonify, request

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


@app.route("/command", methods=["POST"])
def command():
    if isinstance(request.json, list):
        try:
            process = subprocess.run(
                request.json, capture_output=True, text=True, timeout=30
            )
            return jsonify(process.__dict__)
        except FileNotFoundError as e:
            return jsonify({"error": f"{e.strerror}: {e.filename}"})
    else:
        return jsonify({"error": "not json list"}), 400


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
