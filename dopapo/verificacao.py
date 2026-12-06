"""Verificações determinísticas (sem IA) sobre o que a IA produziu.

A IA é probabilística e pode inventar. Este módulo confere, com código comum:
- se o trecho que a IA diz ter vindo do cliente existe mesmo na conversa;
- se a especificação é consistente (IDs, prioridades, regras das opções);
- se cada protótipo implementa os requisitos prometidos (rastreabilidade pelo atributo data-rf).
"""

import re
import unicodedata
from difflib import SequenceMatcher
from html.parser import HTMLParser

LIMIAR_CONFIRMADO = 0.999   # o trecho aparece igual na conversa (ignorando acentos e pontuação)
LIMIAR_PARECIDO = 0.6       # parecido o bastante para ser uma paráfrase próxima (pede conferência)
PRIORIDADES = ("Must", "Should", "Could")


def canon_id(valor) -> str:
    """Padroniza IDs de requisito: "rf 1", "RF-01" e "RF01" viram "RF01"."""
    rid = re.sub(r"[\s_-]", "", str(valor)).upper()
    m = re.fullmatch(r"(RN?F)0*(\d+)", rid)
    return f"{m[1]}{int(m[2]):02d}" if m else rid


def _ids_no_texto(texto: str) -> set[str]:
    return {canon_id(x) for x in re.findall(r"RN?F[\s_-]?\d+", texto.upper())}


# ---------------------------------------------------------------------------
# Origem dos requisitos: o cliente falou mesmo isso?
# ---------------------------------------------------------------------------

