# Arquivos do CBI — laboratório IDOR

Laboratório educacional autocontido para demonstrar uma falha de autorização por referência direta a objeto (IDOR). A sessão simulada é de Jane, que deveria consultar somente os casos sob sua responsabilidade. A API retorna casos fictícios por ID sem validar se pertencem a essa identidade.

> **Aviso:** vulnerabilidade intencional para uso local. Não exponha o serviço à internet, não use dados reais e não reutilize este código em produção.

## Executar com Docker

Na pasta `web/A2-05`:

```sh
docker compose up --build
```

Abra <http://localhost:8080>. A porta é publicada somente no endereço local `127.0.0.1`. Para encerrar, use `Ctrl+C` ou execute `docker compose down`.

## Exercício

1. Acesse `http://localhost:8080/caso?id=17`.
2. Altere o parâmetro `id` para visualizar casos associados a outros agentes.
3. O caso protegido contém a flag `SERIGY{arquivos_do_cbi_2b8132}`.

A rota `GET /api/casos/{id}` não compara o proprietário do caso com a identidade enviada em `X-Lab-User`. A diferença entre localizar um objeto e autorizar seu acesso é o ponto do exercício.

## Mitigação

Em uma aplicação real, a identidade deve vir de uma sessão autenticada e o servidor deve verificar autorização para cada objeto. Por exemplo, a consulta deve buscar o documento pelo ID **e** pelo proprietário autorizado; se não houver correspondência, responder com `404` ou `403`. IDs imprevisíveis, sozinhos, não corrigem IDOR.

## Testes

```sh
go test ./...
```
