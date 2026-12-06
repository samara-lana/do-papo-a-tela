"""Orquestração da ferramenta (arquitetura em pipeline: cada etapa recebe e devolve a especificação).

  conversa ──► [1. IA analista] ──► verificação ──► (engenheiro revisa) ──►
           ──► [2. IA designer x3] ──► verificação ──► páginas ──► [3. publicação]

Tudo o que a IA produz fica salvo em saida/<projeto>/ para auditoria.
"""

import copy
import json
import re
import shutil
import tempfile
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from typing import Callable

from . import agenthost, paginas, prompts
from .config import SAIDA
from .ia import ErroIA, ProvedorIA
from .verificacao import (canon_id, injetar_rastreio, limpar_html, limpar_para_cliente,
                          verificar_especificacao, verificar_prototipo)

Log = Callable[[str], None]


def _agora() -> str:
    return datetime.now().isoformat(timespec="seconds")


def slugificar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto.lower())
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", sem_acento).strip("-")[:30] or "projeto"


def pasta_do_projeto(slug: str) -> Path:
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise ValueError("Nome de projeto inválido.")
    return SAIDA / slug


def carregar(slug: str) -> dict:
    return json.loads((pasta_do_projeto(slug) / "especificacao.json").read_text(encoding="utf-8"))


def salvar(spec: dict) -> None:
    pasta = pasta_do_projeto(spec["projeto"]["slug"])
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "especificacao.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
    paginas.montar_engenheiro(spec, pasta)


def listar_projetos() -> list[dict]:
    projetos = []
    if SAIDA.exists():
        for arq in sorted(SAIDA.glob("*/especificacao.json"), key=lambda a: a.stat().st_mtime, reverse=True):
            try:
                spec = json.loads(arq.read_text(encoding="utf-8"))
                projetos.append({"slug": spec["projeto"]["slug"], "nome": spec["projeto"].get("nome", ""),
                                 "cliente": spec["projeto"].get("cliente", ""), "atualizado": spec.get("atualizado", "")})
            except (OSError, ValueError, KeyError):
                continue
    return projetos


def _registrar_chamada(pasta: Path, etapa: str, ia: ProvedorIA, sistema: str, usuario: str,
                       resposta: str, segundos: float) -> None:
    """Guarda exatamente o que foi enviado e recebido da IA (transparência e auditoria)."""
    pasta_ia = pasta / "ia"
    pasta_ia.mkdir(parents=True, exist_ok=True)
    (pasta_ia / f"{etapa}.md").write_text(
        f"# Chamada à IA: {etapa}\n\n"
        f"- Provedor: {ia.nome}\n- Modelo: {ia.modelo}\n- Quando: {_agora()}\n"
        f"- Duração: {segundos:.1f} s\n- Motivo de parada: {ia.ultimo_motivo}\n"
        f"- Tokens: {json.dumps(ia.ultimo_uso, ensure_ascii=False)}\n\n"
        f"## Instrução de sistema\n\n```text\n{sistema}\n```\n\n"
        f"## Mensagem enviada\n\n```text\n{usuario}\n```\n\n"
        f"## Resposta recebida\n\n```text\n{resposta}\n```\n",
        encoding="utf-8",
    )


def _extrair_json(texto: str) -> dict:
    texto = texto.strip()
    texto = re.sub(r"^```(?:json)?\s*", "", texto)
    texto = re.sub(r"\s*```$", "", texto)
    inicio, fim = texto.find("{"), texto.rfind("}")
    if inicio < 0 or fim < 0:
        raise ValueError("Resposta sem JSON.")
    return json.loads(texto[inicio:fim + 1])


def _obj(valor) -> dict:
    return valor if isinstance(valor, dict) else {}


def _lista(valor) -> list:
    """Aceita lista, dicionário (por chave ou por grupo) ou texto separado por vírgulas."""
    if isinstance(valor, dict):
        valores = list(valor.values())
        if valores and all(isinstance(v, list) for v in valores):
            return [item for v in valores for item in v]
        if valores and all(isinstance(v, dict) for v in valores):
            return [dict(v, id=v.get("id", k)) for k, v in valor.items()]
        return valores
    if isinstance(valor, str):
        return [x.strip() for x in re.split(r"[,;\n]", valor) if x.strip()]
    return valor if isinstance(valor, list) else []


def _prioridade(valor) -> str:
    texto = str(valor or "").strip().lower()
    return next((p for p in ("Must", "Should", "Could") if texto.startswith(p.lower())), "Should")


