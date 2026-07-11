---
module_number: 2
lesson_in_module: 6
lesson_number: 2-6
lesson_name: Identificando Ambiguidades
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Aula: Identificando Ambiguidades
**Módulo 2 — Knowledge Crunching**

---

## 1. Introdução

Nesta aula, você aprenderá a **identificar ambiguidades** no conhecimento que você coletou durante o Knowledge Crunching.

**O que vamos aprender:** Como detectar termos com significados conflitantes, vocabulário vago ou inconsistente, e documentar essas ambiguidades para resolução posterior.

**Por que isso importa?** Na aula anterior, você construiu um glossário candidato da Linguagem Ubíqua. Mas nem todo termo que aparece nas entrevistas está pronto para uso. Muitas vezes, a mesma palavra significa coisas diferentes para pessoas diferentes — ou pessoas diferentes usam palavras diferentes para a mesma coisa. Se você ignorar isso e seguir em frente, o modelo ficará confuso, o código terá bugs sutis e o time voltará a falar línguas diferentes.

**Onde será útil?** Logo após descobrir conceitos e montar o glossário inicial. Antes de refinar definições e validar o modelo com especialistas, você precisa saber **onde o entendimento ainda está instável**. Identificar ambiguidades é o passo que transforma um glossário "bonito no papel" em um instrumento confiável de modelagem.

---

## 2. Teoria

### O que é ambiguidade em modelagem de domínio?

Uma **ambiguidade** ocorre quando um termo, conceito ou regra do domínio **não tem um significado único e compartilhado** entre as pessoas envolvidas — ou quando o significado é tão vago que não pode ser modelado com precisão.

Lembre-se: a Linguagem Ubíqua exige que cada termo seja **preciso**. Ambiguidade é o oposto disso.

### Ambiguidade não é o mesmo que "não saber ainda"

É normal não conhecer um conceito no início do projeto. Isso é **lacuna de conhecimento**.

Ambiguidade é diferente: você **já ouviu** o termo, mas **não está claro** o que ele significa — ou significa coisas diferentes dependendo de quem fala ou em qual situação.

| Situação | Tipo | Exemplo |
|---|---|---|
| Ninguém mencionou o conceito | Lacuna | "Como funciona o cancelamento?" — ainda não sabemos |
| Todos usam o termo, mas com sentidos diferentes | Ambiguidade | "Pedido" para vendas vs. logística |
| O termo existe, mas é vago demais | Ambiguidade | "Processar", "validar", "registrar" |

### Os quatro tipos mais comuns de ambiguidade

#### 1. Mesmo termo, significados diferentes (homonímia)

A mesma palavra é usada para conceitos distintos.

> Especialista A: "O **cliente** fez o pedido."
> Especialista B: "O **cliente** recebeu a entrega."

Aqui, "cliente" pode ser quem **compra** ou quem **recebe**. São papéis diferentes no domínio.

#### 2. Termos diferentes, mesmo significado (sinonímia)

Pessoas diferentes usam palavras diferentes para a mesma coisa.

> Pessoa 1: "Vamos **cancelar** a reserva."
> Pessoa 2: "Vamos **desfazer** o agendamento."

"Cancelar reserva" e "desfazer agendamento" podem ser a mesma operação — ou não. Você precisa confirmar.

#### 3. Termo vago ou genérico demais

O termo existe, mas não aponta para um conceito concreto.

Palavras suspeitas: **item**, **registro**, **dados**, **processar**, **gerenciar**, **validar**, **atualizar**.

> "O sistema precisa **processar** o pagamento."

O que significa "processar"? Autorizar? Capturar? Registrar? Notificar o banco? Cada interpretação gera um modelo diferente.

#### 4. Significado dependente de contexto

O termo é claro em um contexto, mas muda em outro.

> "Conta" no contexto bancário: saldo, movimentações, titular.
> "Conta" no contexto de usuário: login, senha, permissões.

Isso é um forte sinal de que você pode precisar de contextos delimitados (Bounded Contexts) — mas por agora, **documente a ambiguidade**.

### Sinais de alerta durante o Knowledge Crunching

Fique atento a estes sinais nas entrevistas e nas notas:

