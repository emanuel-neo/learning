---
module_number: 4
lesson_in_module: 1
lesson_number: 4-1
lesson_name: Princípios de OOA
captured_date: 2026-07-07
course: modelagem-de-dominio-ddd
---

# Módulo 4 — Análise Orientada a Objetos (OOA)
## Aula 1: Princípios de OOA

---

## 1. Introdução

Até aqui, você aprendeu a **descobrir e analisar conceitos**: nome, responsabilidades, comportamentos, estados, invariantes e relacionamentos. Isso é análise de domínio — entender *o que existe* no negócio.

**Análise Orientada a Objetos (OOA)** é a ponte entre essa análise de domínio e um modelo que pode virar software. Ela responde à pergunta: *como organizar esses conceitos em objetos que colaboram entre si?*

**Por que isso importa?** Conceitos bem analisados ainda podem virar um design ruim se forem mapeados de forma mecânica ou distorcida. OOA garante que a estrutura orientada a objetos **preserve a intenção do domínio**, não apenas a forma dos dados.

**Onde você vai usar isso?** Ao transformar glossários e mapas de conceitos em diagramas de classes, CRC cards, protótipos de design e, eventualmente, código. É o passo que conecta "o que o negócio diz" com "como o software se organiza".

**Objetivo desta aula:** mapear conceitos de domínio para estruturas orientadas a objetos de forma consciente e fiel ao domínio.

---

## 2. Teoria

### O que é OOA?

**Análise Orientada a Objetos** é a disciplina de modelar um sistema como um conjunto de **objetos** que possuem:

- **Estado** (dados que descrevem o objeto)
- **Comportamento** (operações que o objeto executa)
- **Identidade** (o que distingue um objeto de outro)
- **Relacionamentos** (como objetos colaboram)

A diferença crucial em relação à análise de conceitos:

| Análise de Conceitos (Módulo 3) | OOA (Módulo 4) |
|---|---|
| Foco no **significado** no negócio | Foco na **organização** em objetos |
| Pergunta: "O que é isso no domínio?" | Pergunta: "Quem faz o quê, e com quem colabora?" |
| Resultado: definição clara do conceito | Resultado: estrutura de classes e colaborações |

OOA **não substitui** a análise de conceitos — ela **depende** dela. Tentar fazer OOA sem conceitos claros é como construir uma casa sem planta.

### O princípio central: conceitos viram objetos, não tabelas

O erro mais comum ao mapear domínio para OO é pensar em **estruturas de dados** em vez de **comportamento**:

```
❌ Pensamento relacional:
   Pedido tem campos: id, data, status, total

✅ Pensamento orientado a objetos:
   Pedido sabe se pode ser cancelado,
   calcula seu total a partir dos itens,
   muda de status respeitando invariantes
```

Em OOA, cada conceito de domínio tende a se tornar uma **classe** (o molde) e, em execução, uma **instância** (o objeto concreto). Mas o mapeamento não é sempre 1:1 — isso veremos nas próximas aulas.

### Os quatro mapeamentos fundamentais

Da análise de conceitos para OOA, existem quatro correspondências diretas:

#### 1. Conceito → Classe

Um conceito de domínio bem definido geralmente vira uma classe com o **mesmo nome** da linguagem ubíqua.

```
Conceito: Pedido
  Responsabilidades: registrar itens, calcular total, controlar status
  Estados: Rascunho, Confirmado, Enviado, Cancelado
  Invariantes: total ≥ 0; cancelado não pode ter itens adicionados

         ↓ mapeamento OOA

Classe: Pedido
  Atributos: status, dataCriacao, itens
  Métodos: adicionarItem(), confirmar(), cancelar(), calcularTotal()
```

#### 2. Estado → Atributos e tipos

Estados de um conceito viram **atributos** da classe, frequentemente representados por enums ou value objects:

```
Estado do conceito "Pedido": Confirmado, Enviado, Cancelado
         ↓
Atributo: status: StatusPedido (enum ou value object)
```

Estados com regras próprias (comportamento diferente por estado) podem indicar o padrão **State** — mas isso é refinamento futuro, não obrigatório na primeira passagem.

#### 3. Comportamento → Métodos

Cada comportamento identificado na análise vira um **método** da classe responsável:

```
Comportamento: "Pedido calcula o total"
         ↓
Método: Pedido.calcularTotal() → Dinheiro

Comportamento: "Cliente aplica cupom de desconto"
         ↓
Método: Cliente.aplicarCupom(cupom) — ou Pedido, dependendo de quem tem a responsabilidade
```

