---
module_number: 5
lesson_in_module: 4
lesson_number: 5-4
lesson_name: Raiz do Agregado
captured_date: 2026-07-11
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 4: Raiz do Agregado (Aggregate Root)

**Progresso:** 40/129 aulas · Módulo 5 em andamento  
**Objetivo:** selecionar raízes de agregado apropriadas.

---

## 1. Introdução

Na aula anterior, você aprendeu a definir **agregados** — grupos de entidades e objetos de valor que mudam juntos para manter a consistência transacional. Você viu a fronteira do agregado, a pergunta-chave *"o que precisa mudar junto?"* e exemplos como Pedido + Itens + Endereço.

Mas todo agregado tem um ponto de entrada: a **Raiz do Agregado** (*Aggregate Root*).

Se o agregado é uma casa, a raiz é a **porta da frente**. Visitantes (outros objetos do sistema) não entram pelas janelas nem pelos quartos internos — passam pela porta, e quem mora na casa (a raiz) decide o que pode ou não acontecer lá dentro.

A raiz do agregado é a **única entidade** do agregado que objetos **externos** podem referenciar diretamente. Ela é responsável por:

- **Proteger** as invariantes do agregado
- **Controlar** o acesso aos objetos internos
- **Orquestrar** as mudanças que afetam o grupo inteiro

Escolher a raiz errada é um dos erros mais comuns em DDD. Uma raiz mal escolhida pode expor objetos internos, violar invariantes, criar acoplamento desnecessário ou tornar o modelo difícil de persistir e evoluir.

Nesta aula você vai aprender **como identificar** qual entidade deve ser a raiz de um agregado e **quais critérios** usar para tomar essa decisão com confiança.

---

## 2. Teoria

### O que é a Raiz do Agregado?

A raiz do agregado é a **entidade no topo da hierarquia** dentro de um agregado. Ela funciona como **guardiã** (*gatekeeper*) da fronteira de consistência.

```
┌──────────────────────────────────────────────────────┐
│              AGREGADO: Pedido                        │
│                                                      │
│   ┌─────────────────────────────────────────┐        │
│   │         Pedido (RAIZ)                   │◄───────┼─── Referências externas
│   │         - adicionarItem()               │        │    só chegam aqui
│   │         - confirmar()                   │        │
│   │         - calcularTotal()               │        │
│   └──────────────┬──────────────────────────┘        │
│                  │ (acesso interno)                   │
│        ┌─────────┴─────────┐   ┌──────────────┐      │
│        │    ItemPedido     │   │   Endereco   │      │
│        │  (entidade interna)│   │     (VO)     │      │
│        └───────────────────┘   └──────────────┘      │
│                                                      │
│   Invariante: total = Σ(itens.preço × quantidade)    │
└──────────────────────────────────────────────────────┘
```

### As três responsabilidades da raiz

| Responsabilidade | O que significa | Exemplo |
|---|---|---|
| **Guardiã de invariantes** | Garante que nenhuma operação viole as regras do agregado | `adicionarItem()` recalcula o total automaticamente |
| **Ponto de entrada único** | Todo acesso externo passa por ela | Outros agregados guardam `pedidoId`, nunca `itemPedidoId` |
| **Representante do agregado** | É o objeto que o repositório carrega e persiste | `PedidoRepository.findById(id)` retorna a raiz com tudo dentro |

### Regra de ouro: referências externas

> **Objetos fora do agregado só podem referenciar a raiz — nunca os objetos internos.**

Isso significa:

- ✅ `Fatura` referencia `pedidoId` (a raiz)
- ❌ `Fatura` referencia `itemPedidoId` (objeto interno)
- ✅ `Cliente` tem uma lista de `pedidoId`
- ❌ `Cliente` tem uma lista de `ItemPedido`

Por quê? Porque os objetos internos **não existem de forma independente** fora do agregado. Um `ItemPedido` sem seu `Pedido` não tem significado no domínio — é como uma página solta de um livro.

### Como escolher a raiz certa?

Use estas **heurísticas** na ordem:

**1. Quem é o "dono" natural do grupo?**

