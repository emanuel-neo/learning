---
module_number: 3
lesson_in_module: 9
lesson_number: 3-9
lesson_name: Quando Fundir Conceitos
captured_date: 2026-07-07
course: modelagem-de-dominio-ddd
---

# Aula: Quando Fundir Conceitos

**Módulo 3 — Análise de Conceitos**

---

## 1. Introdução

Na aula anterior você aprendeu **quando dividir** um conceito que cresceu demais, misturou responsabilidades ou ficou difícil de entender. Agora vamos olhar para o movimento oposto:

> **Dois (ou mais) conceitos no modelo representam, na verdade, a mesma coisa no domínio?**

Fundir conceitos é **unir** partes do modelo que foram separadas demais, que não fazem sentido sozinhas ou que criam complexidade artificial sem ganho real de clareza. É uma decisão de **simplificação consciente** — não de "juntar tudo num blob".

**Por que isso importa?** Modelos superfragmentados também prejudicam a linguagem ubíqua. Quando o especialista diz *"o pedido está atrasado"* e o time precisa consultar três conceitos (`Pedido`, `StatusDoPedido`, `PrazoDeEntrega`) para responder, o modelo está trabalhando contra o negócio, não a favor.

**Onde será útil?** Ao revisar catálogos de conceitos após entrevistas, eliminar nanoconceitos criados por engano, preparar agregados coesos (Módulo 5), reduzir navegação desnecessária entre objetos e alinhar o modelo com a forma como especialistas realmente pensam o domínio.

---

## 2. Teoria

### O sinal central: os conceitos não sobrevivem sozinhos?

Um conceito bem definido tem **identidade própria** no domínio — existe porque o negócio precisa falar sobre ele de forma independente. Quando dois conceitos **sempre aparecem juntos**, **sempre mudam juntos** e **nenhum dos dois faz sentido sem o outro**, desconfie: talvez sejam um só.

Pergunta diagnóstica:

> **"Se eu apagar um desses conceitos, o outro ainda teria uma razão clara de existir?"**

Se a resposta for não, provavelmente você tem **um conceito** disfarçado de dois.

### Sinais de que é hora de fundir

| Sinal | O que você observa | Exemplo |
|---|---|---|
| **Mudança sempre conjunta** | Alterar um conceito obriga a alterar o outro | `EnderecoDeEntrega` e `EnderecoDeCobranca` que nunca existem separados no fluxo |
| **Sem identidade na linguagem ubíqua** | Especialistas nunca usam um dos nomes sozinhos | Ninguém fala de `StatusDoPedido` — falam *"o pedido está cancelado"* |
| **Nanoconceito** | Um conceito tem uma única responsabilidade trivial | `DataDeCriacaoDoPedido` como conceito separado de `Pedido` |
| **Dados espelhados** | Informação duplicada entre conceitos que deveriam ser um | `Cliente` e `DadosPessoaisDoCliente` sempre 1:1 |
| **Navegação obrigatória** | Para entender qualquer coisa, você sempre salta entre A e B | Ver `Reserva` exige abrir `DetalhesDaReserva` em 100% dos casos |
| **Ciclo de vida idêntico** | Nascem, mudam e morrem exatamente no mesmo momento | `ItemDoPedido` e `PrecoDoItem` criados e destruídos com o item |
| **Responsabilidade indivisível** | A responsabilidade descrita pertence claramente a um só | `Autenticacao` + `Credenciais` que juntos significam "login do usuário" |
| **Separação técnica, não de domínio** | A divisão veio de padrão de código, não de regra de negócio | Separar `Entidade` e `DTO` como conceitos de domínio |

### O processo mental de fusão

Fundir não é "apagar nomes". Siga este fluxo:

```
┌─────────────────────────────────┐
│  1. Identificar o desconforto   │  ← navegação excessiva, nomes que ninguém usa
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  2. Mapear o que cada conceito  │  ← responsabilidades, estados, invariantes
│     faz hoje                    │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  3. Verificar co-mudança        │  ← mudam juntos? nascem juntos? morrem juntos?
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  4. Validar com linguagem       │  ← o especialista reconhece o nome unificado?
│     ubíqua                      │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  5. Escolher o conceito que     │  ← preferir o nome que o domínio já usa
│     sobrevive                   │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  6. Redistribuir invariantes    │  ← todas as regras ficam no conceito unificado
│     e relacionamentos           │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  7. Validar com especialistas   │  ← o modelo ficou mais simples E mais fiel?
└─────────────────────────────────┘
```

