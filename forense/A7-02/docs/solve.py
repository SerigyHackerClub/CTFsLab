#!/usr/bin/env python3
"""Writeup/solver A7-02. Lê o pcap (sem dependências), valida checksums e reconstrói o stream HTTP."""
import struct, sys

def ip_csum(h):
    if len(h) % 2: h += b"\0"
    s = sum(struct.unpack(f"!{len(h)//2}H", h))
    while s >> 16: s = (s & 0xFFFF) + (s >> 16)
    return (~s) & 0xFFFF

path = sys.argv[1] if len(sys.argv) > 1 else "dist/propaganda_de_v.pcap"
data = open(path, "rb").read()
magic, vmaj, vmin, tz, ts, snap, linktype = struct.unpack("<IHHiIII", data[:24])
assert magic == 0xa1b2c3d4, "pcap invalido"
off = 24
stream_80 = b""
n = 0
while off < len(data):
    sec, usec, caplen, origlen = struct.unpack("<IIII", data[off:off+16]); off += 16
    frame = data[off:off+caplen]; off += caplen
    n += 1
    eth_hdr, ip_pkt = frame[:14], frame[14:]
    ver_ihl = ip_pkt[0]; ihl = (ver_ihl & 0xF) * 4
    ip_hdr = ip_pkt[:ihl]
    assert ip_csum(ip_hdr) == 0, f"checksum IP invalido no pacote {n}"
    proto = ip_hdr[9]
    if proto == 6:
        tcp = ip_pkt[ihl:]
        sport, dport = struct.unpack("!HH", tcp[:4])
        data_off = (tcp[12] >> 4) * 4
        payload = tcp[data_off:]
        if payload and dport == 80 or (payload and sport == 80):
            if sport == 80:
                stream_80 += payload
print(f"{n} pacotes lidos; checksums de IP conferem.")
print("--- resposta HTTP reconstruida (porta 80) ---")
print(stream_80.decode(errors="replace"))
