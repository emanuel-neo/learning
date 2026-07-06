---
module_number: 1
lesson_in_module: 4
lesson_number: 1-4
lesson_name: OOP Classes and Inheritance
captured_date: 2026-07-06
course: unity
---

# Lição 1.4 — OOP: Classes e Herança

**Tópico 1:** Fundamentos de C# para Programadores  
**Objetivo:** Criar hierarquias de classes para componentes

---

## 1. Introdução

Nas lições anteriores você organizou **métodos soltos** — `CanPlayCard()`, `CalculateDamage()`, etc. Funciona para aprender, mas um card game real tem **entidades** com estado e comportamento: cartas, jogadores, decks, turnos.

Nesta lição você vai aprender **Programação Orientada a Objetos (OOP)** em C# — como agrupar dados e métodos em **classes**, criar **objetos** a partir delas e construir **hierarquias** com herança.

Vamos cobrir:

- Classes, objetos, campos e métodos
- Construtores e instanciação (`new`)
- Modificadores de acesso (`public`, `private`, `protected`)
- Properties (`get` / `set`)
- Herança: classe base e classe derivada
- `virtual`, `override` e `base`
- Quando usar herança vs. composição (introdução)

**Por que isso importa?** Unity é **100% orientado a objetos**. Todo script é uma classe. `MonoBehaviour`, `Transform`, `GameObject` — tudo isso são classes. Seu card game terá classes como `Card`, `Player`, `Deck`.

**Onde você vai usar no projeto?** Uma classe `Card` com `Name`, `ManaCost`, `Attack`. Uma `CreatureCard` que herda de `Card` e adiciona `Defense`. Um `Player` com `Mana`, `Hand` e métodos `PlayCard()`.

---

## 2. Teoria

### 2.1 Classe vs. objeto — blueprint e instância

- **Classe** = molde (receita). Define **o que** algo tem e **o que** pode fazer.
- **Objeto** = instância concreta criada a partir da classe.

Analogia: `Card` é a receita; `"Fireball"` e `"Goblin Warrior"` são cartas (objetos) criadas a partir dela.

```csharp
// Classe — o molde
class Card
{
    public string Name;
    public int ManaCost;
    public int Attack;
}

// Objetos — instâncias concretas
Card fireball = new Card();
fireball.Name = "Fireball";
fireball.ManaCost = 4;
fireball.Attack = 6;

Card goblin = new Card();
goblin.Name = "Goblin Warrior";
goblin.ManaCost = 1;
goblin.Attack = 2;
```

**`new`** cria o objeto na memória e chama o construtor.

Comparação com TypeScript — quase idêntico:

```typescript
class Card {
    name: string;
    manaCost: number;
}
const fireball = new Card();
```

Go **não tem classes** com herança — usa `struct` + métodos. Em C#/Unity, classes são o padrão.

### 2.2 Anatomia de uma classe

```csharp
class Player
{
    // CAMPOS (estado / dados)
    public string Name;
    public int CurrentMana;
    public int MaxMana;

    // CONSTRUTOR (inicialização)
    public Player(string name, int maxMana)
    {
        Name = name;
        MaxMana = maxMana;
        CurrentMana = maxMana;
    }

    // MÉTODOS (comportamento)
    public bool CanPlayCard(int cardCost)
    {
        return CurrentMana >= cardCost;
    }

    public void SpendMana(int cost)
    {
        CurrentMana -= cost;
    }
}
```

| Parte | Papel |
|-------|-------|
| **Campos** | Dados que cada objeto guarda |
| **Construtor** | Roda ao criar o objeto; define estado inicial |
| **Métodos** | Ações que o objeto executa |

### 2.3 Construtores

O construtor tem o **mesmo nome da classe** e não tem tipo de retorno:

```csharp
class Card
{
    public string Name;
    public int ManaCost;

    // construtor
    public Card(string name, int manaCost)
    {
        Name = name;
        ManaCost = manaCost;
    }
}

// uso — sem precisar setar campo por campo
Card fireball = new Card("Fireball", 4);
```

**Construtor padrão:** se você não declarar nenhum, C# cria um vazio automaticamente. Se declarar **qualquer** construtor, o padrão deixa de existir — você precisa criá-lo explicitamente se quiser.

```csharp
public Card() { } // construtor vazio explícito
public Card(string name, int manaCost) { ... }
```

### 2.4 Modificadores de acesso — quem pode ver o quê

