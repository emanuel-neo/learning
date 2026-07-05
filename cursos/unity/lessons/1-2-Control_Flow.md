---
module_number: 1
lesson_in_module: 2
lesson_number: 1-2
lesson_name: Control Flow
captured_date: 2026-07-05
course: unity
---

# Lição 1.2 — Controle de Fluxo

**Tópico 1:** Fundamentos de C# para Programadores  
**Objetivo:** Implementar `if`, loops e `switch` em C#

---

## 1. Introdução

Nesta lição você vai aprender a **controlar o fluxo de execução** do código — decidir *o que acontece* com base em condições e *repetir* ações sobre conjuntos de dados.

Vamos cobrir:

- Condicionais: `if`, `else if`, `else`
- Operador ternário
- `switch` e `switch` expressions (C# moderno)
- Loops: `for`, `while`, `do-while`, `foreach`
- Controle de loop: `break`, `continue`, `return`

**Por que isso importa?** Um card game é cheio de decisões: *posso jogar esta carta?*, *qual carta da mão é jogável?*, *o turno acabou?*. Loops percorrem a mão do jogador; condicionais validam regras antes de enviar ações ao servidor.

**Onde você vai usar no projeto?** Iterar cartas na mão, filtrar cartas jogáveis com mana suficiente, reagir a diferentes tipos de mensagem WebSocket (`"play_card"`, `"end_turn"`, `"damage"`) com `switch`.

---

## 2. Teoria

### 2.1 Condicionais — `if / else if / else`

A estrutura básica é familiar se você vem de Go/TS:

```csharp
int currentMana = 5;
int cardCost = 3;
bool isMyTurn = true;

if (isMyTurn && currentMana >= cardCost)
{
    // pode jogar a carta
}
else if (isMyTurn && currentMana < cardCost)
{
    // turno ok, mas sem mana
}
else
{
    // não é seu turno
}
```

**Regras importantes em C#:**

- A condição **sempre** deve ser `bool` — não existe truthy/falsy como em JS
- Use chaves `{}` mesmo em blocos de uma linha (boa prática)
- `else if` encadeia quantas verificações forem necessárias

Comparação com Go: em Go você escreveria `if isMyTurn && currentMana >= cardCost {`. A lógica é idêntica; a sintaxe exige parênteses na condição.

### 2.2 Operador ternário

Atalho para atribuição condicional:

```csharp
string status = canPlay ? "Jogável" : "Bloqueada";
int discount = isFirstTurn ? 1 : 0;
```

Use quando a expressão é **simples e legível**. Se virar um labirinto de `? :`, prefira `if`.

### 2.3 `switch` — múltiplos caminhos por valor

Ideal quando você compara **um valor contra várias opções fixas**:

```csharp
string actionType = "play_card";

switch (actionType)
{
    case "play_card":
        // processar jogada
        break;
    case "end_turn":
        // encerrar turno
        break;
    case "draw_card":
        // comprar carta
        break;
    default:
        // ação desconhecida
        break;
}
```

- **`break`**: sai do `switch` (obrigatório em cada `case`, salvo fall-through intencional)
- **`default`**: equivalente ao `else` — captura valores não listados

**`switch` com números e enums** (muito comum em jogos):

```csharp
int cardType = 2;

switch (cardType)
{
    case 0: // Creature
        break;
    case 1: // Spell
        break;
    case 2: // Trap
        break;
}
```

### 2.4 Switch expressions (C# 8+) — forma concisa

Quando cada `case` retorna um valor:

```csharp
string actionType = "damage";

string logMessage = actionType switch
{
    "play_card" => "Carta jogada",
    "end_turn"  => "Turno encerrado",
    "damage"    => "Dano aplicado",
    _           => "Ação desconhecida"  // _ = default
};
```

Muito legível para mapear tipos de evento → comportamento.

### 2.5 Pattern matching com `switch` (C# moderno)

C# permite condições mais ricas:

```csharp
int manaCost = 4;

string category = manaCost switch
{
    <= 2 => "Baixo custo",
    <= 5 => "Custo médio",
    _    => "Alto custo"
};
```

Isso substitui cadeias longas de `if/else if` quando você classifica por faixas de valor.

### 2.6 Loop `for` — repetição com contador

Use quando sabe **quantas vezes** repetir:

```csharp
for (int i = 0; i < handSize; i++)
{
    // processa carta no índice i
}
```

Estrutura: `inicialização; condição; incremento`

Variações úteis:

```csharp
// decrescente
for (int i = handSize - 1; i >= 0; i--) { }

// passo de 2
for (int i = 0; i < 10; i += 2) { }
```

### 2.7 Loop `while` — repete enquanto condição for verdadeira

Use quando **não sabe** quantas iterações serão necessárias:

```csharp
int attempts = 0;
bool connected = false;

while (!connected && attempts < 5)
{
    // tenta reconectar WebSocket
    attempts++;
}
```

**Cuidado:** se a condição nunca ficar falsa, você tem loop infinito.

### 2.8 Loop `do-while` — executa pelo menos uma vez

```csharp
int reconnectDelay = 1;

do
{
    // tenta conexão
    reconnectDelay *= 2;
}
while (reconnectDelay <= 32);
```

A condição é verificada **no final**. Útil quando a primeira tentativa deve sempre acontecer.

### 2.9 Loop `foreach` — iterar coleções

A forma mais comum de percorrer arrays, lists e outras coleções:

```csharp
int[] manaCosts = { 2, 3, 1, 5 };

foreach (int cost in manaCosts)
{
    if (cost <= currentMana)
    {
        // carta jogável
    }
}
```

- **Não modifique** a coleção durante o `foreach` (gera exceção em `List<T>`)
- Para modificar com índice, use `for`
- `foreach` em `string` itera **caracteres** (`char`), não palavras

### 2.10 `break`, `continue` e `return`

| Comando | Efeito |
|---------|--------|
| `break` | Sai do loop ou `switch` imediatamente |
| `continue` | Pula para a próxima iteração do loop |
| `return` | Sai do método/função inteiro |

```csharp
foreach (int cost in manaCosts)
{
    if (cost == 0) continue;  // ignora cartas gratuitas nesta lógica
    if (cost > currentMana) break; // para ao encontrar carta cara demais (lista ordenada)
}
```

---

## 3. Exemplos Simples

### Exemplo 1 — Validar jogada de carta

```csharp
bool isMyTurn = true;
int currentMana = 4;
int cardCost = 3;
bool isStunned = false;

bool canPlay = false;

if (!isMyTurn)
{
    canPlay = false;
}
else if (isStunned)
{
    canPlay = false;
}
else if (currentMana >= cardCost)
{
    canPlay = true;
}
```

### Exemplo 2 — Classificar carta por custo (switch expression)

```csharp
int manaCost = 6;

string tier = manaCost switch
{
    0 or 1 => "Free/Low",
    2 or 3 => "Mid",
    4 or 5 => "High",
    _      => "Premium"
};
```

Note `or` — pattern matching moderno que agrupa valores.

### Exemplo 3 — Contar cartas jogáveis na mão

```csharp
int[] handCosts = { 1, 4, 2, 7, 3 };
int currentMana = 5;
int playableCount = 0;

foreach (int cost in handCosts)
{
    if (cost <= currentMana)
    {
        playableCount++;
    }
}
```

### Exemplo 4 — Processar tipo de mensagem WebSocket

```csharp
string eventType = "end_turn";

switch (eventType)
{
    case "play_card":
        // animar carta indo para o campo
        break;
    case "end_turn":
        // desabilitar input do jogador
        break;
    case "game_over":
        // exibir tela de resultado
        break;
    default:
        // log de evento desconhecido
        break;
}
```

### Exemplo 5 — Buscar primeira carta jogável (for + break)

```csharp
int[] handCosts = { 8, 6, 2, 5 };
int currentMana = 4;
int firstPlayableIndex = -1;

for (int i = 0; i < handCosts.Length; i++)
{
    if (handCosts[i] <= currentMana)
    {
        firstPlayableIndex = i;
        break;
    }
}
```

---

## 4. Edge Cases

1. **Comparação de strings com `switch`:** funciona por **valor e case-sensitive**. `"Play_Card" ≠ "play_card"`. Normalize antes (`.ToLower()`) ou use enums no código real.

2. **Loop infinito acidental:** `while (true)` sem `break`/`return` trava o jogo. Em Unity, loops infinitos no `Update()` congelam o frame.

3. **`foreach` + modificação:** adicionar/remover itens de uma `List<T>` durante `foreach` lança `InvalidOperationException`. Itere sobre cópia ou use `for` de trás pra frente ao remover.

4. **`switch` sem `default`:** se o valor não casar com nenhum `case`, nada executa — silenciosamente. Em handlers de rede, **sempre** tenha `default`.

5. **Fall-through em C#:** diferente de C/Java antigo, C# **não** cai automaticamente no próximo `case`. Cada `case` precisa de `break`, `return`, ou `goto case X` explícito.

6. **Condições com `float`:** evite `if (health == 0f)` — prefira `health <= 0f` ou `Mathf.Approximately(health, 0f)`.

7. **`for` com índice fora dos limites:** `array[i]` com `i >= array.Length` lança exceção. Sempre use `.Length` como limite.

---

## 5. Erros Comuns de Iniciantes

| Erro | Problema | Correção |
|------|----------|----------|
| `if (count)` | int não é bool | `if (count > 0)` |
| Esquecer `break` no switch | Em C# moderno, erro de compilação na maioria dos casos | Sempre finalize cada case |
| `=` em vez de `==` | Atribui em vez de comparar | `if (x == 5)` |
| Loop infinito em `Update()` | Trava Unity | Mova lógica para eventos ou use flags |
| Modificar lista no `foreach` | Exceção em runtime | Use `for` ou `.ToList()` |
| Ternário aninhado | Código ilegível | Use `if/else` ou `switch` expression |
| `switch` em strings de rede sem validar | Case mismatch silencioso | Normalize ou use enum |

---

## 6. Boas Práticas

1. **Condições positivas quando possível:** `if (isMyTurn)` é mais legível que `if (!isNotMyTurn)`.

2. **Early return / guard clauses:** saia cedo de validações inválidas em vez de aninhar `if` profundamente:

```csharp
if (!isMyTurn) return;
if (isStunned) return;
if (currentMana < cardCost) return;
// lógica principal aqui, sem indentação excessiva
```

3. **Prefira `switch` expression** para mapear tipos de evento → ação quando cada case é simples.

4. **Use `foreach`** para leitura de coleções; **`for`** quando precisa de índice ou modificar.

5. **Extraia condições complexas** em variáveis bool com nome claro:

```csharp
bool hasEnoughMana = currentMana >= cardCost;
bool canPlayCard = isMyTurn && !isStunned && hasEnoughMana;
```

6. **No contexto Unity/WebSocket:** nunca bloqueie o thread principal com `while` esperando resposta — isso será substituído por async/eventos nas lições futuras.

---

## 7. Resumo da Lição

- **`if/else if/else`**: decisões baseadas em condições `bool`
- **Ternário `? :`**: atribuição condicional compacta
- **`switch`**: múltiplos caminhos por valor; use `default` sempre
- **Switch expressions**: forma moderna e concisa com `=>` e `_`
- **`for`**: iteração com contador e índice
- **`while` / `do-while`**: repetição condicional
- **`foreach`**: iterar coleções sem índice
- **`break` / `continue`**: controlar fluxo dentro de loops
- Em card games: condicionais validam regras; loops percorrem mãos/decks; switch roteia eventos de rede

---

## 8. Exercício

Simule a **análise da mão de um jogador** em um card game usando apenas o conteúdo desta lição (e da 1.1).

**Setup:**

```csharp
string[] cardNames = { "Goblin", "Fireball", "Shield", "Dragon", "Heal" };
int[] manaCosts    = { 1, 4, 2, 8, 3 };
string[] cardTypes   = { "creature", "spell", "spell", "creature", "spell" };

int currentMana = 5;
bool isMyTurn = true;
bool isStunned = false;
```

**Requisitos:**

1. Se **não for seu turno** ou estiver **stunned**, imprima `"Nenhuma ação disponível"` e não processe a mão.

2. Caso contrário, use um **`for`** para iterar cada carta e, para cada uma:
   - Use **`if/else`** para determinar se é jogável (`manaCosts[i] <= currentMana`)
   - Use **`switch` ou switch expression** no `cardTypes[i]` para definir uma string `typeLabel`:
     - `"creature"` → `"Criatura"`
     - `"spell"` → `"Magia"`
     - qualquer outro → `"Desconhecido"`

3. Imprima uma linha por carta no formato:
   `"[JOGÁVEL/BLOQUEADA] Goblin (Criatura) - Custo: 1"`

4. Use **`foreach`** separadamente para contar quantas cartas têm custo `<= currentMana` e imprima o total.

5. Use um **`while`** para simular redução de mana: comece com `remainingMana = currentMana` e, percorrendo os índices em ordem, "jogue" (subtraia o custo) cada carta jogável enquanto `remainingMana > 0`. Conte quantas cartas seriam jogadas nessa simulação gananciosa.

6. **Extra:** encontre o índice da carta de **maior custo ainda jogável** usando `for` + condicionais. Se nenhuma for jogável, imprima `-1`.

**Saída esperada (parcial):**
```
[JOGÁVEL] Goblin (Criatura) - Custo: 1
[BLOQUEADA] Fireball (Magia) - Custo: 4
...
Cartas jogáveis: 3
Simulação gananciosa: 2 cartas jogadas
Maior custo jogável: índice 2 (Shield, custo 2)
```
