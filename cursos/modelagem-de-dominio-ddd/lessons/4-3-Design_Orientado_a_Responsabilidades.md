---
module_number: 4
lesson_in_module: 3
lesson_number: 4-3
lesson_name: Design Orientado a Responsabilidades
captured_date: 2026-07-08
course: modelagem-de-dominio-ddd
---

# Módulo 4 — Análise Orientada a Objetos (OOA)
## Aula 3: Design Orientado a Responsabilidades

---

## 1. Introdução

Na aula anterior, você aprendeu a usar **cartões CRC** para explorar *quem faz o quê* e *com quem colabora* — sem se preocupar ainda com atributos ou código.

Hoje damos o próximo passo: **Design Orientado a Responsabilidades** (*Responsibility-Driven Design*, RDD). É a abordagem que transforma essa exploração em um **método consciente de design**: você não começa perguntando "quais campos essa classe tem?", mas sim **"quais responsabilidades esse objeto assume no domínio?"**

**Por que isso importa?** Classes organizadas em torno de dados tendem a virar "sacos de getters e setters" onde a lógica de negócio fica espalhada em serviços externos. Classes organizadas em torno de responsabilidades **carregam o comportamento do domínio** — exatamente o que você quer em modelagem de domínio.

**Onde você vai usar isso?** Ao refinar cartões CRC em designs estáveis; ao decidir onde colocar regras de negócio; ao conduzir role-playing com a equipe; e como base para os padrões GRASP que veremos nas próximas aulas (Especialista em Informação, Criador, Controlador, etc.).

**Objetivo desta aula:** projetar classes em torno de responsabilidades, não de estruturas de dados.

---

## 2. Teoria

### O que é Design Orientado a Responsabilidades?

**RDD** é uma abordagem de design OO criada por Rebecca Wirfs-Brock nos anos 1990. A ideia central é simples:

> **Objetos existem para cumprir responsabilidades. O design emerge das colaborações necessárias para cumpri-las.**

Em vez de começar com um diagrama de classes cheio de atributos, você começa com **cenários de uso** e pergunta: *quem precisa saber o quê? Quem precisa fazer o quê? Quem pede ajuda a quem?*

Isso conecta diretamente ao que você já fez:
- No **Módulo 3**, descobriu responsabilidades nos **conceitos** de domínio
- Na **aula de CRC**, colocou essas responsabilidades em **classes candidatas**
- Agora, com RDD, você **valida e refina** esse design percorrendo cenários reais

### Os dois tipos de responsabilidade

Toda responsabilidade de um objeto se encaixa em um destes dois tipos:

| Tipo | O que é | Pergunta-guia | Exemplo (`Pedido`) |
|---|---|---|---|
| **Conhecimento** (*knowing*) | Informação que o objeto **mantém** ou **calcula** | *O que esse objeto sabe?* | Sabe seus itens, sabe seu status, sabe calcular o total |
| **Ação** (*doing*) | Comportamento que o objeto **executa** | *O que esse objeto faz?* | Adiciona item, confirma, cancela |

Um objeto saudável tem **ambos os tipos equilibrados**: ele sabe o suficiente para agir, e age sobre o que sabe.

```
❌ Só conhecimento (anêmico):
   Pedido → getItens(), getStatus(), setStatus()
   (Alguém de fora decide o que fazer com esses dados)

❌ Só ação (sem fundamento):
   PedidoService → confirmar(pedidoId)
   (A lógica vive fora do conceito de domínio)

✅ Conhecimento + ação (rico):
   Pedido → adicionarItem(produto, qtd)
           confirmar()
           cancelar()
   (O objeto sabe e age sobre o que sabe)
```

### Clientes e servidores: a dinâmica das colaborações

Em RDD, objetos se relacionam como **clientes** e **servidores**:

- O **cliente** precisa de algo e **solicita** a um servidor
- O **servidor** tem a **responsabilidade** de atender o pedido

```
Cliente: Pedido
  "Preciso saber se este produto está disponível"
       ↓ solicita
Servidor: Estoque
  "Eu sei verificar disponibilidade" → verificarDisponibilidade(produto, qtd)
```

Essa dinâmica é o que os cartões CRC já capturam na coluna de **Colaboradores**. RDD torna isso explícito: cada colaboração é um **contrato** — o cliente promete pedir de forma clara, o servidor promete entregar o que sabe fazer.

