---
module_number: 2
lesson_in_module: 4
lesson_number: 2-4
lesson_name: Scripts e MonoBehaviour
captured_date: 2026-07-20
course: unity
---

# Lição 2.4 — Scripts e MonoBehaviour

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Criar scripts Unity e entender o padrão MonoBehaviour  
**Pré-requisito:** Lição 2.3 — Components (Transform, Renderer, Collider)

---

## 1. Introdução

Na aula 2.3 você empilhou capacidades prontas (Transform, Renderer, Collider). Nesta, você cria a **sua** capacidade: um script que vira componente.

Até agora o GameObject era uma caixa com peças da engine. Falta a peça que **você** escreve: a lógica do jogo.

Nesta aula você vai aprender:

- O que é um **script** no Unity e como ele vira **componente**
- O papel da classe base **MonoBehaviour**
- Como criar, anexar e configurar um script pelo Inspector
- Como o script conversa com o GameObject e com outros componentes

**Por que importa?** Sem scripts, a carta só “existe” no espaço. Com scripts, ela pode reagir, guardar dados e, depois, falar com o servidor. No card game, quase toda regra de cliente passa por MonoBehaviour.

**Onde usa no projeto?** Scripts em `CardProxy`, âncoras, mesa — a ponte entre a Hierarchy que você montou e a lógica C# que você já conhece.

---

## 2. Teoria

### 2.1 Script = componente feito por você

Na 2.3: *GameObject organiza; componentes fazem.*

Um **script** Unity é um arquivo `.cs` cuja classe herda de `MonoBehaviour`. Ao anexá-lo a um GameObject, ele aparece no Inspector como mais um bloco cinza — igual Transform ou Collider.

Diferença:

| Tipo | Quem fez | Exemplo |
|------|----------|---------|
| Componente da engine | Unity | Transform, Mesh Renderer, Box Collider |
| Script (MonoBehaviour) | Você | `CardProxy`, `DeckVisual`, `HandLayout` |

Mesma regra mental: **anexar = dar capacidade**. Só que agora a capacidade é código seu.

### 2.2 MonoBehaviour — a ponte C# ↔ Unity

Você já viu herança em C#. Aqui:

```csharp
public class CardProxy : MonoBehaviour
{
}
```

`MonoBehaviour` é a classe base que a engine reconhece. Sem ela (ou sem outra base válida da Unity), o arquivo `.cs` **não** aparece como componente anexável.

O que ela oferece (visão geral; detalhes de ciclo de vida na 2.5):

- Ligação a um **GameObject** concreto (`gameObject`, `transform`)
- Aparição no **Inspector**
- Participação no ciclo de vida da engine (Awake, Start, Update… — próxima aula)

Pense assim: **sua classe C# + MonoBehaviour = componente vivo na cena.**

### 2.3 Como o script “enxerga” o mundo

Dentro de um MonoBehaviour anexado a um objeto:

- `gameObject` — a caixa onde o script está
- `transform` — atalho para o Transform dessa caixa (o mesmo da 2.3)
- Outros componentes — via `GetComponent` (a fundo na 2.8; por agora, a ideia basta)

Exemplo mental: script `CardProxy` no GameObject `Card_01` → `transform.position` é a posição de `Card_01`, não de outro objeto.

Um script **só** “vive” enquanto estiver anexado a algum GameObject na cena (ou em um Prefab — aula 2.6). Arquivo na pasta `Assets` sem estar em ninguém = só código parado.

### 2.4 Campos públicos e o Inspector

Campos `public` (ou com atributo `[SerializeField]`) em MonoBehaviour aparecem no Inspector. Você ajusta valores **sem recompilar** a lógica toda vez.

```csharp
public class CardProxy : MonoBehaviour
{
    public string cardId;
    public int attack;
}
```

No Inspector: campos `Card Id` e `Attack`. Duas cartas, mesmo script, dados diferentes — padrão essencial para card games.

`[SerializeField] private int attack;` — mesmo efeito no Inspector, mas o campo continua privado no C# (melhor encapsulamento; você já viu isso em OOP).

### 2.5 Fluxo prático no Editor

1. No Project: Create → C# Script (ex.: `CardProxy`)
2. Unity gera a classe com o **mesmo nome** do arquivo (obrigatório)
3. Arraste o script para um GameObject **ou** Add Component → nome do script
4. Compile (automático) → bloco aparece no Inspector
5. Ajuste campos públicos / SerializeField

Se o nome da classe ≠ nome do arquivo, a Unity reclama e o componente não anexa direito.

---

## 3. Exemplos simples

### Exemplo A — script mínimo anexado

Arquivo `HelloCard.cs`:

```csharp
using UnityEngine;

public class HelloCard : MonoBehaviour
{
    public string displayName = "Carta";
}
```

Anexe a um Cube sob `HandAnchor`. No Inspector, mude `Display Name` para `"Goblin"`. O script não “faz nada” ainda — mas já é um componente configurável. Isso é o ponto da aula.

### Exemplo B — ler o Transform (sem ciclo de vida avançado)

