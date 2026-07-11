---
module_number: 3
lesson_in_module: 1
lesson_number: 3-1
lesson_name: Anatomia de um Conceito
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Aula: Anatomia de um Conceito
**Módulo 3 — Concept Analysis**

---

## 1. Introdução

Bem-vindo ao **Módulo 3 — Concept Analysis**. Você concluiu o Knowledge Crunching: descobriu conceitos, refinou definições, resolveu ambiguidades e validou o modelo com especialistas. Agora chegou a hora de **analisar cada conceito em profundidade** — não apenas saber *o que ele é*, mas entender *como ele se estrutura*.

**O que vamos aprender:** Uma forma sistemática de decompor qualquer conceito do domínio em cinco partes: **nome**, **responsabilidades**, **comportamentos**, **estado** e **restrições**. Essa é a "anatomia" de um conceito — um esqueleto que você pode aplicar a qualquer termo do glossário.

**Por que isso importa?** No Módulo 2, você produziu conceitos claros e testáveis. Mas "Pedido" ou "Reserva" ainda são rótulos amplos. Antes de decidir se algo é Entidade, Value Object ou Agregado (Módulo 5), você precisa entender **o que exatamente esse conceito faz, guarda e exige**. Análise superficial gera modelos frágeis — classes que viram sacos de dados ou regras espalhadas sem dono.

**Onde será útil?** Em toda a fase de análise de conceitos (este módulo inteiro), na escolha de padrões táticos do DDD, na escrita de testes de domínio e sempre que precisar decidir se um conceito deve ser dividido, fundido ou mantido como está.

---

## 2. Teoria

### De conceito refinado a conceito analisado

No Knowledge Crunching, um conceito refinado tinha:

- definição clara
- exemplos e contra-exemplos
- termo na Linguagem Ubíqua

Na análise, você vai além e pergunta:

> *"Se eu precisasse implementar este conceito, o que exatamente ele precisaria saber, fazer e garantir?"*

A anatomia de um conceito responde com cinco dimensões:

```
┌─────────────────────────────────────────┐
│              CONCEITO                   │
├─────────────┬───────────────────────────┤
│   Nome      │  Identidade na linguagem  │
├─────────────┼───────────────────────────┤
│ Responsab.  │  O que ele deve cuidar    │
├─────────────┼───────────────────────────┤
│ Comportam.  │  O que ele pode fazer     │
├─────────────┼───────────────────────────┤
│   Estado    │  O que ele guarda         │
├─────────────┼───────────────────────────┤
│ Restrições  │  O que nunca pode violar  │
└─────────────┴───────────────────────────┘
```

Essas cinco partes se complementam. Nenhuma sozinha descreve o conceito por completo.

---

### 1. Nome

O **nome** é o termo da Linguagem Ubíqua que identifica o conceito.

| Bom nome | Nome problemático |
|---|---|
| `Pedido` | `DadosDoPedido` |
| `Reserva` | `Registro` |
| `ContaCorrente` | `ObjetoFinanceiro` |

O nome deve:

- vir do vocabulário do domínio (não do banco de dados ou da tela)
- ser específico o suficiente para distinguir de conceitos vizinhos
- permanecer estável — mudanças de nome indicam que o conceito ainda não está maduro

**Pergunta-guia:** *"É assim que o especialista chama isso no dia a dia?"*

---

### 2. Responsabilidades

**Responsabilidade** é a razão de existir do conceito — o que ele **cuida** no domínio.

Pense assim: se o conceito fosse uma pessoa no escritório, qual seria o cargo dela?

| Conceito | Responsabilidade |
|---|---|
| `Pedido` | Representar a intenção de compra de um cliente e coordenar seus itens |
| `Reserva` | Garantir que um recurso fique indisponível para outros em um período |
| `Senha` | Controlar o acesso de um usuário ao sistema |

Responsabilidades respondem **"por que este conceito existe?"**, não **"como ele funciona por dentro?"**.

