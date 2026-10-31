# SQLi Login Frontend

Página simples de login para testar SQL Injection com um backend Go.

Dificuldade: fácil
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
