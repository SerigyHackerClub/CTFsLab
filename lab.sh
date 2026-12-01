#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [ -z "${HOST_IP:-}" ]; then
  HOST_IP="$(ip route get 1.1.1.1 2>/dev/null | awk '{for (i = 1; i <= NF; i++) if ($i == "src") { print $(i + 1); exit }}' || true)"
fi
if [ -z "${HOST_IP:-}" ]; then
  HOST_IP="$(hostname -I 2>/dev/null | awk '{print $1}' || true)"
fi
HOST_IP="${HOST_IP:-127.0.0.1}"
export HOST_IP

DOCKER=(docker)

usage() {
  cat <<'EOF'
Uso: ./lab.sh <comando>

Comandos:
  up       build + sobe todas as maquinas de rede e aguarda os healthchecks
  down     para os containers (mantem o volume do A6-06)
  clean    para e remove containers, redes e volume
  restart  reinicia os containers
  status   mostra status, portas e IP de cada maquina (padrao)
  logs     acompanha os logs de todos os servicos
EOF
}

detect_docker() {
  if ! command -v docker >/dev/null 2>&1; then
    echo "Erro: docker nao encontrado no PATH." >&2
    echo "Instale com:" >&2
    echo "  sudo apt update && sudo apt install -y docker.io docker-compose-v2" >&2
    echo "  sudo usermod -aG docker \"$USER\"" >&2
    exit 1
  fi

  if ! docker compose version >/dev/null 2>&1; then
    echo "Erro: Docker Compose v2 nao encontrado (use 'docker compose')." >&2
    echo "Instale com: sudo apt install -y docker-compose-v2" >&2
    exit 1
  fi

  if docker info >/dev/null 2>&1; then
    DOCKER=(docker)
  elif [ -S /var/run/docker.sock ]; then
    DOCKER=(sudo env "HOST_IP=$HOST_IP" docker)
    echo "Aviso: sem permissao no /var/run/docker.sock; usando 'sudo docker'." >&2
    echo "Para nao pedir senha, rode: sudo usermod -aG docker \"$USER\" e abra um novo terminal." >&2
  else
    echo "Erro: daemon do Docker nao esta acessivel." >&2
    echo "Verifique com: sudo systemctl status docker" >&2
    exit 1
  fi
}

container_status() {
  "${DOCKER[@]}" inspect -f '{{.State.Status}}' "$1" 2>/dev/null || true
}

container_ips() {
  "${DOCKER[@]}" inspect \
    -f '{{range $nome, $rede := .NetworkSettings.Networks}}{{$nome}}={{$rede.IPAddress}} {{end}}' \
    "$1" 2>/dev/null | sed 's/ $//' || true
}

print_section() {
  printf '\n== %s ==\n' "$1"
}

print_row() {
  local maquina="$1" container="$2" portas="$3" acesso="$4"
  local estado ips
  estado="$(container_status "$container")"
  [ -n "$estado" ] || estado="ausente"
  ips="$(container_ips "$container")"
  [ -n "$ips" ] || ips="-"
  printf '%-24s %-28s %-9s %-16s %-48s %s\n' \
    "$maquina" "$container" "$estado" "$portas" "$acesso" "$ips"
}

