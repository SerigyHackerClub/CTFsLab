FROM debian:12-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
      openssh-server gcc libc6-dev cron passwd \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /run/sshd \
    && useradd -m -s /bin/bash elliot
WORKDIR /opt/build
COPY check_status.c .
# SUID root, path hijack: o binario chama "whoami" sem caminho absoluto.
RUN gcc -o /usr/local/bin/check_status check_status.c \
    && chown root:root /usr/local/bin/check_status \
    && chmod 4755 /usr/local/bin/check_status
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
ENV ROOT_PASS="toor" \
    ELLIOT_PASS="friendship123" \
    FLAG="SERIGY{suid_do_mr_robot_4e4f66}"
EXPOSE 22
ENTRYPOINT ["/entrypoint.sh"]