### Quando **não** fundir (mesmo parecendo redundante)

| Situação | Por que manter separado |
|---|---|
| **Ciclos de vida diferentes** | `Aluno` e `Matrícula` — o aluno existe antes e depois da matrícula |
| **Invariantes independentes** | Regras que mudam por motivos distintos |
| **Donos de decisão diferentes** | Times ou stakeholders distintos cuidam de cada parte |
| **Reutilização em contextos diferentes** | `Endereço` usado em cadastro, entrega e faturamento com regras distintas |
| **Limites de agregado ou contexto** | Conceitos em bounded contexts diferentes (Módulo 10) |
| **Variação real no domínio** | Às vezes A e B existem separados — fundir esconderia essa variação |

A regra de ouro:

> **Fundir quando a separação adiciona complexidade sem adicionar significado de negócio.**

---

## 3. Exemplos Simples

### Exemplo 1 — Nanoconceito de status

**Antes (fragmentado):**

```
Pedido ──possui──▶ StatusDoPedido
                      └── valor: "confirmado"
```

O especialista nunca diz *"o status do pedido está confirmado"*. Ele diz *"o pedido está confirmado"*.

**Depois (fundido):**

```
Pedido
  └── estado: confirmado
```

`StatusDoPedido` era um nanoconceito — existia só para guardar um atributo que já pertencia semanticamente a `Pedido`.

---

### Exemplo 2 — Dados sempre 1:1

**Antes:**

| Conceito | Responsabilidade |
|---|---|
| `Produto` | Identificador e nome |
| `DescricaoDoProduto` | Texto longo, imagens, SEO |

Na prática, **todo** produto tem exatamente uma descrição, criada junto, alterada junto, removida junta. Ninguém no domínio fala *"cadastre uma descrição para o produto"* como entidade separada — falam *"cadastre o produto"*.

**Depois:** `Produto` absorve a descrição como parte de si. A separação era técnica (tabela diferente no banco), não de domínio.

---

### Exemplo 3 — Par que não sobrevive sozinho

**Antes:**

```
Reserva ──possui──▶ PeriodoDaReserva
                      ├── checkIn
                      └── checkOut
```

Pergunta: existe `PeriodoDaReserva` sem `Reserva`? Não. Existe `Reserva` sem período? Também não — uma reserva sem datas não é reserva.

**Depois:** `Reserva` com `checkIn` e `checkOut` como atributos ou value object interno (`Periodo`), sem conceito separado no catálogo — a menos que `Periodo` seja reutilizado em outros contextos (ex.: contratos, locações).

---

## 4. Casos de Borda

### E quando a fusão esconde variação real?

Às vezes dois conceitos parecem 1:1 **hoje**, mas o domínio prevê que podem divergir **amanhã**.

> `Pedido` e `NotaFiscal` podem ser 1:1 no MVP, mas em alguns fluxos B2B uma nota pode agrupar vários pedidos.

Fundir cedo demais pode **travar** o modelo. Pergunte: *"o especialista já descreve cenários em que esses conceitos se separam?"* Se sim, mantenha separados mesmo que hoje sejam 1:1.

### Value Object vs. conceito separado

`Periodo` (check-in/check-out) pode ser um **objeto de valor** dentro de `Reserva` sem virar conceito de catálogo. Fundir não significa sempre "um único bloco" — às vezes significa **rebaixar** de conceito para atributo ou VO.

### Fusão parcial

Nem toda fusão é total. Você pode fundir `DadosPessoaisDoCliente` em `Cliente`, mas manter `EnderecoDeEntrega` separado se endereços têm ciclo de vida próprio (vários por cliente, histórico, etc.).

### Conceitos homônimos em contextos diferentes

`Conta` no contexto financeiro e `Conta` no contexto de autenticação **não** devem ser fundidos só porque o nome é igual. São conceitos diferentes em bounded contexts diferentes — fusão aqui seria erro.

---

## 5. Erros Comuns

