---
module_number: 5
lesson_in_module: 2
lesson_number: 5-2
lesson_name: Objetos de Valor
captured_date: 2026-07-11
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 2: Objetos de Valor (Value Objects)

**Progresso:** 38/129 aulas · Módulo 5 em andamento  
**Objetivo:** modelar objetos de valor corretamente.

---

## 1. Introdução

Na aula anterior, você aprendeu que **entidades** são definidas pela **identidade** — um paciente continua sendo o mesmo paciente mesmo que mude de endereço, telefone ou plano de saúde.

Mas e o **endereço** em si? Se João mora na "Rua das Flores, 123" e depois muda para "Av. Paulista, 1000", o endereço antigo **deixa de existir** como conceito relevante. Não há um "ID do endereço" que persiste — o que importa são os **valores** que compõem o endereço: rua, cidade, CEP.

Esse é o papel dos **Objetos de Valor** (Value Objects, ou VOs): representar conceitos do domínio que são **definidos pelo que carregam**, não por quem são.

Objetos de valor aparecem em praticamente todo domínio:

- **Dinheiro** (valor + moeda)
- **Endereço** (rua, cidade, CEP)
- **E-mail** (string validada)
- **CPF** (dígitos com regra de validação)
- **Período** (data início + data fim)
- **Coordenada** (latitude + longitude)

Modelar VOs corretamente traz benefícios concretos: regras de validação ficam encapsuladas, comparações ficam seguras, bugs de mutação desaparecem e o modelo expressa melhor a linguagem ubíqua do domínio.

Nesta aula você vai aprender a **reconhecer** quando um conceito é um objeto de valor e a **modelá-lo** com imutabilidade, igualdade por valor e validação própria — complementando as entidades que você já domina.

---

## 2. Teoria

### O teste fundamental: identidade ou valor?

Na aula de Entidades, você aprendeu a pergunta-chave:

> **"Se eu mudar todos os atributos deste objeto, ele ainda é a mesma coisa?"**

Para objetos de valor, a resposta é **não**:

> **"Dois objetos com os mesmos valores são intercambiáveis?"**

- Se a resposta for **sim** → provavelmente é um objeto de valor.
- Se a resposta for **não** → provavelmente é uma entidade.

### Os quatro pilares de um objeto de valor

| Pilar | O que significa | Exemplo (Dinheiro) |
|---|---|---|
| **Sem identidade** | Não tem ID próprio; é definido pelos atributos | `R$ 150,00` é `R$ 150,00`, não importa "qual instância" |
| **Imutabilidade** | Uma vez criado, não muda — para "alterar", cria-se outro | `R$ 100` + `R$ 50` = novo `R$ 150` |
| **Igualdade por valor** | Dois VOs com mesmos atributos são iguais | `Dinheiro(100, BRL)` == `Dinheiro(100, BRL)` |
| **Auto-validação** | Garante invariantes na criação | Não existe `Dinheiro(-50, BRL)` |

### Imutabilidade: por que importa?

Imagine um `Endereco` mutável:

```
// PERIGO: endereço mutável
endereco.rua = "Rua Nova"  // mudou!
```

Se duas entidades compartilham a **mesma referência** a esse endereço, mudar o endereço de uma afeta a outra silenciosamente. Esse é um dos bugs mais comuns em sistemas com modelos anêmicos.

Com imutabilidade:

```
// SEGURO: endereço imutável
novoEndereco = Endereco("Rua Nova", "SP", "01310-100")
cliente.atualizarEndereco(novoEndereco)  // substitui, não muta
```

A entidade **substitui** o VO inteiro. O antigo permanece intacto (útil para histórico, auditoria, comparação).

### Entidade vs. Objeto de Valor — lado a lado

```
Entidade: Cliente
├── id: "CLI-789"              ← identidade (imutável)
├── nome: "Maria Silva"        ← atributo mutável
└── endereco: Endereco{...}    ← VO (substituível)

Objeto de Valor: Endereco
├── rua: "Rua das Flores, 123"
├── cidade: "São Paulo"
└── cep: "01310-100"
→ Sem ID. Definido pelos 3 atributos.
→ Se qualquer atributo mudar, é OUTRO endereço.
```

