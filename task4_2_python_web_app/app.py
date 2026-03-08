from flask import Flask, jsonify
import os
import socket
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <html>
      <head><title>Task 4.2 Python Docker App</title></head>
      <body style="font-family: Arial; padding: 40px;">
        <h1>Hello from a Python app running in Docker</h1>
        <p>This container demonstrates Task 4.2.</p>
        <ul>
          <li><b>Hostname:</b> {socket.gethostname()}</li>
          <li><b>Port:</b> {os.getenv("PORT", "5000")}</li>
          <li><b>Generated at:</b> {datetime.utcnow().isoformat()}Z</li>
        </ul>
        <p>Health endpoint: <a href="/health">/health</a></p>
      </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify(status="ok", service="task4_2_python_web_app")

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
