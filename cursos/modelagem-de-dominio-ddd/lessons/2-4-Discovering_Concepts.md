---
module_number: 2
lesson_in_module: 4
lesson_number: 2-4
lesson_name: Discovering Concepts
captured_date: 2026-07-04
course: modelagem-de-dominio-ddd
---

# 📘 Aula: Descobrindo Conceitos (Discovering Concepts)

**Módulo 2 — Knowledge Crunching**

---

## 1. Introdução

### O que você vai aprender

Nesta aula, você vai aprender como extrair conceitos candidatos a partir de conversas, documentos e outras fontes de conhecimento do domínio. Você entenderá o que é um "conceito" no contexto de modelagem de domínio e como identificá-los e listá-los de forma sistemática.

### Por que isso é importante

Você já aprendeu como fazer as perguntas certas. Mas fazer perguntas é apenas metade do trabalho — você também precisa capturar o que volta. Respostas brutas de especialistas de domínio são bagunçadas: elas contêm opiniões, histórias, exemplos, exceções e ruído. Seu trabalho é filtrar esse ruído e extrair os **conceitos** — os blocos de construção do seu modelo de domínio. Sem essa habilidade, você terá ótimas entrevistas, mas nada concreto para modelar.

### Onde será útil

- Após cada entrevista ou sessão de descoberta
- Ao ler documentos do domínio (regulamentações, especificações, manuais)
- Ao analisar sistemas existentes ou bases de código
- Como base para construir seu glossário de Linguagem Ubíqua
- Como entrada para cartões CRC, diagramas de classes e sessões de Event Storming

---

## 2. Teoria

### O que é um "conceito"?

Um **conceito** é uma representação mental de algo que existe no domínio. É uma ideia, uma coisa, um processo ou uma regra sobre a qual os especialistas de domínio falam naturalmente.

Conceitos têm três partes essenciais:

| Parte | Descrição | Exemplo (E-commerce) |
|-------|-----------|---------------------|
| **Nome** | O termo usado para se referir ao conceito | `Pedido` |
| **Intenção** | O que o conceito significa | Uma solicitação de um cliente para comprar produtos |
| **Extensão** | Quais instâncias se enquadram nele | Pedido #1234, Pedido #5678 |

Nem todo substantivo em uma conversa é um conceito. Um conceito precisa ser **relevante** para o domínio — ele deve carregar significado que importa para o software que você está construindo.

### Onde os conceitos se escondem

Os conceitos aparecem de várias formas:

- **Substantivos** — "cliente", "fatura", "produto", "remessa"
- **Verbos/verbos nominalizados** — "pagamento", "cancelamento", "aprovação", "devolução"
- **Adjetivos que implicam categorias** — "cliente premium", "pedido vencido", "usuário bloqueado"
- **Regras expressas como afirmações** — "um pedido só pode ser cancelado em até 24 horas" → conceito: `PoliticaDeCancelamento`
- **Processos ou etapas** — "nós verificamos o estoque, depois reservamos o item" → conceito: `ReservaDeEstoque`

### A mentalidade de descoberta

Ao descobrir conceitos, você deve:

1. **Ouvir por repetição** — se um especialista diz a mesma palavra muitas vezes, provavelmente é importante
2. **Observar a emoção** — se um especialista se anima com algo, provavelmente é um conceito central
3. **Notar explicações** — quando um especialista para para explicar um termo, esse termo é um conceito
4. **Detectar discordâncias** — se dois especialistas usam a mesma palavra de forma diferente, você encontrou uma ambiguidade (e pelo menos um conceito)
5. **Procurar por fronteiras** — "isso é diferente daquilo" sinaliza separação de conceitos

### O Processo de Descoberta de Conceitos

