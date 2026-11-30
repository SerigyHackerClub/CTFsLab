#!/usr/bin/env python3
"""A7-06 Rede Fate - painel publico com SSRF (gopher smuggling, igual A6-06) que alcanca
o 'cache interno' de relatorios. /relatorio/<key> busca o blob no cache e faz
pickle.loads() nele sem validar a origem -> desserializacao insegura -> RCE.
A flag so existe na variavel de ambiente FLAG (nunca em arquivo)."""
import os, re, socket, urllib.request
from flask import Flask, request, Response

CACHE_HOST = os.environ.get("CACHE_HOST", "cache-interno")
CACHE_PORT = int(os.environ.get("CACHE_PORT", 7000))
app = Flask(__name__)

def cache_get(key):
    s = socket.create_connection((CACHE_HOST, CACHE_PORT), timeout=5)
    s.sendall(f"GET {key}\r\n".encode())
    s.settimeout(3)
    buf = b""
    try:
        while True:
            chunk = s.recv(4096)
            if not chunk: break
            buf += chunk
    except socket.timeout:
        pass
    s.close()
    first, _, rest = buf.partition(b"\r\n")
    if first == b"NONE":
        return None
    try:
        n = int(first)
    except ValueError:
        return None
    return rest[:n]

@app.route("/")
def index():
    return ("<h1>Rede Fate - Analise de Dossies</h1>"
            "<p>Use /checar?url=... para verificar fontes externas, ou /relatorio/&lt;chave&gt; "
            "para visualizar um relatorio em cache.</p>")

@app.route("/checar")
def checar():
    url = request.args.get("url", "")
    m = re.match(r"^gopher://([^:/]+):(\d+)/_(.*)$", url, re.S)
    if m:
        host, port, payload = m.group(1), int(m.group(2)), m.group(3)
        payload = urllib.request.unquote(payload)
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

@app.route("/relatorio/<key>")
def relatorio(key):
    import pickle
    data = cache_get(key)
    if data is None:
        return Response("relatorio nao encontrado no cache", status=404, mimetype="text/plain")
    try:
        obj = pickle.loads(data)          # <-- desserializacao insegura, de proposito
        texto = obj.render() if hasattr(obj, "render") else str(obj)
    except Exception as e:
        texto = f"(erro ao renderizar: {e})"
    return Response(texto, mimetype="text/plain")

@app.route("/saida")
def saida():
    try:
        with open("/app/saida.txt") as f:
            return Response(f.read(), mimetype="text/plain")
    except OSError:
        return Response("nada ainda", status=404, mimetype="text/plain")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8083)))
