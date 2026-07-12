---
module_number: 5
lesson_in_module: 7
lesson_number: 5-7
lesson_name: Especificações
captured_date: 2026-07-11
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 7: Especificações (Specifications)

**Progresso:** 43/129 aulas · Módulo 5 em andamento  
**Objetivo:** implementar especificações para consultas e validação.

---

## 1. Introdução

Na aula anterior, você aprendeu que **Políticas** encapsulam **decisões de negócio** — elas respondem *"o que fazer?"*, *"qual estratégia aplicar?"* ou *"qual valor calcular?"*. Você também viu um preview: uma política pode **usar especificações internamente** para compor decisões complexas.

Hoje vamos aprofundar **Especificações**.

Uma **Especificação** encapsula uma **regra de negócio como predicado reutilizável** — ela responde uma pergunta mais simples e direta: *"isso satisfaz a condição?"*. A resposta é essencialmente **sim ou não** (verdadeiro ou falso), embora você possa enriquecer o resultado com motivos quando necessário.

No dia a dia, especialistas também falam em critérios de elegibilidade:

- "Só pode usar meia-entrada **se** for estudante ou idoso."
- "Um ingresso está **elegível para revenda** se o evento ainda não começou e o status for vendido."
- "Contas **inativas há mais de 90 dias** entram na campanha de reativação."

Esses critérios são candidatos naturais a especificações. Modelá-los explicitamente evita espalhar condicionais pelo código, permite **combinar regras** (E, OU, NÃO) e torna critérios de seleção e validação **visíveis, testáveis e reutilizáveis**.

**Onde isso será útil:**

- **Validação** — verificar se uma operação pode prosseguir antes de mutar um agregado
- **Seleção** — filtrar coleções de objetos de domínio em memória
- **Consultas** — expressar critérios de busca que repositórios traduzem para queries
- **Composição de políticas** — uma política pode consultar várias especificações para montar uma decisão

---

## 2. Teoria

### O que é uma Especificação?

Uma especificação é um **objeto de domínio sem identidade** que representa **uma condição de negócio**. Ela recebe um candidato (objeto de domínio ou valor) e responde se esse candidato **satisfaz** a condição.

| Característica | Significado |
|---|---|
| **Sem identidade** | Não importa *qual instância* — importa *qual critério* está sendo avaliado |
| **Foco em predicado** | Responde "isso satisfaz a condição?" |
| **Reutilizável** | O mesmo critério pode ser usado em validação, filtro e consulta |
| **Componível** | Especificações podem ser combinadas com E, OU e NÃO |
| **Linguagem ubíqua** | Nome reflete o termo do negócio: `ElegivelParaMeiaEntrada`, `ContaInativa` |

Assinatura conceitual típica:

```
Especificacao<T>
└── isSatisfiedBy(candidato: T) → boolean
    (ou → ResultadoValidacao com motivo)
```

### Especificação vs. outros objetos que você já conhece

```
┌─────────────────────────────────────────────────────────────────┐
│  POLÍTICA                                                       │
│  - Decide O QUE FAZER ou QUAL ESTRATÉGIA                        │
│  - Retorna: Reembolso, DecisaoCredito, TipoEstrategia           │
│  - Ex: PoliticaCancelamento.calcularReembolso()                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  ESPECIFICAÇÃO                                                  │
│  - Verifica SE UMA CONDIÇÃO É VERDADEIRA                        │
│  - Retorna: true/false (ou ResultadoValidacao)                  │
│  - Ex: ElegivelParaMeiaEntrada.isSatisfiedBy(comprador)         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  INVARIANTE (na raiz)                                           │
│  - Regra que SEMPRE deve valer dentro do agregado               │
│  - Protegida pela raiz em toda mutação                          │
│  - Ex: "pedido confirmado não pode ter itens vazios"            │
└─────────────────────────────────────────────────────────────────┘
```

A diferença prática:

| Pergunta | Objeto adequado |
|---|---|
| "Quanto reembolsar neste cancelamento?" | Política (`PoliticaCancelamento`) |
| "Este comprador pode usar meia-entrada?" | Especificação (`ElegivelParaMeiaEntrada`) |
| "Pedido confirmado deve ter ao menos 1 item?" | Invariante na raiz (`Pedido`) |
| "Quais contas estão inativas há 90+ dias?" | Especificação + repositório (`ContaInativa`) |

### Quando modelar uma Especificação?

**1. O critério tem nome no negócio**

Se especialistas dizem "elegível para X", "atende ao critério de Y", modele uma especificação.

**2. A mesma condição aparece em vários pontos**

Se `comprador.ehEstudante() || comprador.idade() >= 60` aparece na reserva, na compra e na portaria, extraia `ElegivelParaMeiaEntrada`.

**3. Você precisa combinar critérios**

```
ElegivelParaMeiaEntrada
  AND IngressoDisponivel
  AND DentroDoLimitePorComprador
```

