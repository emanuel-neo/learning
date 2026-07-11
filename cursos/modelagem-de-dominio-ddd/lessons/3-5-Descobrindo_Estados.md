---
module_number: 3
lesson_in_module: 5
lesson_number: 3-5
lesson_name: Descobrindo Estados
captured_date: 2026-07-06
course: modelagem-de-dominio-ddd
---

# Aula: Descobrindo Estados

## 1. Introduction

Nesta aula, você vai aprender a descobrir **estados** dentro de um conceito de domínio.

Um estado representa uma condição significativa em que um conceito pode estar durante seu ciclo de vida. Ele importa porque muitas regras de negócio dependem disso: uma inscrição pode estar pendente, ativa ou cancelada; um pedido pode estar aberto, pago, enviado ou entregue.

Isso será útil quando você precisar entender por que certas ações são permitidas em alguns momentos e proibidas em outros.

## 2. Theory

Até aqui, você já analisou conceitos, responsabilidades e comportamentos. Agora a pergunta muda um pouco.

Em vez de perguntar apenas:

> "O que este conceito faz?"

Você passa a perguntar:

> "Em que condições este conceito pode estar?"

Um estado não é qualquer atributo. Ele precisa alterar o significado do conceito ou afetar o que pode acontecer com ele.

Por exemplo, em um sistema de reservas, uma reserva com `status = confirmada` não se comporta igual a uma reserva `cancelada`. A reserva cancelada pode impedir pagamento, check-in ou alteração de datas.

Estados normalmente aparecem quando existem:

- mudanças ao longo do tempo;
- ações que só fazem sentido em certas condições;
- regras diferentes dependendo da situação;
- nomes usados pelos especialistas, como "pendente", "aprovado", "bloqueado", "expirado".

Um bom estado responde a uma pergunta prática:

> "Saber isso muda alguma decisão de negócio?"

Se a resposta for sim, provavelmente é um estado relevante.

## 3. Simple Examples

Exemplo 1: **Pedido**

Estados possíveis:

- rascunho;
- aguardando pagamento;
- pago;
- enviado;
- entregue;
- cancelado.

Cada estado muda os comportamentos permitidos. Um pedido entregue não deveria voltar para "aguardando pagamento". Um pedido cancelado não deveria ser enviado.

Exemplo 2: **Matrícula**

Estados possíveis:

- solicitada;
- ativa;
- trancada;
- concluída;
- cancelada.

A matrícula ativa permite acesso ao curso. A matrícula trancada pode manter vínculo, mas bloquear atividades. A concluída indica que o ciclo terminou.

Exemplo 3: **Fatura**

Estados possíveis:

- aberta;
- vencida;
- paga;
- contestada;
- cancelada.

Aqui o estado influencia cobrança, multa, notificações e permissões de alteração.

## 4. Edge Cases

Alguns conceitos parecem ter estado, mas na verdade têm apenas uma classificação simples.

Por exemplo, "cliente pessoa física" e "cliente pessoa jurídica" pode ser tipo, não estado, porque não representa necessariamente uma fase do ciclo de vida.

Outro caso comum é confundir estado com evento. "Pagamento recebido" é um acontecimento. "Pago" é o estado resultante.

Também existem estados temporários, como "processando", "em análise" ou "sincronizando". Eles podem ser importantes, mas só devem entrar no modelo se tiverem significado real para o domínio, não apenas para a tecnologia.

## 5. Common Mistakes

Um erro comum é transformar todo atributo em estado. "Cor", "nome" ou "data de criação" geralmente são atributos, não estados.

Outro erro é criar estados técnicos demais, como "salvo no banco", "carregado" ou "erro HTTP". Isso descreve infraestrutura, não o domínio.

Também é comum ignorar estados implícitos. Se o especialista diz "esse contrato ainda não vale", talvez exista um estado "pendente de ativação", mesmo que ninguém tenha nomeado isso formalmente.

## 6. Best Practices

Nomeie estados com termos do domínio. Se especialistas dizem "em análise", use "em análise", não um nome inventado como "fase 2".

Relacione cada estado com comportamentos permitidos e proibidos. Isso ajuda a descobrir regras importantes.

Procure o ciclo de vida do conceito: nascimento, evolução, pausas, conclusão e encerramento.

Separe estado de evento: evento é algo que aconteceu; estado é a condição atual depois disso.

Valide os estados com frases simples:

> "Quando uma reserva está confirmada, ela pode ser cancelada?"
> "Quando uma matrícula está trancada, o aluno pode acessar avaliações?"

## 7. Lesson Summary

Estados descrevem condições significativas de um conceito ao longo do tempo.

Eles são importantes quando afetam regras, permissões, comportamentos ou decisões de negócio.

Nem todo atributo é estado. Um estado precisa mudar o significado operacional do conceito.

Para descobrir estados, observe ciclos de vida, restrições, linguagem dos especialistas e diferenças de comportamento.

## 8. Exercise

Escolha o conceito **Pedido** em um e-commerce.

Liste:

1. cinco estados possíveis para um Pedido;
2. uma ação permitida em cada estado;
3. uma ação proibida em pelo menos dois desses estados;
4. um evento que poderia causar a mudança de um estado para outro.

Não precisa implementar nada. Foque apenas na análise do domínio.

---

## Exercise Answer

Para o conceito **Pedido** em um e-commerce:

| Estado | Ação permitida |
|---|---|
| **Rascunho** | Adicionar ou remover itens |
| **Aguardando pagamento** | Realizar pagamento |
| **Pago** | Preparar pedido para envio |
| **Enviado** | Consultar rastreamento |
| **Entregue** | Solicitar avaliação ou devolução, se permitido |

Ações proibidas:

| Estado | Ação proibida | Motivo |
|---|---|---|
| **Entregue** | Alterar itens do pedido | O ciclo principal do pedido já foi concluído |
| **Cancelado** | Enviar o pedido | Um pedido cancelado não deve continuar o fluxo de entrega |
| **Aguardando pagamento** | Marcar como entregue | O pedido ainda nem foi confirmado financeiramente |

Eventos que mudam estados:

| Evento | Transição |
|---|---|
| **Pedido criado** | inexistente -> rascunho |
| **Checkout finalizado** | rascunho -> aguardando pagamento |
| **Pagamento aprovado** | aguardando pagamento -> pago |
| **Pedido despachado** | pago -> enviado |
| **Entrega confirmada** | enviado -> entregue |
| **Pedido cancelado** | rascunho/aguardando pagamento/pago -> cancelado, conforme regras do domínio |

A ideia central é: estado não é só uma etiqueta. Ele controla quais comportamentos fazem sentido naquele momento do ciclo de vida do Pedido.