### Composição: VOs dentro de entidades

Objetos de valor frequentemente **compõem** entidades. A entidade tem identidade; os VOs que ela carrega não:

```
Entidade: Pedido
├── id: "PED-042"
├── status: StatusPedido       ← VO (enum ou VO tipado)
├── enderecoEntrega: Endereco  ← VO
├── valorTotal: Dinheiro       ← VO
└── itens: List<ItemPedido>     ← cada Item pode ser VO ou entidade
```

### Quando usar VO vs. tipo primitivo?

| Situação | Use primitivo | Use VO |
|---|---|---|
| Valor sem regra de negócio | `quantidade: 3` | — |
| Valor com validação | — | `Email("user@domain.com")` |
| Valor com comportamento | — | `Dinheiro.somar(outro)` |
| Valor composto | — | `Endereco(rua, cidade, cep)` |
| Valor com significado de domínio | — | `CPF("123.456.789-00")` |

A regra prática de Evans: se o conceito tem **regras, validações ou comportamento** no domínio, merece ser um VO — não uma `string` ou `int` soltos.

---

## 3. Exemplos Simples

### Exemplo 1: Dinheiro

```
Dinheiro
├── valor: 150.00
├── moeda: BRL

Comportamentos:
  somar(outro: Dinheiro) → Dinheiro
  subtrair(outro: Dinheiro) → Dinheiro
  ehMaiorQue(outro: Dinheiro) → boolean

Invariantes:
  - valor >= 0
  - moeda obrigatória
  - operações só entre mesma moeda
```

Por que não usar `float`?

- `0.1 + 0.2 ≠ 0.3` em ponto flutuante
- Não há conceito de moeda
- Não há proteção contra valores negativos
- Regras de arredondamento ficam espalhadas

### Exemplo 2: E-mail

```
Email
├── endereco: "maria@empresa.com"

Invariantes (na criação):
  - formato válido (contém @, domínio, etc.)
  - não vazio
  - normalizado (lowercase)

Comportamentos:
  dominio() → "empresa.com"
  ehCorporativo() → boolean
```

Um `string email` no modelo não impede `email = "nao-e-email"`. O VO **rejeita** valores inválidos na criação.

### Exemplo 3: Período de datas

```
Periodo
├── inicio: 2026-07-01
├── fim: 2026-07-31

Invariantes:
  - inicio <= fim
  - ambas as datas obrigatórias

Comportamentos:
  contem(data) → boolean
  sobrepoe(outro: Periodo) → boolean
  duracaoEmDias() → int
```

Dois períodos `01/07–31/07` são **iguais** — não importa "qual instância" você criou.

### Exemplo 4: Endereço com comportamento

```
Endereco
├── logradouro: "Av. Paulista"
├── numero: "1000"
├── cidade: "São Paulo"
├── estado: "SP"
├── cep: "01310-100"

Comportamentos:
  cepFormatado() → "01310-100"
  mesmoEstado(outro: Endereco) → boolean

Invariantes:
  - CEP com 8 dígitos
  - estado com 2 letras
```

---

## 4. Casos de Borda

### VO que parece entidade

Um **número de CPF** parece ter "identidade" — afinal, cada CPF é único. Mas no modelo de domínio, CPF é um **valor**: dois objetos `CPF("123.456.789-00")` são intercambiáveis. O CPF não tem ciclo de vida próprio; ele descreve algo sobre uma pessoa (entidade).

### VO vs. entidade com ID externo

Um **código de barras de produto** pode parecer um identificador, mas se o domínio trata o código como atributo descritivo (não rastreia o ciclo de vida do código em si), modelar como VO é adequado. Se o sistema rastreia histórico, movimentação e estado do código, aí sim pode ser entidade.

### VOs aninhados

VOs podem conter outros VOs:

```
Endereco
├── logradouro: Logradouro    ← VO
├── cep: CEP                  ← VO
└── coordenada: Coordenada    ← VO (opcional)
```