| Erro | Por que acontece | Como evitar |
|---|---|---|
| **Fundir por preguiça de modelar** | "É mais fácil ter um `Pedido` gigante" | Fundir ≠ inflar. Cada fusão deve reduzir complexidade, não esconder problemas |
| **Fundir conceitos com ciclos de vida distintos** | Confundir "sempre juntos hoje" com "sempre juntos no domínio" | Pergunte sobre nascimento, mudança e fim de cada parte |
| **Ignorar a linguagem ubíqua** | Escolher nome técnico em vez do termo do especialista | O conceito que sobrevive deve ser o que o domínio já usa |
| **Fundir através de contextos** | Juntar modelos de sistemas integrados | Respeite bounded contexts; use ACL quando necessário |
| **Confundir fusão com agregado** | Achar que tudo dentro de um agregado é "um conceito" | Agregado é limite de consistência; conceito é unidade de significado |
| **Reagir à aula anterior** | Dividiu demais na aula de split e agora quer fundir tudo | Split e merge são ferramentas complementares, não pêndulo |

---

## 6. Boas Práticas

1. **Prefira o nome que o especialista usa** — se sobreviver um conceito, ele deve ser reconhecível na conversa do negócio.

2. **Documente o motivo da fusão** — *"Fundimos X em Y porque sempre mudam juntos e X não tem nome na linguagem ubíqua"*.

3. **Reavalie após entrevistas** — novas informações podem revelar que uma separação era artificial ou que uma fusão esconde variação.

4. **Meça complexidade antes e depois** — conte quantos saltos de navegação, quantos nomes e quantas regras cruzadas existiam. A fusão deve reduzir isso.

5. **Use o teste da remoção** — *"Se eu remover o conceito B, o que sobra em A cobre 100% do significado?"*

6. **Valide invariantes após fundir** — regras que estavam "divididas" entre dois conceitos podem ficar mais claras ou revelar conflitos escondidos.

7. **Não funda por otimização de banco** — decisões de persistência vêm depois (Módulo 13). O modelo de domínio reflete o negócio, não a tabela.

---

## 7. Resumo da Aula

- **Fundir** é unir conceitos que foram separados demais ou que não têm identidade independente no domínio.
- **Sinais principais:** mudança conjunta, nanoconceitos, dados espelhados 1:1, nomes ausentes na linguagem ubíqua, navegação sempre obrigatória.
- **Não fundir** quando há ciclos de vida, invariantes ou stakeholders distintos — ou quando a separação reflete variação real do negócio.
- **Processo:** identificar desconforto → mapear responsabilidades → verificar co-mudança → validar com linguagem ubíqua → escolher o conceito sobrevivente → redistribuir regras → validar com especialistas.
- Fundir é o complemento de dividir: o objetivo em ambos os casos é um modelo **mais fiel e mais simples**, não maior nem menor por padrão.
- Na próxima aula você verá **heurísticas de análise** — regras práticas que aceleram decisões de dividir, fundir e refinar conceitos.

---

## 8. Exercício

Considere o domínio de um **sistema de delivery de comida**. Durante a modelagem, o time criou os seguintes conceitos:

| Conceito | Responsabilidade |
|---|---|
| `Pedido` | Identificador do pedido e lista de itens |
| `StatusDoPedido` | Estado atual: recebido, em preparo, saiu para entrega, entregue, cancelado |
| `ValorDoPedido` | Subtotal, taxa de entrega, desconto e total |
| `EnderecoDeEntregaDoPedido` | Rua, número, complemento, bairro, CEP |
| `TempoEstimadoDeEntrega` | Previsão em minutos para chegada |

Na prática, o atendente do restaurante **sempre** consulta esses cinco conceitos juntos para responder qualquer pergunta sobre um pedido. O especialista de domínio diz coisas como *"o pedido 4521 está em preparo, custa R$ 38, vai para a Rua das Flores e chega em 25 minutos"* — nunca menciona `StatusDoPedido` ou `ValorDoPedido` como entidades separadas.

**Sua tarefa:**

1. Identifique **quais desses conceitos** deveriam ser fundidos em `Pedido` e **justifique** com pelo menos um sinal da tabela desta aula.
2. Para **um conceito que você manteria separado** (se houver algum), explique por que a fusão seria um erro.
3. Descreva como ficaria o **`Pedido` após a fusão** — liste responsabilidades, estados e atributos principais.
4. Cite **uma invariante** que ficaria mais clara (ou mais difícil de esconder) depois da fusão.

---

## 9. Resposta do Exercício

