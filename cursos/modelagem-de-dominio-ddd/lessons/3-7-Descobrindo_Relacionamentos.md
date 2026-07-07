---
module_number: 3
lesson_in_module: 7
lesson_number: 3-7
lesson_name: Descobrindo Relacionamentos
captured_date: 2026-07-07
course: modelagem-de-dominio-ddd
---

# Aula: Descobrindo Relacionamentos

**Módulo 3 — Análise de Conceitos**

---

## 1. Introdução

Até aqui você analisou conceitos **por dentro**: responsabilidades, comportamentos, estados e invariantes. Um `Pedido` tem itens, estados e regras — mas **com quem ele se relaciona?** E **como** essas ligações afetam o modelo?

Nesta aula você vai aprender a descobrir e modelar **relacionamentos** entre conceitos de domínio.

**Por que isso importa?** Conceitos isolados são incompletos. Um `Pedido` sem relação com `Cliente`, `Item` e `Pagamento` não conta a história do negócio. Relacionamentos revelam dependências, donos de decisão e regras que atravessam conceitos — por exemplo: *"quem pode cancelar o quê?"* ou *"o que acontece com os itens quando o pedido é cancelado?"*

**Onde será útil?** Ao montar catálogos de conceitos, desenhar diagramas, decidir agregados (Módulo 5), definir invariantes que cruzam entidades e preparar o terreno para os módulos de Relacionamentos e OOA.

---

## 2. Teoria

### Conceitos não vivem sozinhos

Pense no domínio como uma rede, não como uma lista de cartões soltos:

```
┌──────────┐         ┌──────────┐
│ Cliente  │────────▶│  Pedido  │
└──────────┘  faz    └────┬─────┘
                          │ contém
                          ▼
                     ┌──────────┐
                     │   Item   │
                     └──────────┘
```

Cada linha representa uma **relação** com significado de negócio. Descobrir relacionamentos é descobrir **como o domínio se conecta**.

### Como descobrir relacionamentos

Relacionamentos aparecem quando você observa:

| Fonte | Pergunta que revela a relação |
|---|---|
| **Comportamentos** | *"Quem precisa existir para esta ação acontecer?"* |
| **Estados** | *"O estado de A muda quando B muda?"* |
| **Invariantes** | *"Esta regra envolve mais de um conceito?"* |
| **Linguagem ubíqua** | *"O especialista usa verbos de ligação?"* — *"o pedido **pertence ao** cliente"* |
| **Responsabilidades** | *"Quem colabora com quem para cumprir esta responsabilidade?"* |

A pergunta central:

> **"Este conceito precisa de outro conceito para existir, operar ou fazer sentido?"**

### Tipos básicos de relacionamento (nível de análise)

Nesta fase, foque em três ideias — os detalhes formais virão no Módulo 9:

**1. Associação** — dois conceitos se conhecem e interagem, sem hierarquia forte.

> `Cliente` ↔ `Pedido` — um cliente faz pedidos; um pedido pertence a um cliente.

**2. Dependência** — um conceito **precisa** do outro para executar algo, mas não necessariamente o "possui".

> `Pedido` → `ServiçoDePagamento` — o pedido depende do pagamento para ser confirmado, mas o pagamento pode existir em outro contexto.

**3. Composição / propriedade** — um conceito **contém** ou **é dono** do outro; o filho não faz sentido sem o pai.

> `Pedido` ◆─ `ItemDoPedido` — um item de pedido sem pedido não existe no domínio.

```
Associação:     A ──── B        (se conhecem)
Dependência:    A ──▶ B          (A precisa de B)
Composição:     A ◆── B          (A é dono de B)
```

### Cardinalidade — quantos de cada lado?

Toda relação tem **multiplicidade**:

| Notação | Significado | Exemplo |
|---|---|---|
| 1 | exatamente um | Um pedido tem **um** cliente |
| 0..1 | zero ou um | Um pedido pode ter **zero ou um** cupom |
| 1..* | um ou mais | Um pedido tem **um ou mais** itens |
| 0..* | zero ou mais | Um cliente pode ter **zero ou mais** pedidos |

Pergunte sempre:

