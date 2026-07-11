---
module_number: 5
lesson_in_module: 3
lesson_number: 5-3
lesson_name: Agregados
captured_date: 2026-07-11
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 3: Agregados (Aggregates)

**Progresso:** 39/129 aulas · Módulo 5 em andamento  
**Objetivo:** definir agregados para consistência transacional.

---

## 1. Introdução

Nas duas aulas anteriores, você aprendeu a distinguir **entidades** (definidas por identidade e ciclo de vida) de **objetos de valor** (definidos pelo que carregam, imutáveis e intercambiáveis).

Agora surge uma pergunta prática: quando você tem várias entidades e VOs relacionados — um Pedido com seus Itens, um Paciente com suas Consultas, uma Conta com suas Transações — **como organizá-los?** Quais objetos pertencem juntos? Quais regras devem ser garantidas ao mesmo tempo? Onde termina a responsabilidade de um grupo e começa a de outro?

A resposta é o **Agregado**.

Um agregado é um **grupo de objetos de domínio** que você trata como uma **unidade de consistência**. Tudo que precisa mudar junto, validar junto e permanecer coerente dentro de uma mesma transação, pertence ao mesmo agregado.

Pense em um **pedido de e-commerce**. O pedido tem itens, um endereço de entrega, um status e um total. A regra "o total deve ser igual à soma dos itens" não pode ser violada — se você adiciona um item, o total precisa ser recalculado **na mesma operação**. Esse conjunto forma um agregado.

Definir agregados corretamente é uma das decisões mais importantes do DDD. Agregados mal desenhados geram inconsistências, deadlocks, modelos inchados e dificuldade de escalar. Agregados bem desenhados protegem as regras de negócio e tornam o sistema previsível.

Nesta aula você vai aprender a **identificar** onde ficam os limites de consistência do domínio e a **agrupar** entidades e VOs em agregados coerentes.

---

## 2. Teoria

### O que é um agregado?

Eric Evans define agregado como um **cluster de objetos associados** que são tratados como uma unidade para fins de mudança de dados. Cada agregado tem uma **raiz** (a *Aggregate Root*) e uma **fronteira** que delimita o que está dentro e o que está fora.

```
┌─────────────────────────────────────────┐
│           AGREGADO: Pedido              │
│                                         │
│   ┌─────────────┐                       │
│   │   Pedido    │  ← Raiz do Agregado   │
│   │  (Entidade) │                       │
│   └──────┬──────┘                       │
│          │                              │
│   ┌──────┴──────┐   ┌──────────────┐    │
│   │  ItemPedido │   │   Endereco   │    │
│   │  (Entidade) │   │     (VO)     │    │
│   └─────────────┘   └──────────────┘    │
│                                         │
│   Invariante: total = Σ(itens.preço)    │
└─────────────────────────────────────────┘
```

A raiz do agregado será o foco da **próxima aula**. Por agora, concentre-se no **grupo** e na **fronteira**.

### A pergunta-chave para definir agregados

> **"O que precisa mudar junto para que as regras de negócio continuem válidas?"**

Se dois objetos precisam ser atualizados na **mesma transação** para manter a consistência, provavelmente pertencem ao **mesmo agregado**.

| Situação | Mesmo agregado? | Por quê |
|---|---|---|
| Adicionar item ao pedido e recalcular total | Sim | Total depende dos itens |
| Confirmar pedido e debitar estoque | **Não** | São domínios diferentes; consistência eventual |
| Alterar status da consulta e registrar no prontuário | Provavelmente sim | Regras clínicas exigem coerência imediata |
| Criar usuário e enviar e-mail de boas-vindas | **Não** | Envio de e-mail é efeito colateral, não regra de domínio |

### Fronteira de consistência

A fronteira do agregado define **onde as invariantes são garantidas de forma atômica** (tudo ou nada, dentro de uma transação).

Dentro da fronteira:
- Regras são validadas imediatamente
- Objetos podem referenciar uns aos outros diretamente
- Mudanças são atômicas

Fora da fronteira:
- Outros agregados são referenciados **apenas por identificador** (ID), nunca por referência direta ao objeto
- Consistência entre agregados é **eventual** (via eventos de domínio, por exemplo)
- Cada agregado é carregado e persistido como unidade