```
Informação Bruta (entrevistas, documentos, anotações)
        │
        ▼
   Passo 1: Extrair candidatos (substantivos, verbos, termos nomeados)
        │
        ▼
   Passo 2: Filtrar por relevância ao domínio
        │
        ▼
   Passo 3: Nomear cada conceito
        │
        ▼
   Passo 4: Escrever uma breve intenção (1-2 frases)
        │
        ▼
   Passo 5: Listar instâncias ou exemplos conhecidos
        │
        ▼
   Passo 6: Agrupar conceitos relacionados
```

Este é um processo iterativo. Você refinará esses conceitos mais tarde (na aula "Refinando Conceitos").

---

## 3. Exemplos Simples

### Exemplo 1: Sistema de Biblioteca

Imagine que você entrevista um bibliotecário. Aqui está o que ele diz:

> "Quando um membro quer pegar um livro emprestado, ele traz o livro até o balcão. Eu verifico se ele tem algum item em atraso. Se estiver tudo certo, eu escaneio o livro e o cartão do membro, e o empréstimo é registrado. O membro pode ficar com o livro por 14 dias. Depois disso, há uma multa de R$0,50 por dia."

**Conceitos candidatos extraídos:**

| Conceito | Por que é um conceito |
|----------|----------------------|
| `Membro` | Uma pessoa que pega livros emprestados; mencionado repetidamente |
| `Livro` | O item sendo emprestado; central para o domínio |
| `Emprestimo` | O ato de pegar emprestado; tem regras (14 dias) |
| `ItemEmAtraso` | Um empréstimo passado da data de devolução; dispara uma verificação |
| `Multa` | Uma penalidade por devolução atrasada; tem uma taxa (R$0,50/dia) |
| `DataDeDevolucao` | A data em que o livro deve ser devolvido; define "em atraso" |

### Exemplo 2: Aplicativo de Delivery de Comida

De uma conversa com um dono de restaurante:

> "Quando um cliente faz um pedido, nós recebemos uma notificação na cozinha. Nós preparamos a comida, marcamos como pronta, e então um entregador pega o pedido. O cliente pode rastrear a localização do entregador. Se o pedido demorar mais de 45 minutos, nós oferecemos um desconto no próximo pedido."

**Conceitos candidatos extraídos:**

| Conceito | Por que é um conceito |
|----------|----------------------|
| `Cliente` | Quem faz o pedido |
| `Pedido` | A transação central |
| `NotificacaoCozinha` | Como o restaurante é alertado |
| `StatusDoPedido` | "pronto" é um status; implica um ciclo de vida |
| `Entregador` | Responsável pela entrega |
| `RastreamentoEntrega` | Cliente acompanha o entregador |
| `CompensacaoAtraso` | Desconto oferecido após 45 min |

---

## 4. Casos de Fronteira (Edge Cases)

### 1. Conceitos que são verbos, não substantivos

Alguns conceitos importantes não parecem coisas — parecem ações. Por exemplo:

- "Nós **aprovamos** o empréstimo após verificação de crédito" → conceito: `AprovacaoDeEmprestimo`
- "O sistema **recalcula** o prêmio anualmente" → conceito: `RecalculoDePremio`

**Como lidar:** Nominalize o verbo (transforme-o em algo com forma de substantivo). Pergunte: "Essa ação é importante o suficiente para ter suas próprias regras, dados ou ciclo de vida?" Se sim, é um conceito.

### 2. Conceitos implícitos

Às vezes, especialistas não nomeiam um conceito diretamente, mas ele está implícito em seu comportamento:

> "Nós não deixamos clientes pedirem mais de R$1.000 sem aprovação do gerente."

O conceito `LimiteDePedido` ou `LimiarDeGasto` está implícito. O especialista não disse a palavra, mas a regra existe.

**Como lidar:** Pergunte explicitamente: "Existe um nome para esse limite?" ou "Como vocês se referem a essa regra?" Se eles não tiverem um nome, talvez você precise inventar um (mas valide com eles).

### 3. Termos sobrecarregados (overloaded)

A mesma palavra pode se referir a conceitos diferentes em contextos diferentes:

- "Política" em seguros pode significar: um contrato, uma regra ou um procedimento
- "Conta" em bancos pode significar: conta corrente, relacionamento com cliente ou lançamento contábil

**Como lidar:** Documente a ambiguidade. Anote qual contexto usa qual significado. Isso será resolvido quando você definir Bounded Contexts mais tarde.

### 4. Conceitos que são realmente atributos

Nem todo substantivo é um conceito completo. Às vezes, um substantivo é apenas um atributo de outro conceito:

- "Cor" de um produto → provavelmente um atributo, não um conceito
- "Email" de um cliente → provavelmente um atributo

**Como lidar:** Pergunte: "Essa coisa tem seu próprio comportamento, regras ou ciclo de vida?" Se for apenas um dado, é um atributo. Se tiver suas próprias regras, pode ser um Value Object (veremos isso mais tarde).

---

## 5. Erros Comuns

### Erro 1: Anotar todo substantivo

Iniciantes frequentemente listam todos os substantivos que ouvem. Isso cria ruído e enterra os conceitos importantes.

**Como evitar:** Filtre por relevância ao domínio. Pergunte: "Se eu removesse isso do modelo, o domínio ainda funcionaria?" Se sim, provavelmente não é um conceito central.

### Erro 2: Confundir termos técnicos com conceitos de domínio

"Banco de dados", "API", "endpoint", "microsserviço" — estes são técnicos, não conceitos de domínio. A menos que você esteja modelando infraestrutura de software, ignore-os.

**Como evitar:** Se o termo não fizer sentido para um especialista de domínio, provavelmente é técnico. Mantenha sua lista de conceitos na linguagem do negócio.

### Erro 3: Parar no óbvio

Você encontra "Cliente", "Pedido", "Produto" e acha que terminou. Mas os conceitos mais valiosos são frequentemente menos óbvios: "VerificacaoDeCredito", "AlertaDeFraude", "JanelaDeEnvio", "AutorizacaoDeDevolucao".

**Como evitar:** Continue cavando. Pergunte "o que acontece quando...", "e se...", "quem decide...", "quais regras se aplicam aqui?"

### Erro 4: Nomes de conceito vagos

| ❌ Vago | ✅ Específico |
|---------|--------------|
| `Item` | `ItemDeLinha`, `ItemDeEstoque`, `ItemDeCardapio` |
| `Info` | `InfoDoCliente`, `InfoDeEnvio`, `InfoDePagamento` |
| `Dados` | `DadosDoPedido`, `DadosDoUsuario`, `DadosDaTransacao` |

**Como evitar:** Use o termo exato que o especialista de domínio usa. Se eles dizem "item de linha", não encurte para "item".

---

## 6. Melhores Práticas

### 1. Mantenha uma lista de conceitos em execução

Durante as entrevistas, mantenha um documento separado (ou seção) chamado "Conceitos Candidatos". Adicione a ele em tempo real. Não espere até depois da entrevista — você perderá contexto.

### 2. Use as palavras do especialista

Ao nomear um conceito, use o termo exato que o especialista usou. Se ele disser "booking", não renomeie para "reserva" porque você acha que soa melhor. A linguagem do especialista é a fonte da verdade.

### 3. Um conceito, um cartão

Use um formato simples para cada conceito:

```
Conceito: [Nome]
Intenção: [Definição de 1-2 frases]
Fonte: [Onde você encontrou isso?]
Relacionado: [Outros conceitos aos quais se conecta]
```

### 4. Quantidade sobre qualidade (no início)

Na fase de descoberta, é melhor listar 50 candidatos e descartar 30 depois do que listar apenas 10 e perder importantes. Você refinará mais tarde.

### 5. Envolva múltiplos especialistas

Especialistas diferentes têm perspectivas diferentes. Um caixa, um gerente e um contador destacarão conceitos diferentes. Valide cruzadamente sua lista com pelo menos dois especialistas.

### 6. Procure por clusters de conceitos

