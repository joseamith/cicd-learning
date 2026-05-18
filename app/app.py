from flask import Flask
import socket
from datetime import datetime

app = Flask(__name__)

VERSION = "v1"

@app.route("/")
def home():
    hostname = socket.gethostname()
    current_time = datetime.now()

    return f"""
    <h1>CI/CD Learning Project</h1>
    <p>Version: {VERSION}</p>
    <p>Hostname: {hostname}</p>
    <p>Timestamp: {current_time}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