- **Hesitação:** "Depende...", "Normalmente...", "Às vezes..."
- **Correção mútua:** Especialistas se corrigem durante a conversa
- **Definições circulares:** "Pedido é quando o cliente faz um pedido"
- **Regras que conflitam:** "Sempre pode cancelar" vs. "Não pode cancelar após envio"
- **Silêncio ou evasão:** Ninguém consegue explicar o que um termo significa na prática
- **Tradução forçada:** O time técnico usa um termo, o negócio usa outro, e ninguém alinhou

### O que fazer quando encontrar uma ambiguidade?

Nesta fase, seu trabalho **não é resolver** — é **detectar e documentar**.

O fluxo é:

```
Descobrir termo → Suspeitar de ambiguidade → Documentar → (próxima aula: refinar)
```

Para cada ambiguidade, registre:

1. **Termo(s) envolvido(s)**
2. **Significados conflitantes** (quem usa qual sentido)
3. **Contexto** (onde cada significado aparece)
4. **Impacto** (o que acontece se modelarmos errado)
5. **Perguntas em aberto** (o que perguntar ao especialista)

### Formato simples de registro

```markdown
## Ambiguidade: "Pedido"

| Significado | Quem usa | Contexto | Exemplo |
|---|---|---|---|
| Solicitação de compra do cliente | Vendas | Antes do pagamento | "O cliente fez um pedido" |
| Pacote para envio | Logística | Após separação | "O pedido saiu para entrega" |

**Impacto:** Se misturarmos os dois, o sistema pode tratar um pedido em separação como se ainda estivesse em negociação.

**Perguntas em aberto:**
- São o mesmo conceito em estados diferentes, ou conceitos distintos?
- Existe um termo que o time de logística prefere?
```

---

## 3. Exemplos Simples

### Exemplo 1: Biblioteca — "Empréstimo"

Durante entrevistas sobre o sistema de biblioteca, você ouve:

> Bibliotecária: "O **empréstimo** dura 14 dias."
> TI legado: "O **empréstimo** é o registro na tabela `loans`."
> Atendente: "Quando o membro **empresta**, a gente registra o empréstimo."

**Análise:**

| Uso | Possível significado |
|---|---|
| "Empréstimo dura 14 dias" | Período ativo em que o livro está fora |
| "Registro na tabela" | Representação técnica/persistência |
| "Quando empresta, registra" | Ação de criar um empréstimo |

A ambiguidade aqui é sutil: **empréstimo** pode ser o **conceito de negócio** (livro fora da biblioteca por X dias) ou confundido com **como é armazenado**. Documente e pergunte: "Quando vocês dizem empréstimo, estão falando do período em que o livro está com o membro, ou do ato de registrar?"

### Exemplo 2: E-commerce — "Cancelar"

> Vendas: "O cliente pode **cancelar** até o pagamento ser confirmado."
> Financeiro: "**Cancelar** significa estornar o valor."
> Logística: "Se já saiu, não dá para **cancelar**, só **devolver**."

**Três significados possíveis para "cancelar":**

1. Anular o pedido antes do pagamento
2. Estornar valor após pagamento
3. Impossível após envio (usa-se "devolver" em vez de "cancelar")

**Documentação:**

```markdown
## Ambiguidade: "Cancelar"

- Vendas: anular pedido (pré-pagamento)
- Financeiro: estornar pagamento (pós-pagamento)
- Logística: não usa "cancelar" após envio; usa "devolver"

Pergunta: "Cancelar" é uma ação única com regras por estado,
ou são três operações distintas (anular, estornar, devolver)?
```

### Exemplo 3: Hospital — "Paciente ativo"

> Recepção: "Paciente **ativo** é quem tem cadastro válido."
> Enfermagem: "**Ativo** é quem está internado agora."
> Faturamento: "**Ativo** é quem tem convênio vigente."

Mesma palavra, três critérios completamente diferentes. Modelar "PacienteAtivo" como um único booleano seria um erro grave.

---

## 4. Casos de Borda (Edge Cases)

### Ambiguidade intencional do negócio

Às vezes o domínio **deliberadamente** mantém flexibilidade. Exemplo: "desconto especial" sem regra fixa — depende do gerente. Isso não é falha de entrevista; é uma **regra implícita** que precisa ser explicitada ou modelada como política.

