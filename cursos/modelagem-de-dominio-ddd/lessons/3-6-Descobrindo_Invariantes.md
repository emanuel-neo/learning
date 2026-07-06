---
module_number: 3
lesson_in_module: 6
lesson_number: 3-6
lesson_name: Descobrindo Invariantes
captured_date: 2026-07-06
course: modelagem-de-dominio-ddd
---

# Aula: Descobrindo Invariantes

## 1. Introdução

Nesta aula, você vai aprender a identificar **invariantes** em conceitos de domínio.

Uma invariante é uma regra que precisa permanecer verdadeira para que o conceito continue válido. Ela importa porque protege o modelo contra estados impossíveis, decisões inconsistentes e comportamentos que quebram a lógica do negócio.

Você vai usar isso quando estiver analisando entidades, estados, comportamentos e regras do domínio. Depois que você descobre que um Pedido pode estar “pago”, “cancelado” ou “enviado”, a próxima pergunta natural é: **quais regras nunca podem ser quebradas em cada situação?**

## 2. Teoria

Pense em uma invariante como uma frase do tipo:

> “Isto sempre precisa ser verdade.”

Ela não é apenas uma validação de formulário. Ela é uma regra essencial do domínio.

Exemplo simples:

> Um pedido cancelado não pode ser enviado.

Essa regra precisa ser verdadeira sempre. Se o sistema permitir enviar um pedido cancelado, o modelo aceitou uma situação inválida do ponto de vista do negócio.

Outro exemplo:

> Uma matrícula concluída deve ter uma data de conclusão.

Se uma matrícula está marcada como concluída, mas não possui data de conclusão, existe uma contradição no modelo.

Uma invariante costuma aparecer quando você combina:

- conceito;
- estado;
- comportamento;
- regra de negócio;
- consequência inválida.

A pergunta principal é:

> “O que nunca pode acontecer com este conceito?”

Ou:

> “O que precisa ser verdadeiro antes e depois de uma ação?”

Existem invariantes simples, como:

> O valor total de um pedido não pode ser negativo.

E invariantes mais contextuais, como:

> Um pedido só pode ser enviado se o pagamento tiver sido aprovado.

A primeira vale quase sempre, independentemente do estado. A segunda depende do fluxo do Pedido.

## 3. Exemplos simples

Exemplo 1: **Pedido**

Possíveis invariantes:

| Invariante | Por que importa |
|---|---|
| Um Pedido deve ter pelo menos um item antes de ser finalizado | Evita checkout vazio |
| Um Pedido cancelado não pode ser enviado | Protege o fluxo logístico |
| Um Pedido enviado não pode ter seus itens alterados | Evita divergência entre compra e entrega |
| O valor total do Pedido não pode ser negativo | Mantém consistência financeira |

Observe que cada regra protege uma condição essencial do Pedido.

Exemplo 2: **Matrícula**

Possíveis invariantes:

| Invariante | Por que importa |
|---|---|
| Uma Matrícula ativa deve estar associada a um aluno | Não existe matrícula sem estudante |
| Uma Matrícula concluída deve ter uma data de conclusão | O estado precisa ter evidência |
| Uma Matrícula cancelada não deve permitir novas avaliações | O vínculo foi encerrado |
| Um aluno não pode ter duas matrículas ativas no mesmo curso, se o domínio proibir isso | Evita duplicidade de vínculo |

Exemplo 3: **Fatura**

Possíveis invariantes:

| Invariante | Por que importa |
|---|---|
| Uma Fatura paga deve ter data de pagamento | O pagamento precisa ser rastreável |
| Uma Fatura cancelada não pode ser cobrada | Evita cobrança indevida |
| O valor pago não pode exceder o valor devido, salvo regra explícita de crédito | Protege consistência financeira |
| Uma Fatura vencida precisa ter uma data de vencimento anterior à data atual | Evita estado incoerente |

## 4. Casos de borda

Nem toda regra é uma invariante. Algumas regras podem ser políticas flexíveis.

Por exemplo:

> “Clientes bons recebem desconto.”

Isso provavelmente é uma política, não uma invariante, porque pode variar conforme campanha, segmento ou estratégia comercial.

Já esta regra tem cara de invariante:

> “Uma conta encerrada não pode receber novos lançamentos.”

