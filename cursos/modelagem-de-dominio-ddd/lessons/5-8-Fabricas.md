---
module_number: 5
lesson_in_module: 8
lesson_number: 5-8
lesson_name: Fábricas
captured_date: 2026-07-12
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 8: Fábricas (Factories)

**Progresso:** 44/129 aulas · Módulo 5 em andamento  
**Objetivo:** projetar fábricas para criação de agregados.

---

## 1. Introdução

Na aula anterior, você aprendeu **Especificações** — objetos que encapsulam critérios de negócio como predicados reutilizáveis (*"isso satisfaz a condição?"*). Você viu que especificações podem validar objetos em memória, compor regras com E/OU/NÃO e ser traduzidas por repositórios em consultas.

Hoje vamos falar de **Fábricas** (*Factories*).

Até aqui, quando um agregado nasce, você provavelmente imagina algo simples: chamar um construtor ou um método estático na raiz. Mas em muitos domínios reais, **criar** um agregado válido é uma operação complexa:

- vários objetos de valor precisam ser montados
- regras de negócio precisam ser verificadas **antes** do objeto existir
- variantes diferentes exigem caminhos distintos de construção
- dependências externas (políticas, catálogos) influenciam a criação

Uma **Fábrica de Domínio** encapsula essa lógica de criação. Ela garante que, quando um agregado **sai da fábrica**, já nasce **válido** — com invariantes respeitadas e estrutura correta.

**Onde isso será útil:**

- **Criação de agregados complexos** — pedidos, reservas, assinaturas, contratos
- **Proteção de invariantes desde o nascimento** — o objeto não existe em estado inválido nem por um instante
- **Separação de responsabilidades** — a raiz cuida do ciclo de vida; a fábrica cuida da montagem inicial
- **Testabilidade** — você testa a criação isoladamente, sem passar por repositórios ou casos de uso

> **Conexão com o Módulo 4:** você já viu o padrão **Creator** (GRASP), que responde *"quem deve criar?"*. A **Fábrica de Domínio** (DDD) responde *"como encapsular a criação complexa para que o agregado nasça válido?"*. São complementares, não concorrentes.

---

## 2. Teoria

### O que é uma Fábrica de Domínio?

Uma fábrica é um **objeto de domínio responsável por criar outros objetos de domínio** — tipicamente agregados ou entidades — quando a construção é **não trivial**.

| Característica | Significado |
|---|---|
| **Encapsula criação** | Esconde os detalhes de montagem |
| **Garante validade** | O objeto retornado já satisfaz invariantes iniciais |
| **Sem identidade própria** | A fábrica não é uma entidade de negócio — é um mecanismo |
| **Foco no nascimento** | Atua no momento da criação, não no ciclo de vida posterior |

Assinatura conceitual típica:

```
FabricaDeReservas
└── criar(dados: DadosNovaReserva) → Reserva
      ├── valida pré-condições
      ├── monta objetos de valor
      ├── instancia a raiz com estado inicial correto
      └── retorna agregado pronto para uso
```

### Fábrica vs. construtor vs. método estático na raiz

| Abordagem | Quando usar |
|---|---|
| **Construtor simples** | Poucos parâmetros, sem regras complexas |
| **Método estático/factory method na raiz** | Criação moderada, a raiz conhece suas variantes |
| **Fábrica dedicada** | Montagem complexa, múltiplas dependências, variantes elaboradas |

**Heurística:** se o construtor precisaria de 8 parâmetros, validações cruzadas e montagem de VOs internos — extraia uma fábrica.

### Fábrica vs. outros objetos que você já conhece

```
┌─────────────────────────────────────────────────────────────────┐
│  FÁBRICA (Factory)                                              │
│  - CRIA objetos novos                                           │
│  - Retorna: agregado/entidade recém-nascido                     │
│  - Ex: FabricaDeReservas.criar(...) → Reserva                   │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  REPOSITÓRIO (Repository)                                       │
│  - RECUPERA objetos existentes                                  │
│  - Retorna: agregado já persistido                              │
│  - Ex: repositorioReservas.buscarPorId(id) → Reserva            │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  ESPECIFICAÇÃO (Specification)                                  │
│  - AVALIA se condição é verdadeira                              │
│  - Retorna: true/false                                          │
│  - Ex: ElegivelParaMeiaEntrada.isSatisfiedBy(comprador)         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  RAIZ DO AGREGADO (Aggregate Root)                               │
│  - PROTEGE invariantes durante o ciclo de vida                  │
│  - Muta estado após o nascimento                                │
│  - Ex: reserva.adicionarIngresso(...), reserva.confirmar()      │
└─────────────────────────────────────────────────────────────────┘
```