### Ambiguidade que só aparece em código legado

O especialista fala com clareza, mas o sistema antigo usa nomes confusos (`Order`, `Shipment`, `Request` para a mesma entidade). A ambiguidade está no **legado**, não na cabeça do especialista. Documente a divergência entre linguagem do domínio e linguagem do sistema existente.

### Termos que parecem sinônimos mas não são

"Reserva" e "agendamento" podem parecer iguais, mas em alguns domínios:
- **Reserva** = garantia de vaga/recurso
- **Agendamento** = marcação de horário com profissional

Não assuma equivalência só porque soam parecido.

### Ambiguidade temporal

Um termo pode ter significado diferente **antes e depois** de um evento:

> "O pedido está **aberto**" — antes do pagamento?
> "O pedido está **aberto**" — aguardando resolução de problema?

O mesmo estado ("aberto") com significados distintos em momentos diferentes.

### Especialistas que concordam na conversa, mas discordam na prática

Na reunião todos dizem "sim, pedido é isso". Na prática, cada departamento opera de forma diferente. Para detectar isso, peça **exemplos concretos** e **casos reais**, não apenas definições.

---

## 5. Erros Comuns

### Erro 1: Resolver ambiguidade sozinho

❌ "Cliente claramente significa quem compra. Vou modelar assim."
✅ "Identifiquei dois significados para 'cliente'. Vou documentar e confirmar com vendas e logística."

### Erro 2: Ignorar ambiguidade para "não atrasar o projeto"

A pressa de avançar é a principal causa de modelos frágeis. Uma ambiguidade ignorada hoje vira refatoração cara amanhã.

### Erro 3: Confundir ambiguidade com Bounded Context

Dois significados diferentes **podem** indicar contextos distintos — mas nem sempre. Às vezes é apenas falta de alinhamento dentro do mesmo contexto. Documente primeiro; a decisão de separar contextos vem depois.

### Erro 4: Aceitar definições vagas

❌ Glossário: "Validar — verificar se está correto."
✅ Glossário: "Validar pagamento — confirmar com gateway que o valor foi autorizado e capturado."

Se a definição não permite implementar ou testar, ainda há ambiguidade.

### Erro 5: Não registrar quem disse o quê

Sem rastrear a origem de cada significado, você perde contexto e não sabe com quem validar.

---

## 6. Melhores Práticas

### Mantenha um "registro de ambiguidades" separado do glossário

O glossário deve ter termos **acordados**. As ambiguidades ficam em documento à parte, até serem resolvidas:

```markdown
# Ambiguity Log

| ID | Termo | Tipo | Status | Responsável |
|----|-------|------|--------|-------------|
| AMB-001 | Pedido | Homonímia | Aberta | João (vendas) |
| AMB-002 | Cancelar | Significado contextual | Aberta | Maria (financeiro) |
```

### Use perguntas de esclarecimento diretas

Quando suspeitar de ambiguidade, pergunte:

- "Quando você diz X, você quer dizer A ou B?"
- "Isso é a mesma coisa que Y, ou é diferente?"
- "Pode me dar um exemplo real onde isso aconteceu?"
- "O que acontece se fizermos X nesse caso?"

### Marque termos suspeitos no glossário

Enquanto não resolvido, use um marcador visual:

| Termo | Definição | Status |
|---|---|---|
| Pedido ⚠️ | (ver AMB-001) | Ambíguo |
| Membro | Pessoa cadastrada na biblioteca | ✅ Acordado |

### Priorize ambiguidades por impacto

Nem toda ambiguidade tem a mesma urgência. Priorize termos que:

- Aparecem em **regras de negócio críticas**
- Estão no **caminho principal** do fluxo (happy path)
- Envolvem **dinheiro, prazos ou conformidade legal**

### Revise ambiguidades com o time inteiro

Leve o registro para uma sessão curta com especialistas de áreas diferentes. Ambiguidades frequentemente só ficam visíveis quando **duas perspectivas se encontram**.

---

## 7. Resumo da Aula