### O processo RDD em 4 passos

#### Passo 1 — Escolha um cenário de uso

Pegue um fluxo real do domínio. Não abstraia demais.

> *"O tutor agenda uma consulta para o pet na clínica veterinária."*

#### Passo 2 — Identifique os participantes

Quais objetos do domínio aparecem nesse cenário?

- Tutor, Pet, Consulta, Agenda, Veterinário

#### Passo 3 — Percorra o cenário (role-playing)

Simule o fluxo passo a passo. Para cada ação, pergunte:

1. **Quem** deveria fazer isso?
2. **O que** ele precisa saber para fazer?
3. **De quem** ele precisa pedir ajuda?

```
Cenário: Tutor agenda consulta

1. Tutor solicita agendamento
   → Quem recebe? Agenda
   → Agenda precisa saber: horários livres, veterinários disponíveis
   → Agenda colabora com: Veterinário, Consulta

2. Agenda verifica disponibilidade
   → Veterinário sabe seus horários livres
   → Agenda pede: veterinario.horariosLivres(data)

3. Agenda cria a consulta
   → Consulta nasce com: pet, veterinário, data/hora
   → Consulta valida: pet tem tutor ativo? data é futura?

4. Agenda confirma ao Tutor
   → Retorna a Consulta criada
```

#### Passo 4 — Registre responsabilidades e colaborações

Atualize os cartões CRC com o que o role-playing revelou. Responsabilidades que "sobraram" sem dono claro são sinais de classes faltando ou mal definidas.

### Contratos: o que cada objeto promete

RDD introduz a ideia de **contrato** entre objetos. Um contrato tem três partes:

| Parte | Significado | Exemplo |
|---|---|---|
| **Obrigações** | O que o servidor **deve** fazer quando solicitado | `Estoque` deve verificar disponibilidade quando pedido |
| **Expectativas** | O que o cliente **precisa fornecer** | `Pedido` deve informar produto e quantidade válidos |
| **Garantias** | O que o servidor **promete entregar** | `Estoque` garante resposta booleana correta |

Contratos implícitos viram bugs. Contratos explícitos viram **invariantes e pré-condições** — temas que você já estudou no Módulo 3.

### RDD vs design orientado a dados

| Aspecto | Orientado a dados | Orientado a responsabilidades |
|---|---|---|
| Pergunta inicial | "Quais campos preciso?" | "Quem faz o quê neste cenário?" |
| Unidade de design | Tabela/registro | Colaboração entre objetos |
| Onde fica a lógica | Services, controllers, helpers | Nos próprios objetos de domínio |
| Evolução | Adicionar campos e queries | Adicionar responsabilidades e colaborações |
| Teste de qualidade | "Os dados estão corretos?" | "Cada responsabilidade tem um dono claro?" |

### A conexão com GRASP

RDD é a **filosofia**; **GRASP** (*General Responsibility Assignment Software Patterns*) são os **padrões práticos** para decidir *onde* colocar cada responsabilidade. Nas próximas aulas você aprenderá padrões como:

- **Especialista em Informação** — quem tem a informação, faz a ação
- **Criador** — quem cria instâncias de quem
- **Controlador** — quem coordena um caso de uso

Por agora, o importante é internalizar o **mindset**: responsabilidades primeiro, estrutura de dados depois.

---

## 3. Exemplos Simples

### Exemplo 1 — Biblioteca de salas

**Cenário:** Usuário reserva uma sala para reunião.

**Role-playing:**

```
Usuário → "Quero reservar a Sala B dia 15/03 das 14h às 16h"

Quem recebe a solicitação?
  → Reserva (não Usuário, não Sala diretamente)

Reserva precisa validar:
  → Sala está livre nesse horário? → pergunta a Sala
  → Usuário tem permissão? → pergunta a Usuário
  → Período é válido (futuro, duração mínima)? → Reserva sabe verificar sozinha

Reserva cria o registro e confirma
```

**Cartões CRC resultantes:**

