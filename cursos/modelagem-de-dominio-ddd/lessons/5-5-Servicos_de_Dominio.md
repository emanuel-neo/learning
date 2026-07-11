---
module_number: 5
lesson_in_module: 5
lesson_number: 5-5
lesson_name: Serviços de Domínio
captured_date: 2026-07-11
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 5: Serviços de Domínio (Domain Services)

**Progresso:** 41/129 aulas · Módulo 5 em andamento  
**Objetivo:** identificar e projetar serviços de domínio.

---

## 1. Introdução

Na aula anterior, você aprendeu que a **Raiz do Agregado** protege invariantes **dentro** da fronteira do agregado. Você viu que `conta.debitar()` e `conta.creditar()` fazem sentido na raiz, porque alteram apenas o agregado `Conta`. Mas quando a operação envolve **dois ou mais agregados** — como transferir dinheiro da Conta A para a Conta B, ou registrar um empréstimo que também muda o status de um exemplar — nenhuma raiz deve conhecer o interior da outra.

Esse tipo de coordenação entre fronteiras é o papel do **Serviço de Domínio**.

Um serviço de domínio representa uma **operação de negócio importante** que **não pertence naturalmente** a uma única entidade ou objeto de valor. Ele encapsula lógica que envolve múltiplos agregados, múltiplas entidades, ou conceitos que não têm identidade própria no modelo.

Serviços de domínio aparecem com frequência em sistemas reais: transferências bancárias, alocação de assentos em voos, cálculo de frete com base em regras complexas, empréstimo de livros, matching entre comprador e vendedor. Saber **quando** criar um serviço de domínio — e **quando não criar** — evita dois extremos: colocar tudo na raiz (agregados inchados e acoplados) ou espalhar regras de negócio na camada de aplicação (modelo anêmico).

Nesta aula você vai aprender a **reconhecer** operações candidatas a serviço de domínio e a **projetá-las** de forma alinhada à linguagem ubíqua.

---

## 2. Teoria

### O que é um Serviço de Domínio?

Um serviço de domínio é um **objeto sem identidade de domínio** que encapsula **comportamento de negócio** expresso como **verbo ou ação** no domínio. Diferente de entidades, ele não tem ciclo de vida próprio nem é rastreado pelo sistema como "a instância #42 do serviço X".

Características principais:

| Característica | Significado |
|---|---|
| **Sem identidade** | Não importa *qual* instância executa — importa *o que* executa |
| **Comportamento puro** | Representa uma ação ou processo de negócio |
| **Estado mínimo ou nenhum** | Não guarda dados de domínio entre chamadas |
| **Linguagem ubíqua** | Nome reflete o termo que especialistas usam |
| **Parte do domínio** | Contém regras de negócio, não detalhes técnicos |

### A pergunta-chave: onde colocar esta operação?

Use este fluxo de decisão:

```
A operação pertence naturalmente a UMA entidade ou VO?
│
├── SIM → coloque na entidade/VO (ou na raiz do agregado)
│
└── NÃO → envolve múltiplos agregados ou nenhum objeto "dono"?
         │
         ├── SIM → Serviço de Domínio
         │
         └── NÃO → reavalie: talvez falte um conceito no modelo
```

### Quando usar Serviço de Domínio?

**1. Operação envolve múltiplos agregados**

```
TransferenciaService.transferir(contaOrigemId, contaDestinoId, valor)
  → carrega Conta A, chama debitar()
  → carrega Conta B, chama creditar()
```

Nenhuma `Conta` deve ter um método `transferirPara(outraConta)` que altere diretamente o estado interno de outra conta.

**2. A operação é um verbo importante, mas não tem "dono"**

No domínio de **frete**, "calcular frete" envolve peso, dimensões, CEP de origem/destino, tipo de serviço e tabela de preços. Nenhuma entidade individual "é" o cálculo de frete — é uma **capacidade do domínio**.

