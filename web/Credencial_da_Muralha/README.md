# Credencial da Muralha

Laboratório web **fácil** inspirado em Game of Thrones. O site público da Patrulha da Noite é simples e não linka o terminal interno — mas o painel de comando do Castelo Negro ficou escondido e com uma credencial padrão. O objetivo é encontrar esse painel, descobrir a credencial, entrar e recuperar a flag.

| Campo | Valor |
| --- | --- |
| Categoria | Web |
| Dificuldade | Fácil |
| Tema | Game of Thrones |
| Tipo | Container |
| Pontos | 50 |
| Tempo estimado | 15 min |
| ID | `credencial_da_muralha_6f25d1` |
| Vulnerabilidade | Credencial padrão em painel administrativo |

> **Aviso:** vulnerabilidade intencional para uso local/educacional. Não exponha à internet, não use dados reais e não reutilize este código em produção.

## Rodando com Docker

Na raiz do projeto:

```bash
docker compose up -d --build
```

Acesse [http://localhost:8080](http://localhost:8080). Se a porta 8080 já estiver ocupada por outro laboratório, altere o mapeamento em `compose.yaml` (por exemplo, `"8081:8080"`) e acesse a nova porta.

Para parar:

```bash
docker compose down
```

Também é possível usar o `Makefile`: `make up`, `make logs`, `make down`.

## Enunciado (para o jogador)

> A Patrulha da Noite mantém um site público em `/`, mas o terminal de comando do Castelo Negro não aparece em nenhum menu. Encontre o caminho escondido, identifique-se e resgate o relatório confidencial. Dizem que a custódia da Muralha está nas mãos de quem usa a credencial mais óbvia.

**Dica 1:** o `robots.txt` costuma denunciar caminhos que "não deveriam" ser indexados.
**Dica 2:** pares de usuário/senha comuns. Pense em `admin:admin` e `admin:password`.

## Solução (spoiler)

1. Abra `http://localhost:8080` — homepage pública, sem links para o painel.
2. Faça recon: `curl http://localhost:8080/robots.txt` revela `Disallow: /admin`.
3. Acesse `http://localhost:8080/admin` para abrir a tela de identificação.
4. No formulário, tente `admin` / `admin` (também funciona `admin` / `password`).
5. A autenticação cria uma sessão (`nights_watch_session`) e redireciona para `/dashboard`.
6. O painel carrega `GET /api/flag` e exibe a flag:

```
SERIGY{cr3d3nc1al_padrao_da_muralha_6f25d1}
```

Sem a sessão válida, `/dashboard` redireciona para `/` e `/api/flag` responde `401`. Se já houver sessão ativa, `/admin` redireciona direto para `/dashboard`.

## Estrutura

```
.
├── Dockerfile        # build multi-stage (Go -> scratch)
├── compose.yaml      # publica 8080, container isolado
├── go.mod
├── main.go           # rotas, sessão em memória, flag embutida
├── Makefile
└── static/
    ├── index.html    # homepage pública (sem links para o admin)
    ├── admin.html    # tela de login escondida em /admin
    ├── dashboard.html# painel com a flag
    ├── robots.txt    # pista de recon que aponta /admin
    ├── styles.css
    ├── login.js
    └── dashboard.js
```

## Mitigação (mundo real)

Credenciais padrão nunca devem chegar à produção. Force a troca no primeiro login, desative ou remova contas de demonstração, aplique senhas fortes e exclusivas, adicione MFA e bloqueie tentativas repetidas. Além disso, a sessão deste laboratório é apenas ilustrativa: em produção, use cookies assinados, `Secure`, rotação de sessão e armazenamento seguro do estado.
