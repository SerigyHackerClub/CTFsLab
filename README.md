# CTFs Lab - Serigy Hacker Club

Laboratorio de CTFs criado pelos membros do **Serigy Hacker Club** para estudo de seguranca ofensiva e defensiva.

As flags sao listadas abaixo quando a resolucao ou o segredo ja esta armazenado no repositorio. Quando a flag precisa ser recuperada por analise, forense ou exploracao, o campo indica como ela deve ser obtida.

## Resumo

| Categoria | Diretorios |
| --- | ---: |
| [Web](web/) | 10 |
| [Redes e Linux](redes-linux/) | 10 |
| [Criptografia](Cripto/) | 7 |
| [Forense](forense/) | 9 |
| [OSINT](OSINT/) | 9 |
| [Pwn e engenharia reversa](pwn-eng-reverse/) | 6 |

## Web

| ID/Pasta | Descricao | Flag |
| --- | --- | --- |
| [A1-01](web/A1-01/) | Login Matrix vulneravel a acesso autenticado. | `SERIGY{pilula_vermelha_59d3b4}` |
| [A2-05](web/A2-05/) | IDOR em arquivos do CBI. | `SERIGY{arquivos_do_cbi_2b8132}` |
| [A3-04](web/A3-04/) | Arquivo morto de Miami Metro com upload/comando. | `SERIGY{arquivo_morto_de_miami_metro_7e2e26}` |
| [A4-01](web/A4-01/) | Arquivo nao indexado da Fsociety. | `SERIGY{robots_txt_de_elliot_9d6b53}` |
| [A4-03](web/A4-03/) | Simulador de terminal/plugin da Fsociety. | `SERIGY{plugin_da_fsociety_0bff79}` |
| [A6-01](web/A6-01/) | Credencial padrao da Muralha. | `SERIGY{cr3d3nc1al_padrao_da_muralha}` |
| [A6-06](web/A6-06/) | Redis e painel compartilhado com flag legivel por root. | `SERIGY{alem_da_muralha_d6e586}` |
| [A7-06](web/A7-06/) | Cache/painel com variavel de ambiente. | `SERIGY{rede_fate_de759e}` |
| [Evil-corp-1](web/Evil-corp-1/) | SQL Injection no login da Evil Corp. | `Serigy{Sql_injection_btw}` |
| [Evil-corp-2](web/Evil-corp-2/) | SQL Injection UNION com schema revelado. | `Serigy{uN10n_b4s3d_2ql_1nj3ct10n_d4t4_3xtr4ct10n}` |

**Executar um desafio Docker:** entre na pasta e use `docker compose up -d --build`. Use `docker compose down` para parar.

### Subir o laboratorio de rede completo

Na raiz do repositorio, o `docker-compose.yml` sobe **todas as maquinas que expoem servicos de rede** (web/HTTP, FTP, Telnet, SSH, SMB, NFS e port knocking) de uma vez:

```bash
./lab.sh up       # build + sobe tudo e aguarda os healthchecks
./lab.sh status   # mostra status, portas, acesso e IP de cada maquina
./lab.sh logs     # acompanha os logs
./lab.sh down     # para tudo
./lab.sh clean    # para e remove containers, redes e volume
```

> Se o seu usuario ainda nao estiver no grupo `docker`, o `lab.sh` usa `sudo docker` automaticamente e pede a senha. Para nao pedir mais: `sudo usermod -aG docker "$USER"` e abra um novo terminal.

#### Web / HTTP

| Maquina | Container | Porta host | Acesso | IP fixo (`ctf-lab`) |
| --- | --- | --- | --- | --- |
| Evil-corp-1 (frontend) | `ctf-evil-corp-1-frontend` | 8080 | http://localhost:8080/login.html | `172.28.0.11` |
| Evil-corp-1 (API) | `ctf-evil-corp-1-backend` | 5501 | http://localhost:5501/login | `172.28.0.21` |
| Evil-corp-2 (frontend) | `ctf-evil-corp-2-frontend` | 8081 | http://localhost:8081/login.html | `172.28.0.12` |
| Evil-corp-2 (API) | `ctf-evil-corp-2-backend` | 5502 | http://localhost:5502/login | `172.28.0.22` |
| A1-01 Matrix | `ctf-web-a1-01` | 8090 | http://localhost:8090/ | `172.28.0.15` |
| A2-05 Arquivos do CBI | `ctf-web-a2-05` | 8091 | http://localhost:8091/ (somente localhost) | `172.28.0.16` |
| A3-04 Miami Metro | `ctf-web-a3-04` | 8092 | http://localhost:8092/ | `172.28.0.17` |
| A4-01 Fsociety robots | `ctf-web-a4-01` | 8093 | http://localhost:8093/ | `172.28.0.18` |
| A4-03 Plugin Fsociety | `ctf-web-a4-03` | 8094 | http://localhost:8094/ | `172.28.0.19` |
| A6-01 Credencial da Muralha | `ctf-web-a6-01` | 8095 | http://localhost:8095/ | `172.28.0.20` |
| A6-06 Alem da Muralha | `ctf-a6-06-painel` | 8082 | http://localhost:8082/ | `172.28.0.13` |
| A7-06 Rede Fate | `ctf-a7-06-painel` | 8083 | http://localhost:8083/ | `172.28.0.14` |
| OSINT A1-05 Beto | `ctf-osint-a1-05` | 8096 | http://localhost:8096/ | `172.28.0.23` |
| OSINT A3-06 Trinity | `ctf-osint-a3-06` | 8097 | http://localhost:8097/ | `172.28.0.24` |

