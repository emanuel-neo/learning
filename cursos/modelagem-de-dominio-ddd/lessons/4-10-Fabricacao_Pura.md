---
module_number: 4
lesson_in_module: 10
lesson_number: 4-10
lesson_name: Fabricação Pura
captured_date: 2026-07-09
course: modelagem-de-dominio-ddd
---

# Módulo 4 — Análise Orientada a Objetos (OOA)
## Aula 10: Fabricação Pura (Pure Fabrication)

**Progresso:** 34/129 aulas · Módulo 4 (próxima: 10/12)  
**Objetivo:** saber quando introduzir objetos que **não existem no domínio**.

---

## 1. Introdução

Nas aulas anteriores você aprendeu a distribuir responsabilidades com **Especialista em Informação**, **Baixo Acoplamento**, **Alta Coesão**, **Criador**, **Controller** e **Polimorfismo**. Todas essas heurísticas pressupõem que existe um lugar natural no modelo para colocar cada responsabilidade.

Mas e quando **não existe**?

Imagine que você precisa gerar um relatório em PDF a partir de um empréstimo na biblioteca. O especialista de domínio fala sobre *Empréstimo*, *Livro*, *Usuário* — ninguém fala sobre "gerador de PDF". Forçar essa responsabilidade dentro de `Emprestimo` violaria coesão e acoplaria o domínio a detalhes técnicos.

A **Fabricação Pura** (Pure Fabrication) é a heurística GRASP que responde:

> **Quando nenhum conceito de domínio deve receber uma responsabilidade, crie uma classe artificial — fora do vocabulário do negócio — para mantê-la coesa e desacoplada.**

Isso importa porque modelar bem não significa "tudo tem que ser conceito de domínio". Significa saber **onde cada responsabilidade pertence** — e às vezes a resposta é um objeto fabricado, não um objeto de negócio.

Você vai usar isso ao decidir onde colocar persistência, formatação, cálculos complexos que não pertencem a nenhuma entidade, adaptadores e utilitários de orquestração técnica.

---

## 2. Teoria

### O que é Fabricação Pura?

É a heurística que diz:

> **Atribua um conjunto altamente coeso de responsabilidades a uma classe artificial que não representa um conceito do domínio, para obter baixo acoplamento, alta coesão ou reutilização.**

A palavra-chave é **artificial**: a classe foi **fabricada pelo designer** para resolver um problema de design — ela **não veio** da entrevista com o especialista de domínio.

### A tensão com Especialista em Informação

Lembre da regra do Especialista em Informação: *"quem tem a informação, faz"*. Fabricação Pura é, em muitos casos, a **exceção consciente** a essa regra.

| Situação | Especialista em Informação diria | Fabricação Pura diz |
|---|---|---|
| Calcular total do pedido | `Pedido` calcula (tem os itens) | ✅ Mantém no domínio |
| Persistir pedido no banco | `Pedido` salvaria a si mesmo? | ❌ Crie `PedidoRepositorio` |
| Gerar PDF do extrato | `Conta` geraria PDF? | ❌ Crie `ExtratoPdfGerador` |
| Converter entidade para DTO de API | `Produto` se serializaria? | ❌ Crie `ProdutoMapper` |

O Especialista em Informação é a **primeira escolha**. Fabricação Pura entra quando segui-lo **prejudicaria** coesão ou acoplamento.

### Sinais de que você precisa fabricar

1. **A responsabilidade é técnica, não de negócio** — persistência, serialização, formatação, envio de e-mail, logging.
2. **Colocar no domínio violaria Alta Coesão** — a classe acumularia responsabilidades sem relação com seu conceito.
3. **Colocar no domínio violaria Baixo Acoplamento** — o domínio passaria a depender de bibliotecas externas (PDF, HTTP, ORM).
4. **Nenhum especialista de domínio usaria esse nome** — se você precisa explicar a classe com jargão técnico, provavelmente é fabricação.
5. **A responsabilidade serve a múltiplos conceitos** — um repositório serve várias entidades; um mapper serve vários tipos.

