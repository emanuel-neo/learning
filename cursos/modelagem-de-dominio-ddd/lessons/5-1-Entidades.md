---
module_number: 5
lesson_in_module: 1
lesson_number: 5-1
lesson_name: Entidades
captured_date: 2026-07-10
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 1: Entidades (Entities)

**Progresso:** 37/129 aulas · início do Módulo 5  
**Objetivo:** reconhecer e modelar entidades.

---

## 1. Introdução

Você concluiu o Módulo 4 com um kit sólido de análise orientada a objetos: responsabilidades, coesão, acoplamento, padrões GRASP e design para mudança. Até aqui, você aprendeu a **analisar conceitos** e a **distribuir responsabilidades** entre objetos.

Agora entramos no Módulo 5 — **Descobrindo Objetos de Domínio**. É aqui que os conceitos abstratos do domínio ganham forma concreta no modelo: entidades, objetos de valor, agregados, serviços, eventos e muito mais.

A primeira peça desse quebra-cabeça é a **Entidade**.

Uma entidade é um objeto de domínio definido pela sua **identidade**, não pelos seus atributos. Dois objetos podem ter exatamente os mesmos dados e ainda assim serem entidades **diferentes** — porque cada um tem uma identidade única e um ciclo de vida próprio.

Pense em um **paciente** em um hospital. Se João muda de endereço, de plano de saúde ou de telefone, ele continua sendo o **mesmo paciente**. O que o define não é o endereço atual, mas o fato de ser *aquele* paciente — com um prontuário, um histórico e uma identidade que persiste ao longo do tempo.

Isso importa porque muitos sistemas confundem "registro no banco" com "conceito de domínio". Tratar tudo como dado mutável leva a modelos anêmicos, regras espalhadas e bugs sutis de identidade (como duplicar clientes ou perder histórico).

Nesta aula você vai aprender a **reconhecer** quando um conceito é uma entidade e a **modelá-la** com identidade, ciclo de vida e comportamento — preparando o terreno para objetos de valor, agregados e os demais building blocks do DDD.

---

## 2. Teoria

### O que define uma entidade?

Eric Evans define entidade como um objeto que é **primariamente distinguível por um identificador contínuo**, e não pelos atributos que carrega.

A pergunta-chave para identificar uma entidade é:

> **"Se eu mudar todos os atributos deste objeto, ele ainda é a mesma coisa?"**

- Se a resposta for **sim** → provavelmente é uma entidade.
- Se a resposta for **não** → provavelmente é um objeto de valor (assunto da próxima aula).

### Os três pilares de uma entidade

| Pilar | O que significa | Exemplo (Pedido) |
|---|---|---|
| **Identidade** | Um identificador único e persistente | `pedidoId: "PED-2026-0042"` |
| **Ciclo de vida** | Nasce, muda de estado e pode ser encerrado | Criado → Confirmado → Enviado → Entregue |
| **Continuidade** | Permanece a mesma coisa apesar de mudanças nos atributos | O pedido #42 continua sendo o #42 mesmo se o endereço de entrega mudar |

### Identidade vs. atributos

```
Entidade: Cliente
├── id: "CLI-789"          ← identidade (imutável, única)
├── nome: "Maria Silva"    ← atributo (pode mudar)
├── email: "maria@..."     ← atributo (pode mudar)
└── endereco: {...}        ← atributo (pode mudar)

Maria muda de nome para "Maria Santos".
Maria muda de email.
Maria muda de endereço.

→ Continua sendo CLI-789. Mesma entidade.
```

Compare com um **objeto de valor** (antecipando a próxima aula):

```
Objeto de Valor: Endereco
├── rua: "Rua das Flores, 123"
├── cidade: "São Paulo"
└── cep: "01310-100"

Se qualquer atributo mudar → é OUTRO endereço.
Não tem identidade própria. É definido pelo que contém.
```

### Como identificar entidades na prática

Use estas perguntas durante a descoberta de domínio (Módulos 2 e 3):

