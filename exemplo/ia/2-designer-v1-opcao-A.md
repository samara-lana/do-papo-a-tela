# Chamada à IA: 2-designer-v1-opcao-A

- Provedor: Claude Code
- Modelo: claude-opus-5-5
- Quando: 2026-12-06T20:06:01
- Duração: 194.6 s
- Motivo de parada: STOP
- Tokens: {"input_tokens": 2, "cache_creation_input_tokens": 389, "cache_read_input_tokens": 4154, "output_tokens": 23709, "output_tokens_details": {"thinking_tokens": 4033}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 389, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 23709, "cache_read_input_tokens": 4154, "cache_creation_input_tokens": 389, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 389}, "type": "message"}], "speed": "standard", "fallback_credit": null}

## Instrução de sistema

```text
Você é um designer de produto que cria protótipos navegáveis de média fidelidade, usados para validar requisitos com clientes que não são da área de tecnologia.

Gere UM arquivo HTML completo e autocontido para a opção de protótipo descrita pelo usuário.

Regras obrigatórias:

1. Tudo em um único arquivo: CSS dentro de <style> e JavaScript dentro de <script>. É PROIBIDO carregar recursos externos (fontes, CDNs, imagens, bibliotecas). Para ícones e imagens use emoji, SVG inline ou CSS.
2. Pensado para celular (cerca de 390 px de largura), sem quebrar em telas maiores. Ocupe a tela inteira e não desenhe moldura de celular, porque quem exibe o protótipo já coloca a moldura.
3. Mostre as telas pedidas e permita navegar entre elas com JavaScript (menu, abas ou botões). Os botões principais devem ter um efeito visível: trocar de tela, mostrar uma confirmação, abrir uma janela, atualizar uma lista.
4. Use dados fictícios realistas e coerentes com o negócio do cliente (nomes, preços e horários do Brasil). Nada de "Lorem ipsum".
5. RASTREABILIDADE: todo elemento que implementa um requisito recebe o atributo data-rf com o ID do requisito, por exemplo data-rf="RF03". Se o elemento implementar mais de um, separe os IDs por espaço: data-rf="RF03 RF07". Cada requisito listado deve aparecer em pelo menos um elemento. Não mostre os IDs na tela: eles ficam só no atributo.
6. Siga as decisões de interpretação e a identidade visual da opção.
7. Escreva todas as telas diretamente no HTML (as que não estão visíveis ficam escondidas com CSS) em vez de criá-las com innerHTML, para que os atributos data-rf estejam no documento. Formulários não enviam nada a servidor: intercepte o envio com JavaScript e mostre um retorno na tela.
8. Textos em português do Brasil, na linguagem do cliente final. Nunca escreva "requisito", "protótipo" ou "RF" na interface.
9. Responda APENAS com o HTML, começando em <!DOCTYPE html> e terminando em </html>, sem markdown e sem explicações.
```

## Mensagem enviada

```text
Crie o protótipo HTML desta opção:

{
  "projeto": {
    "nome": "Agenda Banho de Cheiro",
    "cliente": "Carla, dona do Pet Shop Banho de Cheiro (com participação do Juninho, tosador)",
    "resumo": "Hoje os agendamentos de banho e tosa são feitos pelo WhatsApp, o que gera horários marcados em duplicidade, perguntas constantes dos donos e falhas de comunicação sobre alergias dos animais. O sistema deve permitir que o próprio cliente agende pelo celular, vendo os horários livres conforme o porte do animal, e dar à equipe uma agenda do dia com as observações importantes, além de controlar pacotes e enviar lembretes."
  },
  "opcao": {
    "id": "A",
    "nome": "Essencial",
    "conceito": "Página web única e responsiva em formato de formulário curto: escolher serviço e porte, ver horários livres em lista, informar dados do animal e confirmar. Equipe acessa uma lista simples da agenda do dia com alerta de alergia em destaque. Sem acompanhamento, lembretes ou pacotes.",
    "estilo_visual": "Limpo e direto: fundo branco (#FFFFFF), azul-piscina (#1BA6A6) nos botões e cinza-escuro (#2E3A3F) nos textos; fonte sem serifa simples (tipo Inter), tamanho grande e muito espaço em branco.",
    "telas": [
      "Agendar: serviço, porte e horários livres",
      "Dados do animal e confirmação",
      "Agenda do dia da equipe com alerta de alergia"
    ]
  },
  "requisitos_que_devem_aparecer": [
    {
      "id": "RF01",
      "descricao": "O sistema deve permitir que o cliente agende sozinho um serviço de banho ou de tosa escolhendo entre os horários livres exibidos.",
      "prioridade": "Must"
    },
    {
      "id": "RF02",
      "descricao": "O sistema deve impedir que um mesmo horário seja agendado por mais de um cliente quando não houver capacidade para atendê-los.",
      "prioridade": "Must"
    },
    {
      "id": "RF03",
      "descricao": "O sistema deve calcular a duração reservada na agenda de acordo com o serviço escolhido e o porte do animal.",
      "prioridade": "Must"
    },
    {
      "id": "RF04",
      "descricao": "O sistema deve exibir o preço do serviço conforme o porte do animal (pequeno, médio ou grande) antes da confirmação do agendamento.",
      "prioridade": "Must"
    },
    {
      "id": "RF05",
      "descricao": "O sistema deve permitir cadastrar o animal com nome, raça, porte, idade e alergias.",
      "prioridade": "Must"
    },
    {
      "id": "RF06",
      "descricao": "O sistema deve exibir um alerta destacado de alergia ao profissional antes do início do atendimento de um animal que tenha alergia cadastrada.",
      "prioridade": "Must"
    },
    {
      "id": "RF11",
      "descricao": "O sistema deve confirmar o agendamento sem exigir pagamento antecipado, registrando o pagamento na retirada do animal.",
      "prioridade": "Must"
    },
    {
      "id": "RF15",
      "descricao": "O sistema deve exibir à equipe a agenda do dia com cliente, animal, horário, tipo de serviço e observações de cada atendimento.",
      "prioridade": "Must"
    },
    {
      "id": "RNF01",
      "descricao": "O sistema deve funcionar no navegador do celular sem exigir instalação de aplicativo.",
      "prioridade": "Must"
    },
    {
      "id": "RNF02",
      "descricao": "O sistema deve permitir concluir um agendamento em no máximo 4 etapas, com textos e botões legíveis para usuários idosos (fonte mínima de 16px).",
      "prioridade": "Must"
    }
  ],
  "decisoes_de_interpretacao": [
    {
      "ponto_ambiguo": "Eu queria que o cliente acompanhe o banho, sabe? Que ele fique tranquilo.",
      "problema": "A própria cliente respondeu \"não sei, alguma coisa assim\" quando perguntada sobre a forma de acompanhamento. Não está definido se é status por etapas, aviso de pronto ou fotos.",
      "interpretacao_adotada": "Não incluído nesta opção (acompanhamento fica para depois)"
    },
    {
      "ponto_ambiguo": "Mas não dá pra ficar mandando foto de todo mundo, né.",
      "problema": "Ela gosta de mandar foto no final, mas diz que não consegue fazer isso para todos. Não está claro se a foto é opcional, para alguns clientes ou se deveria ser automatizada.",
      "interpretacao_adotada": "Sem foto no sistema por enquanto"
    },
    {
      "ponto_ambiguo": "Se cancelar em cima da hora eu perco o horário.",
      "problema": "A regra de duas horas foi dita para remarcação. Não está definido se o cliente pode cancelar pelo sistema, com qual antecedência e se há alguma consequência.",
      "interpretacao_adotada": "Cliente não cancela pelo sistema; cancelamento sempre pela loja"
    },
    {
      "ponto_ambiguo": "Mas tem gente que marca e não aparece.",
      "problema": "Juninho levantou o problema das faltas, mas a Carla descartou o pagamento antecipado \"pelo menos no começo\". Não está definido se o sistema deve fazer algo contra faltas.",
      "interpretacao_adotada": "Nada além do que já existe hoje"
    },
    {
      "ponto_ambiguo": "Lembrar um dia antes, porque muita gente esquece.",
      "problema": "Não foi definido por qual canal o lembrete chega ao cliente, o que influencia custo e complexidade.",
      "interpretacao_adotada": "Não incluído nesta opção (sem lembretes)"
    },
    {
      "ponto_ambiguo": "Tenho o pacote mensal: quatro banhos por cento e sessenta reais.",
      "problema": "O preço avulso varia pelo porte, mas o pacote tem preço único. Também não está claro se os banhos não usados expiram no fim do mês e se a tosa entra no pacote.",
      "interpretacao_adotada": "Não incluído nesta opção (pacote continua no caderno)"
    },
    {
      "ponto_ambiguo": "um banho de shih-tzu leva quarenta minutos e o de um golden leva quase duas horas",
      "problema": "Só foram informados os tempos de banho para porte pequeno e grande. Faltam os tempos do porte médio, da tosa e da combinação banho e tosa, além de quantos animais podem ser atendidos ao mesmo tempo.",
      "interpretacao_adotada": "Tempos fixos por serviço e porte, um animal por vez"
    }
  ]
}

Lembre: todo requisito acima precisa aparecer em algum elemento com o atributo data-rf.
```