```
Agregado Pedido                    Agregado Cliente
┌──────────────────┐               ┌──────────────────┐
│ Pedido           │               │ Cliente          │
│  clienteId: "C42"│─── só ID ───▶ │  id: "C42"       │
│  itens: [...]     │               │  nome: "Maria"   │
└──────────────────┘               └──────────────────┘

O Pedido guarda apenas o ID do Cliente, não uma referência
ao objeto Cliente inteiro.
```

### Composição típica de um agregado

| Componente | Papel no agregado |
|---|---|
| **Raiz** (entidade) | Ponto de entrada; controla acesso interno |
| **Entidades filhas** | Objetos com identidade, mas ciclo de vida ligado à raiz |
| **Objetos de valor** | Atributos compostos, quantias, períodos, endereços |
| **Invariantes** | Regras que o agregado inteiro deve respeitar |

### Tamanho do agregado: a regra do "menor possível"

Vaughn Vernon recomenda: **projete agregados pequenos**.

Um agregado grande significa:
- Mais objetos carregados em memória a cada operação
- Maior chance de conflito de concorrência (dois usuários editando o mesmo agregado)
- Transações mais longas e locks mais demorados

Um agregado pequeno significa:
- Operações mais rápidas e focadas
- Menos contenção em ambientes concorrentes
- Consistência entre agregados via eventos

A tensão é real: regras de negócio pedem coesão (objetos juntos), mas performance e concorrência pedem granularidade (objetos separados). O equilíbrio vem de perguntar: **"esta regra realmente precisa ser atômica, ou pode ser eventual?"**

---

## 3. Exemplos Simples

### Exemplo 1: Pedido de e-commerce

**Conceitos identificados:**
- `Pedido` (entidade) — identidade, ciclo de vida
- `ItemPedido` (entidade) — identidade, mas só existe dentro de um pedido
- `Dinheiro` (VO) — valor + moeda
- `EnderecoEntrega` (VO) — rua, cidade, CEP

**Pergunta de consistência:** "Ao adicionar um item, o total precisa ser recalculado imediatamente?"

**Resposta:** Sim → `Pedido`, `ItemPedido` e `Dinheiro` (total) ficam no **mesmo agregado**.

```
Agregado: Pedido
├── Pedido (raiz)
│   ├── id: "PED-001"
│   ├── status: Rascunho | Confirmado | Enviado
│   ├── clienteId: "CLI-789"        ← referência por ID
│   ├── enderecoEntrega: Endereco   ← VO dentro do agregado
│   └── total: Dinheiro(250, BRL)   ← VO, recalculado com itens
└── itens: List<ItemPedido>
    ├── ItemPedido
    │   ├── produtoId: "PROD-42"    ← referência por ID
    │   ├── quantidade: 2
    │   └── precoUnitario: Dinheiro(75, BRL)
    └── ItemPedido
        ├── produtoId: "PROD-17"
        ├── quantidade: 1
        └── precoUnitario: Dinheiro(100, BRL)

Invariante: total = Σ(quantidade × precoUnitario)
```

### Exemplo 2: Conta bancária

**Conceitos:**
- `Conta` (entidade)
- `Transacao` (entidade)
- `Dinheiro` (VO)

**Pergunta:** "O saldo precisa ser atualizado junto com cada transação?"

**Resposta:** Sim → `Conta` e `Transacao` no **mesmo agregado**.

```
Agregado: Conta
├── Conta (raiz)
│   ├── id: "ACC-001"
│   ├── titularId: "CLI-789"
│   └── saldo: Dinheiro(1500, BRL)
└── transacoes: List<Transacao>
    ├── Transacao(id, valor, tipo, data)
    └── Transacao(id, valor, tipo, data)

Invariante: saldo = saldoInicial + Σ(créditos) - Σ(débitos)
Invariante: saldo nunca pode ser negativo (regra de negócio)
```

### Exemplo 3: Quando NÃO agrupar — Reserva de hotel

**Conceitos:**
- `Reserva` (entidade)
- `Quarto` (entidade) — existe independentemente
- `Hospede` (entidade) — existe independentemente

**Pergunta:** "Ao criar uma reserva, o quarto e o hóspede precisam mudar na mesma transação?"

**Resposta:** Não. A reserva **referencia** quarto e hóspede por ID. O quarto pode estar reservado por outra reserva; o hóspede pode ter várias reservas. São **agregados separados**.

