---
module_number: 3
lesson_in_module: 3
lesson_number: 3-3
lesson_name: Discovering Responsibilities
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Aula 3-3 — Discovering Responsibilities
**Módulo 3 — Concept Analysis**

---

## 1. Introdução

Nas duas aulas anteriores, você aprendeu duas coisas fundamentais:

- **Anatomia de um conceito** — todo conceito tem cinco dimensões, e **responsabilidade** responde *"por que este conceito existe?"*
- **Core vs Peripheral** — nem todo conceito merece o mesmo nível de análise; invista mais nos centrais

Hoje vamos aprofundar **apenas uma dimensão**: como **descobrir e atribuir responsabilidades claras** aos conceitos do seu domínio.

**O que vamos aprender:** Técnicas práticas para identificar o que cada conceito deve cuidar — e, igualmente importante, o que **não** é problema dele.

**Por que isso importa?** Responsabilidades mal definidas são a raiz de muitos problemas de modelagem: classes que fazem demais, regras espalhadas sem dono, conceitos duplicados e discussões intermináveis sobre "onde essa lógica deveria ficar". Descobrir responsabilidades cedo evita refatorações dolorosas depois.

**Onde será útil?** Em toda análise de conceito a partir de agora, nas próximas aulas (comportamentos, estados, invariantes), e mais adiante quando você mapear conceitos para Entidades, Value Objects e Agregados (Módulo 5) e usar CRC Cards (Módulo 4).

---

## 2. Teoria

### Recapitulando: o que é responsabilidade?

**Responsabilidade** é o **propósito** do conceito no domínio — a razão pela qual ele existe como unidade de modelagem.

| Tipo | Pergunta | Exemplo (`Pedido`) |
|---|---|---|
| **Responsabilidade** | Por que existe? | Representar e coordenar a intenção de compra de um cliente |
| **Comportamento** | O que faz? | adicionar item, confirmar, cancelar |
| **Estado** | O que guarda? | itens, cliente, status, valor total |

Se você consegue responder "por que existe?" em **uma frase clara**, a responsabilidade está bem definida. Se precisa de três frases ou de "e também...", provavelmente há mais de uma responsabilidade — ou mais de um conceito misturados.

---

### O problema: responsabilidades não aparecem prontas

No Knowledge Crunching, especialistas falam em **fluxos**, **eventos** e **regras**. Raramente dizem: *"O Pedido é responsável por X."* Eles dizem:

> *"Quando o cliente confirma, a gente reserva o estoque, calcula o frete e gera a nota."*

Quem reserva o estoque? Quem calcula o frete? Quem gera a nota? Três ações, três possíveis donos — ou um só fazendo tudo?

**Descobrir responsabilidades** é o trabalho de traduzir narrativas de negócio em **atribuições claras de propósito**.

---

### Características de uma boa responsabilidade

Antes das técnicas, saiba reconhecer o destino:

| Característica | Significado | Teste |
|---|---|---|
| **Clara** | Uma pessoa entende sem ambiguidade | Pode ser lida em voz alta sem explicação extra |
| **Única** | Um propósito principal | Não contém "e também..." |
| **De domínio** | Fala a linguagem do negócio | Não menciona banco, API, fila, cache |
| **Estável** | Não muda a cada sprint | O propósito permanece mesmo se a implementação mudar |
| **Delimitada** | Define o que **não** é problema do conceito | Você sabe o que delegar a outros conceitos |

**Boa responsabilidade para `Reserva` (biblioteca de salas):**
> Garantir que um recurso fique indisponível para outros em um período determinado.

**Ruim:**
> Gerenciar reservas, salas, usuários e enviar e-mails de confirmação.
*(Muitas responsabilidades em uma frase — sinal de conceito sobrecarregado.)*

---

### Técnicas para descobrir responsabilidades

#### Técnica 1 — A pergunta do propósito

Para cada conceito do glossário, pergunte:

> *"Se este conceito desaparecesse do sistema, o que o domínio perderia?"*

| Conceito | O que se perde | Responsabilidade descoberta |
|---|---|---|
| `Empréstimo` | Não há registro de quem tem qual exemplar e por quanto tempo | Controlar a custódia temporária de exemplares |
| `Endereço` | Não há onde entregar — mas o pedido ainda existe | Representar um local de entrega *(periférico, simples)* |
| `Nota Fiscal` | A venda acontece, mas não há documento fiscal | Representar a obrigação fiscal de uma venda |

A perda revela o **valor** do conceito — e valor aponta para responsabilidade.

---

#### Técnica 2 — O teste do cargo