```csharp
using UnityEngine;

public class CardProxy : MonoBehaviour
{
    public string cardId;

    // Só para ilustrar o vínculo; quando chamar isso fica para a aula 2.5
    public void LogWhereIAm()
    {
        Debug.Log($"{cardId} em {transform.position}");
    }
}
```

`transform` aqui é o da 2.3: posição local/mundial do **mesmo** GameObject. O script não substitui o Transform — ele **usa** o Transform.

### Exemplo C — dois objetos, um script

- `Card_A` com `CardProxy`, `cardId = "card_001"`
- `Card_B` com `CardProxy`, `cardId = "card_002"`

Mesma classe, duas **instâncias** de componente — como duas caixas com a mesma peça, cada uma com seus dados. Isso espelha “muitas cartas, um tipo de comportamento”.

---

## 4. Casos extremos

- **Script sem MonoBehaviour** — classe C# normal na pasta Assets. Útil para modelos de dados (`CardData`), mas **não** anexa na Hierarchy.
- **Mesmo script várias vezes no mesmo objeto** — permitido por padrão. Às vezes útil; às vezes bagunça. Se precisar de uma única instância, isso se resolve depois com padrões/atributos.
- **GameObject desativado** — o componente existe, mas a engine não trata o objeto como ativo (detalhes na 2.5).
- **Componente desabilitado** — checkbox no Inspector do script. O script “existe”, mas fica pausado no ciclo de vida.
- **Namespace / pasta** — organização não muda o fato de ser MonoBehaviour; o que importa é herdar certo e o nome bater com o arquivo.

---

## 5. Erros comuns

1. **Esquecer `: MonoBehaviour`** — o script não vira componente.
2. **Nome do arquivo ≠ nome da classe** — erro de compilação / não anexa.
3. **Editar o `.cs` e achar que “já está na cena”** — precisa estar anexado a um GameObject.
4. **Colocar lógica de jogo em classe estática solta sem necessidade** — no Unity iniciante, o caminho natural é componente na cena.
5. **Confundir o arquivo no Project com a instância no Inspector** — o arquivo é o molde; cada anexo é uma instância com seus valores.

---

## 6. Boas práticas

- **Um script, uma responsabilidade** — `CardProxy` (dados/visual da carta) separado de `HandLayout` (organização da mão).
- **Preferir `[SerializeField] private`** a `public` quando só o Inspector precisa ver o campo.
- **Nomear scripts como componentes** — substantivos claros: `CardProxy`, `DeckAnchorMarker`.
- **Não reinventar Transform/Renderer** — use os componentes da 2.3; o script orquestra.
- **Deixar ciclo de vida para a próxima aula** — hoje o foco é *criar e anexar*; *quando* o código roda é a 2.5.

---

## 7. Resumo

- Script Unity com `MonoBehaviour` = **componente custom** no Inspector.
- Anexar ao GameObject liga seu C# à caixa da Hierarchy.
- `gameObject` / `transform` apontam para **esse** objeto.
- Campos serializados no Inspector = mesma lógica, dados diferentes por carta.
- Arquivo no Project ≠ instância na cena — precisa anexar.

---

## 8. Exercício

No mesmo espírito do `CardProxy` da 2.3 (Cube/Quad sob `HandAnchor` com Transform, Renderer, Collider):

1. Crie o script `CardProxy` (MonoBehaviour) com:
   - `[SerializeField] private string cardId;`
   - `[SerializeField] private string displayName;`
   - um campo público `int attack` (de propósito misto, para contrastar)
2. Anexe-o ao GameObject da carta sob `HandAnchor`.
3. No Inspector, preencha: `cardId = "card_001"`, `displayName = "Goblin"`, `attack = 3`.
4. Responda por escrito (não precisa de Play Mode ainda):
   - O `CardProxy` é um componente da engine ou um componente seu? Por quê?
   - Se você duplicar o GameObject da carta na Hierarchy, o novo objeto compartilha a **mesma instância** de `CardProxy` ou ganha **outra**? O que acontece com os valores do Inspector?
   - Por que `transform.position` dentro de `CardProxy` se refere à carta e não ao `HandAnchor` pai?

Critério de sucesso: script anexado, campos preenchidos no Inspector, e as três respostas coerentes com a aula.

---

## 9. Resposta do exercício

### O `CardProxy` é um componente da engine ou um componente seu? Por quê?

É um componente **seu** (custom). Foi escrito em C# herdando de `MonoBehaviour` e anexado via Add Component — não é Transform/Renderer/Collider da engine.

### Se você duplicar o GameObject da carta, o que acontece com o `CardProxy`?

O novo GameObject ganha **outra instância** de `CardProxy` — **mesmo tipo/classe**, instâncias diferentes. Os valores do Inspector são **copiados** e depois ficam **independentes** (mudar um não muda o outro). O sufixo `_001` / `_002` no nome é só rótulo; não define a instância.

### Por que `transform.position` dentro de `CardProxy` se refere à carta e não ao pai?

Porque `transform` aponta para o Transform do **GameObject onde o script está anexado** (a carta), não do `HandAnchor` pai.

**Pontos-chave da solução:**

- MonoBehaviour seu = componente custom no Inspector
- Duplicar = nova instância do mesmo tipo, valores independentes
- `transform` / `gameObject` = vínculo com o objeto dono do script
