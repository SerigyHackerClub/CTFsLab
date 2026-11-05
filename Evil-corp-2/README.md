# SQLi Login Frontend

Página simples de login para testar SQL Injection com um backend Go.

## Rodando com Docker

Na raiz do projeto:

```bash
docker compose up -d --build
```

Acesse: [http://localhost:8080/login.html](http://localhost:8080/login.html)

Para parar:

```bash
docker compose down
```


### Dicas


A Evil Corp achava que uma mensagem genérica de "Login efetuado" impediria o vazamento de dados. 

Eles esqueceram que o comando `UNION` permite anexar os resultados da sua própria consulta à query original. Se você descobrir qual campo do banco é refletido no retorno da API, poderá usar essa "janela" para ler a senha do `admin` dos `users` que estão salvos.

Um amigo seu chamado Maxwell Estelionatario (Max Steel), conseguiu extrair como a tabela é representado, agora é com você para conseguir pegar a senha de `admin`.
+----+-----------+---------------------+-------+
| id | username  | password            | role  |
+----+-----------+---------------------+-------+
|  1 | admin     | s3nh4_sup3r_s3cr3t4 | admin |
|  2 | joao      | 123456              | user  |
|  3 | maria     | qwerty              | user  |
|  4 | visitante | guest               | user  |
+----+-----------+---------------------+-------+