Composição é o grande diferencial das especificações.

**4. O critério serve tanto para validação quanto para consulta**

`ContaInativa` pode validar uma conta individual **e** ser traduzida pelo repositório em `WHERE ultima_movimentacao < ...`.

**5. Uma política precisa de blocos de condição reutilizáveis**

```
PoliticaMeiaEntrada.podeUsarMeiaEntrada(comprador, tipo)
  → se tipo != MEIA: aprovado (não se aplica)
  → senão: retorna elegivelParaMeiaEntrada.isSatisfiedBy(comprador)
```

A política **decide**; a especificação **avalia o critério**.

### Anatomia de uma Especificação

```
ElegivelParaMeiaEntrada
└── isSatisfiedBy(comprador: Comprador) → boolean
      ├── avalia: comprador.estudante == true
      ├── avalia: comprador.idade >= 60
      └── retorna: true se qualquer condição válida
```

Elementos típicos:

- **Entrada:** o candidato a avaliar (`Comprador`, `Conta`, `Pedido`)
- **Saída:** boolean ou `ResultadoValidacao` (aprovado/negado + motivo)
- **Sem efeitos colaterais:** apenas avalia; não muta agregados
- **Stateless:** sem estado persistente entre chamadas

### Composição de Especificações

Especificações podem ser combinadas para formar critérios mais complexos:

```
// Composição conceitual
ElegivelParaMeiaEntrada
  .and(new IngressoDisponivel())
  .and(new DentroDoLimitePorComprador(evento))

// Avaliação
composta.isSatisfiedBy(contexto) → true/false
```

Operadores comuns:

| Operador | Significado | Exemplo |
|---|---|---|
| **AND** | Ambas devem ser verdadeiras | Elegível **E** ingresso disponível |
| **OR** | Pelo menos uma verdadeira | Estudante **OU** idoso |
| **NOT** | Inverte o resultado | **Não** possui multas pendentes |

Isso evita árvores de `if/else` aninhados e torna regras **legíveis como linguagem de negócio**.

### Especificação em memória vs. consulta no repositório

Especificações operam em **dois modos**:

**1. Avaliação em memória (isSatisfiedBy)**

```
contas.filter(c => contaInativa.isSatisfiedBy(c))
```

Útil para validar um objeto individual ou filtrar uma coleção pequena já carregada.

**2. Tradução para consulta (toQuery / asCriteria)**

```
repositorio.buscar(contaInativa)
  → repositório traduz a especificação para SQL/NoSQL
  → retorna apenas contas que satisfazem o critério
```

Útil quando você não quer carregar todos os objetos para filtrar em memória.

```
┌──────────────────┐     isSatisfiedBy      ┌──────────────────┐
│  Especificação   │ ─────────────────────► │  Objeto único    │
│                  │                        │  (validação)     │
└────────┬─────────┘                        └──────────────────┘
         │
         │ toQuery / asCriteria
         ▼
┌──────────────────┐
│  Repositório     │ ──► SELECT ... WHERE ...
└──────────────────┘
```

Na modelagem conceitual, basta saber que **a mesma regra de negócio** pode ser reutilizada nos dois contextos. A tradução para query é responsabilidade da infraestrutura — mas a **regra** permanece no domínio.

### Onde a Especificação vive no fluxo?

```
                    ┌──────────────────┐
                    │  Serviço de      │
                    │  Aplicação       │
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
     ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
     │  Repositório│  │   Raiz do   │  │   Política  │
     │  (consulta) │  │  Agregado   │  │  (decide)   │
     └──────▲──────┘  └──────▲──────┘  └──────▲──────┘
            │                │                │
            └────────────────┴────────────────┘
                      usa especificação
                      para filtrar/validar
```

Fluxos típicos:

1. **Raiz valida** antes de mutar: `if (!spec.isSatisfiedBy(this)) throw ...`
2. **Política compõe** critérios: consulta várias specs antes de decidir
3. **Repositório busca** por critério: `buscar(especificacao)`
4. **Serviço filtra** coleção em memória para uma operação pontual

---

## 3. Exemplos Simples

### Exemplo 1: Marketplace de ingressos — Elegibilidade para meia-entrada

Continuando o domínio da aula anterior:

```
ElegivelParaMeiaEntrada
└── isSatisfiedBy(comprador: Comprador) → boolean
      → retorna true se comprador.estudante OU comprador.idade >= 60
```

**Uso na raiz da Reserva:**

```
reserva.adicionarIngresso(ingresso, comprador)
  → se ingresso.tipo == MEIA:
       se !elegivelParaMeiaEntrada.isSatisfiedBy(comprador):
         lança ErroNegocio("Comprador não elegível para meia-entrada")
  → registra ingresso na reserva
```

**Uso composto — reserva completa válida:**

