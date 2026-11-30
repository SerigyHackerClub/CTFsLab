#!/usr/bin/env python3
"""A6-06 Alem da Muralha - painel com SSRF (busca URLs arbitrarias a pedido do usuario,
"para verificar postos avancados"). Suporta gopher:// (smuggling de protocolo), o classico
vetor de SSRF->Redis. O Redis interno (so acessivel pela rede docker) roda como root e tem
/var/spool/cron gravavel, entao um CONFIG SET dir/dbfilename + SET + SAVE grava um crontab
que, a cada minuto, copia a flag (so legivel por root) para a pasta compartilhada."""
import os, re, socket, urllib.request
from flask import Flask, request, Response

SHARED = "/shared"
app = Flask(__name__)

@app.route("/")
def index():
    return ("<h1>Alem da Muralha - Posto de Vigilancia</h1>"
            "<p>Use /checar?url=... para verificar se um posto avancado esta de pe.</p>")

@app.route("/checar")
def checar():
    url = request.args.get("url", "")
    m = re.match(r"^gopher://([^:/]+):(\d+)/_(.*)$", url, re.S)
    if m:
        host, port, payload = m.group(1), int(m.group(2)), m.group(3)
        payload = urllib.request.unquote(payload).replace("%0d%0a", "\r\n")
        try:
            s = socket.create_connection((host, port), timeout=5)
            s.sendall(payload.encode("latin1", "replace"))
            s.settimeout(2)
            resp = b""
            try:
                while True:
                    chunk = s.recv(4096)
                    if not chunk: break
                    resp += chunk
            except socket.timeout:
                pass
            s.close()
            return Response(resp, mimetype="text/plain")
        except OSError as e:
            return Response(f"erro de conexao: {e}", status=502, mimetype="text/plain")
    if url.startswith("http://") or url.startswith("https://"):
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                return Response(r.read()[:4000], mimetype="text/plain")
        except Exception as e:
            return Response(f"erro: {e}", status=502, mimetype="text/plain")
    return Response("esquema de URL nao suportado (use http(s):// ou gopher://)", status=400)

@app.route("/compartilhado/<path:nome>")
def compartilhado(nome):
    caminho = os.path.join(SHARED, nome)
    if not os.path.abspath(caminho).startswith(SHARED):
        return Response("acesso negado", status=403)
    try:
        with open(caminho, "r", errors="replace") as f:
            return Response(f.read(), mimetype="text/plain")
    except OSError as e:
        return Response(f"ainda nao disponivel: {e}", status=404, mimetype="text/plain")

if __name__ == "__main__":
    os.makedirs(SHARED, exist_ok=True)
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8082)))
