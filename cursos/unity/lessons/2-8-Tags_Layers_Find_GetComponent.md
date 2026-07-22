---
module_number: 2
lesson_in_module: 8
lesson_number: 2-8
lesson_name: Tags, Layers e Find/GetComponent
captured_date: 2026-07-22
course: unity
---

# Lição 2.8 — Tags, Layers e Find/GetComponent

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Organizar e encontrar GameObjects  
**Pré-requisito:** Lição 2.7 — Input básico

---

## 1. Introdução

Na aula 2.7 você capturou a **intenção** do jogador (`PlayerIntentInput`: Space, cliques, Escape). Ainda faltava um pedaço: **achar** o objeto certo na cena — a câmera, a mão, a carta — e pegar o **componente** certo nele.

Nesta aula você aprende a **organizar** GameObjects com Tags e Layers, e a **encontrá-los** (e aos Components) por código com Find e GetComponent.

**Por que importa?** Input sozinho não sabe “qual carta”. Prefabs sozinhos não sabem “onde está a mão”. Sem uma forma estável de localizar objetos e scripts, cada script vira uma caça manual no Inspector — e o card game multiplayer precisa de referências claras (mesa, âncoras, proxies).

**Onde usa?** Em todo setup da cena: achar `Main Camera`, achar objetos com tag `Player`, filtrar colisões por Layer, e obter o `CardProxy` / `Transform` / `Collider` de um GameObject já encontrado.

---

## 2. Teoria

### 2.1 Três ferramentas, três papéis

| Ferramenta | Ideia | Pergunta que responde |
|------------|--------|------------------------|
| **Tag** | Etiqueta de texto no GameObject | “Quem é este objeto no jogo?” |
| **Layer** | Camada (número/nome) | “Em que ‘grupo’ ele entra para física/câmera/raycast?” |
| **Find / GetComponent** | Busca em runtime | “Onde está X?” / “Qual script/componente tem?” |

Tag ≠ Layer. Tag é identidade lógica (“Player”, “Card”, “Untagged”). Layer é filtro de sistema (colisão, culling da câmera). Misturar os dois mentalmente causa bugs chatos.

### 2.2 Tags

Cada GameObject tem **uma** Tag (string). A Unity traz algumas prontas (`Untagged`, `Player`, `MainCamera`, `Respawn`…). Você cria as suas no Editor (Tags & Layers).

Uso típico no card game (conceitual):

- `MainCamera` — câmera principal  
- `Card` — proxy de carta  
- `HandAnchor` / `BoardAnchor` — âncoras vazias  

Tag é **rótulo**, não hierarquia. Pai e filho podem ter tags diferentes.

### 2.3 Layers

Layers também são escolhidas no Inspector (Default, UI, Ignore Raycast, Water… + as que você criar).

Para o MVP de cartas, Layers entram com força depois (raycast, física). Hoje: entenda que Layer **agrupa** para o motor decidir “isto colide com aquilo?” ou “esta câmera vê isto?”. Tag **nomeia** para o seu código.

### 2.4 Encontrar GameObjects

Formas clássicas (API antiga, ainda comum no aprendizado):

| Método | O que faz | Cuidado |
|--------|-----------|--------|
| `GameObject.Find("Nome")` | Busca pelo **nome** na Hierarchy | Frágil: renomeou = quebrou |
| `GameObject.FindWithTag("Tag")` | Primeiro objeto com aquela Tag | Precisa existir; senão `null` |
| `GameObject.FindGameObjectsWithTag("Tag")` | **Todos** com a Tag | Array; pode estar vazio |

`Find` por nome percorre a cena — caro se abusado a cada frame. Prefira **uma vez** no `Awake`/`Start` (aula 2.5) e guardar a referência.

**Importante:** se a string da Tag **não estiver cadastrada** em Project Settings → Tags and Layers, `FindWithTag` lança `UnityException: Tag: X is not defined` (não devolve `null`). `null` só ocorre quando a Tag existe no projeto, mas nenhum GameObject ativo a usa.

### 2.5 GetComponent — do objeto ao script

Achar o GameObject não basta: você quer o **MonoBehaviour** ou o Collider.

```text
GameObject  →  GetComponent<T>()  →  componente T (ou null)
```

Variantes úteis:

- `GetComponent<T>()` — neste objeto  
- `GetComponentInChildren<T>()` — neste + filhos  
- `GetComponentInParent<T>()` — neste + pais  