**Regra prática:**

- **Fábrica** → "preciso **criar** um agregado novo e válido"
- **Repositório** → "preciso **encontrar** um agregado que já existe"
- **Especificação** → "preciso **verificar** se algo atende a um critério"
- **Raiz** → "preciso **mudar** o estado de um agregado existente"

### Quando modelar uma Fábrica?

**1. A criação violaria encapsulamento se feita de fora**

Se o código externo precisaria conhecer a estrutura interna do agregado para montá-lo, use uma fábrica.

**2. Existem regras de criação distintas das regras de mutação**

"Como nasce uma Reserva?" ≠ "Como uma Reserva adiciona ingresso depois de criada?"

**3. A criação depende de serviços ou políticas de domínio**

Ex.: calcular preço inicial via política, consultar catálogo de planos, verificar disponibilidade.

**4. Há variantes de criação**

Reserva comum vs. reserva corporativa vs. reserva com cortesia — cada uma com regras diferentes.

**5. Pré-condições precisam ser verificadas antes do objeto existir**

Se o objeto não pode nem existir em estado inválido, a fábrica rejeita a criação antes de instanciar.

### Anatomia de uma Fábrica

```
FabricaDeReservas
├── dependências (injetadas ou recebidas)
│     ├── PoliticaLimitePorComprador
│     ├── CatalogoEventos
│     └── GeradorDeIds
│
└── criar(comando: CriarReserva) → Reserva
      ├── 1. valida pré-condições (especificações, catálogo)
      ├── 2. monta objetos de valor (EventoId, CompradorId, etc.)
      ├── 3. aplica políticas de criação (limites, preços iniciais)
      ├── 4. instancia Reserva com estado inicial RASCUNHO
      └── 5. retorna agregado válido
```

Elementos típicos:

- **Entrada:** comando ou DTO de domínio com dados necessários para criação
- **Saída:** agregado recém-criado, já válido
- **Validação:** pré-condições, especificações, consultas a catálogos
- **Sem persistência:** a fábrica **cria**; quem **persiste** é o repositório (chamado pelo caso de uso)

### Onde a Fábrica vive no fluxo?

```
┌──────────────────┐
│  Caso de Uso     │  ← orquestra (aplicação)
│  (aplicação)     │
└────────┬─────────┘
         │ 1. criar(comando)
         ▼
┌──────────────────┐
│  Fábrica         │  ← monta agregado (domínio)
│  (domínio)       │
└────────┬─────────┘
         │ 2. retorna Reserva válida
         ▼
┌──────────────────┐
│  Repositório     │  ← persiste (porta no domínio)
│  .salvar()       │
└──────────────────┘
```

Fluxo típico:

1. Caso de uso recebe requisição
2. Caso de uso chama **fábrica** para criar o agregado
3. Caso de uso chama **repositório** para persistir
4. Agregado passa a ser gerenciado pela **raiz** para mutações futuras

### Fábrica pode usar Especificações e Políticas

A fábrica **não substitui** especificações ou políticas — ela **as utiliza** durante a criação:

```
FabricaDeReservas.criar(comando)
  → evento = catalogoEventos.obter(comando.eventoId)
  → se !eventoDisponivel.isSatisfiedBy(evento):
       lança ErroNegocio("Evento indisponível para reserva")
  → se !dentroDoLimite.isSatisfiedBy(comprador, evento):
       lança ErroNegocio("Limite de ingressos excedido")
  → return new Reserva(id, evento, comprador, status=RASCUNHO)
```

A **especificação avalia**; a **fábrica decide se cria ou rejeita**; a **raiz gerencia** o restante do ciclo de vida.

---

## 3. Exemplos Simples

### Exemplo 1: Marketplace de ingressos — FabricaDeReservas

