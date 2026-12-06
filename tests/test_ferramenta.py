"""Testes automatizados das partes determinísticas e do pipeline com um dublê de IA.

Rodar:  python -m unittest discover -s tests -v

O dublê (IAFalsa) implementa a mesma interface ProvedorIA (padrão Strategy),
então o pipeline inteiro é testado sem gastar chamadas reais à API.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dopapo import ia, paginas, pipeline  # noqa: E402
from dopapo.ia import ProvedorIA  # noqa: E402
from dopapo.verificacao import (injetar_rastreio, limpar_html, limpar_para_cliente, verificar_especificacao,  # noqa: E402
                                verificar_origem, verificar_prototipo)

CONVERSA = (
    "Engenheira: Como funciona hoje?\n"
    "Carla: Hoje é tudo pelo WhatsApp, e é uma bagunça.\n"
    "Carla: Eu queria que o próprio cliente conseguisse marcar o banho ou a tosa sozinho, vendo os horários livres.\n"
    "Juninho: E tem que aparecer o porte do bicho, porque o banho de um golden leva quase duas horas.\n"
    "Carla: Pode remarcar, mas com pelo menos duas horas de antecedência.\n"
)

ESPEC_FALSA = {
    "projeto": {"nome": "Agenda Pet Teste", "cliente": "Carla", "resumo": "Agendamento de banho e tosa."},
    "requisitos": [
        {"id": "RF01", "tipo": "RF", "descricao": "O sistema deve permitir agendar banho ou tosa.",
         "prioridade": "Must", "origem": "o próprio cliente conseguisse marcar o banho ou a tosa sozinho"},
        {"id": "RF02", "tipo": "RF", "descricao": "O sistema deve registrar o porte do animal.",
         "prioridade": "Must", "origem": "tem que aparecer o porte do bicho"},
        {"id": "RF03", "tipo": "RF", "descricao": "O sistema deve permitir remarcar com 2 h de antecedência.",
         "prioridade": "Should", "origem": "pode remarcar com no mínimo duas horas de antecedência"},
        {"id": "RF04", "tipo": "RF", "descricao": "O sistema deve aceitar pagamento com criptomoedas.",
         "prioridade": "Could", "origem": "a Carla quer receber em bitcoin"},
        {"id": "RF05", "tipo": "RF", "descricao": "O sistema deve exigir login.", "prioridade": "Should",
         "origem": "", "suposicao": True},
    ],
    "ambiguidades": [{"id": "AMB1", "trecho": "é uma bagunça", "problema": "vago", "pergunta": "O que mais atrapalha?",
                      "interpretacoes": ["horários", "mensagens"]}],
    "opcoes": [
        {"id": "A", "nome": "Essencial", "descricao_cliente": "Simples.", "requisitos": ["RF01", "RF02"]},
        {"id": "B", "nome": "Completa", "descricao_cliente": "Tudo.", "requisitos": ["RF01", "RF02", "RF03", "RF04", "RF99"]},
        {"id": "C", "nome": "Alternativa", "descricao_cliente": "Diferente.", "requisitos": ["RF01"]},
    ],
}

HTML_FALSO = """```html
<!DOCTYPE html><html><head><title>x</title></head><body>
<button data-rf="RF01">Marcar banho</button><span data-rf="RF02 RF03">Porte</span>
</body></html>
```"""


class IAFalsa(ProvedorIA):
    """Dublê de teste: devolve respostas fixas e conta as chamadas."""
    nome, modelo = "IA falsa", "dublê"

    def __init__(self):
        super().__init__()
        self.registro = []  # lista compartilhada entre as cópias feitas pelo pipeline

    @property
    def chamadas(self):
        return len(self.registro)

    def gerar(self, sistema, usuario, formato_json=False):
        self.registro.append("json" if formato_json else "html")
        self.ultimo_motivo = "STOP"
        return json.dumps(ESPEC_FALSA) if formato_json else HTML_FALSO


class TesteOrigem(unittest.TestCase):
    def test_citacao_exata_ignora_acento_e_maiusculas(self):
        v = verificar_origem("o PROPRIO cliente conseguisse marcar o banho", CONVERSA)
        self.assertEqual(v["status"], "confirmado")
        self.assertIn("próprio cliente", v["trecho_encontrado"])  # devolve o trecho original, com acento

    def test_parafrase_proxima(self):
        v = verificar_origem("pode remarcar com no mínimo duas horas de antecedência", CONVERSA)
        self.assertEqual(v["status"], "parecido")
        self.assertGreaterEqual(v["similaridade"], 0.6)

    def test_fala_inventada(self):
        v = verificar_origem("a Carla quer receber em bitcoin", CONVERSA)
        self.assertEqual(v["status"], "nao_encontrado")

    def test_sem_origem_e_suposicao(self):
        self.assertEqual(verificar_origem("", CONVERSA)["status"], "suposicao")


class TesteEspecificacao(unittest.TestCase):
    def setUp(self):
        self.spec = pipeline._normalizar(json.loads(json.dumps(ESPEC_FALSA)))
        self.spec["conversa"] = CONVERSA

    def test_metricas_e_alertas(self):
        alertas, m = verificar_especificacao(self.spec)
        self.assertEqual(m["total_requisitos"], 5)
        self.assertEqual(m["origem"], {"confirmado": 2, "parecido": 1, "nao_encontrado": 1, "suposicao": 1, "engenheiro": 0})
        textos = " ".join(a["texto"] for a in alertas)
        self.assertIn("RF04", textos)                         # fala inventada
        self.assertIn("RF99", textos)                         # ID inexistente na opção B
        self.assertIn("Opção C não inclui requisitos essenciais (Must): RF02", textos)

    def test_id_inexistente_e_removido_da_opcao(self):
        verificar_especificacao(self.spec)
        self.assertNotIn("RF99", self.spec["opcoes"][1]["requisitos"])


class TestePrototipo(unittest.TestCase):
    def test_cobertura_pelo_atributo_data_rf(self):
        html = limpar_html(HTML_FALSO)
        self.assertTrue(html.startswith("<!DOCTYPE html>"))
        r = verificar_prototipo(html, {"id": "B", "requisitos": ["RF01", "RF02", "RF03", "RF04"]})
        self.assertEqual(r["faltando"], ["RF04"])
        self.assertEqual(r["cobertura_pct"], 75)

    def test_recurso_externo_e_html_cortado(self):
        html = '<!DOCTYPE html><html><head><script src="https://cdn.exemplo.com/x.js"></script></head><body data-rf="RF01">'
        r = verificar_prototipo(html, {"id": "A", "requisitos": ["RF01"]})
        niveis = {a["nivel"] for a in r["alertas"]}
        self.assertIn("erro", niveis)   # sem </html>
        self.assertIn("aviso", niveis)  # CDN externo

    def test_copia_do_cliente_sem_marcacoes(self):
        marcado = injetar_rastreio(limpar_html(HTML_FALSO))
        limpo = limpar_para_cliente(marcado)
        self.assertNotIn("data-rf", limpo)
        self.assertNotIn("rastrear", limpo)
        self.assertIn("Marcar banho", limpo)

    def test_rastreio_e_injetado_antes_do_body(self):
        html = injetar_rastreio("<html><body><p>oi</p></body></html>")
        self.assertLess(html.index("rastrear"), html.index("</body>"))


class TestePipeline(unittest.TestCase):
    """Fluxo completo (analisar -> revisar -> prototipar) com o dublê, numa pasta temporária."""

    def setUp(self):
        self.temp = Path(tempfile.mkdtemp())
        self.saida_original = pipeline.SAIDA
        pipeline.SAIDA = self.temp

    def tearDown(self):
        pipeline.SAIDA = self.saida_original
        shutil.rmtree(self.temp, ignore_errors=True)

    def test_fluxo_completo(self):
        ia = IAFalsa()
        spec = pipeline.analisar(CONVERSA * 2, ia, log=lambda m: None)
        self.assertEqual(spec["projeto"]["slug"], "agenda-pet-teste")
        self.assertTrue((self.temp / "agenda-pet-teste" / "engenheiro.html").exists())

        # o engenheiro remove a fala inventada e cria um requisito novo
        revisao = {"requisitos": [{"id": r["id"], "descricao": r["descricao"], "prioridade": r["prioridade"]}
                                  for r in spec["requisitos"] if r["id"] != "RF04"]}
        revisao["requisitos"].append({"id": "RF06", "descricao": "O sistema deve mostrar a agenda do dia.", "prioridade": "Must"})
        spec = pipeline.aplicar_revisao(spec, revisao)
        self.assertNotIn("RF04", [r["id"] for r in spec["requisitos"]])
        self.assertEqual(spec["requisitos"][-1]["verificacao"]["status"], "engenheiro")

        spec = pipeline.prototipar(spec, ia, log=lambda m: None)
        self.assertEqual(ia.chamadas, 4)  # 1 análise + 3 protótipos
        self.assertEqual(spec["versao"], 1)
        pasta_cliente = self.temp / "agenda-pet-teste" / "cliente"
        for letra in "abc":
            self.assertIn("rastrear", (pasta_cliente / "opcoes" / f"{letra}.html").read_text(encoding="utf-8"))

        # a página do cliente não pode expor requisitos
        pagina = (pasta_cliente / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("RF01", pagina)
        self.assertNotIn("O sistema deve", pagina)
        self.assertNotIn("conversa", json.dumps(paginas.dados_do_cliente(spec)))


class TesteCorrecoesDaRevisao(unittest.TestCase):
    """Casos encontrados na revisão de código (cada um quebrava a ferramenta antes da correção)."""

    def test_data_rf_dentro_de_javascript_conta_na_cobertura(self):
        html = ('<!DOCTYPE html><html><body><script>tela.innerHTML = `<button data-rf="RF1">x</button>`;'
                "el.setAttribute('data-rf', 'RF02'); b.dataset.rf = 'RNF01';</script></body></html>")
        r = verificar_prototipo(html, {"id": "A", "requisitos": ["RF01", "RF02", "RNF01"]})
        self.assertEqual(r["cobertura_pct"], 100)

    def test_html_malformado_nao_derruba(self):
        r = verificar_prototipo("<!DOCTYPE html><html><body data-rf='RF01'><![PALAVRA x</body></html>",
                                {"id": "A", "requisitos": ["RF01"]})
        self.assertEqual(r["faltando"], [])

    def test_normalizar_aceita_formatos_estranhos(self):
        spec = pipeline._normalizar({
            "projeto": "Agenda Pet",
            "requisitos": {"funcionais": [{"id": "rf 1", "descricao": "O sistema deve agendar.", "prioridade": "MUST-HAVE"}]},
            "ambiguidades": [{"trecho": "x", "interpretacoes": 2}],
            "opcoes": {"A": {"nome": "Essencial", "requisitos": "RF1, RF01", "telas": "Agenda, Perfil",
                             "decisoes": [{"ambiguidade": ["AMB1"], "escolha": "y"}]}},
        })
        self.assertEqual(spec["requisitos"][0]["id"], "RF01")
        self.assertEqual(spec["requisitos"][0]["prioridade"], "Must")
        self.assertEqual(spec["opcoes"][0]["requisitos"], ["RF01"])
        self.assertEqual(spec["opcoes"][0]["telas"], ["Agenda", "Perfil"])
        self.assertIsInstance(spec["opcoes"][0]["decisoes"][0]["ambiguidade"], str)

    def test_whatsapp_recebe_codigo_do_pais(self):
        self.assertEqual(paginas.numero_whatsapp("(31) 99999-0000"), "5531999990000")
        self.assertEqual(paginas.numero_whatsapp("+55 31 99999-0000"), "5531999990000")

    def test_json_no_script_nao_tem_menor_que(self):
        self.assertNotIn("<", paginas.json_para_script({"t": "<!-- <script> </script>"}))

    def test_requisito_novo_nao_herda_origem_de_removido(self):
        spec = pipeline._normalizar(json.loads(json.dumps(ESPEC_FALSA)))
        spec["conversa"] = CONVERSA
        spec["projeto"]["slug"] = "x"
        antigo_salvar = pipeline.salvar
        pipeline.salvar = lambda s: None
        try:
            pipeline.aplicar_revisao(spec, {"requisitos": [
                {"id": "RF04", "descricao": "O sistema deve mostrar a agenda do dia.", "prioridade": "Must", "novo": True}]})
        finally:
            pipeline.salvar = antigo_salvar
        self.assertEqual(spec["requisitos"][0]["autor"], "engenheiro")
        self.assertEqual(spec["requisitos"][0]["origem"], "")

    def test_falha_em_uma_opcao_nao_altera_nada(self):
        class IAInstavel(IAFalsa):
            def gerar(self, sistema, usuario, formato_json=False):
                if '"id": "B"' in usuario:
                    raise RuntimeError("503 overloaded")
                return super().gerar(sistema, usuario, formato_json)
        temp = Path(tempfile.mkdtemp())
        original, pipeline.SAIDA = pipeline.SAIDA, temp
        try:
            spec = pipeline.analisar(CONVERSA * 2, IAFalsa(), log=lambda m: None)
            with self.assertRaises(Exception):
                pipeline.prototipar(spec, IAInstavel(), log=lambda m: None)
            self.assertFalse((temp / spec["projeto"]["slug"] / "cliente" / "opcoes" / "a.html").exists())
            self.assertEqual(pipeline.carregar(spec["projeto"]["slug"])["versao"], 0)
        finally:
            pipeline.SAIDA = original
            shutil.rmtree(temp, ignore_errors=True)


class TesteProvedores(unittest.TestCase):
    """Escolha da IA e leitura das respostas dos assistentes instalados, sem chamar nenhuma IA de verdade."""

    def setUp(self):
        variaveis = ("IA_PROVEDOR", "IA_MODELO", "GEMINI_API_KEY", "GOOGLE_API_KEY")
        self.ambiente = mock.patch.dict(os.environ, {v: "" for v in variaveis})
        self.ambiente.start()
        self.addCleanup(self.ambiente.stop)

    @staticmethod
    def _instalados(*nomes):
        return mock.patch("dopapo.ia.shutil.which", lambda exe: f"C:/fake/{exe}.exe" if exe in nomes else None)

    def test_escolha_automatica(self):
        with self._instalados("codex", "claude"):
            self.assertIsInstance(ia.criar_provedor(), ia.ClaudeCode)   # Claude Code vem antes do Codex
            os.environ["GEMINI_API_KEY"] = "chave-de-teste"
            self.assertIsInstance(ia.criar_provedor(), ia.Gemini)       # a chave no .env tem prioridade
        os.environ["GEMINI_API_KEY"] = ""
        with self._instalados("gemini"):
            self.assertIsInstance(ia.criar_provedor(), ia.GeminiCLI)
        with self._instalados():
            with self.assertRaisesRegex(ia.ErroIA, "Nenhuma IA disponível"):
                ia.criar_provedor()
        os.environ["IA_PROVEDOR"] = "chatbot"
        with self.assertRaisesRegex(ia.ErroIA, "não existe"):
            ia.criar_provedor()

    def test_claude_code_sem_ferramentas_e_fora_do_projeto(self):
        chamada = {}

        def falso_run(argumentos, **opcoes):
            pasta = Path(opcoes["cwd"])
            chamada.update(argumentos=argumentos, entrada=opcoes["input"], pasta=pasta,
                           sistema=(pasta / "sistema.md").read_text(encoding="utf-8"))
            saida = {"type": "result", "is_error": False, "result": '{"ok": true}', "stop_reason": "end_turn",
                     "usage": {"output_tokens": 5}, "modelUsage": {"claude-modelo-x": {}}}
            return subprocess.CompletedProcess(argumentos, 0, json.dumps(saida), "")

        with self._instalados("claude"), mock.patch("dopapo.ia.subprocess.run", falso_run):
            provedor = ia.ClaudeCode()
            texto = provedor.gerar("Você é analista.", "Conversa: maçã", formato_json=True)
        self.assertEqual(texto, '{"ok": true}')
        self.assertEqual(provedor.modelo, "claude-modelo-x")
        self.assertEqual(provedor.ultimo_motivo, "STOP")
        self.assertEqual(chamada["sistema"], "Você é analista.")
        self.assertIn("Conversa: maçã", chamada["entrada"])
        tools = chamada["argumentos"].index("--tools")
        self.assertEqual(chamada["argumentos"][tools + 1], "")                 # nenhuma ferramenta
        raiz = Path(pipeline.__file__).resolve().parent.parent
        self.assertNotIn(raiz, [chamada["pasta"], *chamada["pasta"].parents])  # roda fora do projeto
        self.assertFalse(chamada["pasta"].exists())                            # pasta temporária apagada

    def test_erros_do_assistente_viram_erro_ia(self):
        respostas = [
            subprocess.CompletedProcess([], 1, "", "Not logged in"),
            subprocess.CompletedProcess([], 0, json.dumps({"is_error": True, "result": "limite de uso"}), ""),
            subprocess.CompletedProcess([], 0, json.dumps({"is_error": False, "result": ""}), ""),
        ]
        with self._instalados("claude"), mock.patch("dopapo.ia.subprocess.run", side_effect=respostas):
            for esperado in ("login", "limite de uso", "vazia"):
                with self.assertRaisesRegex(ia.ErroIA, esperado):
                    ia.ClaudeCode().gerar("sistema", "mensagem")

    def test_codex_le_a_ultima_mensagem_do_arquivo(self):
        def falso_run(argumentos, **opcoes):
            arquivo = Path(argumentos[argumentos.index("--output-last-message") + 1])
            arquivo.write_text("<!DOCTYPE html><html></html>", encoding="utf-8")
            return subprocess.CompletedProcess(argumentos, 0, "progresso e resposta", "")

        with self._instalados("codex"), mock.patch("dopapo.ia.subprocess.run", falso_run):
            self.assertEqual(ia.Codex().gerar("sistema", "mensagem"), "<!DOCTYPE html><html></html>")


if __name__ == "__main__":
    unittest.main()
