#!/usr/bin/env python3
"""Portao Negro - daemon de port knocking em userspace (sem iptables/NET_ADMIN).
Portas de knock escutam e fecham a conexao; a sequencia correta (por IP de origem)
abre o servico oculto por OPEN_SECONDS segundos."""
import os, socket, threading, time, http.server, socketserver

KNOCK = [int(x) for x in os.environ.get("KNOCK_SEQ", "7001,7003,7002").split(",")]
HIDDEN_PORT = int(os.environ.get("HIDDEN_PORT", "7777"))
OPEN_SECONDS = int(os.environ.get("OPEN_SECONDS", "120"))
STEP_TIMEOUT = 10          # tempo maximo entre batidas
FLAG = os.environ.get("FLAG", "SERIGY{portao_negro_abd260}")

progress = {}              # ip -> (indice, timestamp)
lock = threading.Lock()
hidden = {"srv": None, "until": 0}

class Hidden(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = (f"<h1>Morannon - O Portao Negro</h1><p>O Olho nao dorme, mas voce passou.</p>"
                f"<p>{FLAG}</p>").encode()
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass

def open_hidden():
    with lock:
        hidden["until"] = time.time() + OPEN_SECONDS
        if hidden["srv"]:
            return
        class S(socketserver.ThreadingTCPServer):
            allow_reuse_address = True
            daemon_threads = True
        srv = S(("0.0.0.0", HIDDEN_PORT), Hidden); hidden["srv"] = srv
        threading.Thread(target=srv.serve_forever, daemon=True).start()
    def closer():
        while True:
            time.sleep(1)
            with lock:
                if time.time() >= hidden["until"]:
                    hidden["srv"].shutdown(); hidden["srv"].server_close(); hidden["srv"] = None
                    return
    threading.Thread(target=closer, daemon=True).start()

def knock_port(port):
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", port)); s.listen(16)
    while True:
        c, (ip, _) = s.accept(); c.close()
        now = time.time()
        with lock:
            idx, ts = progress.get(ip, (0, 0))
            if idx and now - ts > STEP_TIMEOUT: idx = 0
            if port == KNOCK[idx]: idx += 1
            else: idx = 1 if port == KNOCK[0] else 0
            if idx == len(KNOCK): idx = 0; ok = True
            else: ok = False
            progress[ip] = (idx, now)
        if ok: open_hidden()

for p in KNOCK:
    threading.Thread(target=knock_port, args=(p,), daemon=True).start()
# servico visivel com a pista
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "www"))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.ThreadingTCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer(("0.0.0.0", 8080), Q).serve_forever()
