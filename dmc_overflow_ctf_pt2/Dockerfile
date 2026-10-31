FROM debian:bookworm

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        gcc gdb libc6-dev python3 binutils file xxd  curl  ca-certificates xz-utils neovim vim nano
WORKDIR /lab

RUN curl --proto '=https' --tlsv1.2 -LsSf 'https://install.pwndbg.re' | sh -s -- -t pwndbg-gdb 
COPY dmc_overflow .
COPY payload.py .
COPY buffer-overflow.c .

CMD ["/bin/bash"]