```
FabricaDeReservas
├── catalogoEventos: CatalogoEventos
├── politicaLimite: PoliticaLimitePorComprador
└── geradorIds: GeradorDeIds

criar(comando: CriarReserva) → Reserva
  → evento = catalogoEventos.obter(comando.eventoId)
  → se evento == null: lança ErroNegocio("Evento não encontrado")
  → se !eventoDisponivel.isSatisfiedBy(evento):
       lança ErroNegocio("Evento esgotado ou encerrado")
  → se !dentroDoLimite.isSatisfiedBy(comprador, evento):
       lança ErroNegocio("Comprador atingiu limite de ingressos")
  → id = geradorIds.proximo()
  → return Reserva.criar(id, evento, comando.compradorId)
       // estado inicial: RASCUNHO, sem ingressos
```

**Depois da criação**, a raiz assume:

```
reserva.adicionarIngresso(ingresso, comprador)
reserva.confirmar()
```

### Exemplo 2: Biblioteca — FabricaDeEmprestimo

```
FabricaDeEmprestimo
├── politicaEmprestimo: PoliticaEmprestimo
└── geradorIds: GeradorDeIds

criar(usuario: Usuario, exemplar: Exemplar) → Emprestimo
  → resultado = politicaEmprestimo.podeEmprestar(usuario, exemplar)
  → se !resultado.aprovado:
       lança ErroNegocio(resultado.motivo)
  → id = geradorIds.proximo()
  → return Emprestimo.iniciar(id, usuario.id, exemplar.id, dataHoje())
```

### Exemplo 3: Assinaturas de streaming — FabricaDeAssinatura

```
FabricaDeAssinatura
├── catalogoPlanos: CatalogoPlanos
└── geradorIds: GeradorDeIds

criar(comando: CriarAssinatura) → Assinatura
  → plano = catalogoPlanos.obter(comando.planoId)
  → se plano == null: lança ErroNegocio("Plano inválido")
  → se !planoDisponivelNoPais.isSatisfiedBy(plano, comando.pais):
       lança ErroNegocio("Plano não disponível no país")
  → id = geradorIds.proximo()
  → return Assinatura.iniciar(id, comando.usuarioId, plano, ...)
```

---

## 4. Casos de Borda

### Fábrica vs. método `Reserva.criar()` na própria raiz

Use fábrica dedicada quando a criação **transborda** a responsabilidade da raiz (consultas externas, múltiplas dependências).

### Fábrica que persiste?

**Evite.** A fábrica **cria**; o repositório **persiste**.

### Fábrica vs. Repositório

| Operação | Objeto correto |
|---|---|
| "Criar nova Reserva" | Fábrica |
| "Buscar Reserva existente por ID" | Repositório |
| "Reconstruir Reserva a partir do banco" | Repositório (mapeamento interno) |

### Fábrica anêmica — só `new` sem regras

Se a fábrica só repassa parâmetros para o construtor, ela não agrega valor.

### Fábrica "Deus" com toda a lógica do domínio

A fábrica cuida do **nascimento**. Mutações posteriores pertencem à **raiz**.

### Reconstituição vs. Criação

```
Fábrica     → sempre cria em estado inicial (RASCUNHO)
Repositório → reconstitui em qualquer estado persistido
```

---

## 5. Erros Comuns

1. Criar agregado inválido e "consertar depois"
2. Lógica de criação espalhada no caso de uso
3. Confundir Fábrica com Builder genérico
4. Fábrica que retorna entidade interna
5. Ignorar o Creator (GRASP) ao escolher quem cria
6. Fábrica com dependência de infraestrutura (HTTP, SQL)

---

## 6. Boas Práticas

1. **Nomeie pela responsabilidade** — `FabricaDeReservas`, `FabricaDeAssinatura`
2. **Retorne sempre a raiz do agregado**
3. **Rejeite criação inválida** — lance erro de domínio
4. **Use especificações e políticas internamente**
5. **Separe criar de persistir**
6. **Teste a fábrica isoladamente**
7. **Considere comandos de criação** — `CriarReserva`, `CriarAssinatura`
8. **Factory method na raiz para casos simples**
9. **Documente variantes de criação**
10. **Use o teste do especialista**

---

## 7. Resumo da Aula

