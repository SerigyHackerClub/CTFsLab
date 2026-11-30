FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      openssh-server sudo vim python3 findutils && rm -rf /var/lib/apt/lists/*
RUN mkdir /run/sshd

RUN useradd -m -s /bin/bash daenerys && echo 'daenerys:khaleesi_de_ferro' | chpasswd
RUN useradd -m -s /bin/bash drogon  && useradd -m -s /bin/bash rhaegal && useradd -m -s /bin/bash viserion

RUN printf 'O fogo negro de Drogon revela:\nSERIGY{dracarys_a175a1}\n(alcancado via: sudo find)\n' \
      > /home/drogon/segredo.txt && chown drogon:drogon /home/drogon/segredo.txt && chmod 640 /home/drogon/segredo.txt
RUN printf 'O voo de Rhaegal traz a mensagem:\nSERIGY{dracarys_a175a1}\n(alcancado via: sudo python3)\n' \
      > /home/rhaegal/mensagem.txt && chown rhaegal:rhaegal /home/rhaegal/mensagem.txt && chmod 640 /home/rhaegal/mensagem.txt
RUN printf 'O gelo de Viserion grava nas pedras:\nSERIGY{dracarys_a175a1}\n(alcancado via: sudo vim)\n' \
      > /home/viserion/inscricao.txt && chown viserion:viserion /home/viserion/inscricao.txt && chmod 640 /home/viserion/inscricao.txt

RUN printf '%s\n' \
  'daenerys ALL=(drogon) NOPASSWD: /usr/bin/find' \
  'daenerys ALL=(rhaegal) NOPASSWD: /usr/bin/python3' \
  'daenerys ALL=(viserion) NOPASSWD: /usr/bin/vim' \
  > /etc/sudoers.d/dracarys && chmod 440 /etc/sudoers.d/dracarys && visudo -c

RUN printf 'Khaleesi,\nSeus tres dragoes guardam segredos. Encontre cada um.\n\n  Drogon  - usa /usr/bin/find\n  Rhaegal - usa /usr/bin/python3\n  Viserion - usa /usr/bin/vim\n\nDracarys.\n' \
      > /home/daenerys/README.txt && chown daenerys:daenerys /home/daenerys/README.txt

EXPOSE 22
CMD ["/usr/sbin/sshd","-D","-e"]