Pergunte: *"Se eu dissesse 'o conjunto de X', qual seria o X principal?"*

- Pedido + Itens → o **Pedido** é o dono (itens não existem sem pedido)
- Conta + Transações → a **Conta** é a dona
- Turma + Alunos matriculados → depende do contexto (ver exemplos abaixo)

**2. Quem carrega a identidade que o mundo externo usa?**

A raiz geralmente é a entidade cujo identificador é **conhecido e referenciado** por outros agregados ou pelo usuário.

- Você diz "pedido #42", não "item #7 do pedido #42"
- Você diz "conta corrente 12345-6", não "transação #891"

**3. Quem precisa validar as invariantes?**

A entidade que **naturalmente** precisa verificar e garantir as regras do grupo inteiro é a melhor candidata a raiz.

- Ao adicionar um item, quem recalcula o total? O **Pedido**
- Ao registrar uma transação, quem verifica o saldo? A **Conta**

**4. Quem tem o ciclo de vida mais longo?**

A raiz costuma ser a entidade com o ciclo de vida **mais amplo** — aquela que "envolve" as demais.

- Pedido: Criado → Confirmado → Enviado → Entregue (ciclo longo)
- ItemPedido: Adicionado → (pode ser removido) — ciclo curto, dependente do pedido

### Raiz ≠ necessariamente a entidade "mais importante"

Um erro comum é assumir que a raiz é sempre o conceito **mais importante** do domínio. Nem sempre.

No domínio de **matrícula escolar**:

```
Agregado: Matricula
├── Matricula (RAIZ)     ← identidade que o sistema usa
├── Aluno (referência por ID, outro agregado)
└── Turma (referência por ID, outro agregado)
```

Aqui, `Aluno` pode ser mais "importante" conceitualmente, mas `Matricula` é a raiz porque:

- É ela que tem o ciclo de vida (ativa, trancada, cancelada)
- É ela que garante invariantes ("aluno não pode estar em duas turmas no mesmo horário")
- É ela que o sistema referencia externamente

### A raiz expõe comportamento, não estrutura interna

A raiz deve oferecer **métodos de negócio** que encapsulam as operações sobre o agregado:

```
// ✅ Bom: comportamento expresso na raiz
pedido.adicionarItem(produto, quantidade)
pedido.aplicarDesconto(cupom)
pedido.confirmar()

// ❌ Ruim: acesso direto a objetos internos
pedido.itens.add(novoItem)          // expõe coleção
pedido.itens[0].quantidade = 5      // alteração direta, sem validação
```

Cada método da raiz é uma oportunidade de **validar invariantes** antes de permitir a mudança.

### Métodos na raiz vs. Serviço de Domínio

Nem toda operação de negócio pertence à raiz. A regra prática é:

| Tipo de operação | Onde modelar | Exemplo |
|---|---|---|
| **Dentro de um agregado** | Método na raiz | `conta.debitar(valor)`, `conta.creditar(valor)` |
| **Entre dois ou mais agregados** | Serviço de Domínio (próxima aula) | Transferir dinheiro da Conta A para a Conta B |

`debitar` e `creditar` ficam na raiz porque alteram **apenas** o agregado `Conta` e suas transações internas — a invariante de saldo é local.

Já uma **transferência entre contas** envolve **dois agregados** distintos. Nenhuma raiz deve conhecer diretamente o interior da outra. Esse tipo de coordenação é candidato a **Serviço de Domínio** (assunto da próxima aula), não a um método `transferirPara` na raiz.

> **Resumo:** método na raiz protege invariantes **dentro** da fronteira; serviço de domínio coordena operações **através** de fronteiras.

---

## 3. Exemplos Simples

### Exemplo 1: E-commerce — Pedido

```
Agregado: Pedido
├── Pedido (RAIZ)
│   ├── id: PedidoId
│   ├── status: StatusPedido (VO)
│   ├── total: Dinheiro (VO)
│   ├── adicionarItem(produtoId, quantidade)
│   ├── removerItem(itemId)
│   ├── confirmar()
│   └── calcularTotal()
├── ItemPedido (entidade interna)
│   ├── produtoId (referência externa por ID)
│   ├── quantidade
│   └── precoUnitario: Dinheiro (VO)
└── EnderecoEntrega (VO)
```