- **Fábrica de Domínio** encapsula a **criação complexa** de agregados, garantindo que nasçam **válidos**.
- Diferente do **repositório** (recupera existentes), da **especificação** (avalia critérios) e da **raiz** (gerencia ciclo de vida após o nascimento).
- Use fábrica quando a criação envolve **validações**, **dependências de domínio**, **variantes** ou **montagem complexa**.
- A fábrica **compõe** especificações e políticas; o caso de uso **orquestra** fábrica + repositório.
- **Creator (GRASP)** diz *quem* cria; **Fábrica (DDD)** diz *como* encapsular criação complexa.
- **Nunca persista** dentro da fábrica; **nunca retorne** entidades internas do agregado.

---

## 8. Exercício

Considere o domínio de um **sistema de pedidos de restaurante** (delivery):

- **Pedido** (raiz do agregado): vinculado a um cliente, restaurante, endereço de entrega, lista de itens, status, valor total
- **ItemPedido** (entidade interna): produto, quantidade, observações, preço unitário
- **Cliente**, **Restaurante**, **Produto**, **EnderecoEntrega** (VO)

**Regras:**

1. Pedido só pode ser criado se o **restaurante estiver aberto**.
2. **Endereço de entrega** deve estar **dentro do raio** do restaurante.
3. Pedido nasce em **rascunho**, **valor total zero**, **sem itens**.
4. Não é possível criar pedido para restaurante **inativo** ou **sem cardápio**.
5. Itens só podem ser adicionados **depois** que o pedido existir — produto precisa estar disponível.

**Tarefa:**

1. Justifique por que `Pedido` deve usar Fábrica de Domínio.
2. Descreva a assinatura conceitual de `FabricaDePedidos`.
3. Liste especificações/políticas para regras 1, 2 e 4.
4. Descreva o fluxo completo (caso de uso → fábrica → raiz → repositório).
5. Explique por que a regra 5 não pertence à fábrica.

---

## 9. Resposta do Exercício

### 1. Por que encapsular em Fábrica de Domínio?

A criação de `Pedido` exige:

- **Consultar contexto externo ao agregado** — restaurante (aberto? ativo? tem cardápio?), endereço vs. raio de entrega
- **Validar pré-condições antes do objeto existir** — regras 1, 2 e 4 impedem o nascimento
- **Montar VOs e estado inicial** — endereço de entrega, status RASCUNHO, total zero, lista vazia
- **Evitar lógica de negócio no caso de uso** — critérios de criação pertencem ao domínio

Um construtor público ou lógica no controller exporia detalhes internos e permitiria pedidos inválidos. A fábrica garante: **nasce válido ou lança erro**.

### 2. Assinatura conceitual de `FabricaDePedidos`

```
FabricaDePedidos
├── catalogoRestaurantes: CatalogoRestaurantes
├── geradorIds: GeradorDeIds
│
└── criar(comando: CriarPedido) → Pedido

CriarPedido
├── clienteId: ClienteId
├── restauranteId: RestauranteId
├── enderecoEntrega: EnderecoEntrega
└── dataHoraReferencia: DataHora   // opcional, default = agora
```

**Retorno:** `Pedido` (raiz), estado inicial RASCUNHO, total = 0, itens = [].

### 3. Especificações/políticas para regras 1, 2 e 4

| Regra | Objeto de domínio | Papel |
|---|---|---|
| **1 — Restaurante aberto** | `RestauranteAbertoNoMomento` (Especificação) | Avalia horário de funcionamento vs. data/hora de referência |
| **2 — Endereço no raio** | `EnderecoDentroDoRaioDeEntrega` (Especificação) | Avalia se endereço está dentro do raio do restaurante |
| **4 — Restaurante inativo ou sem cardápio** | `RestauranteAtivo` (Especificação) **AND** `RestaurantePossuiCardapio` (Especificação) | Avalia se restaurante pode receber pedidos |

**Uso na fábrica:**

```
fabrica.criar(comando)
  → restaurante = catalogoRestaurantes.obter(comando.restauranteId)
  → se !restauranteAtivo.isSatisfiedBy(restaurante): erro
  → se !restaurantePossuiCardapio.isSatisfiedBy(restaurante): erro
  → se !restauranteAberto.isSatisfiedBy(restaurante, comando.dataHora): erro
  → se !enderecoNoRaio.isSatisfiedBy(comando.endereco, restaurante): erro
  → return Pedido.iniciar(id, comando.clienteId, restaurante.id, comando.endereco)
```