def _normalizar(bruto: dict) -> dict:
    """Coloca a resposta da IA num formato previsível, sem inventar conteúdo."""
    bruto = _obj(bruto)
    projeto = _obj(bruto.get("projeto"))
    requisitos = []
    for i, r in enumerate(_lista(bruto.get("requisitos")), start=1):
        if not isinstance(r, dict) or not str(r.get("descricao", "")).strip():
            continue
        rid = canon_id(r.get("id") or f"RF{i:02d}")
        origem = str(r.get("origem") or "").strip()
        requisitos.append({
            "id": rid,
            "tipo": "RNF" if rid.startswith("RNF") or str(r.get("tipo", "")).upper() == "RNF" else "RF",
            "descricao": str(r["descricao"]).strip(),
            "prioridade": _prioridade(r.get("prioridade")),
            "origem": origem,
            "suposicao": bool(r.get("suposicao")) or not origem,
            "autor": "ia",
        })
    ambiguidades = []
    for i, a in enumerate(_lista(bruto.get("ambiguidades")), start=1):
        if isinstance(a, dict):
            ambiguidades.append({
                "id": str(a.get("id") or f"AMB{i}"),
                "trecho": str(a.get("trecho", "")),
                "problema": str(a.get("problema", "")),
                "pergunta": str(a.get("pergunta", "")),
                "interpretacoes": [str(x) for x in _lista(a.get("interpretacoes"))],
            })
    opcoes = []
    for letra, o in zip("ABC", [o for o in _lista(bruto.get("opcoes")) if isinstance(o, dict)]):
        opcoes.append({
            "id": letra,
            "nome": str(o.get("nome") or f"Opção {letra}"),
            "conceito": str(o.get("conceito", "")),
            "descricao_cliente": str(o.get("descricao_cliente") or o.get("conceito") or ""),
            "estilo": str(o.get("estilo", "")),
            "telas": [str(t) for t in _lista(o.get("telas"))],
            "requisitos": list(dict.fromkeys(canon_id(x) for x in _lista(o.get("requisitos")))),
            "decisoes": [{"ambiguidade": str(d.get("ambiguidade", "")), "escolha": str(d.get("escolha", ""))}
                         for d in _lista(o.get("decisoes")) if isinstance(d, dict)],
        })
    return {
        "projeto": {
            "nome": str(projeto.get("nome") or "Novo sistema"),
            "cliente": str(projeto.get("cliente", "")),
            "resumo": str(projeto.get("resumo", "")),
        },
        "requisitos": requisitos,
        "ambiguidades": ambiguidades,
        "opcoes": opcoes,
    }


def reverificar(spec: dict) -> dict:
    alertas, metricas = verificar_especificacao(spec)
    spec["verificacao"] = {"alertas": alertas, "metricas": metricas, "quando": _agora()}
    return spec


# ---------------------------------------------------------------------------
# Etapa 1: conversa -> especificação
# ---------------------------------------------------------------------------

def analisar(conversa: str, ia: ProvedorIA, log: Log = print) -> dict:
    if len(conversa.strip()) < 80:
        raise ValueError("A conversa está curta demais para extrair requisitos.")
    log(f"Etapa 1: a IA ({ia.nome}, {ia.modelo}) está lendo a conversa como analista de requisitos...")
    mensagem = prompts.mensagem_analista(conversa)
    inicio = time.time()
    resposta = ia.gerar(prompts.ANALISTA_SISTEMA, mensagem, formato_json=True)
    try:
        bruto = _extrair_json(resposta)
    except ValueError:
        log("A resposta não veio em JSON válido. Pedindo de novo...")
        mensagem += "\n\nATENÇÃO: responda somente com JSON válido."
        resposta = ia.gerar(prompts.ANALISTA_SISTEMA, mensagem, formato_json=True)
        try:
            bruto = _extrair_json(resposta)
        except ValueError as erro:
            raise ErroIA("A IA não devolveu um JSON válido depois de duas tentativas.") from erro
    duracao = time.time() - inicio

    spec = _normalizar(bruto)
    base = slugificar(spec["projeto"]["nome"])
    slug, n = base, 2
    while (pasta_do_projeto(slug) / "especificacao.json").exists():
        slug, n = f"{base[:26]}-{n}", n + 1
    spec["projeto"]["slug"] = slug
    spec["projeto"]["contato_whatsapp"] = ""
    spec["projeto"]["contato_email"] = ""
    spec["conversa"] = conversa.strip()
    spec["versao"] = 0
    spec["criado"] = spec["atualizado"] = _agora()
    spec["ia"] = {"provedor": ia.nome, "modelo": ia.modelo}
    spec["prototipos"] = {}
    spec["publicacao"] = None
    spec["historico"] = [{"quando": _agora(), "evento": f"Especificação gerada pela IA em {duracao:.0f} s."}]
    _registrar_chamada(pasta_do_projeto(slug), "1-analista", ia, prompts.ANALISTA_SISTEMA, mensagem, resposta, duracao)

    log(f"A IA encontrou {len(spec['requisitos'])} requisitos, {len(spec['ambiguidades'])} ambiguidades "
        f"e propôs {len(spec['opcoes'])} opções.")
    log("Verificação sem IA: conferindo se cada trecho citado existe mesmo na conversa...")
    reverificar(spec)
    m = spec["verificacao"]["metricas"]["origem"]
    log(f"Origem confirmada: {m['confirmado']} | paráfrase: {m['parecido']} | "
        f"não encontrada: {m['nao_encontrado']} | suposição da IA: {m['suposicao']}")
    salvar(spec)
    log(f"Especificação salva em saida/{slug}/. Agora o engenheiro revisa antes de gerar os protótipos.")
    return spec


