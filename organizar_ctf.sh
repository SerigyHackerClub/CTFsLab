#!/bin/bash
set -e

echo "=== 1. Criando todas as pastas dos Atos A1 a A8 por categoria ==="

# Web
for id in A1-01 A2-05 A3-04 A4-01 A4-03 A6-01 A6-05 A6-06 A7-06; do
    mkdir -p "web/$id"
done

# Redes e Linux
for id in A1-02 A1-03 A1-06 A4-05 A5-03 A5-05 A6-02 A6-03 A6-04; do
    mkdir -p "redes-linux/$id"
done

# Forense
for id in A3-01 A3-03 A3-05 A4-02 A4-04 A5-04 A7-01 A7-02 A7-03 A7-05 A8-03 A8-05 A8-06; do
    mkdir -p "forense/$id"
done

# Cripto
for id in A2-03 A2-06 A3-02 A4-06 A5-01 A5-02 A5-06 A8-02; do
    mkdir -p "Cripto/$id"
done

# OSINT[cite: 1]
for id in A1-04 A1-05 A2-01 A2-02 A2-04 A3-06 A7-04 A8-01 A8-04; do
    mkdir -p "OSINT/$id"
done

echo "=== 2. Organizando arquivos existentes em dist/ e padronizando nomes ==="

# Cripto: A5-02 (Runas de Moria)[cite: 1]
if [ -f "Cripto/A5-02/LEIAME.txt" ]; then
    mkdir -p "Cripto/A5-02/dist"
    mv Cripto/A5-02/*.txt Cripto/A5-02/*.bin Cripto/A5-02/*.hex "Cripto/A5-02/dist/" 2>/dev/null || true
fi

# Forense: A5-04 (Olho de Sauron)[cite: 1]
if [ -f "forense/A5-04/olho.core.176235" ]; then
    mkdir -p "forense/A5-04/dist"
    mv "forense/A5-04/olho.core.176235" "forense/A5-04/dist/olho.core"
    [ -f "forense/A5-04/README.md" ] && mv "forense/A5-04/README.md" "forense/A5-04/dist/"
fi

# Forense: A8-06 (Caça a Red John)[cite: 1]
if [ -d "forense/A8-06caca-a-red-john/dist" ]; then
    mv forense/A8-06caca-a-red-john/dist "forense/A8-06/"
    rmdir "forense/A8-06caca-a-red-john" 2>/dev/null || true
fi

# OSINT: mover artefatos soltos para dist/[cite: 1]
for item in \
    "OSINT/A1-04:*.zip" \
    "OSINT/A2-01:*.jpg" \
    "OSINT/A2-02:*.pdf" \
    "OSINT/A2-04:*.eml" \
    "OSINT/A7-04:*.bin" \
    "OSINT/A8-01:*.*" \
    "OSINT/A8-04:*.zip"; do
    dir="${item%%:*}"
    pattern="${item##*:}"
    if ls $dir/$pattern >/dev/null 2>&1; then
        mkdir -p "$dir/dist"
        mv $dir/$pattern "$dir/dist/"
    fi
done

echo "=== 3. Vinculando pastas fora da lista de exclusão aos seus IDs ==="

# web/Credencial_da_Muralha -> web/A6-01[cite: 1]
if [ -d "web/Credencial_da_Muralha" ]; then
    mv web/Credencial_da_Muralha/* "web/A6-01/"
    rmdir "web/Credencial_da_Muralha"
fi

# web/Sequencial-dms -> web/A2-05 (IDOR - Arquivos do CBI)[cite: 1]
if [ -d "web/Sequencial-dms" ]; then
    mv web/Sequencial-dms/* "web/A2-05/"
    rmdir "web/Sequencial-dms"
fi

# redes-linux/suid_sudo -> redes-linux/A4-05 (SUID do Mr. Robot)[cite: 1]
if [ -f "redes-linux/suid_sudo/suid_sudo.tar.gz" ]; then
    mv "redes-linux/suid_sudo/suid_sudo.tar.gz" "redes-linux/A4-05/"
    rmdir "redes-linux/suid_sudo" 2>/dev/null || true
fi

# redes-linux/PrivEscalationSmith (poxim 1..3 -> A1-02, A1-03, A1-06)[cite: 1]
if [ -d "redes-linux/PrivEscalationSmith" ]; then
    [ -f "redes-linux/PrivEscalationSmith/ctf-poxim-1.tar.gz" ] && mv "redes-linux/PrivEscalationSmith/ctf-poxim-1.tar.gz" "redes-linux/A1-02/"
    [ -f "redes-linux/PrivEscalationSmith/ctf-poxim-2.tar.gz" ] && mv "redes-linux/PrivEscalationSmith/ctf-poxim-2.tar.gz" "redes-linux/A1-03/"
    [ -f "redes-linux/PrivEscalationSmith/ctf-poxim-3.tar.gz" ] && mv "redes-linux/PrivEscalationSmith/ctf-poxim-3.tar.gz" "redes-linux/A1-06/"
fi

echo "Concluído! Estrutura A1 a A8 criada e pastas preservadas intactas."