```
ReservaValidaParaConfirmar
└── isSatisfiedBy(reserva) → boolean
      = TodosIngressosDisponiveis
        .and(NaoExpirada)
        .and(DentroDoLimitePorComprador)
```

### Exemplo 2: Biblioteca — Exemplar elegível para empréstimo

Domínio que você já conhece:

```
ExemplarDisponivelParaEmprestimo
└── isSatisfiedBy(exemplar: Exemplar) → boolean
      → status == DISPONIVEL
      → não está reservado para outro usuário

UsuarioSemMultasPendentes
└── isSatisfiedBy(usuario: Usuario) → boolean
      → usuario.multasPendentes.isEmpty()
```

**Uso na política de empréstimo (da aula anterior):**

```
PoliticaEmprestimo.podeEmprestar(usuario, exemplar)
  → se !usuarioSemMultas.isSatisfiedBy(usuario):
       return ResultadoAprovacao.negado("Multas pendentes")
  → se !exemplarDisponivel.isSatisfiedBy(exemplar):
       return ResultadoAprovacao.negado("Exemplar indisponível")
  → return ResultadoAprovacao.aprovado()
```

A **política decide** o resultado final. As **especificações avaliam** cada critério isoladamente.

### Exemplo 3: Banco — Contas inativas para campanha

```
ContaInativa
└── isSatisfiedBy(conta: Conta) → boolean
      → conta.ultimaMovimentacao < (hoje - 90 dias)
      → conta.status == ATIVA  (ainda não foi encerrada)
```

**Uso no repositório:**

```
campanhaReativacao.executar()
  → contas = repositorioContas.buscar(new ContaInativa())
  → para cada conta: enviar oferta (via serviço de aplicação)
```

**Uso isolado:**

```
if (contaInativa.isSatisfiedBy(conta)) {
  // incluir na campanha
}
```

A **mesma regra de negócio**, dois contextos de uso.

---

## 4. Casos de Borda

### E se a condição é trivial demais?

`valor > 0` provavelmente é invariante local da raiz, não especificação. Especificações fazem sentido quando o critério tem **significado de negócio nomeável** e **reutilização ou composição** justificam a extração.

### Especificação vs. invariante — qual a fronteira?

| | Invariante | Especificação |
|---|---|---|
| **Quando falha** | Operação é **rejeitada** — agregado inválido | Pode ser usada para **filtrar** ou **decidir** |
| **Escopo** | Sempre verdadeira **dentro** do agregado | Critério **contextual** — pode ou não se aplicar |
| **Exemplo** | "Pedido confirmado tem ≥ 1 item" | "Pedido elegível para frete grátis" |

Um pedido pode existir válido **sem** ser elegível para frete grátis. Isso é especificação, não invariante.

### Especificação que muta estado?

**Evite.** Assim como políticas, especificações **avaliam** — não alteram agregados. Se a avaliação dispara efeitos colaterais, algo está errado na separação de responsabilidades.

### Composição excessiva

```
A.and(B).and(C).and(D).and(E).and(F)...
```

Composição profunda demais pode tornar regras opacas. Quando um conjunto de critérios forma uma **regra de negócio nomeável**, considere uma especificação composta com nome explícito (`ReservaValidaParaConfirmar`) em vez de expor a cadeia inteira.

### Especificação acoplada à infraestrutura

```
❌ ContaInativa {
     isSatisfiedBy(conta) {
       return db.query("SELECT ...")  // infra no domínio!
     }
   }
```

A regra pertence ao domínio. A **tradução para query** pertence ao repositório/infraestrutura.

### Mesmo critério, contextos diferentes

"Cliente ativo" no contexto de **Vendas** (comprou nos últimos 12 meses) pode diferir de **Suporte** (tem ticket aberto). Cada especificação pertence ao seu **contexto delimitado**.

---

## 5. Erros Comuns

### 1. Confundir especificação com política

```
❌ PoliticaMeiaEntrada.isSatisfiedBy(comprador) → boolean
   // se só retorna true/false sem decidir estratégia, é especificação

✅ ElegivelParaMeiaEntrada.isSatisfiedBy(comprador) → boolean
✅ PoliticaMeiaEntrada.podeUsarMeiaEntrada(comprador, tipo) → ResultadoAprovacao
   // política usa a especificação internamente
```

### 2. Nome genérico

```
❌ Validator, Checker, RuleHelper, BusinessSpec
✅ ElegivelParaMeiaEntrada, ContaInativa, PedidoElegivelParaDesconto
```

### 3. Duplicar a mesma condição em vários lugares

```
❌ if (comprador.estudante || comprador.idade >= 60) // na reserva
❌ if (comprador.estudante || comprador.idade >= 60) // na compra
❌ if (comprador.estudante || comprador.idade >= 60) // na portaria

✅ elegivelParaMeiaEntrada.isSatisfiedBy(comprador) // um lugar só
```

### 4. Especificação na camada de aplicação