No card game: achar o `CardProxy` no Prefab, ou o `Transform` da âncora, sem “adivinhar” campos públicos demais.

### 2.6 Referência no Inspector vs Find

Duas escolas:

1. **Arrastar no Inspector** (`[SerializeField]`) — explícito, estável, ótimo para ligações fixas da cena  
2. **Find / Tag** — útil quando o objeto nasce depois, ou quando você não quer acoplar tudo no Inspector  

Para âncoras e câmera da mesa, SerializeField costuma vencer. Para “todas as cartas com tag Card”, FindWithTag / FindGameObjectsWithTag faz sentido.

### 2.7 `null` é o resultado honesto

Se não achou: `null`. Chamar método em `null` = `NullReferenceException`. Sempre considerar “e se não existir?” — principalmente no `Start`, antes de usar.

---

## 3. Exemplos simples

### Exemplo A — achar pela Tag e pegar o Transform

```csharp
using UnityEngine;

public class HandLocator : MonoBehaviour
{
    Transform handAnchor;

    void Awake()
    {
        GameObject found = GameObject.FindWithTag("HandAnchor");
        if (found == null)
        {
            Debug.LogWarning("Nenhum HandAnchor na cena.");
            return;
        }

        handAnchor = found.transform;
        Debug.Log($"Mão encontrada: {handAnchor.name}");
    }
}
```

Busca **uma vez** no `Awake`, guarda referência.

### Exemplo B — Find por nome (e por que é frágil)

```csharp
void Start()
{
    GameObject cam = GameObject.Find("Main Camera");
    if (cam != null)
        Debug.Log("Câmera achada pelo nome.");
}
```

Se alguém renomear para `MainCamera`, quebra. Tag `MainCamera` costuma ser mais estável.

### Exemplo C — GetComponent no próprio objeto

```csharp
using UnityEngine;

public class CardProxy : MonoBehaviour
{
    Collider col;

    void Awake()
    {
        col = GetComponent<Collider>();
        if (col == null)
            Debug.LogWarning("CardProxy sem Collider.");
    }
}
```

### Exemplo D — várias cartas pela mesma Tag

```csharp
void Start()
{
    GameObject[] cards = GameObject.FindGameObjectsWithTag("Card");
    Debug.Log($"Cartas na cena: {cards.Length}");

    foreach (GameObject go in cards)
    {
        CardProxy proxy = go.GetComponent<CardProxy>();
        if (proxy != null)
            Debug.Log($"Carta: {proxy.name}");
    }
}
```

---

## 4. Casos extremos

- **Tag não cadastrada:** usar string que não existe nas Tags do projeto → erro em runtime ao chamar FindWithTag.  
- **Vários com a mesma Tag:** `FindWithTag` devolve **um** (não “o certo”). Se precisa de todos, use `FindGameObjectsWithTag`.  
- **Find no Update:** busca repetida todo frame — custo alto e cheiro de design ruim.  
- **Objeto inativo:** `Find` / FindWithTag **não** acham GameObjects desativados (regra clássica).  
- **GetComponent no filho errado:** script no pai, Collider no filho → `GetComponent` no pai falha; use `GetComponentInChildren`.  
- **Layer vs Tag no raycast:** filtrar por Layer é do sistema de física; Tag você checa depois no objeto atingido (`CompareTag`).

---

## 5. Erros comuns

1. **Achar que Tag e Layer são a mesma coisa** → um é rótulo de código; o outro é filtro da engine.  
2. **`Find` todo frame** → performance e código frágil.  
3. **Não checar `null`** → crash na primeira cena incompleta.  
4. **Comparar tag com `==` em string sem cuidado** → prefira `CompareTag("Card")` (mais seguro/eficiente no fluxo Unity).  
5. **Esquecer de criar a Tag no Editor** → string no código sem Tag registrada.  
6. **Depender só do nome Hierarchy** → rename quebra; Tag ou SerializeField seguram melhor.

---

## 6. Boas práticas

- **Tags curtas e estáveis** (`Card`, `HandAnchor`, `Player`) — evite nomes longos e “temporários”.  
- **Buscar no Awake/Start, usar depois** — separa “descobrir” de “jogar”.  
- **SerializeField para ligações fixas da cena**; Tag/Find para conjuntos ou descoberta.  
- **`CompareTag` em vez de `gameObject.tag == "..."`** quando for checar.  
- **Uma responsabilidade:** script que localiza âncoras ≠ script que lê input (2.7).  
- Layers: nomeie com intenção (`Cards`, `Table`, `UI`) mesmo que o raycast venha só no Tópico 5.