```
CalculoFreteService.calcular(pedido, enderecoEntrega) → Dinheiro
```

**3. A lógica é de negócio, mas não é estado de nenhum objeto**

"Verificar se um aluno pode se matricular em uma turma" envolve regras sobre aluno, turma, horários e vagas — nenhuma entidade sozinha deve absorver toda essa responsabilidade sem violar fronteiras.

**4. Política ou algoritmo de domínio compartilhado**

Quando a mesma regra de negócio é aplicada em vários contextos e não pertence a um único agregado.

### Quando NÃO usar Serviço de Domínio?

| Situação | Onde colocar | Por quê |
|---|---|---|
| Operação altera apenas um agregado | Método na raiz | Invariantes são locais |
| Dado descrito por atributos, sem identidade | Objeto de Valor | Não é comportamento, é valor |
| Orquestração técnica (transação, e-mail, log) | Serviço de Aplicação | Não é regra de negócio |
| CRUD simples sem regra | Repositório / aplicação | Não há lógica de domínio |

### Serviço de Domínio vs. Serviço de Aplicação

Esta distinção é crucial — e será aprofundada no Módulo 13, mas você precisa da intuição agora:

```
┌─────────────────────────────────────────────────────────────┐
│                  SERVIÇO DE DOMÍNIO                         │
│  - Contém REGRAS DE NEGÓCIO                                 │
│  - Expressa conceitos do domínio                            │
│  - Poderia ser explicado a um especialista                  │
│  - Ex: "Transferir entre contas respeitando saldo mínimo"   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                SERVIÇO DE APLICAÇÃO                         │
│  - ORQUESTRA o fluxo (carrega, chama, persiste, publica)   │
│  - Não contém regras de negócio profundas                  │
│  - Coordena domínio + infraestrutura                        │
│  - Ex: "ProcessarTransferenciaUseCase" (carrega repos,      │
│         chama TransferenciaService, salva, envia evento)    │
└─────────────────────────────────────────────────────────────┘
```

O serviço de **domínio** sabe **como transferir** respeitando regras. O serviço de **aplicação** sabe **quando e em que ordem** chamar repositórios, o serviço de domínio e a infraestrutura.

### Anatomia de um Serviço de Domínio

```
TransferenciaService
├── transferir(contaOrigem, contaDestino, valor: Dinheiro)
│   ├── valida: valor > 0
│   ├── valida: contas são diferentes
│   ├── valida: contaOrigem tem saldo suficiente (regra de negócio)
│   ├── contaOrigem.debitar(valor)
│   └── contaDestino.creditar(valor)
│
└── (sem estado persistente — recebe agregados, executa, retorna)
```

Pontos importantes:

- Recebe **agregados já carregados** (ou dados de domínio), não IDs soltos — quem carrega é a camada de aplicação
- Delega alterações de estado para as **raízes** dos agregados
- Contém as **regras de coordenação** entre agregados
- Retorna resultado de domínio (sucesso, erro de negócio, valor calculado)

---

## 3. Exemplos Simples

### Exemplo 1: Banco — Transferência entre Contas

```
Agregado Conta (A)          Agregado Conta (B)
├── Conta (RAIZ)              ├── Conta (RAIZ)
│   ├── debitar(valor)        │   ├── creditar(valor)
│   └── creditar(valor)       │   └── debitar(valor)

TransferenciaService (Serviço de Domínio)
└── transferir(contaA, contaB, valor)
      → valida regras entre as duas contas
      → contaA.debitar(valor)
      → contaB.creditar(valor)
```

**Por que é serviço de domínio?**
- Envolve **dois agregados** distintos
- A regra "transferência só ocorre se origem tem saldo" é **negócio**, não infraestrutura
- Nenhuma conta deve "conhecer" a outra internamente

### Exemplo 2: Biblioteca — Registrar Empréstimo

Continuando o domínio da aula anterior:

```
EmprestimoService.registrarEmprestimo(exemplar, usuario, periodo)
  → valida: usuario pode emprestar (sem multas pendentes, limite ok)
  → valida: exemplar está disponível
  → cria Emprestimo (agregado)
  → exemplar.marcarComoEmprestado()
  → retorna Emprestimo criado
```

**Por que é serviço de domínio?**
- Coordena **Emprestimo** (novo agregado) e **Exemplar** (agregado existente)
- Regras cruzam fronteiras: "usuário com multa não pode emprestar" + "exemplar indisponível não pode ser emprestado"
- Nenhuma raiz individual deve absorver toda essa coordenação

### Exemplo 3: E-commerce — Alocação de Estoque

```
ReservaEstoqueService.reservar(produtoId, quantidade, pedidoId)
  → valida: estoque disponível >= quantidade
  → reserva unidades (pode envolver agregado Estoque + regras de lote)
  → retorna confirmacao ou falha de negócio
```

A reserva envolve regras de negócio sobre disponibilidade que não pertencem naturalmente ao agregado `Pedido` (o pedido ainda nem existe ou está em rascunho).

---

## 4. Casos de Borda

### E se a operação envolve só um agregado, mas é "complexa"?

Complexidade **não** é motivo para criar serviço de domínio. Se tudo acontece **dentro** de um agregado, a raiz deve absorver a complexidade:

```
// ✅ Correto: tudo dentro do agregado Pedido
pedido.aplicarDescontoProgressivo(cupom)

// ❌ Desnecessário: serviço para algo que é responsabilidade da raiz
DescontoService.aplicarDescontoNoPedido(pedido, cupom)
```

### E se o serviço precisa de dados externos (API de CEP, câmbio)?

O serviço de domínio define **a interface** e **as regras**; a implementação concreta da consulta externa fica na infraestrutura:

```
CalculoFreteService
└── calcular(pedido, endereco) → Dinheiro
      → usa TabelaFrete (porta/domínio) para obter tarifas
      → aplica regras: frete grátis acima de X, peso máximo, etc.
```

A regra "frete grátis acima de R$ 200" é domínio. A chamada HTTP para a API dos Correios é infraestrutura.

### Serviço de domínio com "estado"?

Serviços de domínio devem ser **stateless** (sem estado entre chamadas). Se você sente necessidade de guardar estado, provavelmente falta uma **entidade** ou um **processo** no modelo (tema de aulas futuras sobre Process Managers e Sagas).

### Mesma operação, nomes diferentes em contextos diferentes

No contexto de **pagamentos**, pode existir `TransferenciaService`. No contexto de **logística**, pode existir `AlocacaoEstoqueService`. Cada um vive no seu **contexto delimitado** — não force um serviço genérico "OperacaoService" que mistura domínios.

---

## 5. Erros Comuns

### 1. Criar serviço de domínio para tudo

```
❌ ClienteService.criarCliente(nome, email)
✅ Cliente.criar(nome, email)  // factory ou construtor na entidade
```

Se a operação pertence a um único agregado, não externalize para serviço.

### 2. Colocar regra de negócio no serviço de aplicação

```
❌ TransferenciaUseCase {
     if (contaA.saldo < valor) throw ...  // regra no use case
   }

✅ TransferenciaService {
     transferir(contaA, contaB, valor) {
       if (!contaA.temSaldo(valor)) throw SaldoInsuficiente
       ...
     }
   }
```

Use cases orquestram; serviços de domínio **decidem** conforme regras de negócio.

### 3. Serviço de domínio que conhece infraestrutura

```
❌ TransferenciaService {
     transferir(...) {
       entityManager.persist(...)  // infra no domínio!
       emailService.enviar(...)    // efeito colateral técnico
     }
   }
```

Persistência, e-mail e mensageria ficam **fora** do serviço de domínio.

### 4. Nome genérico ou técnico

