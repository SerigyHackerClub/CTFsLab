#!/usr/bin/env python3
"""A7-02 Propaganda de V - gera um pcap com uma sessao HTTP em texto claro contendo a flag."""
from pcaputil import PcapWriter, eth, ipv4, tcp_seg

FLAG = "SERIGY{propaganda_de_v_5444ee}"
CLIENT_MAC, SERVER_MAC = "aa:bb:cc:00:00:01", "aa:bb:cc:00:00:02"
CLIENT_IP, SERVER_IP = "10.20.5.101", "10.20.5.10"
CSPORT, SPORT = 51422, 80

req = (
    "GET /manifesto/v_for_victory.html HTTP/1.1\r\n"
    "Host: broadcast.london.local\r\n"
    "User-Agent: Mozilla/5.0 (V for Vendetta; remember remember)\r\n"
    "Accept: text/html\r\n"
    "Connection: close\r\n\r\n"
).encode()

body = (
    "<html><head><title>A verdadeira voz de Londres</title></head><body>\n"
    "<h1>Povo da Inglaterra...</h1>\n"
    "<p>Hoje, 5 de novembro, pedi que ouvissem o que outros nao tem o direito de dizer. "
    "Se o que digo soa como loucura, ha metodo nela. Evey, se voce chegou ate aqui, "
    "a senha do dead drop e esta: " + FLAG + "</p>\n"
    "<p>Por tras desta mascara ha mais que carne. Por tras desta mascara ha uma ideia, "
    "e ideias sao a prova de balas.</p>\n</body></html>\n"
).encode()
resp = (
    b"HTTP/1.1 200 OK\r\n"
    b"Server: OldBailey/1.0\r\n"
    b"Content-Type: text/html; charset=utf-8\r\n"
    b"Content-Length: " + str(len(body)).encode() + b"\r\n"
    b"Connection: close\r\n\r\n" + body
)

w = PcapWriter("dist/propaganda_de_v.pcap")
seq_c, seq_s = 1000, 500000

def fr(src_mac, dst_mac, src_ip, dst_ip, sport, dport, seq, ack, flags, payload=b""):
    return eth(dst_mac, src_mac, ipv4(src_ip, dst_ip, 6, tcp_seg(sport, dport, seq, ack, flags, payload, src_ip, dst_ip)))

# 3-way handshake
w.write(fr(CLIENT_MAC, SERVER_MAC, CLIENT_IP, SERVER_IP, CSPORT, SPORT, seq_c, 0, 0x02)); seq_c += 1
w.write(fr(SERVER_MAC, CLIENT_MAC, SERVER_IP, CLIENT_IP, SPORT, CSPORT, seq_s, seq_c, 0x12)); seq_s += 1
w.write(fr(CLIENT_MAC, SERVER_MAC, CLIENT_IP, SERVER_IP, CSPORT, SPORT, seq_c, seq_s, 0x10))
# requisicao HTTP (PSH+ACK)
w.write(fr(CLIENT_MAC, SERVER_MAC, CLIENT_IP, SERVER_IP, CSPORT, SPORT, seq_c, seq_s, 0x18, req)); seq_c += len(req)
w.write(fr(SERVER_MAC, CLIENT_MAC, SERVER_IP, CLIENT_IP, SPORT, CSPORT, seq_s, seq_c, 0x10))
# resposta HTTP (pode vir em 1 ou mais segmentos; aqui em um so, por simplicidade)
w.write(fr(SERVER_MAC, CLIENT_MAC, SERVER_IP, CLIENT_IP, SPORT, CSPORT, seq_s, seq_c, 0x18, resp)); seq_s += len(resp)
w.write(fr(CLIENT_MAC, SERVER_MAC, CLIENT_IP, SERVER_IP, CSPORT, SPORT, seq_c, seq_s, 0x10))
# FIN
w.write(fr(SERVER_MAC, CLIENT_MAC, SERVER_IP, CLIENT_IP, SPORT, CSPORT, seq_s, seq_c, 0x11)); seq_s += 1
w.write(fr(CLIENT_MAC, SERVER_MAC, CLIENT_IP, SERVER_IP, CSPORT, SPORT, seq_c, seq_s, 0x11)); seq_c += 1
w.write(fr(SERVER_MAC, CLIENT_MAC, SERVER_IP, CLIENT_IP, SPORT, CSPORT, seq_s, seq_c, 0x10))
w.close()
print("pcap gerado:", len(req), "+", len(resp), "bytes de payload HTTP")