```
Agregado: Reserva          Agregado: Quarto         Agregado: Hospede
┌─────────────────┐        ┌──────────────┐          ┌──────────────┐
│ Reserva         │        │ Quarto       │          │ Hospede      │
│  quartoId: "Q5" │──ID──▶ │  id: "Q5"    │          │  id: "H12"   │
│  hospedeId:"H12"│──ID──▶ │  numero: 305 │          │  nome: "Ana" │
│  periodo: {...}  │        │  tipo: Suite │          └──────────────┘
└─────────────────┘        └──────────────┘
```

---

## 4. Casos de Borda

### Agregado com um único objeto

Nem todo agregado precisa ter filhos. Um `Cliente` sem entidades internas é um agregado de **tamanho 1** — a própria entidade é a raiz e a fronteira.

```
Agregado: Cliente
└── Cliente (raiz)
    ├── id: "CLI-789"
    ├── nome: "Maria"
    ├── email: Email("maria@...")
    └── cpf: CPF("123.456.789-00")
```

Isso é válido e comum. Não force filhos onde não há necessidade de consistência conjunta.

### Referência a VO de outro agregado

Você pode **copiar** um VO de outro agregado (como o endereço de entrega copiado do cadastro do cliente), mas não deve manter referência viva. Se o cliente mudar o endereço depois, o pedido já confirmado mantém o endereço que tinha no momento da compra.

### Agregados em domínios com alta concorrência

Em um sistema de leilão, centenas de pessoas dão lances simultaneamente. Colocar todos os lances dentro do agregado `Leilao` criaria enorme contenção. Uma abordagem: `Leilao` como agregado pequeno (estado, lance atual) e `Lance` como agregado separado, com consistência eventual para determinar o vencedor.

### Quando a regra "parece" exigir o mesmo agregado, mas não exige

"O estoque deve ser decrementado quando o pedido é confirmado." Parece atômico, mas na prática:
- Pedido e Estoque são bounded contexts diferentes
- Falhas de rede entre sistemas tornam transação distribuída arriscada
- A solução típica: evento `PedidoConfirmado` → serviço de estoque processa de forma assíncrona

A regra de negócio existe, mas a **consistência imediata** não é obrigatória.

---

## 5. Erros Comuns

### 1. Agregado gigante (God Aggregate)

Colocar o `Cliente` com todos os seus `Pedidos`, `Enderecos`, `Cartoes` e `Preferencias` em um único agregado.

**Problema:** qualquer alteração carrega tudo; dois pedidos simultâneos bloqueiam o mesmo agregado.

**Correção:** `Cliente` é um agregado; cada `Pedido` é outro.

### 2. Referência direta entre agregados

```text
// ERRADO
pedido.cliente = cliente   // referência ao objeto inteiro

// CERTO
pedido.clienteId = "CLI-789"   // apenas o identificador
```

Referências diretas permitem alterar outro agregado sem passar pela sua raiz, quebrando invariantes.

### 3. Confundir associação de banco com fronteira de agregado

Ter uma foreign key no banco não significa que os objetos pertencem ao mesmo agregado. `ItemPedido` tem FK para `Pedido`, mas isso é detalhe de persistência — o que define o agregado é a **regra de consistência**, não o schema.

### 4. Agregar por conveniência de código

"A classe `Pedido` já tem uma lista de `ItemPedido`, então coloco tudo junto." Sem validar se a regra de negócio exige consistência transacional, você pode criar agregados grandes ou, inversamente, separar o que deveria estar junto.

### 5. Ignorar concorrência no desenho

Dois usuários editando partes "independentes" do mesmo agregado grande geram conflitos. Se as partes são realmente independentes, provavelmente deveriam ser agregados separados.

---

## 6. Boas Práticas

1. **Comece pelas invariantes** — liste as regras que não podem ser violadas e pergunte quais objetos participam de cada uma.

2. **Prefira agregados pequenos** — na dúvida, separe. Você pode juntar depois se descobrir que a consistência imediata é obrigatória.

3. **Referencie outros agregados apenas por ID** — nunca mantenha referência direta a objetos de outro agregado.

4. **Uma transação = um agregado** — uma operação de negócio deve modificar no máximo um agregado por transação. Mudanças em múltiplos agregados usam consistência eventual.

5. **Nomeie pelo conceito de negócio** — `Pedido`, `Conta`, `Reserva`, não `PedidoAggregate` ou `PedidoCluster`.

6. **Valide com especialistas** — pergunte: "Se isso e aquilo ficarem inconsistentes por alguns segundos, o negócio aceita?" A resposta guia o tamanho do agregado.

