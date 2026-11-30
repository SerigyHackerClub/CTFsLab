"""Gerador minimo de pcap (sem scapy): Ethernet + IPv4 + TCP/UDP, com checksums corretos."""
import struct, time

def ip_csum(h: bytes) -> int:
    if len(h) % 2: h += b"\x00"
    s = sum(struct.unpack(f"!{len(h)//2}H", h))
    while s >> 16: s = (s & 0xFFFF) + (s >> 16)
    return (~s) & 0xFFFF

def eth(dst, src, payload, ethertype=0x0800):
    return bytes.fromhex(dst.replace(":", "")) + bytes.fromhex(src.replace(":", "")) + struct.pack("!H", ethertype) + payload

def ipv4(src, dst, proto, payload, ident=0, ttl=64):
    def ip2b(s): return bytes(int(x) for x in s.split("."))
    total_len = 20 + len(payload)
    hdr = struct.pack("!BBHHHBBH4s4s", 0x45, 0, total_len, ident, 0x4000, ttl, proto, 0, ip2b(src), ip2b(dst))
    csum = ip_csum(hdr)
    hdr = hdr[:10] + struct.pack("!H", csum) + hdr[12:]
    return hdr + payload

def tcp_seg(sport, dport, seq, ack, flags, payload, src_ip, dst_ip, window=65535):
    def ip2b(s): return bytes(int(x) for x in s.split("."))
    off_flags = (5 << 12) | flags
    hdr = struct.pack("!HHIIHHHH", sport, dport, seq, ack, off_flags, window, 0, 0)
    pseudo = ip2b(src_ip) + ip2b(dst_ip) + struct.pack("!BBH", 0, 6, len(hdr) + len(payload))
    csum = ip_csum(pseudo + hdr + payload)
    hdr = hdr[:16] + struct.pack("!H", csum) + hdr[18:]
    return hdr + payload

def udp_seg(sport, dport, payload, src_ip, dst_ip):
    def ip2b(s): return bytes(int(x) for x in s.split("."))
    length = 8 + len(payload)
    hdr = struct.pack("!HHHH", sport, dport, length, 0)
    pseudo = ip2b(src_ip) + ip2b(dst_ip) + struct.pack("!BBH", 0, 17, length)
    csum = ip_csum(pseudo + hdr + payload) or 0xFFFF
    hdr = hdr[:6] + struct.pack("!H", csum) + hdr[8:]
    return hdr + payload

class PcapWriter:
    """Escreve pcap classico (magic 0xa1b2c3d4), snaplen 65535, LINKTYPE_ETHERNET."""
    def __init__(self, path):
        self.f = open(path, "wb")
        self.f.write(struct.pack("<IHHiIII", 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1))
        self.t = time.time()

    def write(self, frame: bytes, dt=0.01):
        self.t += dt
        sec, usec = int(self.t), int((self.t % 1) * 1_000_000)
        self.f.write(struct.pack("<IIII", sec, usec, len(frame), len(frame)))
        self.f.write(frame)

    def close(self): self.f.close()