Imagine que o conceito fosse um **funcionário** do negócio. Qual seria o cargo dele?

```
Pedido     → "Coordenador de Compras"
Empréstimo → "Controlador de Custódia de Exemplares"
Cupom      → "Aplicador de Descontos Condicionais"
Estoque    → "Guardião de Quantidades Disponíveis"
```

Se dois conceitos recebem o **mesmo cargo**, ou estão duplicados, ou um deles deveria ser parte do outro.

Se o cargo parece **impossível** (*"Gerente de Tudo"*), o conceito está sobrecarregado.

---

#### Técnica 3 — Caminhada por cenário

Pegue um fluxo de negócio real e, a cada passo, pergunte: **"Quem é o dono desta preocupação?"**

**Cenário: cliente faz um pedido no e-commerce**

| Passo | Evento | Dono da preocupação | Responsabilidade envolvida |
|---|---|---|---|
| 1 | Cliente adiciona produto | `Pedido` | Manter a intenção de compra e seus itens |
| 2 | Cliente aplica cupom | `Cupom` | Validar e representar desconto aplicável |
| 3 | Cliente confirma | `Pedido` | Consolidar e formalizar a intenção |
| 4 | Sistema verifica estoque | `Estoque` | Garantir disponibilidade de quantidades |
| 5 | Sistema calcula frete | `Frete` | Determinar custo e prazo de entrega |
| 6 | Cliente paga | `Pagamento` | Registrar a transação financeira |

Note: o `Pedido` **coordena** a compra, mas **não** calcula frete nem controla estoque. Descobrir responsabilidades inclui descobrir **limites**.

---

#### Técnica 4 — Eventos e reações

Liste eventos de domínio e pergunte: **"Qual conceito reage a isso? Por quê?"**

| Evento | Conceito que reage | Responsabilidade revelada |
|---|---|---|
| Cliente confirmou pedido | `Pedido` | Formalizar intenção de compra |
| Prazo de devolução expirou | `Empréstimo` | Controlar situação de custódia |
| Cupom atingiu limite de usos | `Cupom` | Controlar aplicabilidade de desconto |
| Pagamento foi recusado | `Pagamento` | Representar resultado de transação |

Eventos ajudam a separar conceitos: se dois conceitos reagem ao **mesmo evento da mesma forma**, talvez sejam o mesmo conceito.

---

#### Técnica 5 — Perguntas ao especialista

Perguntas que funcionam bem em entrevistas:

| Pergunta | O que revela |
|---|---|
| *"Quem cuida de X no processo real?"* | Dono natural da responsabilidade |
| *"Se der errado em X, quem é cobrado?"* | Responsabilidade de accountability |
| *"Isso é responsabilidade de A ou de B?"* | Limites entre conceitos |
| *"O que A **não** deveria fazer?"* | Delimitação (tão importante quanto definir) |
| *"Isso sempre foi assim ou mudou?"* | Responsabilidades históricas vs. herdadas |

A última pergunta é especialmente útil: muitas vezes um conceito **acumulou** responsabilidades ao longo do tempo porque "sempre foi o sistema X que fazia isso" — não porque faz sentido no domínio.

---

#### Técnica 6 — A matriz "Faz / Não faz"

Para conceitos **centrais**, monte uma tabela explícita:

**Conceito: `Pedido`**

| Faz (responsabilidade) | Não faz (delegado) |
|---|---|
| Representar intenção de compra | Calcular frete → `Frete` |
| Manter lista de itens | Controlar quantidade em estoque → `Estoque` |
| Coordenar confirmação | Processar pagamento → `Pagamento` |
| Aplicar cupom *(orquestra)* | Definir regras do cupom → `Cupom` |

A coluna **"Não faz"** é tão valiosa quanto a **"Faz"**. Muitos erros de modelagem vêm de não saber delegar.

---

#### Técnica 7 — Sinais de responsabilidade mal atribuída

| Sinal | O que provavelmente está errado |
|---|---|
| Responsabilidade genérica (*"gerenciar pedidos"*) | Falta precisão — gerenciar **como**? |
| Dois conceitos com responsabilidades idênticas | Duplicação ou fronteira mal definida |
| Um conceito com 4+ responsabilidades distintas | Conceito sobrecarregado — candidato a divisão |
| Responsabilidade que menciona tecnologia | Vazou implementação para o domínio |
| Ninguém "é dono" de uma regra importante | Lacuna — falta um conceito |

---

### Priorizando: core primeiro

Lembre da aula anterior: comece pelos **conceitos centrais**. Para periféricos, uma responsabilidade simples basta:

| Tipo | Nível de análise |
|---|---|
| **Core** (`Pedido`, `Empréstimo`) | Matriz Faz/Não faz + validação com especialista |
| **Peripheral** (`Endereço`, `Categoria`) | Uma frase de propósito, sem over-engineering |

`Endereço` → *"Representar um local físico para entrega ou correspondência."* Pronto. Não precisa de matriz.

---

## 3. Exemplos Simples

### Exemplo 1 — Biblioteca: `Empréstimo`

**Contexto:** Você já analisou a anatomia do Empréstimo na aula 3-1. Agora vamos **descobrir** a responsabilidade com as técnicas.

| Técnica | Resultado |
|---|---|
| Propósito | Sem Empréstimo, não sabemos quem tem qual livro |
| Cargo | Controlador de Custódia de Exemplares |
| Cenário | Usuário retira livro → Empréstimo registra; prazo expira → Empréstimo marca atraso |
| Eventos | "Exemplar devolvido" → Empréstimo encerra custódia |
| Faz / Não faz | **Faz:** controlar período de custódia. **Não faz:** gerenciar catálogo (`Exemplar`), gerenciar usuário (`Usuário`), calcular multa *(pode ser `Multa` ou política separada)* |

**Responsabilidade final:**
> Registrar e controlar o período em que um exemplar está sob custódia de um usuário.

---

### Exemplo 2 — E-commerce: separando `Pedido` e `Carrinho`

Ambos parecem similares. As técnicas revelam a diferença:

| | `Carrinho` | `Pedido` |
|---|---|---|
| Propósito | Intenção **temporária** e reversível | Intenção **formalizada** e comprometida |
| Cargo | Cesta de compras do visitante | Compromisso de compra |
| Evento-chave | "Visitante saiu do site" → carrinho pode expirar | "Cliente confirmou" → pedido nasce |
| Perde se sumir | Experiência de navegação | Registro legal/financeiro da venda |

**Responsabilidades distintas:**
- `Carrinho` → Manter seleção temporária de produtos durante a navegação
- `Pedido` → Representar e coordenar uma compra confirmada

Descobrir responsabilidades **separou** dois conceitos que muitos sistemas fundem incorretamente.

---

### Exemplo 3 — Hospital: `Prescrição`

| Técnica | Resultado |
|---|---|
| Propósito | Sem prescrição, medicamentos são administrados sem registro formal |
| Cargo | Autorizador de Tratamento Medicamentoso |
| Faz | Representar indicação médica de medicamento, dose e duração |
| Não faz | Administrar medicamento (`Administração`), controlar estoque farmácia (`Estoque`), agendar consulta (`Consulta`) |

**Responsabilidade:**
> Representar a indicação formal de um tratamento medicamentoso para um paciente.

---

## 4. Casos Limite (Edge Cases)

### Responsabilidade compartilhada

Às vezes dois conceitos parecem compartilhar uma preocupação:

> *"Tanto o Pedido quanto o Estoque precisam garantir que a venda seja possível."*

**Como tratar:** a responsabilidade **primária** pertence a um só. O Estoque garante disponibilidade; o Pedido **consulta** o Estoque antes de confirmar. A responsabilidade do Pedido é *coordenar* — não *controlar estoque*.

Regra prática: se dois conceitos têm a **mesma** responsabilidade primária, algo está errado.

---

### Responsabilidade vs. política

> *"Quem é responsável por calcular a multa por atraso?"*

O **Empréstimo** sabe que está atrasado (estado). A **regra de quanto cobrar** pode ser uma Política ou Domain Service (Módulo 5). Descobrir responsabilidades não significa colocar **toda** lógica dentro do conceito — significa saber **quem é dono de qual preocupação**.

---

### Conceito que existe por razão técnica, não de domínio

> *"Quem é responsável pelo `PedidoDTO`?"*

DTOs, logs e caches não têm responsabilidade de domínio — são artefatos técnicos. Se você está descobrindo responsabilidades e o "conceito" só existe por causa da arquitetura, ele provavelmente **não pertence ao modelo de domínio**.

---

### Responsabilidade que muda com o contexto

`Produto` em um e-commerce de moda vs. `Produto` em um marketplace:

| Contexto | Responsabilidade de `Produto` |
|---|---|
| Loja própria | Representar item do catálogo da loja |
| Marketplace | Representar oferta de um vendedor específico |

O **mesmo nome** pode ter responsabilidades diferentes em Bounded Contexts diferentes (Módulo 10). Por ora, documente a responsabilidade **no contexto que você está modelando**.

