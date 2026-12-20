#!/usr/bin/env python3
"""Analisador defensivo de logs de autenticacao para detectar forca bruta e password spraying."""

from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

PADROES_FALHA = [
    # SSH (OpenSSH auth.log)
    re.compile(
        r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
    ),
    # vsftpd (log padrao com FAIL LOGIN)
    re.compile(
        r"\[(?P<user>[^\]]+)\]\s+FAIL LOGIN:\s+Client\s+\"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\""
    ),
    # Formato generico: user=... ip=... status=FAIL
    re.compile(
        r"user=(?P<user>\S+).*?ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}).*?(?:FAIL|DENIED|INVALID)",
        re.IGNORECASE,
    ),
]


def analisar_arquivo(caminho: Path) -> tuple[Counter[str], dict[str, set[str]], int]:
    falhas_por_ip: Counter[str] = Counter()
    usuarios_por_ip: dict[str, set[str]] = defaultdict(set)
    total_falhas = 0

    with caminho.open("r", encoding="utf-8", errors="ignore") as arquivo:
        for linha in arquivo:
            for padrao in PADROES_FALHA:
                match = padrao.search(linha)
                if match:
                    ip = match.group("ip")
                    user = match.group("user")
                    falhas_por_ip[ip] += 1
                    usuarios_por_ip[ip].add(user)
                    total_falhas += 1
                    break

    return falhas_por_ip, usuarios_por_ip, total_falhas


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Identifica padroes de forca bruta e password spraying em logs de autenticacao."
    )
    parser.add_argument("log", help="Caminho do arquivo de log (ex.: /var/log/auth.log)")
    parser.add_argument(
        "--limite",
        type=int,
        default=5,
        help="Minimo de falhas por IP para sinalizar alerta de forca bruta (padrao: 5)",
    )
    parser.add_argument(
        "--limite-usuarios",
        type=int,
        default=3,
        help="Minimo de usuarios distintos por IP para suspeita de password spraying (padrao: 3)",
    )
    args = parser.parse_args()

    caminho = Path(args.log)
    if not caminho.is_file():
        raise SystemExit(f"[!] Arquivo nao encontrado: {caminho}")

    falhas_por_ip, usuarios_por_ip, total_falhas = analisar_arquivo(caminho)

    print(f"[*] Arquivo analisado: {caminho}")
    print(f"[*] Total de falhas reconhecidas: {total_falhas}\n")

    alertas = 0
    for ip, contagem in falhas_por_ip.most_common():
        usuarios = sorted(usuarios_por_ip[ip])
        eh_bruteforce = contagem >= args.limite
        eh_spraying = len(usuarios) >= args.limite_usuarios

        if eh_bruteforce or eh_spraying:
            alertas += 1
            tags = []
            if eh_bruteforce:
                tags.append("POSSIVEL FORCA BRUTA")
            if eh_spraying:
                tags.append("POSSIVEL PASSWORD SPRAYING")

            print(f"[ALERTA] IP {ip} | falhas={contagem} | usuarios_distintos={len(usuarios)}")
            print(f"         Classificacao: {', '.join(tags)}")
            print(f"         Contas testadas: {', '.join(usuarios[:10])}")

    if alertas == 0:
        print("[+] Nenhum IP ultrapassou os limites configurados.")


if __name__ == "__main__":
    main()
