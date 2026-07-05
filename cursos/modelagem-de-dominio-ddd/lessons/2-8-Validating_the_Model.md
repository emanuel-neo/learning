---
module_number: 2
lesson_in_module: 8
lesson_number: 2-8
lesson_name: Validating the Model
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Aula 2-8 — Validating the Model
**Módulo 2 — Knowledge Crunching**

---

## 1. Introdução

Nesta aula, você aprenderá a **validar o modelo** — verificar se os conceitos refinados realmente correspondem ao que o domínio faz, usando ciclos rápidos de feedback com especialistas e cenários concretos.

**O que vamos aprender:** Técnicas para testar suas definições de conceitos com pessoas do domínio, identificar lacunas e erros antes de modelar em profundidade ou escrever código, e usar o feedback para melhorar o modelo iterativamente.

**Por que isso importa?** Na aula anterior, você refinou conceitos até ficarem claros, precisos e testáveis — no papel. Mas "testável no papel" não é o mesmo que "correto no domínio real". Um modelo que ninguém validou é apenas uma hipótese elegante. Validação é o momento em que você descobre se entendeu o negócio de verdade — ou se ainda está projetando suas próprias suposições sobre o domínio.

**Onde será útil?** Imediatamente após refinar conceitos e antes de entrar na análise detalhada (Módulo 3). Também será útil em todo o ciclo de evolução do modelo: sempre que novos conceitos surgirem, regras mudarem ou especialistas discordarem, você volta a validar.

---

## 2. Teoria

### O que significa "validar o modelo"?

**Validar** significa submeter suas definições, cenários e suposições a verificação externa — principalmente com **especialistas do domínio** — para confirmar que o modelo reflete a realidade do negócio.

Validação responde a uma pergunta central:

> *"Se implementarmos exatamente o que está neste modelo, o sistema se comportará como o negócio espera?"*

Note a diferença:

| Atividade | Pergunta que responde |
|---|---|
| **Refinar** (aula anterior) | "Esta definição é clara e testável?" |
| **Validar** (esta aula) | "Esta definição está **correta** para o domínio?" |

Um conceito pode ser perfeitamente claro e ainda assim **errado**.

### Validação não é implementação

Validar o modelo **não** significa escrever código, criar banco de dados ou montar uma API. Significa usar artefatos leves — glossário, cenários escritos, esboços, cartões — para verificar o entendimento **antes** do investimento maior de análise e implementação.

```
Conceitos refinados
       ↓
Preparar artefatos de validação (cenários, exemplos)
       ↓
Apresentar ao especialista
       ↓
Coletar feedback (correto? incompleto? errado?)
       ↓
Ajustar modelo
       ↓
Repetir até estabilizar (ou até nova ambiguidade surgir)
```

Esse ciclo deve ser **rápido**. Sessões de 30–45 minutos com 3–5 conceitos valem mais do que um documento de 40 páginas que ninguém lê.

### O que validar?

Nesta fase do Knowledge Crunching, foque em:

| Elemento | O que verificar |
|---|---|
| **Definições** | O especialista concorda com o significado? |
| **Limites** | Os contra-exemplos fazem sentido para ele? |
| **Cenários** | Situações reais do dia a dia se encaixam no modelo? |
| **Regras implícitas** | O modelo captura restrições que você não documentou? |
| **Termos do glossário** | A Linguagem Ubíqua está alinhada com o vocabulário do time? |
| **Relações básicas** | "Um X tem um Y" — o especialista confirma? |

Ainda **não** é hora de validar detalhes de implementação, performance ou tecnologia.

### Técnicas de validação

#### 1. Walkthrough com cenários

Escreva **cenários narrativos** — histórias curtas do domínio — e pergunte ao especialista se o modelo cobre cada passo.

**Formato sugerido:**

```
Cenário: [Nome descritivo]
Ator: [Quem]
Situação inicial: [Estado do domínio]
Ação: [O que acontece]
Resultado esperado: [O que deveria ser verdade depois]
Conceitos envolvidos: [Lista]
```

Depois pergunte: *"Isso acontece assim na prática? Falta algo? Tem exceção?"*

#### 2. Teste de classificação

Apresente casos concretos (reais ou plausíveis) e peça ao especialista classificar:

> *"Isto é um [Conceito]? Sim ou não? Por quê?"*

Se ele hesita ou discorda de você, o modelo precisa de ajuste — não importa quão elegante esteja a definição.

#### 3. Teste de substituição em frases reais

Pegue frases que o especialista disse nas entrevistas e substitua os termos pelos nomes do seu glossário. Pergunte:

> *"Quando você disse 'processar o pedido', você quis dizer [Conceito A] ou [Conceito B]?"*

Isso conecta a Linguagem Ubíqua à fala natural do domínio.

#### 4. Validação cruzada entre especialistas

Quando possível, valide com **mais de uma pessoa** — de áreas diferentes, se aplicável. Divergências entre especialistas não são falha sua: são **informação valiosa** que indica ambiguidade ainda não resolvida ou diferença de contexto (Bounded Context, que veremos no Módulo 10).

#### 5. Prototipagem de papel (paper prototype)

Esboce fluxos em papel ou quadro branco: caixas com nomes de conceitos, setas entre eles, estados anotados. O especialista corrige em tempo real:

> *"Não, aqui não vai direto para Entregue — primeiro passa por Em Separação."*

Nenhum código necessário. O objetivo é **provocar correção**.

#### 6. Checklist de validação

Antes de considerar um conceito "validado", verifique:

- [ ] O especialista concorda com a definição sem ressalvas
- [ ] Pelo menos 2 exemplos reais foram confirmados
- [ ] Pelo menos 1 contra-exemplo foi confirmado
- [ ] Nenhuma regra importante ficou de fora
- [ ] O termo está alinhado com o vocabulário do time
- [ ] Não há conflito com outro conceito já validado

### Sinais de que a validação foi bem-sucedida

- O especialista diz coisas como: *"É exatamente isso"*, *"Nunca tinha pensado assim, mas faz sentido"*
- Ele **corrige detalhes**, não a estrutura inteira
- Ele consegue propor novos cenários que o modelo absorve sem quebrar
- Você consegue prever respostas antes de perguntar

### Sinais de que a validação falhou

- O especialista fica confuso ou precisa de longas explicações
- Ele diz: *"Depende"*, *"Às vezes sim, às vezes não"* — sem conseguir articular a condição
- Cenários reais do dia a dia **não se encaixam** no modelo
- Você precisa de muitas exceções ad hoc para cada novo caso
- Especialistas de áreas diferentes discordam radicalmente

Quando isso acontece, **não avance**. Volte a refinar, identifique novas ambiguidades ou colete mais informação.

### O papel do feedback loop

Evans chama atenção para a importância de **iteração com o domínio**. O modelo não é entregue de uma vez — ele **co-evolui** com o entendimento.

Um feedback loop saudável tem estas características:

| Característica | Por quê |
|---|---|
| **Curto** | Valida poucos conceitos por sessão |
| **Frequente** | Não espera o modelo "ficar pronto" |
| **Concreto** | Usa exemplos reais, não abstrações |
| **Documentado** | Registra o que mudou e por quê |
| **Respeitoso** | O especialista corrige o modelo, não é "testado" por você |

---

## 3. Exemplos Simples

### Exemplo 1: Validando "Pedido" — E-commerce

**Conceito refinado (da aula anterior):**

```
Conceito: Pedido
Definição: Confirmação de uma intenção de compra, contendo ao menos um item,
           um comprador identificado e um endereço de entrega.
           Existe somente após o pagamento ser autorizado.
```

**Sessão de validação — cenário apresentado ao especialista de vendas:**

> Maria adiciona 2 livros ao carrinho, informa endereço, paga com cartão. O cartão é aprovado. O sistema cria um Pedido.

**Pergunta:** *"Isso está correto?"*

**Resposta do especialista:** *"Sim, mas e se o cartão for recusado?"*

**Ajuste no modelo:** adicionar cenário de contra-exemplo validado:

> Carrinho com itens + pagamento recusado → **não** é Pedido. Permanece como Carrinho.

**Novo cenário validado:**

> João paga com boleto. O boleto é gerado, mas o pagamento ainda não foi confirmado. É Pedido?

**Resposta:** *"Não. Só vira Pedido quando o pagamento é confirmado. Antes disso é Pré-Pedido."*

**Resultado:** o modelo ganhou um novo conceito (**Pré-Pedido**) descoberto na validação — não na entrevista original.

### Exemplo 2: Validação cruzada — "Cliente" em logística vs. vendas

**Situação:** você refinou `Comprador` e `Destinatário` e apresenta ao time de logística.

**Cenário:**

> Empresa X compra 50 cadeiras. O Comprador é o departamento de compras. O Destinatário é o escritório de São Paulo.

**Pergunta ao logístico:** *"Faz sentido?"*

**Resposta:** *"Sim, mas pra gente o 'cliente' da entrega é sempre o Destinatário. O Comprador a gente nem vê."*

**Aprendizado validado:** em contextos diferentes, o mesmo termo coloquial ("cliente") mapeia para conceitos distintos. O glossário oficial está correto — mas você documenta que o time de logística usa "cliente" = `Destinatário`. Isso será útil quando chegarmos a Bounded Contexts.