1. **O especialista rastreia isso ao longo do tempo?**  
   *"Esse pedido, esse contrato, esse paciente"* → sinal de entidade.

2. **Existem regras que dependem do histórico?**  
   *"Um cliente que já teve 3 devoluções não pode comprar sem análise"* → precisa de identidade persistente.

3. **Duas instâncias com os mesmos dados são a mesma coisa?**  
   Dois endereços iguais são intercambiáveis. Dois pedidos com os mesmos itens **não** são o mesmo pedido.

4. **O conceito tem estados com transições significativas?**  
   Pedido: Rascunho → Confirmado → Cancelado. Isso é ciclo de vida de entidade.

### Entidade rica vs. entidade anêmica

Uma entidade **rica** encapsula comportamento e invariantes:

```
Pedido (entidade rica)
├── confirmar()        → valida pré-condições, muda estado
├── adicionarItem()    → verifica se pedido ainda é editável
├── cancelar()         → aplica regra de cancelamento
└── calcularTotal()    → deriva valor dos itens
```

Uma entidade **anêmica** é só um saco de dados:

```
Pedido (anêmica)
├── id, status, itens, total
└── (toda lógica fica em PedidoService, PedidoValidator, etc.)
```

Nos Módulos 3 e 4 você já aprendeu a atribuir responsabilidades e comportamentos aos conceitos. Entidades são o lugar natural para colocar essa lógica.

### Identificador: como escolher?

| Tipo | Quando usar | Exemplo |
|---|---|---|
| **Surrogate ID** (gerado pelo sistema) | Maioria dos casos | UUID, sequência numérica |
| **Natural Key** (do domínio) | Quando o domínio já tem identificador único e estável | CPF, ISBN, número de contrato |
| **Composta** | Quando nenhum atributo sozinho identifica, mas a combinação sim | (país + número de passaporte) |

Regra prática: prefira **surrogate ID** internamente, mas mantenha **natural keys** como atributos quando o domínio exige (validação, integração, busca).

### Comparação de igualdade

Entidades se comparam por **identidade**, não por atributos:

```
clienteA.id == clienteB.id  →  são o mesmo cliente (true)
clienteA.nome == clienteB.nome  →  irrelevante para igualdade
```

Objetos de valor se comparam por **valor** (todos os atributos). Essa distinção é fundamental e será aprofundada na próxima aula.

---

## 3. Exemplos Simples

### Exemplo 1: Biblioteca

**Domínio:** sistema de empréstimo de livros.

| Conceito | É entidade? | Por quê? |
|---|---|---|
| **Livro** (exemplar físico) | ✅ Sim | Cada exemplar tem código de barras único. Dois exemplares do mesmo título são livros diferentes. |
| **Título** (obra) | ✅ Sim | "Dom Casmurro" como obra tem identidade própria, independente dos exemplares. |
| **Empréstimo** | ✅ Sim | Tem início, fim, estados (ativo, devolvido, atrasado). Cada empréstimo é único. |
| **ISBN** | ❌ Não (objeto de valor) | É um identificador de catálogo, não uma entidade com ciclo de vida. |

```
Entidade: Emprestimo
  id: "EMP-001"
  livro: Livro(id: "LIV-042")
  usuario: Usuario(id: "USR-007")
  status: ATIVO
  dataEmprestimo: 2026-07-01
  dataDevolucao: null

  registrarDevolucao():
    se status != ATIVO → erro
    status = DEVOLVIDO
    dataDevolucao = hoje
```

### Exemplo 2: E-commerce

```
Entidade: Pedido
  id: "PED-2026-0042"
  cliente: Cliente(id: "CLI-789")
  itens: [ItemPedido, ItemPedido]
  status: RASCUNHO

  adicionarItem(produto, quantidade):
    se status != RASCUNHO → erro "Pedido já confirmado"
    itens.adicionar(ItemPedido(produto, quantidade))

  confirmar():
    se itens.vazio → erro "Pedido vazio"
    se status != RASCUNHO → erro
    status = CONFIRMADO
```