> *"Quantos B podem existir para um A? E quantos A para um B?"*

### Navegabilidade — de qual lado você "enxerga" o outro?

Nem toda relação precisa ser bidirecional no modelo.

- `Pedido` → `Cliente`: o pedido sabe de quem é.
- `Cliente` → `Pedido[]`: o cliente pode listar seus pedidos.

Pergunta útil:

> *"Na prática do negócio, quem precisa consultar quem?"*

Modelar navegação em **ambas as direções** sem necessidade aumenta acoplamento. Comece pela direção que o negócio realmente usa.

### Relacionamentos carregam regras

Uma relação não é só uma seta — ela pode implicar invariantes:

| Relação | Invariante implícita |
|---|---|
| `Pedido` contém `Item` | Pedido finalizado deve ter ≥ 1 item |
| `Pedido` pertence a `Cliente` | Pedido sempre tem cliente identificado |
| `Matrícula` vincula `Aluno` e `Turma` | Aluno não pode estar matriculado duas vezes na mesma turma |

Ao descobrir uma relação, pergunte imediatamente:

> *"Que regra esta ligação impõe?"*

### O que registrar ao documentar um relacionamento

Para cada relação descoberta, documente:

1. **Conceito A** e **Conceito B**
2. **Tipo** (associação, dependência, composição)
3. **Verbo da relação** na linguagem ubíqua (*"contém"*, *"pertence a"*, *"é pago por"*)
4. **Cardinalidade** em ambos os lados
5. **Navegabilidade** necessária
6. **Invariantes** que a relação gera ou protege

---

## 3. Exemplos simples

### Exemplo 1: E-commerce

Conceitos já analisados: `Cliente`, `Pedido`, `ItemDoPedido`, `Pagamento`.

| De | Para | Tipo | Verbo | Cardinalidade | Invariante |
|---|---|---|---|---|---|
| Cliente | Pedido | Associação | faz | 1 → 0..* | Cliente ativo pode fazer pedidos |
| Pedido | ItemDoPedido | Composição | contém | 1 → 1..* | Pedido finalizado tem ≥ 1 item |
| Pedido | Pagamento | Dependência | é pago por | 1 → 0..1 | Pedido confirmado exige pagamento aprovado |
| ItemDoPedido | Produto | Associação | referencia | * → 1 | Item referencia produto existente |

Observe como as invariantes das aulas anteriores **emergem das relações**: *"pedido finalizado tem itens"* veio da composição `Pedido` ◆─ `ItemDoPedido`.

### Exemplo 2: Sistema de reservas

Conceitos: `Hóspede`, `Reserva`, `Quarto`, `Período`.

```
Hóspede ──faz──▶ Reserva ──reserva──▶ Quarto
                    │
                    └──durante──▶ Período
```

| Relação | Descoberta via |
|---|---|
| Hóspede faz Reserva | Comportamento: *"hóspede solicita reserva"* |
| Reserva reserva Quarto | Invariante: *"uma reserva ocupa exatamente um quarto por período"* |
| Reserva durante Período | Estado: reserva tem data início/fim |

Pergunta que revelou `Reserva → Período`:

> *"O que define se duas reservas conflitam?"* → o **mesmo quarto no mesmo período**.

### Exemplo 3: Matrícula escolar

```
Aluno ──é matriculado em──▶ Turma
  │                            │
  └──gera──▶ Matrícula ◀───────┘
```

`Matrícula` surgiu como conceito **intermediário** ao mapear a relação muitos-para-muitos entre `Aluno` e `Turma`. Isso é comum: relacionamentos complexos frequentemente revelam conceitos que você ainda não tinha no glossário.

---

## 4. Casos de borda

**Relação implícita vs. explícita**
Às vezes o negócio trata algo como relação, mas na prática é um atributo. `Endereço` do cliente: é um conceito separado ou parte do `Cliente`? Depende do domínio — se endereços têm ciclo de vida próprio (múltiplos, histórico), vira relação; se é só um dado simples, pode ser valor embutido.

**Relação que parece composição, mas não é**
`Funcionário` e `Departamento`: o funcionário pertence ao departamento, mas **não deixa de existir** se o departamento for desativado. Isso é associação com cardinalidade, não composição.