```
❌ DomainHelper, BusinessUtils, ManagerService
✅ TransferenciaService, CalculoFreteService, MatriculaService
```

Use a **linguagem ubíqua** — o nome que o especialista reconheceria.

### 5. Serviço que altera agregados sem passar pelas raízes

```
❌ transferenciaService altera contaA.saldo diretamente
✅ transferenciaService chama contaA.debitar(valor)
```

O serviço **coordena**; as raízes **protegem invariantes**.

---

## 6. Boas Práticas

1. **Nomeie como verbo/ação do domínio** — `TransferenciaService`, `CalculoFreteService`, `RegistroEmprestimoService`.

2. **Mantenha stateless** — receba dados, execute, retorne. Sem campos mutáveis de domínio.

3. **Delegue para as raízes** — o serviço coordena; as raízes alteram estado e validam invariantes locais.

4. **Teste isoladamente** — serviços de domínio são fáceis de testar unitariamente porque concentram regras sem infraestrutura.

5. **Documente por que não é método de entidade** — quando a decisão não for óbvia, registre: "envolve agregados X e Y" ou "nenhuma entidade é dona natural desta operação".

6. **Evite serviços "Deus"** — um serviço com dezenas de métodos não relacionados indica modelagem incompleta. Divida por capacidade de negócio.

7. **Use o teste do especialista** — você consegue explicar o que o serviço faz usando apenas termos do negócio, sem falar de banco, HTTP ou filas? Se sim, provavelmente está no lugar certo.

---

## 7. Resumo da Aula

- **Serviço de Domínio** encapsula operações de negócio que **não pertencem naturalmente** a uma entidade ou VO.
- Use quando a operação envolve **múltiplos agregados**, quando **nenhum objeto é dono natural** da ação, ou quando há **algoritmo/regra de domínio** compartilhado.
- **Não use** para operações dentro de um único agregado (→ raiz), para dados sem identidade (→ VO), ou para orquestração técnica (→ serviço de aplicação).
- Serviços de domínio são **stateless**, nomeados com **linguagem ubíqua**, e **delegam** alterações de estado às raízes.
- O serviço de domínio contém **regras**; o serviço de aplicação contém **orquestração** (carregar, persistir, publicar eventos).
- Conexão com a aula anterior: raiz protege **dentro** da fronteira; serviço de domínio coordena **através** das fronteiras.

---

## 8. Exercício

Considere o domínio de um **sistema de reserva de salas** em uma universidade:

- **Sala**: identificada por código, tem capacidade, recursos (projetor, ar condicionado), status (disponível, em manutenção)
- **Reserva**: registro de que uma sala foi reservada por um professor em um horário (data, hora início, hora fim, status: confirmada, cancelada)
- **Professor**: cadastro com matrícula, nome, departamento
- **Conflito de horário**: regra — a mesma sala não pode ter duas reservas confirmadas no mesmo intervalo de tempo
- **Capacidade**: regra — reserva para turma exige que a sala tenha capacidade >= número de alunos informado

**Tarefa:**

1. Identifique **uma operação** que deve ser modelada como **Serviço de Domínio** (não como método de uma raiz). Justifique usando os critérios da aula.

2. Descreva a **assinatura conceitual** do serviço (nome, parâmetros, o que retorna) — sem código de produção.

3. Liste **pelo menos duas regras de negócio** que ficariam **dentro** do serviço de domínio (não na camada de aplicação).

4. Indique **quais agregados** o serviço coordena e **quais métodos das raízes** ele chamaria.

5. Dê **um exemplo de operação** neste mesmo domínio que **não** deveria ser serviço de domínio, explicando onde ela ficaria.

---

## 9. Resposta do Exercício

### 1. Operação candidata a Serviço de Domínio

**`AgendamentoSalaService.confirmarReserva(...)`** — ou **`RegistroReservaService.registrar(...)`**

