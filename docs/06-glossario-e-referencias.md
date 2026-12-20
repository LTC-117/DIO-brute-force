# 06 — Glossário Técnico e Referências

## 1. Glossário

| Termo | Definição Resumida |
| --- | --- |
| **Brute Force (Força Bruta)** | Técnica que testa sistematicamente combinações de credenciais até encontrar uma válida. |
| **Ataque de Dicionário** | Variante de força bruta que usa listas (*wordlists*) de senhas prováveis, comuns ou vazadas em vez de todas as combinações possíveis. |
| **Password Spraying** | Técnica que testa uma mesma senha comum contra várias contas por rodada, reduzindo o risco de bloqueio individual (*account lockout*). |
| **Enumeração de Usuários** | Coleta de nomes de contas válidas em um sistema (ex.: via SMB *null session* ou mensagens de erro distintas). |
| **Host-Only Network** | Modo de rede de virtualização que isola a comunicação entre o host e as VMs, sem expor os alvos diretamente à internet. |
| **Wordlist** | Arquivo de texto contendo candidatos de usuário ou senha (um item por linha) usado em auditorias autorizadas. |
| **Rate Limiting** | Restrição do número de requisições ou tentativas de autenticação em um intervalo de tempo. |
| **Account Lockout** | Bloqueio temporário ou definitivo de uma conta após atingir um limite de falhas consecutivas. |
| **Token Anti-CSRF** | Valor aleatório e único em formulários web para garantir que a requisição partiu da sessão legítima do usuário. |
| **Hardening** | Processo de reduzir a superfície de ataque removendo serviços desnecessários e aplicando configurações seguras. |
| **MFA (Autenticação Multifator)** | Exigência de dois ou mais fatores independentes (algo que você sabe, tem ou é) para validar um login. |
| **Null Session** | Conexão SMB sem usuário e senha que, em sistemas mal configurados, pode vazar informações como usuários e compartilhamentos. |

---

## 2. Reflexão de Aprendizado

Durante o estudo destes três cenários (FTP, DVWA e SMB), ficam evidentes três pontos fundamentais da segurança defensiva:

1. **A fraqueza raramente é apenas "a senha":** serviços em texto claro, enumeração anônima, ausência de *rate limiting* e falta de monitoramento são o que tornam ataques automatizados viáveis.
2. **Protocolos e superfícies diferentes exigem olhares diferentes:** enquanto FTP e SSH costumam ser mitigados com chaves, SFTP e Fail2ban, aplicações web exigem CSRF tokens, limites por IP/conta e validação cuidadosa de sessão, e o SMB exige cuidado especial contra enumeração e *password spraying*.
3. **Documentar é parte do trabalho técnico:** em uma auditoria ou *pentest* real, comandos claros, escopo bem definido, preservação do ambiente e recomendações acionáveis têm tanto valor quanto encontrar a vulnerabilidade em si.

---

## 3. Referências Oficiais e Materiais Complementares

### Conteúdo do Desafio DIO
- [Slide — Criando um Ataque Brute Force de senhas com Medusa e Kali Linux](https://hermes.dio.me/files/assets/2dd3d3ad-b7e5-4325-8d1d-ddd8e7205fea.pdf)

### Ferramentas e Documentações Oficiais
- [Kali Linux — Site Oficial](https://www.kali.org)
- [Medusa — Documentação Oficial](http://www.foofus.net/jmk/medusa/medusa.html)
- [DVWA — Damn Vulnerable Web Application](http://www.dvwa.co.uk/)
- [Nmap — Manual Oficial](https://nmap.org/book/)
- [OWASP — Brute Force Attack](https://owasp.org/www-community/attacks/Brute_force_attack)
- [Fail2ban — Documentação](https://github.com/fail2ban/fail2ban/wiki)

### Git e GitHub
- [GitHub Quick Start (DIO)](https://github.com/digitalinnovationone/github-quickstart)
- [GitBook: Formação GitHub Certification](https://aline-antunes.gitbook.io/formacao-fundamentos-github)
- [Documentação do GitHub](https://docs.github.com/)
- [Guia de Sintaxe Markdown do GitHub](https://docs.github.com/pt/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
