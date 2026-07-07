---
module_number: 3
lesson_in_module: 8
lesson_number: 3-8
lesson_name: Quando Dividir um Conceito
captured_date: 2026-07-07
course: modelagem-de-dominio-ddd
---

# Aula: Quando Dividir um Conceito

**Módulo 3 — Análise de Conceitos**

---

## 1. Introdução

Nas aulas anteriores você aprendeu a **analisar** um conceito por dentro: responsabilidades, comportamentos, estados, invariantes e relacionamentos. Agora chegou o momento de uma decisão prática e muitas vezes difícil:

> **Este conceito ainda é um só — ou já deveria ser dois (ou mais)?**

Dividir um conceito é **decompor** algo que cresceu demais, ficou confuso ou mistura preocupações que deveriam estar separadas. É o oposto de criar conceitos do zero: aqui você já tem um modelo e percebe que algo não está funcionando bem.

**Por que isso importa?** Conceitos inchados geram modelos difíceis de entender, de testar e de evoluir. Quando um único conceito acumula responsabilidades demais, invariantes conflitantes ou ciclos de vida diferentes, o time começa a ter medo de mudar o código — e a linguagem ubíqua se fragmenta (*"depende do contexto em que você fala de Pedido..."*).

**Onde será útil?** Ao refinar catálogos de conceitos, revisar modelos após entrevistas, preparar agregados (Módulo 5), reduzir acoplamento (Módulo 4 — OOA) e decidir limites de contexto (Módulo 10). Saber **quando** dividir é tão importante quanto saber **como** modelar.

---

## 2. Teoria

### O sinal central: o conceito faz mais de uma coisa?

Um conceito bem definido tem **uma razão clara de existir** no domínio. Quando você não consegue explicar o conceito em uma frase sem usar *"e também..."*, é hora de desconfiar.

Pergunta diagnóstica:

> **"Se eu remover metade das responsabilidades deste conceito, a outra metade ainda faria sentido sozinha?"**

Se a resposta for sim, provavelmente você tem **dois conceitos** disfarçados de um.

### Sinais de que é hora de dividir

| Sinal | O que você observa | Exemplo |
|---|---|---|
| **Responsabilidades demais** | O conceito aparece em toda conversa sobre o domínio | `Conta` que gerencia saldo, login, preferências e faturamento |
| **Invariantes conflitantes** | Regras que se aplicam a partes diferentes do conceito | `Pedido` com regras de logística e regras financeiras que mudam independentemente |
| **Ciclos de vida diferentes** | Partes nascem, mudam e morrem em ritmos distintos | `Matrícula` que mistura dados do aluno (permanentes) com dados da turma (temporários) |
| **Múltiplos "donos" de decisão** | Stakeholders diferentes disputam o mesmo conceito | `Produto` gerido pelo time de catálogo e pelo time de precificação |
| **Estados incompatíveis** | O conceito precisa de máquinas de estado separadas | `Reserva` que é ao mesmo tempo "aguardando pagamento" e "em preparação na cozinha" |
| **Mudança em ritmos diferentes** | Uma parte muda toda semana; outra, uma vez por ano | `Contrato` com cláusulas legais (estáveis) e condições comerciais (voláteis) |
| **Nome ambíguo na linguagem ubíqua** | Especialistas usam o mesmo termo para coisas diferentes | *"O pedido já foi enviado"* (logística) vs *"O pedido já foi pago"* (financeiro) |
| **Relacionamentos excessivos** | O conceito se conecta a quase tudo no modelo | `Usuário` ligado a pedidos, pagamentos, endereços, permissões, notificações... |

### O processo mental de divisão

Dividir não é "quebrar por quebrar". Siga este fluxo:

```
┌─────────────────────────────────┐
│  1. Identificar o desconforto   │  ← nome ambíguo, regra confusa, medo de mudar
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  2. Mapear responsabilidades    │  ← listar tudo que o conceito faz hoje
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  3. Agrupar por coesão          │  ← o que muda junto? o que pertence junto?
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  4. Nomear os novos conceitos   │  ← usar linguagem ubíqua, não nomes técnicos
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  5. Redistribuir invariantes    │  ← cada conceito leva suas regras
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  6. Definir relacionamentos     │  ← como os novos conceitos se conectam
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  7. Validar com especialistas   │  ← os novos nomes fazem sentido?
└─────────────────────────────────┘
```

### Estratégias comuns de divisão

**1. Por ciclo de vida**

Quando partes do conceito nascem, evoluem e terminam em momentos diferentes.