Note como a entidade **protege suas invariantes** (Módulo 3): um pedido confirmado não aceita novos itens. O comportamento vive dentro da entidade.

### Exemplo 3: CRC Card de uma entidade

Aplicando o que você aprendeu no Módulo 4:

```
┌─────────────────────────────────────┐
│  Emprestimo                         │
├─────────────────────────────────────┤
│  Responsabilidades:                 │
│  - Manter status do empréstimo      │
│  - Registrar devolução              │
│  - Calcular multa por atraso        │
│  - Garantir: 1 livro por empréstimo │
├─────────────────────────────────────┤
│  Colaboradores:                     │
│  - Livro (entidade)                 │
│  - Usuario (entidade)               │
│  - PoliticaMulta (domínio)          │
└─────────────────────────────────────┘
```

---

## 4. Casos de Borda

### Quando um conceito parece entidade, mas não é

**"Dinheiro"** — R$ 100,00 é R$ 100,00. Não importa se é uma nota ou outra; o que importa é o **valor**. Dinheiro é objeto de valor, não entidade.

**"Cor"** — Vermelho é vermelho. Sem identidade, sem ciclo de vida. Objeto de valor.

**"Configuração do sistema"** — Pode parecer única, mas geralmente é um snapshot de valores sem identidade própria. Trate como objeto de valor ou como catálogo (aula futura).

### Entidade com identidade natural instável

Um **funcionário** identificado por matrícula pode ter a matrícula **reemitida** em casos raros (erro administrativo, fusão de empresas). Nesse caso:

- Use um **surrogate ID** interno como identidade da entidade.
- Mantenha a matrícula como atributo (possivelmente mutável ou com histórico).

### Entidade "fantasma" — referência sem ciclo de vida

Às vezes você precisa referenciar outra entidade sem carregar todos os dados:

```
Pedido referencia Cliente apenas por clienteId: "CLI-789"
(não carrega nome, email, etc.)
```

Isso é válido. A entidade `Cliente` existe com seu ciclo de vida; `Pedido` guarda apenas a **referência por identidade**.

### Duas entidades, mesmos atributos, momentos diferentes

Dois pedidos feitos pelo mesmo cliente, com os mesmos produtos, no mesmo dia:

```
Pedido A: id=PED-001, cliente=CLI-789, itens=[X, Y]
Pedido B: id=PED-002, cliente=CLI-789, itens=[X, Y]
```

São pedidos **diferentes**. O domínio precisa rastrear cada transação separadamente. A identidade resolve a ambiguidade.

---

## 5. Erros Comuns

### 1. Usar atributos para comparar entidades

```diff
- if (clienteA.nome == clienteB.nome && clienteA.cpf == clienteB.cpf)
+ if (clienteA.id == clienteB.id)
```

Comparar por atributos causa bugs: homônimos, dados desatualizados, sincronização parcial.

### 2. Entidade sem comportamento (modelo anêmico)

```diff
- class Pedido { id, status, itens }  // lógica em PedidoService
+ class Pedido {
+   confirmar() { ... }
+   adicionarItem() { ... }
+ }
```

Se você fez o Módulo 3 e descobriu comportamentos e invariantes, eles devem viver **na entidade**, não espalhados em serviços genéricos.

### 3. Tudo vira entidade

Nem todo substantivo do glossário é entidade. **Endereço**, **Dinheiro**, **Período**, **Coordenada** — são candidatos a objetos de valor. Forçar entidade onde não há identidade cria complexidade desnecessária (IDs, repositórios, ciclo de vida para coisas que deveriam ser imutáveis e intercambiáveis).

### 4. Identidade exposta e mutável

```diff
- pedido.id = "outro-id"  // identidade nunca muda
+ pedido.id é definido na criação e nunca alterado
```

A identidade é **imutável** após a criação.

### 5. Confundir entidade de domínio com entidade de persistência (ORM)