---

## 7. Resumo da aula

- **Tag** = quem é; **Layer** = em que grupo do motor.  
- **Find / FindWithTag** acham GameObjects; **GetComponent** acha o Component.  
- Busque cedo (`Awake`/`Start`), guarde referência, trate `null`.  
- Input (2.7) traz a intenção; Tags/Find/GetComponent trazem **o alvo** — o elo clique→carta 3D ainda combina com raycast depois.

---

## 8. Exercício

Na cena do card game (Hierarchy com âncoras e Prefab `CardProxy`, como nas aulas anteriores):

1. Crie (no Editor, conceitualmente) as Tags: `HandAnchor` e `Card`. Aplique `HandAnchor` no empty da mão e `Card` em **duas** instâncias do Prefab `CardProxy`.  
2. Crie um script `SceneBinder` em um GameObject vazio (ex.: `Systems`) que, no **`Awake`**:  
   - use `FindWithTag("HandAnchor")` e guarde o `Transform`;  
   - use `FindGameObjectsWithTag("Card")` e logue a **quantidade**;  
   - para cada carta encontrada, faça `GetComponent<CardProxy>()` e, se não for `null`, logue o `name` do GameObject.  
3. Se `HandAnchor` não existir, logue um **Warning** (não quebre com NRE).  
4. Em uma frase: por que este `SceneBinder` **não** deve chamar `FindWithTag` dentro do `Update`.

Critério de sucesso: Tags aplicadas, busca só no Awake, contagem + GetComponent por carta, warning se faltar a âncora, e justificativa do item 4.

---

## 9. Resposta do exercício

```csharp
using UnityEngine;

public class SceneBinder : MonoBehaviour
{
    Transform handAnchor;

    void Awake()
    {
        GameObject handGo = GameObject.FindWithTag("HandAnchor");
        if (handGo == null)
        {
            Debug.LogWarning("Nenhum HandAnchor na cena.");
        }
        else
        {
            handAnchor = handGo.transform;
            Debug.Log($"Mão encontrada: {handAnchor.name}");
        }

        GameObject[] cards = GameObject.FindGameObjectsWithTag("Card");
        Debug.Log($"Cartas na cena: {cards.Length}");

        foreach (GameObject go in cards)
        {
            CardProxy proxy = go.GetComponent<CardProxy>();
            if (proxy != null)
                Debug.Log($"Carta: {go.name}");
        }
    }
}
```

### Item 4

O `SceneBinder` não deve chamar `FindWithTag` no `Update` porque a Hierarchy das âncoras/cartas de setup não muda a cada frame: buscar todo frame gasta CPU à toa. O padrão da aula é descobrir **uma vez** no `Awake`/`Start` e guardar a referência.

**Pontos-chave da solução:**

- Tags `HandAnchor` e `Card` cadastradas no Project Settings e aplicadas nos objetos
- Busca só no `Awake`
- Warning se faltar a âncora (sem NRE)
- `FindGameObjectsWithTag` + `GetComponent<CardProxy>` por carta
- Find no Update = anti-padrão

**Pré-requisito de Editor:** a Tag precisa existir em *Edit → Project Settings → Tags and Layers* **antes** do Play; só nomear o GameObject `HandAnchor` não registra a Tag.

---

## 10. Conteúdo extra — perguntas da aula

### 10.1 Tags são IDs únicos?

**Não.** Tag é **rótulo compartilhado**, não ID único.

| Ideia | Analogia web | Exemplo Unity |
|--------|----------------|---------------|
| Tag | `class="card"` ou `data-role="card"` | Várias cartas com Tag `Card` |
| ID único | `id="card-7"` ou primary key | Campo `cardId = "fire-bolt-03"` no script |

```csharp
GameObject[] cards = GameObject.FindGameObjectsWithTag("Card"); // várias OK

public class CardProxy : MonoBehaviour
{
    [SerializeField] string cardId; // identificação única entre elas
}
```

### 10.2 Layers, colisão e “ordem” de camadas

A analogia de **grupos** (“chão”, “cartas”, “UI”) está boa. A ideia de **ordem** tipo z-index **não** é o modelo da física.

Layer não é empilhamento visual. É uma **matriz de permissões**: “grupo A colide com B?”

Analogia web: mais **firewall / CORS** do que CSS stacking.

