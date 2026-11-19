SERVICE = winterfell-ssh

.PHONY: up build rebuild down logs shell status check-ssh

## Sobe apenas a maquina vitima em background
up:
	docker compose up -d $(SERVICE)

## Faz o build da imagem e sobe a vitima
build:
	docker compose up -d --build $(SERVICE)

## Forca um rebuild limpo (sem cache) e reinicia a vitima
rebuild:
	docker compose build --no-cache $(SERVICE)
	docker compose up -d --force-recreate $(SERVICE)

## Para e remove o container da vitima
down:
	docker compose rm -sf $(SERVICE)

## Mostra os logs do sshd em tempo real
logs:
	docker compose logs -f $(SERVICE)

## Abre um shell dentro da maquina vitima
shell:
	docker compose exec $(SERVICE) /bin/sh

## Verifica o status do container
status:
	docker compose ps $(SERVICE)

## Valida se os limites do sshd foram aplicados corretamente
check-ssh:
	docker compose exec $(SERVICE) /usr/sbin/sshd -T | grep -E "maxauthtries|maxstartups|persourcemaxstartups"
