"""Serviço FTP FICTÍCIO que emula o comportamento do backdoor do vsFTPd 2.3.4 (CVE-2011-2523).
Banner anuncia a versão vulnerável; USER com ':)' abre um shell na porta 6200,
como no exploit público (Metasploit exploit/unix/ftp/vsftpd_234_backdoor)."""
import os, socket, socketserver, subprocess, threading

FTP_PORT, BACKDOOR_PORT = 2121, 6200
FLAG = os.environ.pop("FLAG", "SERIGY{banner_de_lampiao_bb5dec}")
FRAG = os.environ.pop("FRAG", "FRAG-1:0")
HOME = os.path.expanduser("~")
with open(os.path.join(HOME, "flag.txt"), "w") as f:
    f.write(FLAG + "\n")
with open(os.path.join(HOME, "fragmento.txt"), "w") as f:
    f.write(FRAG + "\nPista: o proximo endereco e Baker Street, 221B.\n")

_started = False
_lock = threading.Lock()

def _shell(conn):
    p = subprocess.Popen(["/bin/sh"], stdin=conn.fileno(), stdout=conn.fileno(),
                         stderr=conn.fileno(), cwd=HOME)
    conn.close()
    try: p.wait(timeout=300)
    except subprocess.TimeoutExpired: p.kill()

def _listen():
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", BACKDOOR_PORT)); s.listen(5)
    while True:
        c, _ = s.accept()
        threading.Thread(target=_shell, args=(c,), daemon=True).start()

def start_backdoor():
    global _started
    with _lock:
        if not _started:
            _started = True
            threading.Thread(target=_listen, daemon=True).start()

class FTP(socketserver.StreamRequestHandler):
    def handle(self):
        self.wfile.write(b"220 (vsFTPd 2.3.4)\r\n")
        for raw in self.rfile:
            line = raw.decode(errors="ignore").strip()
            cmd, _, arg = line.partition(" ")
            c = cmd.upper()
            if c == "USER":
                if ":)" in arg: start_backdoor()
                self.wfile.write(b"331 Please specify the password.\r\n")
            elif c == "PASS":
                self.wfile.write(b"530 Login incorrect.\r\n")
            elif c == "QUIT":
                self.wfile.write(b"221 Goodbye.\r\n"); break
            else:
                self.wfile.write(b"530 Please login with USER and PASS.\r\n")

class S(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

S(("0.0.0.0", FTP_PORT), FTP).serve_forever()