**Relações circulares**
`Pedido` depende de `Pagamento`, que referencia `Pedido`. Ciclos existem no domínio real. Documente-os, mas evite implementar dependências circulares diretas — um dos lados geralmente é o "dono" da relação.

**Relações que mudam com o tempo**
Hoje `Pedido` pertence a `Cliente`. Amanhã o negócio permite transferir pedidos. Relacionamentos também evoluem — registre a regra vigente e marque incertezas.

**Conceito de ligação (associative concept)**
Quando dois conceitos têm relação rica (com estado, comportamento e invariantes próprios), a relação vira um conceito: `Matrícula`, `ItemDoPedido`, `LinhaDeFatura`. Não force tudo como seta simples.

---

## 5. Erros comuns

**Modelar só os conceitos "de cima"**
Listar `Cliente`, `Pedido`, `Produto` sem as relações deixa o modelo inútil para implementação. Sempre desenhe as ligações.

**Assumir composição onde há apenas associação**
Tratar `Funcionário` como parte de `Empresa` (composição) quando na verdade é associação gera regras erradas — ex.: deletar empresa não deveria deletar histórico de funcionários.

**Ignorar cardinalidade**
Dizer *"Pedido tem Itens"* sem definir *"quantos?"* deixa invariantes ambíguas. Sempre especifique 0..*, 1..*, etc.

**Navegação bidirecional por padrão**
Fazer todo conceito conhecer todos os outros "porque pode ser útil um dia" infla o modelo. Modele a navegação que o negócio precisa agora.

**Esquecer o verbo**
Uma seta sem verbo (*"A → B"*) é ambígua. *"A contém B"* e *"A referencia B"* têm significados e invariantes diferentes.

**Confundir dependência técnica com relação de domínio**
`Pedido` usar um `RepositórioDePedido` é dependência de infraestrutura, não relação de domínio. Foque nas relações que o **especialista de negócio** reconheceria.

---

## 6. Boas práticas

1. **Use a linguagem ubíqua nos verbos** — *"contém"*, *"pertence a"*, *"é emitido por"*, *"bloqueia"*.
2. **Descubra relações a partir de comportamentos** — cada ação que envolve dois conceitos é candidata a relação.
3. **Documente cardinalidade sempre** — é uma das decisões mais baratas e mais valiosas da análise.
4. **Pergunte sobre cascata** — *"Se A for removido, o que acontece com B?"* — revela composição vs. associação.
5. **Desenhe diagramas simples** — caixas e setas com verbos bastam; não precisa de UML completo nesta fase.
6. **Revise invariantes cruzadas** — toda relação nova: verifique se gera ou quebra alguma regra existente.
7. **Procure conceitos de ligação** — relações com estado e comportamento próprios merecem virar conceitos explícitos.

---

## 7. Resumo da aula

- Conceitos de domínio se conectam por **relacionamentos** com significado de negócio.
- Descubra relações observando **comportamentos**, **estados**, **invariantes** e a **linguagem ubíqua**.
- Três tipos básicos nesta fase: **associação**, **dependência** e **composição/propriedade**.
- Toda relação precisa de **cardinalidade**, **verbo** e **navegabilidade** consciente.
- Relacionamentos frequentemente **revelam invariantes** e **conceitos intermediários** (como `ItemDoPedido` ou `Matrícula`).
- Documente: tipo, verbo, cardinalidade, navegação e regras associadas.

---

## 8. Exercício

Considere um domínio de **biblioteca** com os conceitos já identificados:

- `Livro`
- `Exemplar` (cópia física de um livro)
- `Usuário`
- `Empréstimo`

**Sua tarefa:**

1. Identifique **todas as relações** entre esses quatro conceitos.
2. Para cada relação, defina: **tipo**, **verbo** (linguagem ubíqua), **cardinalidade** e **navegabilidade**.
3. Liste **pelo menos 3 invariantes** que emergem dessas relações.
4. Verifique se alguma relação deveria ser um **conceito de ligação** com identidade própria — justifique.

Use apenas o que foi ensinado nesta aula e nas aulas anteriores do Módulo 3. Desenhe um diagrama simples se ajudar.