A decisão de **em qual classe** colocar o método é central em OOA — e será o tema das próximas aulas (Responsibility-Driven Design, Information Expert, etc.).

#### 4. Relacionamento → Associação entre classes

Relacionamentos entre conceitos viram **ligações** entre classes:

```
Conceito: Pedido contém Itens (1:N, composição forte)
         ↓
Classe Pedido ──< Itens >── Classe ItemPedido

Conceito: Cliente faz Pedidos (1:N, associação)
         ↓
Classe Cliente ──< faz >── Classe Pedido
```

### Os três princípios orientadores da OOA

Antes de mergulhar nos padrões GRASP (próximas aulas), três princípios guiam todo mapeamento:

#### Princípio 1 — Fidelidade ao domínio

A estrutura OO deve **refletir o domínio**, não a tecnologia.

- Nomes de classes = termos da linguagem ubíqua
- Métodos = verbos que especialistas usam
- Se o especialista diz "aprovar pedido", existe `Pedido.aprovar()` — não `PedidoService.updateStatus(id, "APPROVED")`

#### Princípio 2 — Responsabilidade como unidade de design

Em OOA, você projeta pensando em **quem é responsável por quê** — não em "onde guardar os dados".

Pergunta-guia: *"Dado este comportamento do domínio, qual objeto deve executá-lo?"*

Isso evita o anti-padrão **modelo anêmico**, onde classes são sacos de dados e toda lógica fica em serviços externos.

#### Princípio 3 — Colaboração explícita

Objetos raramente agem sozinhos. OOA modela **colaborações**: quem chama quem, com qual informação, sob quais condições.

```
Cliente ──solicita──> Pedido
Pedido ──consulta──> CatálogoDeProdutos
Pedido ──valida──> PolíticaDeDesconto
Pedido ──emite──> EventoPedidoConfirmado
```

Colaborações mal definidas geram acoplamento alto — tema que veremos em aulas específicas.

### OOA não é design de banco de dados

| OOA | Modelo de persistência |
|---|---|
| Foco em comportamento e responsabilidade | Foco em armazenamento eficiente |
| Objetos colaboram em tempo de execução | Tabelas se relacionam por chaves |
| Um conceito pode virar várias classes | Um conceito pode virar várias tabelas |
| Relacionamentos expressam colaboração | Relacionamentos expressam integridade referencial |

A persistência é uma **preocupação separada** (veremos no Módulo 13). Na fase de OOA, modele o domínio como se a persistência não existisse.

### O fluxo de trabalho OOA

Um processo prático para mapear conceitos:

```
1. Liste os conceitos core (do glossário)
2. Para cada conceito, identifique:
   - Atributos (estado)
   - Métodos (comportamentos)
   - Colaboradores (relacionamentos)
3. Verifique invariantes: estão protegidas dentro da classe certa?
4. Revise colaborações: algum objeto faz trabalho que não é dele?
5. Valide com especialista: os nomes e fluxos fazem sentido no negócio?
```

---

## 3. Exemplos Simples

### Exemplo 1 — Biblioteca

**Conceitos identificados:**
- `Livro` — tem título, ISBN, exemplares disponíveis
- `Empréstimo` — registra quem pegou o quê e quando deve devolver
- `Membro` — pessoa cadastrada que pode emprestar

**Mapeamento OOA:**

```
Classe Livro
  - isbn: ISBN
  - titulo: String
  - exemplaresDisponiveis: int
  + estaDisponivel(): boolean
  + reservar(): void

Classe Empréstimo
  - dataEmprestimo: Data
  - dataDevolucao: Data
  - status: StatusEmprestimo
  + registrar(): void
  + devolver(): void
  + estaAtrasado(): boolean

Classe Membro
  - nome: String
  - matricula: Matricula
  + solicitarEmprestimo(livro): Empréstimo
  + listarEmprestimosAtivos(): List<Empréstimo>
```

**Colaborações:**
- `Membro` solicita empréstimo → `Empréstimo` é criado
- `Empréstimo` referencia `Livro` e `Membro`
- `Empréstimo.devolver()` atualiza status e libera o livro

### Exemplo 2 — Pedido de e-commerce (parcial)

**Conceito:** `ItemPedido`
- Responsabilidade: representar um produto dentro de um pedido com quantidade e preço no momento da compra
- Invariante: quantidade > 0; preço ≥ 0

