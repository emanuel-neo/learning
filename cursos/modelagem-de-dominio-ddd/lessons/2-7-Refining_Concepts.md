---
module_number: 2
lesson_in_module: 7
lesson_number: 2-7
lesson_name: Refining Concepts
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Aula 2-7 — Refining Concepts
**Módulo 2 — Knowledge Crunching**

---

## 1. Introdução

Nesta aula, você aprenderá a **refinar conceitos** — transformar ideias brutas, termos vagos e definições provisórias em conceitos claros, precisos e testáveis.

**O que vamos aprender:** Técnicas iterativas para afiar definições de conceitos, resolver ambiguidades documentadas, estabelecer limites claros e produzir definições que possam ser validadas com especialistas do domínio.

**Por que isso importa?** Nas aulas anteriores, você descobriu conceitos candidatos, montou um glossário inicial da Linguagem Ubíqua e identificou ambiguidades. Mas um glossário cheio de termos ainda não é um modelo confiável. Conceitos mal definidos geram código ambíguo, regras de negócio inconsistentes e discussões intermináveis no time. Refinar conceitos é o passo que separa "achamos que entendemos" de "sabemos exatamente o que este conceito significa".

**Onde será útil?** Imediatamente após identificar ambiguidades e antes de validar o modelo com especialistas. É aqui que o Knowledge Crunching deixa de ser coleta de informação e passa a ser **construção de conhecimento compartilhado**. Também será útil sempre que o modelo evoluir — refinamento não acontece uma vez só.

---

## 2. Teoria

### O que significa "refinar" um conceito?

**Refinar** significa iterar sobre uma definição provisória até que ela seja:

| Critério | O que significa |
|---|---|
| **Clara** | Qualquer pessoa do time entende o mesmo significado |
| **Precisa** | Não admite interpretações conflitantes |
| **Delimitada** | Fica claro o que pertence ao conceito e o que não pertence |
| **Testável** | Você consegue verificar se algo é ou não é uma instância do conceito |
| **Útil** | Ajuda a tomar decisões de modelagem e implementação |

Um conceito refinado responde, no mínimo, a estas perguntas:

1. **O que é?** — definição em uma ou duas frases
2. **O que não é?** — limites e confusões comuns
3. **Quando existe?** — condições de existência ou criação
4. **Como se identifica?** — atributos ou critérios distintivos
5. **Com quem se relaciona?** — conexões com outros conceitos (sem detalhar ainda)

### Refinamento não é análise profunda (ainda)

É importante distinguir refinamento de análise detalhada:

- **Refinamento** (esta aula): definir *o que o conceito é* com clareza
- **Análise de conceito** (Módulo 3): explorar responsabilidades, comportamentos, estados e invariantes

Nesta fase, você ainda não precisa modelar comportamentos ou regras complexas. Precisa garantir que o **nome e a definição** estão corretos.

### O ciclo de refinamento

```
Conceito candidato
       ↓
Identificar problemas (ambiguidade, vagueza, sobreposição)
       ↓
Propor definição refinada
       ↓
Testar com exemplos e contra-exemplos
       ↓
Validar com especialista (próxima aula)
       ↓
Ajustar se necessário → repetir
```

Refinamento é **iterativo**. Raramente você acerta na primeira tentativa.

### Técnicas de refinamento

#### 1. Template de definição

Use um formato consistente para cada conceito:

```
Conceito: [Nome]
Definição: [Uma frase clara]
Não confundir com: [Conceitos próximos]
Exemplo: [Situação concreta do domínio]
Contra-exemplo: [Algo que parece ser, mas não é]
```

#### 2. Exemplos e contra-exemplos

A melhor forma de testar uma definição é perguntar:

> "Este caso é um **[conceito]**? Por quê?"

Se você ou o especialista hesitam, a definição ainda não está refinada.

#### 3. Resolução de ambiguidades

Pegue cada ambiguidade documentada na aula anterior e resolva-a explicitamente:

| Ambiguidade | Resolução |
|---|---|
| Mesmo termo, significados diferentes | Renomear ou qualificar (ex.: `ClienteComprador` vs. `ClienteDestinatario`) |
| Termos diferentes, mesmo significado | Escolher um termo oficial e registrar sinônimos proibidos |
| Termo vago | Substituir por conceito específico ou decompor em subconceitos |
| Significado dependente de contexto | Delimitar por contexto (Bounded Context virá no Módulo 10) |

#### 4. Teste de substituição

Substitua o termo em frases reais do domínio. Se a frase continua fazendo sentido em **todos** os contextos onde o termo aparece, a definição provavelmente está boa. Se quebra em algum contexto, você encontrou um limite.

#### 5. Teste de novato