A imutabilidade se propaga: para mudar o CEP, você cria um **novo** `Endereco` inteiro.

### Coleções de VOs

Uma lista de `ItemPedido` pode conter VOs. Cuidado: se os itens precisam de identidade (para rastrear devolução parcial, por exemplo), cada item pode ser uma **entidade** dentro do agregado — assunto de aulas futuras.

### Null vs. VO opcional

Evite `endereco: Endereco | null`. Prefira:

- Tornar o VO obrigatório na entidade (com validação)
- Usar um VO explícito como `EnderecoVazio` ou `EnderecoNaoInformado` quando o domínio distingue "não informado" de "informado"

### Igualdade com precisão numérica

`Dinheiro(10.00, BRL)` e `Dinheiro(10.001, BRL)` — são iguais? Depende da regra de arredondamento do domínio. O VO deve encapsular essa decisão, não deixá-la para quem compara.

---

## 5. Erros Comuns

### 1. Tratar VO como entidade (dar ID a tudo)

```
// ERRADO
Endereco
├── id: "END-001"    ← endereço não precisa de ID!
├── rua: "..."
```

Se você precisa rastrear histórico de endereços, o histórico pertence à **entidade** (ex.: `Cliente`), não ao VO.

### 2. VOs mutáveis

```
// ERRADO
endereco.setCep("01310-200")  // mutação silenciosa
```

Sempre crie um novo VO para representar um novo valor.

### 3. Usar primitivos para conceitos com regras

```
// ERRADO
cliente.email = "nao-e-um-email-valido"  // aceita qualquer string

// CERTO
cliente.email = Email("maria@empresa.com")  // valida na criação
```

### 4. Comparar VOs por referência

```
// ERRADO (em linguagens com comparação por referência)
endereco1 == endereco2  // false, mesmo com mesmos valores

// CERTO
endereco1.equals(endereco2)  // true, compara por valor
```

### 5. Colocar comportamento de entidade no VO

Um VO **não** deve depender de infraestrutura, acessar repositórios ou coordenar outros agregados. Se a operação envolve múltiplas entidades, provavelmente é um **serviço de domínio** (aula futura).

### 6. Criar VOs para tudo

Nem todo atributo merece um VO. `quantidade: 3` em um item de pedido provavelmente é um inteiro simples. Criar `Quantidade(3)` sem regras adicionais é over-engineering.

---

## 6. Boas Práticas

1. **Torne VOs imutáveis por padrão** — construtor/factory valida; nenhum setter exposto.

2. **Implemente igualdade por valor** — dois VOs com mesmos atributos devem ser intercambiáveis.

3. **Valide na criação** — um VO inválido não deve existir. Falhe cedo, falhe claro.

4. **Dê nomes da linguagem ubíqua** — `Dinheiro`, `Endereco`, `CPF`, não `MoneyDTO` ou `AddressData`.

5. **Encapsule comportamento relacionado** — `Dinheiro.somar()`, `Periodo.contem()`, `Email.dominio()`.

6. **Prefira composição** — VOs dentro de VOs, VOs dentro de entidades. Evite herança entre VOs.

7. **Mantenha VOs pequenos e focados** — um VO com 15 atributos pode precisar ser dividido.

8. **Use factories quando a criação for complexa** — `Dinheiro.deCentavos(15000)` ou `Endereco.deCep("01310100")`.

---

## 7. Resumo da Aula

- **Objetos de valor** representam conceitos definidos pelos **atributos**, não por identidade.
- São **imutáveis**: para "mudar", substitui-se o objeto inteiro.
- Dois VOs com os mesmos valores são **iguais e intercambiáveis**.
- Validam **invariantes na criação** — um VO inválido não deve existir.
- Vivem **dentro de entidades** (e de outros VOs), enriquecendo o modelo sem adicionar complexidade de identidade.
- Use VOs quando o conceito tem **regras, validações ou comportamento** — não para todo atributo simples.
- O par **Entidade + VO** é a base para agregados, que veremos nas próximas aulas.

---

## 8. Exercício

