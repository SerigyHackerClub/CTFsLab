#!/bin/sh
smbd --foreground --no-process-group --debug-stdout &
exec /usr/sbin/sshd -D -e