#### Redes e servicos

| Maquina | Container | Porta host | Acesso | IP fixo (`ctf-lab`) |
| --- | --- | --- | --- | --- |
| A1-02 FTP Zion | `ctf-redes-a1-02` | 2121 + 30000-30010 | `ftp://localhost:2121` | `172.28.0.25` |
| A1-02 Telnet Zion | `ctf-redes-a1-02` | 2323 | `telnet localhost 2323` | `172.28.0.25` |
| A1-03 Grota HTTP | `ctf-redes-a1-03` | 8098 | http://localhost:8098/ | `172.28.0.26` |
| A1-03 Banner | `ctf-redes-a1-03` | 47831 | `nc localhost 47831` | `172.28.0.26` |
| A1-06 FTP Lampiao | `ctf-redes-a1-06` | 2122 | `ftp://localhost:2122` | `172.28.0.27` |
| A1-06 Backdoor | `ctf-redes-a1-06` | 6200 | `nc localhost 6200` | `172.28.0.27` |
| A4-05 SSH Mr. Robot | `ctf-redes-a4-05` | 2224 | `ssh -p 2224 elliot@localhost` | `172.28.0.28` |
| A5-03 SMB Rohirrim | `ctf-redes-a5-03` | 4445 | `smbclient -p 4445 -L localhost` | `172.28.0.29` |
| A5-03 SSH Eomer | `ctf-redes-a5-03` | 2222 | `ssh -p 2222 eomer@localhost` | `172.28.0.29` |
| A5-05 Portao Negro HTTP | `ctf-redes-a5-05` | 8099 | http://localhost:8099/ | `172.28.0.30` |
| A5-05 Port knocking | `ctf-redes-a5-05` | 7001-7003 | `knock localhost 7001 7003 7002` | `172.28.0.30` |
| A5-05 Servico oculto | `ctf-redes-a5-05` | 7777 | http://localhost:7777/ | `172.28.0.30` |
| A6-03 SSH Daenerys | `ctf-redes-a6-03` | 2225 | `ssh -p 2225 daenerys@localhost` | `172.28.0.31` |
| A6-04 SSH Tywin | `ctf-redes-a6-04` | 2226 | `ssh -p 2226 tywin@localhost` | `172.28.0.32` |
| A6-04 NFS Casterly | `ctf-redes-a6-04` | 111 e 2049 | `showmount -e localhost` | `172.28.0.32` |
| Portao de Winterfell | `ctf-winterfell-ssh` | 2227 | `ssh -p 2227 ned_stark@localhost` | `172.28.0.33` |

#### Servicos internos (nao publicados no host)

| Maquina | Container | Porta interna | Acesso | IP |
| --- | --- | --- | --- | --- |
| A6-06 Redis | `ctf-a6-06-redis` | 6379 | somente rede `muralha` | dinamico |
| A7-06 Cache | `ctf-a7-06-cache` | 7000 | somente rede `fate` | dinamico |

- Acessando de outra maquina, use `HOST_IP=192.168.x.x ./lab.sh status`; o script mostra as URLs/IPs corretos.
- O FTP do A1-02 usa `HOST_IP` para anunciar o endereco do modo passivo. Se rodar `docker compose` direto, exporte antes: `export HOST_IP=$(hostname -I | awk '{print $1}')`.
- As APIs das Evil-corp tambem podem ser testadas direto, por exemplo:
  `curl -X POST http://localhost:5501/login -H 'Content-Type: application/json' -d '{"username":"admin","password":"x"}'`.
- Os servicos internos (Redis do A6-06 e cache do A7-06) nao sao publicados no host de proposito: o caminho e o SSRF dos paineis.
- Cada desafio continua funcionando sozinho na propria pasta (`docker compose up -d --build`), com portas exclusivas para nao conflitar com os demais.

#### Verificacao rapida e problemas comuns

```bash
./lab.sh status                          # containers, portas, acesso e IPs
docker compose ps                        # estado direto do Compose
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8080/login.html
```