7. **Desenhe no papel antes de codificar** — desenhe a fronteira, marque as invariantes e as referências por ID. Erros de modelagem são baratos no papel e caros no código.

---

## 7. Resumo da Aula

- Um **agregado** é um grupo de entidades e VOs tratado como **unidade de consistência transacional**.
- A **fronteira** do agregado define onde as invariantes são garantidas de forma atômica.
- A pergunta-chave é: **"O que precisa mudar junto para as regras continuarem válidas?"**
- Objetos **dentro** do agregado se referenciam diretamente; objetos **fora** são referenciados **apenas por ID**.
- Prefira **agregados pequenos** — consistência entre agregados é **eventual**.
- Uma transação deve modificar **no máximo um agregado**.
- A **raiz do agregado** (como controlar o acesso) é o tema da próxima aula.

---

## 8. Exercício

Considere o domínio de uma **biblioteca universitária** com os seguintes conceitos:

| Conceito | Descrição |
|---|---|
| `Emprestimo` | Registro de um livro emprestado a um aluno, com data de retirada e data de devolução prevista |
| `Livro` | Exemplar físico com código de barras, título e status (disponível, emprestado, em manutenção) |
| `Aluno` | Estudante com matrícula, nome e limite de empréstimos simultâneos (ex.: máximo 3) |
| `Multa` | Penalidade financeira por atraso na devolução, com valor e data de geração |
| `Periodo` | VO com data início e data fim |

**Tarefa:**

1. Identifique **quantos agregados** existem nesse domínio e **quais conceitos** pertencem a cada um.
2. Para cada agregado, liste **pelo menos uma invariante** que ele deve garantir.
3. Indique **quais referências entre agregados** devem ser feitas apenas por ID.
4. Justifique **por que** `Multa` pertence (ou não) ao mesmo agregado que `Emprestimo`.

Use apenas o conteúdo desta aula e das aulas anteriores (Entidades e Objetos de Valor). Não é necessário escrever código.

---

## Resposta do Exercício

### 1. Agregados identificados

O domínio possui **quatro agregados**:

| Agregado | Conceitos dentro da fronteira | Raiz |
|---|---|---|
| **Emprestimo** | `Emprestimo` + `Periodo` (VO) | `Emprestimo` |
| **Livro** | `Livro` (agregado de tamanho 1) | `Livro` |
| **Aluno** | `Aluno` (agregado de tamanho 1) | `Aluno` |
| **Multa** | `Multa` + `Dinheiro` (VO, se modelado) | `Multa` |

```
Agregado: Emprestimo              Agregado: Livro
┌──────────────────────┐          ┌──────────────────────┐
│ Emprestimo (raiz)    │          │ Livro (raiz)         │
│  id: "EMP-001"       │          │  id: "LIV-042"       │
│  livroId: "LIV-042"  │──ID──▶  │  codigoBarras: ...   │
│  alunoId: "ALU-007"  │          │  titulo: "..."       │
│  periodo: Periodo    │          │  status: Disponivel  │
│  status: Ativo       │          └──────────────────────┘
└──────────────────────┘
         │
         │ alunoId
         ▼
Agregado: Aluno                   Agregado: Multa
┌──────────────────────┐          ┌──────────────────────┐
│ Aluno (raiz)         │          │ Multa (raiz)         │
│  id: "ALU-007"       │          │  id: "MUL-015"       │
│  matricula: "2024007"│          │  emprestimoId: "EMP-001" │──ID──▶
│  nome: "Carlos"      │          │  valor: Dinheiro(5, BRL) │
│  limiteEmprestimos: 3│          │  dataGeracao: ...   │
└──────────────────────┘          │  status: Pendente    │
                                  └──────────────────────┘
```

**Por que não um agregado único?**

- `Livro`, `Aluno` e `Emprestimo` têm **ciclos de vida independentes**: um aluno existe antes de qualquer empréstimo; um livro pode passar por manutenção sem empréstimo ativo.
- Criar um empréstimo exige alterar o status do livro, mas isso são **dois agregados** coordenados — não uma única transação atômica obrigatória (o negócio pode tolerar consistência eventual de alguns segundos entre "emprestar" e "marcar livro como emprestado", embora na prática se coordene via serviço de domínio ou evento).

### 2. Invariantes por agregado

#### Agregado Emprestimo