---

## 5. Erros Comuns

### Confundir responsabilidade com comportamento

**Erro:** *"Responsabilidade: confirmar, cancelar e calcular total."*
**Correção:** confirmar e cancelar são **comportamentos**. A responsabilidade seria: *"Representar e coordenar a intenção de compra."*

---

### Atribuir tudo ao conceito central

**Erro:** `Pedido` responsável por itens, frete, pagamento, estoque, nota fiscal e fidelidade.
**Problema:** God Object disfarçado de domínio.
**Correção:** `Pedido` coordena; cada preocupação tem seu dono.

---

### Responsabilidade copiada do sistema legado

**Erro:** *"NotaFiscal é responsável por gerar XML, assinar digitalmente e enviar ao SEFAZ."*
**Problema:** isso é **implementação**, não propósito de domínio.
**Correção:** *"Representar o documento fiscal de uma venda."* Os detalhes técnicos ficam fora.

---

### Ignorar a coluna "Não faz"

**Erro:** definir só o que o conceito faz, sem delimitar.
**Problema:** fronteiras borradas; regras duplicadas depois.
**Correção:** sempre que possível, complete a matriz Faz/Não faz.

---

### Forçar responsabilidade em conceito periférico

**Erro:** gastar horas refinando a responsabilidade de `Categoria`.
**Problema:** over-analysis em conceito que suporta outros.
**Correção:** uma frase basta. Invista tempo nos centrais.

---

## 6. Boas Práticas

1. **Comece pelos conceitos centrais** — use a priorização da aula 3-2
2. **Escreva em uma frase** — se não cabe, divida o conceito ou a responsabilidade
3. **Use a linguagem ubíqua** — o especialista deve reconhecer a frase
4. **Valide com cenários reais** — caminhe fluxos e verifique se os donos fazem sentido
5. **Documente "Não faz"** — especialmente para conceitos core
6. **Marque lacunas com `[?]`** — responsabilidade incerta é informação, não falha
7. **Revise após descobrir comportamentos** — na próxima aula você verá se comportamentos "escapam" do conceito, sinal de responsabilidade mal definida

**Template sugerido:**

```
Conceito: ___________
Tipo: [ ] Core  [ ] Peripheral

Responsabilidade (1 frase):
  ___________

Faz:
  - ___________
  - ___________

Não faz (delegado a):
  - ___________ → conceito: ___________
  - ___________ → conceito: ___________

Validado com especialista: [ ] Sim  [ ] Pendente
Lacunas: ___________
```

---

## 7. Resumo da Aula

- **Responsabilidade** é o propósito do conceito — *por que ele existe* —, distinta de comportamento, estado e restrições
- Responsabilidades **não aparecem prontas** nas entrevistas; você as descobre traduzindo narrativas em atribuições de propósito
- **Boas responsabilidades** são claras, únicas, de domínio, estáveis e delimitadas
- **Sete técnicas** principais: pergunta do propósito, teste do cargo, caminhada por cenário, eventos e reações, perguntas ao especialista, matriz Faz/Não faz, e reconhecimento de sinais de erro
- A coluna **"Não faz"** é essencial — descobrir responsabilidades inclui saber **delegar**
- Priorize **conceitos centrais**; periféricos recebem análise leve
- Lacunas e incertezas devem ser **documentadas**, não escondidas

---

## 8. Exercício

Usando o domínio de **biblioteca** (onde você já trabalhou com `Empréstimo`), descubra e documente as responsabilidades de **dois conceitos**:

1. **`Exemplar`** — o item físico do acervo (um livro específico na prateleira)
2. **`Multa`** — a penalidade por devolução tardia

Para cada um:

1. Escreva a **responsabilidade em uma frase**
2. Preencha a matriz **Faz / Não faz** (mínimo 2 itens em cada coluna)
3. Indique se é conceito **core** ou **peripheral** e justifique em uma linha
4. Marque com `[?]` qualquer ponto que precise de validação com especialista

Use as técnicas da aula. Não precisa preencher comportamentos, estado ou restrições — foco apenas em responsabilidades.

---

## Resposta do Exercício

### 1. `Exemplar`

**Classificação:** **Core** — é a unidade física sobre a qual o empréstimo opera; sem exemplar, não há custódia, disponibilidade nem rastreio do acervo.

**Responsabilidade (1 frase):**
> Representar e controlar a disponibilidade de uma cópia física específica de uma obra no acervo.