```
Classe ItemPedido
  - produtoId: ProdutoId
  - quantidade: int
  - precoUnitario: Dinheiro   ← preço congelado no momento da compra
  + subtotal(): Dinheiro
  + alterarQuantidade(qtd): void  ← valida invariante
```

Note que `precoUnitario` é um atributo, não uma consulta ao catálogo — o domínio exige que o preço seja **congelado** no momento da compra. Esse tipo de decisão emerge da análise de invariantes e se traduz diretamente em atributos.

---

## 4. Casos de Borda

### Quando um conceito não vira uma classe

Nem todo conceito de domínio vira classe imediatamente:

- **Conceitos descritivos** (ex.: "Endereço de entrega") podem virar **Value Objects** — objetos sem identidade própria, tratados por valor. Veremos isso no Módulo 5.
- **Regras que cruzam vários conceitos** podem virar **Serviços de Domínio** ou **Políticas** — classes sem estado próprio que coordenam outros objetos.
- **Processos** (ex.: "Processo de devolução") podem virar **Controllers** ou **Process Managers** — coordenadores, não entidades.

### Quando uma classe não corresponde a um conceito

Algumas classes em OOA **não existem no domínio** — são fabricações técnicas (Pure Fabrication, aula futura). Exemplo: `RepositorioDePedidos` não é um termo do negócio, mas é necessário para persistência.

A regra: classes de domínio usam linguagem ubíqua; classes técnicas ficam claramente separadas.

### Conceitos com mesmo nome, significados diferentes

"Cliente" em um sistema pode significar coisas distintas em contextos diferentes (comprador vs. conta corporativa). Em OOA, isso pode resultar em **classes com o mesmo nome em pacotes/contextos diferentes** — ou nomes distintos se os contextos forem modelados separadamente. Não force uma única classe `Cliente` para tudo.

### Comportamentos que parecem iguais, mas não são

`Pedido.cancelar()` e `Assinatura.cancelar()` podem parecer o mesmo comportamento, mas têm invariantes e efeitos colaterais completamente diferentes. Em OOA, cada um fica na sua classe — não crie uma hierarquia `Cancelavel` só porque o verbo é igual.

---

## 5. Erros Comuns

### 1. Mapeamento mecânico conceito → classe sem análise

Criar uma classe para cada substantivo encontrado na entrevista, sem verificar responsabilidades e comportamentos. Resultado: dezenas de classes anêmicas.

**Como evitar:** aplique as heurísticas do Módulo 3 antes de mapear. Só mapeie conceitos que passaram pela análise.

### 2. Colocar toda lógica em uma classe "Manager" ou "Service"

```
❌ PedidoManager.criarPedido()
❌ PedidoManager.cancelarPedido()
❌ PedidoManager.calcularTotal()
```

Isso indica que `Pedido` foi modelado como saco de dados. A lógica pertence ao objeto de domínio.

### 3. Modelar o banco de dados, não o domínio

Criar classes espelhando tabelas existentes em vez de modelar comportamento. Se a tabela `tb_pedido_status_hist` existe no banco, isso não significa que `HistoricoStatusPedido` deve ser uma classe de domínio.

### 4. Ignorar colaborações

Definir classes com atributos e métodos, mas sem modelar **quem chama quem**. Colaborações implícitas viram dependências ocultas no código.

### 5. Nomes técnicos em vez de linguagem ubíqua

```
❌ PedidoDTO, PedidoEntity, PedidoDAO, PedidoBO
✅ Pedido (no domínio), com camadas separadas para infraestrutura
```

---

## 6. Boas Práticas

1. **Comece pelos conceitos core** — mapeie primeiro o que diferencia o negócio; periféricos podem esperar.

2. **Use CRC cards nas próximas aulas** — eles forçam você a pensar em Responsabilidades e Colaboradores antes de definir atributos.

3. **Valide o mapeamento com especialistas** — mostre o diagrama e pergunte: "Quando o pedido é cancelado, isso acontece aqui? Faz sentido?"

4. **Prefira métodos que expressam intenção de domínio** — `confirmar()` em vez de `setStatus("CONFIRMADO")`.

5. **Proteja invariantes dentro da classe responsável** — se a invariante pertence ao `Pedido`, nenhum outro objeto deve poder violá-la diretamente.

6. **Documente colaborações, não só classes** — um diagrama de classes sem fluxo de colaboração é incompleto.

