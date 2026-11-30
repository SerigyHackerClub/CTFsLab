FROM debian:12-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
      vsftpd busybox login passwd socat \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /var/run/vsftpd/empty /srv/ftp/pub \
    && useradd -m -s /bin/bash morpheus
COPY ftp_files/ /srv/ftp/pub/
COPY vsftpd.conf /etc/vsftpd.conf
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh \
    && mv /srv/ftp/pub/LEIA-ME.txt /srv/ftp/LEIA-ME.txt \
    && chown -R root:root /srv/ftp && chmod -R a+rX /srv/ftp && chmod a-w /srv/ftp
ENV FLAG="SERIGY{zion_mainframe_ad7b85}" \
    TELNET_PASS="w4k3_up_n30" \
    PASV_ADDRESS=""
EXPOSE 21 23 30000-30010
ENTRYPOINT ["/entrypoint.sh"]