- **Ambiguidade** é quando um termo não tem significado único e compartilhado — diferente de simplesmente "não saber ainda".
- Os tipos mais comuns: **homonímia** (mesmo termo, sentidos diferentes), **sinonímia** (termos diferentes, mesmo sentido?), **termos vagos** e **significado contextual**.
- **Sinais de alerta:** hesitação, correções mútuas, regras conflitantes, definições circulares.
- Seu papel agora é **detectar e documentar**, não resolver sozinho.
- Registre: termo, significados conflitantes, contexto, impacto e perguntas em aberto.
- Mantenha um **registro de ambiguidades** separado do glossário acordado.
- Na próxima aula (**Refining Concepts**), você aprenderá a refinar e resolver essas ambiguidades.

---

## 8. Exercício

Considere o seguinte trecho de uma entrevista sobre um sistema de **reservas de restaurante**:

> **Gerente:** "Quando o cliente faz uma **reserva**, ela fica **confirmada** automaticamente se tiver mesa disponível."
>
> **Hostess:** "Às vezes a reserva fica **pendente** até o cliente confirmar por telefone."
>
> **Sistema legado (TI):** "No banco, **booking** é qualquer registro na tabela, inclusive os cancelados."
>
> **Marketing:** "A gente chama de **agendamento** nas campanhas, mas é a mesma coisa que reserva."
>
> **Gerente:** "Se o cliente não aparecer, a reserva vira **no-show** e a mesa é liberada."
>
> **Hostess:** "No-show é quando a gente marca manualmente depois de 15 minutos de atraso."

**Sua tarefa:**

1. Liste **todos os termos** candidatos à Linguagem Ubíqua nesse trecho.
2. Identifique **pelo menos 3 ambiguidades** distintas (indique o tipo de cada uma).
3. Para cada ambiguidade, escreva um registro no formato da aula (significados conflitantes, contexto, impacto e perguntas em aberto).
4. Indique qual ambiguidade você resolveria **primeiro** e por quê.

---

## Resposta do Exercício

### 1. Termos candidatos à Linguagem Ubíqua

| Termo | Tipo provável | Observação inicial |
|---|---|---|
| **Cliente** | Entidade/Papel | Quem solicita a reserva |
| **Reserva** | Conceito central | Termo principal do domínio |
| **Agendamento** | Possível sinônimo | Usado por marketing |
| **Booking** | Termo técnico/legado | Usado por TI |
| **Confirmada** | Estado | Estado da reserva |
| **Pendente** | Estado | Estado alternativo da reserva |
| **Mesa** | Recurso | Objeto que pode estar disponível ou ocupada |
| **Disponível** | Estado/condição | Critério para confirmação automática |
| **Cancelados** | Estado (mencionado por TI) | Registros no legado |
| **No-show** | Estado/Evento | Quando o cliente não comparece |
| **Liberada** | Ação/Estado da mesa | Consequência do no-show |

**Ações implícitas identificadas:**
- Fazer reserva
- Confirmar (por telefone)
- Marcar no-show
- Liberar mesa

**Estados candidatos da reserva:**
- Confirmada
- Pendente
- No-show
- Cancelada (mencionada indiretamente via legado)

---

### 2 e 3. Ambiguidades identificadas

#### AMB-001: "Reserva" vs "Agendamento" vs "Booking"
**Tipo:** Sinonímia + Homonímia (termos diferentes, significado incerto)

| Significado | Quem usa | Contexto |
|---|---|---|
| Solicitação de mesa feita pelo cliente | Gerente, Hostess, Marketing | Operação do restaurante |
| "Agendamento" nas campanhas | Marketing | Comunicação externa |
| Qualquer registro na tabela, inclusive cancelados | TI (legado) | Persistência |

**Impacto:** Se modelarmos `Booking` como espelho do legado, o domínio fica poluído com registros cancelados que podem não ser "reservas" no sentido de negócio. Se assumirmos que agendamento = reserva sem validar, podemos perder nuances de marketing ou operação.

**Perguntas em aberto:**
- "Agendamento" e "reserva" são exatamente o mesmo conceito ou há diferença operacional?
- No legado, um booking cancelado ainda é uma reserva no domínio, ou é apenas um registro histórico?
- Qual termo deve ser a Linguagem Ubíqua oficial?