**Sinal de alerta:** se você não consegue articular a responsabilidade em uma frase, o conceito provavelmente ainda está mal definido — ou é na verdade dois conceitos misturados.

---

### 3. Comportamentos

**Comportamento** é o que o conceito **faz** — suas ações, operações e reações.

Comportamentos são verbos associados ao conceito:

| Conceito | Comportamentos |
|---|---|
| `Pedido` | adicionar item, remover item, confirmar, cancelar |
| `Reserva` | criar, confirmar, cancelar, expirar |
| `ContaCorrente` | depositar, sacar, transferir |

Comportamentos revelam **intenção**. "Adicionar item ao pedido" é diferente de "setar lista de itens" — o primeiro expressa uma ação de negócio; o segundo, uma operação técnica.

**Pergunta-guia:** *"O que alguém do domínio espera poder fazer com este conceito?"*

---

### 4. Estado

**Estado** é o que o conceito **guarda** — os dados e condições que descrevem sua situação atual.

| Conceito | Estado |
|---|---|
| `Pedido` | itens, cliente, status, data de criação, valor total |
| `Reserva` | recurso, período, titular, status |
| `ContaCorrente` | saldo, titular, número da conta |

Estado responde **"o que preciso saber sobre este conceito agora?"**

**Distinção importante:**

| Estado | Comportamento |
|---|---|
| *o que ele tem* | *o que ele faz* |
| `status: pendente` | `confirmar()` |
| `saldo: R$ 500` | `depositar(100)` |
| `itens: [A, B]` | `adicionarItem(C)` |

Um erro comum é listar apenas campos de banco de dados como estado, sem perguntar se cada campo realmente pertence a este conceito ou se foi herdado de uma tela ou relatório.

---

### 5. Restrições (invariantes)

**Restrições** são regras que **sempre** devem ser verdadeiras — independentemente de quem chama o conceito ou em que momento.

| Conceito | Restrição |
|---|---|
| `Pedido` | deve ter pelo menos um item para ser confirmado |
| `Pedido` | valor total = soma dos itens |
| `Reserva` | data fim deve ser posterior à data início |
| `ContaCorrente` | saldo nunca pode ficar negativo (se essa for a regra do domínio) |

Restrições são as **linhas vermelhas** do conceito. Quando violadas, algo está fundamentalmente errado — não é um aviso, é uma quebra de regra de negócio.

**Pergunta-guia:** *"O que nunca pode acontecer com este conceito, sob nenhuma circunstância?"*

---

### Como as cinco partes se conectam

Veja o fluxo de análise:

```
Nome → identifica o conceito
  ↓
Responsabilidade → define por que ele existe
  ↓
Comportamentos → definem o que ele faz
  ↓
Estado → guarda o que muda quando comportamentos ocorrem
  ↓
Restrições → limitam o que comportamentos podem fazer ao estado
```

Exemplo integrado para `Pedido`:

| Dimensão | Conteúdo |
|---|---|
| **Nome** | Pedido |
| **Responsabilidade** | Representar e coordenar a compra de um cliente |
| **Comportamentos** | adicionar item, remover item, confirmar, cancelar |
| **Estado** | itens, cliente, status, valor total |
| **Restrições** | confirmar só com ≥ 1 item; valor total = soma dos itens; cancelar só se status = pendente |

Quando você preenche as cinco dimensões e elas **se encaixam sem contradição**, o conceito está bem analisado.

---

## 3. Exemplos Simples

### Exemplo 1 — Reserva de sala de reunião

Imagine um sistema de reservas corporativas. O especialista disse: *"Uma reserva garante que a sala fica ocupada naquele horário."*

**Anatomia:**

| Dimensão | Análise |
|---|---|
| **Nome** | Reserva |
| **Responsabilidade** | Garantir indisponibilidade de uma sala em um período para um solicitante |
| **Comportamentos** | criar, confirmar, cancelar, expirar |
| **Estado** | sala, solicitante, início, fim, status |
| **Restrições** | fim > início; não pode haver duas reservas confirmadas para a mesma sala no mesmo período; cancelar só se status permitir |

