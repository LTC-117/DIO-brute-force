# Scripts Auxiliares (Uso Educacional e Defensivo)

Todos os scripts desta pasta foram escritos sem dependências externas (apenas **Bash**, ferramentas padrão do Kali e **Python 3**).

| Script | Tipo | Finalidade |
| --- | --- | --- |
| [`verificar_lab.sh`](./verificar_lab.sh) | Diagnóstico de lab | Verifica se o IP alvo pertence a uma rede privada e checa portas `21`, `80`, `139` e `445`. |
| [`gerar_wordlist.py`](./gerar_wordlist.py) | Educacional (lab) | Gera variações simples (capitalização, sufixos numéricos) a partir de palavras-base para testes de laboratório. |
| [`analisar_logs_auth.py`](./analisar_logs_auth.py) | Defensivo | Analisa logs de autenticação (`auth.log` / `vsftpd.log` / formato texto) para detectar indícios de força bruta e *password spraying*. |

## Exemplos de Execução

```bash
# 1. Validar conectividade com a VM Metasploitable 2
chmod +x scripts/verificar_lab.sh
./scripts/verificar_lab.sh 192.168.56.102

# 2. Gerar uma wordlist personalizada de estudo
python3 scripts/gerar_wordlist.py --base lab,empresa,teste --anos 2025,2026 --saida wordlists/custom-lab.txt

# 3. Analisar um arquivo de log de autenticação (visão defensiva)
python3 scripts/analisar_logs_auth.py /var/log/auth.log --limite 5
```

> **Salvaguarda:** o script `verificar_lab.sh` recusa automaticamente endereços IP públicos, aceitando apenas redes privadas RFC1918 (`10.x.x.x`, `172.16-31.x.x`, `192.168.x.x`) e loopback (`127.x.x.x`).
