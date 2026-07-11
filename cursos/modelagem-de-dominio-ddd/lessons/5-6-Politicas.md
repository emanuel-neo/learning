---
module_number: 5
lesson_in_module: 6
lesson_number: 5-6
lesson_name: Políticas
captured_date: 2026-07-11
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 6: Políticas (Policies)

**Progresso:** 42/129 aulas · Módulo 5 em andamento  
**Objetivo:** capturar decisões orientadas por políticas de negócio.

---

## 1. Introdução

Na aula anterior, você aprendeu que **Serviços de Domínio** coordenam operações que cruzam fronteiras de agregados — como transferir dinheiro entre contas ou confirmar uma reserva de sala. Você também viu, no conteúdo extra, que quando a complexidade cresce **dentro de um único agregado**, a evolução natural pode ser extrair uma **Política** em vez de inflar a raiz ou criar um serviço desnecessário.

Hoje vamos aprofundar esse conceito.

Uma **Política** representa uma **regra de negócio que toma decisões** — ela responde perguntas como *"o que fazer neste caso?"*, *"qual estratégia aplicar?"* ou *"esta operação é permitida?"*. Diferente de um serviço de domínio, que muitas vezes **executa** uma operação completa, a política concentra a **lógica de decisão** que pode ser reutilizada, substituída ou combinada.

No dia a dia, especialistas falam naturalmente em políticas:

- "Nossa **política de cancelamento** permite reembolso integral até 24h antes."
- "A **política de desconto** para clientes VIP é diferente da política padrão."
- "A **política de crédito** reprova pedidos acima do limite sem consultar manualmente."

Modelar essas políticas explicitamente evita espalhar `if/else` pelo código e torna as regras de negócio **visíveis, testáveis e substituíveis** — sem misturar decisão com orquestração técnica.

---

## 2. Teoria

### O que é uma Política?

Uma política é um **objeto de domínio sem identidade** que encapsula **uma regra de decisão de negócio**. Ela recebe contexto (dados de domínio) e retorna uma **decisão**: permitir ou negar, escolher uma estratégia, calcular um resultado, indicar o próximo passo.

| Característica | Significado |
|---|---|
| **Sem identidade** | Não importa *qual instância* — importa *qual regra* está sendo aplicada |
| **Foco em decisão** | Responde "o que fazer?" ou "qual caminho seguir?" |
| **Substituível** | Diferentes políticas podem coexistir para o mesmo tipo de decisão |
| **Linguagem ubíqua** | Nome reflete o termo que o negócio usa: `PoliticaCancelamento`, `PoliticaDesconto` |
| **Regra de negócio pura** | Sem persistência, HTTP, e-mail ou transação |

### Política vs. outros objetos que você já conhece

```
┌─────────────────────────────────────────────────────────────────┐
│  ENTIDADE / RAIZ                                                │
│  - Tem identidade e ciclo de vida                               │
│  - Guarda estado e comportamento                                │
│  - Ex: Pedido, Conta, Reserva                                   │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  OBJETO DE VALOR                                                │
│  - Descreve um valor (dinheiro, período, endereço)              │
│  - Ex: Dinheiro, PeriodoReserva, CEP                            │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  SERVIÇO DE DOMÍNIO                                             │
│  - Executa uma OPERAÇÃO completa entre agregados                │
│  - Coordena: carrega contexto, chama raízes, retorna resultado  │
│  - Ex: TransferenciaService, AgendamentoSalaService             │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│  POLÍTICA                                                       │
│  - Decide COMO agir ou SE algo é permitido                      │
│  - Pode ser chamada por raiz, serviço ou outra política         │
│  - Ex: PoliticaReembolso, PoliticaDescontoVIP, PoliticaCredito  │
└─────────────────────────────────────────────────────────────────┘
```

A diferença prática:

| Pergunta | Objeto adequado |
|---|---|
| "Quem guarda o estado do pedido?" | Entidade / Raiz (`Pedido`) |
| "Como transferir entre duas contas?" | Serviço de Domínio (`TransferenciaService`) |
| "Este cancelamento gera reembolso integral ou parcial?" | Política (`PoliticaReembolso`) |
| "Qual desconto aplicar para este cliente?" | Política (`PoliticaDesconto`) |

### Quando modelar uma Política?

**1. A regra de decisão tem nome no negócio**

Se especialistas dizem "política de X", modele `PoliticaX`. Isso alinha código e linguagem ubíqua.

**2. A mesma decisão aparece em vários pontos**

Se `PoliticaDesconto` é usada em `pedido.confirmar()` e em `orcamento.gerar()`, extrair evita duplicação.

**3. A regra pode mudar ou ter variantes**

Política padrão vs. VIP vs. promocional — cada uma é uma implementação substituível da mesma capacidade de decisão.

**4. A raiz ou o serviço ficaria cheio de condicionais**

```
// ❌ Raiz inchada com regras de decisão misturadas
pedido.cancelar() {
  if (cliente.ehVIP() && diasDesdeCompra < 30) { ... }
  else if (produto.ehDigital()) { ... }
  else if (promocao.ativa()) { ... }
  ...
}

// ✅ Decisão extraída para política
pedido.cancelar(politicaReembolso)
  → politicaReembolso.calcular(pedido, cliente) → Reembolso
```

**5. A decisão é reutilizável sem coordenar agregados**

Diferente do serviço de domínio, a política **não precisa** carregar e mutar múltiplos agregados — ela **avalia** e **retorna uma decisão**. Quem executa a mutação continua sendo a raiz ou o serviço.

### Anatomia de uma Política

```
PoliticaReembolso
├── calcular(pedido: Pedido, dataCancelamento: Data) → Reembolso
│   ├── avalia: tempo desde a compra
│   ├── avalia: tipo de produto (digital, físico)
│   ├── avalia: status do pedido
│   └── retorna: valor do reembolso + motivo da decisão
│
└── (sem estado persistente entre chamadas)
```

Elementos típicos:

- **Entrada:** dados de domínio necessários para decidir (pedido, cliente, período, catálogo)
- **Saída:** decisão tipada — `Reembolso`, `Desconto`, `ResultadoAprovacao`, `EstrategiaFrete`
- **Sem efeitos colaterais:** a política decide; a raiz ou o serviço **aplica** a decisão

### Onde a Política vive no fluxo?

```
                    ┌──────────────────┐
                    │  Serviço de      │
                    │  Aplicação       │
                    │  (orquestra)     │
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
     ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
     │  Serviço de │  │   Raiz do   │  │   Política  │
     │  Domínio    │  │  Agregado   │  │             │
     │ (coordena)  │  │  (protege)  │  │  (decide)   │
     └──────┬──────┘  └──────┬──────┘  └──────▲──────┘
            │                │                │
            └────────────────┴────────────────┘
                      chama política
                      para decidir
```

Fluxo típico:

1. Raiz ou serviço recebe o contexto
2. Chama a política adequada
3. Obtém a decisão
4. Aplica a decisão (mutação no agregado, rejeição com erro de negócio, etc.)

### Política e Catálogo

Na aula de Serviços de Domínio, você viu que catálogos fornecem **dados de referência**. Políticas frequentemente **consultam** catálogos para decidir:

```
PoliticaFrete
└── selecionarEstrategia(pedido, catalogoRegioes) → EstrategiaFrete
      → catalogo informa tarifas por região
      → política aplica regra: "frete grátis acima de R$ 200"
      → retorna qual estratégia usar
```

O catálogo **fornece dados**; a política **aplica a regra de negócio** sobre esses dados.

### Política vs. Especificação (preview)

Na próxima aula você verá **Especificações** — por ora, a distinção intuitiva:

| | Política | Especificação |
|---|---|---|
| **Pergunta** | "O que fazer?" / "Qual estratégia?" | "Isso satisfaz a condição?" |
| **Saída** | Decisão, valor, estratégia | Verdadeiro/falso (predicado) |
| **Exemplo** | `PoliticaReembolso.calcular()` → `Reembolso` | `PedidoElegivelParaDesconto.isSatisfiedBy(pedido)` → `true` |

