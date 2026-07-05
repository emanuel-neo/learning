---
module_number: 1
lesson_in_module: 1
lesson_number: 1-1
lesson_name: Essential C# Syntax
captured_date: 2026-07-05
course: unity
---

# Lição 1.1 — Sintaxe C# Essencial

**Tópico 1:** Fundamentos de C# para Programadores  
**Objetivo:** Dominar tipos primitivos, variáveis e operadores em C#

---

## 1. Introdução

Nesta lição você vai aprender:

- Como declarar variáveis e constantes em C#
- Os tipos primitivos mais usados no dia a dia
- Operadores aritméticos, de comparação e lógicos
- Conversões entre tipos (`cast` e conversões implícitas)

**Por que isso importa?** Todo script Unity — movimento de carta, conexão WebSocket, lógica de turno — é escrito em C#. Tipos e operadores são a base de tudo que vem depois: classes, collections, async/await e MonoBehaviour.

**Onde você vai usar isso no projeto?** Por exemplo, ao representar o **dano de uma carta** (`int`), a **vida do jogador** (`float` para animações suaves), ou verificar se uma ação é **válida** (`bool`) antes de enviar ao servidor via WebSocket.

---

## 2. Teoria

### 2.1 C# vs Go/TypeScript — visão geral

Você já programa em Go e TypeScript. C# compartilha muito com ambos:

| Conceito | Go | TypeScript | C# |
|----------|-----|------------|-----|
| Tipagem | Estática | Estática (com `any`) | Estática, forte |
| Ponto e vírgula | Opcional | Obrigatório | Obrigatório |
| Chaves para blocos | Sim | Sim | Sim |
| Inferência de tipo | `:=` | `const x = 1` | `var x = 1` |
| Null safety | Ponteiros explícitos | `null` / `undefined` | `null` em tipos referência; `?` para nullable |

C# é **orientado a objetos** desde o início. Em Unity, quase tudo vive dentro de **classes** (veremos na lição 1.4).

### 2.2 Declaração de variáveis

Três formas comuns:

```csharp
int damage = 5;           // tipo explícito
var cardName = "Fireball"; // inferência (o compilador deduz string)
const int MAX_HAND_SIZE = 7; // constante em tempo de compilação
```

- **`var`**: o compilador infere o tipo. Use quando o tipo é óbvio à direita do `=`.
- **`const`**: valor fixo que **não muda** em runtime. Convenção: `UPPER_SNAKE_CASE`.
- **`readonly`**: constante em tempo de execução (útil em classes — veremos depois).

Em Go você teria `damage := 5`. Em TS, `let damage = 5`. Em C#, `var` só funciona **com inicialização** na mesma linha.

### 2.3 Tipos primitivos (value types)

Os mais usados no seu card game:

| Tipo C# | Tamanho aprox. | Uso típico no jogo |
|---------|----------------|---------------------|
| `int` | 32 bits | Dano, custo de mana, contagem de cartas |
| `float` | 32 bits | Posições, animações, timers (Unity usa `float` por padrão) |
| `double` | 64 bits | Cálculos de precisão maior (menos comum em Unity) |
| `bool` | 1 bit lógico | `isMyTurn`, `canPlay`, flags |
| `char` | 16 bits (Unicode) | Caractere único (raro sozinho) |
| `string` | referência | Nomes, IDs, mensagens JSON |

**Importante para Unity:** posições, rotações e `Time.deltaTime` são **`float`**, não `double`. Acostume-se a escrever `3.0f` (o sufixo `f` indica literal float).

```csharp
int manaCost = 3;
float cardScale = 1.5f;
bool isPlayable = true;
string cardId = "card_fire_001";
```

### 2.4 Tipos referência vs value types (intuição)

- **Value types** (`int`, `float`, `bool`, structs): a variável **contém** o valor. Copiar copia o valor.
- **Reference types** (`string`, classes, arrays): a variável **aponta** para um objeto na memória. Copiar copia a referência.