**Por que Pedido é a raiz?**
- Itens não existem sem pedido
- O total depende dos itens (invariante)
- O mundo externo fala em "pedido #42"
- O repositório carrega o pedido completo

### Exemplo 2: Banco — Conta

```
Agregado: Conta
├── Conta (RAIZ)
│   ├── numero: NumeroConta (VO)
│   ├── saldo: Dinheiro (VO)
│   ├── debitar(valor)
│   └── creditar(valor)
└── Transacao (entidade interna)
    ├── tipo: TipoTransacao (VO)
    ├── valor: Dinheiro (VO)
    └── dataHora: Instant
```

**Por que Conta é a raiz?**
- Transações não existem sem conta
- Saldo = soma das transações (invariante)
- "Conta 12345-6" é a referência do mundo externo
- Débito/crédito validam saldo dentro da fronteira do agregado

**E a transferência entre contas?**

Transferir da Conta A para a Conta B **não** é método da raiz — são dois agregados. A coordenação ficaria em um serviço de domínio (próxima aula):

```
TransferenciaService.transferir(contaOrigemId, contaDestinoId, valor)
  → carrega Conta A, chama debitar()
  → carrega Conta B, chama creditar()
```

### Exemplo 3: Hospital — Consulta

```
Agregado: Consulta
├── Consulta (RAIZ)
│   ├── pacienteId (referência a outro agregado)
│   ├── medicoId (referência a outro agregado)
│   ├── status: StatusConsulta (VO)
│   ├── agendar(dataHora)
│   ├── iniciar()
│   ├── finalizar(diagnostico)
│   └── cancelar(motivo)
├── Diagnostico (VO)
└── Prescricao (entidade interna)
    ├── medicamento
    └── dosagem
```

**Por que Consulta é a raiz?**
- Prescrição pertence à consulta, não existe sozinha
- Status da consulta controla o que pode acontecer
- Regras como "não pode prescrever em consulta cancelada" são validadas na raiz

---

## 4. Casos de Borda

### E quando há duas entidades "equivalentes"?

No domínio de **aluguel de imóveis**, quem é a raiz?

```
Opção A: Contrato como raiz          Opção B: Imóvel como raiz
├── Contrato (RAIZ)                  ├── Imóvel (RAIZ)
├── Imóvel (referência por ID)       ├── Contrato (entidade interna)
└── Pagamentos (entidade interna)    └── Pagamentos (entidade interna)
```

A resposta depende do **contexto delimitado** (*bounded context*):

- No contexto de **gestão de contratos**: `Contrato` é a raiz (foco no ciclo de vida do aluguel)
- No contexto de **administração de imóveis**: `Imovel` é a raiz (foco no patrimônio)

Não existe resposta universal — a raiz depende de **qual conjunto de invariantes** você está protegendo.

### Agregado com apenas uma entidade

Um agregado **pode** ter somente a raiz, sem filhos:

```
Agregado: Cliente
└── Cliente (RAIZ)
    ├── nome, email, cpf
    ├── atualizarEmail(novoEmail)
    └── desativar()
```

Isso é válido e comum. Nem todo agregado precisa de entidades internas — a fronteira de consistência ainda existe, mesmo que contenha apenas um objeto.

### Referências entre agregados: sempre por identidade

Quando um agregado precisa "conhecer" outro, use **apenas o ID** da raiz:

```
// Dentro do agregado Pedido:
clienteId: ClienteId        // ✅ referência por ID
cliente: Cliente           // ❌ referência direta ao objeto
```

Objetos de outros agregados não devem ser carregados dentro do agregado atual. Se você precisa de dados do `Cliente`, busque-o separadamente quando necessário.

### Raiz que não persiste todos os filhos imediatamente

Em agregados grandes, a raiz pode carregar filhos sob demanda (*lazy loading*). Isso é uma decisão de **infraestrutura**, não de modelagem — no modelo de domínio, a raiz ainda é responsável por todos os filhos, mesmo que a persistência os carregue em etapas.

---

