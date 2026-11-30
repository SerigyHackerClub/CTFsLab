FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      nfs-kernel-server openssh-server && rm -rf /var/lib/apt/lists/* && mkdir -p /run/sshd

RUN mkdir -p /srv/casterly/cofre && \
    useradd -m -s /bin/bash tywin && echo 'tywin:leao_de_rocha_castelo' | chpasswd && \
    printf 'Um Lannister sempre paga suas dividas.\nMas o cofre real fica trancado para quem nao e dono.\n' \
      > /srv/casterly/cofre/leiame.txt && \
    printf 'SERIGY{minas_de_casterly_512551}\n' > /root/flag_root.txt && chmod 600 /root/flag_root.txt && \
    chown -R root:root /srv/casterly && chmod -R 755 /srv/casterly

RUN printf '/srv/casterly *(rw,sync,no_subtree_check,insecure,no_root_squash)\n' > /etc/exports

RUN printf '#!/bin/sh\nrpcbind || true\n/usr/sbin/rpc.mountd\n/usr/sbin/rpc.nfsd 8\nexportfs -ra\nexec /usr/sbin/sshd -D -e\n' \
      > /entrypoint.sh && chmod +x /entrypoint.sh

EXPOSE 22 111 2049
CMD ["/entrypoint.sh"]
