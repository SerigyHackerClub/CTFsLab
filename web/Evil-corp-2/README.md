# Evil-corp-2 - SQL Injection UNION

Página de login da Evil Corp com backend Go + SQLite.

## Rodando com Docker

Na pasta deste desafio:

```bash
docker compose up -d --build
```

| O que | URL |
| --- | --- |
| Frontend | http://localhost:8081/login.html |
| API direta (testes) | http://localhost:5502/login |

O nginx do frontend encaminha `POST /login` para o backend `backend:5500` na rede interna, então o navegador não precisa de CORS nem de `localhost:5500`. A porta `5502` expõe a API diretamente para testes com `curl`.

Para parar:

```bash
docker compose down
```

> Para subir junto com Evil-corp-1, A6-06 e A7-06, use `./lab.sh up` na raiz do repositório. A tabela com portas e IPs de todas as máquinas está no [README principal](../../README.md).

### Dicas

A Evil Corp achava que uma mensagem genérica de "Login efetuado" impediria o vazamento de dados.

Eles esqueceram que o comando `UNION` permite anexar os resultados da sua própria consulta à query original. Se você descobrir qual campo do banco é refletido no retorno da API, poderá usar essa "janela" para ler a senha do `admin` dos `users` que estão salvos.

Um amigo seu chamado Maxwell Estelionatario (Max Steel), conseguiu extrair como a tabela é representado, agora é com você para conseguir pegar a senha de `admin`.

```text
+----+-----------+---------------------+-------+
| id | username  | password            | role  |
+----+-----------+---------------------+-------+
|  1 | admin     | s3nh4_sup3r_s3cr3t4 | admin |
|  2 | joao      | 123456              | user  |
|  3 | maria     | qwerty              | user  |
|  4 | visitante | guest               | user  |
+----+-----------+---------------------+-------+
```