```
❌ ConfirmarCompraUseCase {
     if (comprador.getIdade() >= 60 || comprador.isEstudante()) { ... }
   }

✅ reserva.adicionarIngresso(...) // raiz usa ElegivelParaMeiaEntrada
```

Critérios de negócio pertencem ao **domínio**.

### 5. Retornar boolean quando um motivo ajuda

Para validações que rejeitam operações, considere `ResultadoValidacao`:

```
❌ isSatisfiedBy(comprador) → false  // por quê?

✅ avaliar(comprador) → ResultadoValidacao
     → negado("Comprador não é estudante nem idoso")
```

Boolean é suficiente para filtros. Motivo é valioso para feedback ao usuário.

### 6. Especificação "Deus" com dezenas de critérios

```
❌ EspecificacaoGeral { validaComprador(), validaIngresso(), validaEvento(), ... }

✅ ElegivelParaMeiaEntrada, IngressoDisponivel, DentroDoLimitePorComprador
   → compostas quando necessário
```

Uma especificação por **critério de negócio** distinto.

---

## 6. Boas Práticas

1. **Nomeie pelo critério de negócio** — `ContaInativa`, `PedidoElegivelParaFreteGratis`, `ExemplarDisponivelParaEmprestimo`.

2. **Uma responsabilidade por especificação** — cada spec avalia **um critério** claro; componha para regras complexas.

3. **Mantenha stateless** — receba candidato, avalie, retorne. Sem campos mutáveis.

4. **Use composição (AND, OR, NOT)** — evite duplicar lógica combinada.

5. **Separe avaliação de decisão** — especificação verifica condição; política decide o que fazer com o resultado.

6. **Teste isoladamente** — especificações são ideais para testes unitários: candidato de entrada, boolean de saída, sem infraestrutura.

7. **Considere retorno enriquecido** — quando a rejeição precisa explicar o motivo, use `ResultadoValidacao` em vez de boolean puro.

8. **Reutilize entre validação e consulta** — projete specs pensando que o repositório pode traduzi-las para queries.

9. **Use o teste do especialista** — você consegue explicar o critério ao negócio sem mencionar código? Se sim, o nome provavelmente está correto.

---

## 7. Resumo da Aula

- **Especificação** encapsula uma **regra de negócio como predicado reutilizável** — responde "isso satisfaz a condição?".
- Diferente da **política** (que decide o que fazer ou qual estratégia aplicar), a especificação **avalia** e retorna verdadeiro/falso.
- Diferente do **invariante** (sempre verdadeiro dentro do agregado), a especificação é **contextual** — um objeto pode ser válido sem satisfazer um critério específico.
- Especificações são **componíveis** (E, OU, NÃO), **stateless** e nomeadas com **linguagem ubíqua**.
- Podem ser usadas em **validação** (raiz, política), **seleção** (filtro em memória) e **consultas** (repositório traduz para query).
- Conexão com a aula anterior: política **decide**; especificação **avalia critérios** que a política (ou a raiz) utiliza.

---

## 8. Exercício

Considere o domínio de um **sistema de assinaturas de streaming**:

- **Assinatura**: vinculada a um usuário, tem plano (Básico, Premium, Família), status (ativa, suspensa, cancelada), data de início, data de renovação
- **Usuário**: cadastro com idade, país de residência, histórico de pagamentos
- **Plano**: define preço, quantidade de telas simultâneas, permite download offline (sim/não)
- **Pagamento**: registro de cobrança com status (pago, pendente, falhou)
- **Conteúdo**: filme ou série com classificação etária (L, 10, 12, 14, 16, 18) e flag `exclusivoPremium`

**Regras mencionadas pelo especialista:**

1. "Só usuários com **assinatura ativa** podem acessar conteúdo."
2. "Conteúdo **exclusivo Premium** só pode ser acessado por assinantes do plano Premium ou Família."
3. "Usuários **menores de 18 anos** não podem acessar conteúdo classificado 18."
4. "Assinaturas com **pagamento pendente há mais de 7 dias** devem ser **suspensas**."

**Tarefa:**

1. Identifique **três especificações** que devem ser modeladas como objetos `*Spec` ou com nome de critério de negócio (não como `if` soltos). Justifique usando os critérios da aula.

2. Para cada especificação, descreva a **assinatura conceitual** (nome, tipo do candidato, tipo de retorno) — sem código de produção.

3. Mostre **uma composição** usando AND/OR que combine pelo menos duas especificações para validar se um usuário pode acessar um conteúdo exclusivo Premium.

4. Indique **quem usaria cada especificação** (raiz, política, repositório ou serviço de domínio) e **em qual momento** do fluxo.

5. Escolha **uma das quatro regras** que **não** deveria ser apenas uma especificação, explicando qual objeto de domínio a absorveria e por quê.

---

## 9. Resposta do Exercício

### 1. Três especificações a modelar

