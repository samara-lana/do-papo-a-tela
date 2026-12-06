"""Acesso ao modelo de linguagem.

Padrão Strategy: o restante da ferramenta só conhece a interface ProvedorIA.
Trocar de fornecedor (ou usar um dublê nos testes) não exige mudar o pipeline.

Dois tipos de provedor real:
- Gemini: API do Google, com a chave (grátis) no arquivo .env;
- AssistenteLocal: um assistente de IA já instalado e logado no computador
  (Claude Code, Codex ou Gemini CLI), que responde com a conta da própria pessoa, sem chave.
"""

import http.client
import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path


class ErroIA(Exception):
    """Falha ao obter uma resposta utilizável do modelo."""


class ProvedorIA:
    """Interface comum a todos os provedores de IA."""

    nome = "abstrato"
    modelo = ""

    def __init__(self):
        self.ultimo_uso = {}        # tokens gastos na última chamada
        self.ultimo_motivo = ""     # por que o modelo parou (ex.: STOP, MAX_TOKENS)

    def gerar(self, sistema: str, usuario: str, formato_json: bool = False) -> str:
        raise NotImplementedError


class Gemini(ProvedorIA):
    """Google Gemini pela API REST (a chave do Google AI Studio é gratuita)."""

    nome = "Google Gemini"
    BASE = "https://generativelanguage.googleapis.com/v1beta"
    ESPERAS = (8, 20, 45)  # segundos entre novas tentativas (limite de uso, instabilidade)

    def __init__(self, chave: str | None = None, modelo: str | None = None):
        super().__init__()
        self.chave = chave or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not self.chave or self.chave.startswith("cole_sua"):
            raise ErroIA(
                "Chave do Gemini não encontrada. Crie uma grátis em https://aistudio.google.com/apikey "
                "e coloque no arquivo .env como GEMINI_API_KEY=... (veja .env.exemplo)."
            )
        self.modelo = modelo or os.environ.get("GEMINI_MODEL") or "gemini-flash-latest"

    def _requisicao(self, metodo: str, caminho: str, corpo: dict | None = None, timeout: int = 300) -> dict:
        dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
        req = urllib.request.Request(
            f"{self.BASE}/{caminho}",
            data=dados,
            method=metodo,
            headers={"Content-Type": "application/json", "x-goog-api-key": self.chave},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resposta:
            return json.loads(resposta.read().decode("utf-8"))

    def gerar(self, sistema: str, usuario: str, formato_json: bool = False) -> str:
        corpo = {
            "systemInstruction": {"parts": [{"text": sistema}]},
            "contents": [{"role": "user", "parts": [{"text": usuario}]}],
        }
        if formato_json:
            corpo["generationConfig"] = {"responseMimeType": "application/json"}

        trocou_modelo = False
        tentativa = 0
        while True:
            try:
                resposta = self._requisicao("POST", f"models/{self.modelo}:generateContent", corpo)
                return self._extrair_texto(resposta)
            except urllib.error.HTTPError as erro:
                detalhe = erro.read().decode("utf-8", "replace")[:600]
                if erro.code == 404 and not trocou_modelo:
                    # o nome do modelo pode ter sido aposentado: escolhe outro disponível
                    novo = self._escolher_modelo_disponivel()
                    trocou_modelo = True
                    if novo and novo != self.modelo:
                        self.modelo = novo
                        continue
                if erro.code in (429, 500, 502, 503, 504) and tentativa < len(self.ESPERAS):
                    time.sleep(self.ESPERAS[tentativa])
                    tentativa += 1
                    continue
                if erro.code in (400, 401, 403) and ("API_KEY" in detalhe or "API key" in detalhe):
                    raise ErroIA("A chave do Gemini foi recusada. Confira GEMINI_API_KEY no arquivo .env.") from erro
                raise ErroIA(f"O Gemini respondeu com erro HTTP {erro.code}: {detalhe}") from erro
            except (OSError, http.client.HTTPException) as erro:  # URLError, timeout, conexão caída, SSL
                if tentativa < len(self.ESPERAS):
                    time.sleep(self.ESPERAS[tentativa])
                    tentativa += 1
                    continue
                raise ErroIA(f"Não foi possível falar com a API do Gemini: {erro}") from erro

    def _extrair_texto(self, resposta: dict) -> str:
        self.ultimo_uso = resposta.get("usageMetadata", {})
        candidatos = resposta.get("candidates") or []
        if not candidatos:
            raise ErroIA(f"O modelo não devolveu conteúdo (bloqueio?): {resposta.get('promptFeedback')}")
        candidato = candidatos[0]
        self.ultimo_motivo = candidato.get("finishReason", "")
        partes = candidato.get("content", {}).get("parts", [])
        texto = "".join(p.get("text", "") for p in partes if not p.get("thought")).strip()
        if not texto:
            raise ErroIA(f"Resposta vazia do modelo (motivo: {self.ultimo_motivo}).")
        return texto

    def _escolher_modelo_disponivel(self) -> str | None:
        """Lista os modelos da conta e escolhe um 'flash' de texto que aceite generateContent."""
        try:
            dados = self._requisicao("GET", "models?pageSize=200", timeout=30)
        except Exception:
            return None
        proibidos = ("lite", "image", "tts", "audio", "live", "embedding", "vision")
        nomes = []
        for m in dados.get("models", []):
            nome = m.get("name", "").removeprefix("models/")
            if "generateContent" not in m.get("supportedGenerationMethods", []):
                continue
            if "flash" in nome and not any(p in nome for p in proibidos):
                nomes.append(nome)
        if not nomes:
            return None
        for preferido in ("gemini-flash-latest",):
            if preferido in nomes:
                return preferido
        estaveis = [n for n in nomes if "preview" not in n and "exp" not in n]
        return sorted(estaveis or nomes)[-1]


class AssistenteLocal(ProvedorIA):
    """Assistente de IA de linha de comando já instalado e logado no computador (sem chave de API).

    A ferramenta só pede uma resposta em texto: o assistente roda numa pasta temporária vazia,
    sem ferramentas (não lê nem altera arquivos do projeto), e a resposta volta pela saída padrão.
    """

    executavel = ""          # nome do programa no PATH
    TEMPO_LIMITE = 900       # segundos por chamada: um protótipo HTML é uma resposta longa

    def __init__(self, caminho: str | None = None):
        super().__init__()
        self.caminho = caminho or shutil.which(self.executavel)
        if not self.caminho:
            raise ErroIA(f"{self.nome} não está instalado (o comando '{self.executavel}' não foi encontrado).")
        self.modelo = os.environ.get("IA_MODELO") or "modelo padrão da sua conta"

    @classmethod
    def instalado(cls) -> bool:
        return shutil.which(cls.executavel) is not None

    def _argumentos(self, pasta: Path) -> list[str]:
        raise NotImplementedError

    def _entrada(self, sistema: str, usuario: str) -> str:
        """Texto enviado pela entrada padrão. Por padrão, a instrução de sistema vai junto da mensagem."""
        return f"{sistema}\n\n---\n\n{usuario}"

    def _ler_resposta(self, saida: str, pasta: Path) -> str:
        return saida.strip()

    def gerar(self, sistema: str, usuario: str, formato_json: bool = False) -> str:
        if formato_json:
            usuario += "\n\nResponda somente com o JSON, sem nenhum texto antes ou depois."
        with tempfile.TemporaryDirectory(prefix="dopapo-ia-") as nome_pasta:
            pasta = Path(nome_pasta)
            (pasta / "sistema.md").write_text(sistema, encoding="utf-8")
            try:
                processo = subprocess.run(
                    [self.caminho, *self._argumentos(pasta)],
                    input=self._entrada(sistema, usuario),
                    capture_output=True, text=True, encoding="utf-8", errors="replace",
                    cwd=pasta, timeout=self.TEMPO_LIMITE,
                )
            except subprocess.TimeoutExpired as erro:
                raise ErroIA(f"O {self.nome} não respondeu em {self.TEMPO_LIMITE // 60} minutos.") from erro
            except OSError as erro:
                raise ErroIA(f"Não foi possível abrir o {self.nome}: {erro}") from erro
            if processo.returncode != 0:
                detalhe = (processo.stderr.strip() or processo.stdout.strip())[-600:] or "sem mensagem"
                raise ErroIA(f"O {self.nome} terminou com erro (código {processo.returncode}): {detalhe}. "
                             f"Confira se ele está instalado e se você já fez login nele.")
            texto = self._ler_resposta(processo.stdout, pasta)
        if not texto:
            raise ErroIA(f"Resposta vazia do {self.nome}.")
        return texto


class ClaudeCode(AssistenteLocal):
    """Claude Code (Anthropic), no modo não interativo (-p), com a conta logada no computador."""

    nome, executavel = "Claude Code", "claude"

    def _argumentos(self, pasta: Path) -> list[str]:
        argumentos = [
            "-p", "--output-format", "json",
            "--system-prompt-file", str(pasta / "sistema.md"),   # substitui as instruções de programador do Claude Code
            "--tools", "",                                       # nenhuma ferramenta: só responde
            "--strict-mcp-config", "--disable-slash-commands",   # sem servidores MCP, skills ou comandos
            "--setting-sources", "project",                      # não carrega configurações nem hooks do usuário
            "--no-session-persistence",
        ]
        if os.environ.get("IA_MODELO"):
            argumentos += ["--model", os.environ["IA_MODELO"]]
        return argumentos

    def _entrada(self, sistema: str, usuario: str) -> str:
        return usuario  # a instrução de sistema vai pelo arquivo

    def _ler_resposta(self, saida: str, pasta: Path) -> str:
        try:
            dados = json.loads(saida)
        except json.JSONDecodeError as erro:
            raise ErroIA(f"Resposta inesperada do Claude Code: {saida.strip()[:300]}") from erro
        if dados.get("is_error"):
            raise ErroIA(f"O Claude Code devolveu um erro: {str(dados.get('result') or dados.get('subtype'))[:400]}")
        self.ultimo_uso = dados.get("usage") or {}
        modelos = list(dados.get("modelUsage") or {})
        if modelos:
            self.modelo = modelos[0]
        self.ultimo_motivo = "MAX_TOKENS" if dados.get("stop_reason") == "max_tokens" else "STOP"
        return str(dados.get("result") or "").strip()


class Codex(AssistenteLocal):
    """Codex CLI (OpenAI), com 'codex exec' em sandbox somente leitura e a conta logada no computador."""

    nome, executavel = "Codex", "codex"

    def _argumentos(self, pasta: Path) -> list[str]:
        argumentos = ["exec", "-", "--sandbox", "read-only", "--skip-git-repo-check",
                      "--output-last-message", str(pasta / "resposta.txt")]
        if os.environ.get("IA_MODELO"):
            argumentos += ["--model", os.environ["IA_MODELO"]]
        return argumentos

    def _ler_resposta(self, saida: str, pasta: Path) -> str:
        arquivo = pasta / "resposta.txt"
        self.ultimo_motivo = "STOP"
        return arquivo.read_text(encoding="utf-8").strip() if arquivo.exists() else saida.strip()


class GeminiCLI(AssistenteLocal):
    """Gemini CLI (Google), no modo não interativo, com o login já feito no computador."""

    nome, executavel = "Gemini CLI", "gemini"

    def _argumentos(self, pasta: Path) -> list[str]:
        # -p força o modo não interativo; o texto é acrescentado depois do que chega pela entrada padrão
        argumentos = ["--output-format", "json", "-p", "Responda seguindo as instrucoes acima."]
        if os.environ.get("IA_MODELO"):
            argumentos += ["--model", os.environ["IA_MODELO"]]
        return argumentos

    def _ler_resposta(self, saida: str, pasta: Path) -> str:
        inicio, fim = saida.find("{"), saida.rfind("}")
        try:
            dados = json.loads(saida[inicio:fim + 1])
        except (json.JSONDecodeError, ValueError) as erro:
            raise ErroIA(f"Resposta inesperada do Gemini CLI: {saida.strip()[:300]}") from erro
        if dados.get("error"):
            raise ErroIA(f"O Gemini CLI devolveu um erro: {str(dados['error'])[:400]}")
        self.ultimo_uso = dados.get("stats") or {}
        self.ultimo_motivo = "STOP"
        return str(dados.get("response") or "").strip()


ASSISTENTES = (ClaudeCode, Codex, GeminiCLI)  # ordem de preferência na escolha automática
PROVEDORES = {"gemini": Gemini, "claude": ClaudeCode, "codex": Codex, "gemini-cli": GeminiCLI}


def _tem_chave_gemini() -> bool:
    chave = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or ""
    return bool(chave) and not chave.startswith("cole_sua")


def criar_provedor() -> ProvedorIA:
    """Fábrica: escolhe o provedor pela variável IA_PROVEDOR.

    auto (padrão): usa a chave do Gemini se ela estiver no .env; senão, o primeiro assistente instalado
    (Claude Code, Codex ou Gemini CLI). Também aceita gemini, claude, codex ou gemini-cli.
    """
    nome = os.environ.get("IA_PROVEDOR", "auto").strip().lower() or "auto"
    if nome in PROVEDORES:
        return PROVEDORES[nome]()
    if nome != "auto":
        raise ErroIA(f"IA_PROVEDOR='{nome}' não existe. Use auto, " + ", ".join(PROVEDORES) + ".")
    if _tem_chave_gemini():
        return Gemini()
    for classe in ASSISTENTES:
        if classe.instalado():
            return classe()
    raise ErroIA(
        "Nenhuma IA disponível. Use uma destas opções: (1) instale e faça login num assistente de IA "
        "(Claude Code, Codex ou Gemini CLI), que a ferramenta usa com a sua própria conta, sem chave; ou "
        "(2) crie uma chave grátis do Gemini em https://aistudio.google.com/apikey e coloque no arquivo .env "
        "como GEMINI_API_KEY=... (veja .env.exemplo)."
    )