| Modificador | Visível onde |
|-------------|--------------|
| `public` | Qualquer lugar |
| `private` | Só dentro da própria classe |
| `protected` | Classe + classes filhas (herança) |

```csharp
class Player
{
    public string Name;           // qualquer um acessa
    private int _currentMana;     // só Player acessa
    protected int MaxMana;        // Player e subclasses acessam

    public int CurrentMana
    {
        get { return _currentMana; }
    }

    public void SpendMana(int cost)
    {
        if (cost <= _currentMana)
            _currentMana -= cost;
    }
}
```

**Convenção:** campos privados usam `_camelCase` ou `camelCase`. Campos públicos em Unity aparecem no Inspector — veremos na lição 2.4.

**Encapsulamento:** esconda dados internos (`private`) e exponha comportamento controlado (`public` methods/properties). Evita que código externo corrompa o estado — ex.: `player._currentMana = -999`.

### 2.5 Properties — acesso controlado a campos

C# tem **properties** — alternativa elegante a getters/setters:

```csharp
class Card
{
    public string Name { get; set; }
    public int ManaCost { get; set; }

    // property com lógica no set
    private int _attack;
    public int Attack
    {
        get { return _attack; }
        set
        {
            if (value < 0) value = 0; // nunca negativo
            _attack = value;
        }
    }
}
```

Forma curta (auto-property):

```csharp
public string Name { get; set; }
public int ManaCost { get; set; }
```

Properties são muito usadas em C# — mais idiomáticas que campos públicos diretos (exceto no Unity Inspector, onde campos `[SerializeField]` são comuns).

### 2.6 `this` — referência ao objeto atual

```csharp
class Card
{
    public string Name;

    public Card(string name)
    {
        this.Name = name; // this = esta instância
    }

    public bool IsSameCard(Card other)
    {
        return this.Name == other.Name;
    }
}
```

Use `this` quando o parâmetro tem o **mesmo nome** do campo, ou para deixar explícito que você fala do objeto atual.

### 2.7 Herança — reutilizar e estender

**Herança** permite criar uma classe que **herda** campos e métodos de outra e **adiciona ou modifica** comportamento.

```csharp
class Card
{
    public string Name { get; set; }
    public int ManaCost { get; set; }

    public virtual void Play()
    {
        // lógica base de jogar carta
    }
}

class CreatureCard : Card  // CreatureCard É UM Card
{
    public int Attack { get; set; }
    public int Defense { get; set; }

    public override void Play()
    {
        // lógica específica de criatura
        // invoca criatura no campo
    }
}

class SpellCard : Card  // SpellCard É UM Card
{
    public int Damage { get; set; }

    public override void Play()
    {
        // lógica específica de magia
        // aplica dano direto
    }
}
```

Sintaxe: `class Derivada : Base`

**Relação "é um" (is-a):** `CreatureCard` **é um** `Card`. `SpellCard` **é um** `Card`.

### 2.8 `virtual` e `override` — polimorfismo básico

- **`virtual`** na classe base: "este método **pode** ser sobrescrito"
- **`override`** na classe filha: "estou **substituindo** a implementação"

```csharp
class Card
{
    public virtual string GetDescription()
    {
        return $"{Name} (Custo: {ManaCost})";
    }
}

class CreatureCard : Card
{
    public int Attack { get; set; }
    public int Defense { get; set; }

    public override string GetDescription()
    {
        return $"{Name} — ATK:{Attack} DEF:{Defense} (Custo: {ManaCost})";
    }
}
```

Uso polimórfico:

```csharp
Card card1 = new CreatureCard { Name = "Goblin", Attack = 2, Defense = 1, ManaCost = 1 };
Card card2 = new SpellCard { Name = "Fireball", Damage = 6, ManaCost = 4 };

Console.WriteLine(card1.GetDescription()); // usa override de CreatureCard
Console.WriteLine(card2.GetDescription()); // usa override de SpellCard
```

A variável é do tipo `Card`, mas o método executado depende do **tipo real** do objeto — isso é **polimorfismo** (veremos mais na lição 1.5).

### 2.9 `base` — acessar a classe pai

```csharp
class CreatureCard : Card
{
    public int Attack { get; set; }

    public CreatureCard(string name, int manaCost, int attack)
        : base(name, manaCost)  // chama construtor da classe pai
    {
        Attack = attack;
    }

    public override string GetDescription()
    {
        return base.GetDescription() + $" ATK:{Attack}";
        // base.GetDescription() chama a versão da classe Card
    }
}
```

**`: base(...)`** no construtor chama o construtor da classe pai **antes** de executar o corpo do filho.