## 5. Erros Comuns

### 1. Escolher a entidade "mais granular" como raiz

```
❌ Errado:
Agregado: ItemPedido (RAIZ)
└── Pedido (referência)

✅ Correto:
Agregado: Pedido (RAIZ)
└── ItemPedido (interno)
```

Itens são partes de um pedido, não o contrário. A granularidade menor raramente é a raiz.

### 2. Permitir referências diretas a objetos de outros agregados

```
❌ Errado:
class Fatura {
    pedido: Pedido     // referência direta ao objeto inteiro
}

✅ Correto:
class Fatura {
    pedidoId: PedidoId // referência apenas ao ID da raiz
}
```

Referenciar o objeto `Pedido` inteiro (mesmo sendo a raiz) cria acoplamento entre agregados, dificulta persistência e carrega responsabilidades além da fronteira. O correto é guardar apenas o **identificador** da raiz.

> Referenciar objetos **internos** (como `ItemPedido`) é ainda pior — viola a fronteira do agregado.

### 3. Expor coleções internas para modificação

```
❌ Errado:
pedido.getItens().add(novoItem)   // qualquer um altera sem validação

✅ Correto:
pedido.adicionarItem(produto, qtd) // raiz valida e recalcula
```

### 4. Criar raiz que não valida invariantes

Se a raiz apenas armazena dados e delega toda validação para fora, você tem um **modelo anêmico** — a raiz perdeu seu papel de guardiã.

### 5. Múltiplas raízes no mesmo agregado

Um agregado tem **exatamente uma** raiz. Se você sente que precisa de duas "raízes", provavelmente são **dois agregados** separados.

---

## 6. Boas Práticas

1. **Nomeie a raiz com o termo que o domínio usa** — se o especialista diz "pedido", a raiz é `Pedido`, não `PedidoAgregado` ou `PedidoRoot`.

2. **Projete a raiz com métodos de negócio**, não apenas getters/setters. Cada operação significativa do domínio deve ser um método da raiz.

3. **Mantenha a raiz focada** — se ela acumula responsabilidades demais, talvez o agregado esteja grande demais (assunto de aulas futuras).

4. **Use o teste da referência externa** — pergunte: *"Outros agregados guardariam o ID desta entidade?"* Se sim, é forte candidata a raiz.

5. **Valide na raiz, falhe cedo** — toda operação que pode violar uma invariante deve ser interceptada pela raiz antes de alterar o estado interno.

6. **Documente a decisão** — quando a escolha da raiz não for óbvia, registre *por que* aquela entidade foi escolhida. Isso ajuda a equipe inteira a respeitar a fronteira.

---

## 7. Resumo da Aula

- A **Raiz do Agregado** é a única entidade que objetos externos podem referenciar diretamente.
- Ela atua como **guardiã**: protege invariantes, controla acesso interno e representa o agregado para o mundo externo.
- Para escolher a raiz, use as heurísticas: **dono natural**, **identidade referenciada**, **validador de invariantes** e **ciclo de vida mais longo**.
- Referências entre agregados são **sempre por ID** da raiz, nunca por objetos internos ou referências diretas a outros agregados.
- A raiz expõe **comportamento** (métodos de negócio), não estrutura interna mutável.
- Operações **dentro** da fronteira → métodos na raiz. Operações **entre** agregados → serviço de domínio.
- Um agregado tem **exatamente uma** raiz; se parece ter duas, provavelmente são dois agregados.

---

## 8. Exercício

Considere o domínio de uma **biblioteca universitária** com os seguintes conceitos:

- **Exemplar**: um livro físico específico (tem código de barras, localização na estante)
- **Emprestimo**: registro de que um exemplar foi emprestado a um usuário (tem data de retirada, data de devolução, status)
- **Usuario**: pessoa cadastrada na biblioteca (tem matrícula, nome, tipo: aluno/professor)
- **Multa**: penalidade por atraso na devolução (tem valor, data de geração, status de pagamento)
- **Livro**: título, autor, ISBN (catálogo — vários exemplares do mesmo livro)

**Tarefa:**