### O que Fabricação Pura **não** é

| Fabricação Pura | Não confundir com |
|---|---|
| Classe artificial para design técnico | **Serviço de Domínio** — representa uma operação de negócio que não cabe em uma entidade (ex.: `TransferenciaEntreContas`) |
| `PedidoRepositorio`, `ExtratoPdfGerador` | **Controller** — coordena fluxo de caso de uso |
| Objeto fora do vocabulário do negócio | **Value Object** — existe no domínio (ex.: `Dinheiro`, `Endereco`) |

A diferença crucial: **Serviço de Domínio** é algo que o especialista reconhece como operação de negócio ("transferir entre contas", "calcular frete"). **Fabricação Pura** é algo que só o desenvolvedor precisa ("salvar no banco", "converter para JSON").

### O padrão mental

```
1. Identifique a responsabilidade
2. Pergunte: algum conceito de domínio deveria ter isso? (Especialista em Informação)
3. Se sim → coloque no domínio
4. Se não (viola coesão/acoplamento) → fabrique uma classe artificial
5. Nomeie pela responsabilidade técnica, não force vocabulário de domínio
```

---

## 3. Exemplos simples

### Exemplo 1 — Repositório de empréstimos (biblioteca)

**Responsabilidade:** persistir e recuperar empréstimos.

- `Emprestimo` tem as informações do empréstimo ✅
- Mas `Emprestimo` **não deveria saber** SQL, conexão com banco, ORM ❌

**Solução:** `EmprestimoRepositorio` — classe fabricada que encapsula persistência.

```
Emprestimo          → conceito de domínio (regras, estados, invariantes)
EmprestimoRepositorio → fabricação pura (salvar, buscar, listar)
```

O especialista de domínio nunca diria "repositório de empréstimo", mas o sistema precisa dessa responsabilidade em algum lugar.

### Exemplo 2 — Gerador de recibo de venda

**Responsabilidade:** formatar os dados de uma venda em um documento legível (texto, HTML, PDF).

- `Venda` conhece itens, totais, descontos ✅
- Mas `Venda` **não deveria saber** layout de PDF, fontes, margens ❌

**Solução:** `ReciboGerador` — recebe uma `Venda` (ou seus dados) e produz o documento.

```
Venda.total()           → domínio (Especialista em Informação)
ReciboGerador.gerar(venda) → fabricação pura (formatação técnica)
```

### Exemplo 3 — Calculadora de rota de entrega

**Responsabilidade:** calcular a melhor rota entre depósito e endereço de entrega.

- `Pedido` conhece o endereço de entrega ✅
- Mas o algoritmo de roteamento (grafo, APIs de mapa) é **infraestrutura pura** ❌

**Solução:** `RotaCalculadora` — classe fabricada que recebe endereços e retorna rota.

Aqui há um detalhe importante: se o domínio tem uma regra de negócio *"frete expresso usa rota mais curta, frete econômico usa rota mais barata"*, essa **decisão** pertence ao domínio (política/serviço de domínio). A **execução do cálculo de rota** é fabricação pura.

---

## 4. Casos de borda

- **Fabricação disfarçada de domínio:** criar `GerenciadorDePedidos` com 15 métodos que misturam regras de negócio e persistência. Isso não é fabricação pura — é um "God Object". Fabricação pura deve ser **focada** (uma responsabilidade coesa).
- **Serviço de domínio vs fabricação:** `CalculadoraDeFrete` pode ser serviço de domínio se o especialista fala sobre "cálculo de frete" como operação de negócio. Mas `FreteApiAdapter` (que chama API dos Correios) é fabricação pura.
- **Quando a fabricação cresce demais:** se `PedidoRepositorio` começa a aplicar regras de negócio ("só salva pedido confirmado"), a regra volta para o domínio e o repositório fica só com persistência.
- **Fabricação no domínio vs fora:** repositórios e mappers geralmente ficam **fora** do núcleo de domínio (camada de infraestrutura ou aplicação). Isso protege o modelo de dependências técnicas — tema que você verá no Módulo 13.