| Faz | Não faz (delegado a) |
|---|---|
| Identificar uma cópia física concreta (código de barras, localização na estante) | Registrar período de custódia com usuário → `Empréstimo` |
| Indicar se está disponível, emprestado, em reparo ou baixado | Calcular ou cobrar multa por atraso → `Multa` |
| Refletir condição física da cópia (ex.: danificada, perdida) | Manter dados bibliográficos da obra (título, autor, ISBN) → `Obra` / catálogo |
| `[?]` Bloquear empréstimo quando indisponível ou danificado | Gerenciar cadastro e permissões do usuário → `Usuário` |

**Técnicas aplicadas:**

| Técnica | Resultado |
|---|---|
| Pergunta do propósito | Sem Exemplar, o acervo vira catálogo abstrato — não sabemos *qual* cópia está na prateleira |
| Teste do cargo | "Guardião de Cópia Física" |
| Caminhada por cenário | Usuário pede livro → bibliotecário verifica se *este exemplar* está disponível antes de registrar empréstimo |
| Delimitação | Empréstimo controla *quem tem*; Exemplar controla *se pode ser emprestado* |

**Lacunas `[?]`:**
- O Exemplar **bloqueia** empréstimo por regra própria, ou apenas **informa** indisponibilidade e o Empréstimo decide?
- "Em reparo" e "baixado" são estados do Exemplar ou motivos registrados em outro conceito?

---

### 2. `Multa`

**Classificação:** **Peripheral** — apoia o fluxo de empréstimo, mas o coração do domínio é custodiar exemplares (`Empréstimo` + `Exemplar`); multa é consequência financeira de uma regra de atraso.

**Responsabilidade (1 frase):**
> Representar a penalidade financeira devida por um empréstimo devolvido após o prazo.

| Faz | Não faz (delegado a) |
|---|---|
| Registrar valor, motivo e vínculo com o empréstimo que gerou a penalidade | Detectar que o empréstimo está atrasado → `Empréstimo` |
| Representar status da cobrança (pendente, paga, cancelada, `[?]` isenta) | Calcular dias de atraso → `Empréstimo` *(ou política de cálculo)* |
| `[?]` Representar regras de isenção ou desconto aplicadas a esta multa específica | Processar pagamento (cartão, dinheiro, PIX) → `Pagamento` / caixa |
| Manter histórico da penalidade para consulta e auditoria | Definir tarifa por dia de atraso → Política de Multas / regra de domínio |

**Técnicas aplicadas:**

| Técnica | Resultado |
|---|---|
| Pergunta do propósito | Sem Multa, o atraso existe (`Empréstimo` atrasado), mas não há registro formal do débito |
| Teste do cargo | "Registrador de Penalidade Financeira" — distinto do "Controlador de Custódia" (`Empréstimo`) |
| Eventos | "Empréstimo marcado como atrasado" → `[?]` dispara criação de Multa; "Multa paga" → encerra pendência |
| Responsabilidade vs. política | Empréstimo sabe *que* está atrasado; Política define *quanto* cobrar; Multa *registra* o débito |

**Lacunas `[?]`:**
- Multa é criada **automaticamente** no dia seguinte ao vencimento, ou **manualmente** pelo bibliotecário?
- Isenção por primeira infração é responsabilidade da Multa ou de uma Política externa?
- Multa cancelada por perda do exemplar — quem é dono desse encerramento: `Multa`, `Empréstimo` ou `Exemplar`?

---

### Fronteira entre os dois conceitos

```
Obra (catálogo)          → dados bibliográficos
    ↓
Exemplar (core)          → cópia física + disponibilidade
    ↓
Empréstimo (core)        → custódia temporária + prazo
    ↓
Multa (peripheral)       → débito financeiro por atraso
```

A separação evita três erros comuns:
1. `Exemplar` calcular multa *(responsabilidade financeira no lugar errado)*
2. `Empréstimo` armazenar valor da multa *(mistura custódia com cobrança)*
3. `Multa` controlar disponibilidade do livro *(penalidade não é guardiã do acervo)*

---

### O que essa resposta demonstra

| Técnica aplicada | Onde |
|---|---|
| Pergunta do propósito | Responsabilidades derivadas da perda se o conceito sumir |
| Teste do cargo | Cargos distintos para Exemplar, Empréstimo e Multa |
| Matriz Faz / Não faz | Delimitação explícita entre os três conceitos |
| Core vs Peripheral | Exemplar core; Multa peripheral com justificativa |
| Responsabilidade vs. política | Cálculo da tarifa delegado à Política |
| Lacunas documentadas | Marcadores `[?]` em pontos de validação com especialista |