1. Identifique **dois agregados** nesse domínio e, para cada um, defina:
   - A **raiz do agregado**
   - As **entidades internas** e **objetos de valor**
   - Pelo menos **uma invariante** que a raiz deve proteger

2. Para cada raiz escolhida, explique **qual heurística** você usou (dono natural, identidade referenciada, validador de invariantes ou ciclo de vida).

3. Indique como os agregados se **referenciam entre si** (quais IDs são usados).

---

## 9. Resposta do Exercício

### Agregado 1: Emprestimo

```
Agregado: Emprestimo
├── Emprestimo (RAIZ)
│   ├── id: EmprestimoId
│   ├── exemplarId: ExemplarId      (referência externa)
│   ├── usuarioId: UsuarioId        (referência externa)
│   ├── status: StatusEmprestimo (VO)
│   ├── periodo: PeriodoEmprestimo (VO)
│   ├── registrarRetirada(data)
│   ├── registrarDevolucao(data)
│   ├── verificarAtraso()
│   └── gerarMulta()
├── Multa (entidade interna)
│   ├── valor: Dinheiro (VO)
│   ├── dataGeracao
│   └── status: StatusMulta (VO)
└── (sem outras entidades internas)
```

**Invariantes protegidas pela raiz:**
- Data de devolução não pode ser anterior à data de retirada
- Multa só pode ser gerada se o empréstimo estiver atrasado e ainda ativo
- Empréstimo devolvido não pode voltar ao status "ativo"

**Heurísticas aplicadas:**
- **Dono natural:** o empréstimo é o conceito central — multa existe *por causa* do empréstimo
- **Identidade referenciada:** o sistema fala em "empréstimo #789", não "multa #12"
- **Validador de invariantes:** a raiz controla o ciclo retirada → ativo → atrasado → devolvido
- **Ciclo de vida mais longo:** empréstimo tem ciclo completo; multa é consequência interna

**Referências externas (por ID):**
- `exemplarId` → raiz do agregado Exemplar
- `usuarioId` → raiz do agregado Usuario

---

### Agregado 2: Exemplar

```
Agregado: Exemplar
├── Exemplar (RAIZ)
│   ├── id: ExemplarId
│   ├── codigoBarras: CodigoBarras (VO)
│   ├── localizacao: Localizacao (VO)
│   ├── status: StatusExemplar (VO)   // disponível, emprestado, manutenção
│   ├── livroId: LivroId            (referência ao catálogo)
│   ├── marcarComoEmprestado()
│   ├── marcarComoDisponivel()
│   └── enviarParaManutencao()
└── (sem entidades internas)
```

**Invariantes protegidas pela raiz:**
- Exemplar emprestado não pode ser marcado como disponível sem confirmação de devolução
- Exemplar em manutenção não pode ser emprestado
- Código de barras é único e imutável após criação

**Heurísticas aplicadas:**
- **Dono natural:** o exemplar é a unidade física rastreável na biblioteca
- **Identidade referenciada:** bibliotecários buscam por código de barras / ID do exemplar
- **Validador de invariantes:** status do exemplar deve ser consistente com operações de empréstimo

**Referências externas (por ID):**
- `livroId` → catálogo de Livros (agregado ou catálogo separado — dado de referência)

---

### Referências cruzadas entre agregados

```
Emprestimo ──exemplarId──► Exemplar
Emprestimo ──usuarioId──► Usuario
Exemplar   ──livroId────► Livro (catálogo)
```

Nenhum agregado carrega o objeto inteiro de outro — apenas IDs das raízes.

### Por que Usuario e Livro ficam fora?

- **Usuario** é um agregado próprio (cadastro, tipo, matrícula) — referenciado por `usuarioId`
- **Livro** é dado de catálogo (semi-estático) — vários exemplares compartilham o mesmo `livroId`; será aprofundado na aula de Catálogos

### Coordenação entre agregados

Registrar um empréstimo envolve **dois agregados** (Emprestimo + Exemplar). A criação do empréstimo e a mudança de status do exemplar seriam coordenadas por um **serviço de domínio** ou **caso de uso de aplicação** (próximas aulas) — não por um método na raiz que altere o outro agregado diretamente.
