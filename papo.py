"""Linha de comando da ferramenta Do Papo à Tela (a mesma lógica da interface web).

Exemplos:
  python papo.py analisar exemplos/pet-shop.txt   # etapa 1: requisitos (engenheiro revisa depois)
  python papo.py prototipar <projeto>             # etapa 2: 3 protótipos a partir da especificação revisada
  python papo.py publicar <projeto>               # etapa 3: publica a página do cliente no agenthost.page
  python papo.py tudo exemplos/pet-shop.txt       # as três etapas seguidas (sem pausa para revisão)
  python papo.py listar                           # projetos já gerados
"""

import argparse
import sys
from pathlib import Path

from dopapo import pipeline
from dopapo.config import carregar_env, ler_texto
from dopapo.ia import criar_provedor


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    carregar_env()
    parser = argparse.ArgumentParser(description="Da conversa com o cliente a 3 protótipos e à lista de requisitos.")
    sub = parser.add_subparsers(dest="comando", required=True)
    for nome in ("analisar", "tudo"):
        p = sub.add_parser(nome)
        p.add_argument("arquivo", help="arquivo .txt com a conversa ou as anotações")
    for nome in ("prototipar", "publicar"):
        p = sub.add_parser(nome)
        p.add_argument("projeto", help="nome da pasta do projeto em saida/ (veja 'listar')")
    sub.add_parser("listar")
    args = parser.parse_args()

    if args.comando == "listar":
        for p in pipeline.listar_projetos():
            print(f"{p['slug']:32} {p['nome']} ({p['cliente']})")
        return 0

    if args.comando in ("analisar", "tudo"):
        conversa = ler_texto(Path(args.arquivo))
        spec = pipeline.analisar(conversa, criar_provedor())
        slug = spec["projeto"]["slug"]
        if args.comando == "analisar":
            print(f"\nRevise o painel: saida/{slug}/engenheiro.html (ou edite saida/{slug}/especificacao.json).")
            print(f"Depois: python papo.py prototipar {slug}")
            return 0
        spec = pipeline.prototipar(spec, criar_provedor())
        pipeline.publicar(spec)
        return 0

    spec = pipeline.carregar(args.projeto)
    if args.comando == "prototipar":
        pipeline.prototipar(spec, criar_provedor())
        print(f"\nPara publicar: python papo.py publicar {args.projeto}")
    else:
        pipeline.publicar(spec)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as erro:
        print(f"\nErro: {erro}", file=sys.stderr)
        sys.exit(1)