```
┌─────────────────────────────┐
│          Reserva            │
├─────────────────────────────┤
│ Responsabilidades:          │
│  • garantir indisponibilidade│
│    do recurso no período    │
│  • validar período futuro   │
├─────────────────────────────┤
│ Colaboradores:              │
│  • Sala                     │
│  • Usuário                  │
└─────────────────────────────┘

┌─────────────────────────────┐
│           Sala              │
├─────────────────────────────┤
│ Responsabilidades:          │
│  • saber se está livre      │
│    em um período            │
├─────────────────────────────┤
│ Colaboradores:              │
│  • Reserva (para consultar) │
└─────────────────────────────┘
```

Note: `Sala` não "cria reservas" — ela só **sabe** se está livre. Quem **garante** a indisponibilidade é `Reserva`. Cada responsabilidade tem um dono.

### Exemplo 2 — Pedido de e-commerce

**Cenário:** Cliente confirma pedido.

```
Cliente confirma pedido
  → Pedido.confirmar()
      → Pedido verifica: tem itens? status é Rascunho?
      → Pedido pede a Estoque: reservar itens
      → Pedido pede a Pagamento: processar valor total
      → Pedido muda status para Confirmado
```

**Responsabilidades descobertas:**

| Classe | Conhecimento | Ação |
|---|---|---|
| `Pedido` | itens, status, total | confirmar, cancelar, calcular total |
| `Estoque` | quantidades disponíveis | reservar, liberar |
| `Pagamento` | valor, método | processar, estornar |

Se `Pedido.confirmar()` precisasse acessar diretamente campos internos de `Estoque`, o contrato estaria quebrado — `Pedido` seria cliente, mas invadindo o servidor.

---

## 4. Casos de Borda

### Responsabilidade órfã

Durante o role-playing, uma ação aparece mas **nenhum objeto quer assumi-la**:

> *"Quem envia o e-mail de confirmação?"*

Nenhum conceito de domínio deveria "enviar e-mail" — isso é infraestrutura. Solução: um **objeto de fabricação pura** (*Pure Fabrication*, aula futura) ou um evento de domínio que a infraestrutura consome. O importante é **não forçar** a responsabilidade em um conceito de domínio só porque precisa de um dono.

### Responsabilidade disputada

Dois objetos querem a mesma responsabilidade:

> Tanto `Pedido` quanto `Pagamento` querem "calcular o desconto"

Sinal de conceito mal delimitado. Pergunte: *quem tem a informação necessária?* Se ambos têm, talvez exista um terceiro conceito (`PoliticaDeDesconto`) que deveria existir.

### Cenário que revela classe faltando

Ao percorrer o fluxo, você percebe que vários objetos precisam da mesma informação que ninguém tem:

> `Pedido`, `Estoque` e `Entrega` precisam saber o "peso total" — mas ninguém calcula

Isso é um sinal para criar um novo conceito ou atribuir a responsabilidade a quem já tem os dados para calculá-la (antecipando o padrão Especialista em Informação).

### Cenário circular

A pede ajuda a B, B pede ajuda a C, C pede ajuda a A. Colaborações circulares indicam responsabilidades mal distribuídas ou um conceito que deveria estar em nível superior coordenando os demais.

---

## 5. Erros Comuns

### Começar pelos atributos

```
❌ "Pedido tem: id, data, status, itens, total"
   (E agora? O que ele FAZ com isso?)

✅ "Pedido é responsável por registrar intenção de compra,
    calcular total e controlar transições de status"
   (Os atributos emergem das responsabilidades)
```

### Concentrar tudo em um "Gerenciador"

```
❌ PedidoManager, ReservaService, ConsultaController
   (Um objeto faz tudo; os de domínio ficam anêmicos)
```

Se o nome termina em Manager/Service/Handler e conhece todos os outros objetos, provavelmente está absorvendo responsabilidades que pertencem ao domínio.

### Confundir colaborador com responsável

Ter `Estoque` listado como colaborador de `Pedido` não significa que `Pedido` delega *toda* sua lógica ao estoque. Colaboração é **pedir ajuda pontual**, não terceirizar o propósito.

### Ignorar cenários de exceção

Role-playing só do "caminho feliz" produz designs frágeis. Sempre percorra também:

- O que acontece se a validação falhar?
- O que acontece se o colaborador não estiver disponível?
- Quem é responsável por lidar com a falha?

---

## 6. Boas Práticas