Conceitos relacionados tendem a se agrupar. Por exemplo:

```
Pedido → ItemDeLinha → Produto → Estoque → Fornecedor
```

Esses clusters frequentemente se tornam Agregados ou Bounded Contexts mais tarde.

---

## 7. Resumo da Aula

- Um **conceito** é uma ideia significativa no domínio, com nome, intenção e extensão
- Conceitos se escondem em **substantivos, verbos, regras e suposições implícitas**
- O processo de descoberta é: **extrair → filtrar → nomear → definir → agrupar**
- Nem todo substantivo é um conceito — filtre por **relevância ao domínio**
- Use as **próprias palavras do especialista** para nomes de conceitos
- Mantenha uma **lista em execução** durante as entrevistas
- **Quantidade primeiro, qualidade depois** — você refinará em aulas futuras
- Cuidado com **termos sobrecarregados, conceitos implícitos e ruído técnico**

---

## 8. Exercício

### Contexto

Você está modelando um domínio de **transporte por aplicativo** (como Uber ou 99). Você entrevista um motorista, e ele diz:

> "Quando eu fico online, começo a receber solicitações de corrida. Cada solicitação mostra o nome do passageiro, o local de embarque e a tarifa estimada. Eu posso aceitar ou recusar. Se eu aceitar, dirijo até o local de embarque, espero até 5 minutos, e então inicio a viagem. Durante a viagem, o aplicativo mostra a rota. Quando chegamos, o passageiro pode me avaliar. Eu recebo pagamento semanalmente, menos a taxa da plataforma. Se um passageiro cancelar depois que eu já cheguei, eu recebo uma taxa de cancelamento."

### Resposta do Exercício

#### 13 Conceitos Candidatos

| # | Conceito | Intenção |
|---|----------|----------|
| 1 | `Motorista` | Pessoa que dirige e oferece corridas pela plataforma |
| 2 | `Passageiro` | Pessoa que solicita e utiliza as corridas |
| 3 | `SolicitacaoDeCorrida` | Pedido de corrida feito por um passageiro, contendo nome, local de embarque e tarifa estimada |
| 4 | `LocalDeEmbarque` | Endereço ou ponto de partida definido na solicitação de corrida |
| 5 | `TarifaEstimada` | Valor previsto da corrida exibido antes da aceitação |
| 6 | `Corrida` | Viagem realizada do embarque ao destino após o motorista aceitar a solicitação |
| 7 | `Rota` | Caminho exibido pelo aplicativo durante a viagem |
| 8 | `Avaliacao` | Nota ou feedback dado pelo passageiro ao final da corrida |
| 9 | `PagamentoSemanal` | Recebimento do valor das corridas realizado semanalmente |
| 10 | `TaxaDaPlataforma` | Percentual ou valor retido pela plataforma sobre cada corrida |
| 11 | `Cancelamento` | Ação de um passageiro desistir da corrida |
| 12 | `TaxaDeCancelamento` | Valor pago ao motorista quando o passageiro cancela após o motorista já ter chegado |
| 13 | `TempoDeEspera` | Período de até 5 minutos que o motorista aguarda o passageiro no local de embarque |

#### Conceito Implícito

**`DisponibilidadeDoMotorista`** — O motorista disse "quando eu fico online", o que implica um conceito de estado de disponibilidade. O motorista pode estar `online` (disponível para receber solicitações) ou `offline` (indisponível). Esse conceito não foi nomeado diretamente, mas é fundamental para o funcionamento do sistema.

#### Termo Potencialmente Sobrecarregado

**`Taxa`** — Esta palavra aparece em dois contextos diferentes com significados distintos:

1. **Taxa da Plataforma** — valor descontado do pagamento do motorista (comissão)
2. **Taxa de Cancelamento** — valor pago *ao* motorista quando o passageiro cancela

São dois conceitos diferentes que usam a mesma palavra "taxa", o que pode causar confusão se não for desambiguado.