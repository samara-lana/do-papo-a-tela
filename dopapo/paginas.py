"""Monta as duas páginas de saída a partir dos modelos HTML em dopapo/modelos/.

- cliente/index.html: o que o CLIENTE vê. Só os protótipos e o espaço para opinar.
  Não leva requisitos, IDs, ambiguidades nem nada técnico.
- engenheiro.html: o painel interno, com requisitos, origem de cada um,
  ambiguidades, rastreabilidade e alertas.
"""

import json
from pathlib import Path

from .config import MODELOS

MARCADOR = "/*__DADOS__*/null"


def _renderizar(modelo: str, dados: dict) -> str:
    html = (MODELOS / modelo).read_text(encoding="utf-8")
    seguro = json_para_script(dados)
    return html.replace(MARCADOR, seguro, 1)


def json_para_script(dados) -> str:
    """JSON seguro dentro de <script>: nenhum "<" literal (evita </script> e <!-- vindos do texto)."""
    return json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")


def numero_whatsapp(texto: str) -> str:
    """wa.me exige o formato internacional: acrescenta 55 quando vier só DDD + número."""
    numero = "".join(c for c in texto if c.isdigit())
    return "55" + numero if len(numero) in (10, 11) else numero


def dados_do_cliente(spec: dict) -> dict:
    """Seleciona apenas o que pode aparecer para o cliente."""
    projeto = spec.get("projeto", {})
    return {
        "projeto": projeto.get("nome", ""),
        "cliente": projeto.get("cliente", ""),
        "versao": spec.get("versao", 1),
        "atualizado": spec.get("atualizado", ""),
        "whatsapp": numero_whatsapp(projeto.get("contato_whatsapp", "")),
        "criado": spec.get("criado", ""),
        "email": projeto.get("contato_email", ""),
        "opcoes": [
            {
                "id": o["id"],
                "nome": o.get("nome", ""),
                "descricao": o.get("descricao_cliente", ""),
                "arquivo": spec.get("prototipos", {}).get(o["id"], {}).get("arquivo", f"opcoes/{o['id'].lower()}.html"),
            }
            for o in spec.get("opcoes", [])
            if o["id"] in spec.get("prototipos", {})
        ],
    }


def montar_cliente(spec: dict, pasta: Path) -> Path:
    destino = pasta / "cliente" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(_renderizar("cliente.html", dados_do_cliente(spec)), encoding="utf-8")
    return destino


def montar_engenheiro(spec: dict, pasta: Path, modo_app: bool = False) -> str:
    """Gera o painel. Gravado em disco (somente leitura) e servido pela interface (editável)."""
    dados = dict(spec)
    dados["modo_app"] = modo_app
    html = _renderizar("engenheiro.html", dados)
    if not modo_app:
        (pasta / "engenheiro.html").write_text(html, encoding="utf-8")
    return html
