#!/usr/bin/env python3
"""A7-06 Rede Fate - 'cache interno' de relatorios (so acessivel na rede docker interna).
Protocolo texto simples: 'SET <key> <len>\r\n<bytes>' ou 'GET <key>\r\n'."""
import socketserver, os

STORE = {}

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        line = self.rfile.readline()
        parts = line.decode(errors="replace").strip().split()
        if not parts:
            return
        if parts[0] == "SET" and len(parts) == 3:
            key, ln = parts[1], int(parts[2])
            data = self.rfile.read(ln)
            STORE[key] = data
            self.wfile.write(b"OK\r\n")
        elif parts[0] == "GET" and len(parts) == 2:
            key = parts[1]
            data = STORE.get(key)
            if data is None:
                self.wfile.write(b"NONE\r\n")
            else:
                self.wfile.write(str(len(data)).encode() + b"\r\n" + data)
        else:
            self.wfile.write(b"ERR\r\n")

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7000))
    Server(("0.0.0.0", port), Handler).serve_forever()
