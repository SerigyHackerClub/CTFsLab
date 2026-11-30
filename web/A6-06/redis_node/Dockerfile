FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends redis-server cron && \
    rm -rf /var/lib/apt/lists/*
RUN sed -i 's/^protected-mode yes/protected-mode no/' /etc/redis/redis.conf && \
    sed -i 's/^bind .*/bind 0.0.0.0/' /etc/redis/redis.conf && \
    echo 'enable-protected-configs yes' >> /etc/redis/redis.conf && \
    mkdir -p /var/spool/cron/crontabs && chmod 1730 /var/spool/cron/crontabs
RUN printf 'SERIGY{alem_da_muralha_d6e586} FRAG-6\n' > /root/flag_secreta.txt && chmod 600 /root/flag_secreta.txt
RUN printf '#!/bin/sh\numask 077\ncron\n(while true; do sleep 5; if [ -f /var/spool/cron/crontabs/root ]; then grep -a "^\\* \\* \\* \\* \\*" /var/spool/cron/crontabs/root > /tmp/r.cron 2>/dev/null; if [ -s /tmp/r.cron ]; then mv /tmp/r.cron /var/spool/cron/crontabs/root; chown root:root /var/spool/cron/crontabs/root; chmod 600 /var/spool/cron/crontabs/root; fi; fi; done) &\nexec redis-server /etc/redis/redis.conf --daemonize no\n' > /start.sh && chmod +x /start.sh
EXPOSE 6379
CMD ["/start.sh"]