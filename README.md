# Do Papo à Tela

**Da conversa com o cliente a três protótipos navegáveis, com cada requisito rastreável até a fala de origem.**

Prova de conceito desenvolvida para a disciplina Fundamentos de Engenharia de Software (PUC): uma ferramenta original com inteligência artificial para apoiar a Engenharia de Requisitos.

- **Link do protótipo publicado:** <https://wisebramblebb1c-papo-agenda-banho-de-cheiro.agenthost.page/?k=4fg5fjxhmh>
- **Vídeo de apresentação:** <https://github.com/samara-lana/do-papo-a-tela/blob/main/apresentacao/Do-Papo-a-Tela.mp4> (7min46s, na pasta [`apresentacao/`](apresentacao/); na página do arquivo, use o botão de baixar)
- **Exemplo de saída:** pasta [`exemplo/`](exemplo/), gerada numa execução real da ferramenta (dá para abrir sem chave de API)

---

## O que é e qual problema resolve

O que o cliente fala numa reunião raramente vira exatamente o que a equipe entende. A equipe devolve uma lista de requisitos em texto, e o cliente, que não é da área, tem dificuldade de validar essa lista: concorda com tudo e só percebe o erro quando vê o sistema pronto. Erro de requisito descoberto tarde custa caro, porque o custo de correção cresce a cada fase do projeto. Protótipos ajudam, já que o cliente reage melhor ao que vê do que ao que lê, mas levam tempo para fazer, e quase sempre se faz um só, com uma única interpretação do pedido.

O **Do Papo à Tela** recebe a transcrição ou as anotações da reunião e:

1. usa uma IA no papel de **analista de requisitos** para gerar requisitos funcionais e não funcionais ("O sistema deve..."), com prioridade MoSCoW, o **trecho literal da fala** que originou cada requisito, as **ambiguidades** (com a pergunta a fazer ao cliente) e **três opções de protótipo** que representam três interpretações diferentes do pedido;
2. **confere com código, sem IA**, se cada trecho citado existe mesmo na conversa e se a especificação respeita as regras;
3. abre um **painel para o engenheiro revisar**: editar, remover e adicionar requisitos e escolher o que entra em cada opção;
4. usa a IA no papel de **designer** para gerar os três protótipos HTML navegáveis, e mede com código se cada requisito planejado aparece na tela;
5. **publica só a página do cliente** num link privado, onde ele navega nas três opções e dá a opinião. Ao publicar uma nova versão, o mesmo link é atualizado.

Público-alvo: engenheiros de software, analistas e pequenas equipes que atendem clientes de fora da área de tecnologia.

## Como rodar (3 passos)

