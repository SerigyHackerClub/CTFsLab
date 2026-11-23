import os
from flask import Flask, Response, send_file, abort

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "SERIGY{robots_txt_de_elliot_9d6b53}")
FLAG_PATH = "/tmp/fsociety_nao_indexado.txt"
with open(FLAG_PATH, "w") as f:
    f.write(f"// nota interna - nao indexar\n{FLAG}\n")

INDEX = """<html><head><title>allsafe security</title></head>
<body style="font-family:sans-serif;background:#0b0f0b;color:#b7ffb7">
<h1>AllSafe Security</h1><p>Protegendo o mundo digital, um cliente de cada vez.</p>
</body></html>"""

ROBOTS = """User-agent: *
Disallow: /fsociety_nao_indexado.txt
Disallow: /admin
"""

@app.route("/")
def index():
    return INDEX

@app.route("/robots.txt")
def robots():
    return Response(ROBOTS, mimetype="text/plain")

@app.route("/fsociety_nao_indexado.txt")
def leaked():
    return send_file(FLAG_PATH, mimetype="text/plain")

@app.route("/admin")
def admin():
    abort(403)

@app.route("/health")
def health():
    return "ok"