### 2.10 Hierarquia no card game

```
        Card (base)
       /    \
CreatureCard  SpellCard
```

Cada tipo compartilha `Name`, `ManaCost`, `Play()` — mas implementa `Play()` de forma diferente.

Isso prepara o terreno para:
- Processar qualquer carta como `Card` (mão do jogador: `List<Card>`)
- Comportamento específico por tipo via `override`
- Unity: cada carta pode ser um `GameObject` com script que herda de `CardBehaviour : MonoBehaviour` (lição 2.4)

### 2.11 Composição vs. herança (introdução)

Herança não é a única forma de reutilizar código.

- **Herança (is-a):** `CreatureCard` **é um** `Card`
- **Composição (has-a):** `Player` **tem um** `Deck`, **tem uma** `Hand`

```csharp
class Player
{
    public string Name { get; set; }
    public Hand Hand { get; set; }   // composição
    public int CurrentMana { get; set; }
}
```

**Regra prática:** prefira composição quando a relação for "tem um". Use herança quando for genuinamente "é um". Herança profunda (`A → B → C → D`) costuma ser sinal de design ruim.

---

## 3. Exemplos Simples

### Exemplo 1 — Classe Card básica

```csharp
class Card
{
    public string Name { get; set; }
    public int ManaCost { get; set; }

    public Card(string name, int manaCost)
    {
        Name = name;
        ManaCost = manaCost;
    }

    public bool CanPlay(int currentMana)
    {
        return currentMana >= ManaCost;
    }
}
```

### Exemplo 2 — Player com encapsulamento

```csharp
class Player
{
    public string Name { get; set; }
    private int _currentMana;

    public int CurrentMana => _currentMana; // read-only property

    public Player(string name, int startingMana)
    {
        Name = name;
        _currentMana = startingMana;
    }

    public bool TrySpendMana(int cost)
    {
        if (cost > _currentMana) return false;
        _currentMana -= cost;
        return true;
    }
}
```

### Exemplo 3 — Herança com override

```csharp
class Card
{
    public string Name { get; set; }
    public int ManaCost { get; set; }

    public virtual void OnPlay()
    {
        // efeito genérico
    }
}

class SpellCard : Card
{
    public int Damage { get; set; }

    public override void OnPlay()
    {
        // aplica Damage ao alvo
    }
}
```

### Exemplo 4 — Lista polimórfica (mão do jogador)

```csharp
List<Card> hand = new List<Card>
{
    new CreatureCard { Name = "Goblin", ManaCost = 1, Attack = 2 },
    new SpellCard { Name = "Fireball", ManaCost = 4, Damage = 6 },
    new CreatureCard { Name = "Dragon", ManaCost = 8, Attack = 10 }
};

foreach (Card card in hand)
{
    if (card.CanPlay(player.CurrentMana))
        Console.WriteLine($"{card.Name} — jogável");
}
```

(`List<Card>` será aprofundado na lição 1.6 — aqui o foco é a ideia de tratar tipos diferentes como `Card`.)

### Exemplo 5 — Construtor com `base`

```csharp
class CreatureCard : Card
{
    public int Attack { get; set; }
    public int Defense { get; set; }

    public CreatureCard(string name, int manaCost, int attack, int defense)
        : base(name, manaCost)
    {
        Attack = attack;
        Defense = defense;
    }
}
```

---

## 4. Edge Cases

1. **Herança múltipla:** C# **não permite** herdar de duas classes. Só uma classe base. Para múltiplos "contratos", use interfaces (lição 1.5).

2. **Campos vs. properties na herança:** se a classe base tem `public int Attack`, a filha herda diretamente. Se for `private`, a filha **não acessa** — precisa de `protected` ou property pública.

3. **Construtor esquecido:** se a classe base só tem construtor com parâmetros, a filha **deve** chamar `: base(...)` — senão erro de compilação.

4. **`new` vs. `override`:** `new` **esconde** o método da base (não polimorfismo); `override` **substitui** (polimorfismo). Prefira `override` quando a intenção é polimorfismo.

5. **Objetos são reference types:** `Card a = b` copia a **referência**, não o objeto. Modificar `a` afeta `b`. Diferente de `struct` (value type).

6. **Null reference:** `Card card = null; card.Play();` → `NullReferenceException`. Sempre valide antes de usar.

7. **Herança profunda:** `Card → PlayableCard → CreatureCard → LegendaryCreatureCard` — difícil de manter. Considere composição ou interfaces.