1. **Sempre parta de um cenário concreto** — abstrações sem fluxo real produzem designs genéricos e inúteis.

2. **Use role-playing em grupo** — uma pessoa "interpreta" cada objeto. Discussões surgem naturalmente quando duas pessoas querem assumir a mesma ação.

3. **Escreva responsabilidades como verbos no infinitivo** — "calcular total", "validar disponibilidade", "controlar ciclo de vida". Substantivos puros indicam dados, não comportamento.

4. **Prefira muitos objetos simples a poucos objetos complexos** — se um cartão CRC tem mais de 5–7 responsabilidades, considere dividir.

5. **Atualize CRC cards após cada cenário** — o design evolui; os cartões devem refletir a versão atual.

6. **Valide com especialistas de domínio** — mostre o role-playing para quem entende o negócio. Se soa estranho para eles ("Por que o estoque confirmaria o pedido?"), o design provavelmente está errado.

---

## 7. Resumo da Aula

- **RDD** projeta classes em torno de **responsabilidades** (conhecimento + ação), não de estruturas de dados.
- Objetos colaboram como **clientes** e **servidores**, com **contratos** implícitos entre eles.
- O processo central é: **cenário → participantes → role-playing → responsabilidades e colaborações**.
- Cartões CRC são a ferramenta natural do RDD — role-playing valida e refina os cartões.
- Responsabilidades órfãs, disputadas ou cenários circulares são **sinais de design** que precisam de atenção.
- GRASP (próximas aulas) fornece padrões concretos para decidir *onde* colocar cada responsabilidade.

---

## 8. Exercício

Considere o domínio de uma **clínica veterinária** com os conceitos: `Tutor`, `Pet`, `Consulta`, `Veterinário` e `Prontuário`.

**Cenário:** *O veterinário finaliza uma consulta, registra o diagnóstico e prescreve um medicamento.*

Usando o processo RDD (cenário → participantes → role-playing → responsabilidades):

1. Percorra o cenário passo a passo, indicando **quem faz cada ação** e **de quem pede ajuda**.
2. Liste as **responsabilidades** (conhecimento e ação) de cada classe envolvida.
3. Identifique **uma colaboração** que poderia gerar ambiguidade (dois objetos disputando a mesma responsabilidade) e explique como você resolveria.

---

## 9. Resposta do Exercício

### 1. Role-playing do cenário

**Cenário:** O veterinário finaliza uma consulta, registra o diagnóstico e prescreve um medicamento.

#### Passo a passo

```
1. Veterinário solicita finalizar a consulta em andamento
   → Quem recebe? Consulta
   → Consulta verifica: status é "Em andamento"? veterinário é o responsável?
   → Consulta colabora com: Veterinário (confirmar vínculo)

2. Consulta é finalizada
   → Consulta muda status para "Finalizada"
   → Consulta registra data/hora de encerramento
   → Consulta sabe fazer isso sozinha (conhecimento + ação)

3. Veterinário registra o diagnóstico
   → Quem recebe? Diagnóstico (novo objeto) ou Consulta?
   → Consulta cria/vincula o Diagnóstico
   → Diagnóstico valida: descrição não vazia, CID válido (se aplicável)
   → Consulta colabora com: Diagnóstico, Prontuário

4. Diagnóstico é registrado no prontuário do pet
   → Quem registra? Prontuário
   → Prontuário recebe o Diagnóstico e o armazena no histórico
   → Prontuário colabora com: Pet (saber de qual pet é o prontuário)

5. Veterinário prescreve medicamento
   → Quem recebe? Prescrição (novo objeto) ou Consulta?
   → Consulta cria a Prescrição vinculada ao Diagnóstico
   → Prescrição valida: medicamento informado, dosagem válida, duração > 0
   → Prescrição colabora com: Diagnóstico (vincular à causa)

6. Prescrição é registrada no prontuário
   → Prontuário adiciona a Prescrição ao histórico
   → Prontuário colabora com: Pet
```

**Fluxo resumido:**