def _normalizar_palavra(palavra: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", palavra.lower())
    return "".join(c for c in sem_acento if not unicodedata.combining(c))


def _palavras_com_posicao(texto: str) -> list[tuple[str, int, int]]:
    return [(_normalizar_palavra(m.group()), m.start(), m.end()) for m in re.finditer(r"\w+", texto)]


def verificar_origem(origem: str, conversa: str) -> dict:
    """Procura o trecho na conversa. Devolve status, similaridade e o trecho real encontrado."""
    origem = (origem or "").strip()
    if not origem:
        return {"status": "suposicao", "similaridade": 0.0, "trecho_encontrado": ""}

    alvo = [p for p, _, _ in _palavras_com_posicao(origem)]
    texto = _palavras_com_posicao(conversa)
    palavras = [p for p, _, _ in texto]
    if not alvo or not palavras:
        return {"status": "nao_encontrado", "similaridade": 0.0, "trecho_encontrado": ""}

    n = len(alvo)
    melhor, inicio, tamanho = 0.0, 0, n
    # janelas um pouco maiores ou menores que o trecho toleram palavras a mais ou a menos
    for tam in sorted({n, n + 1, n + 2, max(1, n - 1)}):
        for i in range(max(1, len(palavras) - tam + 1)):
            comparador = SequenceMatcher(None, alvo, palavras[i:i + tam], autojunk=False)
            if comparador.real_quick_ratio() <= melhor or comparador.quick_ratio() <= melhor:
                continue
            razao = comparador.ratio()
            if razao > melhor:
                melhor, inicio, tamanho = razao, i, tam
        if melhor >= LIMIAR_CONFIRMADO:
            break

    fim = min(inicio + tamanho, len(texto)) - 1
    trecho = conversa[texto[inicio][1]:texto[fim][2]]
    if melhor >= LIMIAR_CONFIRMADO:
        status = "confirmado"
    elif melhor >= LIMIAR_PARECIDO:
        status = "parecido"
    else:
        status = "nao_encontrado"
        if melhor < 0.4:
            trecho = ""  # nada minimamente parecido: não sugere um trecho aleatório
    return {"status": status, "similaridade": round(melhor, 2), "trecho_encontrado": trecho}


# ---------------------------------------------------------------------------
# Consistência da especificação
# ---------------------------------------------------------------------------

def verificar_especificacao(spec: dict) -> tuple[list[dict], dict]:
    """Confere a especificação e grava o resultado da verificação em cada requisito.

    Devolve (alertas, métricas). Cada alerta é {"nivel": "erro"|"aviso", "texto": ...}.
    """
    alertas: list[dict] = []
    conversa = spec.get("conversa", "")
    requisitos = spec.get("requisitos", [])

    vistos = set()
    for r in requisitos:
        if r["id"] in vistos:
            alertas.append({"nivel": "erro", "texto": f"ID de requisito repetido: {r['id']}."})
        vistos.add(r["id"])
        if r.get("prioridade") not in PRIORIDADES:
            alertas.append({"nivel": "aviso", "texto": f"{r['id']} está sem prioridade MoSCoW válida."})

        if r.get("autor") == "engenheiro":
            r["verificacao"] = {"status": "engenheiro", "similaridade": 0.0, "trecho_encontrado": ""}
            continue
        v = verificar_origem(r.get("origem", ""), conversa)
        r["verificacao"] = v
        if v["status"] == "nao_encontrado":
            alertas.append({"nivel": "erro", "texto": (
                f"{r['id']}: a IA atribuiu ao cliente uma fala que não está na conversa "
                f"(\"{r.get('origem', '')[:90]}\"). Confirme com o cliente ou remova."
            )})
        elif v["status"] == "parecido":
            alertas.append({"nivel": "aviso", "texto": (
                f"{r['id']}: a origem é uma paráfrase ({int(v['similaridade'] * 100)}% parecida), "
                "não uma citação exata. Vale conferir."
            )})
        elif v["status"] == "suposicao":
            alertas.append({"nivel": "aviso", "texto": (
                f"{r['id']}: suposição da IA, o cliente não disse isso. Decida se entra."
            )})

    ids = {r["id"] for r in requisitos}
    obrigatorios = {r["id"] for r in requisitos if r.get("prioridade") == "Must"}
    opcoes = spec.get("opcoes", [])
    if len(opcoes) != 3:
        alertas.append({"nivel": "aviso", "texto": f"Eram esperadas 3 opções de protótipo; vieram {len(opcoes)}."})
    for o in opcoes:
        desconhecidos = [rid for rid in o.get("requisitos", []) if rid not in ids]
        if desconhecidos:
            alertas.append({"nivel": "aviso", "texto": (
                f"Opção {o['id']} cita requisitos que não existem: {', '.join(desconhecidos)}. Eles foram ignorados."
            )})
            o["requisitos"] = [rid for rid in o["requisitos"] if rid in ids]
        faltando_must = sorted(obrigatorios - set(o.get("requisitos", [])))
        if faltando_must:
            alertas.append({"nivel": "aviso", "texto": (
                f"Opção {o['id']} não inclui requisitos essenciais (Must): {', '.join(faltando_must)}."
            )})

    contagem = {s: 0 for s in ("confirmado", "parecido", "nao_encontrado", "suposicao", "engenheiro")}
    for r in requisitos:
        contagem[r["verificacao"]["status"]] += 1
    total = len(requisitos)
    metricas = {
        "total_requisitos": total,
        "funcionais": sum(1 for r in requisitos if r.get("tipo") == "RF"),
        "nao_funcionais": sum(1 for r in requisitos if r.get("tipo") == "RNF"),
        "por_prioridade": {p: sum(1 for r in requisitos if r.get("prioridade") == p) for p in PRIORIDADES},
        "origem": contagem,
        "rastreaveis_pct": round(100 * (contagem["confirmado"] + contagem["parecido"]) / total) if total else 0,
        "ambiguidades": len(spec.get("ambiguidades", [])),
    }
    return alertas, metricas


# ---------------------------------------------------------------------------
# Protótipos: cada requisito prometido aparece na tela?
# ---------------------------------------------------------------------------

class _LeitorPrototipo(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids_rf: set[str] = set()
        self.recursos_externos: list[str] = []

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        valor_rf = atributos.get("data-rf")
        if valor_rf:
            self.ids_rf.update(_ids_no_texto(valor_rf))
        for nome in ("src", "href"):
            url = (atributos.get(nome) or "").strip()
            carrega = tag in ("script", "img", "iframe", "link", "source", "video", "audio")
            if carrega and re.match(r"^(https?:)?//", url):
                self.recursos_externos.append(url)


# data-rf escrito dentro de JavaScript (template strings, setAttribute, dataset.rf),
# que o HTMLParser não enxerga porque não interpreta o conteúdo de <script>
_DATA_RF_NO_TEXTO = re.compile(
    r"""data-rf\\?["']?\s*[=,]\s*\\?["']([^"'\\]+)|dataset\.rf\s*=\s*["']([^"']+)""", re.IGNORECASE)


def verificar_prototipo(html: str, opcao: dict, motivo_parada: str = "") -> dict:
    leitor = _LeitorPrototipo()
    try:
        leitor.feed(html)
    except AssertionError:  # HTML malformado (ex.: "<![" solto): segue com o que já foi lido
        pass
    valores = " ".join(a or b for a, b in _DATA_RF_NO_TEXTO.findall(html))
    leitor.ids_rf.update(_ids_no_texto(valores))
    planejados = list(opcao.get("requisitos", []))
    encontrados = sorted(leitor.ids_rf)
    faltando = [rid for rid in planejados if rid not in leitor.ids_rf]
    extras = [rid for rid in encontrados if rid not in planejados]
    cobertura = round(100 * (len(planejados) - len(faltando)) / len(planejados)) if planejados else 0

    alertas = []
    if faltando:
        alertas.append({"nivel": "aviso", "texto": (
            f"Opção {opcao['id']}: o protótipo não mostra {', '.join(faltando)}, que estavam planejados."
        )})
    externos = leitor.recursos_externos + re.findall(r"url\(\s*['\"]?(https?://[^)'\"]+)", html)
    if externos:
        alertas.append({"nivel": "aviso", "texto": (
            f"Opção {opcao['id']}: carrega recursos externos ({len(externos)}); pode quebrar sem internet."
        )})
    if not re.search(r"</html>\s*$", html.strip(), re.IGNORECASE) or motivo_parada == "MAX_TOKENS":
        alertas.append({"nivel": "erro", "texto": f"Opção {opcao['id']}: o HTML parece incompleto (resposta cortada)."})

    return {
        "planejados": planejados,
        "encontrados": encontrados,
        "faltando": faltando,
        "extras": extras,
        "cobertura_pct": cobertura,
        "tamanho_kb": round(len(html.encode("utf-8")) / 1024, 1),
        "alertas": alertas,
    }


# ---------------------------------------------------------------------------
# Limpeza e marcação do HTML gerado
# ---------------------------------------------------------------------------

def limpar_html(resposta: str) -> str:
    """Remove cercas de markdown e qualquer texto fora do documento HTML."""
    texto = resposta.strip()
    texto = re.sub(r"^```[a-zA-Z]*\s*", "", texto)
    texto = re.sub(r"\s*```$", "", texto)
    inicio = re.search(r"<!DOCTYPE html|<html", texto, re.IGNORECASE)
    if inicio:
        texto = texto[inicio.start():]
    fim = list(re.finditer(r"</html>", texto, re.IGNORECASE))
    if fim:
        texto = texto[:fim[-1].end()]
    return texto


RASTREIO_JS = """<script>
/* Inserido pela ferramenta Do Papo à Tela (não pela IA).
   Abra a página com ?rastrear para ver qual requisito cada elemento implementa. */
(function () {
  if (!/[?&]rastrear/.test(location.search)) return;
  var css = document.createElement('style');
  css.textContent = '[data-rf]{outline:2px dashed #e11d48 !important;outline-offset:2px}' +
    '.dpt-selo{position:absolute;z-index:2147483647;background:#e11d48;color:#fff;' +
    'font:700 10px/1.5 system-ui,sans-serif;padding:0 5px;border-radius:5px;pointer-events:none;white-space:nowrap}';
  document.head.appendChild(css);
  function marcar() {
    document.querySelectorAll('.dpt-selo').forEach(function (s) { s.remove(); });
    document.querySelectorAll('[data-rf]').forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (!r.width && !r.height) return;
      el.title = el.getAttribute('data-rf');
      var selo = document.createElement('span');
      selo.className = 'dpt-selo';
      selo.textContent = el.getAttribute('data-rf');
      selo.style.left = Math.max(0, r.left + window.scrollX) + 'px';
      selo.style.top = Math.max(0, r.top + window.scrollY - 13) + 'px';
      document.body.appendChild(selo);
    });
  }
  window.addEventListener('load', marcar);
  window.addEventListener('resize', marcar);
  document.addEventListener('click', function () { setTimeout(marcar, 80); }, true);
  document.addEventListener('scroll', function () { setTimeout(marcar, 30); }, true);
})();
</script>"""


def injetar_rastreio(html: str) -> str:
    posicoes = list(re.finditer(r"</body>", html, re.IGNORECASE))
    if posicoes:
        p = posicoes[-1].start()
        return html[:p] + RASTREIO_JS + "\n" + html[p:]
    return html + "\n" + RASTREIO_JS


def limpar_para_cliente(html: str) -> str:
    """Versão publicada: remove o script de rastreabilidade e os atributos data-rf (o cliente não vê requisitos)."""
    html = html.replace(RASTREIO_JS + "\n", "").replace(RASTREIO_JS, "")
    return re.sub(r"""\s+data-rf\s*=\s*\\?("[^"]*"|'[^']*')""", "", html)
