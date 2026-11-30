#!/usr/bin/env python3
"""Writeup/solver A7-03. Extrai consultas DNS do subdominio *.sineiro.oldbailey.local,
ordena pelo prefixo numerico e decodifica base32."""
import base64, re, struct, sys

def parse_qname(buf, off):
    labels = []
    while True:
        ln = buf[off]
        if ln == 0:
            off += 1; break
        labels.append(buf[off+1:off+1+ln].decode()); off += 1 + ln
    return labels, off

path = sys.argv[1] if len(sys.argv) > 1 else "dist/old_bailey.pcap"
data = open(path, "rb").read()
off = 24
found = {}
while off < len(data):
    sec, usec, caplen, origlen = struct.unpack("<IIII", data[off:off+16]); off += 16
    frame = data[off:off+caplen]; off += caplen
    ip_pkt = frame[14:]
    ihl = (ip_pkt[0] & 0xF) * 4
    proto = ip_pkt[9]
    if proto != 17:
        continue
    udp = ip_pkt[ihl:]
    sport, dport = struct.unpack("!HH", udp[:4])
    if dport != 53:
        continue  # so as consultas (cliente -> servidor); evita duplicar com as respostas
    dns = udp[8:]
    qdcount = struct.unpack("!H", dns[4:6])[0]
    labels, _ = parse_qname(dns, 12)
    if len(labels) >= 3 and labels[-3] == "sineiro":
        m = re.match(r"^(\d+)-([a-z2-7]+)$", labels[0])
        if m:
            found[int(m.group(1))] = m.group(2)

b32 = "".join(found[i] for i in sorted(found)).upper()
pad = "=" * (-len(b32) % 8)
print("chunks na ordem:", [found[i] for i in sorted(found)])
print(base64.b32decode(b32 + pad).decode())