Note que "sala" aparece no estado, mas a **responsabilidade** da Reserva é sobre o *período de indisponibilidade*, não sobre gerenciar a sala em si. Esse detalhe importa — e será útil nas próximas aulas.

---

### Exemplo 2 — Cupom de desconto

| Dimensão | Análise |
|---|---|
| **Nome** | Cupom |
| **Responsabilidade** | Representar um desconto aplicável a uma compra, dentro de condições definidas |
| **Comportamentos** | aplicar, invalidar |
| **Estado** | código, percentual ou valor fixo, validade, usos restantes, status |
| **Restrições** | não pode ser aplicado após expirar; não pode ser aplicado mais vezes que o limite; desconto não pode exceder o valor do pedido |

Aqui, o comportamento `aplicar` provavelmente **muda o estado** (`usos restantes` diminui) e pode gerar efeito em outro conceito (`Pedido`). Isso antecipa relações entre conceitos — tema de aulas futuras.

---

### Exemplo 3 — Ficha de paciente (hospital)

| Dimensão | Análise |
|---|---|
| **Nome** | Ficha do Paciente |
| **Responsabilidade** | Manter o registro clínico central de um paciente ao longo do tempo |
| **Comportamentos** | registrar consulta, adicionar alergia, atualizar contato de emergência |
| **Estado** | identificação, alergias, histórico de consultas, contato de emergência |
| **Restrições** | identificação é imutável após criação; alergias conhecidas não podem ser removidas sem justificativa clínica |

Este exemplo mostra que restrições podem vir de **regulamentação** do domínio, não apenas de lógica aparente.

---

## 4. Casos de Borda

### Conceito sem comportamento aparente

Alguns conceitos parecem "passivos" — como `Endereço` ou `CPF`. Eles têm estado, mas poucos ou nenhum comportamento.

Isso não é erro. Significa que o conceito pode ser um **Value Object** (Módulo 5) — algo definido inteiramente pelo seu estado, sem identidade própria. Por ora, documente: *"sem comportamentos significativos; valor definido pelos atributos"*.

### Conceito com muitos comportamentos

Se você listar 15 comportamentos para um único conceito, pode ser sinal de que ele precisa ser **dividido** (aula futura: *When to Split a Concept*). Por exemplo, `Conta` com comportamentos de depósito, empréstimo, cartão e investimento provavelmente esconde vários conceitos.

### Restrições que dependem de outro conceito

`Pedido` não pode ser confirmado sem itens — isso é restrição interna. Mas *"cliente deve ter crédito aprovado para confirmar pedido acima de R$ 10.000"* envolve outro conceito (`Cliente` ou `Crédito`). Documente essas restrições, mas marque como **inter-conceito** — serão tratadas na análise de relacionamentos.

### Estado que muda sem comportamento explícito

Em alguns domínios, o estado muda por **evento externo** ou **tempo** — uma `Reserva` expira automaticamente. O comportamento `expirar` pode ser disparado por um processo externo, mas ainda assim pertence ao conceito. Não ignore comportamentos só porque não são iniciados pelo usuário.

### Nome que o domínio usa para coisas diferentes

Se "conta" significa conta bancária para o financeiro e conta de usuário para o suporte, você tem **dois conceitos com o mesmo nome** em contextos diferentes. A anatomia deve ser feita **separadamente** para cada um — isso antecipa Bounded Contexts (Módulo 10).

---

## 5. Erros Comuns

### Listar campos de tela como estado

**Erro:** copiar colunas de uma planilha ou campos de um formulário como estado do conceito.

**Problema:** telas mostram o que é *conveniente exibir*, não o que o domínio *precisa guardar*.

**Como evitar:** pergunte ao especialista: *"Se o sistema perdesse tudo exceto este conceito, o que precisaria estar aqui para o negócio continuar funcionando?"*

---

