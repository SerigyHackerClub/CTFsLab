# Dmc overflow
Author: Kaskafta
Este CTF é um desafio clássico de Buffer Overflow (Exploitation de Binário / pwn) com temática do jogo Devil May Cry. 
Dificuldade: média.

## Objetivos
Conseguir ativar a função `jackpot()` que nunca é chamada no código, utilizando o `payload.py` para construir o payload.

## Ferramentas para solução
- source-code
- pwngdb ou gdb
- nvim, nano ...

## build
```shell
make build
make run
```