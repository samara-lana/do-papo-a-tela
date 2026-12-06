"""Interface web local da ferramenta Do Papo à Tela.

Uso:  python app.py        (abre http://localhost:8000 no navegador)

Só usa a biblioteca padrão do Python. As chamadas demoradas (IA e publicação)
rodam em segundo plano e a página acompanha o progresso consultando /api/tarefa/<id>.
"""

import json
import mimetypes
import sys
import threading
import traceback
import uuid
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

from dopapo import paginas, pipeline
from dopapo.config import EXEMPLOS, MODELOS, carregar_env
from dopapo.ia import criar_provedor

PORTA = 8000
TAREFAS: dict[str, dict] = {}
TRAVA = threading.Lock()


def iniciar_tarefa(funcao) -> str:
    """Roda funcao(log) numa thread e devolve o id para acompanhar."""
    tid = uuid.uuid4().hex[:10]
    tarefa = {"status": "rodando", "log": [], "resultado": None, "erro": None}
    with TRAVA:
        TAREFAS[tid] = tarefa

    def log(mensagem: str) -> None:
        print(mensagem, flush=True)
        tarefa["log"].append(mensagem)

    def rodar():
        try:
            tarefa["resultado"] = funcao(log)
            tarefa["status"] = "ok"
        except Exception as erro:  # mostra o erro na tela em vez de derrubar o servidor
            traceback.print_exc()
            tarefa["erro"] = str(erro)
            tarefa["status"] = "erro"

    threading.Thread(target=rodar, daemon=True).start()
    return tid


def renderizar_inicio() -> str:
    exemplos = [
        {"nome": arq.stem.replace("-", " ").capitalize(), "texto": arq.read_text(encoding="utf-8")}
        for arq in sorted(EXEMPLOS.glob("*.txt"))
    ]
    dados = {"exemplos": exemplos, "projetos": pipeline.listar_projetos()}
    html = (MODELOS / "inicio.html").read_text(encoding="utf-8")
    return html.replace(paginas.MARCADOR, paginas.json_para_script(dados), 1)


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, formato, *args):  # silencia o log de cada requisição
        pass

    # ---------------- respostas ----------------
    def _enviar(self, codigo: int, corpo: bytes, tipo: str) -> None:
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def _html(self, html: str) -> None:
        self._enviar(200, html.encode("utf-8"), "text/html; charset=utf-8")

    def _json(self, dados, codigo: int = 200) -> None:
        self._enviar(codigo, json.dumps(dados, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def _ler_json(self) -> dict:
        tamanho = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(tamanho).decode("utf-8")) if tamanho else {}

    # ---------------- rotas ----------------
    def _partes(self) -> list[str]:
        partes = [unquote(p) for p in urlparse(self.path).path.strip("/").split("/") if p]
        if any(p in (".", "..") or "\\" in p or ":" in p for p in partes):
            raise ValueError("Caminho inválido.")
        return partes

    def _redirecionar(self, destino: str) -> None:
        self.send_response(302)
        self.send_header("Location", destino)
        self.end_headers()

    def do_GET(self):
        try:
            partes = self._partes()
            if not partes:
                return self._html(renderizar_inicio())
            if partes == ["favicon.ico"]:
                return self._enviar(204, b"", "image/x-icon")
            if partes[:2] == ["api", "tarefa"] and len(partes) == 3:
                tarefa = TAREFAS.get(partes[2])
                return self._json(tarefa) if tarefa else self._json({"erro": "tarefa não encontrada"}, 404)
            if partes[0] == "projeto" and len(partes) >= 2:
                slug = partes[1]
                pasta = pipeline.pasta_do_projeto(slug)
                if len(partes) == 2:
                    return self._redirecionar(f"/projeto/{slug}/engenheiro")
                if partes[2:] == ["engenheiro"]:
                    spec = pipeline.carregar(slug)
                    return self._html(paginas.montar_engenheiro(spec, pasta, modo_app=True))
                if partes[2:] == ["cliente"]:
                    return self._redirecionar(f"/projeto/{slug}/cliente/index.html")
                if partes[2] == "cliente":
                    base = (pasta / "cliente").resolve()
                    alvo = (base / "/".join(partes[3:] or ["index.html"])).resolve()
                    if base in alvo.parents and alvo.is_file():
                        tipo = mimetypes.guess_type(alvo.name)[0] or "application/octet-stream"
                        if tipo.startswith("text/"):
                            tipo += "; charset=utf-8"
                        return self._enviar(200, alvo.read_bytes(), tipo)
            self._enviar(404, "Página não encontrada".encode("utf-8"), "text/plain; charset=utf-8")
        except FileNotFoundError:
            self._enviar(404, "Projeto não encontrado".encode("utf-8"), "text/plain; charset=utf-8")
        except ValueError as erro:
            self._enviar(400, str(erro).encode("utf-8"), "text/plain; charset=utf-8")

    def do_POST(self):
        # só aceita pedidos vindos da própria interface (bloqueia outro site aberto no navegador)
        if self.headers.get("Sec-Fetch-Site") not in (None, "same-origin", "none"):
            return self._json({"erro": "origem não permitida"}, 403)
        try:
            partes = self._partes()
            if partes == ["api", "analisar"]:
                conversa = str(self._ler_json().get("conversa", ""))
                ia = criar_provedor()
                tid = iniciar_tarefa(lambda log: {"slug": pipeline.analisar(conversa, ia, log)["projeto"]["slug"]})
                return self._json({"tarefa": tid})

            if len(partes) == 4 and partes[:2] == ["api", "projeto"]:
                slug, acao = partes[2], partes[3]
                spec = pipeline.carregar(slug)
                if acao == "revisao":
                    pipeline.aplicar_revisao(spec, self._ler_json())
                    return self._json({"ok": True})
                if acao == "prototipar":
                    ia = criar_provedor()
                    tid = iniciar_tarefa(lambda log: {"versao": pipeline.prototipar(spec, ia, log)["versao"]})
                    return self._json({"tarefa": tid})
                if acao == "publicar":
                    tid = iniciar_tarefa(lambda log: {"url": pipeline.publicar(spec, log)["publicacao"]["url"]})
                    return self._json({"tarefa": tid})
            self._json({"erro": "rota não encontrada"}, 404)
        except FileNotFoundError:
            self._json({"erro": "projeto não encontrado"}, 404)
        except Exception as erro:
            self._json({"erro": str(erro)}, 400)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    carregar_env()
    numeros = [a for a in sys.argv[1:] if a.isdigit()]
    porta = int(numeros[0]) if numeros else PORTA
    servidor = ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)
    url = f"http://localhost:{porta}"
    print(f"Do Papo à Tela rodando em {url}  (Ctrl+C para parar)")
    if "--sem-navegador" not in sys.argv:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nEncerrado.")


if __name__ == "__main__":
    main()
