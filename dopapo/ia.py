"""Acesso ao modelo de linguagem.

Padrão Strategy: o restante da ferramenta só conhece a interface ProvedorIA.
Trocar de fornecedor (ou usar um dublê nos testes) não exige mudar o pipeline.
"""

import http.client
import json
import os
import time
import urllib.error
import urllib.request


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


def criar_provedor() -> ProvedorIA:
    """Fábrica: escolhe o provedor pela variável IA_PROVEDOR (hoje só 'gemini' está implementado)."""
    nome = os.environ.get("IA_PROVEDOR", "gemini").lower()
    if nome == "gemini":
        return Gemini()
    raise ErroIA(f"Provedor de IA '{nome}' ainda não implementado. Use IA_PROVEDOR=gemini.")
