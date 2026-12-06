# Chamada à IA: 2-designer-v1-opcao-B

- Provedor: Claude Code
- Modelo: claude-opus-5-5
- Quando: 2026-12-06T20:08:30
- Duração: 344.1 s
- Motivo de parada: STOP
- Tokens: {"input_tokens": 2, "cache_creation_input_tokens": 390, "cache_read_input_tokens": 4885, "output_tokens": 41169, "output_tokens_details": {"thinking_tokens": 11915}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 390, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 41169, "cache_read_input_tokens": 4885, "cache_creation_input_tokens": 390, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 390}, "type": "message"}], "speed": "standard", "fallback_credit": null}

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
    "id": "B",
    "nome": "Completa",
    "conceito": "Portal web com área do cliente (identificado pelo celular) e painel da equipe. Cliente agenda, adiciona táxi dog, remarca/cancela, acompanha linha do tempo do atendimento com foto final e vê saldo do pacote. Lembretes automáticos de véspera e de 20 dias sem banho. Painel com agenda do dia, controle de pacotes e faturamento mensal.",
    "estilo_visual": "Alegre e acolhedor: lilás (#8E6CCF) como cor principal, rosa-claro (#F7D6E6) nos destaques e fundo creme (#FFF9F2); ícones de patinhas, cantos arredondados e fonte arredondada (tipo Nunito).",
    "telas": [
      "Área do cliente: meus pets, pacote e próximos agendamentos",
      "Agendamento com táxi dog e preço por porte",
      "Acompanhamento do atendimento com etapas e foto final",
      "Painel da equipe: agenda do dia, pacotes e faturamento do mês"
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
      "id": "RF09",
      "descricao": "O sistema deve permitir que a equipe envie ao cliente uma foto do animal ao final do atendimento.",
      "prioridade": "Could"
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
      "id": "RF12",
      "descricao": "O sistema deve controlar o saldo do pacote mensal de quatro banhos, descontando um banho a cada atendimento realizado.",
      "prioridade": "Should"
    },
    {
      "id": "RF13",
      "descricao": "O sistema deve enviar um lembrete pelo WhatsApp um dia antes do horário marcado.",
      "prioridade": "Should"
    },
    {
      "id": "RF14",
      "descricao": "O sistema deve enviar ao cliente um lembrete quando o animal completar vinte dias sem banho.",
      "prioridade": "Could"
    },
    {
      "id": "RF15",
      "descricao": "O sistema deve exibir à equipe a agenda do dia com cliente, animal, horário, tipo de serviço e observações de cada atendimento.",
      "prioridade": "Must"
    },
    {
      "id": "RF16",
      "descricao": "O sistema deve exibir à dona o valor total recebido no mês corrente.",
      "prioridade": "Could"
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
      "interpretacao_adotada": "Linha do tempo com etapas (chegou, no banho, secando, pronto) atualizadas pela equipe"
    },
    {
      "ponto_ambiguo": "Mas não dá pra ficar mandando foto de todo mundo, né.",
      "problema": "Ela gosta de mandar foto no final, mas diz que não consegue fazer isso para todos. Não está claro se a foto é opcional, para alguns clientes ou se deveria ser automatizada.",
      "interpretacao_adotada": "Foto opcional: a equipe envia quando puder, com um toque"
    },
    {
      "ponto_ambiguo": "Se cancelar em cima da hora eu perco o horário.",
      "problema": "A regra de duas horas foi dita para remarcação. Não está definido se o cliente pode cancelar pelo sistema, com qual antecedência e se há alguma consequência.",
      "interpretacao_adotada": "Cancelamento livre até duas horas antes; depois disso só falando com a loja"
    },
    {
      "ponto_ambiguo": "Mas tem gente que marca e não aparece.",
      "problema": "Juninho levantou o problema das faltas, mas a Carla descartou o pagamento antecipado \"pelo menos no começo\". Não está definido se o sistema deve fazer algo contra faltas.",
      "interpretacao_adotada": "Registrar faltas no histórico do cliente para a Carla decidir"
    },
    {
      "ponto_ambiguo": "Lembrar um dia antes, porque muita gente esquece.",
      "problema": "Não foi definido por qual canal o lembrete chega ao cliente, o que influencia custo e complexidade.",
      "interpretacao_adotada": "Mensagem automática no WhatsApp"
    },
    {
      "ponto_ambiguo": "Tenho o pacote mensal: quatro banhos por cento e sessenta reais.",
      "problema": "O preço avulso varia pelo porte, mas o pacote tem preço único. Também não está claro se os banhos não usados expiram no fim do mês e se a tosa entra no pacote.",
      "interpretacao_adotada": "Preço único, banhos expiram ao fim de cada mês"
    },
    {
      "ponto_ambiguo": "um banho de shih-tzu leva quarenta minutos e o de um golden leva quase duas horas",
      "problema": "Só foram informados os tempos de banho para porte pequeno e grande. Faltam os tempos do porte médio, da tosa e da combinação banho e tosa, além de quantos animais podem ser atendidos ao mesmo tempo.",
      "interpretacao_adotada": "Tempos fixos por serviço e porte, mais de um animal simultâneo (um por profissional)"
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
<title>Banho de Cheiro – Agenda</title>
<style>
  :root{
    --lilas:#8E6CCF; --lilas-esc:#6B4CAB; --lilas-claro:#EEE6FA;
    --rosa:#F7D6E6; --rosa-esc:#E9A9C8; --creme:#FFF9F2;
    --texto:#3B2D50; --suave:#76688A; --verde:#3FA36B; --verde-claro:#E2F5EA;
    --vermelho:#D2394B; --vermelho-claro:#FDE3E6; --amarelo:#FFF1C9;
    --raio:20px;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html,body{background:var(--creme);color:var(--texto)}
  body{
    font-family:"Nunito","Quicksand","Varela Round",ui-rounded,"Segoe UI Rounded","Segoe UI",system-ui,sans-serif;
    font-size:17px;line-height:1.45;min-height:100vh;
  }
  #app{max-width:480px;margin:0 auto;min-height:100vh;position:relative;padding-bottom:92px;background:var(--creme)}
  button,input,select,textarea{font:inherit;color:inherit}
  button{cursor:pointer;border:none;background:none}

  /* Topo */
  .topo{
    background:var(--lilas);color:#fff;padding:18px 20px 22px;border-radius:0 0 28px 28px;
    position:sticky;top:0;z-index:20;box-shadow:0 4px 14px rgba(110,76,171,.25)
  }
  .marca{font-size:21px;font-weight:800;display:flex;align-items:center;gap:8px}
  .topo .sub{font-size:16px;opacity:.95;margin-top:2px}

  main{padding:18px 16px}
  .tela{display:none;animation:surge .25s ease}
  .tela.ativa{display:block}
  @keyframes surge{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}

  h2{font-size:20px;font-weight:800;margin:22px 0 10px;display:flex;align-items:center;gap:8px}
  h2:first-child{margin-top:4px}
  .card{background:#fff;border-radius:var(--raio);padding:16px;box-shadow:0 2px 10px rgba(80,50,120,.08);margin-bottom:12px}
  .card.rosa{background:var(--rosa)}
  .card.lilas{background:var(--lilas-claro)}
  .linha{display:flex;align-items:center;justify-content:space-between;gap:10px}
  .peq{font-size:16px;color:var(--suave)}
  .chip{display:inline-block;font-size:16px;font-weight:700;padding:3px 12px;border-radius:999px;background:var(--lilas-claro);color:var(--lilas-esc)}
  .chip.verde{background:var(--verde-claro);color:var(--verde)}
  .chip.vermelho{background:var(--vermelho-claro);color:var(--vermelho)}
  .chip.amarelo{background:var(--amarelo);color:#8A6200}
  .chip.cinza{background:#EEE;color:#666}

  .btn{
    display:inline-flex;align-items:center;justify-content:center;gap:8px;
    min-height:50px;padding:12px 18px;border-radius:16px;font-weight:800;font-size:17px;
    background:var(--lilas);color:#fff;transition:transform .1s, background .2s
  }
  .btn:active{transform:scale(.97)}
  .btn.cheio{width:100%}
  .btn.claro{background:var(--lilas-claro);color:var(--lilas-esc)}
  .btn.rosa{background:var(--rosa);color:#8B2F5E}
  .btn.borda{background:#fff;border:2px solid var(--lilas);color:var(--lilas-esc)}
  .btn.verde{background:var(--verde)}
  .btn.vermelho{background:var(--vermelho)}
  .btn.travado{background:#EEE;color:#888}
  .btn.grande{min-height:60px;font-size:19px;border-radius:20px}
  .btn.mini{min-height:44px;padding:8px 14px;font-size:16px;border-radius:14px}
  .botoes{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
  .botoes .btn{flex:1}

  /* Pets */
  .pet{display:flex;gap:14px;align-items:center}
  .avatar{width:58px;height:58px;border-radius:50%;background:var(--rosa);display:flex;align-items:center;justify-content:center;font-size:32px;flex-shrink:0}
  .pet h3{font-size:19px}
  .alergia-tag{display:inline-block;margin-top:4px;background:var(--vermelho-claro);color:var(--vermelho);font-weight:700;font-size:16px;padding:3px 10px;border-radius:10px}
  .ok-tag{display:inline-block;margin-top:4px;background:var(--verde-claro);color:var(--verde);font-weight:700;font-size:16px;padding:3px 10px;border-radius:10px}

  /* Pacote */
  .patas{display:flex;gap:10px;margin:10px 0 6px}
  .patas span{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px;background:#fff;border:2px dashed var(--rosa-esc);filter:grayscale(1);opacity:.5}
  .patas span.cheia{background:#fff;border:2px solid var(--lilas);filter:none;opacity:1}

  /* WhatsApp */
  .zap{background:#E7F8DC;border-radius:4px 16px 16px 16px;padding:10px 14px;margin-top:10px;font-size:16px;position:relative}
  .zap small{display:block;text-align:right;color:#6d8a5f;font-size:16px}

  /* Passos */
  .passos{display:flex;gap:6px;margin-bottom:6px}
  .passos div{flex:1;height:8px;border-radius:8px;background:var(--lilas-claro)}
  .passos div.on{background:var(--lilas)}
  .passo-txt{font-size:16px;color:var(--suave);margin-bottom:6px;font-weight:700}
  .passo{display:none}
  .passo.ativo{display:block;animation:surge .25s}

  .opts{display:grid;gap:10px}
  .opt{
    width:100%;text-align:left;background:#fff;border:3px solid transparent;border-radius:18px;padding:14px 16px;
    box-shadow:0 2px 8px rgba(80,50,120,.08);display:flex;align-items:center;gap:12px;font-size:17px
  }
  .opt.sel{border-color:var(--lilas);background:#FBF8FF}
  .opt .grow{flex:1}
  .opt b{font-size:18px}
  .opt .preco{font-weight:800;color:var(--lilas-esc);font-size:19px;white-space:nowrap}
  .opt.desab{opacity:.5}

  table.precos{width:100%;border-collapse:collapse;font-size:16px;margin-top:8px}
  table.precos th,table.precos td{padding:8px 4px;text-align:center;border-bottom:1px solid #F0E8F8}
  table.precos th:first-child,table.precos td:first-child{text-align:left}
  details summary{cursor:pointer;font-weight:800;color:var(--lilas-esc);font-size:17px}

  .dias{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px}
  .dia{flex:0 0 auto;min-width:72px;background:#fff;border-radius:16px;padding:10px 8px;text-align:center;border:3px solid transparent;box-shadow:0 2px 8px rgba(80,50,120,.08);font-size:16px}
  .dia b{display:block;font-size:20px}
  .dia.sel{border-color:var(--lilas);background:#FBF8FF}
  .slots{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:10px}
  .slot{background:#fff;border-radius:14px;padding:10px 4px;border:3px solid var(--lilas-claro);font-weight:800;font-size:18px;text-align:center}
  .slot span{display:block;font-size:16px;font-weight:600;color:var(--verde)}
  .slot.sel{border-color:var(--lilas);background:var(--lilas);color:#fff}
  .slot.sel span{color:#fff}
  .slot:disabled{background:#F3F0F5;border-color:#F3F0F5;color:#AAA;text-decoration:line-through;cursor:not-allowed}
  .slot:disabled span{color:#B07A86;text-decoration:none}

  .info{background:var(--amarelo);border-radius:14px;padding:12px 14px;font-size:16px;margin-top:12px}
  .info.lilas{background:var(--lilas-claro)}
  .info.verde{background:var(--verde-claro)}

  .toggle-card{display:flex;align-items:center;gap:12px;width:100%;text-align:left}
  .chave{width:60px;height:34px;border-radius:999px;background:#D9D2E3;position:relative;flex-shrink:0;transition:background .2s}
  .chave::after{content:"";position:absolute;top:4px;left:4px;width:26px;height:26px;border-radius:50%;background:#fff;transition:left .2s;box-shadow:0 1px 3px rgba(0,0,0,.2)}
  .chave.on{background:var(--lilas)}
  .chave.on::after{left:30px}

  label.campo{display:block;font-weight:700;margin:12px 0 4px;font-size:17px}
  input[type=text],input[type=tel],input[type=number],select,textarea{
    width:100%;font-size:17px;padding:12px 14px;border-radius:14px;border:2px solid #E4DBF0;background:#fff;min-height:50px
  }
  input:focus,select:focus,textarea:focus{outline:none;border-color:var(--lilas)}
  textarea{min-height:80px;resize:vertical}

  .resumo div{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px dashed #E8DFF3}
  .resumo div span:last-child{font-weight:700;text-align:right}
  .total{display:flex;justify-content:space-between;font-size:22px;font-weight:800;margin-top:10px;color:var(--lilas-esc)}

  .rodape-passos{display:flex;gap:10px;margin-top:18px}
  .rodape-passos .btn{flex:1}

  /* Timeline */
  .timeline{list-style:none;position:relative;margin:8px 0 4px 6px}
  .timeline li{position:relative;padding:0 0 22px 56px;min-height:58px}
  .timeline li::before{content:"";position:absolute;left:21px;top:44px;bottom:-2px;width:4px;background:#E6DEF1;border-radius:4px}
  .timeline li:last-child::before{display:none}
  .timeline .bola{position:absolute;left:0;top:0;width:46px;height:46px;border-radius:50%;background:#F1ECF6;display:flex;align-items:center;justify-content:center;font-size:22px;filter:grayscale(1);opacity:.6}
  .timeline li.feito .bola{background:var(--lilas-claro);filter:none;opacity:1}
  .timeline li.feito::before{background:var(--lilas)}
  .timeline li.atual .bola{background:var(--lilas);filter:none;opacity:1;box-shadow:0 0 0 6px rgba(142,108,207,.25);animation:pulsa 1.6s infinite}
  @keyframes pulsa{50%{box-shadow:0 0 0 11px rgba(142,108,207,.08)}}
  .timeline b{font-size:18px;display:block;padding-top:2px}
  .timeline li:not(.feito):not(.atual) b{color:#A99DB8}
  .foto-box{border:3px dashed var(--rosa-esc);border-radius:var(--raio);padding:22px;text-align:center;color:var(--suave);background:#fff}
  .foto-final svg{width:100%;max-width:300px;border-radius:20px;display:block;margin:0 auto}

  /* Painel */
  .subabas{display:flex;background:#fff;border-radius:16px;padding:5px;gap:4px;box-shadow:0 2px 8px rgba(80,50,120,.08);margin-bottom:14px}
  .subabas button{flex:1;padding:10px 4px;border-radius:12px;font-weight:800;font-size:16px;color:var(--suave);min-height:46px}
  .subabas button.ativa{background:var(--lilas);color:#fff}
  .sub{display:none}
  .sub.ativa{display:block;animation:surge .25s}
  .atd{background:#fff;border-radius:var(--raio);padding:14px 16px;margin-bottom:12px;box-shadow:0 2px 10px rgba(80,50,120,.08);border-left:7px solid var(--lilas-claro)}
  .atd.tem-alergia{border-left-color:var(--vermelho)}
  .atd.st-pago{opacity:.75}
  .atd.st-falta{opacity:.6}
  .atd .hora{font-weight:800;font-size:18px;color:var(--lilas-esc)}
  .atd h3{font-size:19px;margin-top:4px}
  .atd h3 small{font-weight:600;color:var(--suave);font-size:16px}
  .atd p{font-size:16px;margin-top:2px}
  .alerta{background:var(--vermelho);color:#fff;border-radius:12px;padding:8px 12px;font-weight:800;font-size:16px;margin-top:8px;display:flex;gap:8px;align-items:flex-start}
  .obs{background:var(--creme);border-radius:10px;padding:6px 10px;margin-top:6px}
  .etapas{display:none;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:10px;width:100%}
  .etapas button{background:#F3EEF9;border-radius:12px;padding:8px 2px;font-size:16px;font-weight:700;color:var(--suave);min-height:56px;line-height:1.15}
  .etapas button.on{background:var(--lilas);color:#fff}
  .acoes{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
  .acoes .btn{flex:1 1 auto}

  .grande-num{font-size:38px;font-weight:900;color:var(--lilas-esc);line-height:1.1}
  .lista-simples{list-style:none}
  .lista-simples li{padding:10px 0;border-bottom:1px dashed #E8DFF3;font-size:16px;display:flex;justify-content:space-between;gap:10px}
  .lista-simples li:last-child{border-bottom:none}
  .barra{height:12px;background:#F1ECF6;border-radius:12px;overflow:hidden;margin-top:6px}
  .barra div{height:100%;background:var(--lilas);border-radius:12px;transition:width .4s}

  /* Abas inferiores */
  .abas{
    position:fixed;bottom:0;left:50%;transform:translateX(-50%);width:100%;max-width:480px;
    background:#fff;display:flex;padding:8px 6px calc(8px + env(safe-area-inset-bottom));
    border-radius:24px 24px 0 0;box-shadow:0 -4px 16px rgba(80,50,120,.12);z-index:30
  }
  .abas button{flex:1;display:flex;flex-direction:column;align-items:center;font-size:16px;font-weight:700;color:var(--suave);padding:6px 2px;border-radius:14px}
  .abas button span{font-size:24px;line-height:1.1}
  .abas button.ativa{color:var(--lilas-esc);background:var(--lilas-claro)}

  /* Modais */
  .modal{position:fixed;inset:0;background:rgba(43,26,66,.55);display:none;align-items:flex-end;justify-content:center;z-index:50}
  .modal.aberto{display:flex;animation:fundo .2s}
  @keyframes fundo{from{opacity:0}}
  .janela{background:var(--creme);width:100%;max-width:480px;border-radius:28px 28px 0 0;padding:22px 18px 26px;max-height:90vh;overflow-y:auto;animation:sobe .25s ease}
  @keyframes sobe{from{transform:translateY(40px)}}
  .janela h3{font-size:21px;margin-bottom:8px}
  .janela.perigo{background:#fff;border-top:10px solid var(--vermelho)}
  .icone-grande{font-size:52px;text-align:center}

  .toast{
    position:fixed;left:50%;bottom:104px;transform:translateX(-50%) translateY(20px);
    background:var(--texto);color:#fff;padding:14px 18px;border-radius:16px;font-size:16px;font-weight:700;
    width:calc(100% - 32px);max-width:440px;opacity:0;pointer-events:none;transition:all .25s;z-index:60;text-align:center
  }
  .toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
  .escondido{display:none !important}
</style>
</head>
<body>
<div id="app">

  <header class="topo" data-rf="RNF01">
    <div class="marca">🐾 Banho de Cheiro</div>
    <div class="sub" id="topoSub">Olá, Patrícia! 💜</div>
  </header>

  <main>
    <!-- ================= ÁREA DO CLIENTE ================= -->
    <section id="tela-inicio" class="tela ativa">

      <div class="card lilas" data-rf="RNF01">
        <div class="linha">
          <div>
            <b>Patrícia Souza</b>
            <div class="peq">Entrou pelo celular (11) 98765-4321</div>
          </div>
          <span style="font-size:30px">🐶</span>
        </div>
      </div>

      <div class="card rosa" data-rf="RF14">
        <div style="font-size:18px;font-weight:800">🛁 Faz 22 dias que o Thor não toma banho</div>
        <p class="peq" style="color:#7a4762">Mandamos esse aviso no seu WhatsApp também. Que tal deixar ele cheirosinho?</p>
        <button class="btn rosa cheio" style="margin-top:10px;background:#fff" id="btnAgendarThor">Agendar banho do Thor</button>
      </div>

      <h2>📅 Próximos horários</h2>
      <div id="listaAgend" data-rf="RF10">
        <div class="card" data-id="mel-hoje">
          <div class="linha">
            <span class="chip">Hoje · 09:00</span>
            <span class="chip amarelo" id="statusHomeMel">Secando 💨</span>
          </div>
          <h3 style="margin-top:8px;font-size:19px">Mel · Banho</h3>
          <div class="peq">Com a Carla · usa o pacote do mês</div>
          <div class="botoes">
            <button class="btn" data-ir="acompanhar" data-rf="RF08">👀 Ver como está</button>
          </div>
          <div class="botoes">
            <button class="btn travado mini js-bloqueado" data-rf="RF10">🔒 Remarcar</button>
            <button class="btn travado mini js-bloqueado" data-rf="RF10">🔒 Cancelar</button>
          </div>
          <p class="peq" style="margin-top:6px">Falta menos de 2 horas: para mudar, fale com a loja.</p>
        </div>

        <div class="card" data-id="mel-sab">
          <div class="linha">
            <span class="chip quando">Sáb, 12/12 · 10:00</span>
            <span class="chip verde">Confirmado</span>
          </div>
          <h3 style="margin-top:8px;font-size:19px">Mel · Banho</h3>
          <div class="peq">Usa o pacote do mês · pagamento na retirada</div>
          <div class="botoes">
            <button class="btn claro mini js-remarcar" data-rf="RF10">🔁 Remarcar</button>
            <button class="btn borda mini js-cancelar" data-rf="RF10">✖ Cancelar</button>
          </div>
          <p class="peq" style="margin-top:6px">Você pode remarcar ou cancelar até 2 horas antes.</p>
        </div>
      </div>

      <h2>🐾 Meus pets</h2>
      <div id="listaPets" data-rf="RF05">
        <div class="card pet">
          <div class="avatar">🐶</div>
          <div>
            <h3>Mel</h3>
            <div class="peq">Shih-tzu · Pequeno · 4 anos</div>
            <span class="alergia-tag">⚠️ Alergia: shampoo com perfume</span>
          </div>
        </div>
        <div class="card pet">
          <div class="avatar">🐕</div>
          <div>
            <h3>Thor</h3>
            <div class="peq">Golden Retriever · Grande · 6 anos</div>
            <span class="ok-tag">✓ Sem alergias</span>
          </div>
        </div>
      </div>
      <button class="btn borda cheio" id="btnNovoPet" data-rf="RF05">➕ Cadastrar outro pet</button>

      <h2>🎁 Pacote do mês</h2>
      <div class="card" data-rf="RF12">
        <div class="linha">
          <b>Pacote da Mel · dezembro</b>
          <span class="chip">4 banhos · R$ 160</span>
        </div>
        <div class="patas" id="patasPacote">
          <span class="cheia">🐾</span><span class="cheia">🐾</span><span>🐾</span><span>🐾</span>
        </div>
        <div style="font-size:18px">Restam <b data-saldo="Patrícia Souza">2</b> de 4 banhos</div>
        <p class="peq">Os banhos não usados vencem em 31/12. A tosa não entra no pacote.</p>
      </div>

      <h2>💬 Avisos no WhatsApp</h2>
      <div class="card" data-rf="RF13">
        <div class="linha">
          <b>Lembrete um dia antes</b>
          <span class="chip verde">Ativado</span>
        </div>
        <div class="zap">
          Oi, Patrícia! 🐾 Amanhã, sábado, às 10:00 a Mel tem banho no Banho de Cheiro. Responda 1 para confirmar ou 2 para remarcar.
          <small>sex 19:00 ✓✓</small>
        </div>
      </div>

      <button class="btn grande cheio" data-ir="agendar" data-rf="RF01" style="margin-top:10px">📅 Agendar banho ou tosa</button>
    </section>

    <!-- ================= AGENDAMENTO ================= -->
    <section id="tela-agendar" class="tela" data-rf="RF01">
      <div data-rf="RNF02">
        <div class="passos" id="barraPassos"><div class="on"></div><div></div><div></div><div></div></div>
        <div class="passo-txt" id="passoTxt">Etapa 1 de 4 · Pet e serviço</div>
      </div>

      <!-- Passo 1 -->
      <div class="passo ativo" id="p1">
        <h2>Para quem é?</h2>
        <div class="opts" id="optPets">
          <button class="opt" data-pet="Mel" data-porte="P"><span class="avatar" style="width:46px;height:46px;font-size:24px">🐶</span><span class="grow"><b>Mel</b><br><span class="peq">Shih-tzu · pequeno</span></span></button>
          <button class="opt" data-pet="Thor" data-porte="G"><span class="avatar" style="width:46px;height:46px;font-size:24px">🐕</span><span class="grow"><b>Thor</b><br><span class="peq">Golden · grande</span></span></button>
        </div>

        <h2>Qual serviço?</h2>
        <p class="peq" id="dicaPorte">Escolha o pet para ver o preço certo para o tamanho dele.</p>
        <div class="opts" id="optServ">
          <button class="opt serv" data-serv="banho" data-rf="RF04 RF03"><span style="font-size:28px">🛁</span><span class="grow"><b>Banho</b><br><span class="peq dur">Tempo: —</span></span><span class="preco">—</span></button>
          <button class="opt serv" data-serv="tosa" data-rf="RF04 RF03"><span style="font-size:28px">✂️</span><span class="grow"><b>Tosa</b><br><span class="peq dur">Tempo: —</span></span><span class="preco">—</span></button>
          <button class="opt serv" data-serv="combo" data-rf="RF04 RF03"><span style="font-size:28px">🛁✂️</span><span class="grow"><b>Banho e tosa</b><br><span class="peq dur">Tempo: —</span></span><span class="preco">—</span></button>
        </div>

        <div class="card" style="margin-top:14px" data-rf="RF04">
          <details>
            <summary>Ver tabela de preços por tamanho</summary>
            <table class="precos">
              <tr><th></th><th>Pequeno</th><th>Médio</th><th>Grande</th></tr>
              <tr><td>Banho</td><td>R$ 45</td><td>R$ 60</td><td>R$ 85</td></tr>
              <tr><td>Tosa</td><td>R$ 60</td><td>R$ 75</td><td>R$ 100</td></tr>
              <tr><td>Banho e tosa</td><td>R$ 90</td><td>R$ 115</td><td>R$ 150</td></tr>
            </table>
          </details>
        </div>
      </div>

      <!-- Passo 2 -->
      <div class="passo" id="p2">
        <h2>Escolha o dia</h2>
        <div class="dias" id="dias">
          <button class="dia" data-dia="09/12" data-txt="Qua, 09/12">Qua<b>09</b>dez</button>
          <button class="dia" data-dia="10/12" data-txt="Qui, 10/12">Qui<b>10</b>dez</button>
          <button class="dia" data-dia="11/12" data-txt="Sex, 11/12">Sex<b>11</b>dez</button>
          <button class="dia" data-dia="12/12" data-txt="Sáb, 12/12">Sáb<b>12</b>dez</button>
          <button class="dia" data-dia="15/12" data-txt="Ter, 15/12">Ter<b>15</b>dez</button>
        </div>
        <h2>Horários livres</h2>
        <div class="slots" id="slots" data-rf="RF01 RF02">
          <button class="slot" data-h="08:00">08:00<span>Livre</span></button>
          <button class="slot" data-h="09:00">09:00<span>Livre</span></button>
          <button class="slot" data-h="10:00">10:00<span>Livre</span></button>
          <button class="slot" data-h="11:00">11:00<span>Livre</span></button>
          <button class="slot" data-h="13:00">13:00<span>Livre</span></button>
          <button class="slot" data-h="14:00">14:00<span>Livre</span></button>
          <button class="slot" data-h="15:00">15:00<span>Livre</span></button>
          <button class="slot" data-h="16:00">16:00<span>Livre</span></button>
          <button class="slot" data-h="17:00">17:00<span>Livre</span></button>
        </div>
        <div class="info lilas" id="infoDur" data-rf="RF03">⏱️ —</div>
        <p class="peq" style="margin-top:8px" data-rf="RF02">Horário riscado = já está lotado (todos os profissionais ocupados) ou o serviço não cabe antes de fecharmos, às 18:00.</p>
      </div>

      <!-- Passo 3 -->
      <div class="passo" id="p3">
        <h2>🚕 Leva e traz</h2>
        <div class="card" data-rf="RF07">
          <button class="toggle-card" id="toggleTaxi">
            <span class="grow" style="flex:1">
              <b style="font-size:18px">Quero o táxi dog</b><br>
              <span class="peq">A gente busca e leva seu pet em casa. <b style="color:var(--lilas-esc)">R$ 15,00</b> dentro da Vila Mariana.</span>
            </span>
            <span class="chave" id="chaveTaxi"></span>
          </button>
          <div id="boxEndereco" class="escondido">
            <label class="campo" for="endereco">Endereço para buscar</label>
            <input type="text" id="endereco" value="Rua Domingos de Morais, 1200 – ap. 52">
            <p class="peq" style="margin-top:6px">Passamos cerca de 30 min antes do horário.</p>
          </div>
        </div>
        <label class="campo" for="obsAg">Algum recado para a equipe? (opcional)</label>
        <textarea id="obsAg" placeholder="Ex.: ela fica nervosa com secador"></textarea>
      </div>

      <!-- Passo 4 -->
      <div class="passo" id="p4">
        <h2>Confira e confirme</h2>
        <div class="card resumo">
          <div><span>Pet</span><span id="rPet">—</span></div>
          <div><span>Serviço</span><span id="rServ">—</span></div>
          <div><span>Dia e horário</span><span id="rDia">—</span></div>
          <div data-rf="RF03"><span>Tempo reservado</span><span id="rDur">—</span></div>
          <div data-rf="RF04"><span>Preço do serviço</span><span id="rPreco">—</span></div>
          <div data-rf="RF07"><span>Táxi dog</span><span id="rTaxi">Não</span></div>
          <div class="total"><span>Total</span><span id="rTotal">—</span></div>
        </div>
        <div class="card escondido" id="boxUsaPacote" data-rf="RF12">
          <button class="toggle-card" id="togglePacote">
            <span style="flex:1"><b>Usar 1 banho do pacote</b><br><span class="peq">Restam <span data-saldo="Patrícia Souza">2</span> banhos em dezembro. Descontamos depois do banho feito.</span></span>
            <span class="chave on" id="chavePacote"></span>
          </button>
        </div>
        <div class="info verde" data-rf="RF11">💳 Não precisa pagar agora. Você paga na retirada: Pix, cartão ou dinheiro.</div>
        <div class="info lilas" data-rf="RF13">💬 Vamos te lembrar pelo WhatsApp um dia antes.</div>
      </div>

      <div class="rodape-passos">
        <button class="btn claro" id="btnVoltar">← Voltar</button>
        <button class="btn" id="btnAvancar" data-rf="RF01 RNF02">Continuar →</button>
      </div>
    </section>

    <!-- ================= ACOMPANHAMENTO ================= -->
    <section id="tela-acompanhar" class="tela">
      <div class="card pet">
        <div class="avatar">🐶</div>
        <div>
          <h3>Mel</h3>
          <div class="peq">Banho · hoje, 09:00 · com a Carla</div>
        </div>
      </div>

      <h2>🛁 Como está a Mel</h2>
      <div class="card" data-rf="RF08">
        <ol class="timeline" id="timeline">
          <li data-e="0"><span class="bola">🏠</span><b>Chegou</b><span class="peq t">—</span></li>
          <li data-e="1"><span class="bola">🫧</span><b>No banho</b><span class="peq t">—</span></li>
          <li data-e="2"><span class="bola">💨</span><b>Secando</b><span class="peq t">—</span></li>
          <li data-e="3"><span class="bola">🎀</span><b>Pronta!</b><span class="peq t">—</span></li>
        </ol>
        <p class="peq">A equipe atualiza cada etapa na hora. 💜</p>
        <button class="btn claro cheio" style="margin-top:10px" id="btnAtualizar">🔄 Atualizar</button>
      </div>

      <div class="info verde escondido" id="avisoPronto" data-rf="RF11 RF12" style="font-size:17px">
        🎉 <b>A Mel está pronta!</b> Pode vir buscar. Este banho foi pelo pacote: nada a pagar na retirada.
      </div>

      <h2>📷 Foto do final</h2>
      <div data-rf="RF09">
        <div class="foto-box" id="fotoVazia">
          <div style="font-size:40px">📷</div>
          Quando der, a equipe manda uma fotinho da Mel cheirosa aqui.
        </div>
        <div class="card foto-final escondido" id="fotoFinal">
          <svg viewBox="0 0 300 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Foto da Mel depois do banho">
            <rect width="300" height="240" fill="#F7D6E6"/>
            <circle cx="40" cy="40" r="10" fill="#fff" opacity=".7"/><circle cx="260" cy="60" r="14" fill="#fff" opacity=".6"/><circle cx="250" cy="200" r="8" fill="#fff" opacity=".7"/>
            <ellipse cx="150" cy="215" rx="80" ry="22" fill="#E9A9C8"/>
            <ellipse cx="95" cy="130" rx="30" ry="52" fill="#C9A27A" transform="rotate(18 95 130)"/>
            <ellipse cx="205" cy="130" rx="30" ry="52" fill="#C9A27A" transform="rotate(-18 205 130)"/>
            <circle cx="150" cy="125" r="62" fill="#F3E3CF"/>
            <ellipse cx="150" cy="150" rx="34" ry="26" fill="#fff"/>
            <circle cx="128" cy="115" r="7" fill="#3B2D50"/><circle cx="172" cy="115" r="7" fill="#3B2D50"/>
            <circle cx="130" cy="112" r="2.2" fill="#fff"/><circle cx="174" cy="112" r="2.2" fill="#fff"/>
            <ellipse cx="150" cy="140" rx="10" ry="7" fill="#3B2D50"/>
            <path d="M140 155 Q150 165 160 155" stroke="#3B2D50" stroke-width="3" fill="none" stroke-linecap="round"/>
            <path d="M126 72 L150 82 L126 92 Z" fill="#8E6CCF"/><path d="M174 72 L150 82 L174 92 Z" fill="#8E6CCF"/><circle cx="150" cy="82" r="6" fill="#6B4CAB"/>
          </svg>
          <p style="text-align:center;margin-top:10px;font-weight:700">A Mel ficou uma princesa! 💜</p>
          <p class="peq" style="text-align:center" id="fotoLegenda">Enviada pela Carla</p>
        </div>
      </div>
    </section>

    <!-- ================= PAINEL DA EQUIPE ================= -->
    <section id="tela-equipe" class="tela">
      <div class="subabas">
        <button class="ativa" data-sub="agenda">📋 Hoje</button>
        <button data-sub="pacotes">🎁 Pacotes</button>
        <button data-sub="faturamento">💰 Mês</button>
      </div>

      <!-- Agenda do dia -->
      <div class="sub ativa" id="sub-agenda" data-rf="RF15">
        <div class="linha" style="margin-bottom:10px">
          <div><b style="font-size:19px">Terça, 8 de dezembro</b><div class="peq">6 atendimentos · Carla e Juninho</div></div>
        </div>

        <div class="card lilas" data-rf="RF13 RF14">
          <b>💬 Lembretes automáticos de hoje</b>
          <p class="peq" style="color:var(--texto)">✓ 7 lembretes de véspera para os horários de amanhã</p>
          <p class="peq" style="color:var(--texto)">✓ 3 avisos de "20 dias sem banho": Thor, Bidu e Mia</p>
        </div>

        <article class="atd" data-id="bob" data-estado="pago" data-etapa="3" data-pet="Bob" data-cliente="Roberto Lima" data-valor="90" data-taxi="0" data-pago="Pix" data-rf="RF15">
          <div class="linha"><span class="hora">08:00–09:30</span><span class="chip st">—</span></div>
          <h3>Bob <small>Lhasa Apso · pequeno</small></h3>
          <p>🛁✂️ Banho e tosa · 👤 Roberto Lima · Juninho</p>
          <p class="obs">📝 Tosa bebê, deixar as orelhas compridas</p>
          <div class="acoes"></div>
        </article>

        <article class="atd tem-alergia" data-id="mel" data-estado="andamento" data-etapa="2" data-pet="Mel" data-cliente="Patrícia Souza" data-valor="0" data-taxi="0" data-pacote="Patrícia Souza" data-alergia="Shampoo com perfume. Usar o shampoo hipoalergênico." data-rf="RF15">
          <div class="linha"><span class="hora">09:00–09:40</span><span class="chip st">—</span></div>
          <h3>Mel <small>Shih-tzu · pequeno</small></h3>
          <p>🛁 Banho · 👤 Patrícia Souza · Carla</p>
          <div class="alerta" data-rf="RF06">⚠️ ALERGIA: shampoo com perfume. Usar o hipoalergênico.</div>
          <p class="obs" data-rf="RF12">🎁 Pacote mensal · restam <span data-saldo="Patrícia Souza">2</span> banhos</p>
          <div class="acoes"></div>
        </article>

        <article class="atd" data-id="luna" data-estado="agendado" data-etapa="0" data-pet="Luna" data-cliente="Fernanda Alves" data-valor="60" data-taxi="15" data-rf="RF15">
          <div class="linha"><span class="hora">10:00–11:00</span><span class="chip st">—</span></div>
          <h3>Luna <small>Vira-lata · médio</small></h3>
          <p>🛁 Banho · 👤 Fernanda Alves · Carla</p>
          <p class="obs" data-rf="RF07">🚕 Táxi dog: buscar às 09:30 na R. Afonso Celso, 455</p>
          <div class="acoes"></div>
        </article>

        <article class="atd" data-id="fred" data-estado="agendado" data-etapa="0" data-pet="Fred" data-cliente="Marcos Oliveira" data-valor="85" data-taxi="0" data-rf="RF15">
          <div class="linha"><span class="hora">11:00–12:50</span><span class="chip st">—</span></div>
          <h3>Fred <small>Golden Retriever · grande</small></h3>
          <p>🛁 Banho · 👤 Marcos Oliveira · Juninho</p>
          <p class="obs">📝 Tem medo do secador: tirar o excesso com toalha antes</p>
          <div class="acoes"></div>
        </article>

        <article class="atd tem-alergia" data-id="pipoca" data-estado="agendado" data-etapa="0" data-pet="Pipoca" data-cliente="Lúcia Ferreira" data-valor="60" data-taxi="0" data-alergia="Clorexidina. Não usar produtos com esse componente." data-rf="RF15">
          <div class="linha"><span class="hora">14:00–15:00</span><span class="chip st">—</span></div>
          <h3>Pipoca <small>Poodle · pequeno</small></h3>
          <p>✂️ Tosa · 👤 Lúcia Ferreira · Juninho</p>
          <div class="alerta" data-rf="RF06">⚠️ ALERGIA: clorexidina. Não usar produtos com esse componente.</div>
          <div class="acoes"></div>
        </article>

        <article class="atd" data-id="nina" data-estado="agendado" data-etapa="0" data-pet="Nina" data-cliente="Rodrigo Santos" data-valor="60" data-taxi="0" data-rf="RF15">
          <div class="linha"><span class="hora">15:00–16:00</span><span class="chip st">—</span></div>
          <h3>Nina <small>Beagle · médio</small></h3>
          <p>🛁 Banho · 👤 Rodrigo Santos · Carla</p>
          <p class="obs">📝 Cliente já faltou 1 vez (14/11)</p>
          <div class="acoes"></div>
        </article>
      </div>

      <!-- Pacotes -->
      <div class="sub" id="sub-pacotes" data-rf="RF12">
        <div class="info lilas" style="margin-top:0;margin-bottom:12px">🎁 Pacote: 4 banhos por R$ 160,00. Vale até o fim do mês. Desconta 1 banho quando o atendimento fica pronto.</div>
        <div class="card">
          <div class="linha"><b>Patrícia Souza · Mel</b><span class="chip">vence 31/12</span></div>
          <div class="peq">Restam <b data-saldo="Patrícia Souza">2</b> de 4</div>
          <div class="barra"><div data-barra="Patrícia Souza" style="width:50%"></div></div>
        </div>
        <div class="card">
          <div class="linha"><b>Roberto Lima · Bob</b><span class="chip">vence 31/12</span></div>
          <div class="peq">Restam <b>3</b> de 4</div>
          <div class="barra"><div style="width:75%"></div></div>
        </div>
        <div class="card">
          <div class="linha"><b>Fernanda Alves · Luna</b><span class="chip vermelho">acabou</span></div>
          <div class="peq">Restam <b>0</b> de 4</div>
          <div class="barra"><div style="width:0%"></div></div>
          <button class="btn rosa mini cheio js-oferecer" style="margin-top:10px">💬 Oferecer renovação</button>
        </div>
        <div class="card">
          <div class="linha"><b>Juliana Rocha · Bidu</b><span class="chip">vence 31/12</span></div>
          <div class="peq">Restam <b>4</b> de 4</div>
          <div class="barra"><div style="width:100%"></div></div>
        </div>
        <button class="btn cheio" id="btnVenderPacote">➕ Registrar venda de pacote</button>
      </div>

      <!-- Faturamento -->
      <div class="sub" id="sub-faturamento">
        <div class="card" data-rf="RF16">
          <div class="peq">Recebido em dezembro (até agora)</div>
          <div class="grande-num" id="totalMes">R$ 3.482,00</div>
          <ul class="lista-simples" style="margin-top:8px">
            <li><span>🛁 Banhos e tosas avulsos</span><b id="fatAvulso">R$ 2.237,00</b></li>
            <li><span>🎁 Pacotes vendidos</span><b id="fatPacote">R$ 960,00</b></li>
            <li><span>🚕 Táxi dog</span><b id="fatTaxi">R$ 285,00</b></li>
          </ul>
        </div>
        <h2>🧾 Últimos recebimentos</h2>
        <div class="card" data-rf="RF11 RF16">
          <ul class="lista-simples" id="recebimentos">
            <li><span>Hoje 09:35 · Bob · Pix</span><b>R$ 90,00</b></li>
            <li><span>Seg 18:10 · Toby · Cartão</span><b>R$ 115,00</b></li>
            <li><span>Seg 17:20 · Mia · Dinheiro</span><b>R$ 60,00</b></li>
          </ul>
        </div>
        <h2>🚫 Faltas registradas</h2>
        <div class="card">
          <p class="peq">Fica no histórico do cliente para você decidir o que fazer.</p>
          <ul class="lista-simples" id="faltas">
            <li><span>Rodrigo Santos · Nina</span><span>14/11</span></li>
            <li><span>Camila Prado · Bolinha</span><span>03/12</span></li>
          </ul>
        </div>
      </div>
    </section>
  </main>

  <nav class="abas">
    <button class="ativa" data-ir="inicio"><span>🏠</span>Início</button>
    <button data-ir="agendar"><span>📅</span>Agendar</button>
    <button data-ir="acompanhar"><span>🐾</span>Acompanhar</button>
    <button data-ir="equipe"><span>🧑‍🔧</span>Equipe</button>
  </nav>

  <!-- ============ MODAIS ============ -->
  <div class="modal" id="mPet">
    <form class="janela" id="formPet" data-rf="RF05">
      <h3>🐾 Cadastrar pet</h3>
      <label class="campo" for="petNome">Nome</label>
      <input type="text" id="petNome" required placeholder="Ex.: Pipoca">
      <label class="campo" for="petRaca">Raça</label>
      <input type="text" id="petRaca" required placeholder="Ex.: Poodle, vira-lata">
      <label class="campo" for="petPorte">Tamanho (porte)</label>
      <select id="petPorte">
        <option value="P">Pequeno (até 10 kg)</option>
        <option value="M">Médio (10 a 25 kg)</option>
        <option value="G">Grande (mais de 25 kg)</option>
      </select>
      <label class="campo" for="petIdade">Idade (anos)</label>
      <input type="number" id="petIdade" min="0" max="25" value="2">
      <label class="campo" for="petAlergia">Tem alguma alergia?</label>
      <textarea id="petAlergia" placeholder="Ex.: alergia a shampoo com perfume. Deixe em branco se não tiver."></textarea>
      <div class="botoes">
        <button type="button" class="btn claro" data-fechar="mPet">Cancelar</button>
        <button type="submit" class="btn">Salvar</button>
      </div>
    </form>
  </div>

  <div class="modal" id="mRemarcar">
    <div class="janela" data-rf="RF10">
      <h3>🔁 Remarcar banho da Mel</h3>
      <p class="peq">Escolha um novo dia e horário.</p>
      <div class="dias" id="remDias" style="margin-top:10px">
        <button class="dia sel" data-dia="09/12" data-txt="Qua, 09/12">Qua<b>09</b>dez</button>
        <button class="dia" data-dia="10/12" data-txt="Qui, 10/12">Qui<b>10</b>dez</button>
        <button class="dia" data-dia="11/12" data-txt="Sex, 11/12">Sex<b>11</b>dez</button>
        <button class="dia" data-dia="15/12" data-txt="Ter, 15/12">Ter<b>15</b>dez</button>
      </div>
      <div class="slots" id="remSlots">
        <button class="slot" data-h="08:00">08:00<span>Livre</span></button>
        <button class="slot" data-h="10:00">10:00<span>Livre</span></button>
        <button class="slot" data-h="14:00">14:00<span>Livre</span></button>
        <button class="slot" data-h="15:00">15:00<span>Livre</span></button>
        <button class="slot" data-h="16:00">16:00<span>Livre</span></button>
        <button class="slot" data-h="17:00">17:00<span>Livre</span></button>
      </div>
      <div class="botoes">
        <button class="btn claro" data-fechar="mRemarcar">Voltar</button>
        <button class="btn" id="btnConfRemarcar">Confirmar</button>
      </div>
    </div>
  </div>

  <div class="modal" id="mCancelar">
    <div class="janela">
      <div class="icone-grande">🥺</div>
      <h3 style="text-align:center">Cancelar este horário?</h3>
      <p style="text-align:center" id="txtCancelar">O horário fica livre para outro pet.</p>
      <div class="botoes">
        <button class="btn claro" data-fechar="mCancelar">Não, manter</button>
        <button class="btn vermelho" id="btnConfCancelar">Sim, cancelar</button>
      </div>
    </div>
  </div>

  <div class="modal" id="mAviso">
    <div class="janela">
      <div class="icone-grande" id="avisoIcone">🎉</div>
      <h3 style="text-align:center" id="avisoTitulo">Pronto!</h3>
      <p style="text-align:center" id="avisoTexto"></p>
      <button class="btn cheio" style="margin-top:16px" data-fechar="mAviso">Ok, entendi</button>
    </div>
  </div>

  <div class="modal" id="mAlergia">
    <div class="janela perigo" data-rf="RF06">
      <div class="icone-grande">⚠️</div>
      <h3 style="text-align:center;color:var(--vermelho);font-size:24px">ATENÇÃO: ALERGIA</h3>
      <p style="text-align:center;font-size:19px;font-weight:800" id="alergiaPet">Pipoca</p>
      <div class="alerta" style="font-size:18px;justify-content:center;text-align:center" id="alergiaTxt">—</div>
      <p class="peq" style="text-align:center;margin-top:10px">Confira os produtos antes de começar.</p>
      <button class="btn vermelho cheio grande" style="margin-top:14px" id="btnAlergiaOk">Entendi, vou usar os produtos certos</button>
      <button class="btn claro cheio" style="margin-top:8px" data-fechar="mAlergia">Voltar</button>
    </div>
  </div>

  <div class="modal" id="mPagar">
    <div class="janela" data-rf="RF11">
      <h3>💰 Pagamento na retirada</h3>
      <p id="pagTxt">—</p>
      <div class="grande-num" id="pagValor" style="margin:8px 0">—</div>
      <p class="peq">Como o cliente pagou?</p>
      <div class="botoes">
        <button class="btn claro js-forma" data-forma="Pix">Pix</button>
        <button class="btn claro js-forma" data-forma="Cartão">Cartão</button>
        <button class="btn claro js-forma" data-forma="Dinheiro">Dinheiro</button>
      </div>
      <button class="btn borda cheio" style="margin-top:10px" data-fechar="mPagar">Voltar</button>
    </div>
  </div>

  <div class="modal" id="mFoto">
    <div class="janela" data-rf="RF09">
      <h3>📷 Enviar foto para o cliente</h3>
      <p class="peq" id="fotoPara">—</p>
      <div style="margin:12px 0">
        <svg viewBox="0 0 300 200" xmlns="http://www.w3.org/2000/svg" style="width:100%;border-radius:18px;display:block" role="img" aria-label="Prévia da foto">
          <rect width="300" height="200" fill="#EEE6FA"/>
          <ellipse cx="105" cy="105" rx="26" ry="46" fill="#C9A27A" transform="rotate(18 105 105)"/>
          <ellipse cx="195" cy="105" rx="26" ry="46" fill="#C9A27A" transform="rotate(-18 195 105)"/>
          <circle cx="150" cy="100" r="54" fill="#F3E3CF"/>
          <ellipse cx="150" cy="122" rx="30" ry="22" fill="#fff"/>
          <circle cx="131" cy="92" r="6" fill="#3B2D50"/><circle cx="169" cy="92" r="6" fill="#3B2D50"/>
          <ellipse cx="150" cy="114" rx="9" ry="6" fill="#3B2D50"/>
          <path d="M141 127 Q150 135 159 127" stroke="#3B2D50" stroke-width="3" fill="none" stroke-linecap="round"/>
        </svg>
      </div>
      <p class="peq">A foto é opcional: mande só quando der tempo. 😉</p>
      <div class="botoes">
        <button class="btn claro" data-fechar="mFoto">Agora não</button>
        <button class="btn" id="btnEnviarFoto">Enviar foto</button>
      </div>
    </div>
  </div>

  <div class="modal" id="mFalta">
    <div class="janela">
      <div class="icone-grande">🚫</div>
      <h3 style="text-align:center">Registrar falta?</h3>
      <p style="text-align:center" id="faltaTxt">—</p>
      <div class="botoes">
        <button class="btn claro" data-fechar="mFalta">Voltar</button>
        <button class="btn vermelho" id="btnConfFalta">Registrar falta</button>
      </div>
    </div>
  </div>

  <div class="toast" id="toast"></div>
</div>

<script>
  const $ = s => document.querySelector(s);
  const $$ = s => [...document.querySelectorAll(s)];
  const brl = v => v.toLocaleString('pt-BR', {style:'currency', currency:'BRL'});

  /* ---------- Navegação ---------- */
  function irPara(t){
    $$('.tela').forEach(e => e.classList.toggle('ativa', e.id === 'tela-' + t));
    $$('.abas button').forEach(b => b.classList.toggle('ativa', b.dataset.ir === t));
    $('#topoSub').textContent = t === 'equipe' ? 'Painel da equipe · Carla e Juninho' : 'Olá, Patrícia! 💜';
    if (t === 'agendar') mostrarPasso();
    window.scrollTo(0, 0);
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-ir]');
    if (b) irPara(b.dataset.ir);
    const f = e.target.closest('[data-fechar]');
    if (f) fechar(f.dataset.fechar);
  });
  function abrir(id){ $('#' + id).classList.add('aberto'); }
  function fechar(id){ $('#' + id).classList.remove('aberto'); }
  $$('.modal').forEach(m => m.addEventListener('click', e => { if (e.target === m) m.classList.remove('aberto'); }));

  let tTimer;
  function toast(msg){
    const t = $('#toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(tTimer); tTimer = setTimeout(() => t.classList.remove('on'), 3200);
  }
  function aviso(icone, titulo, texto){
    $('#avisoIcone').textContent = icone; $('#avisoTitulo').textContent = titulo; $('#avisoTexto').textContent = texto;
    abrir('mAviso');
  }

  /* ---------- Saldo de pacote ---------- */
  const saldo = {'Patrícia Souza': 2};
  function atualizaSaldo(nome){
    $$(`[data-saldo="${nome}"]`).forEach(e => e.textContent = saldo[nome]);
    $$(`[data-barra="${nome}"]`).forEach(e => e.style.width = (saldo[nome] / 4 * 100) + '%');
    if (nome === 'Patrícia Souza') {
      $$('#patasPacote span').forEach((s, i) => s.classList.toggle('cheia', i < saldo[nome]));
    }
  }

  /* ---------- Agendamento ---------- */
  const PRECO = {banho:{P:45,M:60,G:85}, tosa:{P:60,M:75,G:100}, combo:{P:90,M:115,G:150}};
  const DUR = {banho:{P:40,M:60,G:110}, tosa:{P:60,M:80,G:100}, combo:{P:90,M:120,G:180}};
  const NOMESERV = {banho:'Banho', tosa:'Tosa', combo:'Banho e tosa'};
  const PORTE = {P:'pequeno', M:'médio', G:'grande'};
  const NOMEPASSO = ['Pet e serviço', 'Dia e horário', 'Leva e traz', 'Confirmar'];
  const lotados = {
    '09/12':['09:00','11:00','14:00'], '10/12':['10:00','15:00'],
    '11/12':['08:00','13:00','16:00'], '12/12':['08:00','09:00','10:00','14:00'], '15/12':['11:00']
  };
  let ag = {}; let passo = 1;
  function resetAg(){ ag = {pet:null, porte:null, serv:null, dia:null, diaTxt:'', hora:null, taxi:false, pacote:true}; passo = 1; }
  resetAg();

  const durTxt = m => { const h = Math.floor(m/60), r = m % 60; return h ? `${h}h${r ? String(r).padStart(2,'0') : ''}` : `${r} min`; };
  const toMin = h => { const [a,b] = h.split(':').map(Number); return a*60 + b; };
  const toHora = m => String(Math.floor(m/60)).padStart(2,'0') + ':' + String(m%60).padStart(2,'0');

  function atualizaServicos(){
    $$('#optServ .serv').forEach(b => {
      const s = b.dataset.serv;
      b.classList.toggle('sel', ag.serv === s);
      if (ag.porte) {
        b.querySelector('.preco').textContent = brl(PRECO[s][ag.porte]);
        b.querySelector('.dur').textContent = 'Tempo: ' + durTxt(DUR[s][ag.porte]);
      }
    });
    $('#dicaPorte').textContent = ag.porte ? `Preços para porte ${PORTE[ag.porte]} (${ag.pet}).` : 'Escolha o pet para ver o preço certo para o tamanho dele.';
  }
  $('#optPets').addEventListener('click', e => {
    const b = e.target.closest('.opt'); if (!b) return;
    ag.pet = b.dataset.pet; ag.porte = b.dataset.porte;
    $$('#optPets .opt').forEach(o => o.classList.toggle('sel', o === b));
    atualizaServicos();
  });
  $('#optServ').addEventListener('click', e => {
    const b = e.target.closest('.serv'); if (!b) return;
    if (!ag.porte) { toast('Primeiro escolha o pet 🐶'); return; }
    ag.serv = b.dataset.serv; atualizaServicos();
  });

  function renderSlots(){
    const dur = DUR[ag.serv][ag.porte];
    $$('#dias .dia').forEach(d => d.classList.toggle('sel', d.dataset.dia === ag.dia));
    $$('#slots .slot').forEach(s => {
      const h = s.dataset.h, st = s.querySelector('span');
      let livre = true;
      if ((lotados[ag.dia] || []).includes(h)) { livre = false; st.textContent = 'Lotado'; }
      else if (toMin(h) + dur > 18*60) { livre = false; st.textContent = 'Não cabe'; }
      else st.textContent = 'Livre';
      s.disabled = !livre;
      if (!livre && ag.hora === h) ag.hora = null;
      s.classList.toggle('sel', ag.hora === h);
    });
    const base = `${NOMESERV[ag.serv]} para porte ${PORTE[ag.porte]} ocupa ${durTxt(dur)} na agenda.`;
    $('#infoDur').textContent = '⏱️ ' + base + (ag.hora ? ` Reservamos das ${ag.hora} às ${toHora(toMin(ag.hora) + dur)}.` : ' Escolha um horário.');
  }
  $('#dias').addEventListener('click', e => {
    const d = e.target.closest('.dia'); if (!d) return;
    ag.dia = d.dataset.dia; ag.diaTxt = d.dataset.txt; ag.hora = null; renderSlots();
  });
  $('#slots').addEventListener('click', e => {
    const s = e.target.closest('.slot'); if (!s || s.disabled) return;
    ag.hora = s.dataset.h; renderSlots();
  });

  $('#toggleTaxi').addEventListener('click', () => {
    ag.taxi = !ag.taxi;
    $('#chaveTaxi').classList.toggle('on', ag.taxi);
    $('#boxEndereco').classList.toggle('escondido', !ag.taxi);
  });
  $('#togglePacote').addEventListener('click', () => {
    ag.pacote = !ag.pacote; $('#chavePacote').classList.toggle('on', ag.pacote); renderResumo();
  });

  function podeUsarPacote(){ return ag.pet === 'Mel' && ag.serv === 'banho' && saldo['Patrícia Souza'] > 0; }
  function renderResumo(){
    const preco = PRECO[ag.serv][ag.porte];
    const usa = podeUsarPacote() && ag.pacote;
    $('#boxUsaPacote').classList.toggle('escondido', !podeUsarPacote());
    $('#rPet').textContent = `${ag.pet} (${PORTE[ag.porte]})`;
    $('#rServ').textContent = NOMESERV[ag.serv];
    $('#rDia').textContent = `${ag.diaTxt} · ${ag.hora}`;
    $('#rDur').textContent = durTxt(DUR[ag.serv][ag.porte]);
    $('#rPreco').textContent = usa ? 'Pelo pacote' : brl(preco);
    $('#rTaxi').textContent = ag.taxi ? brl(15) : 'Não';
    $('#rTotal').textContent = brl((usa ? 0 : preco) + (ag.taxi ? 15 : 0));
  }

  function mostrarPasso(){
    $$('.passo').forEach((p, i) => p.classList.toggle('ativo', i + 1 === passo));
    $$('#barraPassos div').forEach((d, i) => d.classList.toggle('on', i < passo));
    $('#passoTxt').textContent = `Etapa ${passo} de 4 · ${NOMEPASSO[passo-1]}`;
    $('#btnVoltar').classList.toggle('escondido', passo === 1);
    $('#btnAvancar').textContent = passo === 4 ? '✓ Confirmar agendamento' : 'Continuar →';
    $('#btnAvancar').classList.toggle('verde', passo === 4);
    if (passo === 2) { if (!ag.dia) { ag.dia = '09/12'; ag.diaTxt = 'Qua, 09/12'; } renderSlots(); }
    if (passo === 4) renderResumo();
    window.scrollTo(0, 0);
  }
  $('#btnVoltar').addEventListener('click', () => { if (passo > 1) { passo--; mostrarPasso(); } });
  $('#btnAvancar').addEventListener('click', () => {
    if (passo === 1 && (!ag.pet || !ag.serv)) { toast('Escolha o pet e o serviço 🐾'); return; }
    if (passo === 2 && !ag.hora) { toast('Escolha um horário livre ⏰'); return; }
    if (passo === 3 && ag.taxi && !$('#endereco').value.trim()) { toast('Informe o endereço para o táxi dog 🚕'); return; }
    if (passo < 4) { passo++; mostrarPasso(); return; }
    confirmar();
  });

  function confirmar(){
    (lotados[ag.dia] = lotados[ag.dia] || []).push(ag.hora);
    const usa = podeUsarPacote() && ag.pacote;
    const total = (usa ? 0 : PRECO[ag.serv][ag.porte]) + (ag.taxi ? 15 : 0);
    const card = document.createElement('div');
    card.className = 'card';
    card.innerHTML = `
      <div class="linha"><span class="chip quando">${ag.diaTxt} · ${ag.hora}</span><span class="chip verde">Confirmado</span></div>
      <h3 style="margin-top:8px;font-size:19px">${ag.pet} · ${NOMESERV[ag.serv]}</h3>
      <div class="peq">${usa ? 'Usa o pacote do mês' : 'Total ' + brl(total)}${ag.taxi ? ' · com táxi dog' : ''} · pagamento na retirada</div>
      <div class="botoes">
        <button class="btn claro mini js-remarcar">🔁 Remarcar</button>
        <button class="btn borda mini js-cancelar">✖ Cancelar</button>
      </div>
      <p class="peq" style="margin-top:6px">Você pode remarcar ou cancelar até 2 horas antes.</p>`;
    $('#listaAgend').appendChild(card);
    aviso('🎉', 'Agendado!', `${ag.pet} · ${NOMESERV[ag.serv]} · ${ag.diaTxt} às ${ag.hora}. Não precisa pagar agora: o pagamento é na retirada. Vamos te lembrar no WhatsApp um dia antes.`);
    resetAg();
    $$('#optPets .opt, #optServ .serv').forEach(o => o.classList.remove('sel'));
    $('#chaveTaxi').classList.remove('on'); $('#boxEndereco').classList.add('escondido');
    $('#chavePacote').classList.add('on'); $('#obsAg').value = '';
    atualizaServicos();
    irPara('inicio');
  }

  $('#btnAgendarThor').addEventListener('click', () => {
    resetAg(); ag.pet = 'Thor'; ag.porte = 'G'; ag.serv = 'banho';
    $$('#optPets .opt').forEach(o => o.classList.toggle('sel', o.dataset.pet === 'Thor'));
    atualizaServicos(); irPara('agendar');
  });

  /* ---------- Remarcar / cancelar ---------- */
  let cardAlvo = null, remDia = '09/12', remDiaTxt = 'Qua, 09/12', remHora = null;
  function renderRem(){
    $$('#remDias .dia').forEach(d => d.classList.toggle('sel', d.dataset.dia === remDia));
    $$('#remSlots .slot').forEach(s => {
      const lot = (lotados[remDia] || []).includes(s.dataset.h);
      s.disabled = lot; s.querySelector('span').textContent = lot ? 'Lotado' : 'Livre';
      if (lot && remHora === s.dataset.h) remHora = null;
      s.classList.toggle('sel', remHora === s.dataset.h);
    });
  }
  $('#listaAgend').addEventListener('click', e => {
    const card = e.target.closest('.card');
    if (e.target.closest('.js-bloqueado')) {
      aviso('⏰', 'Não dá mais para mudar por aqui', 'Falta menos de 2 horas para o horário. Para remarcar ou cancelar, fale com a loja: (11) 3456-7890 (WhatsApp).');
    } else if (e.target.closest('.js-remarcar')) {
      cardAlvo = card; remHora = null; renderRem(); abrir('mRemarcar');
    } else if (e.target.closest('.js-cancelar')) {
      cardAlvo = card;
      $('#txtCancelar').textContent = `${card.querySelector('h3').textContent} · ${card.querySelector('.quando').textContent}. O horário fica livre para outro pet.`;
      abrir('mCancelar');
    }
  });
  $('#remDias').addEventListener('click', e => { const d = e.target.closest('.dia'); if (!d) return; remDia = d.dataset.dia; remDiaTxt = d.dataset.txt; remHora = null; renderRem(); });
  $('#remSlots').addEventListener('click', e => { const s = e.target.closest('.slot'); if (!s || s.disabled) return; remHora = s.dataset.h; renderRem(); });
  $('#btnConfRemarcar').addEventListener('click', () => {
    if (!remHora) { toast('Escolha um horário ⏰'); return; }
    (lotados[remDia] = lotados[remDia] || []).push(remHora);
    cardAlvo.querySelector('.quando').textContent = `${remDiaTxt} · ${remHora}`;
    fechar('mRemarcar');
    toast('Remarcado! Mandamos a confirmação no seu WhatsApp 💬');
  });
  $('#btnConfCancelar').addEventListener('click', () => {
    cardAlvo.remove(); fechar('mCancelar');
    toast('Cancelado. O horário ficou livre para outro pet.');
  });

  /* ---------- Cadastro de pet ---------- */
  $('#btnNovoPet').addEventListener('click', () => abrir('mPet'));
  $('#formPet').addEventListener('submit', e => {
    e.preventDefault();
    const nome = $('#petNome').value.trim(), raca = $('#petRaca').value.trim();
    const porte = $('#petPorte').value, idade = $('#petIdade').value, alergia = $('#petAlergia').value.trim();
    const c = document.createElement('div');
    c.className = 'card pet';
    c.innerHTML = `<div class="avatar">🐾</div><div><h3></h3><div class="peq"></div></div>`;
    c.querySelector('h3').textContent = nome;
    c.querySelector('.peq').textContent = `${raca} · ${PORTE[porte][0].toUpperCase() + PORTE[porte].slice(1)} · ${idade} ${idade === '1' ? 'ano' : 'anos'}`;
    const tag = document.createElement('span');
    tag.className = alergia ? 'alergia-tag' : 'ok-tag';
    tag.textContent = alergia ? '⚠️ Alergia: ' + alergia : '✓ Sem alergias';
    c.querySelector('div:last-child').appendChild(tag);
    $('#listaPets').appendChild(c);
    const o = document.createElement('button');
    o.className = 'opt'; o.dataset.pet = nome; o.dataset.porte = porte;
    o.innerHTML = `<span class="avatar" style="width:46px;height:46px;font-size:24px">🐾</span><span class="grow"><b></b><br><span class="peq"></span></span>`;
    o.querySelector('b').textContent = nome;
    o.querySelector('.grow .peq').textContent = `${raca} · ${PORTE[porte]}`;
    $('#optPets').appendChild(o);
    e.target.reset(); fechar('mPet');
    toast(`${nome} foi cadastrado(a)! 🐾` + (alergia ? ' A equipe vai ver o aviso de alergia.' : ''));
  });

  /* ---------- Acompanhamento (cliente) ---------- */
  const HORAS_ETAPA = ['09:02', '09:08', '09:31', '09:44'];
  const ICONE_ETAPA = ['Chegou 🏠', 'No banho 🫧', 'Secando 💨', 'Pronta! 🎀'];
  function syncCliente(et){
    $$('#timeline li').forEach((li, i) => {
      li.classList.toggle('feito', i < et || (i === et && et === 3));
      li.classList.toggle('atual', i === et && et !== 3);
      li.querySelector('.t').textContent = i <= et ? 'às ' + HORAS_ETAPA[i] : 'aguardando';
    });
    $('#statusHomeMel').textContent = ICONE_ETAPA[et];
    $('#statusHomeMel').className = 'chip ' + (et === 3 ? 'verde' : 'amarelo');
    $('#avisoPronto').classList.toggle('escondido', et !== 3);
  }
  $('#btnAtualizar').addEventListener('click', () => toast('Tudo atualizado! 🐾'));

  /* ---------- Painel da equipe ---------- */
  $$('.subabas button').forEach(b => b.addEventListener('click', () => {
    $$('.subabas button').forEach(x => x.classList.toggle('ativa', x === b));
    $$('.sub').forEach(s => s.classList.toggle('ativa', s.id === 'sub-' + b.dataset.sub));
  }));

  const ETAPAS = ['Chegou', 'No banho', 'Secando', 'Pronto'];
  function montaAcoes(c){
    c.querySelector('.acoes').innerHTML = `
      <button class="btn mini js-iniciar">▶ Iniciar atendimento</button>
      <button class="btn borda mini js-falta">🚫 Não veio</button>
      <div class="etapas" data-rf="RF08">
        ${ETAPAS.map((n, i) => `<button class="js-etapa" data-i="${i}">${['🏠','🫧','💨','🎀'][i]}<br>${n}</button>`).join('')}
      </div>
      <button class="btn rosa mini js-foto" data-rf="RF09">📷 Enviar foto</button>
      <button class="btn verde mini js-pagar" data-rf="RF11">💰 Registrar pagamento</button>`;
  }
  function renderAtd(c){
    const st = c.dataset.estado, et = +c.dataset.etapa;
    const chip = c.querySelector('.st');
    const mapa = {agendado:['Agendado',''], andamento:[ETAPAS[et], et === 3 ? 'verde' : 'amarelo'], pago:['Pago · ' + (c.dataset.pago || ''), 'verde'], falta:['Não veio', 'cinza']};
    chip.textContent = mapa[st][0]; chip.className = 'chip st ' + mapa[st][1];
    c.classList.toggle('st-pago', st === 'pago'); c.classList.toggle('st-falta', st === 'falta');
    const q = s => c.querySelector(s);
    q('.js-iniciar').classList.toggle('escondido', st !== 'agendado');
    q('.js-falta').classList.toggle('escondido', st !== 'agendado');
    q('.etapas').style.display = st === 'andamento' ? 'grid' : 'none';
    $$(`[data-id="${c.dataset.id}"] .js-etapa`).forEach(b => b.classList.toggle('on', +b.dataset.i <= et));
    q('.js-foto').classList.toggle('escondido', !(st === 'andamento' || st === 'pago'));
    q('.js-pagar').classList.toggle('escondido', !(st === 'andamento' && et === 3));
    if (c.dataset.fotoEnviada) q('.js-foto').textContent = '📷 Foto enviada ✓';
  }
  const atds = $$('.atd');
  atds.forEach(c => { montaAcoes(c); renderAtd(c); });

  let atdAlvo = null;
  function iniciar(c){
    c.dataset.estado = 'andamento'; c.dataset.etapa = '0'; renderAtd(c);
    toast(`${c.dataset.pet} chegou! O dono já vê isso no celular 🐾`);
  }
  $('#sub-agenda').addEventListener('click', e => {
    const c = e.target.closest('.atd'); if (!c) return;
    atdAlvo = c;
    if (e.target.closest('.js-iniciar')) {
      if (c.dataset.alergia) {
        $('#alergiaPet').textContent = `${c.dataset.pet} · ${c.dataset.cliente}`;
        $('#alergiaTxt').textContent = '⚠️ ' + c.dataset.alergia;
        abrir('mAlergia');
      } else iniciar(c);
    }
    const eb = e.target.closest('.js-etapa');
    if (eb) {
      const i = +eb.dataset.i;
      c.dataset.etapa = i;
      if (i === 3 && c.dataset.pacote && !c.dataset.descontado && saldo[c.dataset.pacote] > 0) {
        saldo[c.dataset.pacote]--; c.dataset.descontado = '1'; atualizaSaldo(c.dataset.pacote);
        toast(`Pronto! 1 banho descontado do pacote (restam ${saldo[c.dataset.pacote]}).`);
      } else toast(`${c.dataset.pet}: ${ETAPAS[i]}. Cliente avisado 💬`);
      if (c.dataset.id === 'mel') syncCliente(i);
      renderAtd(c);
    }
    if (e.target.closest('.js-foto')) {
      $('#fotoPara').textContent = `Para ${c.dataset.cliente}, dono(a) do(a) ${c.dataset.pet}.`;
      abrir('mFoto');
    }
    if (e.target.closest('.js-pagar')) {
      const v = +c.dataset.valor + +c.dataset.taxi;
      if (v === 0) {
        c.dataset.estado = 'pago'; c.dataset.pago = 'Pacote'; renderAtd(c);
        toast(`${c.dataset.pet} retirada. Banho do pacote: nada a cobrar.`);
        return;
      }
      $('#pagTxt').textContent = `${c.dataset.pet} · ${c.dataset.cliente}` + (+c.dataset.taxi ? ' (inclui táxi dog R$ 15,00)' : '');
      $('#pagValor').textContent = brl(v);
      abrir('mPagar');
    }
    if (e.target.closest('.js-falta')) {
      $('#faltaTxt').textContent = `${c.dataset.cliente} não trouxe ${c.dataset.pet}. A falta fica no histórico do cliente.`;
      abrir('mFalta');
    }
  });
  $('#btnAlergiaOk').addEventListener('click', () => { fechar('mAlergia'); iniciar(atdAlvo); });

  const fat = {total:3482, avulso:2237, pacote:960, taxi:285};
  function renderFat(){
    $('#totalMes').textContent = brl(fat.total); $('#fatAvulso').textContent = brl(fat.avulso);
    $('#fatPacote').textContent = brl(fat.pacote); $('#fatTaxi').textContent = brl(fat.taxi);
  }
  function horaAgora(){ const d = new Date(); return String(d.getHours()).padStart(2,'0') + ':' + String(d.getMinutes()).padStart(2,'0'); }
  function addRecebimento(txt, v){
    const li = document.createElement('li');
    li.innerHTML = '<span></span><b></b>';
    li.querySelector('span').textContent = txt; li.querySelector('b').textContent = brl(v);
    $('#recebimentos').prepend(li);
  }
  $$('.js-forma').forEach(b => b.addEventListener('click', () => {
    const c = atdAlvo, serv = +c.dataset.valor, taxi = +c.dataset.taxi;
    fat.avulso += serv; fat.taxi += taxi; fat.total += serv + taxi; renderFat();
    addRecebimento(`Hoje ${horaAgora()} · ${c.dataset.pet} · ${b.dataset.forma}`, serv + taxi);
    c.dataset.estado = 'pago'; c.dataset.pago = b.dataset.forma; renderAtd(c);
    fechar('mPagar');
    toast(`Pagamento de ${brl(serv + taxi)} registrado (${b.dataset.forma}). Entrou no total do mês 💰`);
  }));
  $('#btnEnviarFoto').addEventListener('click', () => {
    const c = atdAlvo; c.dataset.fotoEnviada = '1'; renderAtd(c); fechar('mFoto');
    if (c.dataset.id === 'mel') {
      $('#fotoVazia').classList.add('escondido'); $('#fotoFinal').classList.remove('escondido');
      $('#fotoLegenda').textContent = 'Enviada pela Carla às ' + horaAgora();
    }
    toast(`Foto enviada para ${c.dataset.cliente} 📷💜`);
  });
  $('#btnConfFalta').addEventListener('click', () => {
    const c = atdAlvo; c.dataset.estado = 'falta'; renderAtd(c);
    const li = document.createElement('li');
    li.innerHTML = '<span></span><span>08/12</span>';
    li.querySelector('span').textContent = `${c.dataset.cliente} · ${c.dataset.pet}`;
    $('#faltas').prepend(li);
    fechar('mFalta');
    toast(`Falta registrada no histórico de ${c.dataset.cliente}.`);
  });
  $$('.js-oferecer').forEach(b => b.addEventListener('click', () => toast('Mensagem de renovação enviada no WhatsApp da Fernanda 💬')));
  $('#btnVenderPacote').addEventListener('click', () => {
    fat.pacote += 160; fat.total += 160; renderFat();
    addRecebimento(`Hoje ${horaAgora()} · Pacote 4 banhos · Pix`, 160);
    toast('Venda de pacote registrada: R$ 160,00 somados ao mês 🎁');
  });

  /* ---------- Início ---------- */
  syncCliente(2);
  atualizaSaldo('Patrícia Souza');
  mostrarPasso();
</script>
</body>
</html>
```
