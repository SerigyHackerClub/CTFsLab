#!/bin/sh
# sem set -e — queremos que o container continue mesmo se um serviço falhar

echo "${FLAG}" > /home/morpheus/flag.txt
chown morpheus:morpheus /home/morpheus/flag.txt
chmod 600 /home/morpheus/flag.txt

echo "morpheus:${TELNET_PASS}" | chpasswd

if [ -n "${PASV_ADDRESS}" ]; then
  echo "pasv_address=${PASV_ADDRESS}" >> /etc/vsftpd.conf
fi

# sobe vsftpd em background
vsftpd /etc/vsftpd.conf &

# sobe "telnet" via socat: aceita conexão na 23 e executa /bin/login
socat TCP-LISTEN:23,reuseaddr,fork EXEC:/bin/login,pty,stderr,setsid,sigint,sane &

# mantém o container vivo
exec sleep infinity