---

## 5. Erros Comuns de Iniciantes

| Erro | Problema | Correção |
|------|----------|----------|
| Tudo `public` | Quebra encapsulamento | `private` por padrão; `public` só o necessário |
| Campos públicos sem validação | Estado inválido (`ManaCost = -5`) | Use properties com validação no `set` |
| Herança onde composição bastaria | Hierarquia rígida | "Player tem Hand" > "Hand herda de Player" |
| Esquecer `: base(...)` | Erro de compilação | Chame construtor pai explicitamente |
| Confundir `override` com `new` | Comportamento inesperado | Use `override` para polimorfismo |
| Classe "Deus" com tudo dentro | Viola responsabilidade única | Divida: `Card`, `Player`, `Deck`, `GameState` |
| Instanciar sem `new` | Tipos referência precisam de instância | `var card = new Card(...)` |

---

## 6. Boas Práticas

1. **Uma classe, uma responsabilidade.** `Card` representa carta; `Player` representa jogador; `Deck` gerencia coleção de cartas.

2. **Encapsule estado interno.** Campos privados + properties/métodos públicos.

3. **Construtores garantem estado válido.** Objetos nascem consistentes — sem `ManaCost` negativo.

4. **Herança para "é um".** `CreatureCard : Card` ✓. `Hand : List<Card>` — prefira composição.

5. **Métodos virtuais na base, override nas filhas.** Ponto de extensão claro para tipos de carta.

6. **Nomes claros e PascalCase** para classes e métodos públicos — convenção C#/Unity.

7. **Prepare para Unity:** classes como `Card` hoje viram scripts `MonoBehaviour` amanhã — a lógica de OOP que você aprende aqui transfere direto.

```csharp
// hoje (console)
class CreatureCard : Card { ... }

// amanhã (Unity — lição 2.4)
public class CreatureCard : CardBehaviour { ... }
```

---

## 7. Resumo da Lição

- **Classe** = molde; **objeto** = instância criada com `new`
- **Campos** guardam estado; **métodos** definem comportamento
- **Construtor** inicializa o objeto; use `: base(...)` na herança
- **Encapsulamento:** `private` esconde; `public` expõe; `protected` para filhas
- **Properties** (`get`/`set`) controlam acesso a dados
- **Herança** (`class Filha : Base`) reutiliza e estende código
- **`virtual`/`override`** habilitam polimorfismo
- **`base`** acessa membros da classe pai
- Prefira **composição** ("tem um") quando herança ("é um") não fizer sentido
- No card game: `Card` → `CreatureCard`, `SpellCard`; `Player` compõe `Hand`

---

## 8. Exercício

Modele as entidades básicas do card game usando classes e herança.

**Parte 1 — Classe base `Card`:**

- Properties: `Name`, `ManaCost`
- Construtor que recebe ambos
- Método `CanPlay(int currentMana)` → `bool`
- Método virtual `GetDescription()` → string no formato `"Nome (Custo: X)"`
- Método virtual `OnPlay()` → void (pode só imprimir `"Carta X jogada"`)

**Parte 2 — Classe `CreatureCard : Card`:**

- Properties: `Attack`, `Defense`
- Construtor com `: base(name, manaCost)`
- Override `GetDescription()` → `"Nome — ATK:X DEF:Y (Custo: Z)"`
- Override `OnPlay()` → imprime `"Criatura Nome entra em campo"`

**Parte 3 — Classe `SpellCard : Card`:**

- Property: `Damage`
- Construtor com `: base(name, manaCost)`
- Override `GetDescription()` e `OnPlay()` (dano direto)

**Parte 4 — Classe `Player`:**

- Properties: `Name`, `CurrentMana` (encapsulada — sem set público direto)
- Construtor: nome + mana inicial
- Método `TryPlayCard(Card card)`:
  - Verifica `CanPlay`
  - Se sim: gasta mana, chama `card.OnPlay()`, retorna `true`
  - Se não: retorna `false`

**Parte 5 — Teste polimórfico:**

```csharp
Player player = new Player("Ana", 5);

Card[] hand = {
    new CreatureCard("Goblin", 1, 2, 1),
    new SpellCard("Fireball", 4, 6),
    new CreatureCard("Dragon", 8, 10, 8)
};

foreach (Card card in hand)
{
    Console.WriteLine(card.GetDescription());
    player.TryPlayCard(card);
}
```

**Extra:** adicione classe `TrapCard : Card` com property `EffectDescription` e override de `OnPlay`.