No banco, uma tabela `pedidos` com FK para `clientes` é detalhe de infraestrutura. A entidade de domínio `Pedido` referencia `Cliente` por identidade e comportamento — não precisa espelhar a estrutura relacional.

---

## 6. Boas Práticas

1. **Pergunte ao especialista de domínio:** *"Como vocês identificam unicamente um X?"* — a resposta revela a identidade natural.

2. **Defina a identidade na criação** — toda entidade nasce com seu ID. Use factories (aula futura) para garantir isso.

3. **Encapsule invariantes** — regras que devem sempre valer ficam dentro da entidade, protegidas por métodos com pré-condições.

4. **Modele o ciclo de vida explicitamente** — estados e transições válidas (Módulo 3 + Módulo 8) pertencem à entidade.

5. **Referencie outras entidades por identidade** — evite acoplar entidades inteiras quando só precisa do ID (reduz acoplamento, Módulo 4).

6. **Mantenha entidades focadas** — se uma entidade acumula muitas responsabilidades, volte às heurísticas do Módulo 3 (quando dividir um conceito).

7. **Documente no catálogo de conceitos** — para cada entidade, registre: identidade, estados, invariantes e comportamentos principais.

---

## 7. Resumo da Aula

- **Entidade** = objeto definido por **identidade**, com **ciclo de vida** e **continuidade** ao longo do tempo.
- A pergunta-chave: *"Se todos os atributos mudarem, ainda é a mesma coisa?"* — se sim, é entidade.
- Entidades se comparam por **ID**, não por atributos.
- Entidades devem ser **ricas**: comportamento e invariantes vivem dentro delas.
- Nem todo conceito é entidade — conceitos sem identidade própria são candidatos a **objetos de valor** (próxima aula).
- Use surrogate ID internamente; preserve natural keys quando o domínio exige.
- A identidade é **imutável** após a criação.

---

## 8. Exercício

Considere o domínio de um **sistema de reservas de hotel**.

A equipe de domínio listou estes conceitos:

1. **Reserva**
2. **Hóspede**
3. **Quarto** (unidade física, ex.: "Quarto 301")
4. **Período de estadia** (check-in 10/07, check-out 15/07)
5. **Tipo de quarto** (Standard, Luxo, Suíte)
6. **Pagamento** (cada cobrança feita)
7. **Endereço do hóspede**

Para cada conceito:

**a)** Classifique como **Entidade** ou **Não-entidade** (justifique com identidade e ciclo de vida).

**b)** Para os que você classificou como entidade, indique:
- Qual seria o identificador
- Pelo menos um estado do ciclo de vida
- Uma invariante que a entidade deve proteger
- Um comportamento (método) que deveria ter

---

## Resposta do Exercício

### Classificação geral

| # | Conceito | Classificação | Justificativa |
|---|---|---|---|
| 1 | **Reserva** | ✅ Entidade | Cada reserva tem código único, ciclo de vida (pendente → confirmada → check-in → check-out → cancelada) e histórico próprio. Duas reservas com mesmas datas e mesmo hóspede são reservas diferentes. |
| 2 | **Hóspede** | ✅ Entidade | Identificado por cadastro único (CPF, ID interno). Muda nome, endereço, telefone ao longo do tempo, mas continua sendo o mesmo hóspede. Histórico de estadias vinculado à identidade. |
| 3 | **Quarto** (unidade física) | ✅ Entidade | "Quarto 301" é uma unidade física única com identidade persistente. Pode mudar de status (disponível, ocupado, em manutenção), mas continua sendo o mesmo quarto. |
| 4 | **Período de estadia** | ❌ Não-entidade (Objeto de Valor) | Definido inteiramente por check-in e check-out. Se as datas mudam, é outro período. Não tem identidade própria nem ciclo de vida independente — pertence à Reserva. |
| 5 | **Tipo de quarto** | ❌ Não-entidade (Catálogo / Objeto de Valor) | "Standard", "Luxo", "Suíte" são categorias de referência. Dois "Standard" são intercambiáveis. Sem ciclo de vida individual — é dado de catálogo (aula futura). |
| 6 | **Pagamento** | ✅ Entidade | Cada cobrança é uma transação única com identidade (ID de pagamento, NSU). Tem ciclo de vida (pendente → processado → estornado). Duas cobranças de R$ 500 são pagamentos diferentes. |
| 7 | **Endereço do hóspede** | ❌ Não-entidade (Objeto de Valor) | Definido pelos atributos (rua, cidade, CEP). Se o hóspede muda de endereço, cria-se um novo endereço — o antigo não "muda", é substituído. Sem identidade persistente. |