#### `AssinaturaAtiva`

**Justificativa:**
- O negócio nomeia explicitamente o critério "assinatura ativa"
- A condição é reutilizável: acesso a conteúdo, download offline, troca de plano
- É um predicado puro (status == ativa) — não decide o que fazer, apenas avalia
- Aparece como pré-condição em vários fluxos

#### `PlanoPermiteConteudoPremium`

**Justificativa:**
- Critério de elegibilidade claro: Premium ou Família para conteúdo exclusivo
- Reutilizável na validação de acesso e em relatórios de conversão
- Pode ser composta com outras specs (assinatura ativa, classificação etária)
- O negócio fala em "só Premium/Família" — linguagem ubíqua direta

#### `UsuarioElegivelParaClassificacao`

**Justificativa:**
- Avalia se a idade do usuário permite acessar a classificação etária do conteúdo
- Reutilizável para qualquer conteúdo (não só Premium)
- Critério de negócio nomeável e testável isoladamente
- Componível com specs de assinatura e plano

**Observação sobre a regra 4:** `PagamentoPendenteHaMaisDe7Dias` também seria candidata válida como especificação — mas a **suspensão** em si é uma operação/decisão, não apenas um predicado (ver item 5).

### 2. Assinaturas conceituais

#### `AssinaturaAtiva`

```
AssinaturaAtiva
└── isSatisfiedBy(assinatura: Assinatura) → boolean
      → retorna true se assinatura.status == ATIVA
```

#### `PlanoPermiteConteudoPremium`

```
PlanoPermiteConteudoPremium
└── isSatisfiedBy(assinatura: Assinatura) → boolean
      → retorna true se assinatura.plano == PREMIUM OU assinatura.plano == FAMILIA
```

#### `UsuarioElegivelParaClassificacao`

```
UsuarioElegivelParaClassificacao
└── isSatisfiedBy(
      usuario: Usuario,
      classificacaoConteudo: ClassificacaoEtaria
    ) → boolean
      → retorna true se usuario.idade >= limiteMinimo(classificacaoConteudo)
      → ex: conteúdo 18 exige idade >= 18
```

### 3. Composição para acesso a conteúdo exclusivo Premium

Para validar se um usuário pode acessar conteúdo **exclusivo Premium**, a composição seria:

```
AcessoPermitidoAConteudoPremium
└── isSatisfiedBy(contexto: ContextoAcesso) → boolean

Onde ContextoAcesso contém: usuario, assinatura, conteudo

Composição:
  AssinaturaAtiva
    .and(PlanoPermiteConteudoPremium)
    .and(UsuarioElegivelParaClassificacao aplicada ao conteúdo)
    .and(ConteudoExclusivoPremium)  // conteudo.exclusivoPremium == true
```

**Avaliação conceitual:**

```
acessoPermitido.isSatisfiedBy(contexto)
  → assinaturaAtiva.isSatisfiedBy(contexto.assinatura)           // AND
  → planoPermitePremium.isSatisfiedBy(contexto.assinatura)     // AND
  → elegivelClassificacao.isSatisfiedBy(
       contexto.usuario,
       contexto.conteudo.classificacao
     )                                                             // AND
  → contexto.conteudo.exclusivoPremium == true
```

Se qualquer critério falhar, o acesso é negado. A **política de acesso** (se existir) usaria essa composição e retornaria `ResultadoAprovacao` com motivo específico.

### 4. Quem usa e em qual momento

| Especificação | Quem usa | Momento do fluxo |
|---|---|---|
| **`AssinaturaAtiva`** | Raiz do agregado `Assinatura` ou serviço de domínio de acesso | Antes de permitir qualquer operação que exija assinatura válida (streaming, download) |
| **`PlanoPermiteConteudoPremium`** | Política ou serviço de domínio de acesso (`AcessoConteudoService`) | No momento em que o usuário tenta reproduzir conteúdo marcado como exclusivo Premium |
| **`UsuarioElegivelParaClassificacao`** | Raiz ou serviço de domínio de acesso | No momento da tentativa de acesso a qualquer conteúdo — valida restrição etária |
| **`PagamentoPendenteHaMaisDe7Dias`** *(bonus)* | Repositório + job/processador de suspensão | Consulta periódica: "quais assinaturas devem ser candidatas à suspensão?" |

**Fluxo conceitual — acesso a conteúdo:**

```
acessoConteudoService.permitirAcesso(usuario, assinatura, conteudo)
  → se !assinaturaAtiva.isSatisfiedBy(assinatura):
       lança ErroNegocio("Assinatura inativa")
  → se conteudo.exclusivoPremium:
       se !planoPermitePremium.isSatisfiedBy(assinatura):
         lança ErroNegocio("Plano não inclui conteúdo Premium")
  → se !elegivelClassificacao.isSatisfiedBy(usuario, conteudo.classificacao):
       lança ErroNegocio("Classificação etária não permitida")
  → retorna acesso liberado
```

