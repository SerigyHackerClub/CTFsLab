#!/bin/bash
set -e
echo "root:${ROOT_PASS:-toor}" | chpasswd
echo "elliot:${ELLIOT_PASS:-friendship123}" | chpasswd
echo "${FLAG}" > /root/flag.txt
chmod 600 /root/flag.txt
mkdir -p /opt/mr_robot
cat > /opt/mr_robot/update.sh <<'SH'
#!/bin/bash
# script de manutencao rodado pelo cron como root
echo "verificacao de rotina em $(date)" >> /var/log/mr_robot_update.log
SH
chmod 777 /opt/mr_robot/update.sh   # vulnerabilidade intencional: gravavel por qualquer usuario
chown root:root /opt/mr_robot/update.sh
echo "* * * * * root /opt/mr_robot/update.sh" > /etc/cron.d/mr_robot
chmod 644 /etc/cron.d/mr_robot
service cron start
exec /usr/sbin/sshd -D