# ---------------------------------------------------------------------------
# Etapa 2: especificação (revisada) -> 3 protótipos
# ---------------------------------------------------------------------------

def prototipar(spec: dict, ia: ProvedorIA, log: Log = print) -> dict:
    reverificar(spec)
    pasta = pasta_do_projeto(spec["projeto"]["slug"])
    pasta_opcoes = pasta / "cliente" / "opcoes"
    pasta_opcoes.mkdir(parents=True, exist_ok=True)
    opcoes = spec.get("opcoes", [])
    if not opcoes:
        raise ValueError("A especificação não tem opções de protótipo.")
    proxima_versao = int(spec.get("versao") or 0) + 1

    def gerar_uma(opcao: dict) -> tuple[dict, str]:
        # Cada thread usa uma cópia rasa do provedor para não misturar as métricas de uso.
        ia_local = copy.copy(ia)
        ia_local.ultimo_uso, ia_local.ultimo_motivo = {}, ""
        log(f"Etapa 2: a IA está desenhando a opção {opcao['id']} ({opcao['nome']})...")
        mensagem = prompts.mensagem_designer(spec, opcao)
        inicio = time.time()
        resposta = ia_local.gerar(prompts.DESIGNER_SISTEMA, mensagem)
        duracao = time.time() - inicio
        _registrar_chamada(pasta, f"2-designer-v{proxima_versao}-opcao-{opcao['id']}", ia_local,
                           prompts.DESIGNER_SISTEMA, mensagem, resposta, duracao)
        html = limpar_html(resposta)
        resultado = verificar_prototipo(html, opcao, ia_local.ultimo_motivo)
        resultado["arquivo"] = f"opcoes/{opcao['id'].lower()}.html"
        resultado["segundos"] = round(duracao)
        log(f"Opção {opcao['id']} pronta em {duracao:.0f} s: cobre {resultado['cobertura_pct']}% "
            f"dos requisitos planejados ({len(resultado['planejados']) - len(resultado['faltando'])}"
            f"/{len(resultado['planejados'])}).")
        return resultado, html

    # Só grava no disco se as três opções derem certo: nunca mistura versões.
    with ThreadPoolExecutor(max_workers=3) as executor:
        futuros = {o["id"]: executor.submit(gerar_uma, o) for o in opcoes}
    gerados, falhas = {}, []
    for oid, futuro in futuros.items():
        try:
            gerados[oid] = futuro.result()
        except Exception as erro:
            falhas.append(f"opção {oid}: {erro}")
    if falhas:
        raise ErroIA("Falha ao gerar " + "; ".join(falhas) + ". Nenhum protótipo foi alterado; tente de novo.")
    for oid, (_, html) in gerados.items():
        (pasta_opcoes / f"{oid.lower()}.html").write_text(injetar_rastreio(html), encoding="utf-8")

    spec["prototipos"] = {oid: resultado for oid, (resultado, _) in gerados.items()}
    spec["versao"] = proxima_versao
    spec["atualizado"] = _agora()
    spec.setdefault("historico", []).append(
        {"quando": _agora(), "evento": f"Versão {spec['versao']} dos protótipos gerada."})
    paginas.montar_cliente(spec, pasta)
    salvar(spec)
    log(f"Protótipos da versão {spec['versao']} prontos. Página do cliente montada em saida/{spec['projeto']['slug']}/cliente/.")
    return spec


