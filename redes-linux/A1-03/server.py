import os, socketserver, threading
from http.server import BaseHTTPRequestHandler, HTTPServer

FLAG = os.environ.get("FLAG", "SERIGY{grota_do_angico_942449}")
BANNER_PORT = 47831

class Decoy(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"<h1>Sertao</h1><p>Nada por aqui. Procure melhor.</p>"
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass

class Banner(socketserver.BaseRequestHandler):
    def handle(self):
        msg = ("=== GROTA DO ANGICO ===\n"
               "Aqui o cangaco chegou ao fim, mas o sertao guarda seus segredos.\n"
               f"FLAG: {FLAG}\n")
        self.request.sendall(msg.encode())

class TS(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

threading.Thread(target=lambda: HTTPServer(("0.0.0.0", 8080), Decoy).serve_forever(), daemon=True).start()
TS(("0.0.0.0", BANNER_PORT), Banner).serve_forever()
