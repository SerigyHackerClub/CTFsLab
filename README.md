# CTFs Lab — Serigy Hacker Club

Laboratório de CTFs do **Serigy Hacker Club (SerigyHC)**, com desafios criados pelos membros do clube para estudo de segurança ofensiva.

Os desafios estão organizados por categoria. Cada um mantém sua pasta e seu conteúdo original — este README serve apenas como índice do laboratório.

## Categorias

| Categoria | Descrição | Desafios |
| --- | --- | --- |
| [Web](web/) | Vulnerabilidades em aplicações web | `Evil-corp-1`, `Evil-corp-2` |
| [Pwn](pwn/) | Exploração de binários / buffer overflow | `dmc_overflow` |
| [Reversing](reversing/) | Engenharia reversa de binários | `reverse_password` |
| [Steganography](steganography/) | Informação escondida em arquivos | `steg` |
| [Privilege Escalation](privilege-escalation/) | Escalação de privilégios em containers/máquinas | `PrivEscalationSmith`, `suid_sudo` |

## Estrutura do repositório

```text
CTFsLab/
├── web/
│   ├── Evil-corp-1/          # SQL Injection — UNION-based
│   └── Evil-corp-2/          # SQL Injection — UNION-based com dica de schema
├── pwn/
│   └── dmc_overflow/         # Buffer overflow / ret2win (tema Devil May Cry)
├── reversing/
│   └── reverse_password/     # Password vault — segredo exposto no binário
├── steganography/
│   └── steg/                 # Flag escondida em arquivo de áudio (.wav)
└── privilege-escalation/
    ├── PrivEscalationSmith/  # 4 imagens Docker: ctf-poxim-1 a ctf-poxim-4
    └── suid_sudo/            # Imagem Docker: suid_sudo-sudo-maintenance
```

## Desafios

### Web

| Desafio | Dificuldade | Descrição |
| --- | --- | --- |
| [Evil-corp-1](web/Evil-corp-1/) | Fácil | Login vulnerável a SQL Injection. O objetivo é usar `UNION` para extrair a senha do usuário `admin`. |
| [Evil-corp-2](web/Evil-corp-2/) | Média | Continuação do Evil-corp-1, agora com o schema da tabela `users` revelado. O foco é a extração de dados via `UNION`. |

**Como executar** (dentro da pasta do desafio):

```bash
docker compose up -d --build
```

Acesse [http://localhost:8080/login.html](http://localhost:8080/login.html).
Para parar: `docker compose down`.

### Pwn

| Desafio | Dificuldade | Descrição |
| --- | --- | --- |
| [dmc_overflow](pwn/dmc_overflow/) | Média | Buffer overflow clássico. O objetivo é desviar a execução para a função `jackpot()`, que nunca é chamada. |

**Como executar** (dentro de `pwn/dmc_overflow/`):

```bash
make build
make run
```

O `payload.py` é o ponto de partida para montar o exploit.

### Reversing

| Desafio | Dificuldade | Descrição |
| --- | --- | --- |
| [reverse_password](reversing/reverse_password/) | Fácil | Você precisa descobrir a senha do `password_vault.elf`. O programador não escondeu muito bem. |

**Como executar** (dentro de `reversing/reverse_password/`):

```bash
sudo docker build -t password_vault_ctf .
sudo docker run -ti password_vault_ctf
```

### Steganography

| Desafio | Dificuldade | Descrição |
| --- | --- | --- |
| [steg](steganography/steg/) | — | A flag está escondida no arquivo `flag.wav`. |

### Privilege Escalation

| Desafio | Descrição |
| --- | --- |
| [PrivEscalationSmith](privilege-escalation/PrivEscalationSmith/) | Quatro imagens Docker (`ctf-poxim-1` a `ctf-poxim-4`) com diferentes vetores de escalação de privilégios. |
| [suid_sudo](privilege-escalation/suid_sudo/) | Imagem Docker `suid_sudo-sudo-maintenance`, com foco em abuso de binários SUID/sudo. |

**Como carregar as imagens:**

```bash
docker load -i privilege-escalation/PrivEscalationSmith/ctf-poxim-1.tar.gz
docker load -i privilege-escalation/suid_sudo/suid_sudo.tar.gz
```

Depois, execute o container da imagem correspondente:

```bash
docker run -it ctf-poxim-1:latest
docker run -it suid_sudo-sudo-maintenance:latest
```

## Requisitos

- [Docker](https://docs.docker.com/get-docker/) e Docker Compose
- `gcc`, `gdb`/`pwndbg` e `python3` para o desafio de Pwn
- Ferramentas de análise de binários e áudio para Reversing/Steganography (por exemplo: `file`, `strings`, `binwalk`, `Audacity`, `steghide`)

## Créditos

Desafios desenvolvidos pelos membros do **Serigy Hacker Club**.

- Filippi
- Kaskafta.

---

**Bons estudos e bom CTF!** 🚩