Uma política pode **usar** especificações internamente para compor decisões complexas.

---

## 3. Exemplos Simples

### Exemplo 1: E-commerce — Política de Reembolso

```
PoliticaReembolsoPadrao
└── calcular(pedido, dataCancelamento) → Reembolso
      → se cancelado em até 7 dias E produto não usado: reembolso 100%
      → se cancelado entre 7 e 30 dias: reembolso 50%
      → senão: reembolso 0%

PoliticaReembolsoVIP
└── calcular(pedido, dataCancelamento) → Reembolso
      → se cancelado em até 30 dias: reembolso 100%
      → senão: reembolso 80%
```

**Uso na raiz:**

```
pedido.cancelar(politicaReembolso)
  → reembolso = politicaReembolso.calcular(this, hoje)
  → this.status = CANCELADO
  → retorna reembolso
```

A raiz **protege invariantes** (pedido cancelado não pode ser confirmado). A política **decide o valor** do reembolso.

### Exemplo 2: Biblioteca — Política de Empréstimo

Continuando o domínio que você já conhece:

```
PoliticaEmprestimo
└── podeEmprestar(usuario, exemplar) → ResultadoAprovacao
      → usuario tem multas pendentes? → negado
      → usuario atingiu limite de empréstimos? → negado
      → exemplar disponível? → negado
      → senão → aprovado
```

**Uso no serviço de domínio:**

```
EmprestimoService.registrarEmprestimo(exemplar, usuario, periodo, politicaEmprestimo)
  → resultado = politicaEmprestimo.podeEmprestar(usuario, exemplar)
  → se negado: lança ErroNegocio
  → senão: cria Emprestimo e chama exemplar.marcarComoEmprestado()
```

O serviço **coordena** os agregados. A política **decide** se a operação é permitida.

### Exemplo 3: Banco — Política de Crédito

```
PoliticaCreditoConservadora
└── avaliar(cliente, valorSolicitado) → DecisaoCredito
      → score < 600 → reprovado
      → valor > 30% da renda → reprovado
      → senão → aprovado com limite X

PoliticaCreditoPromocional
└── avaliar(cliente, valorSolicitado) → DecisaoCredito
      → regras mais flexíveis durante campanha
```

Diferentes políticas para o **mesmo tipo de decisão**, selecionadas conforme contexto (produto, campanha, perfil de risco).

---

## 4. Casos de Borda

### E se a "política" só tem uma regra trivial?

Uma regra como `valor > 0` não precisa virar política — é invariante local da raiz. Políticas fazem sentido quando a regra tem **significado de negócio nomeável** e **complexidade ou variabilidade** que justifique extração.

### Política com estado persistente?

Políticas devem ser **stateless**. Se você precisa guardar histórico de decisões, isso é responsabilidade de uma **entidade** (ex.: `AnaliseCredito` com status e justificativa), não da política em si.

### Política que muta agregados?

**Evite.** A política **decide**; a raiz ou o serviço **muta**. Se a política altera estado diretamente, ela está absorvendo responsabilidade de coordenação — provavelmente deveria ser serviço de domínio ou método da raiz.

### Múltiplas políticas encadeadas

```
pedido.confirmar(politicaDesconto, politicaFrete, politicaCredito)
  → desconto = politicaDesconto.aplicar(pedido)
  → frete = politicaFrete.selecionar(pedido, endereco)
  → credito = politicaCredito.avaliar(cliente, pedido.total)
```

Isso é válido quando cada política cobre uma **decisão distinta**. Cuidado para não criar uma cadeia opaca — documente a ordem e as dependências.

### Política em contextos diferentes

"Política de frete" no contexto de **Vendas** pode ter regras diferentes da "política de cotação" no contexto de **Logística**. Cada política pertence ao seu **contexto delimitado** — não force uma política global genérica.