7. **Itere** — o primeiro mapeamento OOA raramente é o final. Refine conforme novos comportamentos e invariantes surgem.

---

## 7. Resumo da Aula

- **OOA** é a ponte entre análise de conceitos de domínio e estruturas orientadas a objetos.
- O mapeamento fundamental é: **conceito → classe**, **estado → atributos**, **comportamento → métodos**, **relacionamento → associações**.
- Três princípios guiam o mapeamento: **fidelidade ao domínio**, **responsabilidade como unidade de design** e **colaboração explícita**.
- OOA modela **comportamento**, não estruturas de dados — não confunda com design de banco.
- Nem todo conceito vira classe; nem toda classe corresponde a um conceito de domínio.
- O primeiro mapeamento é um rascunho — refine com CRC cards, validação com especialistas e iteração.

---

## 8. Exercício

**Cenário:** Você está modelando o domínio de uma **clínica veterinária**. Após entrevistas, identificou estes conceitos:

| Conceito | Responsabilidades | Comportamentos principais | Invariantes |
|---|---|---|---|
| **Consulta** | Registrar atendimento entre veterinário, pet e tutor | agendar, iniciar, finalizar, cancelar | não pode ser finalizada sem diagnóstico; cancelada não pode ser reiniciada |
| **Pet** | Representar animal sob cuidado de um tutor | registrar, atualizar peso | nome e espécie são obrigatórios |
| **Tutor** | Pessoa responsável por um ou mais pets | cadastrar pet, agendar consulta | CPF válido e único |
| **Diagnóstico** | Registrar conclusão clínica de uma consulta | registrar, revisar | pertence a exatamente uma consulta finalizada |

**Tarefa:**

1. Para cada conceito, proponha a **estrutura OOA**: nome da classe, atributos principais e métodos (com assinaturas simplificadas).
2. Modele as **colaborações** entre as classes para o fluxo: *tutor agenda consulta → veterinário inicia → veterinário registra diagnóstico → consulta é finalizada*.
3. Identifique **um ponto** onde uma decisão de mapeamento não é óbvia (ex.: quem cria o `Diagnóstico`?) e justifique sua escolha.

---

## 9. Resposta do Exercício

### 1. Estrutura OOA por conceito

#### Classe `Consulta`

```
Classe Consulta
  Atributos:
    - id: ConsultaId
    - status: StatusConsulta        // Agendada, EmAtendimento, Finalizada, Cancelada
    - dataHora: DataHora
    - veterinario: Veterinario
    - pet: Pet
    - tutor: Tutor
    - diagnostico: Diagnostico?     // opcional até ser registrado

  Métodos:
    + agendar(pet, tutor, veterinario, dataHora): Consulta
    + iniciar(): void               // Agendada → EmAtendimento
    + registrarDiagnostico(diag): void
    + finalizar(): void             // EmAtendimento → Finalizada (exige diagnóstico)
    + cancelar(): void              // → Cancelada (irreversível)
    + podeSerFinalizada(): boolean
```

**Invariantes protegidas:** `finalizar()` só executa se houver diagnóstico; `cancelar()` impede reinício.

#### Classe `Pet`

```
Classe Pet
  Atributos:
    - id: PetId
    - nome: String
    - especie: Especie
    - peso: Peso?
    - tutor: Tutor

  Métodos:
    + registrar(nome, especie, tutor): Pet
    + atualizarPeso(novoPeso): void
    + validar(): boolean            // nome e espécie obrigatórios
```

#### Classe `Tutor`

```
Classe Tutor
  Atributos:
    - id: TutorId
    - nome: String
    - cpf: CPF                      // value object com validação

  Métodos:
    + cadastrar(nome, cpf): Tutor
    + cadastrarPet(nome, especie): Pet
    + agendarConsulta(pet, veterinario, dataHora): Consulta
    + listarPets(): List<Pet>
```

#### Classe `Diagnostico`

```
Classe Diagnostico
  Atributos:
    - id: DiagnosticoId
    - descricao: String
    - dataRegistro: DataHora
    - consulta: Consulta          // referência à consulta dona
    - revisado: boolean

  Métodos:
    + registrar(descricao, consulta): Diagnostico
    + revisar(novaDescricao): void
    + validar(): boolean          // consulta deve estar finalizada ou em atendimento
```

### 2. Colaborações no fluxo completo