Explique o conceito para alguém que não conhece o domínio (ou imagine fazendo isso). Se a pessoa consegue classificar novos casos corretamente, a definição é testável.

### Sinais de que um conceito precisa de mais refinamento

- A definição usa palavras vagas: "gerencia", "processa", "lida com"
- Dois conceitos têm definições quase idênticas
- Especialistas discordam sobre se um caso real "é ou não é" o conceito
- O nome do conceito é um substantivo genérico: "item", "registro", "entidade"
- Você precisa de muitas exceções na definição ("exceto quando...", "a menos que...")

### O que torna uma definição "testável"?

Uma definição é testável quando você consegue criar um **critério de classificação** — uma pergunta sim/não ou um conjunto de condições verificáveis.

**Ruim (não testável):**
> "Pedido é uma solicitação de compra processada pelo sistema."

O que é "processada"? Quando vira pedido?

**Bom (testável):**
> "Pedido é a confirmação de uma intenção de compra, contendo ao menos um item, um comprador identificado e um endereço de entrega. Um pedido existe somente após o pagamento ser autorizado."

Agora você pode testar: "Uma cesta abandonada é um pedido?" → Não, porque não houve confirmação nem pagamento autorizado.

---

## 3. Exemplos Simples

### Exemplo 1: De candidato a refinado — Biblioteca

**Conceito candidato (descoberto na entrevista):**
> "Empréstimo — quando alguém pega um livro"

**Problemas identificados:**
- "Alguém" é vago — membro? visitante?
- "Pega um livro" — e se for renovação? E se for reserva?
- Não define quando o empréstimo começa e termina

**Conceito refinado:**

```
Conceito: Empréstimo
Definição: Período em que um livro está sob responsabilidade de um membro 
           registrado, entre a data de retirada e a data de devolução (ou vencimento).
Não confundir com: Solicitação de empréstimo (pedido antes da retirada física)
Exemplo: Maria retira "Dom Casmurro" em 01/07 e deve devolver até 15/07.
Contra-exemplo: O livro está na estante disponível — isso não é um empréstimo.
```

### Exemplo 2: Resolvendo homonímia — E-commerce

**Ambiguidade documentada:**
> "Cliente" significa quem compra (time de vendas) ou quem recebe a entrega (time de logística).

**Refinamento:**

```
Conceito: Comprador
Definição: Pessoa ou organização que realiza o pagamento de um pedido.

Conceito: Destinatário
Definição: Pessoa ou endereço que recebe a entrega física de um pedido.

Nota: Um Comprador pode ser o mesmo que o Destinatário, mas são papéis distintos.
```

A palavra "cliente" sai do glossário oficial (ou vira termo genérico fora do modelo).

### Exemplo 3: Decompondo termo vago — Sistema de reservas

**Conceito candidato:**
> "Processar reserva"

**Problema:** "Processar" não é um conceito — é um verbo genérico que esconde várias operações.

**Refinamento — decomposição:**

| Verbo vago | Conceito refinado |
|---|---|
| "Processar reserva" | **Confirmar reserva** — tornar a reserva efetiva após verificar disponibilidade |
| | **Cancelar reserva** — liberar o horário e notificar o cliente |
| | **Alterar reserva** — mudar data/horário mantendo a mesma reserva (mesmo ID) |

Cada conceito agora tem definição testável.

### Exemplo 4: Teste com contra-exemplo — Clínica médica

**Definição candidata:**
> "Consulta é um atendimento médico."

**Teste:**
- Uma triagem de enfermagem é uma consulta? → Não claro.
- Uma teleconsulta é uma consulta? → Provavelmente sim.
- Um retorno (follow-up) é uma consulta? → Sim, mas é um tipo diferente?

**Definição refinada:**
> "Consulta é um encontro agendado entre um paciente e um profissional de saúde habilitado (médico, dentista, psicólogo) para avaliação, diagnóstico ou acompanhamento clínico."

**Contra-exemplo:** Triagem de enfermagem não é consulta — não envolve profissional habilitado para diagnóstico.

---

## 4. Casos de Borda

### Conceito que parece um só, mas são dois

Às vezes, durante o refinamento, você descobre que um conceito candidato na verdade são dois:

> "Conta" no banco — é a conta financeira (saldo, movimentações) ou a conta de acesso (login, senha)?

O refinamento pode revelar que você precisa **dividir** um conceito. Isso é normal e desejável.

### Conceito que parece dois, mas é um só

O oposto também acontece:

> "Reserva" e "agendamento" — são coisas diferentes ou sinônimos?

Se especialistas usam os termos de forma intercambiável em todos os contextos, provavelmente é um único conceito. Escolha um nome e unifique.

### Definição correta, nome errado

O conceito está claro, mas o nome induz ao erro:

