# Evil-corp-1 - SQL Injection no login

Página de login da Evil Corp com backend Go + SQLite.

Dificuldade: fácil

## Rodando com Docker

Na pasta deste desafio:

```bash
docker compose up -d --build
```

| O que | URL |
| --- | --- |
| Frontend | http://localhost:8080/login.html |
| API direta (testes) | http://localhost:5501/login |

O nginx do frontend encaminha `POST /login` para o backend `backend:5500` na rede interna, então o navegador não precisa de CORS nem de `localhost:5500`. A porta `5501` expõe a API diretamente para testes com `curl`.

Para parar:

```bash
docker compose down
```

> Para subir junto com Evil-corp-2, A6-06 e A7-06, use `./lab.sh up` na raiz do repositório. A tabela com portas e IPs de todas as máquinas está no [README principal](../../README.md).

### Dicas

A Evil Corp acabou de fazer um sistema de login para pagina admin, porém acho que eles não perceberam que o usuario sempre vai tentar alguma presepada, você vai tentar logar com o `admin` não importa qual senha ele tenha, você não irá precisar. Pelo menos foi oque o kaskafta falou!
