---
module_number: 1
lesson_in_module: 3
lesson_number: 1-3
lesson_name: Functions and Methods
captured_date: 2026-07-06
course: unity
---

# Lição 1.3 — Funções e Métodos

**Tópico 1:** Fundamentos de C# para Programadores  
**Objetivo:** Organizar código com funções e entender escopo

---

## 1. Introdução

Nas lições anteriores você escreveu lógica **inline** — variáveis, condicionais e loops direto no fluxo do programa. Isso funciona para exemplos pequenos, mas um card game real cresce rápido: validar cartas, calcular dano, processar eventos de rede, atualizar UI…

Nesta lição você vai aprender a **organizar código em métodos** — blocos nomeados e reutilizáveis que recebem entrada, fazem um trabalho e (opcionalmente) retornam um resultado.

Vamos cobrir:

- Declaração de métodos: retorno, nome, parâmetros
- Escopo de variáveis (local vs. escopo externo)
- Parâmetros: valor, `ref`, `out` e valores padrão
- Sobrecarga de métodos (overloading)
- Métodos `static` vs. instância
- Expression-bodied members (`=>`)
- Quando extrair lógica para um método

**Por que isso importa?** Código duplicado é a principal fonte de bugs em jogos. Se a regra "carta jogável" aparece em 5 lugares diferentes, uma mudança quebra o jogo em algum deles. Métodos centralizam a lógica.

**Onde você vai usar no projeto?** `CanPlayCard()`, `CalculateDamage()`, `ProcessWebSocketMessage()` — cada um encapsula uma responsabilidade clara do card game.

---

## 2. Teoria

### 2.1 Método vs. função — terminologia em C#

Em TypeScript e Go você fala em **funções**. Em C#, a unidade básica dentro de uma classe chama-se **método**. Fora de classes (C# 9+ top-level statements), funções livres existem, mas em Unity **quase tudo vive dentro de classes** — especialmente `MonoBehaviour`.

Por enquanto, trate **método = função dentro de uma classe**. A sintaxe é a mesma ideia que você já conhece.

### 2.2 Anatomia de um método

```csharp
// retorno   nome            parâmetros
//    ↓        ↓                  ↓
bool CanPlayCard(int currentMana, int cardCost, bool isMyTurn)
{
    return isMyTurn && currentMana >= cardCost;
}
```

