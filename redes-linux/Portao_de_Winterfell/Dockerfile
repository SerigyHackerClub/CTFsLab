FROM alpine:3.20

RUN apk add --no-cache openssh sudo && \
    ssh-keygen -A && \
    adduser -D -s /bin/sh ned_stark && \
    echo "ned_stark:lajcmagja89" | chpasswd && \
    echo "ned_stark ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/ned_stark && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config && \
    sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin no/' /etc/ssh/sshd_config && \
    echo "SERIGY{portao_de_winterfell}" > /home/ned_stark/flag.txt && \
    chown ned_stark:ned_stark /home/ned_stark/flag.txt && \
    chmod 600 /home/ned_stark/flag.txt

EXPOSE 22
RUN sed -i \
      -e '/^[#[:space:]]*MaxAuthTries/d' \
      -e '/^[#[:space:]]*MaxStartups/d' \
      -e '/^[#[:space:]]*PerSourceMaxStartups/d' \
      -e '/^[#[:space:]]*LoginGraceTime/d' \
      /etc/ssh/sshd_config && \
    printf '%s\n' \
      'MaxAuthTries 100000' \
      'MaxStartups 10000:30:20000' \
      'PerSourceMaxStartups 10000' \
      'LoginGraceTime 0' >> /etc/ssh/sshd_config

CMD ["/usr/sbin/sshd", "-D", "-e"]
