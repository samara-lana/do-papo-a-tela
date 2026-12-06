"""Publicação da página do cliente no agenthost.page (hospedagem estática com link privado).

API usada (https://agenthost.page/llms.txt):
  PUT https://agenthost.page/shares/<id>  com um arquivo .tar no corpo.
  A primeira chamada sem Authorization cria uma conta e devolve um ownerToken,
  que precisa ser guardado para republicar no mesmo link.
"""

import http.client
import io
import json
import os
import re
import tarfile
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

from .config import RAIZ

API = "https://agenthost.page"
ARQUIVO_TOKEN = RAIZ / ".agenthost.json"


class ErroPublicacao(Exception):
    pass


def _ler_token() -> str | None:
    if os.environ.get("AGENTHOST_TOKEN"):
        return os.environ["AGENTHOST_TOKEN"]
    if ARQUIVO_TOKEN.exists():
        return json.loads(ARQUIVO_TOKEN.read_text(encoding="utf-8")).get("ownerToken")
    return None


def _salvar_token(resposta: dict) -> None:
    ARQUIVO_TOKEN.write_text(json.dumps({
        "ownerToken": resposta["ownerToken"],
        "username": resposta.get("username", ""),
        "criado_em": datetime.now().isoformat(timespec="seconds"),
        "aviso": "Não compartilhe nem versione este arquivo: ele dá controle sobre as páginas publicadas.",
    }, ensure_ascii=False, indent=2), encoding="utf-8")


def _empacotar(pasta: Path) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for arquivo in sorted(pasta.rglob("*")):
            if arquivo.is_file():
                tar.add(arquivo, arcname=arquivo.relative_to(pasta).as_posix())
    return buffer.getvalue()


def id_do_compartilhamento(slug: str) -> str:
    return re.sub(r"[^a-z0-9-]", "", f"papo-{slug}".lower())[:40].strip("-")


def publicar_pasta(pasta: Path, share_id: str) -> dict:
    """Envia a pasta inteira (index.html + protótipos) e devolve a resposta da API (inclui 'url')."""
    if not (pasta / "index.html").exists():
        raise ErroPublicacao(f"Não há index.html em {pasta}. Gere os protótipos antes de publicar.")
    cabecalhos = {"Content-Type": "application/x-tar", "User-Agent": "do-papo-a-tela/1.0"}
    token = _ler_token()
    if token:
        cabecalhos["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(
        f"{API}/shares/{share_id}", data=_empacotar(pasta), method="PUT", headers=cabecalhos
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            resposta = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as erro:
        detalhe = erro.read().decode("utf-8", "replace")[:400]
        raise ErroPublicacao(f"agenthost respondeu HTTP {erro.code}: {detalhe}") from erro
    except (OSError, http.client.HTTPException) as erro:
        raise ErroPublicacao(f"Sem conexão com agenthost.page: {getattr(erro, 'reason', erro)}") from erro

    if resposta.get("ownerToken"):
        _salvar_token(resposta)
    if not resposta.get("url"):
        campos = ", ".join(sorted(k for k in resposta if k != "ownerToken"))
        raise ErroPublicacao(f"Resposta inesperada do agenthost (sem 'url'); campos: {campos}")
    return resposta