- **`Could not resolve 'deb.debian.org'` no build:** o DNS do daemon esta apontando para o roteador local. Use DNS publicos em `/etc/docker/daemon.json` (`{"dns": ["1.1.1.1", "8.8.8.8", "9.9.9.9"]}`) e reinicie com `sudo systemctl restart docker`.
- **`permission denied ... /var/run/docker.sock`:** rode `sudo usermod -aG docker "$USER"` e abra uma sessao nova (ou `newgrp docker`). Enquanto isso o `lab.sh` cai para `sudo docker` automaticamente.
- **Port knocking (A5-05):** de um pequeno intervalo entre as batidas, por exemplo `for p in 7001 7003 7002; do nc -z -w1 localhost $p; sleep 0.3; done`. O servico oculto em `7777` fica aberto por 120 segundos.
- **NFS (A6-04):** o container precisa de `privileged` + `SYS_ADMIN` (ja configurado no compose) e publica `111`/`2049` no host.

## Redes e Linux

| ID/Pasta | Descricao | Flag |
| --- | --- | --- |
| [A1-02](redes-linux/A1-02/) | FTP de Zion e credencial reutilizada. | `SERIGY{zion_mainframe_ad7b85}` |
| [A1-03](redes-linux/A1-03/) | Servidor da Grota do Angico. | `SERIGY{grota_do_angico_942449}` |
| [A1-06](redes-linux/A1-06/) | Banner FTP/servico de Lampiao. | `SERIGY{banner_de_lampiao_bb5dec}` |
| [A4-05](redes-linux/A4-05/) | Escalacao por binario SUID do Mr. Robot. | `SERIGY{suid_do_mr_robot_4e4f66}` |
| [A5-03](redes-linux/A5-03/) | SMB/partilha de Eomer. | `SERIGY{os_rohirrim_5620ce}` |
| [A5-05](redes-linux/A5-05/) | Servico do Portao Negro. | `SERIGY{portao_negro_abd260}` |
| [A6-03](redes-linux/A6-03/) | Sudo misconfiguration com tres variantes. | `SERIGY{dracarys_a175a1}` |
| [A6-04](redes-linux/A6-04/) | Escalacao a partir de misconfiguration. | `SERIGY{minas_de_casterly_512551}` |
| [Portao de Winterfell](redes-linux/Portao_de_Winterfell/) | Escalacao em ambiente tematico de Westeros. | Recuperar `/home/ned_stark/flag.txt`; a flag fixada no container e `SERIGY{portao_de_winterfell}` |
| [PrivEscalationSmith](redes-linux/PrivEscalationSmith/) | Imagens CTF Poxim de escalacao de privilegios. | A imagem `ctf-poxim-4` nao expoe a flag no codigo-fonte; resolver dentro de cada container |

## Criptografia

| ID/Pasta | Descricao | Flag |
| --- | --- | --- |
| [A2-03](Cripto/A2-03/) | Texto em binario seguido de representacao hexadecimal. | `SERIGY{sorriso_de_red_john_5c378e}` |
| [A2-06](Cripto/A2-06/) | Carta cifrada e inscricao com prefixo oculto. | Flag cifrada no texto; deve ser obtida pela decifragem de [carta_cifrada.txt](Cripto/A2-06/carta_cifrada.txt) |
| [A3-02](Cripto/A3-02/) | Diario cifrado por Atbash. | `SERIGY{diario_de_dexter_3470cd}` |
| [A4-06](Cripto/A4-06/) | AES-128-ECB com chave fraca derivada de um nome da lore. | Recuperar a chave MD5 com os dados de [LEIA-ME.txt](Cripto/A4-06/LEIA-ME.txt) e decifrar `mensagem.bin` |
| [A5-02](Cripto/A5-02/) | Runas de Moria em dois fragmentos. | Recuperar os dois fragmentos de `runas_parte1.bin` e `runas_parte2.hex` |
| [A5-06](Cripto/A5-06/) | RSA com modulo fraco e blocos cifrados de 9 bytes. | `SERIGY{anel_unico_108d3c}` |
| [Idioma Elfico](Cripto/idioma_elfico/) | Texto Base64 provavelmente encodado/XOR. | Resolver o segredo em [README.md](Cripto/idioma_elfico/README.md) |

## Forense