---

### Detalhamento das entidades

#### 1. Reserva

| Aspecto | Detalhe |
|---|---|
| **Identificador** | `reservaId: "RES-2026-0089"` (surrogate ID) |
| **Estado** | Pendente → Confirmada → Check-in realizado → Check-out realizado → Cancelada |
| **Invariante** | Uma reserva confirmada deve ter hóspede, quarto e período de estadia definidos |
| **Comportamento** | `confirmar()` — valida disponibilidade do quarto no período e muda status para Confirmada |

```
Reserva
  id: "RES-2026-0089"
  hospedeId: "HOS-042"
  quartoId: "QRT-301"
  periodo: PeriodoEstadia(10/07, 15/07)
  status: PENDENTE

  confirmar():
    se quarto indisponível no período → erro
    se hospede == null → erro
    status = CONFIRMADA
```

#### 2. Hóspede

| Aspecto | Detalhe |
|---|---|
| **Identificador** | `hospedeId: "HOS-042"` (surrogate ID); CPF como natural key |
| **Estado** | Ativo → Inativo (ou: Cadastrado → Com reserva ativa → Sem reserva) |
| **Invariante** | CPF deve ser único entre hóspedes ativos |
| **Comportamento** | `atualizarContato(novoEmail, novoTelefone)` — valida formato e atualiza atributos sem alterar identidade |

#### 3. Quarto (unidade física)

| Aspecto | Detalhe |
|---|---|
| **Identificador** | `quartoId: "QRT-301"` ou número do quarto como natural key |
| **Estado** | Disponível → Ocupado → Em manutenção → Disponível |
| **Invariante** | Um quarto ocupado não pode receber nova reserva para o mesmo período |
| **Comportamento** | `marcarOcupado()` — muda status para Ocupado quando check-in é realizado |

#### 4. Pagamento

| Aspecto | Detalhe |
|---|---|
| **Identificador** | `pagamentoId: "PAG-2026-0156"` ou NSU da transação |
| **Estado** | Pendente → Processado → Estornado |
| **Invariante** | Valor do pagamento deve ser positivo e não pode exceder o saldo devedor da reserva |
| **Comportamento** | `processar()` — valida valor, registra meio de pagamento e muda status para Processado |

---

### Observações importantes

**Período de estadia como Objeto de Valor:** A `Reserva` **contém** um `PeriodoEstadia` (check-in + check-out). Se o hóspede pede para estender a estadia, você não "muda" o período — em muitos modelos, cria um novo período ou uma nova reserva. O período é imutável: definido pelas datas.

**Tipo de quarto vs. Quarto físico:** "Quarto 301" (entidade) **tem um** tipo "Luxo" (catálogo/valor). A distinção é clássica: a unidade física tem identidade e ciclo de vida; a categoria é referência intercambiável.

**Endereço vs. Hóspede:** O hóspede (entidade) **possui** um endereço (objeto de valor). Quando o hóspede se muda, substitui-se o endereço inteiro — não se altera um atributo de um "endereço-entidade".

**Pagamento vinculado à Reserva:** `Pagamento` referencia `Reserva` por identidade (`reservaId`). Cada pagamento é rastreado individualmente porque estornos, parcelas e reconciliações exigem identidade própria.
