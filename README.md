# Auditoria de Força Bruta com Kali Linux e Medusa (Laboratório DIO)

> [!CAUTION]
> **Aviso Ético e Legal:** Todo o conteúdo deste repositório tem finalidade **estritamente educacional** e foi estruturado para ser aplicado exclusivamente em **ambientes controlados e isolados** (como VMs próprias no VirtualBox em rede *Host-Only*), com autorização explícita. Testar credenciais contra sistemas, redes ou contas sem permissão é ilegal.

Este repositório reúne a documentação técnica, *wordlists* educacionais, scripts auxiliares e diagramas conceituais do desafio prático da **DIO (Digital Innovation One)** sobre simulação de ataques de força bruta com **Kali Linux** e **Medusa** em serviços **FTP**, **Formulário Web (DVWA)** e **SMB**, acompanhado de recomendações de mitigação e endurecimento (*hardening*).

---

## Sumário

- [Objetivos de Aprendizagem](#objetivos-de-aprendizagem)
- [Arquitetura do Laboratório](#arquitetura-do-laboratório)
- [Estrutura do Repositório](#estrutura-do-repositório)
- [Resumo dos Cenários Documentados](#resumo-dos-cenários-documentados)
- [Fluxo Metodológico e Defesa](#fluxo-metodológico-e-defesa)
- [Guia Rápido de Uso no Laboratório](#guia-rápido-de-uso-no-laboratório)
- [Principais Recomendações de Mitigação](#principais-recomendações-de-mitigação)
- [Evidências e Capturas de Tela](#evidências-e-capturas-de-tela)
- [Referências](#referências)
- [Licença](#licença)

---

## Objetivos de Aprendizagem

- Compreender como funcionam ataques de força bruta, dicionário e *password spraying* em diferentes protocolos (**FTP**, **HTTP/Web** e **SMB**).
- Configurar um laboratório seguro e isolado no **VirtualBox** com **Kali Linux** e **Metasploitable 2** (incluindo **DVWA**) usando rede *Host-Only*.
- Utilizar o **Medusa** e ferramentas de apoio (como **Nmap**, **enum4linux** e **smbclient**) de forma estruturada para auditoria em ambiente controlado.
- Analisar riscos de credenciais fracas, ausência de bloqueio de tentativas e exposição de serviços legados.
- Propor e validar medidas práticas de mitigação, detecção em logs e *hardening*.

---

## Arquitetura do Laboratório

O laboratório utiliza uma rede interna isolada (**Host-Only**, ex.: `192.168.56.0/24`) no VirtualBox, sem exposição direta à internet para os alvos vulneráveis.

![Diagrama conceitual da arquitetura do laboratório Host-Only](./images/arquitetura-lab.svg)

| Máquina Virtual | Sistema / Papel | Interface Recomendada | IP Exemplo |
| --- | --- | --- | --- |
| **Atacante (Auditor)** | Kali Linux (Medusa, Nmap, enum4linux) | Host-Only (`vboxnet0`) | `192.168.56.101` |
| **Alvo Vulnerável** | Metasploitable 2 (FTP, HTTP/DVWA, SMB) | Host-Only (`vboxnet0`) | `192.168.56.102` |

> Os endereços IP acima são exemplos padrão de redes *Host-Only* do VirtualBox. Antes de executar qualquer comando, confirme os IPs atribuídos às suas VMs com `ip addr` (ou `ifconfig`).

O passo a passo completo de criação e isolamento das VMs está em [`docs/01-ambiente-laboratorio.md`](./docs/01-ambiente-laboratorio.md).

---

## Estrutura do Repositório

```text
brute-force/
├── .gitignore
├── LICENSE
├── README.md
├── docs/
│   ├── 01-ambiente-laboratorio.md     # Setup VirtualBox Host-Only, Kali, Metasploitable 2 e DVWA
│   ├── 02-cenario-ftp.md              # Força bruta em FTP com Medusa + validação + mitigação
│   ├── 03-cenario-dvwa.md             # Automação em formulário Web (DVWA) com módulo web-form
│   ├── 04-cenario-smb.md              # Enumeração de usuários e password spraying em SMB
│   ├── 05-mitigacao-e-defesa.md       # Contramedidas, Fail2ban, políticas de senha e hardening
│   └── 06-glossario-e-referencias.md  # Glossário técnico, checklist de estudo e referências
├── images/
│   ├── README.md                      # Guia de capturas reais sugeridas para o portfólio
│   ├── arquitetura-lab.svg            # Diagrama conceitual da rede isolada
│   └── fluxo-ataque-mitigacao.svg     # Fluxo das etapas de teste e controles defensivos
├── wordlists/
│   ├── README.md                      # Explicação e boas práticas para wordlists didáticas
│   ├── usuarios.txt                   # Usuários comuns de laboratório
│   ├── senhas-comuns.txt              # Senhas fracas de exemplo para FTP e DVWA
│   └── senhas-spray.txt               # Lista enxuta para simulação de password spraying (SMB)
└── scripts/
    ├── README.md                      # Instruções e salvaguardas de execução dos scripts
    ├── verificar_lab.sh               # Checa conectividade e portas do alvo na rede Host-Only
    ├── gerar_wordlist.py              # Gerador simples de variações para testes de laboratório
    └── analisar_logs_auth.py          # Analisador defensivo de logs de autenticação (JSON/SSH/FTP)
```

---

## Resumo dos Cenários Documentados

| Cenário | Protocolo / Alvo | Porta Padrão | Técnica Principal | Ferramentas | Documentação |
| --- | --- | --- | --- | --- | --- |
| **1. FTP** | `vsftpd` (Metasploitable 2) | `21/tcp` | Ataque de dicionário / força bruta | `nmap`, `medusa`, `ftp` | [02-cenario-ftp.md](./docs/02-cenario-ftp.md) |
| **2. Web (DVWA)** | Formulário HTML (nível *Low*) | `80/tcp` | Automação `web-form` via HTTP GET/POST | `curl`, `medusa`, navegador | [03-cenario-dvwa.md](./docs/03-cenario-dvwa.md) |
| **3. SMB** | Samba (Metasploitable 2) | `139/445/tcp` | Enumeração + *password spraying* | `enum4linux`, `medusa`, `smbclient` | [04-cenario-smb.md](./docs/04-cenario-smb.md) |

---

## Fluxo Metodológico e Defesa

![Fluxo conceitual entre fases de auditoria e pontos de mitigação](./images/fluxo-ataque-mitigacao.svg)

A abordagem seguida na documentação conecta cada etapa ofensiva (executada apenas em laboratório) ao controle defensivo correspondente:

1. **Preparação e Isolamento:** validar que o tráfego fica restrito à rede *Host-Only*.
2. **Reconhecimento:** confirmar host ativo e serviços expostos (`nmap`).
3. **Enumeração / Auditoria de Credenciais:** testar usuários e senhas fracas com *wordlists* enxutas (`medusa`).
4. **Validação Controlada:** confirmar o impacto real sem alterar ou destruir dados do alvo.
5. **Mitigação e Monitoramento:** aplicar bloqueio progressivo, MFA, políticas de senha e análise de logs.

---

## Guia Rápido de Uso no Laboratório

> Substitua `192.168.56.102` pelo IP real da sua VM Metasploitable 2.

### 1. Verificar o laboratório

```bash
chmod +x scripts/verificar_lab.sh
./scripts/verificar_lab.sh 192.168.56.102
```

### 2. Força bruta em FTP (exemplo de comando)

```bash
medusa -h 192.168.56.102 -U wordlists/usuarios.txt -P wordlists/senhas-comuns.txt -M ftp -t 4 -f
```

### 3. Formulário Web — DVWA (exemplo após capturar cookie de sessão)

```bash
medusa -h 192.168.56.102 -u admin -P wordlists/senhas-comuns.txt \
  -M web-form -m FORM:"dvwa/login.php" -m DENY-SIGNAL:"Login failed" \
  -m FORM-DATA:"username=^USER^&password=^PASS^&Login=Login" -m COOKIE:"PHPSESSID=SEU_SESSION_ID; security=low"
```

> Os parâmetros exatos variam conforme a versão da DVWA e se o token anti-CSRF está habilitado. Consulte [`docs/03-cenario-dvwa.md`](./docs/03-cenario-dvwa.md) para detalhes de configuração e captura de requisição.

### 4. Password spraying em SMB (uma senha por vez para múltiplos usuários)

```bash
medusa -h 192.168.56.102 -U wordlists/usuarios.txt -p msfadmin -M smbnt -t 2
```

### 5. Análise defensiva de logs (exemplo com Python)

```bash
python3 scripts/analisar_logs_auth.py caminho/para/auth.log --limite 5
```

---

## Principais Recomendações de Mitigação

- **Políticas de senha fortes:** comprimento mínimo elevado, bloqueio de senhas comuns/vazadas e eliminação de credenciais padrão.
- **MFA (Autenticação Multifator):** reduz drasticamente o impacto mesmo quando uma senha é comprometida.
- **Limitação de taxa (*Rate Limiting*) e bloqueio temporário:** ferramentas como **Fail2ban**, WAF e *account lockout* progressivo dificultam ataques automatizados.
- **Protocolos seguros e atualizados:** substituir **FTP** por **SFTP/FTPS**, desabilitar **SMBv1** e aplicar *SMB Signing*.
- **Princípio do menor privilégio:** restringir portas (`21`, `139`, `445`) via firewall/VLAN e manter apenas usuários/serviços necessários.
- **Monitoramento e SIEM:** centralizar logs de autenticação e gerar alertas para picos de falhas (especialmente múltiplas contas com a mesma origem, padrão típico de *password spraying*).

O detalhamento completo, com exemplos de configuração de **Fail2ban** e **sshd/vsftpd/Samba**, está em [`docs/05-mitigacao-e-defesa.md`](./docs/05-mitigacao-e-defesa.md).

---

## Evidências e Capturas de Tela

A pasta [`images/`](./images/) contém diagramas conceituais criados para ilustrar a arquitetura e a metodologia do laboratório. Capturas reais de terminal e navegador são opcionais na entrega do desafio; caso você execute as VMs localmente, consulte o checklist em [`images/README.md`](./images/README.md) para organizar suas próprias evidências autênticas sem expor dados sensíveis.

---

## Referências

- [Slide DIO — Criando um Ataque Brute Force de senhas com Medusa e Kali Linux](https://hermes.dio.me/files/assets/2dd3d3ad-b7e5-4325-8d1d-ddd8e7205fea.pdf)
- [Kali Linux — Site Oficial](https://www.kali.org)
- [Medusa — Documentação Oficial](http://www.foofus.net/jmk/medusa/medusa.html)
- [DVWA — Damn Vulnerable Web Application](http://www.dvwa.co.uk/)
- [Nmap — Manual Oficial](https://nmap.org/book/)
- [OWASP — Brute Force Attack](https://owasp.org/www-community/attacks/Brute_force_attack)
- [GitHub Quick Start (DIO)](https://github.com/digitalinnovationone/github-quickstart)
- [Documentação do GitHub](https://docs.github.com/)

---

## Licença

Distribuído sob a licença [MIT](./LICENSE).