---

## 5. Erros comuns

1. **Forçar tudo no domínio** — colocar `salvar()`, `toJson()`, `enviarEmail()` dentro de entidades "porque Especialista em Informação". Resultado: domínio acoplado a infraestrutura.
2. **Fabricar demais** — criar classes artificiais para regras que **são** de domínio (ex.: `DescontoCalculadora` quando `Pedido` deveria calcular desconto). Resultado: modelo anêmico.
3. **Nomear com vocabulário de domínio** — chamar a classe fabricada de `Emprestimo` quando ela só persiste dados. O nome deve refletir a **responsabilidade técnica** (`EmprestimoRepositorio`, não `Emprestimo`).
4. **Confundir com Controller** — Controller coordena fluxo; fabricação executa uma tarefa técnica específica. `RegistrarEmprestimoController` orquestra; `EmprestimoRepositorio` persiste.
5. **Esquecer de testar a fronteira** — se a fabricação começa a conter `if` de regra de negócio, é sinal de que responsabilidade migrou para o lugar errado.

---

## 6. Boas práticas

- **Sempre tente Especialista em Informação primeiro.** Fabricação Pura é exceção, não regra.
- **Nomeie pela responsabilidade técnica:** `Repositorio`, `Mapper`, `Gerador`, `Adaptador`, `Serializador`.
- **Mantenha fabricações pequenas e coesas** — uma responsabilidade por classe fabricada.
- **Proteja o domínio:** fabricações que dependem de infraestrutura devem ficar nas camadas externas, com o domínio dependendo apenas de **interfaces** (contratos).
- **Documente a decisão:** em revisões de modelo, anote "fabricação pura — responsabilidade técnica, não conceito de domínio" para evitar debates futuros.
- **Combine com Indirection** (próxima aula): interfaces como `PedidoRepositorio` (contrato) + `PedidoRepositorioJdbc` (implementação fabricada) desacoplam ainda mais.

---

## 7. Resumo da aula

- **Fabricação Pura** cria classes **artificiais** (fora do vocabulário do domínio) para responsabilidades que nenhum conceito de negócio deveria ter.
- É a **exceção** ao Especialista em Informação, usada quando colocar a responsabilidade no domínio violaria **Alta Coesão** ou **Baixo Acoplamento**.
- Exemplos típicos: repositórios, mappers, geradores de documento, adaptadores de API.
- **Não confundir** com Serviço de Domínio (operação de negócio reconhecida pelo especialista) nem com Controller (coordenação de fluxo).
- Regra prática: se o especialista de domínio **nunca usaria esse nome**, provavelmente é fabricação pura.

---

## 8. Exercício

Considere um sistema de **reservas de restaurante** com os conceitos de domínio: `Reserva`, `Mesa`, `Cliente`, `Cardapio`.

Para cada responsabilidade abaixo, decida:

- **(A)** vai para um conceito de domínio (qual?)
- **(B)** vira Fabricação Pura (sugira nome)
- **(C)** é outro padrão já visto (qual?)

Justifique cada decisão em 1–2 frases.

| # | Responsabilidade |
|---|---|
| 1 | Verificar se uma mesa está disponível em determinado horário |
| 2 | Salvar a reserva no banco de dados |
| 3 | Receber o clique "Confirmar Reserva" da tela e coordenar o fluxo |
| 4 | Enviar e-mail de confirmação com template HTML |
| 5 | Calcular se o cliente tem direito a desconto de aniversário |
| 6 | Converter `Reserva` para JSON da API REST |

Para os itens classificados como **(B)**, explique **por que não** colocar em `Reserva` ou `Cliente`.

---

## Resposta do exercício

### 1. Verificar se uma mesa está disponível em determinado horário

**Classificação: (A) — conceito de domínio → `Mesa`**