### Política vs. Domain Service — quando os dois coexistem?

```
AprovacaoCreditoService.avaliarSolicitacao(solicitacao)
  → carrega Cliente, HistoricoCredito
  → decisao = politicaCredito.avaliar(cliente, valor)
  → se aprovado: cria LimiteCredito (agregado)
  → retorna resultado
```

O **serviço coordena** (múltiplos agregados, criação). A **política decide** (aprovado/reprovado, limite). Divisão clara de papéis.

---

## 5. Erros Comuns

### 1. Confundir política com serviço de domínio

```
❌ PoliticaTransferencia.transferir(contaA, contaB, valor)
   // isso coordena e muta — é serviço de domínio

✅ PoliticaLimiteTransferencia.podeTransferir(contaA, valor) → boolean
   // isso decide — é política
```

### 2. Política com nome genérico

```
❌ BusinessRule, PolicyHelper, RegraManager
✅ PoliticaReembolso, PoliticaDescontoVIP, PoliticaCancelamento
```

### 3. Colocar política na camada de aplicação

```
❌ TransferenciaUseCase {
     if (valor > 10000 && !cliente.ehVIP()) { ... }
   }

✅ TransferenciaService usa PoliticaLimiteTransferencia
```

Regras de decisão de negócio pertencem ao **domínio**.

### 4. Uma política "Deus" com dezenas de métodos

```
❌ PoliticaGeral {
     calcularDesconto(), calcularFrete(), avaliarCredito(), ...
   }

✅ PoliticaDesconto, PoliticaFrete, PoliticaCredito (separadas)
```

Uma política por **tipo de decisão** de negócio.

### 5. Política que conhece infraestrutura

```
❌ PoliticaFrete {
     httpClient.get("api.correios.com/...")
   }

✅ PoliticaFrete {
     selecionarEstrategia(pedido, catalogoTarifas)  // catálogo é porta
   }
```

### 6. Não modelar variantes quando o negócio as distingue

Se existem políticas VIP, promocional e padrão, modele **três implementações** (ou estratégias) em vez de um único método com dez parâmetros booleanos.

---

## 6. Boas Práticas

1. **Nomeie com "Política" + conceito de negócio** — `PoliticaCancelamento`, `PoliticaEmprestimo`, `PoliticaPrecificacao`.

2. **Retorne decisões tipadas** — em vez de `boolean` solto, prefira `ResultadoAprovacao`, `Reembolso`, `DecisaoCredito` com motivo e valor.

3. **Mantenha stateless** — receba contexto, decida, retorne. Sem campos mutáveis.

4. **Separe decisão de execução** — política decide; raiz ou serviço aplica.

5. **Teste isoladamente** — políticas são ideais para testes unitários: entrada de domínio, saída de decisão, sem infraestrutura.

6. **Documente variantes** — quando houver `PoliticaPadrao` e `PoliticaVIP`, registre quando cada uma é selecionada.

7. **Use o teste do especialista** — você consegue explicar a política ao negócio sem mencionar código? Se sim, o nome e a responsabilidade provavelmente estão corretos.

8. **Combine com catálogos e factories** — catálogo fornece dados; factory instancia a variante; política aplica a regra.

---

## 7. Resumo da Aula

- **Política** encapsula uma **regra de decisão de negócio** — responde "o que fazer?" ou "qual estratégia aplicar?".
- Diferente do **serviço de domínio** (que coordena e executa operações entre agregados), a política **decide** sem ser dona da operação completa.
- Diferente da **raiz** (que guarda estado e protege invariantes), a política **avalia contexto e retorna decisão** — a raiz aplica.
- Modele políticas quando o negócio nomeia a regra, há variantes substituíveis, ou condicionais começam a poluir raízes e serviços.
- Políticas são **stateless**, nomeadas com **linguagem ubíqua**, e retornam **decisões tipadas**.
- Conexão com a aula anterior: serviço de domínio **coordena**; política **decide** dentro desse fluxo (ou dentro da raiz, quando a decisão é local).

---