| Layer A | Layer B | Colidem? |
|---------|---------|----------|
| `Cards` | `Table` | Sim |
| `Cards` | `Cards` | Não (se configurado assim) |
| `UI` | `Cards` | Não |

Configuração: *Edit → Project Settings → Physics → Layer Collision Matrix*.  
Raycast (aulas futuras) também filtra por Layer.

### 10.3 O que é Proxy? Mapa Prefab / cena / runtime

**Proxy** = representação visual/local de algo cujo estado “verdadeiro” vive em outro lugar (servidor / regra de jogo).

| Conceito | Web | Unity (curso) |
|----------|-----|----------------|
| Dado real | JSON da API / banco | Carta no backend |
| Proxy | Card da UI que mostra o JSON | `CardProxy` — mesh + collider + script |
| Âncora | `<div class="hand">` (container) | `HandAnchor` — empty “aqui fica a mão” |
| Prefab | Componente React `Card.tsx` | Asset `CardProxy.prefab` |
| Instância na Hierarchy | `<Card />` no JSX | Cópia ligada ao Prefab na cena |
| Instância em runtime | createElement dinâmico | `Instantiate(prefab)` no Play |

```text
Prefab (Project)     = template / receita
    ↓ instancia
GameObject na cena   = nó na Hierarchy (como nó no DOM)
    ↓ tem
Components           = Transform, Collider, CardProxy
    ↓ sob
HandAnchor           = container / slot
CardProxy            = a “view” da carta
```

- **Âncora** = onde encaixar.  
- **Proxy** = o que o jogador vê/clica, espelhando estado que depois virá do WebSocket.

### 10.4 Tag = tipo, ID ou classe? ID único com mesma Tag

| Precisa de… | Use | Exemplo |
|-------------|-----|---------|
| “É uma carta?” | Tag (papel) | `CompareTag("Card")` |
| “É a carta #42?” | Campo seu (ID) | `cardId`, `instanceId` |
| Comportamento OOP | Classe C# | `CardProxy` |

```csharp
foreach (var go in GameObject.FindGameObjectsWithTag("Card"))
{
    var proxy = go.GetComponent<CardProxy>();
    if (proxy != null && proxy.CardId == "spell-001")
        Debug.Log("Achei a spell-001");
}
```

Analogia web: `querySelectorAll('.card')` + `data-id="spell-001"`.

### 10.5 Diferenças densas: Tag vs Layer

**Clique futuro (raycast):** Layer `Cards` filtra o que o raio testa; Tag `Card` confirma no objeto atingido (`CompareTag`).

**UI vs mesa:** Layer `UI` fica fora da física 3D; Tag descreve papel de jogo, não substitui Layer.

**Busca em código:** Tag serve a `FindWithTag` / `FindGameObjectsWithTag`; Layer brilha em física/câmera/raycast (não é o substituto clássico de Find).

| | Tag | Layer |
|---|-----|-------|
| Parece (web) | `data-role` / `class` semântica | regra “quem fala com quem” |
| Pergunta | “O que é?” | “Com quem interage no motor?” |
| Vários iguais | Sim | Sim |
| Único | Não | Não |

### 10.6 Elo com a aula 2.7 (input) e o que ainda vem

| Aula | Papel |
|------|--------|
| 2.7 Input | “Jogador clicou / apertou Space” |
| 2.8 Tags/Find/GetComponent | “Onde está a mão? Quais são as cartas?” |
| Depois (raycast / física) | “O clique acertou **esta** carta 3D” |

```csharp
void Update()
{
    if (!Input.GetMouseButtonDown(0)) return;

    Debug.Log("Intent: PrimaryClick"); // 2.7

    GameObject[] cards = GameObject.FindGameObjectsWithTag("Card"); // 2.8
    Debug.Log($"Há {cards.Length} CardProxy(s) para eventualmente mirar.");
}
```

O elo “clique → exatamente esta carta na mesa” vem no Tópico 5 (raycast).

### 10.7 Analogias web para busca

| Unity | Web |
|-------|-----|
| `FindWithTag("Card")` | `querySelector('[data-role="card"]')` |
| `FindGameObjectsWithTag` | `querySelectorAll(...)` |
| `Find("Main Camera")` | getElementById / nome frágil |
| `GetComponent<CardProxy>()` | pegar o “módulo” daquele nó |
| `SerializeField` no Inspector | props explícitas no JSX |
