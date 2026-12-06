"""Caminhos do projeto e leitura do arquivo .env (sem dependências externas)."""

import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "saida"
MODELOS = Path(__file__).resolve().parent / "modelos"
EXEMPLOS = RAIZ / "exemplos"


def carregar_env() -> None:
    """Lê RAIZ/.env (linhas CHAVE=valor) e coloca em os.environ sem sobrescrever o que já existe."""
    arquivo = RAIZ / ".env"
    if not arquivo.exists():
        return
    for linha in ler_texto(arquivo).splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#") or "=" not in linha:
            continue
        chave, valor = linha.split("=", 1)
        os.environ.setdefault(chave.strip(), valor.strip().strip('"').strip("'"))


def ler_texto(arquivo: Path) -> str:
    """Lê texto salvo pelo Bloco de Notas ou pelo PowerShell (UTF-8, UTF-16 ou ANSI)."""
    bruto = arquivo.read_bytes()
    if bruto[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return bruto.decode("utf-16")
    try:
        return bruto.decode("utf-8-sig")
    except UnicodeDecodeError:
        return bruto.decode("cp1252")