status() {
  detect_docker

  printf 'Host para acesso: %s (use HOST_IP=... para trocar)\n' "$HOST_IP"
  printf '%-24s %-28s %-9s %-16s %-48s %s\n' \
    "MAQUINA" "CONTAINER" "STATUS" "PORTAS" "ACESSO" "REDE/IP"
  printf '%-24s %-28s %-9s %-16s %-48s %s\n' \
    "------------------------" "----------------------------" "---------" \
    "----------------" "------------------------------------------------" \
    "------------------------------"

  print_section "WEB / HTTP"
  print_row "Evil-corp-1 (web)"      "ctf-evil-corp-1-frontend" "8080"  "http://$HOST_IP:8080/login.html"
  print_row "Evil-corp-1 (API)"      "ctf-evil-corp-1-backend"  "5501"  "http://$HOST_IP:5501/login"
  print_row "Evil-corp-2 (web)"      "ctf-evil-corp-2-frontend" "8081"  "http://$HOST_IP:8081/login.html"
  print_row "Evil-corp-2 (API)"      "ctf-evil-corp-2-backend"  "5502"  "http://$HOST_IP:5502/login"
  print_row "A1-01 (Matrix)"         "ctf-web-a1-01"            "8090"  "http://$HOST_IP:8090/"
  print_row "A2-05 (IDOR CBI)"       "ctf-web-a2-05"            "8091"  "http://localhost:8091/ (so localhost)"
  print_row "A3-04 (Miami Metro)"    "ctf-web-a3-04"            "8092"  "http://$HOST_IP:8092/"
  print_row "A4-01 (robots.txt)"     "ctf-web-a4-01"            "8093"  "http://$HOST_IP:8093/"
  print_row "A4-03 (fsociety)"       "ctf-web-a4-03"            "8094"  "http://$HOST_IP:8094/"
  print_row "A6-01 (Muralha)"        "ctf-web-a6-01"            "8095"  "http://$HOST_IP:8095/"
  print_row "A6-06 (Alem da Muralha)" "ctf-a6-06-painel"        "8082"  "http://$HOST_IP:8082/"
  print_row "A7-06 (Rede Fate)"      "ctf-a7-06-painel"         "8083"  "http://$HOST_IP:8083/"
  print_row "OSINT A1-05 (Beto)"     "ctf-osint-a1-05"          "8096"  "http://$HOST_IP:8096/"
  print_row "OSINT A3-06 (Trinity)"  "ctf-osint-a3-06"          "8097"  "http://$HOST_IP:8097/"

  print_section "REDES / SERVICOS"
  print_row "A1-02 (FTP Zion)"       "ctf-redes-a1-02"          "2121,30000-30010" "ftp://$HOST_IP:2121"
  print_row "A1-02 (Telnet Zion)"    "ctf-redes-a1-02"          "2323"  "telnet $HOST_IP 2323"
  print_row "A1-03 (Grota HTTP)"     "ctf-redes-a1-03"          "8098"  "http://$HOST_IP:8098/"
  print_row "A1-03 (Banner)"         "ctf-redes-a1-03"          "47831" "nc $HOST_IP 47831"
  print_row "A1-06 (FTP Lampiao)"    "ctf-redes-a1-06"          "2122"  "ftp://$HOST_IP:2122"
  print_row "A1-06 (Backdoor)"       "ctf-redes-a1-06"          "6200"  "nc $HOST_IP 6200"
  print_row "A4-05 (SSH Mr. Robot)"  "ctf-redes-a4-05"          "2224"  "ssh -p 2224 elliot@$HOST_IP"
  print_row "A5-03 (SMB Rohirrim)"   "ctf-redes-a5-03"          "4445"  "smbclient -p 4445 -L $HOST_IP"
  print_row "A5-03 (SSH Eomer)"      "ctf-redes-a5-03"          "2222"  "ssh -p 2222 eomer@$HOST_IP"
  print_row "A5-05 (Portao Negro)"   "ctf-redes-a5-05"          "8099"  "http://$HOST_IP:8099/"
  print_row "A5-05 (Knock)"          "ctf-redes-a5-05"          "7001-7003" "knock $HOST_IP 7001 7003 7002"
  print_row "A5-05 (Servico oculto)" "ctf-redes-a5-05"          "7777"  "curl http://$HOST_IP:7777/"
  print_row "A6-03 (SSH Daenerys)"   "ctf-redes-a6-03"          "2225"  "ssh -p 2225 daenerys@$HOST_IP"
  print_row "A6-04 (SSH Tywin)"      "ctf-redes-a6-04"          "2226"  "ssh -p 2226 tywin@$HOST_IP"
  print_row "A6-04 (NFS Casterly)"   "ctf-redes-a6-04"          "111,2049" "showmount -e $HOST_IP"
  print_row "Winterfell (SSH)"       "ctf-winterfell-ssh"       "2227"  "ssh -p 2227 ned_stark@$HOST_IP"

  print_section "SERVICOS INTERNOS (nao publicados no host)"
  print_row "A6-06 Redis"            "ctf-a6-06-redis"          "6379"  "somente rede muralha"
  print_row "A7-06 Cache"            "ctf-a7-06-cache"          "7000"  "somente rede fate"
}

case "${1:-status}" in
  up)
    detect_docker
    if ! "${DOCKER[@]}" compose up -d --build --wait; then
      echo "Falha ao subir um ou mais servicos. Estado atual:" >&2
      status || true
      exit 1
    fi
    echo
    status
    ;;
  down)
    detect_docker
    "${DOCKER[@]}" compose down --remove-orphans
    ;;
  clean)
    detect_docker
    "${DOCKER[@]}" compose down --volumes --remove-orphans
    ;;
  restart)
    detect_docker
    "${DOCKER[@]}" compose restart
    echo
    status
    ;;
  status | ps)
    status
    ;;
  logs)
    detect_docker
    "${DOCKER[@]}" compose logs -f --tail=100
    ;;
  -h | --help | help)
    usage
    ;;
  *)
    usage >&2
    exit 1
    ;;
esac