### Exemplo 3: Teste de classificação — Biblioteca

**Conceito refinado:**

```
Conceito: Empréstimo
Definição: Período em que um livro está sob responsabilidade de um membro
           registrado, entre a data de retirada e a data de devolução (ou vencimento).
```

**Casos apresentados ao bibliotecário:**

| Caso | Sua classificação | Resposta do especialista |
|---|---|---|
| Maria retira livro e leva para casa | Empréstimo | ✅ Correto |
| Livro consultado apenas na sala de leitura | Empréstimo? | ❌ "Não. Consulta local não gera empréstimo." |
| Renovação online sem ir à biblioteca | Empréstimo novo? | ❌ "Não. É extensão do mesmo empréstimo." |

**Ajuste:** adicionar contra-exemplo validado e nota sobre renovação.

### Exemplo 4: Paper prototype — Sistema de reservas

Você desenha no quadro:

```
[Solicitação] → [Verificar disponibilidade] → [Confirmar reserva] → [Reserva ativa]
                                                      ↓
                                               [Cancelar reserva] → [Horário liberado]
```

**Especialista aponta:** *"Falta um passo. Depois de confirmar, enviamos email de confirmação. E se o cliente não confirmar em 24h, cancela automaticamente."*

**Resultado da validação:**
- Novo conceito: **Confirmação pendente** (estado intermediário)
- Nova regra: cancelamento automático após 24h sem confirmação

Nada disso estava no modelo refinado — emergiu porque o fluxo visual provocou a correção.

---

## 4. Casos de Borda

### O especialista valida, mas o modelo está errado para outro contexto

Um especialista de uma área pode confirmar um conceito que é inválido em outra área. Exemplo: "desconto" validado pelo time comercial, mas o financeiro tem regras que o comercial desconhece.

**O que fazer:** validação cruzada. Se houver conflito, documente como ambiguidade contextual — não force uma definição única prematuramente.

### O especialista não tem tempo ou interesse

Alguns especialistas são difíceis de agendar ou respondem com "está bom" sem engajar.

**O que fazer:**
- Prepare sessões **curtas e focadas** (15–20 min, 2 conceitos)
- Leve **casos concretos** em vez de definições abstratas
- Peça para ele **contar uma história recente** e você mapeia ao vivo
- Se necessário, encontre um **substituto** com conhecimento equivalente

### O especialista propõe mudança que quebra tudo

Às vezes, na validação, o especialista diz: *"Na verdade, pedido e pré-pedido são a mesma coisa pra gente."*

**O que fazer:** não descarte imediatamente seu modelo nem aceite cegamente. Explore:

> *"Me dê um exemplo onde vocês tratam diferente. E um onde tratam igual."*

Se realmente são a mesma coisa no domínio dele, seu refinamento pode ter **super-dividido**. Se são diferentes em algum caso, a definição precisa capturar a condição.

### Validação que parece bem-sucedida, mas é superficial

O especialista diz "sim" para tudo porque confia em você — ou porque não leu com atenção.

**O que fazer:** use o **teste de classificação** com casos **limítrofes** (não óbvios). Casos fáceis validam pouco. Casos difíceis revelam profundidade.

### Modelo validado hoje, inválido amanhã

Regras de negócio mudam. Validação não é evento único — é **contínuo**. Quando o negócio muda, o modelo precisa ser re-validado.

---

## 5. Erros Comuns

### Validar só com desenvolvedores

Desenvolvedores validam coerência técnica, não correção de domínio. Sem o especialista, você está validando suas próprias suposições em círculo.

### Apresentar o modelo como "pronto"

Se você chega dizendo *"O modelo está fechado, só preciso que você aprove"*, o especialista tende a concordar por educação. Chegue com *"Quero testar se entendi corretamente"*.

### Validar muitos conceitos de uma vez

Sessões com 15 conceitos geram fadiga e feedback superficial. Prefira **3 a 5 conceitos** por sessão, com cenários para cada um.

### Ignorar discordâncias

Quando o especialista diz *"Hmm, não é bem assim"*, muitos desenvolvedores minimizam: *"Ah, mas no geral está certo."* A discordância **é** o feedback. Investigue.

### Não documentar o que mudou

Você valida, ajusta o glossário na cabeça, e na próxima semana ninguém lembra por que `Pré-Pedido` existe. Toda validação deve gerar **registro**: o que mudou, quem confirmou, qual cenário motivou.

### Confundir validação com aprovação de projeto