### Confundir responsabilidade com comportamento

**Erro:** escrever "responsabilidade: confirmar pedidos".

**Problema:** confirmar é um **comportamento**, não uma razão de existir.

**Como evitar:** responsabilidade usa substantivos e propósito (*"representar a intenção de compra"*); comportamento usa verbos (*"confirmar, cancelar"*).

---

### Ignorar restrições implícitas

**Erro:** documentar estado e comportamentos, mas pular restrições porque "parecem óbvias".

**Problema:** o óbvio para você pode não ser óbvio para outro desenvolvedor — ou pode estar **errado**.

**Como evitar:** sempre pergunte: *"O que acontece se alguém tentar fazer X?"* para cada comportamento. A resposta "não pode" revela uma restrição.

---

### Analisar antes de validar

**Erro:** investir horas na anatomia detalhada de um conceito que ainda não foi validado no Módulo 2.

**Problema:** você analisa em profundidade algo que pode ser descartado ou renomeado.

**Como evitar:** aplique anatomia completa apenas em conceitos já refinados e validados. Para candidatos novos, faça uma análise **rascunho** de uma página.

---

### Tratar todos os conceitos com o mesmo nível de detalhe

**Erro:** gastar o mesmo tempo analisando `Pedido` (central) e `CorDoBotão` (periférico).

**Problema:** desperdício de energia em conceitos que não impactam o coração do domínio.

**Como evitar:** na próxima aula (*Core vs Peripheral Concepts*), você aprenderá a priorizar. Por ora, se perceber que um conceito é claramente secundário, faça anatomia resumida.

---

## 6. Boas Práticas

### Use uma ficha padrão

Para cada conceito, preencha sempre os mesmos cinco campos. Consistência facilita comparação e revisão:

```
Conceito: ___________
Nome: ___________
Responsabilidade: ___________
Comportamentos: ___________
Estado: ___________
Restrições: ___________
```

### Valide a anatomia com cenários

Para cada comportamento, escreva um mini-cenário:

> *"Dado um Pedido pendente com 2 itens, quando confirmar, então status vira confirmado e valor total permanece correto."*

Se o cenário não faz sentido para o especialista, alguma parte da anatomia está errada.

### Marque lacunas explicitamente

Se você não sabe uma restrição, escreva `[?] confirmar com especialista` em vez de inventar. Lacunas documentadas são melhores que suposições silenciosas.

### Revise quando o conceito mudar

Anatomia não é definitiva. Se uma nova entrevista revelar um comportamento ou restrição, atualize a ficha. O modelo evolui — você já viu isso no Módulo 1.

### Comece pelos conceitos centrais

Analise primeiro os conceitos que aparecem em mais cenários de negócio. Eles terão mais comportamentos, mais restrições e mais relações — e são os que mais impactam o sistema.

---

## 7. Resumo da Aula

- **Anatomia de um conceito** é a decomposição sistemática em cinco partes: nome, responsabilidades, comportamentos, estado e restrições.
- O **nome** vem da Linguagem Ubíqua e identifica o conceito no domínio.
- **Responsabilidades** explicam *por que* o conceito existe — seu propósito no modelo.
- **Comportamentos** são as ações que o conceito realiza — verbos de negócio, não operações técnicas.
- **Estado** é o que o conceito guarda — os dados que descrevem sua situação atual.
- **Restrições** são regras que nunca podem ser violadas — os invariantes do conceito.
- As cinco dimensões se reforçam mutuamente; contradições entre elas indicam análise incompleta ou conceito mal definido.
- Aplique anatomia completa apenas em conceitos já refinados e validados no Knowledge Crunching.

---

## 8. Exercício

Considere um sistema de **biblioteca** onde usuários podem emprestar livros. O especialista descreveu o seguinte:

> *"Um empréstimo registra que um usuário pegou um exemplar emprestado. O empréstimo tem data de retirada e data prevista de devolução. Se o usuário não devolver até a data prevista, o empréstimo fica atrasado. Só é possível devolver um empréstimo que ainda está ativo. Um usuário não pode ter mais de 3 empréstimos ativos ao mesmo tempo."*