> Conceito: período de teste gratuito de 7 dias
> Nome atual: "Assinatura" — mas assinatura implica pagamento

Refinamento inclui **renomear** quando o nome atrapalha o entendimento.

### Conceito válido em um contexto, inválido em outro

> "Produto" no catálogo (o que se vende) vs. "produto" no estoque (unidade física)

Pode ser que você precise de dois conceitos (`ProdutoCatalogo` e `ItemEstoque`) ou que isso só faça sentido delimitar quando estudar Bounded Contexts. Por ora, documente o conflito e proponha nomes distintos.

### Especialistas discordam mesmo após refinamento

Se, após aplicar todas as técnicas, os especialistas ainda discordam, isso não é falha do refinamento — é um **sinal de regra de negócio não formalizada**. Documente a divergência e leve para validação (próxima aula). O refinamento expôs um problema real.

---

## 5. Erros Comuns

### Refinar cedo demais

Tentar definir conceitos perfeitos antes de ter coletado informação suficiente. Refinamento vem **depois** da descoberta e identificação de ambiguidades, não durante a primeira entrevista.

### Refinar sem resolver ambiguidades

Ignorar a lista de ambiguidades e "refinar" conceitos que ainda têm significados conflitantes. Você estará polindo uma definição errada.

### Definições circulares

> "Pedido é um registro de pedido no sistema."

A definição usa o próprio termo ou um sinônimo. Não testa nada.

### Excesso de detalhe nesta fase

> "Pedido tem 47 atributos, 12 estados e 8 transições..."

Isso é análise de conceito (Módulo 3), não refinamento. Nesta fase, foque em **o que é** e **o que não é**.

### Aceitar a primeira definição do especialista sem testar

Especialistas às vezes definem por intuição. Teste com exemplos e contra-exemplos antes de aceitar.

### Criar conceitos que não existem no domínio

Inventar nomes técnicos que ninguém usa ("OrderAggregate", "CustomerEntity") em vez de termos do domínio. O refinamento deve aproximar o modelo da linguagem dos especialistas, não afastá-lo.

---

## 6. Boas Práticas

1. **Use um template consistente** — mesmo formato para todos os conceitos facilita comparação e revisão.

2. **Sempre inclua contra-exemplos** — são tão valiosos quanto exemplos positivos.

3. **Resolva ambiguidades explicitamente** — não deixe "para depois". Cada ambiguidade resolvida é uma decisão documentada.

4. **Prefira renomear a explicar** — se a definição precisa de parágrafo para distinguir de outro conceito, provavelmente o nome está errado.

5. **Limite o escopo da definição** — uma ou duas frases. Se precisa de mais, talvez sejam dois conceitos.

6. **Revise em pares** — outro desenvolvedor ou analista lê suas definições e tenta classificar casos. Divergências indicam refinamento incompleto.

7. **Mantenha um registro de decisões** — quando você renomeia, divide ou une conceitos, documente o porquê. Isso evita rediscussão futura.

8. **Marque o nível de confiança** — use algo como: 🟢 validado, 🟡 refinado mas não validado, 🔴 candidato. Isso ajuda a priorizar o que levar para a validação.

---

## 7. Resumo da Aula

- **Refinar conceitos** é transformar definições provisórias em definições claras, precisas, delimitadas e testáveis.
- Acontece **depois** de descobrir conceitos e identificar ambiguidades, e **antes** de validar com especialistas.
- Use técnicas como template de definição, exemplos/contra-exemplos, resolução de ambiguidades e testes de substituição.
- Uma definição testável permite classificar casos reais com critérios verificáveis.
- Refinamento pode revelar que um conceito precisa ser **dividido**, **unificado** ou **renomeado**.
- Não confunda refinamento com análise profunda — aqui você define *o que é*, não *como se comporta*.
- O processo é iterativo: refine, teste, ajuste, repita.

---

## 8. Exercício

Considere o domínio de uma **plataforma de delivery de comida** (como iFood ou Rappi). Após entrevistas, você coletou estes **conceitos candidatos** e **ambiguidades**:

**Conceitos candidatos:**
- Pedido
- Entrega
- Restaurante
- Taxa

**Ambiguidades documentadas:**
1. "Pedido" — o time de produto diz que pedido existe desde que o cliente clica em "finalizar". O time financeiro diz que pedido só existe após confirmação do pagamento.
2. "Entrega" — logística usa para o trajeto do entregador. O app usa para o pedido completo (comida + trajeto).
3. "Taxa" — pode ser taxa de entrega, taxa de serviço da plataforma, ou gorjeta do entregador.

**Sua tarefa:**

1. Escolha **dois** dos quatro conceitos candidatos.
2. Para cada um, produza uma **definição refinada** usando o template (definição, não confundir com, exemplo, contra-exemplo).
3. Resolva explicitamente a ambiguidade relacionada a cada conceito escolhido.
4. Crie **um contra-exemplo** adicional que teste os limites da sua definição.

