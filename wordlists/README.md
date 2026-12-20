# Wordlists Educacionais

Esta pasta contém *wordlists* enxutas criadas especificamente para testes em laboratório isolado (**Metasploitable 2** e **DVWA**), mantendo a execução rápida, previsível e fácil de acompanhar.

| Arquivo | Uso Indicado | Descrição |
| --- | --- | --- |
| [`usuarios.txt`](./usuarios.txt) | FTP, DVWA e SMB | Nomes de usuários comuns de laboratório e contas padrão de sistemas Unix/Samba. |
| [`senhas-comuns.txt`](./senhas-comuns.txt) | FTP e DVWA | Lista curta de senhas fracas clássicas para demonstrar ataques de dicionário. |
| [`senhas-spray.txt`](./senhas-spray.txt) | SMB (*password spraying*) | Lista mínima para simular rodadas lentas de uma senha por vez contra múltiplos usuários. |

> **Dica:** em sistemas reais com grande volume, auditores costumam recorrer a coleções consagradas (como `rockyou.txt` no Kali Linux em `/usr/share/wordlists/rockyou.txt.gz`). Aqui mantivemos arquivos curtos para facilitar o estudo e evitar sobrecarga na VM alvo.
