---
module_number: 1
lesson_in_module: 5
lesson_number: 1-5
lesson_name: Interfaces and Polymorphism
captured_date: 2026-07-06
course: unity
---

# Lição 1.5 — Interfaces e Polimorfismo

**Tópico 1:** Fundamentos de C# para Programadores  
**Objetivo:** Implementar abstrações reutilizáveis  
**Pré-requisito:** Lição 1.4 — OOP: Classes e herança

---

## 1. Introdução

Na lição anterior você criou hierarquias com herança: `Card` → `CreatureCard` → `SpellCard`. Isso funciona bem quando as classes compartilham **estado e comportamento comum**.

Mas e se você quiser que tipos **completamente diferentes** compartilhem o mesmo comportamento?

- Uma `CreatureCard` pode ser **jogada** no campo.
- Uma `SpellCard` também pode ser **jogada**.
- Um `Player` pode **descartar** uma carta.
- Um `Deck` pode **embaralhar** cartas.

Todos esses objetos fazem coisas parecidas, mas não pertencem à mesma árvore de herança. É aqui que entram **interfaces** e **polimorfismo**.

Nesta lição você vai aprender:

- O que é uma interface e por que ela existe
- Como declarar e implementar interfaces em C#
- Polimorfismo: tratar objetos diferentes pelo mesmo tipo
- Diferença entre interface, classe abstrata e herança
- Múltiplas interfaces na mesma classe

**Por que isso importa?** No seu card game, o servidor vai enviar eventos como `"card_played"`, `"card_discarded"`, `"turn_ended"`. Seu código cliente precisa reagir a **qualquer ação jogável** sem saber o tipo exato de cada objeto. Interfaces permitem isso de forma limpa.

**Onde você vai usar no projeto?** Uma interface `IPlayable` para cartas jogáveis, `IDamageable` para criaturas que recebem dano, `INetworkSerializable` para objetos que viram JSON e voltam. Polimorfismo vai aparecer em listas como `List<Card>` onde cada carta se comporta diferente ao ser jogada.

---

## 2. Teoria

### 2.1 O problema que interfaces resolvem

Imagine que você tem esta hierarquia da lição 1.4:

```csharp
class Card { /* Name, ManaCost, Attack */ }
class CreatureCard : Card { /* Defense, Health */ }
class SpellCard : Card { /* EffectDescription */ }
```

Agora você quer um método `PlayCard()` que funcione com **qualquer carta**. Com herança pura, você poderia colocar `Play()` na classe `Card` com `virtual`/`override`. Mas e se `Player` também precisar de um método `Play()` com significado diferente? E se `TrapCard` (que não herda de `Card`) também for jogável?

Herança modela **"é um"** (`CreatureCard` **é uma** `Card`).  
Interface modela **"pode fazer"** (`CreatureCard` **pode ser jogada**, `SpellCard` **pode ser jogada**).

### 2.2 O que é uma interface

Uma **interface** é um contrato: define **quais métodos e propriedades** uma classe deve ter, **sem implementação** (na maioria dos casos).

```csharp
interface IPlayable
{
    void Play();
    bool CanPlay(int currentMana);
}
```

Convenção em C#: interfaces começam com **`I`** (`IPlayable`, `IDamageable`).

Uma classe **implementa** a interface com `: IPlayable`:

```csharp
class CreatureCard : Card, IPlayable
{
    public void Play()
    {
        Console.WriteLine($"{Name} entrou no campo!");
    }

    public bool CanPlay(int currentMana)
    {
        return currentMana >= ManaCost;
    }
}
```

A classe **promete** ter todos os membros da interface. Se faltar algum, o compilador reclama.

Comparação com TypeScript — muito parecido:

```typescript
interface IPlayable {
    play(): void;
    canPlay(currentMana: number): boolean;
}
```

Em Go, interfaces são implícitas (você não declara `implements`). Em C#, a implementação é **explícita** — você escreve `: IPlayable` na declaração da classe.

### 2.3 Polimorfismo — um tipo, muitos comportamentos

**Polimorfismo** significa "muitas formas". Em C#, você trata objetos de tipos diferentes através de um **tipo comum** (interface ou classe base), e cada objeto responde de forma diferente.

```csharp
IPlayable card1 = new CreatureCard { Name = "Goblin", ManaCost = 1 };
IPlayable card2 = new SpellCard { Name = "Fireball", ManaCost = 4 };

List<IPlayable> hand = new List<IPlayable> { card1, card2 };

foreach (IPlayable card in hand)
{
    if (card.CanPlay(5))
    {
        card.Play(); // cada carta executa SEU Play()
    }
}
```

