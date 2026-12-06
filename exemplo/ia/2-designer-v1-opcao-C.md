# Chamada à IA: 2-designer-v1-opcao-C

- Provedor: Claude Code
- Modelo: claude-opus-5-5
- Quando: 2026-12-06T20:07:43
- Duração: 296.5 s
- Motivo de parada: STOP
- Tokens: {"input_tokens": 2, "cache_creation_input_tokens": 389, "cache_read_input_tokens": 4636, "output_tokens": 36198, "output_tokens_details": {"thinking_tokens": 10488}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 389, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 36198, "cache_read_input_tokens": 4636, "cache_creation_input_tokens": 389, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 389}, "type": "message"}], "speed": "standard", "fallback_credit": null}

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
    "id": "C",
    "nome": "Alternativa",
    "conceito": "Agendamento em formato de assistente conversacional (uma pergunta por tela, botões grandes, parecido com uma conversa de WhatsApp), pensado para clientes idosos. Acompanhamento simplificado a um aviso de \"pronto para buscar\". Lembretes semiautomáticos: o sistema monta a lista do dia e a Carla dispara pelo WhatsApp com confirmação de presença. Inclui táxi dog e remarcação.",
    "estilo_visual": "Caloroso e de alto contraste: amarelo-sol (#F5B700) e verde-folha (#2F7D4F) sobre fundo off-white (#FAFAF5), texto quase preto (#1C1C1C); balões de conversa, botões grandes e fonte robusta de alta legibilidade (tipo Atkinson Hyperlegible).",
    "telas": [
      "Assistente de agendamento: uma pergunta por vez",
      "Resumo com preço, táxi dog e confirmação",
      "Aviso de \"pronto para buscar\" para o cliente",
      "Agenda do dia da equipe com alerta de alergia e lista de lembretes"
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
      "id": "RF07",
      "descricao": "O sistema deve permitir que o cliente adicione o serviço de leva e traz (táxi dog), com valor de R$ 15,00 no bairro, durante o agendamento.",
      "prioridade": "Should"
    },
    {
      "id": "RF08",
      "descricao": "O sistema deve permitir que o cliente consulte a etapa atual do atendimento do seu animal, atualizada pela equipe.",
      "prioridade": "Should"
    },
    {
      "id": "RF10",
      "descricao": "O sistema deve permitir que o cliente remarque um agendamento somente até duas horas antes do horário marcado.",
      "prioridade": "Should"
    },
    {
      "id": "RF11",
      "descricao": "O sistema deve confirmar o agendamento sem exigir pagamento antecipado, registrando o pagamento na retirada do animal.",
      "prioridade": "Must"
    },
    {
      "id": "RF13",
      "descricao": "O sistema deve enviar um lembrete pelo WhatsApp um dia antes do horário marcado.",
      "prioridade": "Should"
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
      "interpretacao_adotada": "Apenas um aviso de \"pronto para buscar\" ao final"
    },
    {
      "ponto_ambiguo": "Mas não dá pra ficar mandando foto de todo mundo, né.",
      "problema": "Ela gosta de mandar foto no final, mas diz que não consegue fazer isso para todos. Não está claro se a foto é opcional, para alguns clientes ou se deveria ser automatizada.",
      "interpretacao_adotada": "Sem foto no sistema por enquanto"
    },
    {
      "ponto_ambiguo": "Se cancelar em cima da hora eu perco o horário.",
      "problema": "A regra de duas horas foi dita para remarcação. Não está definido se o cliente pode cancelar pelo sistema, com qual antecedência e se há alguma consequência.",
      "interpretacao_adotada": "Cliente só pode remarcar; cancelamento sempre pela loja"
    },
    {
      "ponto_ambiguo": "Mas tem gente que marca e não aparece.",
      "problema": "Juninho levantou o problema das faltas, mas a Carla descartou o pagamento antecipado \"pelo menos no começo\". Não está definido se o sistema deve fazer algo contra faltas.",
      "interpretacao_adotada": "Pedir que o cliente confirme presença no lembrete e liberar o horário se não confirmar"
    },
    {
      "ponto_ambiguo": "Lembrar um dia antes, porque muita gente esquece.",
      "problema": "Não foi definido por qual canal o lembrete chega ao cliente, o que influencia custo e complexidade.",
      "interpretacao_adotada": "Lista de lembretes do dia para a Carla enviar com um toque pelo WhatsApp"
    },
    {
      "ponto_ambiguo": "Tenho o pacote mensal: quatro banhos por cento e sessenta reais.",
      "problema": "O preço avulso varia pelo porte, mas o pacote tem preço único. Também não está claro se os banhos não usados expiram no fim do mês e se a tosa entra no pacote.",
      "interpretacao_adotada": "Não incluído nesta opção (pacote fica para uma etapa seguinte)"
    },
    {
      "ponto_ambiguo": "um banho de shih-tzu leva quarenta minutos e o de um golden leva quase duas horas",
      "problema": "Só foram informados os tempos de banho para porte pequeno e grande. Faltam os tempos do porte médio, da tosa e da combinação banho e tosa, além de quantos animais podem ser atendidos ao mesmo tempo.",
      "interpretacao_adotada": "Blocos de horário padrão, com o porte ocupando um ou mais blocos"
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
<title>Banho de Cheiro · Agenda</title>
<style>
  :root{
    --sol:#F5B700;
    --sol-claro:#FFF1C2;
    --folha:#2F7D4F;
    --folha-escura:#22603C;
    --folha-claro:#E3F1E8;
    --fundo:#FAFAF5;
    --texto:#1C1C1C;
    --cinza:#5A5A5A;
    --linha:#DCDCD2;
    --perigo:#B3261E;
    --perigo-claro:#FDE7E5;
    --raio:18px;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html,body{height:100%}
  body{
    font-family:"Atkinson Hyperlegible",Verdana,"Segoe UI",Tahoma,system-ui,sans-serif;
    font-size:18px;line-height:1.45;color:var(--texto);background:#EDEDE4;
  }
  #app{
    max-width:480px;margin:0 auto;min-height:100vh;background:var(--fundo);
    display:flex;flex-direction:column;position:relative;
  }
  /* Topo */
  .topo{
    background:var(--folha);color:#fff;padding:14px 18px;display:flex;align-items:center;gap:12px;
    position:sticky;top:0;z-index:5;
  }
  .logo{width:44px;height:44px;border-radius:50%;background:var(--sol);display:flex;align-items:center;justify-content:center;font-size:24px;flex-shrink:0}
  .topo h1{font-size:20px;line-height:1.2}
  .topo p{font-size:16px;opacity:.95}
  main{flex:1;padding:16px 16px 110px}
  .tela{display:none}
  .tela.ativa{display:block}
  .passo{display:none}
  .passo.ativo{display:block;animation:surge .25s ease}
  @keyframes surge{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}

  /* Progresso */
  .progresso{display:flex;align-items:center;gap:10px;margin-bottom:14px;font-size:16px;font-weight:700;color:var(--folha-escura)}
  .pontos{display:flex;gap:6px}
  .pontos span{width:28px;height:8px;border-radius:8px;background:var(--linha)}
  .pontos span.on{background:var(--sol)}

  /* Balões de conversa */
  .conversa{display:flex;flex-direction:column;gap:10px;margin-bottom:16px}
  .linha-bot{display:flex;gap:10px;align-items:flex-end}
  .avatar{width:42px;height:42px;border-radius:50%;background:var(--sol);display:flex;align-items:center;justify-content:center;font-size:22px;flex-shrink:0;border:2px solid #fff;box-shadow:0 1px 3px rgba(0,0,0,.15)}
  .balao{padding:14px 16px;border-radius:var(--raio);max-width:85%;font-size:19px;box-shadow:0 1px 2px rgba(0,0,0,.08)}
  .balao.bot{background:#fff;border:2px solid var(--linha);border-bottom-left-radius:4px}
  .balao.eu{background:var(--folha);color:#fff;align-self:flex-end;border-bottom-right-radius:4px;font-weight:700}
  .balao strong{display:block;font-size:21px;margin-top:4px}

  /* Opções grandes */
  .opcoes{display:flex;flex-direction:column;gap:12px}
  .op{
    display:flex;align-items:center;gap:14px;width:100%;min-height:72px;padding:14px 16px;
    background:#fff;border:3px solid var(--folha);border-radius:var(--raio);
    font:inherit;font-size:20px;color:var(--texto);text-align:left;cursor:pointer;
  }
  .op:active{transform:scale(.98)}
  .op:hover{background:var(--folha-claro)}
  .op .emo{font-size:32px;flex-shrink:0}
  .op b{display:block;font-size:21px}
  .op .sub{display:block}
  .op-novo{border-style:dashed;color:var(--folha-escura);font-weight:700;justify-content:center}
  .sub{font-size:16px;color:var(--cinza);font-weight:400}
  .preco-tag{margin-left:auto;background:var(--sol);color:var(--texto);font-weight:700;border-radius:12px;padding:6px 10px;font-size:18px;white-space:nowrap}

  .btn-voltar{background:none;border:none;font:inherit;font-size:18px;color:var(--folha-escura);font-weight:700;padding:10px 0;margin-top:14px;cursor:pointer;text-decoration:underline}

  /* Dias e horários */
  .dias{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:16px}
  .dia{background:#fff;border:3px solid var(--linha);border-radius:14px;padding:10px 4px;font:inherit;font-size:16px;text-align:center;cursor:pointer;color:var(--texto)}
  .dia b{display:block;font-size:20px}
  .dia.sel{border-color:var(--folha);background:var(--folha);color:#fff}
  .horas{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
  .hora{min-height:64px;border-radius:14px;border:3px solid var(--folha);background:#fff;font:inherit;font-size:21px;font-weight:700;color:var(--texto);cursor:pointer;padding:6px 4px;line-height:1.15}
  .hora small{display:block;font-size:16px;font-weight:400;color:var(--cinza)}
  .hora:hover{background:var(--folha-claro)}
  .hora:disabled{border-color:var(--linha);background:#ECECE6;color:#8A8A82;cursor:not-allowed;text-decoration:line-through}
  .hora:disabled small{text-decoration:none;color:#77776F}
  .aviso-info{background:var(--sol-claro);border-left:6px solid var(--sol);border-radius:12px;padding:12px 14px;margin-bottom:14px;font-size:17px}
  .legenda{display:flex;gap:16px;flex-wrap:wrap;font-size:16px;margin:12px 0;color:var(--cinza)}
  .legenda i{display:inline-block;width:18px;height:18px;border-radius:5px;vertical-align:-3px;margin-right:6px}

  /* Resumo */
  .resumo{background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:6px 16px;margin-bottom:14px}
  .resumo .lin{display:flex;justify-content:space-between;gap:10px;padding:12px 0;border-bottom:1px solid var(--linha);font-size:18px}
  .resumo .lin:last-child{border-bottom:none}
  .resumo .lin span:first-child{color:var(--cinza)}
  .resumo .lin span:last-child{font-weight:700;text-align:right}
  .resumo .total{font-size:22px}
  .resumo .total span{color:var(--texto)!important}
  .taxi{display:flex;align-items:center;gap:14px;background:#fff;border:3px solid var(--sol);border-radius:var(--raio);padding:14px 16px;margin-bottom:14px;cursor:pointer;width:100%;font:inherit;text-align:left;color:var(--texto)}
  .taxi .emo{font-size:34px}
  .taxi b{font-size:20px;display:block}
  .chave{margin-left:auto;width:64px;height:36px;border-radius:36px;background:#C9C9C0;position:relative;flex-shrink:0;transition:.2s}
  .chave::after{content:"";position:absolute;top:4px;left:4px;width:28px;height:28px;border-radius:50%;background:#fff;transition:.2s;box-shadow:0 1px 3px rgba(0,0,0,.3)}
  .taxi[aria-pressed="true"]{background:var(--sol-claro)}
  .taxi[aria-pressed="true"] .chave{background:var(--folha)}
  .taxi[aria-pressed="true"] .chave::after{left:32px}
  .pagamento{display:flex;gap:12px;align-items:flex-start;background:var(--folha-claro);border-radius:14px;padding:14px;margin-bottom:16px;font-size:17px}
  .pagamento .emo{font-size:28px}

  .btn-principal{display:block;width:100%;min-height:64px;border:none;border-radius:var(--raio);background:var(--folha);color:#fff;font:inherit;font-size:22px;font-weight:700;cursor:pointer;box-shadow:0 3px 0 var(--folha-escura)}
  .btn-principal:active{transform:translateY(2px);box-shadow:0 1px 0 var(--folha-escura)}
  .btn-amarelo{background:var(--sol);color:var(--texto);box-shadow:0 3px 0 #C99600}
  .btn-sec{display:block;width:100%;min-height:52px;border:3px solid var(--folha);border-radius:14px;background:#fff;color:var(--folha-escura);font:inherit;font-size:18px;font-weight:700;cursor:pointer;margin-top:10px}
  .btn-sec:hover{background:var(--folha-claro)}

  /* Formulário */
  .form{background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:16px;margin-top:14px}
  .form h2{font-size:21px;margin-bottom:10px}
  .campo{margin-bottom:14px}
  .campo label,.campo .rot{display:block;font-weight:700;margin-bottom:6px;font-size:18px}
  .campo input[type=text],.campo textarea{width:100%;min-height:54px;padding:12px;font:inherit;font-size:19px;border:2px solid #9A9A90;border-radius:12px;background:#fff;color:var(--texto)}
  .campo input:focus,.campo textarea:focus{outline:3px solid var(--sol);border-color:var(--folha)}
  .escolha{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
  .escolha.duas{grid-template-columns:1fr 1fr}
  .escolha label{display:block;margin:0;cursor:pointer}
  .escolha input{position:absolute;opacity:0;pointer-events:none}
  .escolha span{display:block;text-align:center;border:3px solid var(--linha);border-radius:12px;padding:12px 4px;font-weight:700;font-size:18px;background:#fff}
  .escolha span small{display:block;font-weight:400;font-size:16px;color:var(--cinza)}
  .escolha input:checked + span{border-color:var(--folha);background:var(--folha-claro)}
  .escolha input:focus-visible + span{outline:3px solid var(--sol)}
  .erro{color:var(--perigo);font-weight:700;font-size:17px;margin-bottom:10px;display:none}

  /* Sucesso */
  .sucesso{text-align:center;padding:10px 4px}
  .selo{width:110px;height:110px;border-radius:50%;background:var(--sol);display:flex;align-items:center;justify-content:center;font-size:56px;margin:10px auto 16px;border:6px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,.15)}
  .sucesso h2{font-size:28px;color:var(--folha-escura);margin-bottom:10px}
  .sucesso p{font-size:19px;margin-bottom:12px}

  /* Títulos de tela */
  .titulo{font-size:26px;margin-bottom:6px}
  .intro{font-size:18px;color:var(--cinza);margin-bottom:16px}

  /* Meus horários */
  .lista{list-style:none;display:flex;flex-direction:column;gap:12px}
  .ag-cli{background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:16px}
  .ag-cli .cab{display:flex;gap:12px;align-items:flex-start}
  .ag-cli .emo{font-size:34px}
  .ag-cli b{font-size:21px}
  .ag-cli .quando{font-size:19px;font-weight:700;color:var(--folha-escura)}
  .ag-cli .bloq{margin-top:10px;background:#F1F1EA;border-radius:12px;padding:10px 12px;font-size:16px}
  .ag-cli .novo{display:inline-block;background:var(--sol);border-radius:8px;padding:2px 8px;font-size:16px;font-weight:700;margin-left:6px}
  .regra{background:#fff;border:2px dashed var(--folha);border-radius:14px;padding:12px 14px;margin-bottom:16px;font-size:17px}

  /* Meu pet hoje */
  .cartao-hoje{background:#fff;border:3px solid var(--linha);border-radius:24px;padding:22px 18px;text-align:center}
  .cartao-hoje .grande{font-size:64px;margin-bottom:8px}
  .cartao-hoje h2{font-size:26px;margin-bottom:8px}
  .cartao-hoje p{font-size:19px;margin-bottom:10px}
  .bolhas{display:inline-block;animation:balanca 1.6s ease-in-out infinite}
  @keyframes balanca{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}
  .pronto{background:var(--sol);border-color:var(--folha);animation:pulsa 1.8s ease-in-out 3}
  @keyframes pulsa{0%,100%{transform:scale(1)}50%{transform:scale(1.02)}}
  .pronto h2{font-size:30px}
  .valor-ret{background:#fff;border-radius:14px;padding:12px;margin:12px 0;font-size:19px}

  /* Equipe */
  .subabas{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:16px;background:#E8E8DE;padding:6px;border-radius:16px}
  .subaba{min-height:52px;border:none;border-radius:12px;background:transparent;font:inherit;font-size:18px;font-weight:700;color:var(--texto);cursor:pointer}
  .subaba.ativa{background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.15);color:var(--folha-escura)}
  .painel{display:none}
  .painel.ativo{display:block}
  .card-ag{background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:14px 16px;margin-bottom:12px;border-left:10px solid var(--folha)}
  .card-ag.tem-alergia{border-left-color:var(--perigo)}
  .card-ag[data-etapa="entregue"]{opacity:.65}
  .ag-hora{font-size:20px;font-weight:700;color:var(--folha-escura)}
  .card-ag h3{font-size:22px;margin:4px 0}
  .card-ag h3 span{font-size:17px;font-weight:400;color:var(--cinza)}
  .card-ag p{font-size:17px;margin-bottom:4px}
  .obs{background:#F5F5EE;border-radius:10px;padding:8px 10px;margin-top:6px}
  .alerta-alergia{background:var(--perigo);color:#fff;font-weight:700;border-radius:10px;padding:10px 12px;margin:8px 0;font-size:18px}
  .ag-rodape{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:10px}
  .etiqueta{font-size:16px;font-weight:700;border-radius:20px;padding:5px 12px;background:#ECECE4}
  .etiqueta.atendimento{background:var(--sol-claro);color:#6B5000}
  .etiqueta.pronto{background:var(--sol);color:var(--texto)}
  .etiqueta.entregue{background:var(--folha-claro);color:var(--folha-escura)}
  .btn-acao{flex:1;min-width:180px;min-height:52px;border:none;border-radius:12px;background:var(--folha);color:#fff;font:inherit;font-size:17px;font-weight:700;cursor:pointer}
  .btn-acao.amarelo{background:var(--sol);color:var(--texto)}
  .resumo-dia{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:14px}
  .resumo-dia div{background:#fff;border:2px solid var(--linha);border-radius:14px;padding:10px;text-align:center;font-size:16px}
  .resumo-dia b{display:block;font-size:24px;color:var(--folha-escura)}

  .lemb{background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:14px 16px;margin-bottom:12px;list-style:none}
  .lemb b{font-size:20px}
  .lemb .st{display:inline-block;margin-top:8px;font-size:16px;font-weight:700;border-radius:20px;padding:5px 12px;background:#ECECE4}
  .lemb[data-st="enviado"] .st{background:var(--sol-claro);color:#6B5000}
  .lemb[data-st="confirmado"] .st{background:var(--folha-claro);color:var(--folha-escura)}
  .lemb[data-st="liberado"] .st{background:var(--perigo-claro);color:var(--perigo)}
  .lemb .acoes{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
  .lemb .acoes button{flex:1;min-width:130px}
  .btn-zap{min-height:52px;border:none;border-radius:12px;background:#1F8F4E;color:#fff;font:inherit;font-size:17px;font-weight:700;cursor:pointer}
  .btn-leve{min-height:52px;border:3px solid var(--folha);border-radius:12px;background:#fff;color:var(--folha-escura);font:inherit;font-size:17px;font-weight:700;cursor:pointer}
  .btn-perigo{border-color:var(--perigo);color:var(--perigo)}

  /* Navegação inferior */
  .abas{
    position:fixed;bottom:0;left:50%;transform:translateX(-50%);width:100%;max-width:480px;
    background:#fff;border-top:2px solid var(--linha);display:grid;grid-template-columns:repeat(4,1fr);
    padding:6px 4px calc(6px + env(safe-area-inset-bottom));z-index:10;
  }
  .aba{background:none;border:none;font:inherit;font-size:16px;font-weight:700;color:var(--cinza);display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 2px;border-radius:12px;cursor:pointer;position:relative;min-height:64px}
  .aba .emo{font-size:26px}
  .aba.ativa{color:var(--folha-escura);background:var(--folha-claro)}
  .ponto-novo{position:absolute;top:4px;right:22%;width:14px;height:14px;border-radius:50%;background:var(--perigo);border:2px solid #fff;display:none}
  .ponto-novo.on{display:block}

  /* Janelas */
  .fundo-modal{position:fixed;inset:0;background:rgba(20,20,20,.55);display:none;align-items:flex-end;justify-content:center;z-index:20}
  .fundo-modal.aberto{display:flex}
  .modal{display:none;width:100%;max-width:480px;background:var(--fundo);border-radius:24px 24px 0 0;padding:22px 18px calc(22px + env(safe-area-inset-bottom));max-height:88vh;overflow:auto;animation:sobe .25s ease}
  .modal.aberto{display:block}
  @keyframes sobe{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}
  .modal h2{font-size:24px;margin-bottom:10px}
  .modal p{font-size:18px;margin-bottom:12px}
  .modal-alergia{border-top:12px solid var(--perigo)}
  .modal-alergia h2{color:var(--perigo);font-size:28px}
  .caixa-alergia{background:var(--perigo-claro);border:3px solid var(--perigo);border-radius:14px;padding:14px;font-size:20px;font-weight:700;margin-bottom:14px}
  .msg-zap{background:#DCF8C6;border-radius:14px 14px 14px 4px;padding:14px;font-size:18px;margin-bottom:14px;white-space:pre-line}
  .opc-rem{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:10px}
  .opc-rem button{min-height:64px;border:3px solid var(--folha);border-radius:14px;background:#fff;font:inherit;font-size:17px;font-weight:700;cursor:pointer;color:var(--texto)}
  .opc-rem button:hover{background:var(--folha-claro)}
  .formas{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:10px}
  .formas button{min-height:72px;border:3px solid var(--folha);border-radius:14px;background:#fff;font:inherit;font-size:18px;font-weight:700;cursor:pointer;color:var(--texto)}
  .formas button span{display:block;font-size:26px}

  /* Aviso rápido */
  #toast{position:fixed;left:50%;bottom:96px;transform:translateX(-50%) translateY(20px);background:var(--texto);color:#fff;padding:14px 18px;border-radius:14px;font-size:18px;max-width:440px;width:calc(100% - 32px);opacity:0;pointer-events:none;transition:.25s;z-index:30;text-align:center}
  #toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
</style>
</head>
<body>
<div id="app" data-rf="RNF01">

  <header class="topo">
    <div class="logo" aria-hidden="true">🐾</div>
    <div>
      <h1>Banho de Cheiro</h1>
      <p id="topo-sub">Olá, Dona Lúcia! 💛</p>
    </div>
  </header>

  <main>

    <!-- ============ AGENDAR ============ -->
    <section class="tela ativa" id="t-agendar" data-rf="RF01 RNF02">

      <div class="progresso" id="progresso" data-rf="RNF02">
        <span id="prog-txt">Pergunta 1 de 4</span>
        <div class="pontos" aria-hidden="true">
          <span class="on"></span><span></span><span></span><span></span>
        </div>
      </div>

      <!-- Passo 1: bichinho -->
      <div class="passo ativo" id="passo-1">
        <div class="conversa">
          <div class="linha-bot">
            <div class="avatar" aria-hidden="true">🐶</div>
            <div class="balao bot">Oi, Dona Lúcia! Sou a assistente do Banho de Cheiro. Vamos marcar um cuidadinho?
              <strong>Para qual bichinho é?</strong></div>
          </div>
        </div>

        <div class="opcoes" id="lista-pets" data-rf="RF05">
          <button class="op" onclick="escolherPet('mel')">
            <span class="emo">🐶</span>
            <span><b>Mel</b><span class="sub">Shih-tzu · porte pequeno · 6 anos</span></span>
          </button>
          <button class="op" onclick="escolherPet('bob')">
            <span class="emo">🐕</span>
            <span><b>Bob</b><span class="sub">Vira-lata · porte médio · 4 anos</span></span>
          </button>
          <button class="op op-novo" id="btn-novo-pet" onclick="mostrarCadastro()">➕ Cadastrar outro bichinho</button>
        </div>

        <form class="form" id="form-pet" hidden data-rf="RF05" novalidate>
          <h2>Conte sobre o seu bichinho</h2>
          <p class="erro" id="erro-pet">Preencha o nome e escolha o porte, por favor.</p>
          <div class="campo">
            <label for="pet-nome">Nome</label>
            <input type="text" id="pet-nome" placeholder="Ex.: Pipoca">
          </div>
          <div class="campo">
            <label for="pet-raca">Raça</label>
            <input type="text" id="pet-raca" placeholder="Ex.: Poodle ou vira-lata">
          </div>
          <div class="campo">
            <span class="rot">Porte</span>
            <div class="escolha">
              <label><input type="radio" name="porte" value="P"><span>Pequeno<small>até 10 kg</small></span></label>
              <label><input type="radio" name="porte" value="M"><span>Médio<small>10 a 25 kg</small></span></label>
              <label><input type="radio" name="porte" value="G"><span>Grande<small>mais de 25 kg</small></span></label>
            </div>
          </div>
          <div class="campo">
            <label for="pet-idade">Idade</label>
            <input type="text" id="pet-idade" placeholder="Ex.: 3 anos">
          </div>
          <div class="campo">
            <span class="rot">Tem alguma alergia?</span>
            <div class="escolha duas">
              <label><input type="radio" name="alergia" value="nao" checked onchange="toggleAlergia()"><span>Não</span></label>
              <label><input type="radio" name="alergia" value="sim" onchange="toggleAlergia()"><span>Sim</span></label>
            </div>
          </div>
          <div class="campo" id="campo-alergia" hidden>
            <label for="pet-alergia">Qual alergia?</label>
            <textarea id="pet-alergia" rows="2" placeholder="Ex.: shampoo com perfume, picada de pulga"></textarea>
          </div>
          <button type="submit" class="btn-principal">Salvar e continuar</button>
          <button type="button" class="btn-sec" onclick="esconderCadastro()">Cancelar</button>
        </form>
      </div>

      <!-- Passo 2: serviço -->
      <div class="passo" id="passo-2">
        <div class="conversa">
          <div class="balao eu" id="eco-2">Mel</div>
          <div class="linha-bot">
            <div class="avatar" aria-hidden="true">🐶</div>
            <div class="balao bot">Que bom! <span id="p2-nome">A Mel</span> vai adorar.
              <strong>O que vamos fazer?</strong></div>
          </div>
        </div>
        <div class="aviso-info" data-rf="RF04">Preços para <b id="p2-porte">porte pequeno</b>. Você vê tudo de novo antes de confirmar.</div>
        <div class="opcoes" data-rf="RF01 RF03 RF04">
          <button class="op" onclick="escolherServ('banho')">
            <span class="emo">🛁</span>
            <span><b>Banho</b><span class="sub" id="dur-banho">Leva 1 hora</span></span>
            <span class="preco-tag" id="pr-banho">R$ 50,00</span>
          </button>
          <button class="op" onclick="escolherServ('tosa')">
            <span class="emo">✂️</span>
            <span><b>Tosa</b><span class="sub" id="dur-tosa">Leva 1 hora</span></span>
            <span class="preco-tag" id="pr-tosa">R$ 60,00</span>
          </button>
          <button class="op" onclick="escolherServ('banhotosa')">
            <span class="emo">🛁✂️</span>
            <span><b>Banho e tosa</b><span class="sub" id="dur-banhotosa">Leva 2 horas</span></span>
            <span class="preco-tag" id="pr-banhotosa">R$ 95,00</span>
          </button>
        </div>
        <button class="btn-voltar" onclick="irPasso(1)">← Voltar</button>
      </div>

      <!-- Passo 3: dia e horário -->
      <div class="passo" id="passo-3">
        <div class="conversa">
          <div class="balao eu" id="eco-3">Mel · Banho</div>
          <div class="linha-bot">
            <div class="avatar" aria-hidden="true">🐶</div>
            <div class="balao bot">Perfeito!
              <strong>Qual dia e horário ficam melhores?</strong></div>
          </div>
        </div>

        <div class="aviso-info" id="info-duracao" data-rf="RF03">
          Reservamos <b>1 hora</b> para a Mel (porte pequeno). Só mostramos horários com esse tempo livre.
        </div>

        <div class="dias" id="dias" data-rf="RF01"></div>

        <div class="horas" id="horas" data-rf="RF01 RF02" aria-live="polite"></div>

        <div class="legenda" data-rf="RF02">
          <span><i style="background:#fff;border:3px solid var(--folha)"></i>Livre</span>
          <span><i style="background:#ECECE6;border:3px solid var(--linha)"></i>Já ocupado</span>
        </div>
        <button class="btn-voltar" onclick="irPasso(2)">← Voltar</button>
      </div>

      <!-- Passo 4: resumo -->
      <div class="passo" id="passo-4">
        <div class="conversa">
          <div class="balao eu" id="eco-4">Seg, 07/12 às 09:00</div>
          <div class="linha-bot">
            <div class="avatar" aria-hidden="true">🐶</div>
            <div class="balao bot">Quase lá! Confira se está tudo certo.
              <strong>Posso confirmar?</strong></div>
          </div>
        </div>

        <div class="resumo" data-rf="RF04 RF03">
          <div class="lin"><span>Bichinho</span><span id="r-pet">Mel (pequeno)</span></div>
          <div class="lin"><span>Serviço</span><span id="r-serv">Banho</span></div>
          <div class="lin"><span>Quando</span><span id="r-quando">Segunda, 07/12 às 09:00</span></div>
          <div class="lin"><span>Tempo reservado</span><span id="r-dur">1 hora</span></div>
          <div class="lin"><span>Preço do serviço</span><span id="r-preco">R$ 50,00</span></div>
          <div class="lin" id="r-lin-taxi" hidden><span>Táxi dog</span><span>R$ 15,00</span></div>
          <div class="lin total"><span>Total</span><span id="r-total">R$ 50,00</span></div>
        </div>

        <button class="taxi" id="btn-taxi" aria-pressed="false" onclick="alternarTaxi()" data-rf="RF07">
          <span class="emo">🚐</span>
          <span><b>Táxi dog: buscamos e levamos</b>
            <span class="sub">+ R$ 15,00 · Rua das Acácias, 120 – Jardim Primavera</span></span>
          <span class="chave" aria-hidden="true"></span>
        </button>

        <div class="pagamento" data-rf="RF11">
          <span class="emo">💛</span>
          <span><b>Não precisa pagar agora.</b> Você paga só na hora de buscar: Pix, dinheiro ou cartão.</span>
        </div>

        <button class="btn-principal" onclick="confirmar()" data-rf="RF01 RF11">✅ Confirmar agendamento</button>
        <button class="btn-voltar" onclick="irPasso(3)">← Voltar e trocar horário</button>
      </div>

      <!-- Confirmado -->
      <div class="passo" id="passo-ok">
        <div class="sucesso" data-rf="RF11 RF13">
          <div class="selo" aria-hidden="true">🎉</div>
          <h2>Prontinho, está marcado!</h2>
          <p id="ok-txt">A Mel está marcada para Segunda, 07/12 às 09:00.</p>
          <p class="aviso-info" style="text-align:left">📲 Um dia antes mandamos um lembrete no seu WhatsApp. É só responder <b>SIM</b> para confirmar.</p>
          <p class="pagamento" style="text-align:left"><span class="emo">💛</span><span>Pagamento só na retirada: <b id="ok-total">R$ 50,00</b></span></p>
          <button class="btn-principal" onclick="mostrarTela('t-meus')">Ver meus horários</button>
          <button class="btn-sec" onclick="recomecar()">Marcar outro cuidado</button>
        </div>
      </div>
    </section>

    <!-- ============ MEUS HORÁRIOS ============ -->
    <section class="tela" id="t-meus" data-rf="RF10">
      <h2 class="titulo">Meus horários</h2>
      <p class="intro">Aqui ficam os cuidados que você marcou.</p>

      <div class="regra" data-rf="RF10">
        🔁 Você pode <b>remarcar até 2 horas antes</b> do horário.<br>
        📞 Para <b>cancelar</b>, fale com a loja.
        <button class="btn-sec" onclick="abrirModal('m-loja')">Falar com a loja</button>
      </div>

      <ul class="lista" id="lista-meus">
        <li class="ag-cli" data-bloqueado="1">
          <div class="cab">
            <span class="emo">🛁</span>
            <div>
              <b>Mel</b> · Banho<br>
              <span class="quando">Hoje, 06/12 às 14:00</span><br>
              <span class="sub">Pagamento na retirada: R$ 50,00</span>
            </div>
          </div>
          <div class="bloq" data-rf="RF10">⏰ Faltam menos de 2 horas. Não dá mais para remarcar por aqui.</div>
          <button class="btn-sec" onclick="abrirRemarcar(this)" data-rf="RF10">Remarcar</button>
        </li>
        <li class="ag-cli" data-dia="08" data-hora="10" data-serv="banhotosa" data-porte="M" data-pet="Bob">
          <div class="cab">
            <span class="emo">✂️</span>
            <div>
              <b>Bob</b> · Banho e tosa<br>
              <span class="quando">Terça, 08/12 às 10:00</span><br>
              <span class="sub">Pagamento na retirada: R$ 120,00</span>
            </div>
          </div>
          <button class="btn-sec" onclick="abrirRemarcar(this)" data-rf="RF10">Remarcar</button>
        </li>
      </ul>
    </section>

    <!-- ============ MEU PET HOJE ============ -->
    <section class="tela" id="t-hoje" data-rf="RF08">
      <h2 class="titulo">Meu pet hoje</h2>
      <p class="intro">Quando a Mel estiver pronta, avisamos aqui e no seu WhatsApp.</p>

      <div class="cartao-hoje" id="hoje-cuidando" data-rf="RF08">
        <div class="grande"><span class="bolhas">🛁</span></div>
        <h2>A Mel está com a gente</h2>
        <p>Banho marcado hoje às 14:00. Fique tranquila, estamos cuidando dela com carinho.</p>
        <p class="sub">Assim que ela estiver cheirosa e pronta, este cartão fica amarelo.</p>
        <button class="btn-sec" onclick="atualizarHoje()">🔄 Atualizar</button>
      </div>

      <div class="cartao-hoje pronto" id="hoje-pronto" hidden data-rf="RF08 RF11">
        <div class="grande">🐶✨</div>
        <h2>A Mel está pronta para buscar!</h2>
        <p>Pode vir quando quiser até as 18h.</p>
        <div class="valor-ret">Na retirada: <b>R$ 50,00</b><br><span class="sub">Pix, dinheiro ou cartão</span></div>
        <button class="btn-principal" onclick="aCaminho(this)">🚗 Estou a caminho</button>
      </div>
    </section>

    <!-- ============ EQUIPE ============ -->
    <section class="tela" id="t-equipe" data-rf="RF15">
      <h2 class="titulo">Equipe da loja</h2>
      <p class="intro">Domingo, 06/12 · Carla e Juninho</p>

      <div class="subabas" role="tablist">
        <button class="subaba ativa" onclick="mostrarPainel('p-agenda', this)">📋 Agenda de hoje</button>
        <button class="subaba" onclick="mostrarPainel('p-lembretes', this)">📲 Lembretes</button>
      </div>

      <!-- Agenda do dia -->
      <div class="painel ativo" id="p-agenda" data-rf="RF15">
        <div class="resumo-dia">
          <div><b>5</b>atendimentos</div>
          <div><b style="color:var(--perigo)">2</b>com alergia</div>
          <div><b>1</b>táxi dog</div>
        </div>

        <article class="card-ag" data-etapa="atendimento" data-valor="90" data-rf="RF15">
          <div class="ag-hora">08:00 – 10:00</div>
          <h3>Thor <span>Golden · grande · 5 anos</span></h3>
          <p>🛁 Banho · Cliente: Roberto Almeida</p>
          <p class="obs">📝 Fica agitado no secador. Secar com calma, em temperatura baixa.</p>
          <div class="ag-rodape">
            <span class="etiqueta atendimento">Em atendimento</span>
            <button class="btn-acao amarelo" onclick="avancar(this)" data-rf="RF08">Avisar: pronto para buscar</button>
          </div>
        </article>

        <article class="card-ag tem-alergia" data-etapa="aguardando" data-valor="60"
          data-alergia="Clorexidina (shampoo antisséptico). Usar somente shampoo neutro hipoalergênico." data-nome="Pipoca" data-rf="RF15 RF06">
          <div class="ag-hora">10:00 – 11:00</div>
          <div class="alerta-alergia" data-rf="RF06">⚠️ ALERGIA: clorexidina — usar shampoo neutro</div>
          <h3>Pipoca <span>Poodle · pequeno · 3 anos</span></h3>
          <p>✂️ Tosa · Cliente: Fernanda Souza</p>
          <p class="obs">📝 Tosa bebê, manter as orelhas compridas.</p>
          <div class="ag-rodape">
            <span class="etiqueta">Aguardando</span>
            <button class="btn-acao" onclick="avancar(this)">Começar atendimento</button>
          </div>
        </article>

        <article class="card-ag" data-etapa="aguardando" data-valor="135" data-rf="RF15">
          <div class="ag-hora">11:00 – 13:00</div>
          <h3>Luna <span>Border collie · médio · 2 anos</span></h3>
          <p>🛁✂️ Banho e tosa · Cliente: Marcos Vieira</p>
          <p class="obs" data-rf="RF07">🚐 Táxi dog: buscar às 10:30 na Rua Bahia, 45 – Jardim Primavera.</p>
          <div class="ag-rodape">
            <span class="etiqueta">Aguardando</span>
            <button class="btn-acao" onclick="avancar(this)">Começar atendimento</button>
          </div>
        </article>

        <article class="card-ag tem-alergia" data-etapa="aguardando" data-valor="50" data-pet="mel"
          data-alergia="Shampoo com perfume. Usar shampoo neutro e não passar colônia no final." data-nome="Mel" data-rf="RF15 RF06">
          <div class="ag-hora">14:00 – 15:00</div>
          <div class="alerta-alergia" data-rf="RF06">⚠️ ALERGIA: shampoo com perfume — sem colônia</div>
          <h3>Mel <span>Shih-tzu · pequeno · 6 anos</span></h3>
          <p>🛁 Banho · Cliente: Lúcia Ferreira</p>
          <p class="obs">📝 Cliente idosa. Ela prefere ser avisada pelo WhatsApp quando estiver pronta.</p>
          <div class="ag-rodape">
            <span class="etiqueta">Aguardando</span>
            <button class="btn-acao" onclick="avancar(this)">Começar atendimento</button>
          </div>
        </article>

        <article class="card-ag" data-etapa="aguardando" data-valor="65" data-rf="RF15">
          <div class="ag-hora">16:00 – 17:00</div>
          <h3>Bidu <span>Vira-lata · médio · 13 anos</span></h3>
          <p>🛁 Banho · Cliente: Antônio Carvalho</p>
          <p class="obs">📝 Idoso. Cuidado com a pata traseira esquerda ao levantar.</p>
          <div class="ag-rodape">
            <span class="etiqueta">Aguardando</span>
            <button class="btn-acao" onclick="avancar(this)">Começar atendimento</button>
          </div>
        </article>
      </div>

      <!-- Lembretes -->
      <div class="painel" id="p-lembretes" data-rf="RF13">
        <div class="aviso-info">
          📅 Atendimentos de <b>amanhã, segunda 07/12</b>.<br>
          Envie o lembrete pelo WhatsApp. Quem não confirmar até as 18h tem o horário liberado.
        </div>
        <button class="btn-principal btn-amarelo" onclick="enviarTodos()" data-rf="RF13" style="margin-bottom:14px">📲 Preparar todos os pendentes</button>

        <ul id="lista-lemb" data-rf="RF13">
          <li class="lemb" data-st="pendente" data-horas="9" data-nome="Sandra" data-pet="a Nina" data-serv="banho" data-hora="09:00">
            <b>Sandra Lima</b> · Nina (Lhasa, pequena)<br>
            <span class="sub">🛁 Banho às 09:00 · (11) 98765-4321</span><br>
            <span class="st">Lembrete ainda não enviado</span>
            <div class="acoes a-enviar"><button class="btn-zap" onclick="prepararLembrete(this)">📲 Enviar lembrete</button></div>
            <div class="acoes a-resp" hidden>
              <button class="btn-leve" onclick="confirmouLemb(this)">✅ Confirmou</button>
              <button class="btn-leve btn-perigo" onclick="liberar(this)">🔓 Liberar horário</button>
            </div>
          </li>
          <li class="lemb" data-st="confirmado" data-horas="10" data-nome="José" data-pet="o Paçoca" data-serv="banho e tosa" data-hora="10:00">
            <b>José Rodrigues</b> · Paçoca (Vira-lata, pequeno)<br>
            <span class="sub">🛁✂️ Banho e tosa às 10:00 · (11) 99654-1203</span><br>
            <span class="st">Confirmou presença ✅</span>
            <div class="acoes a-enviar" hidden><button class="btn-zap" onclick="prepararLembrete(this)">📲 Enviar lembrete</button></div>
            <div class="acoes a-resp" hidden>
              <button class="btn-leve" onclick="confirmouLemb(this)">✅ Confirmou</button>
              <button class="btn-leve btn-perigo" onclick="liberar(this)">🔓 Liberar horário</button>
            </div>
          </li>
          <li class="lemb" data-st="pendente" data-horas="14 15" data-nome="Patrícia" data-pet="o Max" data-serv="banho" data-hora="14:00">
            <b>Patrícia Gomes</b> · Max (Labrador, grande)<br>
            <span class="sub">🛁 Banho às 14:00 · (11) 97412-3388</span><br>
            <span class="st">Lembrete ainda não enviado</span>
            <div class="acoes a-enviar"><button class="btn-zap" onclick="prepararLembrete(this)">📲 Enviar lembrete</button></div>
            <div class="acoes a-resp" hidden>
              <button class="btn-leve" onclick="confirmouLemb(this)">✅ Confirmou</button>
              <button class="btn-leve btn-perigo" onclick="liberar(this)">🔓 Liberar horário</button>
            </div>
          </li>
          <li class="lemb" data-st="pendente" data-horas="16" data-nome="Cláudia" data-pet="o Fred" data-serv="tosa" data-hora="16:00">
            <b>Cláudia Martins</b> · Fred (Maltês, pequeno)<br>
            <span class="sub">✂️ Tosa às 16:00 · (11) 98123-7745</span><br>
            <span class="st">Lembrete ainda não enviado</span>
            <div class="acoes a-enviar"><button class="btn-zap" onclick="prepararLembrete(this)">📲 Enviar lembrete</button></div>
            <div class="acoes a-resp" hidden>
              <button class="btn-leve" onclick="confirmouLemb(this)">✅ Confirmou</button>
              <button class="btn-leve btn-perigo" onclick="liberar(this)">🔓 Liberar horário</button>
            </div>
          </li>
        </ul>
      </div>
    </section>
  </main>

  <!-- Navegação -->
  <nav class="abas" aria-label="Menu">
    <button class="aba ativa" data-tela="t-agendar" onclick="mostrarTela('t-agendar')"><span class="emo">📅</span>Agendar</button>
    <button class="aba" data-tela="t-meus" onclick="mostrarTela('t-meus')"><span class="emo">🗓️</span>Horários</button>
    <button class="aba" data-tela="t-hoje" onclick="mostrarTela('t-hoje')"><span class="emo">🐾</span>Meu pet<span class="ponto-novo" id="ponto-hoje"></span></button>
    <button class="aba" data-tela="t-equipe" onclick="mostrarTela('t-equipe')"><span class="emo">👩‍🔧</span>Equipe</button>
  </nav>

  <!-- Janelas -->
  <div class="fundo-modal" id="fundo-modal" onclick="if(event.target===this)fecharModal()">

    <div class="modal modal-alergia" id="m-alergia" data-rf="RF06" role="dialog" aria-modal="true">
      <h2>⚠️ Atenção: alergia!</h2>
      <p>Antes de começar o atendimento de <b id="al-nome">Mel</b>:</p>
      <div class="caixa-alergia" id="al-texto">Shampoo com perfume.</div>
      <button class="btn-principal" style="background:var(--perigo);box-shadow:0 3px 0 #7d1a15" onclick="cienteAlergia()">Entendi, pode começar</button>
      <button class="btn-sec" onclick="fecharModal()">Voltar</button>
    </div>

    <div class="modal" id="m-pagamento" data-rf="RF11" role="dialog" aria-modal="true">
      <h2>💛 Registrar pagamento</h2>
      <p>Valor do atendimento: <b id="pg-valor">R$ 50,00</b><br>Como o cliente pagou?</p>
      <div class="formas">
        <button onclick="registrarPagamento('Pix')"><span>📱</span>Pix</button>
        <button onclick="registrarPagamento('Dinheiro')"><span>💵</span>Dinheiro</button>
        <button onclick="registrarPagamento('Cartão')"><span>💳</span>Cartão</button>
      </div>
      <button class="btn-sec" onclick="fecharModal()">Voltar</button>
    </div>

    <div class="modal" id="m-lembrete" data-rf="RF13" role="dialog" aria-modal="true">
      <h2>📲 Lembrete pelo WhatsApp</h2>
      <p>Esta é a mensagem que vai para o cliente:</p>
      <div class="msg-zap" id="lemb-texto"></div>
      <button class="btn-principal" style="background:#1F8F4E" onclick="enviarLembrete()">Enviar pelo WhatsApp</button>
      <button class="btn-sec" onclick="fecharModal()">Agora não</button>
    </div>

    <div class="modal" id="m-remarcar" data-rf="RF10 RF02" role="dialog" aria-modal="true">
      <h2>🔁 Remarcar</h2>
      <p id="rem-txt">Escolha um novo horário livre:</p>
      <div class="opc-rem" id="rem-opcoes"></div>
      <button class="btn-sec" onclick="fecharModal()">Manter como está</button>
    </div>

    <div class="modal" id="m-sem-remarcar" data-rf="RF10" role="dialog" aria-modal="true">
      <h2>⏰ Não dá mais para remarcar</h2>
      <p>Faltam menos de 2 horas para o horário da Mel. Nesse caso, a mudança só pode ser feita pela loja.</p>
      <button class="btn-principal" onclick="abrirModal('m-loja')">Falar com a loja</button>
      <button class="btn-sec" onclick="fecharModal()">Entendi</button>
    </div>

    <div class="modal" id="m-loja" role="dialog" aria-modal="true">
      <h2>📞 Falar com a loja</h2>
      <p>Banho de Cheiro – Rua das Palmeiras, 310<br>Seg. a sáb. das 8h às 18h · dom. até 17h</p>
      <p style="font-size:24px;font-weight:700">(11) 3456-7821</p>
      <button class="btn-principal" style="background:#1F8F4E" onclick="fecharModal();toast('Abrindo conversa com a loja no WhatsApp 💬')">💬 Chamar no WhatsApp</button>
      <button class="btn-sec" onclick="fecharModal()">Fechar</button>
    </div>
  </div>

  <div id="toast" role="status" aria-live="polite"></div>
</div>

<script>
  // ---------- Dados ----------
  const PRECO = {banho:{P:50,M:65,G:90}, tosa:{P:60,M:75,G:100}, banhotosa:{P:95,M:120,G:160}};
  const BLOCOS = {banho:{P:1,M:1,G:2}, tosa:{P:1,M:2,G:2}, banhotosa:{P:2,M:2,G:3}};
  const NOME_SERV = {banho:'Banho', tosa:'Tosa', banhotosa:'Banho e tosa'};
  const EMO_SERV = {banho:'🛁', tosa:'✂️', banhotosa:'🛁✂️'};
  const PORTE_TXT = {P:'pequeno', M:'médio', G:'grande'};
  const TAXI = 15;
  const ABRE = 8, FECHA = 18;
  const DIAS = [
    {id:'07', curto:'Seg', longo:'Segunda', data:'07/12'},
    {id:'08', curto:'Ter', longo:'Terça', data:'08/12'},
    {id:'09', curto:'Qua', longo:'Quarta', data:'09/12'},
    {id:'10', curto:'Qui', longo:'Quinta', data:'10/12'}
  ];
  // horas já tomadas (capacidade esgotada) por dia
  const ocupados = {
    '07':[9,10,14,15,16],
    '08':[8,10,11,12,15,16],
    '09':[13,14],
    '10':[9,16,17]
  };
  const pets = {
    mel:{nome:'Mel', artigo:'a', porte:'P', emo:'🐶'},
    bob:{nome:'Bob', artigo:'o', porte:'M', emo:'🐕'}
  };
  const st = {pet:null, serv:null, dia:'07', hora:null, taxi:false};

  // ---------- Utilidades ----------
  const $ = id => document.getElementById(id);
  const brl = v => v.toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
  const hh = h => String(h).padStart(2,'0') + ':00';
  const horasTxt = n => n === 1 ? '1 hora' : n + ' horas';
  const diaInfo = id => DIAS.find(d => d.id === id);
  let toastT;
  function toast(msg){
    const t = $('toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), 3200);
  }
  function livre(dia, h, n){
    if (h + n > FECHA) return false;
    for (let i = 0; i < n; i++) if (ocupados[dia].includes(h + i)) return false;
    return true;
  }

  // ---------- Navegação ----------
  function mostrarTela(id){
    document.querySelectorAll('.tela').forEach(t => t.classList.toggle('ativa', t.id === id));
    document.querySelectorAll('.aba').forEach(a => a.classList.toggle('ativa', a.dataset.tela === id));
    $('topo-sub').textContent = id === 't-equipe' ? 'Área da equipe' : 'Olá, Dona Lúcia! 💛';
    if (id === 't-hoje') $('ponto-hoje').classList.remove('on');
    window.scrollTo(0,0);
  }
  function irPasso(n){
    document.querySelectorAll('.passo').forEach(p => p.classList.toggle('ativo', p.id === 'passo-' + n));
    const prog = $('progresso');
    if (n === 'ok') { prog.style.display = 'none'; }
    else {
      prog.style.display = '';
      $('prog-txt').textContent = 'Pergunta ' + n + ' de 4';
      prog.querySelectorAll('.pontos span').forEach((s,i) => s.classList.toggle('on', i < n));
    }
    window.scrollTo(0,0);
  }

  // ---------- Passo 1 ----------
  function escolherPet(id){
    st.pet = id;
    const p = pets[id];
    $('eco-2').textContent = p.emo + ' ' + p.nome;
    $('p2-nome').textContent = (p.artigo === 'a' ? 'A ' : 'O ') + p.nome;
    $('p2-porte').textContent = 'porte ' + PORTE_TXT[p.porte];
    ['banho','tosa','banhotosa'].forEach(s => {
      $('pr-' + s).textContent = brl(PRECO[s][p.porte]);
      $('dur-' + s).textContent = 'Leva ' + horasTxt(BLOCOS[s][p.porte]);
    });
    irPasso(2);
  }
  function mostrarCadastro(){
    $('form-pet').hidden = false;
    $('lista-pets').style.display = 'none';
    $('pet-nome').focus();
  }
  function esconderCadastro(){
    $('form-pet').hidden = true;
    $('lista-pets').style.display = '';
    $('erro-pet').style.display = 'none';
  }
  function toggleAlergia(){
    const sim = document.querySelector('input[name=alergia]:checked').value === 'sim';
    $('campo-alergia').hidden = !sim;
  }
  $('form-pet').addEventListener('submit', e => {
    e.preventDefault();
    const nome = $('pet-nome').value.trim();
    const porteEl = document.querySelector('input[name=porte]:checked');
    if (!nome || !porteEl) { $('erro-pet').style.display = 'block'; return; }
    const raca = $('pet-raca').value.trim() || 'Sem raça definida';
    const idade = $('pet-idade').value.trim() || 'idade não informada';
    const temAl = document.querySelector('input[name=alergia]:checked').value === 'sim';
    const al = $('pet-alergia').value.trim();
    const id = 'pet' + Date.now();
    pets[id] = {nome, artigo:'', porte:porteEl.value, emo:'🐾'};
    const b = document.createElement('button');
    b.className = 'op'; b.setAttribute('data-rf','RF05');
    b.onclick = () => escolherPet(id);
    b.innerHTML = '<span class="emo">🐾</span><span><b></b><span class="sub"></span></span>';
    b.querySelector('b').textContent = nome;
    b.querySelector('.sub').textContent = raca + ' · porte ' + PORTE_TXT[porteEl.value] + ' · ' + idade + (temAl && al ? ' · alergia: ' + al : '');
    $('lista-pets').insertBefore(b, $('btn-novo-pet'));
    $('form-pet').reset(); toggleAlergia();
    esconderCadastro();
    toast(nome + ' foi cadastrado! 🐾');
    escolherPet(id);
  });

  // ---------- Passo 2 ----------
  function escolherServ(s){
    st.serv = s;
    const p = pets[st.pet];
    const n = BLOCOS[s][p.porte];
    $('eco-3').textContent = p.nome + ' · ' + NOME_SERV[s];
    $('info-duracao').innerHTML = 'Reservamos <b>' + horasTxt(n) + '</b> para ' + p.nome + ' (porte ' + PORTE_TXT[p.porte] + '). Só mostramos horários com esse tempo livre.';
    renderDias(); renderHoras();
    irPasso(3);
  }

  // ---------- Passo 3 ----------
  function renderDias(){
    const box = $('dias'); box.innerHTML = '';
    DIAS.forEach(d => {
      const b = document.createElement('button');
      b.className = 'dia' + (d.id === st.dia ? ' sel' : '');
      b.innerHTML = d.curto + '<b>' + d.data.slice(0,2) + '</b>dez';
      b.onclick = () => { st.dia = d.id; renderDias(); renderHoras(); };
      box.appendChild(b);
    });
  }
  function renderHoras(){
    const box = $('horas'); box.innerHTML = '';
    if (!st.pet || !st.serv) return;
    const n = BLOCOS[st.serv][pets[st.pet].porte];
    let algum = false;
    for (let h = ABRE; h < FECHA; h++){
      const b = document.createElement('button');
      b.className = 'hora';
      const ok = livre(st.dia, h, n);
      b.disabled = !ok;
      b.innerHTML = hh(h) + '<small>' + (ok ? 'até ' + hh(h + n) : 'ocupado') + '</small>';
      if (ok) { algum = true; b.onclick = () => escolherHora(h); }
      box.appendChild(b);
    }
    if (!algum) toast('Esse dia está cheio. Escolha outro dia 😊');
  }
  function escolherHora(h){
    st.hora = h;
    const d = diaInfo(st.dia);
    $('eco-4').textContent = d.curto + ', ' + d.data + ' às ' + hh(h);
    preencherResumo();
    irPasso(4);
  }

  // ---------- Passo 4 ----------
  function preencherResumo(){
    const p = pets[st.pet], d = diaInfo(st.dia);
    const preco = PRECO[st.serv][p.porte];
    $('r-pet').textContent = p.nome + ' (' + PORTE_TXT[p.porte] + ')';
    $('r-serv').textContent = NOME_SERV[st.serv];
    $('r-quando').textContent = d.longo + ', ' + d.data + ' às ' + hh(st.hora);
    $('r-dur').textContent = horasTxt(BLOCOS[st.serv][p.porte]);
    $('r-preco').textContent = brl(preco);
    $('r-lin-taxi').hidden = !st.taxi;
    $('r-total').textContent = brl(preco + (st.taxi ? TAXI : 0));
  }
  function alternarTaxi(){
    st.taxi = !st.taxi;
    $('btn-taxi').setAttribute('aria-pressed', st.taxi);
    preencherResumo();
    toast(st.taxi ? '🚐 Táxi dog incluído: + R$ 15,00' : 'Táxi dog retirado');
  }
  function confirmar(){
    const p = pets[st.pet];
    const n = BLOCOS[st.serv][p.porte];
    if (!livre(st.dia, st.hora, n)) {
      toast('Puxa, esse horário acabou de ser ocupado. Escolha outro, por favor.');
      renderHoras(); irPasso(3); return;
    }
    for (let i = 0; i < n; i++) ocupados[st.dia].push(st.hora + i);
    const d = diaInfo(st.dia);
    const total = PRECO[st.serv][p.porte] + (st.taxi ? TAXI : 0);
    const quando = d.longo + ', ' + d.data + ' às ' + hh(st.hora);
    $('ok-txt').textContent = p.nome + ' está marcad' + (p.artigo === 'o' ? 'o' : 'a') + ' para ' + quando + (st.taxi ? '. Vamos buscar de táxi dog 🚐' : '.');
    $('ok-total').textContent = brl(total);

    const li = document.createElement('li');
    li.className = 'ag-cli';
    li.dataset.dia = st.dia; li.dataset.hora = st.hora; li.dataset.serv = st.serv;
    li.dataset.porte = p.porte; li.dataset.pet = p.nome;
    li.innerHTML = '<div class="cab"><span class="emo"></span><div><b></b> · <span class="srv"></span><span class="novo">Novo</span><br><span class="quando"></span><br><span class="sub"></span></div></div>' +
      '<button class="btn-sec" data-rf="RF10">Remarcar</button>';
    li.querySelector('.emo').textContent = EMO_SERV[st.serv];
    li.querySelector('b').textContent = p.nome;
    li.querySelector('.srv').textContent = NOME_SERV[st.serv];
    li.querySelector('.quando').textContent = quando;
    li.querySelector('.sub').textContent = 'Pagamento na retirada: ' + brl(total) + (st.taxi ? ' (com táxi dog)' : '');
    li.querySelector('button').onclick = function(){ abrirRemarcar(this); };
    $('lista-meus').prepend(li);

    irPasso('ok');
  }
  function recomecar(){
    st.pet = null; st.serv = null; st.hora = null; st.taxi = false; st.dia = '07';
    $('btn-taxi').setAttribute('aria-pressed','false');
    irPasso(1);
  }

  // ---------- Remarcar ----------
  let remAtual = null;
  function abrirRemarcar(btn){
    const item = btn.closest('.ag-cli');
    if (item.dataset.bloqueado) { abrirModal('m-sem-remarcar'); return; }
    remAtual = item;
    const n = BLOCOS[item.dataset.serv][item.dataset.porte];
    $('rem-txt').textContent = 'Horários livres para ' + item.dataset.pet + ' (' + horasTxt(n) + '):';
    const box = $('rem-opcoes'); box.innerHTML = '';
    let c = 0;
    for (const d of DIAS){
      for (let h = ABRE; h < FECHA && c < 6; h++){
        if (livre(d.id, h, n)){
          const b = document.createElement('button');
          b.textContent = d.curto + ', ' + d.data + ' às ' + hh(h);
          b.onclick = () => confirmarRemarcar(d.id, h, n);
          box.appendChild(b); c++;
        }
      }
    }
    abrirModal('m-remarcar');
  }
  function confirmarRemarcar(dia, h, n){
    const it = remAtual;
    const velhoDia = it.dataset.dia, velhaH = +it.dataset.hora;
    for (let i = 0; i < n; i++){
      ocupados[velhoDia] = ocupados[velhoDia].filter(x => x !== velhaH + i);
    }
    for (let i = 0; i < n; i++) ocupados[dia].push(h + i);
    it.dataset.dia = dia; it.dataset.hora = h;
    const d = diaInfo(dia);
    it.querySelector('.quando').textContent = d.longo + ', ' + d.data + ' às ' + hh(h);
    fecharModal();
    toast('Remarcado para ' + d.longo + ', ' + d.data + ' às ' + hh(h) + ' ✅');
    if (st.serv) renderHoras();
  }

  // ---------- Meu pet hoje ----------
  let melPronta = false;
  function atualizarHoje(){
    if (!melPronta) toast('A Mel ainda está sendo cuidada. Avisamos você aqui 💛');
  }
  function marcarMelPronta(){
    melPronta = true;
    $('hoje-cuidando').hidden = true;
    $('hoje-pronto').hidden = false;
    $('ponto-hoje').classList.add('on');
  }
  function aCaminho(btn){
    btn.textContent = '👍 A loja já sabe que você está vindo';
    btn.disabled = true;
    toast('Avisamos a loja que você está a caminho 🚗');
  }

  // ---------- Equipe: agenda ----------
  let cardAtual = null;
  const ETAPAS = {
    aguardando:{rot:'Aguardando', cls:'', btn:'Começar atendimento', amarelo:false},
    atendimento:{rot:'Em atendimento', cls:'atendimento', btn:'Avisar: pronto para buscar', amarelo:true},
    pronto:{rot:'Pronto para buscar', cls:'pronto', btn:'Registrar pagamento e entrega', amarelo:false},
    entregue:{rot:'Pago e entregue', cls:'entregue', btn:'', amarelo:false}
  };
  function setEtapa(card, etapa, extra){
    card.dataset.etapa = etapa;
    const e = ETAPAS[etapa];
    const et = card.querySelector('.etiqueta');
    et.className = 'etiqueta ' + e.cls;
    et.textContent = e.rot + (extra ? ' (' + extra + ')' : '');
    const b = card.querySelector('.btn-acao');
    if (!e.btn) { b.remove(); return; }
    b.textContent = e.btn;
    b.classList.toggle('amarelo', e.amarelo);
  }
  function avancar(btn){
    const card = btn.closest('.card-ag');
    cardAtual = card;
    const etapa = card.dataset.etapa;
    if (etapa === 'aguardando'){
      if (card.dataset.alergia){
        $('al-nome').textContent = card.dataset.nome;
        $('al-texto').textContent = '🚫 ' + card.dataset.alergia;
        abrirModal('m-alergia');
        return;
      }
      setEtapa(card, 'atendimento'); toast('Atendimento iniciado 🛁');
    } else if (etapa === 'atendimento'){
      setEtapa(card, 'pronto');
      toast('Dono avisado: pronto para buscar ✨');
      if (card.dataset.pet === 'mel') marcarMelPronta();
    } else if (etapa === 'pronto'){
      $('pg-valor').textContent = brl(+card.dataset.valor);
      abrirModal('m-pagamento');
    }
  }
  function cienteAlergia(){
    fecharModal();
    setEtapa(cardAtual, 'atendimento');
    toast('Atendimento iniciado com cuidado especial ⚠️');
  }
  function registrarPagamento(forma){
    fecharModal();
    setEtapa(cardAtual, 'entregue', forma);
    toast('Pagamento em ' + forma + ' registrado ✅');
  }

  // ---------- Equipe: lembretes ----------
  let lembAtual = null;
  function mostrarPainel(id, btn){
    document.querySelectorAll('.painel').forEach(p => p.classList.toggle('ativo', p.id === id));
    document.querySelectorAll('.subaba').forEach(b => b.classList.toggle('ativa', b === btn));
  }
  function textoLembrete(d){
    return 'Olá, ' + d.nome + '! 🐾 Aqui é a Carla, do Banho de Cheiro.\n\nLembrete: ' + d.pet + ' tem ' + d.serv +
      ' amanhã, segunda (07/12), às ' + d.hora + '.\n\nResponda SIM para confirmar. Se não tivermos resposta até as 18h de hoje, o horário será liberado para outro cliente.';
  }
  function prepararLembrete(btn){
    lembAtual = btn.closest('.lemb');
    $('lemb-texto').textContent = textoLembrete(lembAtual.dataset);
    abrirModal('m-lembrete');
  }
  function setLemb(li, s){
    li.dataset.st = s;
    const txt = {pendente:'Lembrete ainda não enviado', enviado:'Enviado · aguardando resposta ⏳', confirmado:'Confirmou presença ✅', liberado:'Não confirmou · horário liberado 🔓'};
    li.querySelector('.st').textContent = txt[s];
    li.querySelector('.a-enviar').hidden = s !== 'pendente';
    li.querySelector('.a-resp').hidden = s !== 'enviado';
  }
  function enviarLembrete(){
    setLemb(lembAtual, 'enviado');
    fecharModal();
    toast('Lembrete enviado para ' + lembAtual.dataset.nome + ' 📲');
  }
  function enviarTodos(){
    const pend = [...document.querySelectorAll('.lemb[data-st="pendente"]')];
    if (!pend.length) { toast('Todos os lembretes de amanhã já foram enviados 👍'); return; }
    pend.forEach(li => setLemb(li, 'enviado'));
    toast(pend.length + ' lembrete(s) enviados pelo WhatsApp 📲');
  }
  function confirmouLemb(btn){
    const li = btn.closest('.lemb');
    setLemb(li, 'confirmado');
    toast(li.dataset.nome + ' confirmou presença ✅');
  }
  function liberar(btn){
    const li = btn.closest('.lemb');
    const hs = li.dataset.horas.split(' ').map(Number);
    ocupados['07'] = ocupados['07'].filter(h => !hs.includes(h));
    setLemb(li, 'liberado');
    toast('Horário das ' + li.dataset.hora + ' liberado para outros clientes 🔓');
    if (st.serv && st.dia === '07') renderHoras();
  }

  // ---------- Janelas ----------
  function abrirModal(id){
    document.querySelectorAll('.modal').forEach(m => m.classList.toggle('aberto', m.id === id));
    $('fundo-modal').classList.add('aberto');
  }
  function fecharModal(){
    $('fundo-modal').classList.remove('aberto');
    document.querySelectorAll('.modal').forEach(m => m.classList.remove('aberto'));
  }
  document.addEventListener('keydown', e => { if (e.key === 'Escape') fecharModal(); });

  irPasso(1);
</script>
</body>
</html>
```
