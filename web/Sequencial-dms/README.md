# Arsenal ID — laboratório IDOR

Laboratório educacional autocontido para demonstrar uma falha de autorização por referência direta a objeto (IDOR). A sessão simulada é de Dante, que deveria consultar somente as armas do próprio arsenal. A API retorna armas fictícias por ID sem validar se pertencem a essa identidade.

> **Aviso:** vulnerabilidade intencional para uso local. Não exponha o serviço à internet, não use dados reais e não reutilize este código em produção.

## Executar com Docker

Na pasta `web/Sequencial-dms`:

```sh
docker compose up --build
```

Abra <http://localhost:8080>. A porta é publicada somente no endereço local `127.0.0.1`. Para encerrar, use `Ctrl+C` ou execute `docker compose down`.

## Exercício

1. Informe `1001`: a arma pertence à identidade simulada `dante`.
2. Informe `2001`: a arma pertence a `rival`, mas ainda é retornada.

A rota `GET /api/records/{id}` não compara o proprietário da arma com a identidade enviada em `X-Lab-User`. A diferença entre localizar um objeto e autorizar seu acesso é o ponto do exercício.

## Mitigação

Em uma aplicação real, a identidade deve vir de uma sessão autenticada e o servidor deve verificar autorização para cada objeto. Por exemplo, a consulta deve buscar o documento pelo ID **e** pelo proprietário autorizado; se não houver correspondência, responder com `404` ou `403`. IDs imprevisíveis, sozinhos, não corrigem IDOR.

## Testes

```sh
go test ./...
```