Usando o conceito **Empréstimo**, preencha a anatomia completa:

1. **Nome** — confirme ou ajuste o termo
2. **Responsabilidade** — em uma frase, por que este conceito existe?
3. **Comportamentos** — liste todas as ações que o Empréstimo realiza ou sofre
4. **Estado** — quais informações o Empréstimo guarda?
5. **Restrições** — quais regras nunca podem ser violadas? (inclua as que envolvem outros conceitos, marcando-as como inter-conceito)

**Dica:** use as informações do especialista, mas também identifique o que ele **não disse** e que você precisaria confirmar (marque com `[?]`).

---

## Resposta do Exercício

### Anatomia do conceito Empréstimo

| Dimensão | Análise |
|---|---|
| **Nome** | Empréstimo — termo confirmado; é assim que o especialista descreve o registro de retirada de um exemplar por um usuário |
| **Responsabilidade** | Registrar e controlar o período em que um exemplar está com um usuário, do momento da retirada até a devolução ou encerramento |
| **Comportamentos** | registrar (criar), devolver, marcar como atrasado; `[?]` renovar, `[?]` cancelar por perda ou dano |
| **Estado** | usuário, exemplar, data de retirada, data prevista de devolução, status (ativo, atrasado, devolvido); `[?]` data efetiva de devolução, `[?]` identificador do empréstimo |
| **Restrições** | ver tabela abaixo |

---

### 1. Nome

**Empréstimo** — mantido conforme a Linguagem Ubíqua do domínio.

O especialista usa o termo de forma consistente: *"um empréstimo registra que um usuário pegou um exemplar"*. Não há ambiguidade com outros termos como "reserva" ou "cadastro".

`[?]` Confirmar se em domínios com empréstimo interbibliotecário existe outro termo (ex.: "remessa") que exigiria conceito separado.

---

### 2. Responsabilidade

> **Registrar e controlar o período em que um exemplar está com um usuário, do momento da retirada até a devolução ou encerramento.**

Por que esta formulação:

- **Registrar** — o empréstimo é o registro formal da retirada (não apenas um log técnico)
- **Controlar o período** — inclui acompanhar prazo e situação (ativo, atrasado)
- **Exemplar com usuário** — a responsabilidade central é a *custódia temporária*, não gerenciar o catálogo de livros nem a ficha do usuário

---

### 3. Comportamentos

| Comportamento | Descrição | Origem |
|---|---|---|
| **registrar** | Cria o empréstimo quando o usuário retira o exemplar | Implícito na descrição do especialista |
| **devolver** | Encerra o empréstimo quando o exemplar é devolvido | Explícito: *"só é possível devolver um empréstimo ativo"* |
| **marcar como atrasado** | Muda o status quando a data prevista passa sem devolução | Explícito: *"fica atrasado"* |

Comportamentos a confirmar:

| Comportamento | Por que marcar `[?]` |
|---|---|
| **renovar** | Especialista não mencionou; bibliotecas costumam permitir, mas não sabemos se vale aqui |
| **cancelar** | Não ficou claro se existe cancelamento antes da devolução (ex.: erro de registro) |
| **registrar perda/dano** | Pode encerrar o empréstimo sem devolução física — regra não informada |

---

### 4. Estado

| Atributo | Descrição | Origem |
|---|---|---|
| **usuário** | Quem está com o exemplar | Explícito |
| **exemplar** | Cópia física emprestada (não o livro abstrato) | Explícito: *"exemplar emprestado"* |
| **data de retirada** | Quando o empréstimo começou | Explícito |
| **data prevista de devolução** | Prazo limite para devolução | Explícito |
| **status** | Situação atual: ativo, atrasado ou devolvido | Implícito nos comportamentos descritos |

Atributos a confirmar:

| Atributo | Por que marcar `[?]` |
|---|---|
| **data efetiva de devolução** | Necessária para histórico, mas especialista não mencionou |
| **identificador do empréstimo** | Todo registro precisa de identidade, mas não foi discutido |
| **bibliotecário responsável** | `[?]` Pode ser relevante para auditoria |
| **número de renovações** | `[?]` Só faz sentido se renovação existir |

**Nota:** `Usuário` e `Exemplar` são **referências a outros conceitos**, não dados detalhados do empréstimo. O empréstimo guarda *quem* e *o quê*, mas não duplica informações desses conceitos (nome do usuário, título do livro).

---

### 5. Restrições

#### Restrições internas (do próprio Empréstimo)

| # | Restrição |
|---|---|
| R1 | Só é possível **devolver** um empréstimo com status **ativo** ou **atrasado** (não devolvido) |
| R2 | Um empréstimo **devolvido** não pode voltar a ativo |
| R3 | **Data prevista de devolução** deve ser posterior à **data de retirada** `[?]` — não foi dito, mas é invariante lógico |
| R4 | Status **atrasado** só é válido quando a data atual > data prevista e o empréstimo ainda não foi devolvido |
| R5 | Um empréstimo deve referenciar exatamente **um** usuário e **um** exemplar |

#### Restrições inter-conceito

| # | Restrição | Conceitos envolvidos |
|---|---|---|
| IC1 | Um usuário não pode ter **mais de 3 empréstimos ativos** simultaneamente | `Usuário` ↔ `Empréstimo` |
| IC2 | Um exemplar não pode ter **mais de 1 empréstimo ativo** ao mesmo tempo `[?]` | `Exemplar` ↔ `Empréstimo` |
| IC3 | Só é possível **registrar** empréstimo se o usuário estiver **habilitado** `[?]` | `Usuário` ↔ `Empréstimo` |
| IC4 | Só é possível **registrar** empréstimo se o exemplar estiver **disponível** `[?]` | `Exemplar` ↔ `Empréstimo` |

---

### Cenários de validação

#### Cenário A — Caminho feliz

> Dado um usuário com 2 empréstimos ativos e um exemplar disponível, quando registrar um novo empréstimo com data prevista em 14 dias, então o empréstimo é criado com status **ativo**, referenciando o usuário e o exemplar.

#### Cenário B — Restrição de limite

> Dado um usuário com 3 empréstimos ativos, quando tentar registrar um quarto empréstimo, então a operação é **rejeitada** (restrição IC1).

#### Cenário C — Atraso automático

> Dado um empréstimo ativo com data prevista de ontem, quando o sistema verificar prazos, então o status muda para **atrasado** sem devolução.

#### Cenário D — Devolução inválida

> Dado um empréstimo já devolvido, quando tentar devolver novamente, então a operação é **rejeitada** (restrição R1/R2).

---

### Lacunas identificadas para o especialista

| # | Pergunta |
|---|---|
| 1 | Existe **renovação** de empréstimo? Quantas vezes? |
| 2 | O que acontece com empréstimo **atrasado** — multa, bloqueio do usuário? |
| 3 | Um exemplar pode estar emprestado a dois usuários? (confirmar IC2) |
| 4 | Usuário inadimplente ou bloqueado pode emprestar? (confirmar IC3) |
| 5 | Exemplar reservado pode ser emprestado a outro? (confirmar IC4) |
| 6 | Existe cancelamento de empréstimo por erro de registro? |

---

### O que essa resposta demonstra

| Técnica aplicada | Onde |
|---|---|
| Anatomia completa (5 dimensões) | Tabela principal e seções 1–5 |
| Distinção responsabilidade vs. comportamento | Responsabilidade = propósito; comportamentos = verbos |
| Restrições internas vs. inter-conceito | Tabelas R1–R5 e IC1–IC4 |
| Lacunas documentadas | Marcadores `[?]` e seção final |
| Cenários de validação | 4 cenários alinhados com a boa prática da aula |