**Justificativa:**
- Envolve **dois agregados**: `Reserva` (novo ou existente) e `Sala` (consulta de disponibilidade e status)
- Também consulta regras sobre **Professor** (referência externa) e reservas existentes da mesma sala
- Nenhuma raiz individual é dona natural: `Sala` não deveria criar reservas, e `Reserva` não deveria alterar o estado interno de `Sala` diretamente
- A regra de **conflito de horário** cruza a fronteira entre reservas da mesma sala — coordenação entre agregados

### 2. Assinatura conceitual

```
AgendamentoSalaService
└── confirmarReserva(
      sala: Sala,
      professorId: ProfessorId,
      periodo: PeriodoReserva,        // VO: data + horaInicio + horaFim
      numeroAlunos: number,
      reservasExistentes: Reserva[]   // reservas confirmadas da mesma sala no período
    ) → Reserva
```

**Retorno:** uma `Reserva` confirmada, ou falha de negócio (conflito de horário, capacidade insuficiente, sala em manutenção).

### 3. Regras de negócio dentro do serviço de domínio

1. **Conflito de horário:** não permitir confirmar reserva se já existir outra reserva confirmada da mesma sala com intervalo sobreposto
2. **Capacidade:** se `numeroAlunos` for informado, a capacidade da sala deve ser >= `numeroAlunos`
3. **(Bônus)** Sala em manutenção não pode receber novas reservas confirmadas

Essas são **decisões de negócio** — não pertencem ao use case de aplicação.

### 4. Agregados coordenados e métodos das raízes

| Agregado | Papel | Métodos chamados |
|---|---|---|
| **Sala** | Validar que pode ser reservada | `sala.estaDisponivel()`, `sala.temCapacidadePara(numeroAlunos)`, `sala.temRecursoNecessario(...)` |
| **Reserva** | Criar/confirmar a reserva | `Reserva.criar(...)`, `reserva.confirmar()` |

**Fluxo conceitual:**
```
AgendamentoSalaService.confirmarReserva(...)
  → valida sala.estaDisponivel() e capacidade
  → valida conflito contra reservasExistentes
  → cria Reserva e chama reserva.confirmar()
  → retorna reserva confirmada
```

O serviço **não altera** `Sala` diretamente — apenas consulta. A mutação principal fica no agregado `Reserva`. Se houvesse regra de marcar sala como "ocupada", seria `sala.marcarComoOcupada(periodo)` via raiz.

**Referências externas:** `professorId` (ID da raiz do agregado Professor).

### 5. Operação que NÃO deveria ser Serviço de Domínio

**`reserva.cancelar(motivo)`**

**Onde ficaria:** método na **raiz do agregado Reserva**.

**Por quê:**
- Altera apenas o agregado `Reserva` (status → cancelada)
- Invariantes são locais: "reserva já cancelada não pode ser cancelada novamente"
- Não coordena múltiplos agregados (a liberação da sala, se existir, seria efeito reativo ou outro fluxo)

---

## 10. Esclarecimento adicional — mutação em um único agregado com catálogo externo

**Pergunta:** quando a mutação é apenas em 1 agregado, mas a ação acessa um catálogo externo para selecionar um algoritmo, deve ser um Domain Service?

**Resposta resumida:** **não automaticamente**. Acessar catálogo externo é detalhe de infraestrutura; o critério continua sendo **quem é o dono natural da operação**.

| Situação | Onde modelar |
|---|---|
| Só 1 agregado muda e a operação é dele | Método na **raiz** |
| Seleção de algoritmo é regra reutilizável sem dono | **Política**, **Especificação** ou serviço de domínio auxiliar |
| Catálogo é dado de referência | **Catálogo** (porta no domínio, implementação na infra) |

**Exemplo:** `pedido.aplicarFrete(catalogoFrete)` — a raiz muta o pedido; o catálogo entra como dependência (porta). O serviço de domínio só faria sentido se "calcular frete" fosse capacidade compartilhada entre vários agregados sem dono claro.