```
Tutor.agendarConsulta(pet, veterinario, dataHora)
    │
    ├── valida: pet pertence ao tutor?
    ├── valida: veterinario disponível?
    │
    └── cria → Consulta (status: Agendada)
              ├── referencia: Pet
              ├── referencia: Tutor
              └── referencia: Veterinario

Veterinario.iniciarConsulta(consulta)
    │
    └── consulta.iniciar()
              └── status: Agendada → EmAtendimento

Veterinario.registrarDiagnostico(consulta, descricao)
    │
    ├── cria → Diagnostico.registrar(descricao, consulta)
    │
    └── consulta.registrarDiagnostico(diagnostico)
              └── vincula diagnóstico à consulta

Veterinario.finalizarConsulta(consulta)
    │
    └── consulta.finalizar()
              ├── verifica: diagnostico != null
              └── status: EmAtendimento → Finalizada
```

**Fluxo em linguagem de domínio:**

1. `Tutor` agenda → `Consulta` nasce em estado `Agendada`
2. `Veterinario` inicia → `Consulta.iniciar()` muda o status
3. `Veterinario` registra → `Diagnostico` é criado e vinculado à `Consulta`
4. `Veterinario` finaliza → `Consulta.finalizar()` valida diagnóstico e encerra

### 3. Decisão não óbvia — Quem cria o `Diagnóstico`?

**Opção A:** `Consulta` cria o diagnóstico internamente  
**Opção B:** `Veterinario` cria e passa para `Consulta`  
**Opção C:** `Diagnostico` se auto-registra via factory

**Escolha recomendada: Opção B — `Veterinario` cria, `Consulta` recebe**

| Critério | Análise |
|---|---|
| **Responsabilidade de domínio** | No negócio, o veterinário registra o diagnóstico — não a consulta sozinha |
| **Invariante** | "Diagnóstico pertence a exatamente uma consulta" → `Consulta.registrarDiagnostico()` valida e vincula |
| **Information Expert** | `Veterinario` tem o conhecimento clínico; `Consulta` tem o contexto do atendimento |
| **Colaboração natural** | Veterinário age sobre a consulta em andamento — padrão que veremos em CRC cards |

```
Veterinario.registrarDiagnostico(consulta, descricao):
    diagnostico = Diagnostico.registrar(descricao, consulta)
    consulta.registrarDiagnostico(diagnostico)
```

`Consulta` não cria o diagnóstico — **aceita e valida** o vínculo. Isso protege a invariante "consulta finalizada exige diagnóstico" sem misturar responsabilidades clínicas com controle de ciclo de vida.

---

## 10. Esclarecimento — Por que Consulta e Diagnóstico parecem se "registrar" mutuamente?

### Não são duas inscrições simétricas

Os dois métodos parecem fazer a mesma coisa porque ambos usam o verbo **"registrar"**, mas cada um tem um papel diferente:

| Método | O que realmente faz | Quem é o "dono" da ação |
|---|---|---|
| `Diagnostico.registrar(descricao, consulta)` | **Cria** o diagnóstico já vinculado a uma consulta | O diagnóstico nasce sabendo a quem pertence |
| `Consulta.registrarDiagnostico(diagnostico)` | **Aceita e valida** o vínculo no ciclo de vida da consulta | A consulta controla se pode receber diagnóstico |

- O `Diagnostico` não "registra a consulta" no sentido de alterar a consulta — apenas **recebe a consulta como dado obrigatório na criação**.
- A `Consulta` precisa de um método próprio porque valida a invariante "não pode ser finalizada sem diagnóstico".

### Versão mais limpa (recomendada)

Em relacionamentos fortes (composição), um lado deve ser o ponto único de criação:

```
Veterinario.registrarDiagnostico(consulta, descricao):
    consulta.adicionarDiagnostico(descricao)
```

Dentro de `Consulta`:

```
Consulta.adicionarDiagnostico(descricao):
    validar: status == EmAtendimento
    validar: ainda não tem diagnóstico
    this.diagnostico = new Diagnostico(descricao, this)
```

Aqui só a `Consulta` cria o diagnóstico; o `Diagnostico` recebe a referência no construtor; o `Veterinario` continua coordenando o fluxo clínico.

### Regra prática

> **Em relacionamentos fortes, um lado deve ser o ponto único de criação e validação.**

Se dois métodos com nomes parecidos são necessários para amarrar o mesmo vínculo, o mapeamento ainda pode ser simplificado.