Ela protege a integridade do conceito Conta.

Outro caso de borda: invariantes podem mudar conforme o contexto. Em um sistema, um Pedido pode precisar de pagamento antes do envio. Em outro, pode existir pagamento na entrega. Então a invariante correta depende do domínio real, não de uma regra genérica inventada pelo desenvolvedor.

Também existe o risco de criar invariantes cedo demais. Se você ainda não entendeu bem o ciclo de vida do conceito, pode transformar uma suposição em regra rígida.

## 5. Erros comuns

Um erro comum é confundir invariante com validação técnica.

Exemplo técnico:

> O campo `email` deve ter formato válido.

Isso pode ser importante, mas não necessariamente é uma invariante central do domínio.

Exemplo de domínio:

> Um Professor não pode aprovar a própria solicitação de promoção.

Aqui existe uma regra de negócio ligada a autoridade, conflito de interesse e processo.

Outro erro é escrever invariantes vagas:

> O pedido deve estar correto.

Isso não ajuda. Melhor seria:

> Um pedido finalizado deve ter pelo menos um item, endereço de entrega e forma de pagamento válida.

Também é comum esquecer que invariantes precisam ser protegidas durante mudanças de estado. Não basta dizer que um Pedido enviado é válido. Você precisa perguntar:

> “O que precisa ser verdade para mudar de pago para enviado?”

## 6. Boas práticas

Escreva invariantes como frases claras, usando linguagem do domínio.

Prefira:

> “Uma reserva confirmada deve possuir um hóspede responsável.”

Em vez de:

> “Objeto Reserva deve ter campo responsável preenchido.”

Relacione invariantes aos estados descobertos na aula anterior. Para cada estado, pergunte:

- o que é obrigatório neste estado?
- o que é proibido neste estado?
- que transição não pode acontecer?
- que informação precisa existir?
- que comportamento deve ser bloqueado?

Separe invariantes globais de invariantes por estado.

Exemplo global:

> Um Pedido não pode ter valor total negativo.

Exemplo por estado:

> Um Pedido entregue não pode ser cancelado diretamente, salvo processo de devolução.

Valide invariantes com especialistas usando exemplos concretos. Em vez de perguntar “essa regra é uma invariante?”, pergunte:

> “Pode existir um pedido enviado sem pagamento aprovado?”

A resposta costuma revelar a regra real.

## 7. Resumo da aula

Invariantes são regras que precisam permanecer verdadeiras para o conceito continuar válido.

Elas protegem o modelo contra situações impossíveis ou incoerentes.

Uma boa invariante é específica, ligada ao domínio e testável por exemplos.

Para descobri-las, observe estados, comportamentos permitidos, comportamentos proibidos e transições entre estados.

A pergunta central é:

> “O que nunca pode ser quebrado neste conceito?”

## 8. Exercício

Use o conceito **Pedido** em um e-commerce.

Liste:

1. três invariantes que valem para qualquer Pedido;
2. duas invariantes específicas para o estado “pago”;
3. duas invariantes específicas para o estado “cancelado”;
4. uma situação que pareceria válida tecnicamente, mas quebraria uma regra do domínio.

Não implemente nada. Foque apenas na análise do domínio.

---

## Resposta do exercício

Para o conceito **Pedido** em um e-commerce:

| Tipo | Invariante |
|---|---|
| Geral | Um Pedido deve ter pelo menos um item antes de ser finalizado. |
| Geral | O valor total do Pedido não pode ser negativo. |
| Geral | Um Pedido deve estar associado a um cliente antes do checkout. |
| Estado pago | Um Pedido pago deve ter um pagamento aprovado registrado. |
| Estado pago | Um Pedido pago não pode ter seus itens alterados sem gerar ajuste, cancelamento ou novo fluxo definido pelo domínio. |
| Estado cancelado | Um Pedido cancelado não pode ser enviado. |
| Estado cancelado | Um Pedido cancelado não deve aceitar novo pagamento. |

Uma situação tecnicamente possível, mas inválida no domínio, seria: alterar diretamente o status de um Pedido de `cancelado` para `enviado` no banco de dados. Tecnicamente o sistema talvez aceite o novo valor, mas isso quebra a regra de que um pedido cancelado não deve continuar o fluxo de entrega.