`Mesa` é o Especialista em Informação: ela conhece capacidade, identificação e, em colaboração com reservas existentes, pode determinar se está livre naquele horário. É uma regra que o especialista de domínio reconhece ("a mesa está disponível?").

### 2. Salvar a reserva no banco de dados

**Classificação: (B) — Fabricação Pura → `ReservaRepositorio`**

Persistência é responsabilidade técnica. Nenhum especialista de domínio fala em "repositório" — o sistema precisa disso, mas não é conceito de negócio.

**Por que não em `Reserva`?** Colocar `salvar()` em `Reserva` acoplaria a entidade a SQL, ORM e detalhes de infraestrutura, violando Alta Coesão e Baixo Acoplamento.

### 3. Receber o clique "Confirmar Reserva" e coordenar o fluxo

**Classificação: (C) — Padrão Controller → `ConfirmarReservaController`**

É um evento de sistema que precisa de orquestração: carregar objetos, invocar comportamentos, persistir, retornar resultado. Isso é papel do Controller, não de um conceito de domínio.

### 4. Enviar e-mail de confirmação com template HTML

**Classificação: (B) — Fabricação Pura → `ConfirmacaoReservaEmailEnviador`**

Envio de e-mail com template HTML é infraestrutura. O domínio sabe que "a reserva foi confirmada"; não sabe SMTP, templates HTML nem bibliotecas de e-mail.

**Por que não em `Reserva`?** `Reserva` deveria expressar o estado e as regras da reserva, não saber renderizar HTML nem conectar a um servidor de e-mail.

### 5. Calcular se o cliente tem direito a desconto de aniversário

**Classificação: (A) — conceito de domínio → `Cliente`**

`Cliente` possui a data de nascimento e a elegibilidade para desconto é regra de negócio sobre o cliente. Especialista em Informação aponta para `Cliente` (ou uma política de desconto polimórfica, se houver vários tipos).

### 6. Converter `Reserva` para JSON da API REST

**Classificação: (B) — Fabricação Pura → `ReservaMapper`**

Serialização para JSON é preocupação da camada de apresentação/API, não do domínio.

**Por que não em `Reserva`?** Forçar `toJson()` em `Reserva` acoplaria o modelo de domínio ao formato da API. Se o contrato da API mudar, o domínio seria afetado sem necessidade.

### Resumo rápido

| # | Responsabilidade | Classificação | Onde / Nome |
|---|---|---|---|
| 1 | Disponibilidade da mesa | **(A)** Domínio | `Mesa` |
| 2 | Persistir reserva | **(B)** Fabricação Pura | `ReservaRepositorio` |
| 3 | Coordenar fluxo do clique | **(C)** Controller | `ConfirmarReservaController` |
| 4 | Enviar e-mail HTML | **(B)** Fabricação Pura | `ConfirmacaoReservaEmailEnviador` |
| 5 | Desconto de aniversário | **(A)** Domínio | `Cliente` |
| 6 | Converter para JSON | **(B)** Fabricação Pura | `ReservaMapper` |

**Padrão geral:** se o especialista de domínio reconhece a operação como parte do negócio → domínio. Se é técnica (persistir, serializar, enviar e-mail) → Fabricação Pura. Se é orquestração de fluxo → Controller.

---

## Esclarecimento adicional — Serviço de Domínio e Fabricação Pura

### Serviço de domínio pode usar um repositório (fabricação pura) internamente?

**Sim, é possível e é comum** — desde que o serviço de domínio dependa de um **contrato** (interface), não da **implementação técnica**.

```
Serviço de Domínio          →  usa interface  →  Repositório (contrato)
Implementação fabricada     →  JDBC, ORM, API  →  RepositórioJdbc (infraestrutura)
```

O serviço de domínio **não sabe** que existe SQL, banco ou ORM. Ele só sabe: *"preciso buscar uma Reserva pelo ID"* ou *"preciso salvar esta Conta"*. Quem sabe dos detalhes técnicos é a fabricação pura na camada de infraestrutura.