## 8. Exercício

Considere o domínio de um **marketplace de ingressos** para eventos:

- **Ingresso**: identificado por código, vinculado a um evento, tem tipo (inteira, meia, VIP), preço, status (disponível, reservado, vendido, cancelado)
- **Reserva**: registro temporário de ingressos selecionados por um comprador (expira em 15 minutos)
- **Compra**: confirmação da venda após pagamento
- **Comprador**: cadastro com identificação; pode ter flag `estudante` ou `idoso` para meia-entrada
- **Evento**: tem data, capacidade máxima, política de venda configurável

**Regras de negócio mencionadas pelo especialista:**

1. "Nossa **política de meia-entrada** exige comprovante de estudante ou idade acima de 60 anos."
2. "A **política de cancelamento** devolve 100% se cancelado até 48h antes do evento; depois disso, 0%."
3. "A **política de limite por comprador** permite no máximo 4 ingressos do mesmo evento por CPF."

**Tarefa:**

1. Identifique **duas políticas** que devem ser modeladas como objetos `Politica*` (não como métodos soltos na raiz). Justifique usando os critérios da aula.

2. Para cada política, descreva a **assinatura conceitual** (nome, parâmetros, tipo de retorno) — sem código de produção.

3. Indique **quem chamaria cada política** (raiz de qual agregado, ou serviço de domínio) e **em qual momento** do fluxo.

4. Escolha **uma operação** deste domínio que **não** deveria ser uma política, explicando qual objeto de domínio a absorveria e por quê.

5. Descreva **uma variante** de uma das políticas (ex.: política promocional diferente da padrão) e quando ela seria selecionada.

---

## 9. Resposta do Exercício

### 1. Duas políticas a modelar

#### `PoliticaMeiaEntrada`

**Justificativa:**
- O negócio nomeia explicitamente "política de meia-entrada"
- A decisão envolve critérios distintos (estudante, idoso) que podem evoluir ou ter variantes
- A regra é reutilizável: pode ser consultada na reserva, na compra e na validação na portaria
- Não coordena múltiplos agregados — apenas **decide** se o comprador pode adquirir ingresso meia

#### `PoliticaCancelamento`

**Justificativa:**
- O negócio nomeia "política de cancelamento"
- A decisão depende de tempo relativo ao evento — regra com variabilidade e significado de negócio
- Retorna uma **decisão tipada** (percentual de reembolso), não apenas executa a operação
- Pode ter variantes (VIP com reembolso estendido, evento cancelado pelo organizador)

**Observação sobre a terceira regra:** `PoliticaLimitePorComprador` também seria candidata válida. Escolhi as duas que o enunciado nomeia de forma mais explícita como "política de X".

### 2. Assinaturas conceituais

#### `PoliticaMeiaEntrada`

```
PoliticaMeiaEntrada
└── podeUsarMeiaEntrada(
      comprador: Comprador,
      tipoIngresso: TipoIngresso
    ) → ResultadoAprovacao
```

**Retorno:** aprovado (com motivo: estudante/idoso) ou negado (com motivo: sem elegibilidade).

#### `PoliticaCancelamento`

```
PoliticaCancelamento
└── calcularReembolso(
      compra: Compra,
      evento: Evento,
      dataCancelamento: Data
    ) → Reembolso
```

**Retorno:** valor do reembolso (0% ou 100% do valor pago) + motivo da decisão.

### 3. Quem chama e em qual momento

| Política | Chamador | Momento do fluxo |
|---|---|---|
| **`PoliticaMeiaEntrada`** | Raiz do agregado `Reserva` ou `Compra` | Ao adicionar ingresso do tipo **meia** à reserva, ou ao confirmar a compra — antes de aceitar o tipo meia |
| **`PoliticaCancelamento`** | Método `compra.cancelar()` na **raiz do agregado Compra** | No momento do cancelamento — a raiz consulta a política, obtém o `Reembolso`, aplica o cancelamento e registra o valor a devolver |

**Fluxo conceitual — meia-entrada:**