## Resposta recebida

```text
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#1BA6A6">
<title>Banho de Cheiro · Agendamento</title>
<style>
  :root{
    --azul:#1BA6A6;
    --azul-escuro:#148585;
    --azul-claro:#E6F6F6;
    --texto:#2E3A3F;
    --cinza:#6B777C;
    --borda:#DCE3E5;
    --fundo-suave:#F6F8F9;
    --vermelho:#C62828;
    --vermelho-claro:#FDECEC;
    --verde:#2E7D32;
    --verde-claro:#E8F5E9;
    --amarelo-claro:#FFF7E0;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html,body{height:100%}
  body{
    font-family:"Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    font-size:18px;line-height:1.5;color:var(--texto);background:#FFFFFF;
    -webkit-font-smoothing:antialiased;
  }
  .app{max-width:520px;margin:0 auto;min-height:100%;display:flex;flex-direction:column;background:#fff}
  header.topo{
    position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid var(--borda);
    padding:14px 20px 12px;
  }
  .marca{display:flex;align-items:center;gap:10px;margin-bottom:12px}
  .marca .logo{width:40px;height:40px;border-radius:12px;background:var(--azul);display:flex;align-items:center;justify-content:center;font-size:22px}
  .marca strong{font-size:20px;display:block;line-height:1.2}
  .marca span{font-size:16px;color:var(--cinza)}
  .alternar{display:flex;background:var(--fundo-suave);border-radius:14px;padding:4px;gap:4px}
  .alternar button{
    flex:1;border:0;background:transparent;font:inherit;font-size:16px;font-weight:600;color:var(--cinza);
    padding:10px 8px;border-radius:10px;cursor:pointer;min-height:44px
  }
  .alternar button.ativo{background:#fff;color:var(--azul-escuro);box-shadow:0 1px 4px rgba(0,0,0,.08)}
  main{flex:1;padding:24px 20px 40px}
  .tela{display:none}
  .tela.ativa{display:block;animation:surgir .25s ease}
  @keyframes surgir{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}

  .etapa{font-size:16px;font-weight:600;color:var(--azul-escuro);margin-bottom:6px;display:flex;align-items:center;gap:10px}
  .barra{flex:1;height:6px;background:var(--borda);border-radius:6px;overflow:hidden}
  .barra i{display:block;height:100%;background:var(--azul);border-radius:6px}
  h1{font-size:26px;line-height:1.25;margin:8px 0 8px}
  h2{font-size:20px;margin:32px 0 12px}
  p.sub{color:var(--cinza);font-size:17px}

  .opcoes{display:grid;gap:10px}
  .opcoes.tres{grid-template-columns:repeat(3,1fr)}
  .opcao{
    border:2px solid var(--borda);background:#fff;border-radius:16px;padding:14px 16px;
    font:inherit;color:var(--texto);text-align:left;cursor:pointer;display:flex;align-items:center;gap:14px;min-height:64px;
    transition:border-color .15s, background .15s
  }
  .opcao .ic{font-size:28px}
  .opcao b{display:block;font-size:18px}
  .opcao small{display:block;font-size:16px;color:var(--cinza)}
  .opcao.sel{border-color:var(--azul);background:var(--azul-claro)}
  .opcoes.tres .opcao{flex-direction:column;text-align:center;gap:4px;padding:12px 6px}
  .opcoes.tres .opcao small{font-size:16px}

  .resumo-preco{
    margin-top:20px;border-radius:16px;background:var(--azul-claro);padding:16px 18px;
    display:flex;justify-content:space-between;gap:12px;align-items:center
  }
  .resumo-preco .rot{font-size:16px;color:var(--cinza)}
  .resumo-preco .val{font-size:24px;font-weight:700;color:var(--azul-escuro)}
  .resumo-preco .dur{font-size:18px;font-weight:600}

  .dias{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}
  .dias::-webkit-scrollbar{display:none}
  .dia{
    flex:0 0 auto;min-width:72px;border:2px solid var(--borda);background:#fff;border-radius:14px;padding:8px 10px;
    font:inherit;color:var(--texto);cursor:pointer;text-align:center
  }
  .dia small{display:block;font-size:16px;color:var(--cinza)}
  .dia b{display:block;font-size:18px}
  .dia.sel{border-color:var(--azul);background:var(--azul)}
  .dia.sel small,.dia.sel b{color:#fff}

  .horarios{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .hora{
    border:2px solid var(--borda);background:#fff;border-radius:14px;padding:12px 10px;font:inherit;color:var(--texto);
    cursor:pointer;text-align:center;min-height:64px
  }
  .hora b{display:block;font-size:20px}
  .hora small{display:block;font-size:16px;color:var(--cinza)}
  .hora.sel{border-color:var(--azul);background:var(--azul);color:#fff}
  .hora.sel small{color:#fff}
  .hora:disabled{background:var(--fundo-suave);color:#A3ADB1;cursor:not-allowed;border-style:dashed}
  .hora:disabled small{color:#A3ADB1}
  .aviso-legenda{font-size:16px;color:var(--cinza);margin:-4px 0 12px}
  .vazio{padding:18px;border-radius:14px;background:var(--fundo-suave);text-align:center;color:var(--cinza);font-size:17px}

  .rodape-fixo{position:sticky;bottom:0;background:linear-gradient(to top,#fff 75%,rgba(255,255,255,0));padding:20px 0 8px;margin-top:20px}
  .btn{
    display:block;width:100%;border:0;border-radius:16px;background:var(--azul);color:#fff;font:inherit;font-size:19px;font-weight:700;
    padding:16px 20px;min-height:58px;cursor:pointer;transition:background .15s
  }
  .btn:hover{background:var(--azul-escuro)}
  .btn:disabled{background:#B8C4C7;cursor:not-allowed}
  .btn.sec{background:#fff;color:var(--azul-escuro);border:2px solid var(--azul)}
  .btn.perigo{background:var(--vermelho)}
  .btn + .btn{margin-top:10px}
  .link{background:none;border:0;color:var(--azul-escuro);font:inherit;font-size:17px;font-weight:600;text-decoration:underline;cursor:pointer;padding:6px 0}

  .campo{margin-bottom:18px}
  .campo label,.campo .rotulo{display:block;font-weight:600;font-size:17px;margin-bottom:6px}
  .campo .dica{font-size:16px;color:var(--cinza);font-weight:400}
  input[type=text],input[type=tel],textarea{
    width:100%;font:inherit;font-size:18px;color:var(--texto);border:2px solid var(--borda);border-radius:14px;
    padding:13px 14px;background:#fff;min-height:54px
  }
  textarea{min-height:90px;resize:vertical}
  input:focus,textarea:focus{outline:none;border-color:var(--azul)}
  .campo.erro input,.campo.erro textarea{border-color:var(--vermelho)}
  .msg-erro{display:none;color:var(--vermelho);font-size:16px;margin-top:4px}
  .campo.erro .msg-erro{display:block}
  .fixo{
    display:flex;justify-content:space-between;align-items:center;border:2px solid var(--borda);border-radius:14px;padding:12px 14px;background:var(--fundo-suave)
  }
  .simnao{display:flex;gap:10px}
  .simnao .opcao{flex:1;justify-content:center;min-height:54px;padding:10px}
  #caixaAlergia{display:none;margin-top:12px}
  #caixaAlergia.mostra{display:block}

  .cartao-resumo{border:2px solid var(--borda);border-radius:18px;padding:18px;margin-top:8px}
  .linha{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px solid var(--borda);font-size:17px}
  .linha:last-child{border-bottom:0}
  .linha span{color:var(--cinza)}
  .linha b{text-align:right}
  .linha.total b{font-size:22px;color:var(--azul-escuro)}
  .pagamento{
    margin-top:14px;display:flex;gap:12px;align-items:flex-start;background:var(--verde-claro);color:#1B5E20;border-radius:14px;padding:14px 16px;font-size:17px
  }
  .pagamento .ic{font-size:24px;line-height:1}
  .info-loja{margin-top:14px;font-size:16px;color:var(--cinza);background:var(--fundo-suave);border-radius:14px;padding:14px 16px}

  .sucesso{text-align:center;padding-top:10px}
  .sucesso .check{
    width:88px;height:88px;border-radius:50%;background:var(--azul-claro);display:flex;align-items:center;justify-content:center;margin:0 auto 16px
  }
  .sucesso h1{margin-bottom:6px}
  .sucesso .cartao-resumo{text-align:left;margin:22px 0}

  /* Equipe */
  .cab-equipe{display:flex;justify-content:space-between;align-items:flex-end;gap:10px;margin-bottom:14px}
  .contagem{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 18px}
  .selo{font-size:16px;font-weight:600;padding:6px 12px;border-radius:999px;background:var(--fundo-suave)}
  .selo.vermelho{background:var(--vermelho-claro);color:var(--vermelho)}
  .lista{display:grid;gap:14px}
  .atend{border:2px solid var(--borda);border-radius:18px;overflow:hidden;background:#fff}
  .atend.tem-alergia{border-color:var(--vermelho)}
  .faixa-alergia{
    background:var(--vermelho);color:#fff;padding:10px 16px;font-weight:700;font-size:17px;display:flex;gap:10px;align-items:flex-start
  }
  .faixa-alergia span{font-size:20px;line-height:1.2}
  .atend .corpo{padding:14px 16px}
  .atend .hora-atend{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:6px}
  .atend .hora-atend b{font-size:22px}
  .estado{font-size:16px;font-weight:600;padding:4px 10px;border-radius:999px;background:var(--fundo-suave);color:var(--cinza);white-space:nowrap}
  .estado.andamento{background:var(--amarelo-claro);color:#8A6100}
  .estado.pago{background:var(--verde-claro);color:var(--verde)}
  .atend .servico{font-size:17px;font-weight:600;color:var(--azul-escuro)}
  .atend .pet{font-size:20px;font-weight:700;margin-top:6px}
  .atend .det{font-size:16px;color:var(--cinza)}
  .atend .obs{margin-top:10px;background:var(--fundo-suave);border-radius:12px;padding:10px 12px;font-size:16px}
  .atend .acoes{margin-top:12px}
  .atend .acoes .btn{font-size:17px;min-height:50px;padding:12px}
  .atend .pago-info{margin-top:12px;font-size:16px;color:var(--verde);font-weight:600}
  .atend.novo{animation:destacar 2s ease}
  @keyframes destacar{0%{box-shadow:0 0 0 4px rgba(27,166,166,.5)}100%{box-shadow:0 0 0 0 rgba(27,166,166,0)}}

  /* Janelas */
  .fundo-modal{position:fixed;inset:0;background:rgba(46,58,63,.55);display:none;align-items:flex-end;justify-content:center;z-index:50;padding:0}
  .fundo-modal.aberto{display:flex}
  .modal{background:#fff;width:100%;max-width:520px;border-radius:24px 24px 0 0;padding:24px 20px 28px;animation:subir .25s ease;max-height:90vh;overflow:auto}
  @keyframes subir{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}
  .modal h2{margin-top:0}
  .alerta-grande{
    background:var(--vermelho-claro);border:3px solid var(--vermelho);border-radius:18px;padding:18px;text-align:center;margin-bottom:18px
  }
  .alerta-grande .ic{font-size:48px;line-height:1}
  .alerta-grande h2{color:var(--vermelho);margin:8px 0 4px;font-size:24px}
  .alerta-grande .qual{font-size:20px;font-weight:700;color:var(--texto);margin-top:8px}
  .formas{display:grid;gap:10px;margin:14px 0 18px}

  .toast{
    position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(30px);opacity:0;background:var(--texto);color:#fff;
    padding:14px 20px;border-radius:14px;font-size:17px;z-index:60;transition:all .25s;max-width:90%;text-align:center;pointer-events:none
  }
  .toast.mostra{opacity:1;transform:translateX(-50%) translateY(0)}
  .erro-geral{display:none;background:var(--vermelho-claro);color:var(--vermelho);border-radius:14px;padding:14px 16px;font-size:17px;margin-top:14px}
  .erro-geral.mostra{display:block}
</style>
</head>
<body>
<div class="app" data-rf="RNF01">

  <header class="topo">
    <div class="marca">
      <div class="logo" aria-hidden="true">🐾</div>
      <div>
        <strong>Banho de Cheiro</strong>
        <span>Banho e tosa · Rua das Hortênsias, 214</span>
      </div>
    </div>
    <nav class="alternar" aria-label="Escolher área">
      <button type="button" id="abaCliente" class="ativo" onclick="mostrarArea('cliente')">🐶 Quero agendar</button>
      <button type="button" id="abaEquipe" onclick="mostrarArea('equipe')">✂️ Equipe</button>
    </nav>
  </header>

  <main>

    <!-- ETAPA 1: SERVIÇO, PORTE E HORÁRIO -->
    <section class="tela ativa" id="telaAgendar" data-rf="RF01">
      <div class="etapa" data-rf="RNF02">Etapa 1 de 2 <div class="barra"><i style="width:50%"></i></div></div>
      <h1>Escolha o serviço e o horário</h1>
      <p class="sub">É rapidinho. Você não precisa pagar nada agora.</p>

      <h2>1. Qual serviço?</h2>
      <div class="opcoes" id="listaServicos" data-rf="RF01">
        <button type="button" class="opcao sel" data-serv="banho" onclick="escolherServico('banho')">
          <span class="ic" aria-hidden="true">🛁</span><span><b>Banho</b><small>Banho, secagem e perfume</small></span>
        </button>
        <button type="button" class="opcao" data-serv="tosa" onclick="escolherServico('tosa')">
          <span class="ic" aria-hidden="true">✂️</span><span><b>Tosa</b><small>Tosa higiênica ou na tesoura</small></span>
        </button>
        <button type="button" class="opcao" data-serv="combo" onclick="escolherServico('combo')">
          <span class="ic" aria-hidden="true">✨</span><span><b>Banho e tosa</b><small>O cuidado completo</small></span>
        </button>
      </div>

      <h2>2. Qual o tamanho do seu pet?</h2>
      <div class="opcoes tres" id="listaPortes" data-rf="RF04 RF03">
        <button type="button" class="opcao sel" data-porte="p" onclick="escolherPorte('p')">
          <span class="ic" aria-hidden="true">🐕</span><b>Pequeno</b><small>até 10 kg</small>
        </button>
        <button type="button" class="opcao" data-porte="m" onclick="escolherPorte('m')">
          <span class="ic" aria-hidden="true">🐕‍🦺</span><b>Médio</b><small>10 a 25 kg</small>
        </button>
        <button type="button" class="opcao" data-porte="g" onclick="escolherPorte('g')">
          <span class="ic" aria-hidden="true">🦮</span><b>Grande</b><small>mais de 25 kg</small>
        </button>
      </div>

      <div class="resumo-preco">
        <div data-rf="RF04">
          <div class="rot">Preço</div>
          <div class="val" id="precoAtual">R$ 50,00</div>
        </div>
        <div style="text-align:right" data-rf="RF03">
          <div class="rot">Tempo do atendimento</div>
          <div class="dur" id="duracaoAtual">40 min</div>
        </div>
      </div>

      <h2>3. Qual dia?</h2>
      <div class="dias" id="listaDias" data-rf="RF01"></div>

      <h2>4. Qual horário?</h2>
      <p class="aviso-legenda" data-rf="RF02 RF03">Mostramos só os horários em que cabe o tempo do serviço escolhido. Atendemos um pet por vez, então horários já reservados aparecem como “Ocupado”.</p>
      <div class="horarios" id="listaHorarios" data-rf="RF01 RF02 RF03"></div>

      <div class="rodape-fixo">
        <button type="button" class="btn" id="btnContinuar" disabled onclick="irParaDados()" data-rf="RF01 RNF02">Escolha um horário</button>
      </div>
    </section>

    <!-- ETAPA 2: DADOS DO ANIMAL E CONFIRMAÇÃO -->
    <section class="tela" id="telaDados" data-rf="RF05 RF11">
      <button type="button" class="link" onclick="voltarParaAgendar()">← Voltar e mudar horário</button>
      <div class="etapa" data-rf="RNF02">Etapa 2 de 2 <div class="barra"><i style="width:100%"></i></div></div>
      <h1>Conte sobre o seu pet</h1>
      <p class="sub">Assim a equipe já sabe como cuidar dele.</p>

      <form id="formDados" novalidate>
        <h2>Seus dados</h2>
        <div class="campo" id="cTutor">
          <label for="tutor">Seu nome</label>
          <input type="text" id="tutor" autocomplete="name" placeholder="Ex.: Maria das Graças">
          <div class="msg-erro">Escreva o seu nome.</div>
        </div>
        <div class="campo" id="cTel">
          <label for="tel">Seu WhatsApp</label>
          <input type="tel" id="tel" inputmode="tel" autocomplete="tel" placeholder="(71) 99999-9999">
          <div class="msg-erro">Escreva o número com DDD.</div>
        </div>

        <h2>Dados do pet</h2>
        <div data-rf="RF05">
          <div class="campo" id="cPet">
            <label for="pet">Nome do pet</label>
            <input type="text" id="pet" placeholder="Ex.: Pipoca">
            <div class="msg-erro">Escreva o nome do pet.</div>
          </div>
          <div class="campo" id="cRaca">
            <label for="raca">Raça <span class="dica">(se não souber, escreva “sem raça definida”)</span></label>
            <input type="text" id="raca" placeholder="Ex.: Shih-tzu">
            <div class="msg-erro">Escreva a raça.</div>
          </div>
          <div class="campo">
            <span class="rotulo">Tamanho</span>
            <div class="fixo">
              <b id="porteFixo">Pequeno (até 10 kg)</b>
              <button type="button" class="link" onclick="voltarParaAgendar()">Mudar</button>
            </div>
          </div>
          <div class="campo" id="cIdade">
            <label for="idade">Idade</label>
            <input type="text" id="idade" placeholder="Ex.: 3 anos ou 8 meses">
            <div class="msg-erro">Escreva a idade aproximada.</div>
          </div>
          <div class="campo" id="cAlergia">
            <span class="rotulo">Seu pet tem alguma alergia?</span>
            <div class="simnao">
              <button type="button" class="opcao sel" id="alergiaNao" onclick="definirAlergia(false)"><b>Não</b></button>
              <button type="button" class="opcao" id="alergiaSim" onclick="definirAlergia(true)"><b>Sim</b></button>
            </div>
            <div id="caixaAlergia">
              <label for="alergia" style="margin-top:8px">A quê? <span class="dica">(shampoo, perfume, remédio…)</span></label>
              <textarea id="alergia" placeholder="Ex.: Shampoo com perfume, fica com a pele vermelha"></textarea>
              <div class="msg-erro">Conte qual é a alergia para a equipe se preparar.</div>
            </div>
          </div>
          <div class="campo">
            <label for="obs">Algum recado para a equipe? <span class="dica">(opcional)</span></label>
            <textarea id="obs" placeholder="Ex.: Tem medo de secador, gosta de laço azul"></textarea>
          </div>
        </div>

        <h2>Confira o seu agendamento</h2>
        <div class="cartao-resumo">
          <div class="linha"><span>Serviço</span><b id="rServico">Banho</b></div>
          <div class="linha"><span>Tamanho</span><b id="rPorte">Pequeno</b></div>
          <div class="linha"><span>Dia</span><b id="rDia">Segunda, 07/12</b></div>
          <div class="linha" data-rf="RF03"><span>Horário</span><b id="rHora">13:00 às 13:40</b></div>
          <div class="linha total" data-rf="RF04"><span>Valor</span><b id="rPreco">R$ 50,00</b></div>
        </div>
        <div class="pagamento" data-rf="RF11">
          <span class="ic" aria-hidden="true">💵</span>
          <div><b>Você paga só quando buscar o pet.</b><br>Aceitamos Pix, dinheiro e cartão. Não precisa pagar nada agora.</div>
        </div>

        <div class="erro-geral" id="erroConflito" data-rf="RF02">
          Poxa, esse horário acabou de ser reservado por outra pessoa. Volte e escolha outro, por favor.
        </div>

        <div class="rodape-fixo">
          <button type="submit" class="btn" data-rf="RF01 RF11 RNF02">Confirmar agendamento</button>
        </div>
      </form>
    </section>

    <!-- CONFIRMADO -->
    <section class="tela" id="telaConfirmado" data-rf="RF11">
      <div class="sucesso">
        <div class="check">
          <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#1BA6A6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"></polyline></svg>
        </div>
        <h1>Agendado! 🎉</h1>
        <p class="sub" id="cMsg">Esperamos o Pipoca na segunda, 07/12, às 13:00.</p>
      </div>
      <div class="cartao-resumo">
        <div class="linha"><span>Serviço</span><b id="cServico">Banho</b></div>
        <div class="linha"><span>Pet</span><b id="cPet">Pipoca</b></div>
        <div class="linha"><span>Dia</span><b id="cDia">Segunda, 07/12</b></div>
        <div class="linha" data-rf="RF03"><span>Horário</span><b id="cHora">13:00 às 13:40</b></div>
        <div class="linha total" data-rf="RF04 RF11"><span>Pagar na retirada</span><b id="cPreco">R$ 50,00</b></div>
      </div>
      <div class="info-loja">
        📞 Precisa cancelar ou mudar o horário? Fale com a loja pelo telefone ou WhatsApp <b>(71) 3352-4180</b>.
      </div>
      <div class="rodape-fixo">
        <button type="button" class="btn" onclick="novoAgendamento()">Agendar outro pet</button>
      </div>
    </section>

    <!-- AGENDA DA EQUIPE -->
    <section class="tela" id="telaEquipe" data-rf="RF15 RF06">
      <div class="cab-equipe">
        <div>
          <p class="sub">Agenda do dia</p>
          <h1 id="tituloEquipe" style="margin:0">Segunda, 07/12</h1>
        </div>
      </div>
      <div class="dias" id="diasEquipe"></div>
      <div class="contagem" id="contagemEquipe" data-rf="RF15 RF06"></div>
      <div class="lista" id="listaEquipe" data-rf="RF15 RF06 RF11"></div>
    </section>

  </main>
</div>

<!-- JANELA: ALERTA DE ALERGIA ANTES DE COMEÇAR -->
<div class="fundo-modal" id="modalAlergia" role="dialog" aria-modal="true" data-rf="RF06">
  <div class="modal">
    <div class="alerta-grande">
      <div class="ic" aria-hidden="true">⚠️</div>
      <h2>Atenção: pet com alergia</h2>
      <div><b id="maPet">Mel</b> tem alergia a:</div>
      <div class="qual" id="maAlergia">Shampoo com perfume</div>
    </div>
    <p style="font-size:17px;margin-bottom:18px">Confira os produtos antes de começar o atendimento.</p>
    <button type="button" class="btn perigo" onclick="confirmarInicio()">Li o aviso, pode começar</button>
    <button type="button" class="btn sec" onclick="fecharModal('modalAlergia')">Voltar</button>
  </div>
</div>

<!-- JANELA: PAGAMENTO NA RETIRADA -->
<div class="fundo-modal" id="modalPagamento" role="dialog" aria-modal="true" data-rf="RF11">
  <div class="modal">
    <h2>Receber na retirada</h2>
    <p style="font-size:17px"><b id="mpPet">Thor</b> · <span id="mpServ">Banho</span></p>
    <p style="font-size:28px;font-weight:700;color:var(--azul-escuro);margin-top:6px" id="mpValor">R$ 90,00</p>
    <p class="sub" style="margin-top:12px">Como o cliente pagou?</p>
    <div class="formas">
      <button type="button" class="opcao" onclick="registrarPagamento('Pix')"><span class="ic" aria-hidden="true">📱</span><b>Pix</b></button>
      <button type="button" class="opcao" onclick="registrarPagamento('Dinheiro')"><span class="ic" aria-hidden="true">💵</span><b>Dinheiro</b></button>
      <button type="button" class="opcao" onclick="registrarPagamento('Cartão')"><span class="ic" aria-hidden="true">💳</span><b>Cartão</b></button>
    </div>
    <button type="button" class="btn sec" onclick="fecharModal('modalPagamento')">Cancelar</button>
  </div>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
  // Tabela de preços e tempos (fixos por serviço e porte)
  var SERVICOS = {
    banho: { nome: 'Banho',        p: {preco: 50, dur: 40},  m: {preco: 65,  dur: 60},  g: {preco: 90,  dur: 120} },
    tosa:  { nome: 'Tosa',         p: {preco: 60, dur: 60},  m: {preco: 75,  dur: 90},  g: {preco: 100, dur: 120} },
    combo: { nome: 'Banho e tosa', p: {preco: 95, dur: 90},  m: {preco: 120, dur: 120}, g: {preco: 170, dur: 180} }
  };
  var PORTES = { p: 'Pequeno', m: 'Médio', g: 'Grande' };
  var PORTES_DESC = { p: 'Pequeno (até 10 kg)', m: 'Médio (10 a 25 kg)', g: 'Grande (mais de 25 kg)' };

  var DIAS = [
    { k: '07/12', sem: 'Seg', nome: 'Segunda', abre: 480, fecha: 1080 },
    { k: '08/12', sem: 'Ter', nome: 'Terça',   abre: 480, fecha: 1080 },
    { k: '09/12', sem: 'Qua', nome: 'Quarta',  abre: 480, fecha: 1080 },
    { k: '10/12', sem: 'Qui', nome: 'Quinta',  abre: 480, fecha: 1080 },
    { k: '11/12', sem: 'Sex', nome: 'Sexta',   abre: 480, fecha: 1080 },
    { k: '12/12', sem: 'Sáb', nome: 'Sábado',  abre: 480, fecha: 840 }
  ];

  var AGENDA = {
    '07/12': [
      { ini: '08:00', serv: 'banho', porte: 'g', pet: 'Thor', raca: 'Golden retriever', idade: '4 anos', tutor: 'Marcos Vinícius Souza', tel: '(71) 98812-3340', alergia: '', obs: 'Solta muito pelo, caprichar na escovação.', status: 'pago', forma: 'Pix' },
      { ini: '10:00', serv: 'banho', porte: 'p', pet: 'Mel', raca: 'Shih-tzu', idade: '6 anos', tutor: 'Dona Lourdes Santana', tel: '(71) 99134-7702', alergia: 'Shampoo com perfume — usar só o hipoalergênico', obs: 'Colocar laço rosa no final.', status: 'andamento' },
      { ini: '11:00', serv: 'combo', porte: 'm', pet: 'Paçoca', raca: 'Sem raça definida', idade: '3 anos', tutor: 'Juliana Rocha', tel: '(71) 98705-1188', alergia: '', obs: 'Tosa bem baixinha, por causa do calor.', status: 'aguardando' },
      { ini: '14:00', serv: 'tosa', porte: 'p', pet: 'Bidu', raca: 'Poodle', idade: '9 anos', tutor: 'Seu Antônio Ferreira', tel: '(71) 99620-4415', alergia: 'Pomada com clorexidina', obs: 'Idoso e tem medo do secador. Ir com calma.', status: 'aguardando' },
      { ini: '16:00', serv: 'banho', porte: 'm', pet: 'Luna', raca: 'Border collie', idade: '2 anos', tutor: 'Fernanda Lima', tel: '(71) 98455-9021', alergia: '', obs: '', status: 'aguardando' }
    ],
    '08/12': [
      { ini: '09:00', serv: 'banho', porte: 'g', pet: 'Zeus', raca: 'Labrador', idade: '5 anos', tutor: 'Ricardo Almeida', tel: '(71) 99277-6534', alergia: '', obs: 'Buscar às 11h30.', status: 'aguardando' },
      { ini: '13:30', serv: 'combo', porte: 'p', pet: 'Nina', raca: 'Lhasa apso', idade: '7 anos', tutor: 'Patrícia Menezes', tel: '(71) 98190-2267', alergia: 'Perfume em spray', obs: 'Não usar perfume no final.', status: 'aguardando' }
    ],
    '09/12': [
      { ini: '08:00', serv: 'tosa', porte: 'g', pet: 'Bob', raca: 'Chow-chow', idade: '6 anos', tutor: 'Cláudio Barreto', tel: '(71) 99851-3009', alergia: '', obs: 'Morde quando mexe na pata traseira.', status: 'aguardando' },
      { ini: '15:00', serv: 'banho', porte: 'p', pet: 'Pituca', raca: 'Yorkshire', idade: '1 ano', tutor: 'Aline Cardoso', tel: '(71) 98322-4170', alergia: '', obs: 'Primeiro banho na loja.', status: 'aguardando' }
    ],
    '10/12': [
      { ini: '10:00', serv: 'banho', porte: 'm', pet: 'Café', raca: 'Beagle', idade: '4 anos', tutor: 'Rafael Nunes', tel: '(71) 99410-8823', alergia: 'Shampoo de aveia', obs: '', status: 'aguardando' }
    ],
    '11/12': [
      { ini: '08:00', serv: 'combo', porte: 'g', pet: 'Max', raca: 'Pastor alemão', idade: '8 anos', tutor: 'Sônia Ribeiro', tel: '(71) 98766-1452', alergia: '', obs: '', status: 'aguardando' },
      { ini: '11:00', serv: 'banho', porte: 'p', pet: 'Lulu', raca: 'Spitz alemão', idade: '3 anos', tutor: 'Beatriz Costa', tel: '(71) 99503-2296', alergia: '', obs: 'Laço vermelho.', status: 'aguardando' },
      { ini: '14:00', serv: 'combo', porte: 'm', pet: 'Pretinha', raca: 'Sem raça definida', idade: '10 anos', tutor: 'Seu José Carlos', tel: '(71) 98234-6610', alergia: 'Dipirona', obs: 'Usa coleira de tratamento, não tirar.', status: 'aguardando' }
    ],
    '12/12': [
      { ini: '08:00', serv: 'banho', porte: 'm', pet: 'Amora', raca: 'Cocker spaniel', idade: '5 anos', tutor: 'Camila Freitas', tel: '(71) 99188-7743', alergia: '', obs: '', status: 'aguardando' },
      { ini: '09:00', serv: 'banho', porte: 'g', pet: 'Rex', raca: 'Rottweiler', idade: '3 anos', tutor: 'André Matos', tel: '(71) 98640-5571', alergia: '', obs: 'Precisa de focinheira.', status: 'aguardando' },
      { ini: '11:30', serv: 'tosa', porte: 'p', pet: 'Fred', raca: 'Maltês', idade: '2 anos', tutor: 'Larissa Pires', tel: '(71) 99047-3384', alergia: '', obs: '', status: 'aguardando' }
    ]
  };

  var estado = { serv: 'banho', porte: 'p', dia: '07/12', hora: null, alergia: false };
  var diaEquipe = '07/12';
  var atendSelecionado = null;
  var ultimoNovo = null;

  // Utilidades
  function aMin(h) { var p = h.split(':'); return (+p[0]) * 60 + (+p[1]); }
  function aHora(m) { var h = Math.floor(m / 60), mm = m % 60; return (h < 10 ? '0' : '') + h + ':' + (mm < 10 ? '0' : '') + mm; }
  function reais(v) { return 'R$ ' + v.toFixed(2).replace('.', ','); }
  function durTexto(min) {
    var h = Math.floor(min / 60), m = min % 60;
    if (!h) return m + ' min';
    return h + 'h' + (m ? (m < 10 ? '0' : '') + m : '');
  }
  function esc(t) { var d = document.createElement('div'); d.textContent = t; return d.innerHTML; }
  function info() { return SERVICOS[estado.serv][estado.porte]; }
  function diaObj(k) { for (var i = 0; i < DIAS.length; i++) if (DIAS[i].k === k) return DIAS[i]; }
  function durDe(b) { return SERVICOS[b.serv][b.porte].dur; }

  function livre(dia, inicio, dur) {
    var lista = AGENDA[dia] || [];
    for (var i = 0; i < lista.length; i++) {
      var bi = aMin(lista[i].ini), bf = bi + durDe(lista[i]);
      if (inicio < bf && inicio + dur > bi) return false;
    }
    return true;
  }

  function toast(msg) {
    var t = document.getElementById('toast');
    t.textContent = msg; t.classList.add('mostra');
    clearTimeout(t._t); t._t = setTimeout(function () { t.classList.remove('mostra'); }, 2600);
  }

  // Navegação
  function mostrarTela(id) {
    document.querySelectorAll('.tela').forEach(function (s) { s.classList.remove('ativa'); });
    document.getElementById(id).classList.add('ativa');
    window.scrollTo(0, 0);
  }
  function mostrarArea(area) {
    document.getElementById('abaCliente').classList.toggle('ativo', area === 'cliente');
    document.getElementById('abaEquipe').classList.toggle('ativo', area === 'equipe');
    if (area === 'equipe') { renderEquipe(); mostrarTela('telaEquipe'); }
    else mostrarTela('telaAgendar');
  }

  // Etapa 1
  function escolherServico(s) {
    estado.serv = s;
    document.querySelectorAll('#listaServicos .opcao').forEach(function (b) { b.classList.toggle('sel', b.dataset.serv === s); });
    atualizarEtapa1();
  }
  function escolherPorte(p) {
    estado.porte = p;
    document.querySelectorAll('#listaPortes .opcao').forEach(function (b) { b.classList.toggle('sel', b.dataset.porte === p); });
    atualizarEtapa1();
  }
  function escolherDia(k) { estado.dia = k; renderDias(); atualizarEtapa1(); }
  function escolherHora(h) { estado.hora = h; renderHorarios(); atualizarBotao(); }

  function renderDias() {
    var c = document.getElementById('listaDias'); c.innerHTML = '';
    DIAS.forEach(function (d) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'dia' + (d.k === estado.dia ? ' sel' : '');
      b.setAttribute('data-rf', 'RF01');
      b.innerHTML = '<small>' + d.sem + '</small><b>' + d.k + '</b>';
      b.onclick = function () { escolherDia(d.k); };
      c.appendChild(b);
    });
  }

  function renderHorarios() {
    var c = document.getElementById('listaHorarios'); c.innerHTML = '';
    var d = diaObj(estado.dia), dur = info().dur, livres = 0;
    for (var m = d.abre; m + dur <= d.fecha; m += 30) {
      var ok = livre(estado.dia, m, dur);
      if (ok) livres++;
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'hora' + (estado.hora === aHora(m) ? ' sel' : '');
      b.setAttribute('data-rf', ok ? 'RF01 RF03' : 'RF02');
      b.disabled = !ok;
      b.innerHTML = '<b>' + aHora(m) + '</b><small>' + (ok ? 'até ' + aHora(m + dur) : 'Ocupado') + '</small>';
      (function (h) { b.onclick = function () { escolherHora(h); }; })(aHora(m));
      c.appendChild(b);
    }
    if (!livres) {
      c.innerHTML = '';
      var v = document.createElement('div');
      v.className = 'vazio'; v.style.gridColumn = '1 / -1';
      v.setAttribute('data-rf', 'RF02');
      v.textContent = 'Este dia já está cheio para esse serviço. Que tal escolher outro dia?';
      c.appendChild(v);
    }
  }

  function atualizarEtapa1() {
    var i = info();
    document.getElementById('precoAtual').textContent = reais(i.preco);
    document.getElementById('duracaoAtual').textContent = durTexto(i.dur);
    if (estado.hora) {
      var d = diaObj(estado.dia), m = aMin(estado.hora);
      if (m + i.dur > d.fecha || !livre(estado.dia, m, i.dur)) {
        estado.hora = null;
        toast('O horário escolhido não cabe mais. Escolha outro, por favor.');
      }
    }
    renderHorarios(); atualizarBotao();
  }

  function atualizarBotao() {
    var b = document.getElementById('btnContinuar');
    b.disabled = !estado.hora;
    b.textContent = estado.hora ? 'Continuar · ' + diaObj(estado.dia).sem + ' ' + estado.dia + ' às ' + estado.hora : 'Escolha um horário';
  }

  function irParaDados() {
    if (!estado.hora) return;
    var i = info(), d = diaObj(estado.dia), m = aMin(estado.hora);
    document.getElementById('porteFixo').textContent = PORTES_DESC[estado.porte];
    document.getElementById('rServico').textContent = SERVICOS[estado.serv].nome;
    document.getElementById('rPorte').textContent = PORTES[estado.porte];
    document.getElementById('rDia').textContent = d.nome + ', ' + d.k;
    document.getElementById('rHora').textContent = estado.hora + ' às ' + aHora(m + i.dur);
    document.getElementById('rPreco').textContent = reais(i.preco);
    document.getElementById('erroConflito').classList.remove('mostra');
    mostrarTela('telaDados');
  }
  function voltarParaAgendar() { mostrarTela('telaAgendar'); }

  // Etapa 2
  function definirAlergia(sim) {
    estado.alergia = sim;
    document.getElementById('alergiaSim').classList.toggle('sel', sim);
    document.getElementById('alergiaNao').classList.toggle('sel', !sim);
    document.getElementById('caixaAlergia').classList.toggle('mostra', sim);
    if (!sim) document.getElementById('cAlergia').classList.remove('erro');
  }

  document.getElementById('tel').addEventListener('input', function (e) {
    var v = e.target.value.replace(/\D/g, '').slice(0, 11);
    if (v.length > 6) v = '(' + v.slice(0, 2) + ') ' + v.slice(2, 7) + '-' + v.slice(7);
    else if (v.length > 2) v = '(' + v.slice(0, 2) + ') ' + v.slice(2);
    else if (v.length) v = '(' + v;
    e.target.value = v;
  });

  document.getElementById('formDados').addEventListener('submit', function (e) {
    e.preventDefault();
    var campos = [['cTutor', 'tutor'], ['cPet', 'pet'], ['cRaca', 'raca'], ['cIdade', 'idade']];
    var ok = true, primeiro = null;
    campos.forEach(function (c) {
      var vazio = !document.getElementById(c[1]).value.trim();
      document.getElementById(c[0]).classList.toggle('erro', vazio);
      if (vazio) { ok = false; primeiro = primeiro || c[1]; }
    });
    var tel = document.getElementById('tel').value.replace(/\D/g, '');
    var telRuim = tel.length < 10;
    document.getElementById('cTel').classList.toggle('erro', telRuim);
    if (telRuim) { ok = false; primeiro = primeiro || 'tel'; }
    var alergiaTxt = document.getElementById('alergia').value.trim();
    var alergiaRuim = estado.alergia && !alergiaTxt;
    document.getElementById('cAlergia').classList.toggle('erro', alergiaRuim);
    if (alergiaRuim) { ok = false; primeiro = primeiro || 'alergia'; }
    if (!ok) {
      document.getElementById(primeiro).focus();
      toast('Falta preencher alguns campos.');
      return;
    }

    // Confere de novo se o horário continua livre
    var i = info(), m = aMin(estado.hora);
    if (!livre(estado.dia, m, i.dur)) {
      document.getElementById('erroConflito').classList.add('mostra');
      estado.hora = null; atualizarEtapa1();
      return;
    }

    var novo = {
      ini: estado.hora, serv: estado.serv, porte: estado.porte,
      pet: document.getElementById('pet').value.trim(),
      raca: document.getElementById('raca').value.trim(),
      idade: document.getElementById('idade').value.trim(),
      tutor: document.getElementById('tutor').value.trim(),
      tel: document.getElementById('tel').value,
      alergia: estado.alergia ? alergiaTxt : '',
      obs: document.getElementById('obs').value.trim(),
      status: 'aguardando'
    };
    AGENDA[estado.dia].push(novo);
    ultimoNovo = novo;

    var d = diaObj(estado.dia);
    document.getElementById('cMsg').textContent = 'Esperamos ' + novo.pet + ' na ' + d.nome.toLowerCase() + ', ' + d.k + ', às ' + novo.ini + '.';
    document.getElementById('cServico').textContent = SERVICOS[novo.serv].nome + ' · ' + PORTES[novo.porte];
    document.getElementById('cPet').textContent = novo.pet;
    document.getElementById('cDia').textContent = d.nome + ', ' + d.k;
    document.getElementById('cHora').textContent = novo.ini + ' às ' + aHora(m + i.dur);
    document.getElementById('cPreco').textContent = reais(i.preco);
    diaEquipe = estado.dia;
    mostrarTela('telaConfirmado');
  });

  function novoAgendamento() {
    document.getElementById('formDados').reset();
    document.querySelectorAll('.campo.erro').forEach(function (c) { c.classList.remove('erro'); });
    definirAlergia(false);
    estado.hora = null;
    atualizarEtapa1();
    mostrarTela('telaAgendar');
  }

  // Equipe
  function renderEquipe() {
    var d = diaObj(diaEquipe);
    document.getElementById('tituloEquipe').textContent = d.nome + ', ' + d.k;

    var cd = document.getElementById('diasEquipe'); cd.innerHTML = '';
    DIAS.forEach(function (x) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'dia' + (x.k === diaEquipe ? ' sel' : '');
      b.setAttribute('data-rf', 'RF15');
      b.innerHTML = '<small>' + x.sem + '</small><b>' + x.k + '</b>';
      b.onclick = function () { diaEquipe = x.k; renderEquipe(); };
      cd.appendChild(b);
    });

    var lista = (AGENDA[diaEquipe] || []).slice().sort(function (a, b) { return aMin(a.ini) - aMin(b.ini); });
    var comAlergia = lista.filter(function (b) { return b.alergia; }).length;
    var cont = document.getElementById('contagemEquipe');
    cont.innerHTML = '<span class="selo" data-rf="RF15">🐾 ' + lista.length + ' atendimento' + (lista.length === 1 ? '' : 's') + '</span>' +
      (comAlergia ? '<span class="selo vermelho" data-rf="RF06">⚠️ ' + comAlergia + ' com alergia</span>' : '');

    var c = document.getElementById('listaEquipe'); c.innerHTML = '';
    if (!lista.length) {
      var v = document.createElement('div'); v.className = 'vazio'; v.textContent = 'Nenhum atendimento marcado neste dia.';
      c.appendChild(v); return;
    }
    lista.forEach(function (b) {
      var s = SERVICOS[b.serv][b.porte];
      var fim = aHora(aMin(b.ini) + s.dur);
      var card = document.createElement('article');
      card.className = 'atend' + (b.alergia ? ' tem-alergia' : '') + (b === ultimoNovo ? ' novo' : '');
      card.setAttribute('data-rf', b.alergia ? 'RF15 RF06' : 'RF15');
      var est = b.status === 'pago' ? '<span class="estado pago">Pago</span>' :
                b.status === 'andamento' ? '<span class="estado andamento">Em atendimento</span>' :
                '<span class="estado">Aguardando</span>';
      var html = '';
      if (b.alergia) html += '<div class="faixa-alergia" data-rf="RF06"><span aria-hidden="true">⚠️</span><div>ALERGIA: ' + esc(b.alergia) + '</div></div>';
      html += '<div class="corpo">' +
        '<div class="hora-atend"><b data-rf="RF15 RF03">' + b.ini + ' – ' + fim + '</b>' + est + '</div>' +
        '<div class="servico" data-rf="RF15">' + SERVICOS[b.serv].nome + ' · porte ' + PORTES[b.porte].toLowerCase() + '</div>' +
        '<div class="pet" data-rf="RF15 RF05">' + esc(b.pet) + '</div>' +
        '<div class="det" data-rf="RF05">' + esc(b.raca) + ' · ' + esc(b.idade) + '</div>' +
        '<div class="det" data-rf="RF15">👤 ' + esc(b.tutor) + ' · ' + esc(b.tel) + '</div>' +
        (b.obs ? '<div class="obs" data-rf="RF15">📝 ' + esc(b.obs) + '</div>' : '') +
        '<div class="acoes"></div></div>';
      card.innerHTML = html;
      var acoes = card.querySelector('.acoes');
      if (b.status === 'aguardando') {
        var bt = document.createElement('button'); bt.type = 'button'; bt.className = 'btn';
        bt.setAttribute('data-rf', b.alergia ? 'RF06' : 'RF15');
        bt.textContent = 'Começar atendimento';
        bt.onclick = function () { iniciar(b); };
        acoes.appendChild(bt);
      } else if (b.status === 'andamento') {
        var bp = document.createElement('button'); bp.type = 'button'; bp.className = 'btn sec';
        bp.setAttribute('data-rf', 'RF11');
        bp.textContent = 'Pronto · receber ' + reais(s.preco) + ' na retirada';
        bp.onclick = function () { abrirPagamento(b); };
        acoes.appendChild(bp);
      } else {
        var p = document.createElement('div'); p.className = 'pago-info'; p.setAttribute('data-rf', 'RF11');
        p.textContent = '✔ Pago na retirada · ' + (b.forma || 'Pix') + ' · ' + reais(s.preco);
        acoes.appendChild(p);
      }
      c.appendChild(card);
    });
    ultimoNovo = null;
  }

  function iniciar(b) {
    atendSelecionado = b;
    if (b.alergia) {
      document.getElementById('maPet').textContent = b.pet;
      document.getElementById('maAlergia').textContent = b.alergia;
      document.getElementById('modalAlergia').classList.add('aberto');
    } else {
      confirmarInicio();
    }
  }
  function confirmarInicio() {
    if (!atendSelecionado) return;
    atendSelecionado.status = 'andamento';
    fecharModal('modalAlergia');
    toast('Atendimento de ' + atendSelecionado.pet + ' começou.');
    renderEquipe();
  }
  function abrirPagamento(b) {
    atendSelecionado = b;
    document.getElementById('mpPet').textContent = b.pet;
    document.getElementById('mpServ').textContent = SERVICOS[b.serv].nome + ' · porte ' + PORTES[b.porte].toLowerCase();
    document.getElementById('mpValor').textContent = reais(SERVICOS[b.serv][b.porte].preco);
    document.getElementById('modalPagamento').classList.add('aberto');
  }
  function registrarPagamento(forma) {
    if (!atendSelecionado) return;
    atendSelecionado.status = 'pago';
    atendSelecionado.forma = forma;
    fecharModal('modalPagamento');
    toast('Pagamento de ' + atendSelecionado.pet + ' registrado (' + forma + ').');
    renderEquipe();
  }
  function fecharModal(id) { document.getElementById(id).classList.remove('aberto'); }
  document.querySelectorAll('.fundo-modal').forEach(function (m) {
    m.addEventListener('click', function (e) { if (e.target === m) m.classList.remove('aberto'); });
  });

  // Início
  renderDias();
  atualizarEtapa1();
</script>
</body>
</html>
```