#### Exemplo conceitual — transferência entre contas

- Nenhuma `Conta` sozinha tem todas as informações (precisa da outra conta também)
- O especialista de domínio reconhece essa operação → **Serviço de Domínio** (`TransferenciaEntreContas`)
- Esse serviço precisa **carregar** as duas contas → usa `ContaRepositorio` (fabricação pura, via interface)
- Aplica a regra de negócio (saldo suficiente, limites, etc.)
- Pede ao repositório que **persista** as alterações

| ✅ Permitido | ❌ Proibido |
|---|---|
| Serviço de domínio chama `repositorio.buscar(id)` | Serviço de domínio escreve SQL |
| Serviço de domínio recebe interface no construtor | Serviço de domínio instancia `RepositorioJdbc` diretamente |
| Regra de negócio fica no serviço de domínio | Regra de negócio migra para o repositório |

### Onde o serviço de domínio nasce e é instanciado?

**Não é sempre no Controller.** Quem orquestra o caso de uso instancia e injeta as dependências.

```
┌─────────────────────────────────────────────┐
│  Apresentação (UI, API, CLI)                │
│  → dispara evento, não instancia domínio    │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│  Aplicação (Controller / Caso de Uso)       │  ← AQUI nasce a orquestração
│  → instancia ou recebe Serviço de Domínio   │
│  → injeta Repositórios (interfaces)         │
│  → controla transação e fluxo               │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│  Domínio (Entidades, VOs, Serviços)       │
│  → NÃO se auto-instancia                  │
│  → recebe dependências de fora            │
└──────────────────┬──────────────────────────┘
                   │ (usa interface)
┌──────────────────▼──────────────────────────┐
│  Infraestrutura (Repositórios, E-mail, etc.)│
│  → implementações fabricadas                │
│  → instanciadas na composição               │
└─────────────────────────────────────────────┘
```

#### Três formas comuns de instanciação

1. **Controller / Caso de Uso** — monta tudo e delega
2. **Container de Injeção de Dependência (DI)** — registra implementações na inicialização
3. **Fábrica de aplicação** — monta o grafo de objetos para um caso de uso específico

#### Quem NÃO deve instanciar o serviço de domínio

| Camada | Por quê não |
|---|---|
| **Entidade de domínio** | Entidades não devem conhecer infraestrutura nem montar grafos de objetos |
| **Repositório** | Repositório persiste; não orquestra regra de negócio |
| **UI / API diretamente** | A UI não deveria conhecer serviços de domínio — passa pelo Controller |
| **Infraestrutura** | Infra implementa contratos; não dirige fluxo de negócio |

#### Fluxo completo — reserva de restaurante

```
1. UI dispara "Confirmar Reserva"
         │
2. ConfirmarReservaController (aplicação)
   ├── carrega Reserva via ReservaRepositorio (fabricação, via interface)
   ├── carrega Cliente via ClienteRepositorio
   ├── chama DescontoAniversarioService (domínio) se necessário
   │     └── service usa ClienteRepositorio para buscar dados
   ├── chama reserva.confirmar() (regra na entidade)
   ├── persiste via ReservaRepositorio
   └── chama ConfirmacaoReservaEmailEnviador (fabricação pura)
         │
3. Retorna resultado para UI
```

| Pergunta | Resposta |
|---|---|
| Serviço de domínio pode usar repositório? | Sim, via **interface** (contrato) |
| O repositório é fabricação pura? | A **implementação** sim; a **interface** é o contrato |
| Quem instancia o serviço de domínio? | **Camada de Aplicação** (Controller/Caso de Uso) ou **DI Container** |
| Sempre no Controller? | Na maioria dos designs simples, sim — mas o Controller é representante da camada de aplicação |
| Domínio se auto-instancia? | **Não** — recebe dependências de fora |

Isso conecta diretamente com a **próxima aula (Indirection)**: usar interfaces para desacoplar serviços de domínio das fabricações puras de infraestrutura.