```
reserva.adicionarIngresso(ingresso, comprador, politicaMeiaEntrada)
  → se ingresso.tipo == MEIA:
       resultado = politicaMeiaEntrada.podeUsarMeiaEntrada(comprador, MEIA)
       → se negado: lança ErroNegocio("Comprador não elegível para meia-entrada")
  → reserva registra o ingresso
```

**Fluxo conceitual — cancelamento:**

```
compra.cancelar(politicaCancelamento, dataHoje)
  → reembolso = politicaCancelamento.calcularReembolso(this, evento, dataHoje)
  → this.status = CANCELADA
  → registra reembolso.valor
  → retorna reembolso
```

A raiz **protege invariantes** (compra cancelada não pode ser paga novamente). A política **decide o valor** do reembolso.

### 4. Operação que NÃO deveria ser Política

**`reserva.expirar()`** — quando os 15 minutos de reserva temporária se esgotam.

**Onde ficaria:** método na **raiz do agregado Reserva**.

**Por quê:**
- Altera apenas o agregado `Reserva` (status → expirada, libera ingressos)
- É uma **transição de estado** com invariante local, não uma regra de decisão nomeável com variantes
- Não responde "qual estratégia aplicar?" — executa um fato do ciclo de vida
- A regra "expira em 15 minutos" é invariante ou configuração do agregado, não uma política substituível

**Outro exemplo válido:** `ingresso.marcarComoVendido()` — mutação de estado na raiz do agregado Ingresso, sem decisão de negócio complexa.

### 5. Variante de política

#### `PoliticaCancelamentoVIP` (variante de `PoliticaCancelamento`)

```
PoliticaCancelamentoVIP
└── calcularReembolso(compra, evento, dataCancelamento) → Reembolso
      → se cancelado até 24h antes do evento: reembolso 100%
      → se cancelado entre 24h e 2h antes: reembolso 50%
      → senão: reembolso 0%
```

**Quando seria selecionada:**
- Quando a compra contém pelo menos um ingresso do tipo **VIP**
- Ou quando o evento está configurado com `politicaVenda = FLEXIVEL`
- A camada de aplicação (ou factory de políticas) seleciona a variante conforme o contexto da compra

**Contraste com a padrão:**

| Política | Regra |
|---|---|
| `PoliticaCancelamento` (padrão) | 100% até 48h antes; 0% depois |
| `PoliticaCancelamentoVIP` | 100% até 24h; 50% até 2h; 0% depois |

Isso demonstra o padrão de **políticas substituíveis** para o mesmo tipo de decisão.

---

## 10. Esclarecimento adicional — política seleciona algoritmo ou retorna decisão?

**Pergunta:** Uma política deve selecionar um algoritmo a ser executado? Ou ela deve retornar uma decisão do que aplicar?

### Resposta curta

Uma política **não executa** a operação. Ela **retorna uma decisão** sobre o que aplicar.

Se essa decisão envolve escolher um algoritmo ou estratégia, a política pode retornar **qual algoritmo usar** — mas quem **executa** continua sendo a raiz ou o serviço de domínio.

### A divisão de responsabilidades

```
┌─────────────┐     decide      ┌─────────────┐     executa     ┌─────────────┐
│  Política   │ ──────────────► │  Raiz ou    │ ──────────────► │  Resultado  │
│             │   "o que usar"  │  Serviço    │   "aplica"      │  no domínio │
└─────────────┘                 └─────────────┘                 └─────────────┘
```

| Papel | Responsabilidade | Exemplo |
|---|---|---|
| **Política** | Avalia contexto e **decide** | "Reembolso de 50%", "usar algoritmo promocional", "negado por falta de elegibilidade" |
| **Raiz / Serviço** | **Aplica** a decisão no agregado | `pedido.aplicarReembolso(reembolso)`, `pedido.aplicarPreco(algoritmo.calcular())` |
| **Factory** | **Instancia** a estratégia escolhida | `fabrica.criar(tipoPromocional)` |
| **Catálogo** | **Fornece dados** de referência | tarifas, tabelas de preço, regras configuráveis |

