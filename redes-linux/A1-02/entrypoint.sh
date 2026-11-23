#!/bin/sh
set -e
# Flag e senha podem ser injetadas por variável de ambiente
echo "${FLAG}" > /home/morpheus/flag.txt
chown morpheus:morpheus /home/morpheus/flag.txt
chmod 600 /home/morpheus/flag.txt
echo "morpheus:${TELNET_PASS}" | chpasswd
# IP público (EC2) para o modo passivo do FTP
if [ -n "${PASV_ADDRESS}" ]; then
  echo "pasv_address=${PASV_ADDRESS}" >> /etc/vsftpd.conf
fi
vsftpd /etc/vsftpd.conf &
exec busybox telnetd -F -p 23 -l /bin/login