### 5. Regra que NÃO deveria ser apenas Especificação

**Regra 4:** *"Assinaturas com pagamento pendente há mais de 7 dias devem ser **suspensas**."*

**Por quê não é só especificação:**

- A parte **"pagamento pendente há mais de 7 dias"** *é* uma especificação (`PagamentoPendenteHaMaisDe7Dias`)
- Mas **"devem ser suspensas"** é uma **decisão + mutação de estado** — não é predicado

**Divisão correta:**

| Parte | Objeto |
|---|---|
| "Pagamento pendente há mais de 7 dias" | Especificação `PagamentoPendenteHaMaisDe7Dias` |
| "Suspender a assinatura" | Método na **raiz do agregado Assinatura**: `assinatura.suspender(motivo)` |

**Fluxo:**

```
jobSuspensao.executar()
  → candidatas = repositorio.buscar(new PagamentoPendenteHaMaisDe7Dias())
  → para cada assinatura:
       assinatura.suspender("Pagamento pendente há mais de 7 dias")
```

O **repositório** usa a especificação para **encontrar** candidatas. A **raiz** executa a **transição de estado** (ativa → suspensa), protegendo invariantes (ex.: assinatura já cancelada não pode ser suspensa).

A especificação **identifica quem** atende ao critério. A raiz **aplica a consequência** no domínio.

---

## 10. Esclarecimento adicional — Especificação e repositório: quem usa quem?

**Pergunta:** A especificação que usa um repositório ou o repositório que usa a especificação? E em que momento? Dentro do agregado ou no controller?

### Resposta curta

A relação correta é: **o repositório usa a especificação** — não o contrário.

A especificação **não conhece** repositório, banco, SQL nem HTTP. Ela só sabe avaliar um critério de negócio sobre um objeto (`isSatisfiedBy`). Quem precisa buscar dados é o **repositório**, que recebe a especificação e a **traduz** para uma consulta.

```
┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
│  Especificação  │         │   Repositório   │         │   Infra (DB)    │
│  (domínio)      │ ◄────── │   (porta)       │ ──────► │   SQL/NoSQL     │
│  regra pura     │  usa    │   buscar(spec)  │ traduz  │                 │
└─────────────────┘         └─────────────────┘         └─────────────────┘
```

### Dois momentos distintos

#### Momento 1 — Validação (objeto já em memória)

Você **já tem** o objeto e quer saber se ele satisfaz o critério.

```
assinaturaAtiva.isSatisfiedBy(assinatura) → true/false
```

**Quem chama:** raiz do agregado, política ou serviço de domínio.

**Exemplo:**

```
acessoConteudoService.permitirAcesso(usuario, assinatura, conteudo)
  → se !assinaturaAtiva.isSatisfiedBy(assinatura):
       rejeita acesso
```

Aqui **não há repositório**. A especificação avalia o que já foi carregado.

#### Momento 2 — Consulta (ainda não tem os objetos)

Você **não sabe quais** objetos atendem ao critério e precisa encontrá-los.

```
repositorioAssinaturas.buscar(new PagamentoPendenteHaMaisDe7Dias())
  → retorna lista de Assinatura candidatas à suspensão
```

**Quem chama:** serviço de domínio, serviço de aplicação ou job agendado.

**Fluxo:**

```
jobSuspensao.executar()
  → candidatas = repositorio.buscar(pagamentoPendenteHaMaisDe7Dias)
  → para cada assinatura:
       assinatura.suspender("Pagamento pendente há mais de 7 dias")
```

A especificação define **o critério**. O repositório **encontra** quem atende. A raiz **muta** o estado.

### Onde fica cada peça? (não é no Controller)

| Camada | Papel | Usa especificação? |
|---|---|---|
| **Controller / Caso de uso (aplicação)** | Orquestra: carrega, chama domínio, persiste | Indiretamente — delega ao domínio |
| **Serviço de domínio** | Coordena regras entre agregados | Sim — validação e decisão |
| **Raiz do agregado** | Protege invariantes, muta estado | Sim — validação antes de mutar |
| **Repositório (porta no domínio)** | Busca/persiste agregados | Sim — recebe spec na busca |
| **Repositório (implementação/infra)** | Traduz spec → query | Traduz, não cria a regra |

O controller/caso de uso **orquestra** (carrega dados, chama serviço, retorna resposta). A **regra** fica no domínio.

### Especificação dentro do agregado?

#### Validação local → pode ser usada **pela raiz** (fora ou dentro do agregado)

A raiz **chama** a especificação; a spec **não mora dentro** do agregado como atributo persistente.

```
assinatura.renovar()
  → se !assinaturaAtiva.isSatisfiedBy(this):
       lança ErroNegocio("Assinatura não está ativa")
  → aplica renovação
```

A spec é um **objeto de domínio auxiliar**, stateless, injetado ou instanciado no momento — como uma política.

