import os, re
from flask import Flask, request, Response

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "SERIGY{plugin_da_fsociety_0bff79}")
UPLOAD_DIR = "/tmp/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

SITE = """<html><body style="font-family:sans-serif">
<h1>E Corp Blog</h1><p>Rodando WordPress com o plugin <b>fsociety-chat 1.2</b>.</p>
</body></html>"""

PLUGINS_LISTING = "wp-content/plugins/fsociety-chat/ - versao 1.2 (upload.php sem validacao de tipo)\n"

@app.route("/")
def index():
    return SITE

@app.route("/wp-content/plugins/")
def plugins():
    return Response(PLUGINS_LISTING, mimetype="text/plain")

@app.route("/wp-content/plugins/fsociety-chat/upload.php", methods=["POST"])
def upload():
    # Vulnerabilidade intencional: aceita qualquer arquivo, sem checar tipo/extensão.
    f = request.files.get("file")
    if not f:
        return "sem arquivo", 400
    name = re.sub(r"[^a-zA-Z0-9_.-]", "_", f.filename or "upload.bin")
    path = os.path.join(UPLOAD_DIR, name)
    f.save(path)
    return f"upload ok: /wp-content/plugins/fsociety-chat/uploads/{name}\n"

@app.route("/wp-content/plugins/fsociety-chat/uploads/<name>")
def run_shell(name):
    path = os.path.join(UPLOAD_DIR, name)
    if not os.path.isfile(path):
        return "nao encontrado", 404
    content = open(path, "rb").read()
    # "RCE" simulada: só reconhece o marcador do webshell esperado, sem executar código real.
    if b"<?php system(" in content and b"fsociety_marker" in content:
        cmd = request.args.get("cmd", "")
        if cmd.strip() in ("cat flag.txt", "cat /flag.txt", "cat /root/flag.txt"):
            return Response(FLAG + "\n", mimetype="text/plain")
        return Response("comando nao reconhecido pela simulacao\n", mimetype="text/plain")
    return Response(content, mimetype="text/plain")

@app.route("/health")
def health():
    return "ok"
