#!/usr/bin/env python3
"""A7-03 Old Bailey - pcap com 'DNS tunneling': a flag viaja em sub-dominios codificados em base32."""
import base64, struct
from pcaputil import PcapWriter, eth, ipv4, udp_seg

FLAG = b"SERIGY{old_bailey_409f18}"
DOMAIN = "sineiro.oldbailey.local"
CLIENT_MAC, SERVER_MAC = "aa:bb:cc:00:01:01", "aa:bb:cc:00:01:02"
CLIENT_IP, SERVER_IP = "10.20.5.101", "10.20.5.53"
CSPORT, DPORT = 33500, 53

b32 = base64.b32encode(FLAG).decode().rstrip("=").lower()
CHUNK = 12
chunks = [b32[i:i+CHUNK] for i in range(0, len(b32), CHUNK)]

def dns_name(labels):
    out = b""
    for lab in labels:
        out += bytes([len(lab)]) + lab.encode()
    return out + b"\x00"

def dns_query(qid, qname_labels):
    hdr = struct.pack("!HHHHHH", qid, 0x0100, 1, 0, 0, 0)  # standard query, recursion desired
    q = dns_name(qname_labels) + struct.pack("!HH", 1, 1)   # type A, class IN
    return hdr + q

def dns_response_nxdomain(qid, qname_labels):
    hdr = struct.pack("!HHHHHH", qid, 0x8183, 1, 0, 0, 0)   # resposta, NXDOMAIN (rcode 3)
    q = dns_name(qname_labels) + struct.pack("!HH", 1, 1)
    return hdr + q

w = PcapWriter("dist/old_bailey.pcap")

def fr(src_mac, dst_mac, src_ip, dst_ip, sport, dport, payload):
    return eth(dst_mac, src_mac, ipv4(src_ip, dst_ip, 17, udp_seg(sport, dport, payload, src_ip, dst_ip)))

# trafego "de fundo" (consultas legitimas, ruido)
noise = ["www", "api", "cdn-assets", "login", "static7"]
qid = 1000
for n in noise:
    labels = [n, "oldbailey", "local"]
    w.write(fr(CLIENT_MAC, SERVER_MAC, CLIENT_IP, SERVER_IP, CSPORT, DPORT, dns_query(qid, labels)), dt=0.4)
    w.write(fr(SERVER_MAC, CLIENT_MAC, SERVER_IP, CLIENT_IP, DPORT, CSPORT, dns_response_nxdomain(qid, labels)), dt=0.02)
    qid += 1

# exfiltracao: cada chunk vira um subdominio <seq>-<chunk_b32>.sineiro.oldbailey.local
for i, c in enumerate(chunks):
    labels = [f"{i:02d}-{c}", "sineiro", "oldbailey", "local"]
    w.write(fr(CLIENT_MAC, SERVER_MAC, CLIENT_IP, SERVER_IP, CSPORT, DPORT, dns_query(qid, labels)), dt=0.3)
    w.write(fr(SERVER_MAC, CLIENT_MAC, SERVER_IP, CLIENT_IP, DPORT, CSPORT, dns_response_nxdomain(qid, labels)), dt=0.02)
    qid += 1

w.close()
print("chunks:", chunks)
print("pcap gerado com", qid - 1000, "consultas DNS (", len(noise), "ruido +", len(chunks), "exfiltracao)")