> `Pedido` → `Pedido` (intenção de compra) + `Envio` (logística) + `Fatura` (financeiro)

**2. Por responsabilidade**

Quando o conceito acumula papéis que poderiam ser descritos separadamente.

> `Conta` → `ContaDeAcesso` (autenticação) + `ContaFinanceira` (saldo e transações)

**3. Por invariante**

Quando grupos de regras não se misturam — violar uma não afeta a outra.

> `Reserva` → `Reserva` (disponibilidade e prazo) + `PagamentoDaReserva` (valores e confirmação)

**4. Por papel no processo**

Quando o mesmo "objeto físico" passa por fases com regras distintas.

> `Solicitação` → `Solicitação` (dados iniciais) + `Análise` (avaliação) + `Aprovação` (decisão)

**5. Por contexto de linguagem**

Quando especialistas de áreas diferentes usam o mesmo termo com significados distintos (antecipando bounded contexts).

> `Cliente` no contexto de **Vendas** vs `Cliente` no contexto de **Suporte**

### O teste da coesão

Depois de propor a divisão, aplique três perguntas:

1. **Coesão interna** — tudo dentro de cada novo conceito muda pelo mesmo motivo?
2. **Acoplamento externo** — os novos conceitos se relacionam de forma clara e mínima?
3. **Linguagem ubíqua** — os especialistas reconhecem os novos nomes sem precisar de tradução?

Se alguma resposta for não, revise a divisão — talvez o corte esteja no lugar errado.

---

## 3. Exemplos Simples

### Exemplo 1 — `Pedido` inchado

**Situação inicial:** um único conceito `Pedido` com tudo misturado.

```
Pedido
├── itens
├── endereço de entrega
├── status de pagamento
├── status de envio
├── cupom de desconto
├── nota fiscal
└── histórico de rastreamento
```

**Sinais de divisão:**
- Pagamento e envio têm ciclos de vida independentes (pago mas não enviado; enviado mas estorno pendente).
- Times diferentes cuidam de cada parte.
- Invariantes distintas: *"pedido pago não pode ser cancelado sem estorno"* vs *"pedido enviado não pode ter endereço alterado"*.

**Divisão proposta:**

```
Pedido ──contém──▶ ItemDoPedido
   │
   ├── gera ──▶ Pagamento
   │
   └── gera ──▶ Envio
```

Cada conceito agora tem responsabilidades, estados e invariantes próprios.

---

### Exemplo 2 — `Usuário` genérico demais

**Situação inicial:**

```
Usuário
├── email e senha
├── perfil (nome, foto)
├── endereços de entrega
├── histórico de pedidos
└── preferências de notificação
```

**Sinais de divisão:**
- Autenticação muda por requisitos de segurança; perfil muda por preferência do usuário.
- Endereços pertencem ao contexto de entrega, não de login.

**Divisão proposta:**

```
ContaDeAcesso (email, senha, autenticação)
PerfilDoUsuario (nome, foto, preferências)
Cliente (endereços, histórico de pedidos)
```

`ContaDeAcesso` e `Cliente` podem se relacionar, mas não precisam ser o mesmo conceito.

---

### Exemplo 3 — Quando **não** dividir (ainda)

`ItemDoPedido` com quantidade, preço unitário e subtotal.

- Todas as responsabilidades giram em torno de **um item dentro de um pedido**.
- Estados e invariantes são coesos: *"subtotal = quantidade × preço"*.
- Nenhum stakeholder disputa o conceito.

**Conclusão:** não divida. Coesão alta = conceito saudável.

---

## 4. Casos de Borda

**Conceito grande, mas indivisível**

Alguns conceitos são naturalmente complexos. `Contrato` jurídico pode ter dezenas de cláusulas, mas ainda é **um** contrato no domínio — dividir em `Cláusula1`, `Cláusula2`... pode destruir a unidade de negócio. A complexidade está no **conteúdo**, não na **identidade** do conceito.

**Divisão prematura**

Dividir cedo demais, antes de entender o domínio, cria fragmentação artificial. Se você não consegue explicar **por que** os dois conceitos existem separados para um especialista, espere — talvez ainda falte conhecimento.

**Conceito dividido, mas com invariante cruzada**

Após dividir `Pedido` e `Pagamento`, surge a regra: *"pedido só é confirmado quando pagamento é aprovado"*. Essa invariante **cruza** conceitos — e está correta. A divisão não elimina regras entre conceitos; ela as torna **explícitas** em vez de escondidas dentro de um blob.

**Mesmo nome, conceitos diferentes**

