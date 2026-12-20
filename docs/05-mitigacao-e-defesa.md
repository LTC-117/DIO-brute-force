# 05 — Mitigação, Hardening e Defesa

Conduzir simulações em laboratório só cumpre seu papel quando o aprendizado se converte em **controles defensivos concretos**. Este documento consolida as principais camadas de proteção (*defense in depth*) contra força bruta e *password spraying*.

---

## 1. Visão em Camadas (Defesa em Profundidade)

| Camada | Controle | Ataque que Mitiga |
| --- | --- | --- |
| **Identidade e Senha** | Senhas longas (passphrases), dicionário de bloqueio, sem credenciais padrão | Dicionário, força bruta, *password spraying* |
| **Autenticação** | MFA (FIDO2, TOTP, app autenticador) | Comprometimento mesmo após vazamento/acerto de senha |
| **Aplicação / Serviço** | *Rate limiting*, CAPTCHA adaptativo, tokens anti-CSRF, atraso exponencial | Automação em formulários web (`web-form`) |
| **Rede** | Firewall/ACL, VLAN administrativa, VPN, bloqueio de portas legadas (`21`, `139`, `445`) | Exposição direta e varredura externa |
| **Protocolo** | Substituir FTP por SFTP/FTPS, desabilitar SMBv1, exigir HTTPS e SMB Signing | *Sniffing*, *relay* e falhas legadas |
| **Monitoramento** | Fail2ban, SIEM, correlação de falhas por IP e por usuário | Força bruta contínua e *password spraying* lento |

---

## 2. Exemplo de Proteção Automática com Fail2ban

Em servidores Linux, o **Fail2ban** analisa logs continuamente e bloqueia temporariamente IPs que ultrapassam um limite de tentativas inválidas.

Exemplo conceitual de arquivo `/etc/fail2ban/jail.local`:

```ini
[DEFAULT]
bantime  = 1h
findtime = 10m
maxretry = 5

[sshd]
enabled = true

[vsftpd]
enabled = true
port    = ftp
logpath = /var/log/vsftpd.log
maxretry = 4
```

Para acompanhar bloqueios ativos:

```bash
sudo fail2ban-client status
sudo fail2ban-client status vsftpd
```

> Em ambientes com **NAT/proxy reverso**, certifique-se de registrar o IP real do cliente com cuidado (evitando confiar em cabeçalhos falsificáveis) para não bloquear todos os usuários legítimos de uma vez.

---

## 3. Hardening Específico por Serviço

### FTP → SFTP / FTPS

- Desative o serviço `vsftpd` caso não seja estritamente necessário.
- Prefira **SFTP** (sobre SSH) com autenticação por **chaves públicas** (`PasswordAuthentication no`).
- Caso o FTPS seja obrigatório por legado: desative `anonymous_enable=NO`, force TLS (`ssl_enable=YES`) e limite usuários com `chroot`.

### Aplicação Web (ex.: Login PHP / APIs)

- Use sempre **HTTPS** e método **POST** para credenciais.
- Implemente **tokens anti-CSRF** únicos por sessão/formulário.
- Aplique **limite de requisições** (ex.: no Nginx com `limit_req_zone` ou WAF).
- Retorne **mensagens genéricas** (`"Credenciais inválidas"`) sem indicar se o usuário existe.
- Utilize **hashing moderno** (`Argon2id` ou `bcrypt` com custo adequado).
- Adicione **MFA** para contas privilegiadas e painéis administrativos.

### SMB / Samba

Exemplo de diretivas recomendadas no `/etc/samba/smb.conf`:

```ini
[global]
   server min protocol = SMB2
   restrict anonymous = 2
   map to guest = never
   server signing = mandatory
   log level = 2
```

- Bloqueie `139/tcp` e `445/tcp` na borda da rede (nunca exponha SMB à internet).
- Monitore tentativas de login falhas (`NT_STATUS_LOGON_FAILURE`) em múltiplos usuários vindas do mesmo IP.

---

## 4. Detecção via Logs

O script defensivo [`scripts/analisar_logs_auth.py`](../scripts/analisar_logs_auth.py) demonstra como identificar rapidamente:

- **Endereços IP com excesso de falhas** (padrão clássico de força bruta);
- **Endereços IP testando vários usuários distintos** (padrão típico de *password spraying*).

Exemplo de uso:

```bash
python3 scripts/analisar_logs_auth.py caminho/do/auth.log --limite 5
```

---

## 5. Checklist de Revisão Pós-Auditoria

- [ ] Nenhuma credencial padrão (`admin/admin`, `msfadmin/msfadmin`, `root/toor`) permanece ativa.
- [ ] Serviços desnecessários foram desativados e portas foram restringidas via firewall.
- [ ] Protocolos em texto claro (FTP/HTTP sem TLS) foram substituídos por alternativas cifradas.
- [ ] Enumeração anônima em SMB foi desabilitada (`restrict anonymous = 2`).
- [ ] Políticas de *rate limiting* / bloqueio temporário foram testadas e validadas.
- [ ] Logs de autenticação estão sendo registrados, retidos e monitorados com alertas.
- [ ] Contas administrativas utilizam MFA e senhas exclusivas.