### 4. Fluxo completo

```
Cliente → API/Controller
           │
           ▼
┌──────────────────────────┐
│ CriarPedidoUseCase       │  (aplicação — orquestra)
│  1. monta CriarPedido    │
│  2. pedido = fabrica     │
│     .criar(comando)      │
│  3. repositorio          │
│     .salvar(pedido)      │
└──────────────────────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
┌─────────┐  ┌──────────────┐
│ Fábrica │  │ Repositório  │
│ valida  │  │ persiste     │
│ e cria  │  │ agregado     │
└────┬────┘  └──────────────┘
     │
     ▼
  Pedido (RASCUNHO, total=0, sem itens)
```

**Depois**, mutações passam pela raiz:

```
pedido.adicionarItem(produtoId, quantidade)  // regra 5
pedido.confirmar()
```

### 5. Por que a regra 5 não pertence à fábrica?

A regra 5 — *"itens só podem ser adicionados depois que o pedido existir; produto precisa estar disponível"* — é uma **mutação pós-criação**, não uma regra de nascimento.

| Aspecto | Criação (Fábrica) | Adicionar item (Raiz) |
|---|---|---|
| **Momento** | Pedido ainda não existe | Pedido já existe |
| **Estado** | Sempre nasce vazio | Pode ter 0, 1 ou N itens |
| **Regra** | Restaurante aberto, endereço no raio | Produto disponível no cardápio |
| **Objeto** | `FabricaDePedidos` | `Pedido.adicionarItem()` |

A **raiz `Pedido`** absorve a regra 5:

```
pedido.adicionarItem(produtoId, quantidade, observacoes)
  → se status != RASCUNHO: lança ErroNegocio("Pedido não editável")
  → produto = cardapio.obter(produtoId)
  → se !produtoDisponivel.isSatisfiedBy(produto): lança ErroNegocio
  → adiciona ItemPedido internamente
  → recalcula total (invariante)
```

A fábrica garante um **nascimento válido**. A raiz garante **mutações válidas** durante o ciclo de vida.

---

## 10. Esclarecimento adicional — Fábrica vs. Reconstituição no Repositório

**Pergunta:** Na reconstrução no repositório se usa a fábrica? Como reconstruir? Qual a diferença entre criar e reconstruir?

### Resposta curta

**Não.** Reconstrução é responsabilidade do **repositório**, não da fábrica de domínio.

| | **Criar (Fábrica)** | **Reconstruir (Repositório)** |
|---|---|---|
| **Quando** | Primeira vez | Já existia no banco |
| **Estado** | Sempre inicial (RASCUNHO) | Qualquer estado persistido |
| **Valida** | Pré-condições de **nascimento** | Integridade **estrutural** |
| **Objetivo** | Garantir que **pode nascer** | Garantir que **volta íntegro** |

### Como reconstruir?

```
repositorio.buscarPorId(id)
  → lê dados persistidos
  → mapeia para objetos de domínio
  → retorna Pedido no estado salvo (ex.: CONFIRMADO)
```

Forma prática — método interno de reconstituição:

```
Pedido.reconstituir(id, clienteId, restauranteId, endereco, status, itens, total)
  → valida campos obrigatórios
  → valida status permitido
  → monta agregado
  → valida invariantes internas (ex.: total vs itens)
  → retorna Pedido
```

**Sem** consultar catálogo, horário ou raio de entrega.

### Garantias suficientes na reconstrução

A reconstrução garante **integridade estrutural**, não **elegibilidade para nascer**:

**DEVE garantir:**

1. Dados mínimos presentes (IDs, campos obrigatórios)
2. Estado persistido é válido no modelo (status existe no enum)
3. Invariantes estruturais/internas (total = soma dos itens; confirmado tem ≥ 1 item)
4. Grafo coerente (raiz + internos + VOs consistentes)

**NÃO precisa garantir:**

- Restaurante estava aberto **na hora da criação**
- Endereço estava no raio **na hora**
- Limites vigentes **na hora**

**Resumo:** Fábrica pergunta *"pode nascer agora?"*. Reconstrução pergunta *"o que veio do banco forma um agregado válido?"*.