| Parte | Função |
|-------|--------|
| Tipo de retorno | O que o método devolve (`bool`, `int`, `string`, `void`) |
| Nome | Identificador descritivo em PascalCase (convenção C#) |
| Parâmetros | Entrada tipada que o método recebe |
| Corpo `{ }` | Lógica executada |
| `return` | Devolve valor e encerra o método (exceto `void`) |

**`void`** = método que não retorna nada (como uma função TS sem return, ou Go sem valor de retorno).

Comparação rápida:

```go
// Go
func CanPlayCard(currentMana, cardCost int, isMyTurn bool) bool {
    return isMyTurn && currentMana >= cardCost
}
```

```typescript
// TypeScript
function canPlayCard(currentMana: number, cardCost: number, isMyTurn: boolean): boolean {
    return isMyTurn && currentMana >= cardCost;
}
```

```csharp
// C#
bool CanPlayCard(int currentMana, int cardCost, bool isMyTurn)
{
    return isMyTurn && currentMana >= cardCost;
}
```

Note: C# usa **PascalCase** para métodos (`CanPlayCard`), enquanto TS/Go tendem a **camelCase**. Em Unity, siga PascalCase para métodos públicos.

### 2.3 Chamando métodos

```csharp
bool result = CanPlayCard(5, 3, true);

// ou com variáveis
int mana = 5;
int cost = 3;
bool myTurn = true;
bool result = CanPlayCard(mana, cost, myTurn);
```

A ordem dos argumentos deve corresponder à ordem dos parâmetros — salvo quando usar **argumentos nomeados** (veja abaixo).

### 2.4 Escopo — onde uma variável "existe"

**Escopo** define onde uma variável é visível e acessível.

```csharp
int globalScore = 0; // escopo de classe (campo) — veremos melhor na lição 1.4

void PlayTurn()
{
    int currentMana = 5; // escopo local — existe só dentro de PlayTurn()

    if (currentMana >= 3)
    {
        int cardCost = 3; // escopo do bloco if — existe só dentro das chaves
    }

    // cardCost aqui → ERRO de compilação, não existe neste escopo
}
```

Regras essenciais:

| Escopo | Onde declarar | Visível onde |
|--------|---------------|--------------|
| **Local** | Dentro de um método ou bloco `{ }` | Só dentro daquele bloco |
| **Parâmetro** | Assinatura do método | Corpo inteiro do método |
| **Campo de classe** | Nível da classe | Todos os métodos da classe (lição 1.4) |

**Shadowing:** uma variável local com o mesmo nome de um parâmetro ou campo "esconde" o externo dentro do bloco. Evite — causa confusão.

### 2.5 Parâmetros por valor (padrão)

Em C#, tipos primitivos (`int`, `float`, `bool`) são passados **por valor** — o método recebe uma **cópia**:

```csharp
void SpendMana(int mana, int cost)
{
    mana -= cost; // modifica a CÓPIA local
}

int playerMana = 5;
SpendMana(playerMana, 3);
// playerMana ainda é 5!
```

Para modificar o original, use `ref` ou `out` (ou retorne o novo valor — muitas vezes a opção mais clara).

### 2.6 `ref` — passa referência, exige valor inicial

```csharp
void SpendMana(ref int mana, int cost)
{
    mana -= cost; // modifica o ORIGINAL
}

int playerMana = 5;
SpendMana(ref playerMana, 3);
// playerMana agora é 2
```

Chamada exige `ref` nos dois lados. A variável **deve estar inicializada** antes.

### 2.7 `out` — saída obrigatória, não exige valor inicial

Útil quando o método precisa **retornar mais de um valor** ou indicar sucesso/falha:

```csharp
bool TryParseCardId(string input, out int cardId)
{
    return int.TryParse(input, out cardId);
}

if (TryParseCardId("42", out int id))
{
    // id disponível aqui
}
```

`out` comunica: "este parâmetro é uma **saída** que eu vou preencher". Você já viu isso com `int.TryParse` na lição 1.1.

### 2.8 Parâmetros com valor padrão

```csharp
void LogAction(string action, int playerId = 0)
{
    // se playerId não for passado, usa 0
}

LogAction("play_card");       // playerId = 0
LogAction("play_card", 42);   // playerId = 42
```

Parâmetros com default devem ficar **por último** na lista.

### 2.9 Argumentos nomeados

Permite passar parâmetros fora de ordem, melhorando legibilidade:

```csharp
bool CanPlayCard(int currentMana, int cardCost, bool isMyTurn, bool isStunned = false)
{
    return isMyTurn && !isStunned && currentMana >= cardCost;
}

// legível mesmo com muitos parâmetros
bool result = CanPlayCard(
    cardCost: 3,
    currentMana: 5,
    isMyTurn: true
);
```

Muito útil em métodos com 4+ parâmetros — comum em validações de card game.

### 2.10 Sobrecarga (overloading)

Mesmo nome, **assinaturas diferentes** (parâmetros distintos):

```csharp
int CalculateDamage(int attack, int defense)
{
    return attack - defense;
}

int CalculateDamage(int attack, int defense, float multiplier)
{
    return (int)((attack - defense) * multiplier);
}

// compilador escolhe qual chamar
int basic = CalculateDamage(8, 3);       // usa versão 2 params
int boosted = CalculateDamage(8, 3, 1.5f); // usa versão 3 params
```

O retorno **sozinho** não diferencia overloads — os parâmetros precisam ser diferentes.

### 2.11 Métodos `static`

```csharp
static int ClampMana(int value, int max)
{
    if (value < 0) return 0;
    if (value > max) return max;
    return value;
}

// chamada sem instância
int safe = ClampMana(15, 10); // retorna 10
```

- **`static`**: pertence à **classe**, não a uma instância específica
- Útil para funções utilitárias puras (sem estado)
- Em Unity, `MonoBehaviour` raramente usa static para lógica de jogo — preferimos instâncias. Static aparece em helpers e singletons (com cuidado)

### 2.12 Expression-bodied members (`=>`)

Para métodos simples de uma linha:

```csharp
bool CanPlayCard(int mana, int cost, bool isMyTurn)
    => isMyTurn && mana >= cost;

int CalculateDamage(int attack, int defense)
    => attack - defense;
```

Equivalente a `{ return ...; }`, mais conciso. Use quando a lógica cabe em **uma expressão legível**.

### 2.13 Quando extrair um método?

Extraia quando:

1. **Repetição** — a mesma lógica aparece 2+ vezes
2. **Nomeação** — um bloco de 10 linhas ganha clareza com um nome (`ValidatePlayAction`)
3. **Testabilidade** — lógica isolada é mais fácil de verificar
4. **Responsabilidade única** — o método faz **uma coisa** bem definida

Não extraia prematuramente — um método de 2 linhas usado uma vez só pode ser over-engineering.

---

## 3. Exemplos Simples

### Exemplo 1 — Validar jogada (método básico)

```csharp
bool CanPlayCard(int currentMana, int cardCost, bool isMyTurn, bool isStunned)
{
    if (!isMyTurn) return false;
    if (isStunned) return false;
    return currentMana >= cardCost;
}
```

Guard clauses + return antecipado — padrão que você verá muito em Unity.

### Exemplo 2 — Calcular dano (expression-bodied)

```csharp
int CalculateDamage(int attack, int defense, float multiplier)
    => (int)((attack - defense) * multiplier);
```

### Exemplo 3 — Contar cartas jogáveis (método com array)

```csharp
int CountPlayableCards(int[] manaCosts, int currentMana)
{
    int count = 0;
    foreach (int cost in manaCosts)
    {
        if (cost <= currentMana)
            count++;
    }
    return count;
}
```

### Exemplo 4 — Traduzir tipo de carta (overloading + switch)

```csharp
string GetCardTypeLabel(string cardType)
{
    return cardType switch
    {
        "creature" => "Criatura",
        "spell"    => "Magia",
        _          => "Desconhecido"
    };
}

string GetCardTypeLabel(string cardType, bool uppercase)
{
    string label = GetCardTypeLabel(cardType);
    return uppercase ? label.ToUpper() : label;
}
```

### Exemplo 5 — Processar mensagem WebSocket (void + switch)

```csharp
void ProcessEvent(string eventType)
{
    switch (eventType)
    {
        case "play_card":
            // lógica de jogada
            break;
        case "end_turn":
            // lógica de fim de turno
            break;
        default:
            // log desconhecido
            break;
    }
}
```

### Exemplo 6 — TryParse com out (padrão defensivo)

```csharp
bool TryGetDamageFromServer(string message, out int damage)
{
    damage = 0;
    return int.TryParse(message, out damage);
}
```

---

## 4. Edge Cases

1. **`ref` vs `out` vs retorno:** para transformações simples (`mana -= cost`), retornar o novo valor costuma ser mais claro que `ref`. Reserve `out` para "sucesso + valor" (`TryParse` pattern).

2. **Muitos parâmetros:** um método com 6+ parâmetros (`CanPlayCard(mana, cost, turn, stunned, silenced, frozen...)`) indica que talvez precise de um **objeto** para agrupar estado — veremos com classes na lição 1.4.

3. **Overloading ambíguo:** `CalculateDamage(int, float)` e `CalculateDamage(float, int)` podem confundir o compilador em chamadas como `CalculateDamage(5, 3)`. Seja explícito com casts ou argumentos nomeados.

4. **Método `void` com `return;`:** `return;` sem valor é válido em `void` — sai cedo do método. Diferente de `return valor;`.

5. **Recursão:** métodos podem chamar a si mesmos. Útil para estruturas de árvore, mas raro em card games simples. Cuidado com stack overflow sem caso base.

6. **Static e estado global:** métodos `static` que modificam variáveis `static` criam estado global compartilhado — difícil de debugar em multiplayer. Evite até entender o padrão.

7. **Expression-bodied com efeitos colaterais:** `=>` deve ser expressão pura. Não use para lógica com múltiplos side effects.

---

## 5. Erros Comuns de Iniciantes

| Erro | Problema | Correção |
|------|----------|----------|
| Esquecer `return` | Método não-void sem retorno em todos os caminhos | Garanta `return` em cada branch |
| Confundir `ref` e `out` | `out` exige atribuição no método; `ref` exige inicialização na chamada | Use o padrão certo para cada caso |
| Copiar lógica em vez de extrair método | Duplicação e bugs | Extraia para método reutilizável |
| Nome genérico (`DoStuff`, `Handle`) | Código ilegível | Nomes descritivos: `ValidatePlayAction` |
| Método faz muitas coisas | Viola responsabilidade única | Divida em métodos menores |
| camelCase em métodos C# | Quebra convenção Unity/C# | Use PascalCase: `CanPlayCard` |
| Parâmetro default no meio da lista | Erro de compilação | Defaults sempre por último |

---

## 6. Boas Práticas

1. **Um método, uma responsabilidade.** `CanPlayCard` valida; `ApplyCardEffect` aplica; `SendPlayAction` envia ao servidor.

2. **Nomes como verbos ou perguntas:** `CalculateDamage`, `CanPlay`, `TryConnect`, `IsValidMove`.

3. **Prefira retorno a `ref/out`** quando possível — código mais funcional e previsível.

4. **Use guard clauses** no início do método para casos inválidos — evita pirâmide de `if` aninhados.

5. **Parâmetros nomeados** em chamadas com 3+ argumentos do mesmo tipo (`int, int, bool, bool`).

6. **Expression-bodied** para getters e cálculos simples; bloco `{ }` para lógica com múltiplos passos.

7. **Documente parâmetros não óbvios** com comentários XML (`///`) em métodos públicos — padrão Unity/Visual Studio.

```csharp
/// <summary>
/// Verifica se o jogador pode jogar a carta no turno atual.
/// </summary>
/// <param name="currentMana">Mana disponível do jogador</param>
/// <param name="cardCost">Custo de mana da carta</param>
bool CanPlayCard(int currentMana, int cardCost, bool isMyTurn, bool isStunned)
    => isMyTurn && !isStunned && currentMana >= cardCost;
```

---

## 7. Resumo da Lição

- Em C#, **métodos** são funções dentro de classes — a unidade principal de organização
- Assinatura: **tipo de retorno + nome + parâmetros**
- **`void`**: sem retorno; demais tipos exigem `return`
- **Escopo local**: variáveis existem só dentro do bloco onde foram declaradas
- Parâmetros por **valor** (cópia); **`ref`** (referência mutável); **`out`** (saída obrigatória)
- **Defaults** e **argumentos nomeados** melhoram legibilidade
- **Overloading**: mesmo nome, parâmetros diferentes
- **`static`**: método da classe, não da instância
- **Expression-bodied** (`=>`): sintaxe concisa para métodos de uma expressão
- Extraia métodos para eliminar duplicação e nomear intenções

---

## 8. Exercício

Refatore a lógica das lições 1.1 e 1.2 em **métodos reutilizáveis**. Não precisa de classes ainda — declare os métodos como se estivessem soltos (top-level ou dentro de um bloco comentado `// class GameLogic`).

**Setup:**

```csharp
string[] cardNames = { "Goblin", "Fireball", "Shield", "Dragon", "Heal" };
int[] manaCosts    = { 1, 4, 2, 8, 3 };
string[] cardTypes = { "creature", "spell", "spell", "creature", "spell" };
```

**Crie os métodos:**

1. **`CanPlayCard(int currentMana, int cardCost, bool isMyTurn, bool isStunned)`**  
   Retorna `bool`. Use guard clauses.

2. **`GetCardTypeLabel(string cardType)`**  
   Retorna label em português (`"Criatura"`, `"Magia"`, `"Desconhecido"`). Use switch expression.

3. **`CountPlayableCards(int[] costs, int currentMana)`**  
   Retorna quantas cartas são jogáveis.

4. **`TryFindBestPlayableIndex(int[] costs, int currentMana, out int bestIndex)`**  
   Encontra o índice da carta jogável de **maior custo**. Retorna `false` e `bestIndex = -1` se nenhuma for jogável. Use `out`.

5. **`SimulateGreedyPlays(int[] costs, int currentMana, out int cardsPlayed, out int manaRemaining)`**  
   Simula jogar cartas em ordem (índice 0→N), sempre que possível. Atualiza mana e conta jogadas.

6. **`PrintHandReport(...)`** — método `void` que recebe os arrays, mana, turno e stunned; imprime o relatório completo da mão chamando os métodos acima.

**Teste com:**

```csharp
PrintHandReport(cardNames, manaCosts, cardTypes, currentMana: 5, isMyTurn: true, isStunned: false);
```

**Saída esperada (parcial):**

```
[JOGÁVEL] Goblin (Criatura) - Custo: 1
[BLOQUEADA] Fireball (Magia) - Custo: 4
...
Cartas jogáveis: 3
Melhor jogada: índice 4 (Heal, custo 3)
Simulação gananciosa: 2 cartas, mana restante: 1
```

**Extra:** sobrecarregue `GetCardTypeLabel` com versão que aceita `bool uppercase`.

---

## Complemento — Mais exemplos sobre `ref` e `out`

### A diferença em uma frase

| Keyword | Quando usar | Quem inicializa? | O método precisa ler o valor antes? |
|---------|-------------|------------------|-------------------------------------|
| **`ref`** | Entrada **e** saída (ler e modificar) | Quem chama | Sim |
| **`out`** | Só **saída** (devolver valor extra) | O método | Não |

- **`ref`** → "Aqui está um valor; use e, se quiser, altere."
- **`out`** → "Vou te dar um valor de volta por este parâmetro; não confie no que veio antes."

### Exemplo — `ref`: gastar mana

```csharp
void SpendMana(ref int mana, int cost)
{
    if (cost > mana) return;
    mana -= cost;
}

int playerMana = 5;
SpendMana(ref playerMana, 3);
// playerMana agora é 2
```

### Exemplo — `out`: comprar carta do deck

```csharp
bool TryDrawCard(int deckCount, out string drawnCard, out int remainingCards)
{
    drawnCard = "";
    remainingCards = deckCount;

    if (deckCount <= 0) return false;

    drawnCard = "Fireball";
    remainingCards = deckCount - 1;
    return true;
}
```

### Exemplo — `ref` vs `out` lado a lado

```csharp
void BoostAttackIfCreature(ref int attack, string cardType)
{
    if (cardType == "creature")
        attack *= 2;
}

bool TryGetCardStats(string cardId, out int attack, out int defense)
{
    attack = 0;
    defense = 0;

    if (cardId == "goblin")
    {
        attack = 4;
        defense = 2;
        return true;
    }
    return false;
}
```

### Exemplo — selecionar carta jogável com `out`

```csharp
bool TrySelectPlayableCard(
    int[] manaCosts,
    int currentMana,
    int preferredIndex,
    out int selectedIndex)
{
    selectedIndex = -1;

    if (preferredIndex >= 0 &&
        preferredIndex < manaCosts.Length &&
        manaCosts[preferredIndex] <= currentMana)
    {
        selectedIndex = preferredIndex;
        return true;
    }

    for (int i = 0; i < manaCosts.Length; i++)
    {
        if (manaCosts[i] <= currentMana)
        {
            selectedIndex = i;
            return true;
        }
    }
    return false;
}
```

### Quando preferir `return` em vez de `ref`/`out`

```csharp
int SpendMana(int mana, int cost)
{
    if (cost > mana) return mana;
    return mana - cost;
}

int playerMana = 5;
playerMana = SpendMana(playerMana, 3);
```

Regra prática:

- **Transformação simples** → retorne o novo valor
- **"Funcionou?" + dado extra** → `bool` + `out`
- **Precisa alterar variável existente in-place** → `ref`