**Regra prática:** mutação em um agregado → raiz; catálogo externo → porta/infra; algoritmo compartilhado sem dono → Policy/Specification/Domain Service auxiliar.

---

## 11. Conteúdo extra — evolução de método para Domain Service, catálogo e factory

**Pergunta:** um método no domínio ou agregado pode evoluir para um serviço de domínio só pelo fato de ter que acessar um catálogo de dados e gerar algum algoritmo com factory? O que faz aquele serviço ser exclusivo de um domínio e não atender a vários?

### Resposta curta

**Não.** Um método no agregado **não evolui** para Serviço de Domínio **só** porque passou a:
- consultar um catálogo
- usar uma factory
- selecionar um algoritmo

Catálogo + factory são **mecanismos**. O critério de evolução continua sendo: **quem é o dono natural da operação** e **quantos agregados/contextos ela coordena**.

### O que NÃO justifica virar Domain Service

```
pedido.confirmar(catalogoPrecificacao)
  → catalogo.selecionarAlgoritmo(criterios)   // catálogo
  → algoritmo = fabrica.criar(tipo)           // factory
  → pedido.aplicarPreco(algoritmo.calcular()) // mutação no Pedido
```

Isso continua sendo **do Pedido**, mesmo com catálogo e factory. A raiz pode receber essas dependências como **portas** (interfaces no domínio):

| Peça | Papel |
|---|---|
| **Catálogo** | Fornece dados/regras de referência |
| **Factory** | Instancia a estratégia/algoritmo correto |
| **Raiz** | Orquestra e **muta** o agregado |

Se a complexidade crescer, a evolução natural **não** é Domain Service — é extrair uma **Policy**, **Specification** ou **Strategy** dentro do mesmo agregado/contexto:

```
pedido.confirmar(politicaPrecificacao)
  → politicaPrecificacao.aplicar(pedido)  // regra extraída, mas ainda "do pedido"
```

### Quando o método realmente evolui para Domain Service

A extração faz sentido quando muda o **tipo de responsabilidade**, não a **quantidade de dependências**:

| Sinal | Significado |
|---|---|
| **Múltiplos agregados** precisam ser coordenados | Nenhuma raiz pode ser dona |
| **Nenhuma entidade** é dona natural da operação | É um verbo do domínio, não de um objeto |
| **Mesma capacidade** usada por vários agregados **no mesmo contexto** | Extrair para serviço compartilhado *dentro* do contexto |
| Especialistas falam da operação **independentemente** de um objeto | Ex.: "transferir", "matricular", "alocar estoque" |

```
// Evolução legítima:
TransferenciaService.transferir(contaA, contaB, valor)
  → dois agregados, nenhum é dono da operação completa
```

### O que torna um serviço "exclusivo de um domínio"?

Um Domain Service é exclusivo de um domínio quando pertence a **um Bounded Context** — não quando "atende só um agregado".

```
┌─────────────────────────────────────────┐
│  Contexto: Vendas (Pedidos)             │
│                                         │
│  CalculoFreteService                    │
│  - regra: frete grátis acima de R$200   │
│  - usa catálogo de regiões              │
│  - usado por Pedido E Orcamento         │  ← atende VÁRIOS agregados
│                                         │     mas de UM só contexto
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  Contexto: Logística                    │
│                                         │
│  CotacaoTransporteService               │  ← OUTRO serviço, OUTRO contexto
│  - regra: cubagem, peso, SLA            │     mesmo tema "frete", linguagem
│  - integra transportadoras              │     e regras diferentes
└─────────────────────────────────────────┘
```

**O que define exclusividade:**

1. **Linguagem ubíqua do contexto** — o nome e o significado vêm daquele domínio
2. **Regras de negócio daquele contexto** — não são genéricas/reutilizáveis globalmente
3. **Fronteira delimitada** — vive no pacote/módulo daquele contexto
4. **Não é utilitário técnico** — contém decisões que um especialista reconheceria