Considere um sistema de **reserva de hotel**. O domínio tem os seguintes conceitos mencionados por um especialista:

> "O hóspede faz uma reserva informando o período de estadia, o tipo de quarto desejado e o número de adultos e crianças. O preço da diária varia conforme a temporada. O hotel registra o CPF do hóspede responsável pela reserva."

**Sua tarefa:**

1. Liste quais desses conceitos são **entidades** e quais são **objetos de valor**, justificando cada classificação com o teste de identidade vs. valor.
2. Para cada objeto de valor identificado, defina:
   - os atributos que o compõem
   - pelo menos uma invariante (regra que deve sempre valer)
   - pelo menos um comportamento que faz sentido no domínio
3. Identifique **um** conceito que poderia gerar dúvida entre entidade e VO, e explique como você decidiria.

*Não é necessário escrever código — trabalhe com o modelo conceitual.*

---

## Resposta do Exercício

### 1. Classificação: Entidades vs. Objetos de Valor

| Conceito | Classificação | Justificativa |
|---|---|---|
| **Hóspede** | ✅ Entidade | Cada hóspede tem cadastro único, histórico de estadias e ciclo de vida. Muda nome, telefone e endereço, mas continua sendo o mesmo hóspede. Duas pessoas com o mesmo nome são hóspedes diferentes. |
| **Reserva** | ✅ Entidade | Cada reserva tem código único, estados (pendente → confirmada → check-in → cancelada) e histórico próprio. Duas reservas com mesmas datas, mesmo hóspede e mesmo quarto são reservas **diferentes**. |
| **Período de estadia** | ❌ Objeto de Valor | Definido inteiramente por check-in e check-out. Se qualquer data mudar, é **outro** período. Não tem ID nem ciclo de vida independente — compõe a Reserva. |
| **Tipo de quarto** | ❌ Objeto de Valor | "Standard", "Luxo", "Suíte" são categorias intercambiáveis. Dois "Luxo" são iguais. Sem ciclo de vida individual — é referência de catálogo (aula futura). |
| **Número de adultos e crianças** | ❌ Objeto de Valor | Representa uma configuração de ocupação (`2 adultos, 1 criança`). Se os números mudam, é outra configuração. Não há identidade — o que importa é a combinação de valores. |
| **Preço da diária (com temporada)** | ❌ Objeto de Valor | Um preço é definido por valor monetário + contexto de temporada. `R$ 350,00` na alta temporada é intercambiável com outro `R$ 350,00` na mesma temporada. Sem ciclo de vida próprio. |
| **CPF do hóspede responsável** | ❌ Objeto de Valor | Apesar de ser único na vida real, no modelo de domínio o CPF **descreve** o hóspede — não tem ciclo de vida próprio. Dois objetos `CPF("123.456.789-00")` são intercambiáveis. A **pessoa** (Hóspede) é a entidade. |

---

### 2. Detalhamento dos Objetos de Valor

#### PeriodoEstadia

| Aspecto | Detalhe |
|---|---|
| **Atributos** | `dataCheckIn`, `dataCheckOut` |
| **Invariante** | `dataCheckIn` deve ser anterior a `dataCheckOut`; ambas obrigatórias |
| **Comportamento** | `duracaoEmNoites()` → calcula número de noites; `contem(data)` → verifica se uma data está dentro do período |

```
PeriodoEstadia(10/07/2026, 15/07/2026)
  duracaoEmNoites() → 5
  contem(12/07/2026) → true
```

#### TipoQuarto

| Aspecto | Detalhe |
|---|---|
| **Atributos** | `nome` (Standard, Luxo, Suíte), `capacidadeMaxima` |
| **Invariante** | Nome deve ser um dos tipos válidos do catálogo do hotel; capacidade > 0 |
| **Comportamento** | `acomoda(ocupacao)` → verifica se a configuração de hóspedes cabe no tipo de quarto |

```
TipoQuarto("Luxo", capacidadeMaxima: 3)
  acomoda(Ocupacao(2 adultos, 1 criança)) → true
  acomoda(Ocupacao(3 adultos, 1 criança)) → false
```

