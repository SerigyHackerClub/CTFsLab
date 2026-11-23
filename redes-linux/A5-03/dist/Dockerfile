FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends samba openssh-server && \
    rm -rf /var/lib/apt/lists/* && mkdir -p /run/sshd /srv/rohan
# usuario do proximo servico (SSH): credencial vazada no share
RUN useradd -m -s /bin/bash eomer && echo 'eomer:cavalo_de_edoras_74' | chpasswd
COPY share/ /srv/rohan/
COPY smb.conf /etc/samba/smb.conf
RUN echo 'SERIGY{os_rohirrim_5620ce}' > /home/eomer/flag.txt && \
    chown eomer:eomer /home/eomer/flag.txt && chmod 600 /home/eomer/flag.txt && \
    chmod -R a+rX /srv/rohan && \
    sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
EXPOSE 445 22
CMD ["/entrypoint.sh"]