O `foreach` não sabe se é `CreatureCard` ou `SpellCard`. Ele só sabe que o objeto **implementa `IPlayable`**. Em tempo de execução, o C# chama o `Play()` correto — isso é **dispatch dinâmico** (igual ao `virtual`/`override` da herança).

### 2.4 Interface vs. classe abstrata

| | Interface | Classe abstrata |
|---|---|---|
| Herança múltipla | ✅ Uma classe pode implementar várias interfaces | ❌ Só uma classe base |
| Estado (campos) | ❌ Não pode ter campos de instância* | ✅ Pode ter campos e construtores |
| Implementação padrão | ✅ Desde C# 8 (métodos com corpo) | ✅ Métodos concretos e abstratos |
| Quando usar | Contrato de comportamento | Compartilhar código + estrutura comum |

\*Interfaces podem ter propriedades, mas são contratos — a implementação fica na classe.

**Regra prática para o card game:**

- Use **herança** quando há estado compartilhado (`Card` com `Name`, `ManaCost`).
- Use **interface** quando há comportamento compartilhado entre tipos não relacionados (`IPlayable`, `IDamageable`, `ISerializable`).

### 2.5 Múltiplas interfaces

Uma classe pode implementar várias interfaces:

```csharp
interface IDamageable
{
    void TakeDamage(int amount);
    bool IsAlive { get; }
}

class CreatureCard : Card, IPlayable, IDamageable
{
    public int Health { get; set; }

    public void Play() { /* entra no campo */ }

    public bool CanPlay(int currentMana) => currentMana >= ManaCost;

    public void TakeDamage(int amount)
    {
        Health -= amount;
    }

    public bool IsAlive => Health > 0;
}
```

Agora `CreatureCard` pode ser tratada como `Card`, como `IPlayable` ou como `IDamageable` — dependendo do que o código precisa naquele momento.

### 2.6 Casting — quando você precisa do tipo específico

Às vezes você tem um `IPlayable` mas precisa acessar algo específico de `CreatureCard`:

```csharp
IPlayable playable = new CreatureCard { Health = 5 };

// Cast seguro com 'as' — retorna null se falhar
CreatureCard creature = playable as CreatureCard;
if (creature != null)
{
    Console.WriteLine(creature.Health);
}

// Cast com verificação com 'is' (pattern matching moderno)
if (playable is CreatureCard c)
{
    Console.WriteLine(c.Health);
}
```

Prefira `is` + pattern matching em vez de cast direto `(CreatureCard)playable`, que lança exceção se o tipo estiver errado.

---

## 3. Exemplos Simples

### Exemplo 1 — Interface básica para cartas jogáveis

```csharp
interface IPlayable
{
    string Name { get; }
    int ManaCost { get; }
    void Play();
    bool CanPlay(int currentMana);
}

class SpellCard : IPlayable
{
    public string Name { get; set; }
    public int ManaCost { get; set; }
    public string Effect { get; set; }

    public void Play()
    {
        Console.WriteLine($"Lançando {Name}: {Effect}");
    }

    public bool CanPlay(int currentMana) => currentMana >= ManaCost;
}
```

### Exemplo 2 — Polimorfismo com lista heterogênea

```csharp
void PlayAllAffordable(List<IPlayable> cards, int mana)
{
    foreach (IPlayable card in cards)
    {
        if (card.CanPlay(mana))
        {
            card.Play();
            mana -= card.ManaCost;
        }
    }
}
```

A função não conhece `CreatureCard` nem `SpellCard`. Ela só exige o contrato `IPlayable`.

### Exemplo 3 — Interface para serialização (preview do WebSocket)

```csharp
interface IGameEvent
{
    string EventType { get; }
    string ToJson();
}

class CardPlayedEvent : IGameEvent
{
    public string CardId { get; set; }
    public string PlayerId { get; set; }
    public string EventType => "card_played";

    public string ToJson()
    {
        return $"{{\"type\":\"{EventType}\",\"cardId\":\"{CardId}\",\"playerId\":\"{PlayerId}\"}}";
    }
}
```

Mais adiante, na lição de Collections e depois WebSocket, você vai substituir essa concatenação manual por serialização JSON real — mas o **padrão** de interface já está aqui.

---

## 4. Casos de Borda

**Interface vazia (`interface IMarker { }`)**  
Existe, mas é raro e geralmente desnecessário. Em C# moderno, prefira interfaces com pelo menos um membro significativo.