Em TypeScript isso é parecido com primitivos vs objetos. Em Go, structs são value types; slices e maps são referências.

Para esta lição, lembre-se: **`string` é imutável** — operações como concatenação criam novas strings (como em Java/TS).

### 2.5 Operadores aritméticos

```csharp
int a = 10, b = 3;
int sum = a + b;      // 13
int div = a / b;      // 3  ← divisão inteira trunca!
float exact = a / 3f; // 3.333...
int mod = a % b;      // 1  (resto)
```

**Atenção:** `10 / 3` com dois `int` resulta em `3`, não `3.333`. Para float, force pelo menos um operando: `10f / 3` ou `(float)a / b`.

Operadores de atribuição composta existem como em TS/Go: `+=`, `-=`, `*=`, `/=`, `%=`, `++`, `--`.

### 2.6 Operadores de comparação e lógicos

```csharp
bool equal = (5 == 5);
bool notEqual = (5 != 3);
bool greater = (10 > 3);

bool and = isPlayable && hasEnoughMana;
bool or = isMyTurn || isDebugMode;
bool not = !isBlocked;
```

C# **não** converte implicitamente `int` para `bool` (diferente de C/C++). Isso evita bugs: `if (count)` é **inválido**; use `if (count > 0)`.

### 2.7 Conversões de tipo

**Implícita** (segura, sem perda):

```csharp
int small = 100;
long big = small;   // int → long OK
float f = 3;        // int → float OK
```

**Explícita (cast)** — quando pode haver perda:

```csharp
float health = 99.7f;
int rounded = (int)health;  // 99 — trunca, não arredonda

double precise = 3.14159;
float unityValue = (float)precise;
```

**Parse e TryParse** (string → número), muito usado com dados do WebSocket:

```csharp
string jsonValue = "42";
int parsed = int.Parse(jsonValue);

string maybeBad = "abc";
if (int.TryParse(maybeBad, out int result))
{
    // result disponível aqui
}
else
{
    // string inválida — trate sem exceção
}
```

`TryParse` é o equivalente defensivo ao `parseInt` do JS — preferível quando a entrada vem da rede.

### 2.8 Interpolação de strings

Como template literals no TS:

```csharp
string player = "Ana";
int score = 120;
string msg = $"Jogador {player} marcou {score} pontos";
```

Útil para logs de debug e montagem de payloads antes do WebSocket.

---

## 3. Exemplos Simples

### Exemplo 1 — Atributos de uma carta

```csharp
string cardName = "Goblin Warrior";
int attack = 4;
int defense = 2;
int manaCost = 2;
bool isLegendary = false;

float displayScale = isLegendary ? 1.2f : 1.0f;
```

### Exemplo 2 — Verificar se pode jogar a carta

```csharp
int currentMana = 5;
int cardCost = 3;
bool isMyTurn = true;

bool canPlay = isMyTurn && currentMana >= cardCost;
```

### Exemplo 3 — Calcular dano com modificador

```csharp
int baseDamage = 8;
float damageMultiplier = 1.5f;
int finalDamage = (int)(baseDamage * damageMultiplier); // 12
```

### Exemplo 4 — Ler valor de mensagem (simulando WebSocket)

```csharp
string serverMessage = "15"; // ex.: campo "damage" do JSON já extraído

if (int.TryParse(serverMessage, out int damageFromServer))
{
    // usar damageFromServer com segurança
}
```

---

## 4. Edge Cases

1. **Overflow de `int`:** somar valores muito grandes estoura silenciosamente (comportamento padrão). Para contadores críticos, considere `long` ou validação — raro em card games, mas possível em IDs.

2. **Precisão de `float`:** `0.1f + 0.2f == 0.3f` pode ser `false`. Para comparações, use tolerância: `Mathf.Approximately(a, b)` no Unity (veremos na engine).

3. **`string` null vs vazia:** `null` ≠ `""`. Mensagens WebSocket ausentes podem ser `null`; sempre valide antes de `Parse`.