---

## 9. Resposta do exercício

### Diagrama de referência

```
┌─────────┐
│  Livro  │ (título, ISBN — catálogo)
└────┬────┘
     │ possui (catálogo)
     ▼
┌──────────┐      realiza        ┌──────────┐
│ Exemplar │◀────────────────────│ Usuário  │
└────┬─────┘                     └────┬─────┘
     │                                │
     │ é objeto de                    │ participa de
     ▼                                ▼
              ┌──────────────┐
              │  Empréstimo  │  ← conceito de ligação
              └──────────────┘
```

### 1 e 2. Relações identificadas

| De | Para | Tipo | Verbo (linguagem ubíqua) | Cardinalidade | Navegabilidade |
|---|---|---|---|---|---|
| **Livro** | **Exemplar** | Composição (catálogo) | *possui* / *é exemplar de* | 1 → 0..* | Livro → Exemplares; Exemplar → Livro |
| **Usuário** | **Empréstimo** | Associação | *realiza* / *pertence a* | 1 → 0..* | Usuário → Empréstimos; Empréstimo → Usuário |
| **Exemplar** | **Empréstimo** | Associação | *é objeto de* / *envolve* | 1 → 0..* | Exemplar → Empréstimos; Empréstimo → Exemplar |
| **Usuário** | **Exemplar** | — (indireta) | via `Empréstimo` | — | Não navegar diretamente |

**Por que não há relação direta Usuário ↔ Livro?**

O usuário empresta um **exemplar físico**, não o livro abstrato do catálogo. Um livro pode ter dezenas de exemplares; a relação correta passa pelo exemplar (e pelo empréstimo).

**Por que não há relação direta Livro ↔ Empréstimo?**

O empréstimo registra qual **cópia física** saiu da biblioteca. Dois exemplares do mesmo livro geram empréstimos distintos.

### 3. Invariantes que emergem das relações

| # | Invariante | Origem |
|---|---|---|
| 1 | Um exemplar **disponível** não pode ter mais de um empréstimo **ativo** ao mesmo tempo | `Exemplar` ↔ `Empréstimo` |
| 2 | Todo empréstimo deve referenciar **exatamente um** exemplar e **exatamente um** usuário | composição do `Empréstimo` |
| 3 | Um exemplar sempre pertence a **um único** livro do catálogo | `Livro` ◆─ `Exemplar` |
| 4 | *(bônus)* Um usuário **suspenso** não pode iniciar novo empréstimo | `Usuário` → `Empréstimo` |
| 5 | *(bônus)* Empréstimo ativo deve ter data de início; empréstimo devolvido deve ter data de devolução | estado do `Empréstimo` |

### 4. Conceito de ligação — `Empréstimo`

**Sim — `Empréstimo` é um conceito de ligação com identidade própria.**

Justificativa:

| Critério | `Empréstimo` |
|---|---|
| Identidade própria | Cada empréstimo tem código/registro único |
| Estado próprio | ativo, devolvido, atrasado, renovado |
| Comportamento próprio | renovar, devolver, calcular multa |
| Invariantes próprias | datas, prazos, limite de renovações |
| Histórico | o mesmo usuário pode emprestar o mesmo exemplar várias vezes em momentos diferentes |

Sem `Empréstimo` como conceito explícito, a relação muitos-para-muitos entre `Usuário` e `Exemplar` ficaria sem lugar para guardar **quando** ocorreu, **por quanto tempo** e **em qual estado** está.

**`Exemplar` não é conceito de ligação** — é entidade com ciclo de vida próprio (aquisição, baixa, manutenção), embora dependa do `Livro`.

**`Livro` vs `Exemplar`:** a distinção catálogo/cópia física é decisão de modelagem importante. Sem ela, regras como *"este exemplar está emprestado"* ficam ambíguas quando há várias cópias do mesmo título.

### Autoavaliação rápida

Você acertou se:

- separou `Livro` (catálogo) de `Exemplar` (cópia física);
- tratou `Empréstimo` como conceito central, não só como seta;
- definiu cardinalidade (especialmente: exemplar com no máximo 1 empréstimo ativo);
- listou invariantes que cruzam mais de um conceito.