#### Consulta → **fora** do agregado, no repositório

Agregados **não buscam a si mesmos**. Buscar "todas as assinaturas com pagamento pendente há 7+ dias" é responsabilidade do **repositório**, não da raiz.

```
❌ Assinatura.buscarInativas(repositorio)  // agregado não faz query

✅ repositorioAssinaturas.buscar(pagamentoPendenteHaMaisDe7Dias)
```

### Resumo visual do fluxo completo

**Cenário: job que suspende assinaturas inadimplentes**

```
┌──────────────────┐
│ Job / Use Case   │  ← orquestra (aplicação)
│ (aplicação)      │
└────────┬─────────┘
         │ 1. buscar(spec)
         ▼
┌──────────────────┐
│ Repositório      │  ← traduz spec → query (infra)
│ Assinaturas      │
└────────┬─────────┘
         │ 2. retorna [Assinatura, Assinatura, ...]
         ▼
┌──────────────────┐
│ Raiz Assinatura  │  ← muta estado (domínio)
│ .suspender()     │
└──────────────────┘
         │ 3. persiste
         ▼
┌──────────────────┐
│ Repositório      │
│ .salvar()        │
└──────────────────┘
```

### Regra prática

| Situação | Quem usa a spec | Onde |
|---|---|---|
| "Este objeto atende ao critério?" | Raiz, política ou serviço de domínio | Domínio |
| "Quais objetos atendem ao critério?" | Repositório | Porta no domínio, tradução na infra |
| "Orquestrar o fluxo inteiro" | Caso de uso / controller | Aplicação — **sem** regra de negócio |

**Heurística:** se a operação **decide ou valida** → domínio (raiz, serviço, política + spec). Se **busca ou persiste** → repositório (com spec como critério). Se **coordena chamadas** → aplicação (controller/use case), fino e sem `if` de negócio.

---

## 11. Esclarecimento adicional — Tradução da especificação no repositório (pseudo-código)

**Pergunta:** Como seria a tradução dentro do repositório?

### Ideia central

Separar **dois papéis**:

1. **Domínio** — define a regra (`isSatisfiedBy`) e a **porta** do repositório
2. **Infraestrutura** — traduz a especificação para SQL/NoSQL quando precisa **buscar** objetos

### 1. No domínio — a especificação (regra pura)

```pseudo
// Domínio — sem SQL, sem banco

interface Especificacao<T> {
  isSatisfiedBy(candidato: T): boolean
}

class PagamentoPendenteHaMaisDe7Dias implements Especificacao<Assinatura> {

  isSatisfiedBy(assinatura: Assinatura): boolean {
    pagamento = assinatura.ultimoPagamento()

    se pagamento == null:
      return false

    se pagamento.status != PENDENTE:
      return false

    return pagamento.dataCriacao < (hoje - 7 dias)
  }
}
```

Essa regra serve para **validar um objeto em memória** — por exemplo, num teste unitário.

### 2. No domínio — a porta do repositório

```pseudo
// Domínio — interface (porta)

interface RepositorioAssinaturas {
  buscarPorId(id: AssinaturaId): Assinatura
  salvar(assinatura: Assinatura): void
  buscar(especificacao: Especificacao<Assinatura>): Lista<Assinatura>
}
```

O domínio **não sabe** como a busca será feita. Só declara que é possível buscar por especificação.

### 3. Na infraestrutura — tradução para query

#### Abordagem A — Spec com método de tradução (comum na prática)

```pseudo
// Domínio — spec que também expõe critério traduzível

interface EspecificacaoTraduzivel<T> extends Especificacao<T> {
  toCriteria(): Criteria   // objeto neutro, sem SQL
}

class PagamentoPendenteHaMaisDe7Dias
  implements EspecificacaoTraduzivel<Assinatura> {

  isSatisfiedBy(assinatura: Assinatura): boolean {
    // ... mesma regra de negócio de antes
  }

  toCriteria(): Criteria {
    return Criteria.and(
      Criteria.eq("ultimoPagamento.status", PENDENTE),
      Criteria.lt("ultimoPagamento.dataCriacao", hoje - 7 dias)
    )
  }
}
```

```pseudo
// Infraestrutura — implementação do repositório

class RepositorioAssinaturasSql implements RepositorioAssinaturas {

  buscar(especificacao: Especificacao<Assinatura>): Lista<Assinatura> {

    se especificacao é EspecificacaoTraduzivel:
      criteria = especificacao.toCriteria()
      sql = tradutorCriteriaParaSql(criteria)
      linhas = banco.executar(sql)
      return linhas.map(mapearParaAssinatura)

    senão:
      // fallback: carrega tudo e filtra em memória (evitar em produção!)
      todas = banco.executar("SELECT * FROM assinaturas")
      return todas
        .map(mapearParaAssinatura)
        .filter(a => especificacao.isSatisfiedBy(a))
  }
}
```