4. **Divisão por zero:** `int`/`int` com divisor 0 lança exceção. `float`/0 resulta em `Infinity` ou `NaN`.

5. **Cast trunca, não arredonda:** `(int)4.9f` → `4`, não `5`. Use `Mathf.RoundToInt` no Unity quando precisar arredondar.

6. **Sufixo `f` esquecido:** `float x = 1.5;` → erro de compilação. Correto: `1.5f`.

---

## 5. Erros Comuns de Iniciantes

| Erro | Problema | Correção |
|------|----------|----------|
| `if (count)` | C# não aceita int como bool | `if (count > 0)` |
| `10 / 3` esperando float | Divisão inteira | `10f / 3` ou `(float)10 / 3` |
| Esquecer `f` em literais | Tipo double vs float | `3.14f` |
| `int.Parse` em input de rede | Exceção se inválido | Preferir `TryParse` |
| Confundir `=` com `==` | Atribuição em condição | Sempre `==` para comparar |
| Usar `double` no Unity | API Unity é float | Prefira `float` + sufixo `f` |

---

## 6. Boas Práticas

1. **Nomeie com clareza:** `currentMana`, `isPlayable`, `cardAttack` — o mesmo padrão que você usa em Go/TS.

2. **Use `var` quando o tipo é óbvio; tipo explícito quando ajuda a leitura** — especialmente em APIs públicas e campos de classe.

3. **Constantes para números mágicos:** `const int MAX_HAND_SIZE = 7` em vez de espalhar `7` pelo código.

4. **`TryParse` para dados externos** — tudo que vem do WebSocket pode estar malformado.

5. **Prefira `float` em código Unity** — evita casts desnecessários com `Transform`, `Vector3`, etc.

6. **Comentários mínimos** — o código deve ser autoexplicativo; comente só regras de negócio não óbvias.

---

## 7. Resumo da Lição

- C# é estaticamente tipado; `var` infere tipo com inicialização.
- Tipos essenciais: `int`, `float`, `bool`, `string`.
- Unity usa **`float`** extensivamente — lembre do sufixo `f`.
- Operadores aritméticos, lógicos (`&&`, `||`, `!`) e de comparação funcionam como em TS, mas **sem truthy/falsy** em números.
- Conversão implícita quando segura; cast explícito `(tipo)` quando necessário.
- Para strings vindas de rede/JSON: **`TryParse`** é mais seguro que `Parse`.
- Interpolação: `$"texto {variavel}"`.

---

## 8. Exercício

Crie um pequeno programa em C# (console ou script de teste) que simule a **validação de uma carta** antes de enviar uma ação ao servidor.

**Requisitos:**

1. Declare variáveis para:
   - `cardName` (string)
   - `manaCost` (int)
   - `attack` (int)
   - `defense` (int)

2. Declare também o estado do jogador:
   - `currentMana` (int)
   - `isMyTurn` (bool)

3. Calcule e armazene em um `bool` chamado `canPlayCard`:
   - É turno do jogador **e**
   - Mana atual é **maior ou igual** ao custo da carta

4. Calcule `powerScore` como `(attack + defense) / 2` usando **float** e depois converta para `int` (truncando).

5. Simule uma mensagem do servidor `"8"` em uma string `serverAttackBonus`. Use `TryParse` para obter um `int`. Se falhar, use `0` como fallback.

6. Calcule `finalAttack = attack + serverAttackBonus`.

7. Imprima (Console.WriteLine ou Debug.Log) uma mensagem formatada, por exemplo:
   - Nome da carta, se pode jogar, `powerScore` e `finalAttack`.

**Valores sugeridos para teste:**

- Carta: `"Flame Strike"`, mana 4, attack 6, defense 2  
- Jogador: mana 5, `isMyTurn = true`  
- Servidor: `"8"`

**Dificuldade extra (opcional):** teste também com `serverAttackBonus = "invalid"` e confirme que o fallback funciona.