### Dois tipos de decisão que uma política pode retornar

#### 1. Decisão de resultado (mais comum)

A política retorna **o que deve acontecer**:

```
PoliticaCancelamento.calcularReembolso(compra, evento, hoje)
  → Reembolso(valor: R$ 80, percentual: 50%, motivo: "cancelado após 48h")
```

A raiz recebe e aplica:

```
compra.cancelar(politicaCancelamento)
  → reembolso = politicaCancelamento.calcularReembolso(...)
  → this.status = CANCELADA
  → this.registrarReembolso(reembolso)
```

A política **não cancela** a compra — ela diz **quanto reembolsar**.

#### 2. Decisão de estratégia (quando há algoritmos variáveis)

A política retorna **qual estratégia/algoritmo usar**:

```
PoliticaPrecificacao.selecionarEstrategia(pedido, catalogoPrecos)
  → TipoEstrategia.PROMOCIONAL
```

A raiz (ou factory) instancia e executa:

```
pedido.confirmar(politicaPrecificacao, fabricaAlgoritmos)
  → tipo = politicaPrecificacao.selecionarEstrategia(this, catalogo)
  → algoritmo = fabricaAlgoritmos.criar(tipo)
  → preco = algoritmo.calcular(this)        // execução aqui, não na política
  → this.aplicarPreco(preco)
```

Nesse caso, a política **seleciona** o algoritmo, mas **não o executa**.

### O que a política NÃO deve fazer

```
❌ PoliticaReembolso {
     calcularE pagar(compra) {
       reembolso = ...
       gatewayPagamento.estornar(reembolso)  // infraestrutura!
       compra.status = CANCELADA             // mutação!
     }
   }
```

Isso mistura três responsabilidades:
- **decisão** (política)
- **mutação de estado** (raiz)
- **efeito técnico** (infraestrutura)

### Heurística prática

Pergunte: *"A política está decidindo ou executando?"*

| Se a política... | Está certo? |
|---|---|
| Retorna `Reembolso`, `DecisaoCredito`, `TipoEstrategia` | ✅ Decidindo |
| Chama `algoritmo.calcular()` e retorna o valor calculado | ⚠️ Zona cinza — aceitável se o cálculo **é** a regra de negócio e não há mutação |
| Altera estado do agregado | ❌ Executando — deveria ser raiz ou serviço |
| Chama API, banco, fila | ❌ Infraestrutura — fora do domínio |

### Zona cinza: política que calcula

Às vezes a "decisão" **é** um valor calculado:

```
PoliticaDesconto.aplicar(pedido, cliente) → Dinheiro
  → se cliente VIP: 15% do total
  → senão: 0%
```

Aqui a política **calcula e retorna o valor** — mas **não aplica** no pedido. A raiz faz:

```
pedido.confirmar(politicaDesconto)
  → desconto = politicaDesconto.aplicar(this, cliente)
  → this.aplicarDesconto(desconto)   // mutação na raiz
```

Calcular o valor da decisão é ok. **Mutar o agregado** não é.

### Conexão com a aula de Serviços de Domínio

Fluxo já visto na aula anterior:

```
pedido.confirmar(politicaPrecificacao)
  → politica seleciona algoritmo via catálogo
  → factory instancia
  → raiz aplica o resultado
```

A evolução natural quando a complexidade cresce:

```
método na raiz com if/else
  → extrai Politica (decide)
  → se precisa de instância: Factory (cria)
  → se precisa de dados: Catálogo (fornece)
  → raiz continua sendo quem muta
```

### Resumo do esclarecimento

- Política **retorna decisão** — valor, aprovação/negativa, ou qual estratégia usar.
- Política **não executa** operações completas nem muta agregados.
- Se envolve algoritmo: política **seleciona**, factory **instancia**, raiz/serviço **executa e aplica**.
- A fronteira é: **decidir vs. fazer**. Política decide; raiz e serviço fazem.
