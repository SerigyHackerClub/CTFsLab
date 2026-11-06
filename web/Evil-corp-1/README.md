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


A Evil Corp acabou de fazer um sistema de login para pagina admin, porém acho que eles não perceberam que o usuario sempre vai tentar alguma presepada, você vai tentar logar com o `admin` não importa qual senha ele tenha, você não irá precisar. Pelo menos foi oque o kaskafta falou!