O especialista valida o **modelo do domínio**, não cronograma, arquitetura ou escolha de tecnologia. Mantenha o foco.

### Pular validação porque "já fizemos muitas entrevistas"

Entrevistas **coletam** conhecimento. Validação **testa** o que você fez com esse conhecimento. São etapas diferentes.

---

## 6. Boas Práticas

1. **Prepare antes da sessão** — envie (ou mostre) os conceitos e cenários com antecedência mínima de contexto. Não improvise na hora.

2. **Use a voz do domínio** — durante a validação, fale os termos do glossário, mas escute atentamente os termos que o especialista usa. Novos termos podem indicar lacunas.

3. **Registre literalmente** — anote frases exatas do especialista. Elas são ouro para cenários futuros e para a Linguagem Ubíqua.

4. **Valide cenários negativos** — não só o "caminho feliz". Pergunte: *"O que acontece quando dá errado?"*

5. **Celebre correções** — quando o especialista corrige seu modelo, isso é sucesso, não fracasso. A validação funcionou.

6. **Defina "pronto o suficiente"** — um conceito validado não precisa ser perfeito para sempre. Precisa ser **suficientemente correto** para avançar para a análise (Módulo 3). Perfeição vem com iteração.

7. **Mantenha um log de validação** — tabela simples:

| Data | Conceito | Validado com | Resultado | Ajustes |
|---|---|---|---|---|
| 05/07 | Pedido | Ana (Vendas) | Ajustado | Adicionado Pré-Pedido |

8. **Re-valide após mudanças grandes** — se o negócio muda uma regra, volte ao especialista antes de alterar o modelo.

---

## 7. Resumo da Aula

- **Validar** é verificar se o modelo refinado corresponde à realidade do domínio — não apenas se está bem escrito.
- Validação usa **feedback loops curtos e frequentes** com especialistas, baseados em cenários concretos.
- Técnicas principais: walkthrough de cenários, teste de classificação, validação cruzada e prototipagem de papel.
- Um conceito **claro mas errado** é pior que um conceito vago — validação é o antídoto.
- Sinais de sucesso: especialista corrige detalhes, propõe cenários, concorda com contra-exemplos.
- Sinais de falha: hesitação, "depende" sem condição, cenários reais que não se encaixam.
- Validação **não é evento único** — o modelo co-evolui com o domínio.
- Com esta aula, você **conclui o Módulo 2 — Knowledge Crunching**. No Módulo 3, entraremos na **análise detalhada de conceitos** (responsabilidades, comportamentos, estados, invariantes).

---

## 8. Exercício

**Contexto:** Você está modelando um sistema de **delivery de comida**. Após entrevistas e refinamento, você tem estes conceitos:

```
Conceito: Pedido
Definição: Solicitação de refeições feita por um Cliente, contendo itens de um Restaurante,
           com endereço de entrega e forma de pagamento definidos.

Conceito: Entrega
Definição: Transporte do pedido do restaurante até o endereço do cliente,
           realizada por um Entregador.

Conceito: Cliente
Definição: Pessoa que faz pedidos pelo aplicativo.
```

**Sua tarefa:**

1. Escreva **3 cenários narrativos** (formato da aula) que poderiam ser usados para validar esses conceitos com um especialista do domínio. Pelo menos um cenário deve ser um **caminho feliz**, um deve envolver uma **situação de erro ou exceção**, e um deve ser um **caso limítrofe** (onde não é óbvio se um conceito se aplica).

2. Para o caso limítrofe, indique **qual pergunta você faria** ao especialista e **o que uma resposta "sim" vs. "não" implicaria** para o modelo.

3. Liste **2 sinais** que indicariam que essas definições **passaram** na validação e **2 sinais** que indicariam que **falharam**.

*Não é necessário resolver ambiguidades agora — foque em preparar uma sessão de validação bem estruturada.*

---

## Resposta do Exercício

### 1. Cenários narrativos

#### Cenário A — Caminho feliz: Pedido confirmado e entregue

```
Cenário: Pedido noturno entregue com sucesso
Ator: Carla (Cliente), Restaurante Sabor Caseiro, Entregador Marcos
Situação inicial: Carla está logada no app, o restaurante está aberto e aceitando pedidos.
Ação: Carla monta um pedido de 2 pratos + bebida, informa endereço e paga com cartão
      (aprovado). O restaurante aceita, prepara a comida, Marcos retira no balcão e
      leva até o endereço de Carla, que confirma recebimento no app.
Resultado esperado: Existe um Pedido com itens, restaurante e pagamento definidos.
                    Existe uma Entrega vinculada a esse Pedido, realizada por Marcos
                    até o endereço informado. Carla é a Cliente que originou o Pedido.
Conceitos envolvidos: Cliente, Pedido, Entrega
```