**Tradução concreta:**

```pseudo
tradutorCriteriaParaSql(criteria):
  return """
    SELECT a.*
    FROM assinaturas a
    INNER JOIN pagamentos p ON p.assinatura_id = a.id
    WHERE p.status = 'PENDENTE'
      AND p.data_criacao < :limite   -- limite = hoje - 7 dias
  """
```

#### Abordagem B — Repositório reconhece a spec concreta (mais simples)

```pseudo
// Infraestrutura

class RepositorioAssinaturasSql implements RepositorioAssinaturas {

  buscar(especificacao: Especificacao<Assinatura>): Lista<Assinatura> {

    se especificacao é PagamentoPendenteHaMaisDe7Dias:
      return buscarPagamentoPendenteHaMaisDe7Dias()

    se especificacao é AssinaturaAtiva:
      return buscarAssinaturasAtivas()

    senão:
      throw Erro("Spec não suportada para tradução")
  }

  buscarPagamentoPendenteHaMaisDe7Dias(): Lista<Assinatura> {
    limite = hoje - 7 dias

    linhas = banco.executar("""
      SELECT a.*
      FROM assinaturas a
      INNER JOIN pagamentos p ON p.assinatura_id = a.id
      WHERE p.status = 'PENDENTE'
        AND p.data_criacao < :limite
    """, { limite })

    return linhas.map(mapearParaAssinatura)
  }

  buscarAssinaturasAtivas(): Lista<Assinatura> {
    linhas = banco.executar("""
      SELECT * FROM assinaturas
      WHERE status = 'ATIVA'
    """)
    return linhas.map(mapearParaAssinatura)
  }
}
```

A **regra de negócio** continua definida na spec (`isSatisfiedBy`). O repositório duplica a lógica **apenas na forma de query** — por isso testes unitários da spec são importantes.

### 4. Composição de specs — tradução combinada

```pseudo
class EspecificacaoCompostaAnd<T> implements EspecificacaoTraduzivel<T> {
  esquerda: EspecificacaoTraduzivel<T>
  direita: EspecificacaoTraduzivel<T>

  isSatisfiedBy(candidato: T): boolean {
    return esquerda.isSatisfiedBy(candidato)
        && direita.isSatisfiedBy(candidato)
  }

  toCriteria(): Criteria {
    return Criteria.and(
      esquerda.toCriteria(),
      direita.toCriteria()
    )
  }
}
```

**Uso:**

```pseudo
spec = AssinaturaAtiva
  .and(new PagamentoPendenteHaMaisDe7Dias())

candidatas = repositorio.buscar(spec)
```

**SQL gerado (conceitual):**

```sql
SELECT a.*
FROM assinaturas a
INNER JOIN pagamentos p ON p.assinatura_id = a.id
WHERE a.status = 'ATIVA'
  AND p.status = 'PENDENTE'
  AND p.data_criacao < :limite
```

### 5. Fluxo completo — job de suspensão

```pseudo
// Aplicação — orquestra, sem regra de negócio

class JobSuspensaoAssinaturas {

  executar() {
    spec = new PagamentoPendenteHaMaisDe7Dias()

    candidatas = repositorioAssinaturas.buscar(spec)
    //            ↑ repositório traduz spec → SQL

    para cada assinatura em candidatas:
      assinatura.suspender("Pagamento pendente há mais de 7 dias")
      //↑ raiz muta estado (domínio)

      repositorioAssinaturas.salvar(assinatura)
  }
}
```

### O que fica onde

```
┌─────────────────────────────────────────────────────────────┐
│  DOMÍNIO                                                    │
│  PagamentoPendenteHaMaisDe7Dias                             │
│    • isSatisfiedBy()  → regra de negócio                    │
│    • toCriteria()     → critério neutro (opcional)          │
│  RepositorioAssinaturas (interface)                         │
│  Assinatura.suspender()                                     │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  INFRAESTRUTURA                                             │
│  RepositorioAssinaturasSql                                  │
│    • buscar(spec) → traduz toCriteria() ou reconhece spec   │
│    • executa SQL no banco                                   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│  APLICAÇÃO                                                  │
│  JobSuspensaoAssinaturas                                    │
│    • chama repositorio.buscar(spec)                         │
│    • chama assinatura.suspender()                           │
│    • chama repositorio.salvar()                             │
└─────────────────────────────────────────────────────────────┘
```

### Pontos importantes

1. **A spec não chama o repositório** — a seta vai do repositório para a spec.
2. **`isSatisfiedBy` e a query devem expressar a mesma regra** — testes da spec garantem isso.
3. **Nem toda spec precisa ser traduzível** — specs complexas podem ser usadas só em memória, após carregar o objeto.
4. **Controller/job não traduz** — só orquestra; tradução é responsabilidade da implementação do repositório na infraestrutura.