### 1. Conceitos a fundir em `Pedido`

| Conceito | Fundir? | Sinal | Justificativa |
|---|---|---|---|
| **`StatusDoPedido`** | ✅ Sim | Sem identidade na linguagem ubíqua | O atendente diz *"o pedido está em preparo"*, nunca *"o status do pedido está em preparo"*. É nanoconceito que guarda um atributo de estado. |
| **`ValorDoPedido`** | ✅ Sim | Mudança sempre conjunta + navegação obrigatória | Ao alterar itens do pedido, subtotal e total mudam junto. Ninguém fala de "valor do pedido" como entidade — é parte do pedido. |
| **`EnderecoDeEntregaDoPedido`** | ✅ Sim | Ciclo de vida idêntico + sem identidade na LU | O endereço nasce com o pedido, morre com o pedido (ou fica congelado como snapshot). O especialista diz *"o pedido vai para a Rua das Flores"*. |
| **`TempoEstimadoDeEntrega`** | ✅ Sim | Mudança sempre conjunta + navegação obrigatória | A previsão muda quando o status muda (saiu para entrega → recalcula). Sempre consultado junto; não existe sem o pedido. |

**Resumo:** os quatro conceitos satélites devem ser absorvidos por `Pedido`. `Pedido` original já era o núcleo — os outros eram fragmentações artificiais.

### 2. Conceito que poderia permanecer separado (e por quê)

Neste cenário específico, **nenhum dos cinco precisa permanecer separado** — todos são 1:1 com `Pedido` e sem identidade independente.

Porém, se o domínio **evoluísse** para permitir múltiplos endereços ou reentregas, `EnderecoDeEntregaDoPedido` poderia **voltar a ser separado**:

> *"O pedido foi reenviado para outro endereço após falha na entrega."*

Aqui o endereço ganha **ciclo de vida próprio** (histórico de tentativas) — fundir esconderia variação real. Essa é a exceção que prova a regra: fundir quando a separação não agrega significado **hoje**, mas reavaliar quando o domínio revela variação.

### 3. `Pedido` após a fusão

```
Pedido
├── identificador
├── itens[]
├── estado: recebido | em_preparo | saiu_para_entrega | entregue | cancelado
├── valores
│   ├── subtotal
│   ├── taxaDeEntrega
│   ├── desconto
│   └── total
├── enderecoDeEntrega (value object)
│   ├── rua, numero, complemento, bairro, cep
└── tempoEstimadoDeEntrega (minutos)
```

| Aspecto | Conteúdo |
|---|---|
| **Responsabilidades** | Registrar a solicitação de compra; manter itens, valores, destino e previsão; controlar transições de estado |
| **Estados** | `recebido` → `em_preparo` → `saiu_para_entrega` → `entregue` (ou `cancelado` em qualquer ponto antes de `entregue`) |
| **Atributos principais** | identificador, itens, subtotal, taxa, desconto, total, endereço de entrega, tempo estimado |
| **Relacionamentos** | `Pedido` **pertence a** `Cliente`; `Pedido` **contém** `ItemDoPedido`; `Pedido` **é preparado por** `Restaurante` |

### 4. Invariante mais clara após a fusão

> **"Pedido cancelado não pode ter estado `saiu_para_entrega` nem `entregue`."**

**Antes da fusão:** essa regra estava espalhada — parte em `Pedido`, parte em `StatusDoPedido`. Era fácil implementar cancelamento sem validar o status, porque a invariante "morava" no conceito errado.

**Depois da fusão:** a regra vive inteira em `Pedido`, onde o especialista já pensa: *"se o pedido foi cancelado, ele não saiu para entrega"*. Impossível esconder a inconsistência em outro conceito.

Outra invariante que ganha clareza:

> **"O total do pedido deve ser igual a subtotal + taxaDeEntrega - desconto."**

Com `ValorDoPedido` separado, essa regra parecia "do valor". Na verdade, é regra do **pedido como um todo** — fundir torna óbvio que `Pedido` é responsável por manter coerência financeira interna.

### Reflexão final

A fusão reduziu cinco consultas para uma, alinhou o modelo com a fala do atendente e concentrou invariantes onde pertencem. O teste final: pergunte ao especialista *"me fale sobre o pedido 4521"* — se a resposta natural mapeia para um único conceito, o modelo está no caminho certo.