Às vezes a divisão não muda o nome: `Cliente` em Vendas e `Cliente` em Suporte podem ser conceitos distintos no mesmo sistema. A divisão aqui é por **contexto**, não por renomear.

**Divisão por conveniência técnica**

Separar `Pedido` em `PedidoEntity` e `PedidoDTO` por causa do banco de dados **não** é divisão de domínio — é separação de camadas. Não confunda os dois.

---

## 5. Erros Comuns

**Dividir por tamanho, não por significado**

*"A classe ficou grande, vamos quebrar."* Tamanho é sintoma, não causa. Divida quando o **significado** se fragmenta, não quando o arquivo passa de N linhas.

**Criar conceitos sem nome na linguagem ubíqua**

`PedidoManager`, `PedidoHelper`, `PedidoInfo` — nomes técnicos que especialistas não reconhecem. Se o especialista não usa o termo, o conceito provavelmente não existe no domínio.

**Dividir sem redistribuir invariantes**

Você cria `Pagamento`, mas deixa a regra *"não cancelar pedido pago"* dentro de `Pedido`. Resultado: lógica espalhada e duplicada.

**Dividir demais (nanoconceitos)**

`Quantidade`, `PrecoUnitario` e `Subtotal` como três conceitos separados, cada um com uma propriedade. Isso é over-modeling — `ItemDoPedido` já encapsula esses atributos coesamente.

**Ignorar o custo da divisão**

Cada novo conceito adiciona relacionamentos, conversas de design e pontos de integração. Divida quando o benefício (clareza, evolução independente) supera o custo.

---

## 6. Boas Práticas

1. **Documente o motivo da divisão** — anote qual sinal motivou a decisão. Isso evita debates futuros e ajuda novos membros do time.

2. **Valide com especialistas antes de consolidar** — apresente os novos nomes: *"Faz sentido separar Pedido de Envio?"* A reação deles é o melhor teste.

3. **Redistribua responsabilidades, estados e invariantes explicitamente** — use o catálogo de conceitos das aulas anteriores para cada novo conceito.

4. **Defina o relacionamento entre os novos conceitos** — divisão sem relação clara vira dois conceitos órfãos.

5. **Prefira divisões que acompanham a linguagem do negócio** — se o especialista já diz *"primeiro o pagamento, depois o envio"*, o modelo deve refletir isso.

6. **Revise periodicamente** — modelos evoluem. Um conceito saudável hoje pode precisar de divisão amanhã, quando o domínio cresce.

7. **Use a pergunta "quem sofre se eu mudar isso?"** — se partes diferentes do conceito afetam stakeholders distintos, é forte candidato à divisão.

---

## 7. Resumo da Aula

- Dividir um conceito significa decompor algo que acumulou responsabilidades, invariantes ou ciclos de vida incompatíveis.
- Os principais sinais são: responsabilidades demais, invariantes conflitantes, ciclos de vida distintos, múltiplos donos de decisão, nomes ambíguos e relacionamentos excessivos.
- Estratégias comuns: dividir por ciclo de vida, por responsabilidade, por grupo de invariantes, por papel no processo ou por contexto de linguagem.
- Depois de dividir, valide coesão interna, acoplamento externo e reconhecimento na linguagem ubíqua.
- Nem todo conceito grande precisa ser dividido — complexidade coesa é diferente de complexidade acidental.
- A próxima aula abordará o movimento oposto: **quando unir (mesclar) conceitos**.

---

## 8. Exercício

Considere o domínio de uma **plataforma de cursos online (LMS)**. Durante a análise, o time modelou um único conceito chamado `Matrícula` com os seguintes elementos:

| Elemento | Descrição |
|---|---|
| Dados do aluno | Nome, email, CPF |
| Dados da turma | Nome da turma, professor, cronograma |
| Progresso | Aulas concluídas, nota parcial |
| Pagamento | Status do pagamento, valor, data de vencimento |
| Certificado | Status de emissão, data de conclusão |

**Sua tarefa:**

1. Identifique **pelo menos três sinais** de que `Matrícula` deveria ser dividida.
2. Proponha uma **divisão** em novos conceitos, nomeando cada um com termos da linguagem ubíqua.
3. Para cada novo conceito, indique **uma responsabilidade principal** e **um relacionamento** com outro conceito da sua divisão.
4. Explique **um caso em que você manteria algo dentro de `Matrícula`** em vez de extrair para outro conceito.

---

## 9. Resposta do Exercício

### 1. Três sinais de que `Matrícula` deveria ser dividida

