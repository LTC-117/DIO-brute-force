#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Uso: $0 <IP_PRIVADO_DO_ALVO>"
  echo "Exemplo: $0 192.168.56.102"
  exit 1
fi

TARGET_IP="$1"

# Permite apenas enderecos IPv4 privados (RFC1918) ou loopback para manter o uso em laboratorio.
if [[ ! "$TARGET_IP" =~ ^(127\.|10\.|192\.168\.|172\.(1[6-9]|2[0-9]|3[0-1])\.)([0-9]{1,3}\.){0,2}[0-9]{1,3}$ ]]; then
  echo "[!] Bloqueado: informe um endereco IPv4 privado de laboratorio (ex.: 192.168.56.102)."
  exit 2
fi

echo "[*] Verificando conectividade ICMP com ${TARGET_IP}..."
if ping -c 2 -W 2 "$TARGET_IP" >/dev/null 2>&1; then
  echo "[+] Host ${TARGET_IP} respondeu ao ping."
else
  echo "[-] Host ${TARGET_IP} nao respondeu ao ping (verifique a rede Host-Only ou firewall)."
fi

echo ""
echo "[*] Verificando portas de laboratorio (21, 80, 139, 445)..."
if command -v nmap >/dev/null 2>&1; then
  nmap -Pn -sV -p 21,80,139,445 "$TARGET_IP"
else
  for PORT in 21 80 139 445; do
    if timeout 2 bash -c "</dev/tcp/${TARGET_IP}/${PORT}" 2>/dev/null; then
      echo "[+] Porta ${PORT}/tcp aberta"
    else
      echo "[-] Porta ${PORT}/tcp fechada ou filtrada"
    fi
  done
fi