*Não é necessário cobrir todos os quatro conceitos — foque em fazer um refinamento de qualidade para os dois escolhidos.*

---

## Resposta do Exercício

Abaixo está uma resposta completa para **dois conceitos**: **Pedido** e **Taxa**.

### 1. Pedido

**Ambiguidade a resolver:**  
"Pedido" existe ao clicar em "finalizar" (produto) ou só após confirmação do pagamento (financeiro)?

**Resolução:**  
São momentos diferentes do fluxo. O clique em "finalizar" cria uma **intenção de compra**; o **Pedido** só existe quando o pagamento é confirmado.

```
Conceito: Pedido
Definição: Confirmação de uma compra de itens de um restaurante, com comprador 
           identificado, endereço de entrega e pagamento autorizado. Um pedido 
           possui um identificador único e entra no fluxo operacional do restaurante 
           e da logística.
Não confundir com: Carrinho (seleção antes de finalizar) ou Intenção de Compra 
                    (estado entre "finalizar" e confirmação do pagamento)
Exemplo: João finaliza o carrinho às 19h02, o pagamento é aprovado às 19h03 — 
         nesse momento nasce o Pedido #78421.
Contra-exemplo: João abandona o carrinho após clicar em "finalizar" mas antes 
                do pagamento ser aprovado — isso não é um Pedido.
```

**Contra-exemplo adicional (teste de limite):**  
O restaurante aceita pedidos por telefone e registra manualmente no sistema. Se o operador anota os itens mas ainda não confirmou pagamento ou aceite do restaurante, isso **não** é um Pedido no sentido do modelo — é uma solicitação pendente.

---

### 2. Taxa

**Ambiguidade a resolver:**  
"Taxa" pode ser taxa de entrega, taxa de serviço da plataforma ou gorjeta do entregador.

**Resolução:**  
"Taxa" é termo genérico demais. Dividir em três conceitos distintos e remover "Taxa" do glossário oficial.

```
Conceito: Taxa de Entrega
Definição: Valor cobrado do comprador pelo deslocamento do pedido até o 
           endereço de entrega, calculado com base em distância, demanda ou 
           política do restaurante/plataforma.
Não confundir com: Taxa de Serviço (cobrança da plataforma) ou Gorjeta (valor 
                    opcional para o entregador)
Exemplo: Pedido de R$ 45,00 com Taxa de Entrega de R$ 7,90 para entrega em 4,2 km.
Contra-exemplo: Os R$ 3,00 que o cliente adiciona como gratificação ao entregador 
                 — isso é Gorjeta, não Taxa de Entrega.
```

```
Conceito: Taxa de Serviço
Definição: Valor cobrado pela plataforma ao comprador pelo uso do serviço de 
           intermediação (busca, pagamento, suporte), independente do custo 
           de entrega.
Não confundir com: Taxa de Entrega ou comissão do restaurante (que é outro conceito)
Exemplo: R$ 2,99 de Taxa de Serviço em todo pedido, mesmo com entrega grátis.
Contra-exemplo: O restaurante oferece "entrega grátis" — a Taxa de Entrega é 
                 zero, mas a Taxa de Serviço da plataforma ainda pode existir.
```

```
Conceito: Gorjeta
Definição: Valor opcional adicionado pelo comprador como gratificação direta 
           ao entregador, além do valor dos itens e das taxas.
Não confundir com: Taxa de Entrega (obrigatória, definida por regra) ou 
                    Taxa de Serviço (da plataforma)
Exemplo: Cliente adiciona R$ 5,00 de gorjeta no checkout.
Contra-exemplo: O aumento de R$ 4,00 na entrega por chuva — isso é ajuste na 
                 Taxa de Entrega (política de demanda), não gorjeta.
```

**Contra-exemplo adicional (teste de limite):**  
A plataforma exibe uma linha única "Taxas: R$ 10,89" no checkout sem discriminar. Isso é **apresentação na interface**, não um conceito de domínio — no modelo, você mantém Taxa de Entrega e Taxa de Serviço separadas, mesmo que a UI agrupe para o usuário.

---

### O que essa resposta demonstra

| Técnica aplicada | Onde |
|---|---|
| Resolução de ambiguidade por divisão | "Taxa" → 3 conceitos |
| Resolução por delimitação temporal | "Pedido" só após pagamento autorizado |
| Template completo | Definição, não confundir com, exemplo, contra-exemplo |
| Contra-exemplo de limite | Pedido por telefone pendente; "Taxas" agregadas na UI |
| Renomear / eliminar termo vago | "Taxa" sai do glossário oficial |