**Pergunta ao especialista:** *"Esse fluxo está correto? Em que momento exatamente o Pedido 'nasce' — no pagamento aprovado ou quando o restaurante aceita?"*

---

#### Cenário B — Erro/exceção: Restaurante cancela após aceitar

```
Cenário: Cancelamento por falta de ingrediente
Ator: Pedro (Cliente), Restaurante Pizza Norte
Situação inicial: Pedro fez um Pedido de pizza, pagamento aprovado, restaurante aceitou.
Ação: O restaurante descobre que não tem o ingrediente principal e cancela o pedido.
      O sistema estorna o pagamento e notifica Pedro.
Resultado esperado: O Pedido existiu (foi criado e aceito), mas foi cancelado antes de
                    qualquer Entrega começar. Não deve existir Entrega concluída —
                    no máximo uma Entrega cancelada ou nem iniciada.
Conceitos envolvidos: Pedido, Entrega (ausência ou cancelamento)
```

**Pergunta ao especialista:** *"Quando o restaurante cancela, o Pedido deixa de existir ou continua existindo em estado 'cancelado'? E a Entrega — ela chega a ser criada ou só existe se o entregador for designado?"*

---

#### Cenário C — Caso limítrofe: Pedido para retirada no balcão

```
Cenário: Cliente retira pessoalmente no restaurante
Ator: Lucas (Cliente), Restaurante Burger House
Situação inicial: Lucas escolhe a opção "Retirar no local" em vez de entrega.
Ação: Lucas monta o pedido, paga com PIX (aprovado), o restaurante prepara e Lucas
      busca a comida no balcão. Nenhum Entregador participa.
Resultado esperado (hipótese a validar): Existe um Pedido, mas talvez não exista
                    Entrega — ou Entrega tem significado diferente neste caso.
Conceitos envolvidos: Pedido, Entrega, Cliente
```

---

### 2. Caso limítrofe — pergunta e implicações

**Pergunta ao especialista:**

> *"Quando o cliente escolhe 'retirar no local' e busca a comida no balcão, isso conta como uma Entrega no nosso domínio?"*

| Resposta | Implicação para o modelo |
|---|---|
| **Sim** | `Entrega` precisa ser generalizada: não é só "transporte por Entregador", mas qualquer forma de o pedido chegar ao cliente — incluindo retirada no balcão. A definição atual está **incompleta** e deve ser ampliada. |
| **Não** | `Entrega` é exclusivamente o transporte por Entregador até um endereço. Retirada no balcão é outro fluxo — talvez `Retirada` seja um conceito separado, ou o Pedido tem um modo de atendimento (`Entrega` vs. `Retirada`). A definição atual de Entrega pode estar **correta**, mas falta modelar o fluxo alternativo. |

**Pergunta complementar (se a resposta for "não"):**

> *"O Lucas ainda é Cliente nesse caso, mesmo sem entrega? E o Pedido tem a mesma estrutura?"*

Isso valida se `Cliente` e `Pedido` são independentes do modo de atendimento.

---

### 3. Sinais de validação

#### Sinais de que as definições **passaram**

1. **O especialista confirma os cenários A e B sem reestruturar o modelo** — corrige apenas detalhes (ex.: "o pedido nasce no pagamento, não no aceite do restaurante") e concorda com os contra-exemplos propostos.

2. **Ele propõe novos cenários espontaneamente** que o modelo absorve (ex.: "e se o entregador derrubar a comida no caminho?") — sinal de que a estrutura conceitual é sólida o suficiente para estender.

#### Sinais de que as definições **falharam**

1. **O especialista hesita ou discorda no caso limítrofe (retirada no balcão)** — e não consegue articular uma regra clara. Isso indica que `Entrega` (ou o fluxo de atendimento) ainda está mal definido.

2. **Especialistas de operações e produto discordam sobre quando o Pedido existe** — um diz que existe ao clicar "finalizar", outro diz que só após pagamento. A definição atual de Pedido está **ambígua** e precisa voltar para refinamento antes de avançar.

---

### O que essa resposta demonstra

| Técnica aplicada | Onde |
|---|---|
| Walkthrough com cenários | 3 cenários no formato da aula (feliz, erro, limítrofe) |
| Teste de classificação | Caso limítrofe com pergunta sim/não sobre Entrega |
| Implicação de feedback | Tabela sim/não com impacto no modelo |
| Cenário negativo | Cancelamento pelo restaurante antes da entrega |
| Sinais de validação | 2 pass / 2 fail alinhados com a teoria da aula |