1. **Python 3.10 ou mais novo.** A ferramenta só usa a biblioteca padrão: não há nada para instalar com `pip`. Baixe ou clone este repositório.
2. **Uma IA.** A ferramenta usa a IA de quem a roda, de um destes dois jeitos:
   - **Assistente instalado, sem chave:** se o computador tem o **Claude Code**, o **Codex** ou o **Gemini CLI** instalado e com login feito, a ferramenta usa esse assistente automaticamente, com a conta da própria pessoa. Não há nada para configurar.
   - **Chave grátis do Gemini:** crie em <https://aistudio.google.com/apikey>, copie o arquivo `.env.exemplo` para `.env` e cole a chave:
     ```
     GEMINI_API_KEY=sua_chave_aqui
     ```
   Se houver chave no `.env`, ela tem prioridade. Para escolher um jeito específico, use a variável `IA_PROVEDOR` (veja [Uso pela linha de comando](#uso-pela-linha-de-comando)).
3. **Abra a interface:**
   ```
   python app.py
   ```
   O navegador abre em <http://localhost:8000>. (Outra porta: `python app.py 8080`. Sem abrir o navegador: `python app.py --sem-navegador`.)

## Como verificar o funcionamento

### Sem chave de API (testes automatizados)

```
python -m unittest discover -s tests -v
```

São 22 testes que rodam em cerca de um segundo, sem chave e sem internet. Eles usam um **dublê de IA** (`IAFalsa`), que implementa a mesma interface dos provedores reais e devolve respostas fixas. Os testes cobrem:

- verificação de origem: citação exata (ignorando acentos e maiúsculas), paráfrase próxima, fala inventada e suposição sem origem;
- regras da especificação: métricas, alertas e remoção de IDs inexistentes das opções;
- protótipos: cobertura pelo atributo `data-rf`, alerta de recurso externo e de HTML cortado, e injeção do modo de rastreabilidade;
- o fluxo completo (analisar, revisar, prototipar) numa pasta temporária, conferindo que a página do cliente **não** contém requisitos nem a conversa;
- escolha da IA: chave do `.env` primeiro, depois o primeiro assistente instalado; o assistente é chamado sem ferramentas e numa pasta temporária fora do projeto; erros dele (como falta de login) viram uma mensagem clara;
- robustez: JSON da IA em formatos inesperados, IDs escritos de jeitos diferentes ("rf 1" = "RF01"), `data-rf` criado por JavaScript, HTML malformado, falha de uma das três chamadas (nenhum protótipo é alterado), requisito novo que não herda a origem de um removido, WhatsApp com código do país e a cópia publicada sem as marcações de requisito.

Também dá para ver o resultado de uma execução real, sem chave, na pasta [`exemplo/`](exemplo/): abra `engenheiro.html` (painel em modo somente leitura) e `cliente/index.html` (página do cliente). Se o navegador bloquear algum recurso ao abrir os arquivos direto do disco, sirva a pasta com `python -m http.server 8001 -d exemplo` e acesse <http://localhost:8001/engenheiro.html>.

### Com IA (fluxo completo)

1. Rode `python app.py` e clique em **Carregar exemplo: Pet shop** (reunião fictícia em `exemplos/pet-shop.txt`), ou cole a sua própria conversa.
2. Clique em **Analisar conversa com IA**. O registro mostra a IA trabalhando e, em seguida, a verificação sem IA. Ao terminar, abre o painel do engenheiro.
3. No painel, confira os indicadores e os alertas. Clique numa citação da tabela para ver o trecho destacado na conversa original. Leia as ambiguidades e as perguntas sugeridas.
4. Revise: remova suposições que o cliente não pediu, reescreva requisitos, ajuste prioridades, marque quais requisitos entram em cada opção (colunas A, B e C) e clique em **Salvar revisão**.
5. Clique em **Aprovar requisitos e gerar os 3 protótipos**. Os três são gerados em paralelo; pode levar alguns minutos. Cada cartão mostra a miniatura e a cobertura; use **Ver com rastreabilidade** para ver o selo do requisito sobre cada elemento.
6. Em **Enviar ao cliente**, preencha o WhatsApp e/ou o e-mail que vão receber a opinião (os botões de envio só aparecem na página do cliente se esses campos estiverem preenchidos) e clique em **Publicar para o cliente**. O link aparece no painel.
7. Abra o link, navegue nas opções, marque uma reação, comente, escolha a preferida e envie ou copie as respostas.
8. Veja em `saida/<projeto>/ia/` exatamente o que foi enviado e recebido em cada chamada à IA.

A publicação e as chamadas à IA precisam de internet.

## Uso pela linha de comando

A linha de comando usa a mesma lógica da interface web:

```
python papo.py analisar exemplos/pet-shop.txt   # etapa 1: gera a especificação em saida/<projeto>/
python papo.py listar                           # projetos já gerados
python papo.py prototipar <projeto>             # etapa 2: gera os 3 protótipos a partir da especificação
python papo.py publicar <projeto>               # etapa 3: publica a página do cliente
python papo.py tudo exemplos/pet-shop.txt       # as três etapas seguidas, SEM pausa para revisão
```

Entre `analisar` e `prototipar`, a revisão pode ser feita no painel da interface web (`/projeto/<projeto>/engenheiro`) ou editando `saida/<projeto>/especificacao.json`; a verificação é refeita antes de gerar os protótipos. O comando `tudo` pula a revisão humana e existe só para testes rápidos: não use para mandar algo a um cliente de verdade.

Variáveis opcionais no `.env`: `IA_PROVEDOR` (`auto`, o padrão, ou `gemini`, `claude`, `codex`, `gemini-cli`), `IA_MODELO` (modelo do assistente instalado, por exemplo `sonnet` no Claude Code; sem ela, vale o padrão da conta), `GEMINI_MODEL` (padrão `gemini-flash-latest`) e `AGENTHOST_TOKEN` (alternativa ao arquivo `.agenthost.json`).

## Fluxo e arquitetura

A ferramenta é organizada como um **pipeline** (estilo *pipes and filters*): cada etapa recebe a especificação (um dicionário salvo em `especificacao.json`), acrescenta algo e passa adiante.

```mermaid
flowchart LR
    E[/"Conversa com o cliente<br>(transcrição ou anotações)"/] --> A["1. IA analista<br>(Gemini ou assistente instalado)"]
    A --> V["2. Verificação<br>(código, sem IA)"]
    V --> R["3. Revisão<br>(engenheiro)"]
    R --> D["4. IA designer x3<br>(em paralelo)"]
    D --> C["Cobertura e modo ?rastrear<br>(código, sem IA)"]
    C --> P["5. Publicação<br>(agenthost.page)"]
    P --> K(["Cliente navega e opina"])
    K -.->|"opinião por WhatsApp, e-mail ou texto copiado"| R
    classDef ia fill:#efecff,stroke:#5a46d6,color:#1d1b26
    class A,D ia
```

| Etapa | Quem faz | Entrada | Saída | Código |
|---|---|---|---|---|
| 1. Análise | IA (analista) | conversa | requisitos, origem, MoSCoW, ambiguidades, 3 opções | `pipeline.analisar`, `prompts.ANALISTA_SISTEMA` |
| 2. Verificação | código | especificação + conversa | status de origem, alertas, métricas | `verificacao.verificar_especificacao` |
| 3. Revisão | engenheiro | painel | especificação revisada (e verificada de novo) | `pipeline.aplicar_revisao`, `modelos/engenheiro.html` |
| 4. Prototipação | IA (designer, 3 chamadas em paralelo) + código | especificação revisada | 3 HTML, cobertura, modo `?rastrear` | `pipeline.prototipar`, `verificacao.verificar_prototipo`, `verificacao.injetar_rastreio` |
| 5. Publicação | código | pasta `cliente/` | link do cliente (o mesmo a cada versão) | `pipeline.publicar`, `agenthost.publicar_pasta` |

Padrões e decisões de projeto:

- **Strategy** (`dopapo/ia.py`): o pipeline só conhece a interface `ProvedorIA` (método `gerar`). Há dois tipos de implementação real: `Gemini` (API do Google, com chave) e os assistentes instalados `ClaudeCode`, `Codex` e `GeminiCLI` (subclasses de `AssistenteLocal`, que chamam o programa do assistente com `subprocess`). `IAFalsa`, nos testes, é o dublê. A função `criar_provedor` escolhe a implementação: chave no `.env` primeiro; senão, o primeiro assistente instalado (ou o que a variável `IA_PROVEDOR` mandar). Trocar de fornecedor não exige mudar o pipeline.
- **Separação entre o probabilístico e o determinístico**: a IA gera; o código comum confere, mede e monta as páginas. A IA nunca decide sozinha o que vai ao cliente.
- **Rastreabilidade de ponta a ponta**: fala do cliente (campo `origem`, conferido na conversa) ↔ requisito (ID) ↔ elemento de tela (atributo `data-rf` no HTML do protótipo).
- **Transparência**: cada chamada à IA é gravada em `saida/<projeto>/ia/*.md` com provedor, modelo, duração, motivo de parada, tokens, instrução de sistema, mensagem enviada e resposta recebida.
- **Robustez**: se a resposta da análise não vier em JSON válido, o código pede de novo uma vez; no Gemini, em erros de limite de uso ou instabilidade (HTTP 429/5xx), espera 8, 20 e 45 segundos e tenta de novo, e se o nome do modelo for aposentado (HTTP 404), escolhe outro modelo "flash" disponível na conta; com um assistente instalado, cada chamada tem limite de 15 minutos e qualquer erro dele (por exemplo, login vencido) aparece com a mensagem do próprio assistente.
- **Assistente sem acesso ao projeto**: o assistente instalado é chamado sem nenhuma ferramenta (não lê, não edita e não roda comandos), numa pasta temporária vazia que é apagada depois; a ferramenta só lê a resposta em texto.

## Onde a IA participa e onde não participa

| Parte | Usa IA? | Como funciona |
|---|---|---|
| Extrair requisitos, prioridades, origem, ambiguidades e opções | **Sim** (papel de analista) | uma chamada com a instrução em `prompts.py`, resposta em JSON |
| Gerar os três protótipos HTML | **Sim** (papel de designer) | três chamadas em paralelo, uma por opção |
| Conferir se a fala citada existe na conversa | Não | `difflib.SequenceMatcher` sobre as palavras, ignorando acentos, maiúsculas e pontuação |
| Conferir regras (IDs repetidos, prioridade válida, 3 opções, Must em todas as opções, IDs inexistentes) | Não | código em `verificacao.py` |
| Medir a cobertura dos protótipos e detectar HTML cortado ou recursos externos | Não | leitura do HTML com `html.parser` |
| Modo de rastreabilidade (`?rastrear`) | Não | script inserido pelo código depois que a IA responde |
| Revisão e aprovação | Não | engenheiro, no painel |
| Página do cliente e publicação | Não | modelos HTML fixos e envio para o agenthost.page |

## Conteúdos da disciplina aplicados

A explicação completa de como cada conteúdo contribui está no vídeo. Em resumo:

- **Engenharia de Requisitos**: a conversa é a entrada da **elicitação**; a IA produz a **especificação** com requisitos funcionais e não funcionais verificáveis e identificados; a **priorização MoSCoW** define o MVP; a **análise de ambiguidades** gera perguntas para o cliente; a **validação** acontece pelos protótipos; e a **rastreabilidade** liga fala, requisito e tela, o que permite conferir cada passo.
- **Processo de software**: **prototipação descartável** como técnica de validação (os protótipos não viram o produto); **ciclo iterativo** curto (conversa, protótipo, opinião, correção pelo engenheiro, nova versão no mesmo link), que ataca o custo crescente de corrigir requisitos tarde; a opção A funciona como **MVP**, na linha dos **métodos ágeis**.
- **Arquitetura e padrões de projeto**: **pipeline** em etapas; padrão **Strategy** na interface `ProvedorIA` (API do Gemini, assistente instalado ou dublê de teste, sem mudar o pipeline); separação entre a parte probabilística (IA) e a verificação determinística (código).
- **Qualidade e testes**: **verificação automática** da saída da IA; **métricas** (porcentagem de requisitos com origem na fala, falas não encontradas, suposições, cobertura dos protótipos); **testes unitários** automatizados com dublê; **validação humana** como última barreira.

## Estrutura de pastas

```
do-papo-a-tela/
├── app.py                    interface web local (http://localhost:8000)
├── papo.py                   linha de comando (analisar, prototipar, publicar, tudo, listar)
├── .env.exemplo              modelo do arquivo .env (só para quem vai usar a chave do Gemini)
├── dopapo/
│   ├── pipeline.py           orquestra as etapas e a revisão do engenheiro
│   ├── ia.py                 interface ProvedorIA (Strategy): Gemini, assistentes instalados e a fábrica
│   ├── prompts.py            instruções enviadas à IA (analista e designer)
│   ├── verificacao.py        verificações sem IA: origem, regras, cobertura, modo ?rastrear
│   ├── paginas.py            monta a página do cliente e o painel do engenheiro
│   ├── agenthost.py          publicação no agenthost.page
│   ├── config.py             caminhos e leitura do .env
│   └── modelos/              HTML da tela inicial, do painel do engenheiro e da página do cliente
├── exemplos/pet-shop.txt     reunião fictícia usada na demonstração
├── tests/test_ferramenta.py  testes automatizados com dublê de IA
├── exemplo/                  saída de uma execução real, para consulta sem chave
├── apresentacao/             vídeo de apresentação do trabalho (Do-Papo-a-Tela.mp4)
└── saida/                    criada a cada execução (não versionada)
    └── <projeto>/
        ├── especificacao.json    requisitos, verificação, opções, protótipos, publicação e histórico
        ├── engenheiro.html       painel em modo somente leitura
        ├── cliente/              o que é publicado: index.html + opcoes/a.html, b.html, c.html
        └── ia/                   1-analista.md e 2-designer-v1-opcao-A.md, B.md, C.md (um conjunto por versão)
```

Os arquivos `.env` (chave do Gemini) e `.agenthost.json` (token de publicação, criado no primeiro envio) são segredos e estão no `.gitignore`.

## Limitações e cuidados

- **Alucinação.** A IA pode inventar uma fala, um requisito ou uma prioridade. A verificação de origem **detecta** citações que não estão na conversa, mas **não elimina** o problema: uma citação verdadeira pode ter sido mal interpretada, e um requisito pode faltar sem que nada avise. Requisitos incluídos pelo engenheiro não têm origem conferida (aparecem como "incluído pelo engenheiro").
- **A cobertura depende da marcação feita pela IA.** O código confere se cada requisito planejado aparece em algum elemento com `data-rf`, mas não consegue garantir que aquele elemento implementa bem o requisito. A regra "a opção A só tem requisitos Must" é uma instrução à IA; o código confere apenas que todas as opções incluem todos os Must.
- **Qualidade variável dos protótipos.** O visual e a navegação mudam a cada geração e podem sair incompletos (o código avisa quando o HTML parece cortado). Os protótipos são **descartáveis**: servem para validar requisitos, os formulários não enviam nada e o HTML **não é código de produção**.
- **Privacidade e LGPD.** A conversa é enviada à empresa da IA usada: Google (Gemini), Anthropic (Claude Code) ou OpenAI (Codex). No plano gratuito da API do Gemini, o Google pode usar os dados enviados para melhorar seus produtos; nos planos de consumidor dos assistentes, o uso para treino depende do plano e da configuração da conta. **Anonimize** a conversa (nomes, telefones, endereços, dados de clientes) antes de analisar, e não coloque dados pessoais reais nos protótipos publicados.
- **Link do cliente.** O agenthost.page publica com link privado: a página não é indexada por buscadores, mas qualquer pessoa com o link (que inclui uma chave `?k=`) consegue abrir. No plano gratuito, a página é **apagada depois de 15 dias sem visita**. A cópia publicada sai sem os atributos `data-rf` e sem o modo `?rastrear`: o cliente não vê nem os IDs dos requisitos. Eles continuam na cópia local do engenheiro.
- **Opinião do cliente.** Não há servidor para recebê-la: as respostas ficam no navegador do cliente até ele enviá-las por WhatsApp, por e-mail ou copiando o texto. O engenheiro lê e ajusta os requisitos no painel.
- **Versões.** Uma nova versão substitui os arquivos HTML dos protótipos; os registros das chamadas à IA ficam guardados por versão (`ia/2-designer-v2-...`). Se a IA precisar repetir a etapa 1 por JSON inválido, só a última tentativa fica registrada. Sem o arquivo `.agenthost.json`, não é possível atualizar o mesmo link.
- **Dependência de fornecedor e limites de uso.** A chave grátis do Gemini tem limite de requisições, e o nome padrão do modelo (`gemini-flash-latest`) aponta para versões que mudam com o tempo, então o resultado pode variar. Com um assistente instalado, vale o limite de uso do plano da pessoa, e cada chamada demora mais, porque o assistente é aberto a cada vez. Se a variável `ANTHROPIC_API_KEY` estiver definida no computador, o Claude Code usa essa chave (cobrada por uso) em vez do login.
- **Assistentes testados.** O Claude Code foi testado de ponta a ponta. O Codex e o Gemini CLI foram implementados conforme a documentação oficial, mas não foram testados de verdade; o Gemini CLI pode exigir plano pago ou chave.
- **Uso local.** A interface roda só no próprio computador (127.0.0.1), para um usuário, sem login.

## Recursos planejados (ainda não implementados)

- Transcrever automaticamente o áudio da reunião (hoje a entrada é texto).
- A IA sugerir ajustes nos requisitos a partir da opinião do cliente, sempre com aprovação do engenheiro.
- Receber a opinião do cliente direto na ferramenta, sem depender de WhatsApp ou e-mail.
- Exportar os requisitos aprovados para Trello ou Jira.
- Comparar versões da especificação e dos protótipos.
- Um modelo local para conversas sigilosas, que não saia do computador (a interface `ProvedorIA` já permite).