**Sinal 1 — Ciclos de vida diferentes**

Os dados do aluno (nome, email, CPF) existem **antes** e **depois** de qualquer matrícula. Já o progresso nas aulas nasce com a matrícula e evolui durante o curso. O certificado só existe no final. Pagamento tem seu próprio ciclo (pendente → pago → vencido). Misturar tudo em `Matrícula` esconde que cada parte nasce, muda e termina em momentos distintos.

**Sinal 2 — Múltiplos "donos" de decisão**

- Time pedagógico cuida de progresso e certificado
- Time financeiro cuida de pagamento
- Time acadêmico cuida de turma e cronograma
- Time de cadastro cuida dos dados do aluno

Quando stakeholders diferentes disputam partes do mesmo conceito, é forte indicativo de que ele acumula responsabilidades demais.

**Sinal 3 — Invariantes conflitantes / independentes**

- *"Aluno não pode ter CPF duplicado"* — regra de cadastro
- *"Matrícula só é ativa com pagamento confirmado"* — regra financeira
- *"Certificado só é emitido com 100% das aulas concluídas"* — regra pedagógica
- *"Turma não pode ter mais alunos que a capacidade"* — regra acadêmica

Essas regras mudam por motivos diferentes e pertencem a grupos distintos — sinal clássico de que o conceito mistura invariantes incompatíveis em um único lugar.

### 2. Divisão proposta

```
Aluno ──realiza──▶ Matrícula ──referencia──▶ Turma
                      │
                      ├── possui ──▶ ProgressoDoAluno
                      │
                      ├── gera ──▶ PagamentoDaMatrícula
                      │
                      └── pode gerar ──▶ Certificado
```

| Novo conceito | O que representa |
|---|---|
| **Aluno** | Pessoa que estuda na plataforma (dados pessoais permanentes) |
| **Turma** | Oferta de um curso com professor, cronograma e capacidade |
| **Matrícula** | Vínculo formal entre aluno e turma (a intenção de participar) |
| **ProgressoDoAluno** | Acompanhamento de aulas concluídas e notas naquela matrícula |
| **PagamentoDaMatrícula** | Cobrança e status financeiro ligados à matrícula |
| **Certificado** | Documento de conclusão emitido após critérios pedagógicos |

### 3. Responsabilidade e relacionamento de cada conceito

| Conceito | Responsabilidade principal | Relacionamento |
|---|---|---|
| **Aluno** | Manter dados pessoais e identidade do estudante | `Aluno` **realiza** `Matrícula` |
| **Turma** | Definir oferta do curso (professor, cronograma, capacidade) | `Matrícula` **referencia** `Turma` |
| **Matrícula** | Registrar o vínculo formal aluno ↔ turma e seu status geral (ativa, cancelada, concluída) | `Matrícula` **possui** `ProgressoDoAluno` |
| **ProgressoDoAluno** | Rastrear aulas concluídas e notas parciais | `ProgressoDoAluno` **pertence a** `Matrícula` |
| **PagamentoDaMatrícula** | Controlar valor, vencimento e status do pagamento | `PagamentoDaMatrícula` **é gerado por** `Matrícula` |
| **Certificado** | Representar a emissão e validade do documento de conclusão | `Certificado` **é gerado a partir de** `Matrícula` (quando critérios são atendidos) |

### 4. O que manter dentro de `Matrícula` (e não extrair)

**Status geral da matrícula** (`ativa`, `cancelada`, `concluída`, `suspensa`) deve permanecer em `Matrícula`.

Por quê?

- Esse estado resume o **vínculo** entre aluno e turma — é a razão de existir do conceito.
- Ele depende de outros conceitos (ex.: matrícula só fica `ativa` quando pagamento confirmado), mas a **decisão de status** é responsabilidade central da matrícula.
- Extrair `StatusDaMatrícula` como conceito separado criaria um nanoconceito com uma única responsabilidade, sem nome na linguagem ubíqua — o especialista diria *"a matrícula está ativa"*, não *"o status da matrícula está ativo"*.

Outro exemplo: **data de início da matrícula** também pertence a `Matrícula`, pois marca o momento em que o vínculo foi formalizado — coeso com a identidade do conceito.

### Reflexão final

A divisão não elimina regras cruzadas. Por exemplo:

> *"Matrícula só é confirmada quando PagamentoDaMatrícula está aprovado"*

Essa invariante **atravessa** conceitos — e isso é esperado. O que a divisão faz é torná-la **explícita** em vez de escondida dentro de um blob chamado `Matrícula` que fazia de tudo.