# ---------------------------------------------------------------------------
# Etapa 3: publicação da página do cliente
# ---------------------------------------------------------------------------

def publicar(spec: dict, log: Log = print) -> dict:
    pasta = pasta_do_projeto(spec["projeto"]["slug"])
    if not spec.get("prototipos"):
        raise ValueError("Gere os protótipos antes de publicar.")
    paginas.montar_cliente(spec, pasta)  # garante contato e versão atualizados
    share_id = (spec.get("publicacao") or {}).get("id") or agenthost.id_do_compartilhamento(spec["projeto"]["slug"])
    log("Publicando a página do cliente no agenthost.page (só ela: os requisitos ficam com o engenheiro)...")
    with tempfile.TemporaryDirectory() as temporaria:
        # cópia para o cliente: sem os IDs de requisito (data-rf) e sem o modo de rastreabilidade
        copia = Path(temporaria) / "cliente"
        shutil.copytree(pasta / "cliente", copia)
        for arquivo in (copia / "opcoes").glob("*.html"):
            arquivo.write_text(limpar_para_cliente(arquivo.read_text(encoding="utf-8")), encoding="utf-8")
        resposta = agenthost.publicar_pasta(copia, share_id)
    spec["publicacao"] = {
        "url": resposta["url"],
        "id": resposta.get("id", share_id),
        "versao": spec.get("versao"),
        "quando": _agora(),
        "arquivos": resposta.get("fileCount"),
    }
    spec.setdefault("historico", []).append(
        {"quando": _agora(), "evento": f"Versão {spec.get('versao')} publicada para o cliente."})
    salvar(spec)
    log(f"Publicado! Link para enviar ao cliente: {resposta['url']}")
    return spec


# ---------------------------------------------------------------------------
# Revisão do engenheiro (chamada pela interface)
# ---------------------------------------------------------------------------

def aplicar_revisao(spec: dict, revisao: dict) -> dict:
    """Aplica o que o engenheiro editou: requisitos, opções e contato. A IA não participa daqui."""
    if "requisitos" in revisao:
        antigos = {r["id"]: r for r in spec.get("requisitos", [])}
        novos = []
        for r in revisao["requisitos"]:
            rid = canon_id(r.get("id", ""))
            if not rid:
                continue
            anterior = None if r.get("novo") else antigos.get(rid)
            # texto apagado por engano: mantém a descrição anterior em vez de excluir o requisito
            descricao = str(r.get("descricao", "")).strip() or (anterior or {}).get("descricao", "")
            if not descricao or descricao == "O sistema deve":
                continue
            base = dict(anterior or {"id": rid, "origem": "", "suposicao": False, "autor": "engenheiro"})
            if base.get("autor") == "ia" and descricao != base.get("descricao"):
                base["editado_pelo_engenheiro"] = True
            base.update({
                "id": rid,
                "tipo": "RNF" if rid.startswith("RNF") else "RF",
                "descricao": descricao,
                "prioridade": r.get("prioridade") if r.get("prioridade") in ("Must", "Should", "Could") else "Should",
            })
            novos.append(base)
        removidos = set(antigos) - {r["id"] for r in novos}
        spec["requisitos"] = novos
        if removidos:
            spec.setdefault("historico", []).append(
                {"quando": _agora(), "evento": f"Engenheiro removeu {', '.join(sorted(removidos))}."})
    if "opcoes" in revisao:
        ids = {r["id"] for r in spec.get("requisitos", [])}
        por_id = {o["id"]: o for o in spec.get("opcoes", [])}
        for o in revisao["opcoes"]:
            if o.get("id") in por_id:
                escolhidos = (canon_id(x) for x in o.get("requisitos", []))
                por_id[o["id"]]["requisitos"] = [x for x in dict.fromkeys(escolhidos) if x in ids]
    for campo in ("contato_whatsapp", "contato_email"):
        if campo in revisao:
            spec["projeto"][campo] = str(revisao[campo]).strip()
    spec["atualizado"] = _agora()
    spec.setdefault("historico", []).append({"quando": _agora(), "evento": "Especificação revisada pelo engenheiro."})
    reverificar(spec)
    salvar(spec)
    return spec