| ID/Pasta | Descricao | Flag |
| --- | --- | --- |
| [A3-01](forense/A3-01/) | MP3 suspeito com metadados/conteudo oculto. | Resolver a partir de [arquivo_suspeito.mp3](forense/A3-01/arquivo_suspeito.mp3) |
| [A3-03](forense/A3-03/) | Historico Bash e logs de autenticao. | `SERIGY{miami_metro_b6e785}` |
| [A3-05](forense/A3-05/) | Correlacao de logs e backup exportado. | `SERIGY{cena_do_crime_9b5f34}` |
| [A4-02](forense/A4-02/) | Recuperacao de informacoes no historico Bash. | Resolver em [bash_history.txt](forense/A4-02/bash_history.txt) |
| [A4-04](forense/A4-04/) | Imagem ext2 de 16 MB com arquivo apagado. | Recuperar `segredo.txt` da imagem [disco.img.gz](forense/A4-04/disco.img.gz) |
| [A5-04](forense/A5-04/) | Dump de memoria do processo suspeito. | Recuperar o selo oculto de [olho.core](forense/A5-04/dist/olho.core) |
| [A7-02](forense/A7-02/) | Captura HTTP com propaganda de V. | `SERIGY{propaganda_de_v_5444ee}` |
| [A7-03](forense/A7-03/) | DNS tunneling com Base32. | `SERIGY{old_bailey_409f18}` |
| [A8-06](forense/A8-06/) | Confissao cifrada e quatro pistas fragmentadas. | Montar a senha e decifrar `05_confissao.enc`; resultado em formato `SERIGY{...}` |
| [Steganography](forense/steganography/) | Arquivos de imagem e audio com mensagens ocultas. | Resolver os artefatos em [steg/](forense/steganography/steg/) |

## OSINT

| ID/Pasta | Descricao | Flag |
| --- | --- | --- |
| [A1-04](OSINT/A1-04/) | Foto e cofre ZIP protegido. | Recuperar `flag.txt` no ZIP interno de [cangaceiros_no_mapa.zip](OSINT/A1-04/dist/cangaceiros_no_mapa.zip) |
| [A1-05](OSINT/A1-05/) | Servico web sobre leitura a frio. | `SERIGY{leitura_a_frio_d96d0c}` |
| [A2-01](OSINT/A2-01/) | Retrato Sherlock com metadado EXIF. | `flag{exif_do_sherlock_2026}` |
| [A2-02](OSINT/A2-02/) | PDF/cartao de visita de Jane. | `SERIGY{cartao_de_visita_de_jane_0a53db}` |
| [A2-04](OSINT/A2-04/) | Email suspeito com headers anormais. | `SERIGY{headers_de_moriarty_237daf}` |
| [A3-06](OSINT/A3-06/) | Servico web sobre padrao de Trinity. | `SERIGY{padrao_de_trinity_7629c2}` |
| [A7-04](OSINT/A7-04/) | Mensagem cifrada em `04_mensagem_cifrada.bin`. | Resolver o ciframento do artefato |
| [A8-01](OSINT/A8-01/) | Identificacao do estabelecimento pela fotografia. | Recuperar `flag.txt` de [flag.zip](OSINT/A8-01/dist/flag.zip), usando o nome do estabelecimento como senha |
| [A8-04](OSINT/A8-04/) | Correlacao de logs e telemetria da Gondor Systems. | Identificar o hostname esquecido e ler sua nota de manutencao |

## Pwn e engenharia reversa

| ID/Pasta | Descricao | Flag |
| --- | --- | --- |
| [dmc_overflow](pwn-eng-reverse/pwn/dmc_overflow/) | Buffer overflow para desviar a execucao para `jackpot()`. | `SERIGY{BUFF3R_0V3RFL0W_D4NT3}` |
| [dmc_overflow-easy](pwn-eng-reverse/pwn/dmc_overflow-easy/) | Versao facil do overflow de DMC. | `SERIGY{EASY_OVERFLOW_LITTLE}` |
| [format-strings](pwn-eng-reverse/pwn/format-strings/) | Format string para chamar a funcao `win()`. | `CTF{fsociety_hello_friend_format_string_pwn}` |
| [ditto-reversing](pwn-eng-reverse/reversing/ditto-reversing/) | ROM GBA modificada com segredo reversivel. | Resolver dentro da ROM `pokefirered_modern.gba` |
| [quem_mexeu_com_r10](pwn-eng-reverse/reversing/quem_mexeu_com_r10/) | Analise do valor final de `r10`. | Formato `Serigy{<r10>}` |
| [reverse_password](pwn-eng-reverse/reversing/reverse_password/) | Password vault com senha incorporada no binario. | `Serigy{x0r_1s_n0t_3ncrypt10n}` |

## Requisitos gerais

- Docker e Docker Compose para os desafios web, Linux e de servicos.
- `gcc`, `gdb`, `pwndbg`, `objdump` e `readelf` para Pwn e Reversing.
- `strings`, `binwalk`, `exiftool`, `testdisk`, `photorec`, `tcpdump`, `tshark` e ferramentas de criptografia para Forense/OSINT/Cripto.

## Creditos

Desafios desenvolvidos pelos membros do **Serigy Hacker Club**.

- Filippi
- Kaskafta

**Bons estudos e bom CTF!**