#### Ocupacao

| Aspecto | Detalhe |
|---|---|
| **Atributos** | `adultos`, `criancas` |
| **Invariante** | `adultos >= 1` (reserva precisa de pelo menos um adulto responsável); `criancas >= 0`; total não pode exceder capacidade do quarto |
| **Comportamento** | `totalHospedes()` → soma adultos + crianças; `incluiCriancas()` → boolean |

```
Ocupacao(adultos: 2, criancas: 1)
  totalHospedes() → 3
  incluiCriancas() → true
```

#### PrecoDiaria

| Aspecto | Detalhe |
|---|---|
| **Atributos** | `valor` (Dinheiro), `temporada` (Alta, Baixa, Feriado) |
| **Invariante** | Valor deve ser positivo; temporada deve ser uma das válidas no calendário do hotel |
| **Comportamento** | `aplicarDesconto(percentual)` → retorna **novo** PrecoDiaria (imutável); `ehAltaTemporada()` → boolean |

```
PrecoDiaria(Dinheiro(350.00, BRL), temporada: ALTA)
  ehAltaTemporada() → true
  aplicarDesconto(10%) → PrecoDiaria(Dinheiro(315.00, BRL), temporada: ALTA)
```

Note que `Dinheiro` é um VO aninhado dentro de `PrecoDiaria` — composição de VOs.

#### CPF

| Aspecto | Detalhe |
|---|---|
| **Atributos** | `numero` (11 dígitos) |
| **Invariante** | Formato válido (11 dígitos); dígitos verificadores corretos; não pode ser sequência inválida (ex.: 000.000.000-00) |
| **Comportamento** | `formatado()` → retorna "123.456.789-00"; `mascarado()` → retorna "***.***.***-00" para exibição |

```
CPF("12345678900")
  formatado() → "123.456.789-00"
  mascarado() → "***.***.***-00"
```

---

### 3. Conceito ambíguo: Tipo de Quarto — VO ou Entidade?

**A dúvida:** "Luxo" parece único no catálogo do hotel. O hotel poderia rastrear histórico de preços, disponibilidade e reformas por tipo. Isso não sugere entidade?

**Como decidir:**

| Pergunta | Se SIM → Entidade | Se NÃO → VO / Catálogo |
|---|---|---|
| O domínio rastreia o **ciclo de vida** do tipo individualmente? (ex.: "o tipo Luxo foi desativado em 2025") | ✅ | ❌ |
| Regras de negócio dependem do **histórico** do tipo? (ex.: "tipos criados antes de 2020 têm regra diferente") | ✅ | ❌ |
| Duas instâncias com os mesmos atributos são **intercambiáveis**? | ❌ | ✅ |
| O tipo é apenas uma **categoria de referência** usada em reservas? | ❌ | ✅ |

**Decisão para este exercício:** No contexto descrito pelo especialista, "tipo de quarto" é uma **categoria de referência** usada na reserva — sem menção a ciclo de vida ou histórico do tipo. Portanto, modelamos como **objeto de valor** (ou entrada de catálogo, aula futura).

Se, em uma conversa posterior, o especialista dissesse: *"Precisamos rastrear quando cada tipo foi criado, reformado ou descontinuado"*, aí sim `TipoQuarto` evoluiria para **entidade** com identidade e ciclo de vida próprio.

---

### Modelo conceitual resultante

```
Entidade: Reserva
├── id: "RES-2026-0089"
├── hospede: Hospede (entidade, referência por ID)
├── periodo: PeriodoEstadia (VO)
├── tipoQuarto: TipoQuarto (VO)
├── ocupacao: Ocupacao (VO)
├── precoDiaria: PrecoDiaria (VO)
└── cpfResponsavel: CPF (VO)

Entidade: Hospede
├── id: "HOS-042"
├── nome: "Maria Silva"
├── cpf: CPF (VO)
└── ...
```

A **Reserva** (entidade) **compõe** múltiplos objetos de valor. Para alterar o período de estadia, substitui-se o `PeriodoEstadia` inteiro — a identidade da reserva permanece a mesma.