**Métodos com implementação padrão (C# 8+)**  
Interfaces podem ter corpo:

```csharp
interface IPlayable
{
    void Play();
    bool CanPlay(int currentMana);

    // Implementação padrão
    void PlayIfAffordable(int mana)
    {
        if (CanPlay(mana)) Play();
    }
}
```

Classes que implementam `IPlayable` herdam `PlayIfAffordable` automaticamente, mas ainda precisam implementar `Play()` e `CanPlay()`.

**Propriedades somente leitura na interface**  
Se a interface declara `string Name { get; }`, a classe pode implementar com `{ get; set; }` — adicionar `set` é permitido (contrato mínimo).

**Structs também implementam interfaces**  
Em C#, `struct` pode implementar interface, mas não herdar de outra classe. Útil para tipos leves como `CardId : IEquatable<CardId>`.

**Null em referências de interface**  
`IPlayable card = null;` compila, mas `card.Play()` lança `NullReferenceException`. Sempre valide antes de chamar.

---

## 5. Erros Comuns

**1. Confundir interface com classe abstrata**  
Colocar lógica pesada e estado em interfaces (pré-C# 8) ou usar herança quando um contrato simples bastaria.

**2. Interface gigante ("God interface")**  
Uma `ICard` com 20 métodos força toda carta a implementar tudo, mesmo traps que não atacam. Prefira interfaces pequenas e focadas (`IPlayable`, `IAttackable`, `IDiscardable`).

**3. Esquecer de implementar todos os membros**  
O compilador avisa, mas iniciantes às vezes implementam com `throw new NotImplementedException()` e esquecem de voltar. Isso explode em runtime.

**4. Cast desnecessário**  
Fazer `(CreatureCard)card` em todo lugar em vez de projetar o código para usar a interface. Se você precisa de cast constante, talvez a interface esteja incompleta.

**5. Não usar convenção `I` no nome**  
`Playable` em vez de `IPlayable` compila, mas foge da convenção C# e confunde com classes concretas.

---

## 6. Boas Práticas

**Interfaces pequenas e coesas (Interface Segregation)**  
Uma interface deve representar **uma responsabilidade**. `IPlayable` para jogar, `IDamageable` para receber dano — não misture tudo em `ICardActions`.

**Programe contra abstrações, não implementações**  
Métodos devem receber `IPlayable`, não `CreatureCard`, quando possível. Isso facilita testes e extensão (novos tipos de carta sem mudar código existente).

**Combine herança + interface**  
Padrão comum no seu projeto:

```csharp
class CreatureCard : Card, IPlayable, IDamageable { }
```

`Card` traz estado compartilhado; interfaces trazem comportamentos contratuais.

**Use `is` em vez de cast agressivo**  
Pattern matching é mais seguro e legível:

```csharp
if (card is IPlayable playable && playable.CanPlay(mana))
    playable.Play();
```

**Nomeie pensando no domínio do jogo**  
`IPlayable`, `ITargetable`, `IGameEvent` — nomes que seu time (e você daqui 3 meses) entendem sem abrir o código.

---

## 7. Resumo da Lição

- **Interface** = contrato de comportamento; define o que uma classe **deve** fazer, sem dizer como (na maioria dos casos).
- **Implementação** = classe declara `: INomeDaInterface` e fornece todos os membros exigidos.
- **Polimorfismo** = tratar objetos diferentes pelo tipo da interface/classe base; o método correto é chamado em runtime.
- **Herança** modela "é um"; **interface** modela "pode fazer".
- Uma classe pode **herdar de uma classe** e **implementar várias interfaces**.
- Use **casting seguro** (`is`, `as`) quando precisar do tipo concreto.
- No card game: interfaces desacoplam regras de jogo dos tipos concretos de carta — essencial para multiplayer e integração WebSocket.

---

## 8. Exercício

Você está modelando o sistema de ações do card game. Crie:

1. Uma interface `IPlayable` com:
   - `string Name { get; }`
   - `int ManaCost { get; }`
   - `bool CanPlay(int currentMana)`
   - `void Play()`

2. Uma interface `IDamageable` com:
   - `int Health { get; }`
   - `void TakeDamage(int amount)`
   - `bool IsAlive { get; }`

3. Três classes:
   - `CreatureCard` — implementa `IPlayable` e `IDamageable` (criatura entra no campo ao jogar e pode receber dano)
   - `SpellCard` — implementa apenas `IPlayable` (feitiço resolve efeito ao jogar, sem Health)
   - `TrapCard` — implementa apenas `IPlayable` (armadilha ativa ao ser jogada, com lógica diferente de `SpellCard`)

4. Um método `void ProcessTurn(List<IPlayable> hand, int mana, List<IDamageable> enemies)` que:
   - Percorre a mão e joga a **primeira** carta que `CanPlay` permitir (reduzindo o mana)
   - Depois, se houver inimigos vivos, aplica **3 de dano** ao primeiro `IDamageable` com `IsAlive == true`

Não precisa de Unity nem JSON — apenas C# puro com `Console.WriteLine` para mostrar o que acontece.