**Atender "vários" vs ser "genérico":**

| Situação | Avaliação |
|---|---|
| Usado por `Pedido`, `Orcamento` e `Devolucao` **no contexto Vendas** | Domain Service **compartilhado dentro do contexto** — ok |
| Usado por Vendas, Logística e Financeiro com a "mesma" lógica | Provavelmente são **contextos diferentes** — provavelmente **não** é um serviço único |
| Nome `GenericCalculationService` | Provavelmente **utilitário**, não Domain Service |

**Exclusivo de um domínio ≠ usado por um único agregado.**

Significa: **as regras e o vocabulário pertencem àquele contexto delimitado**, mesmo que vários agregados dentro dele o usem.

### Catálogo + Factory: onde cada peça mora

```
Agregado (Pedido)
  └── confirmar()
        │
        ├── PoliticaPrecificacao     ← regra de negócio (pode ser Policy)
        │     └── seleciona algoritmo via catálogo
        │
        ├── CatalogoPrecificacao     ← porta (interface no domínio)
        │     └── implementação na infra (API, DB, arquivo)
        │
        └── FabricaAlgoritmos        ← cria instância da estratégia
              └── implementação pode ser infra ou domínio
```

| Peça | Camada | Por quê |
|---|---|---|
| **Catálogo (porta)** | Domínio define interface; infra implementa | Domínio diz *o que* precisa, não *como* buscar |
| **Factory de algoritmo** | Domínio (se seleção é regra de negócio) ou infra (se puramente técnica) | Depende se *qual* algoritmo é decisão de negócio |
| **Domain Service** | Só se coordena múltiplos agregados ou não há dono | Factory/catálogo não mudam isso |

### Heurística prática para decidir

Pergunte nesta ordem:

1. **Quantos agregados mudam?**
   - 1 → candidato a método na raiz (com Policy/catálogo injetados)
   - 2+ → candidato a Domain Service

2. **A operação tem dono natural?**
   - "Confirmar pedido" → `Pedido`
   - "Transferir entre contas" → nenhum dono → Domain Service

3. **Vários agregados do mesmo contexto usam a mesma lógica?**
   - Sim → extrair Domain Service **ou** Policy compartilhada **dentro do contexto**
   - Não → manter na raiz

4. **Outro contexto precisaria da "mesma" coisa?**
   - Se sim → **outro** serviço/modelo no outro contexto (ACL se integrar)
   - Não compartilhe Domain Service entre contextos

### Exemplo concreto

**Cenário:** confirmar pedido consulta catálogo de algoritmos de precificação via factory.

```
// ✅ Permanece na raiz (1 agregado, dono claro):
pedido.confirmar(catalogoPrecificacao, fabricaAlgoritmos)

// ✅ Evolui para Policy (complexidade, ainda 1 agregado):
pedido.confirmar(politicaPrecificacao)

// ✅ Evolui para Domain Service (mesma regra em Pedido + Orcamento + Devolucao):
PrecificacaoService.aplicar(aggregate, catalogo)
  → usado por vários agregados DO MESMO CONTEXTO

// ❌ Evolui "só porque tem catálogo e factory":
PrecificacaoDomainService.confirmarPedido(pedido)  // desnecessário se só Pedido muda
```

### Resumo do conteúdo extra

- Catálogo + factory **não** transformam método em Domain Service.
- Domain Service aparece por **falta de dono natural** ou **coordenação entre agregados**.
- "Exclusivo de um domínio" = pertence a **um Bounded Context**, não que atenda só um agregado.
- Um serviço pode atender **vários agregados do mesmo contexto** e ainda ser exclusivo daquele domínio.
- A evolução natural com 1 agregado: **método na raiz → Policy/Strategy → (só se compartilhado no contexto) Domain Service**.
