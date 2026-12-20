#!/usr/bin/env python3
"""Gerador simples de wordlists educacionais para testes em laboratorio isolado."""

from __future__ import annotations

import argparse
from pathlib import Path

SUFIXOS_PADRAO = ["", "123", "1234", "!", "@", "01", "_lab"]


def gerar_variacoes(bases: list[str], anos: list[str], sufixos: list[str]) -> list[str]:
    candidatas: set[str] = set()
    for palavra in bases:
        limpa = palavra.strip()
        if not limpa:
            continue

        formas = {limpa.lower(), limpa.capitalize(), limpa.upper()}
        for forma in formas:
            for sufixo in sufixos:
                candidatas.add(f"{forma}{sufixo}")
            for ano in anos:
                candidatas.add(f"{forma}{ano}")
                candidatas.add(f"{forma}@{ano}")
                candidatas.add(f"{forma}{ano}!")

    return sorted(candidatas)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gera uma wordlist simples de estudo para uso exclusivo em laboratorio."
    )
    parser.add_argument(
        "--base",
        required=True,
        help="Palavras-base separadas por virgula (ex.: lab,teste,admin)",
    )
    parser.add_argument(
        "--anos",
        default="2025,2026",
        help="Anos separados por virgula (padrao: 2025,2026)",
    )
    parser.add_argument(
        "--sufixos",
        default=",".join(SUFIXOS_PADRAO),
        help="Sufixos extras separados por virgula",
    )
    parser.add_argument(
        "--saida",
        default="wordlist-custom.txt",
        help="Caminho do arquivo de saida (padrao: wordlist-custom.txt)",
    )
    args = parser.parse_args()

    bases = [b for b in args.base.split(",") if b.strip()]
    anos = [a.strip() for a in args.anos.split(",") if a.strip()]
    sufixos = [s for s in args.sufixos.split(",")]

    resultados = gerar_variacoes(bases, anos, sufixos)
    destino = Path(args.saida)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text("\n".join(resultados) + "\n", encoding="utf-8")

    print(f"[+] Geradas {len(resultados)} combinacoes em: {destino}")


if __name__ == "__main__":
    main()