---

#### AMB-002: Estado "Confirmada" — automática vs manual
**Tipo:** Significado contextual + Regras conflitantes

| Significado | Quem usa | Contexto |
|---|---|---|
| Confirmada automaticamente ao criar, se houver mesa | Gerente | Fluxo padrão |
| Fica pendente até confirmação telefônica do cliente | Hostess | Fluxo alternativo ("às vezes") |

**Impacto:** O sistema pode confirmar reservas que a operação considera pendentes — ou bloquear mesas desnecessariamente. A regra de negócio principal (happy path) fica indefinida.

**Perguntas em aberto:**
- Em quais situações a reserva fica pendente em vez de confirmada automaticamente?
- "Confirmada" significa mesa garantida, ou apenas que o restaurante aceitou o pedido?
- A confirmação por telefone é obrigatória em alguns casos (grupos grandes, feriados)?

---

#### AMB-003: "Pendente" — quando e por quanto tempo?
**Tipo:** Termo vago + Significado contextual

| Significado | Quem usa | Contexto |
|---|---|---|
| Estado intermediário antes da confirmação telefônica | Hostess | Operação |
| (Não mencionado pelo gerente) | — | O gerente não descreve esse estado |

**Impacto:** Sem definir pendente, não sabemos se a mesa fica bloqueada, por quanto tempo, ou o que acontece se o cliente nunca ligar de volta.

**Perguntas em aberto:**
- A mesa fica reservada enquanto está pendente?
- Existe prazo para o cliente confirmar por telefone?
- O que acontece se o prazo expirar — cancela automaticamente?

---

#### AMB-004: "No-show" — evento automático vs marcação manual
**Tipo:** Regras conflitantes + Ambiguidade temporal

| Significado | Quem usa | Contexto |
|---|---|---|
| Estado quando o cliente não aparece; mesa é liberada | Gerente | Resultado de negócio |
| Marcação manual após 15 minutos de atraso | Hostess | Procedimento operacional |

**Impacto:** Se implementarmos automático, pode conflitar com a prática real (hostess espera e decide). Se for só manual, perdemos consistência e relatórios podem ficar incorretos.

**Perguntas em aberto:**
- No-show é um estado da reserva ou um evento disparado pela hostess?
- Os 15 minutos são regra fixa ou critério operacional flexível?
- A mesa é liberada automaticamente ao marcar no-show, ou é ação separada?

---

#### AMB-005: "Booking" no legado inclui cancelados
**Tipo:** Homonímia (conceito de negócio vs representação técnica)

| Significado | Quem usa | Contexto |
|---|---|---|
| Reserva ativa ou relevante para operação | Gerente, Hostess | Dia a dia |
| Qualquer linha na tabela, inclusive canceladas | TI | Banco de dados |

**Impacto:** Consultas e relatórios podem contar cancelados como reservas. Migração do legado pode trazer lixo conceitual para o novo modelo.

**Perguntas em aberto:**
- Cancelamento remove a reserva do domínio ou apenas muda o estado?
- O novo sistema deve manter histórico de cancelados como "reservas canceladas" ou entidade separada?

---

### 4. Priorização: qual resolver primeiro?

**Resolveria primeiro: AMB-002 (Estado "Confirmada" — automática vs manual)**

**Motivos:**

1. **Está no happy path** — toda reserva passa por esse fluxo; é o coração do sistema.
2. **Alto impacto operacional** — define se a mesa fica bloqueada e quando.
3. **Desbloqueia outras ambiguidades** — esclarecer confirmada vs pendente (AMB-002 e AMB-003) define a máquina de estados da reserva, o que facilita resolver no-show e cancelamento depois.
4. **Conflito direto entre especialistas** — gerente e hostess descrevem fluxos diferentes; isso precisa de alinhamento urgente antes de qualquer implementação.

**Ordem sugerida de resolução:**
1. AMB-002 + AMB-003 (confirmada/pendente — fluxo principal)
2. AMB-001 (vocabulário: reserva/agendamento/booking)
3. AMB-004 (no-show)
4. AMB-005 (legado vs domínio — relevante na migração, menos urgente para modelagem inicial)