| Invariante | Descrição |
|---|---|
| Período válido | `Periodo.dataFim` deve ser posterior a `Periodo.dataInicio` |
| Referências obrigatórias | Todo empréstimo ativo deve ter `livroId` e `alunoId` válidos |
| Estado coerente | Empréstimo devolvido não pode ser reaberto sem regra explícita de negócio |

#### Agregado Livro

| Invariante | Descrição |
|---|---|
| Código único | Cada exemplar tem código de barras único no acervo |
| Transições de status | Apenas transições válidas: Disponível ↔ Emprestado; Disponível ↔ Em Manutenção |
| Exemplar físico | Um livro representa um exemplar físico, não o título abstrato |

#### Agregado Aluno

| Invariante | Descrição |
|---|---|
| Matrícula única | Não existem dois alunos com a mesma matrícula |
| Limite positivo | `limiteEmprestimos` deve ser > 0 |
| Dados mínimos | Aluno deve ter matrícula e nome |

> **Nota:** A regra "máximo 3 empréstimos simultâneos" **cruza agregados** — exige consultar empréstimos ativos do aluno. Isso é validado por um **serviço de domínio** (próximas aulas) no momento da criação do empréstimo, não dentro do agregado `Aluno` sozinho.

#### Agregado Multa

| Invariante | Descrição |
|---|---|
| Valor positivo | `Multa.valor` deve ser maior que zero |
| Referência obrigatória | Toda multa referencia um `emprestimoId` existente |
| Ciclo de vida | Multa gerada → Pendente → Paga (ou Cancelada) |

### 3. Referências por ID

| De | Para | Campo |
|---|---|---|
| `Emprestimo` | `Livro` | `livroId` |
| `Emprestimo` | `Aluno` | `alunoId` |
| `Multa` | `Emprestimo` | `emprestimoId` |

**O que NÃO fazer:**

```text
// ERRADO — referência direta entre agregados
emprestimo.livro = livroObjeto
emprestimo.aluno = alunoObjeto
multa.emprestimo = emprestimoObjeto

// CERTO — apenas identificadores
emprestimo.livroId = "LIV-042"
emprestimo.alunoId = "ALU-007"
multa.emprestimoId = "EMP-001"
```

`Livro` e `Aluno` **não** mantêm listas de `Emprestimo` — isso evitaria carregar histórico inteiro a cada alteração e criaria agregados gigantes.

### 4. Por que `Multa` NÃO pertence ao agregado `Emprestimo`

| Argumento | Explicação |
|---|---|
| **Ciclos de vida diferentes** | O `Emprestimo` encerra quando o livro é devolvido (status → Devolvido). A `Multa` continua com ciclo próprio: Pendente → Paga, podendo durar dias ou semanas após a devolução. |
| **Operações independentes** | Registrar devolução e pagar multa são operações distintas, feitas em momentos diferentes e por atores diferentes (bibliotecário vs. aluno no caixa). |
| **Contenção desnecessária** | Se `Multa` estivesse dentro de `Emprestimo`, cada pagamento de multa carregaria e bloquearia o empréstimo inteiro — incluindo dados históricos que não mudam. |
| **Regra de tamanho** | Prefira agregados pequenos. A única dependência é referencial (`emprestimoId`), não consistência transacional imediata. |

**Quando seria o mesmo agregado?**

Se o especialista dissesse: *"A multa é calculada e quitada obrigatoriamente no mesmo instante da devolução, e nunca existe multa pendente após o encerramento do empréstimo"*, aí `Multa` poderia ser entidade filha dentro de `Emprestimo`. Mas no domínio típico de biblioteca, multas têm vida própria — logo, agregado separado.

### Fluxo de coordenação entre agregados

```
1. Criar Emprestimo (agregado Emprestimo)
   └── Serviço de domínio verifica: aluno tem < 3 empréstimos ativos? livro disponível?

2. Confirmar empréstimo (consistência eventual)
   └── Alterar status do Livro para "Emprestado" (agregado Livro)

3. Devolver livro (agregado Emprestimo)
   └── Encerrar empréstimo; se atrasado → emitir evento EmprestimoAtrasado

4. Gerar Multa (agregado Multa — nova transação)
   └── Criar Multa referenciando emprestimoId

5. Pagar Multa (agregado Multa)
   └── Status → Paga
```

Cada passo modifica **no máximo um agregado** por transação — exatamente a boa prática desta aula.