| Passo | Ação | Responsável | Pede ajuda a |
|---|---|---|---|
| 1 | Finalizar consulta | `Consulta` | `Veterinário` |
| 2 | Registrar diagnóstico | `Consulta` (cria) → `Diagnóstico` (valida) | `Prontuário` |
| 3 | Armazenar no histórico | `Prontuário` | `Pet` |
| 4 | Prescrever medicamento | `Consulta` (cria) → `Prescrição` (valida) | `Diagnóstico` |
| 5 | Armazenar prescrição | `Prontuário` | `Pet` |

### 2. Responsabilidades por classe

#### `Consulta`

| Tipo | Responsabilidade |
|---|---|
| **Conhecimento** | Sabe seu status, data, pet atendido, veterinário responsável |
| **Conhecimento** | Sabe se pode ser finalizada (pré-condições) |
| **Ação** | Iniciar atendimento |
| **Ação** | Finalizar atendimento |
| **Ação** | Criar e vincular `Diagnóstico` |
| **Ação** | Criar e vincular `Prescrição` |

#### `Veterinário`

| Tipo | Responsabilidade |
|---|---|
| **Conhecimento** | Sabe sua especialidade, CRMV, agenda |
| **Ação** | Solicitar finalização da consulta (como ator externo ao fluxo) |

> O `Veterinário` **não** registra diagnóstico nem prescreve diretamente — ele **solicita** ações à `Consulta`. Isso preserva o contrato: a consulta é o contexto do atendimento.

#### `Prontuário`

| Tipo | Responsabilidade |
|---|---|
| **Conhecimento** | Sabe o histórico completo de atendimentos do pet |
| **Conhecimento** | Sabe a qual `Pet` pertence |
| **Ação** | Registrar entrada no histórico (diagnóstico, prescrição) |
| **Ação** | Consultar histórico por período ou tipo |

#### `Pet`

| Tipo | Responsabilidade |
|---|---|
| **Conhecimento** | Sabe espécie, raça, peso, tutor responsável |
| **Conhecimento** | Sabe referência ao seu `Prontuário` |
| **Ação** | (Nenhuma direta neste cenário — é referência) |

#### `Tutor`

| Tipo | Responsabilidade |
|---|---|
| **Conhecimento** | Sabe seus pets, dados de contato |
| **Ação** | (Não participa deste cenário) |

#### Objetos emergentes do role-playing

| Classe | Tipo | Responsabilidade |
|---|---|---|
| `Diagnóstico` | Conhecimento | Descrição, CID, data |
| `Diagnóstico` | Ação | Validar integridade |
| `Prescrição` | Conhecimento | Medicamento, dosagem, duração |
| `Prescrição` | Ação | Validar dosagem e duração |

### 3. Ambiguidade e resolução

#### Colaboração ambígua: quem registra o diagnóstico?

Dois objetos disputam a responsabilidade:

- **`Consulta`** poderia registrar o diagnóstico diretamente (tem o contexto do atendimento)
- **`Prontuário`** poderia receber e armazenar o diagnóstico (é o dono do histórico)

**Por que é ambíguo?** Ambos têm argumentos válidos:
- `Consulta` estava presente no atendimento — tem o contexto
- `Prontuário` é o guardião do histórico médico — é seu propósito

#### Resolução (aplicando RDD)

Pergunta-chave: *quem tem a informação necessária no momento da ação?*

| Objeto | Tem a informação? | Deveria armazenar? |
|---|---|---|
| `Consulta` | Sim — presenciou o atendimento | Não — não é guardião do histórico |
| `Prontuário` | Não — não participou do atendimento | Sim — é seu propósito central |

**Solução:** dividir em duas responsabilidades distintas:

1. **`Consulta`** → **cria** o `Diagnóstico` (tem o contexto do atendimento)
2. **`Prontuário`** → **armazena** o `Diagnóstico` no histórico (tem o propósito de guardar)

```
Veterinário → Consulta.finalizar()
                → Consulta.criarDiagnostico(descricao, cid)
                    → Diagnóstico valida integridade
                → Prontuário.registrar(diagnostico)
                    → Prontuário adiciona ao histórico do Pet
```

Cada objeto tem **uma responsabilidade clara**: `Consulta` produz, `Prontuário` preserva. Nenhum invade o território do outro.

> Esse padrão — separar *criação no contexto* de *armazenamento no histórico* — aparece frequentemente em domínios clínicos, financeiros e jurídicos. Antecipa o padrão **Especialista em Informação** da próxima aula.
