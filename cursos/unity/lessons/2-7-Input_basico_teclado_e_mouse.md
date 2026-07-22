---
module_number: 2
lesson_in_module: 7
lesson_number: 2-7
lesson_name: Input básico (teclado e mouse)
captured_date: 2026-07-21
course: unity
---

# Lição 2.7 — Input básico (teclado e mouse)

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Capturar entrada do jogador (teclado e mouse)  
**Pré-requisito:** Lição 2.6 — Prefabs

---

## 1. Introdução

Na aula 2.6 você transformou o `CardProxy` em **Prefab** — um molde que vira várias instâncias. Ainda falta o jogador **agir**: tecla, clique, movimento do mouse. Nesta aula, a Unity passa a ouvir essa entrada.

Até agora a cena reagia sozinha: `Awake`/`Start` configuravam, `Update` rodava no tempo. O jogador ainda não entrava na conversa.

Nesta aula você aprende a **ler teclado e mouse** com a API clássica de Input da Unity — a ponte entre intenção humana e o que o script faz.

**Por que importa?** Sem input, não há jogo: não dá para “passar o turno”, “selecionar carta” ou “abrir menu”. Mesmo com Prefabs prontos, a mão só ganha vida quando o clique (ou a tecla) chega ao código.

**Onde usa?** Em todo momento de interação: confirmar jogada, navegar UI, atalhos de debug, e — mais adiante — clicar em cartas na mesa (isso se combina com raycast em aulas futuras; hoje o foco é **detectar** a entrada).

---

## 2. Teoria

### 2.1 Input é leitura, não “evento mágico”

A cada frame, no `Update`, você **pergunta** ao sistema: “a tecla Space está pressionada agora?”. A Unity responde com `true`/`false` (ou um número, no caso do eixo).

Pense: o teclado/mouse escrevem um **estado**; o script **consulta** esse estado no momento certo — e o momento certo, no começo, é quase sempre o `Update` (aula 2.5).

### 2.2 Três “sabores” de pressão

Para teclas e botões do mouse, a Unity oferece três perguntas:

| Pergunta | Significado | Uso típico |
|----------|-------------|------------|
| **Está pressionado agora?** (`GetKey` / `GetMouseButton`) | Enquanto segura | Segurar para carregar, mover continuamente |
| **Acabou de apertar neste frame?** (`GetKeyDown` / `GetMouseButtonDown`) | Só no instante do clique | Confirmar, selecionar, toggle |
| **Acabou de soltar neste frame?** (`GetKeyUp` / `GetMouseButtonUp`) | Só no instante do release | Finalizar arraste, “soltar carta” |

No card game, a maior parte das ações é **Down**: um toque = uma intenção. `GetKey` contínuo é mais comum em movimento.

### 2.3 Teclado: tecla física vs nome amigável

Duas formas comuns:

- `KeyCode.Space`, `KeyCode.Escape`, `KeyCode.A` — tecla específica
- Eixos nomeados (`"Horizontal"`, `"Vertical"`) — mapeamento no Input Manager (A/D, setas, etc.)

Para atalhos claros (“Space = confirmar”), `KeyCode` é direto. Para “mover com WASD ou setas”, eixos ajudam.

### 2.4 Mouse: botões e posição

Botões (índice):

- `0` — esquerdo  
- `1` — direito  
- `2` — meio  

Posição: `Input.mousePosition` — coordenadas em **pixels da tela** (origem no canto inferior esquerdo). Isso **não** é posição 3D na mesa. Converter tela → mundo/carta vem depois (raycast). Hoje: saber **onde** o cursor está na tela e **se** clicou.

### 2.5 Onde ler input

```text
Update()  →  ler input  →  reagir (trocar estado, log, mover UI, etc.)
```

Evite ler input em `Awake`/`Start` para ações do jogador: nesse momento a cena ainda está “acordando”, e o jogador normalmente ainda não está jogando de verdade.

### 2.6 Sistema clássico vs Input System novo

Esta aula usa o **Input Manager clássico** (`UnityEngine.Input`) — ainda muito usado e suficiente para MVP e aprendizado.

Existe o **novo Input System** (pacote separado, mais flexível para controles e rebind). Você pode conhecê-lo depois; o raciocínio (Down vs Hold, teclado vs mouse) permanece.

**Nota prática:** se o projeto estiver com Active Input Handling = Input System Package, `UnityEngine.Input` lança `InvalidOperationException`. Para esta aula, use `Both` ou `Input Manager (Old)` em Player Settings.

### 2.7 Play Mode e input

No Editor, o Play Mode é quando a cena **roda de verdade**: scripts entram no ciclo de vida e o input passa a responder. Teste no **Game** view (não no Scene view). Ao parar o Play, mudanças só de runtime não ficam gravadas na Hierarchy.

---

## 3. Exemplos simples

### Exemplo A — tecla Space como “confirmar”

```csharp
using UnityEngine;

public class TurnConfirmInput : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            Debug.Log("Jogador confirmou o turno (Space).");
        }
    }
}
```

Só no frame em que Space **acaba de ser apertado**. Segurar Space não spamaria o log a cada frame.

### Exemplo B — clique esquerdo vs direito

```csharp
void Update()
{
    if (Input.GetMouseButtonDown(0))
        Debug.Log("Clique esquerdo — candidato a selecionar carta.");

    if (Input.GetMouseButtonDown(1))
        Debug.Log("Clique direito — candidato a cancelar / inspecionar.");
}
```

Ainda sem “qual carta”: só a intenção do botão.

### Exemplo C — posição do mouse na tela

```csharp
void Update()
{
    if (Input.GetMouseButtonDown(0))
    {
        Vector3 screenPos = Input.mousePosition;
        Debug.Log($"Clique em tela: x={screenPos.x}, y={screenPos.y}");
    }
}
```

Útil para debug e, depois, como origem de um raycast.

### Exemplo D — eixo contínuo (opcional)

```csharp
void Update()
{
    float h = Input.GetAxis("Horizontal"); // -1 .. 1
    if (Mathf.Abs(h) > 0.01f)
        Debug.Log($"Horizontal: {h}");
}
```

Bom para câmera ou cursor “analógico”; no card game turn-based, botões e cliques costumam bastar no início.

---

## 4. Casos extremos

- **Vários `GetKeyDown` no mesmo frame:** possível se vários scripts escutam a mesma tecla. Todos podem reagir — por isso, depois, centralizar input (um “InputReader”) evita ações duplicadas.
- **Foco da janela:** se o Game view / build não está em foco, o input pode não chegar como você espera no Editor.
- **UI vs mundo:** clique na UI e clique “na mesa” são caminhos diferentes. O Event System (tópico de UI) compete com leitura crua de mouse — por enquanto, teste no Game view sem botões de UI por cima.
- **`GetKey` vs `GetKeyDown` no “passar turno”:** com `GetKey`, um toque longo dispara **muitos** frames — parece bug de “passei o turno 40 vezes”.
- **Mouse fora da Game view:** no Editor, coordenadas ainda existem, mas o significado “sobre a carta” só faz sentido com a tela do jogo em foco.

---

## 5. Erros comuns

1. **Usar `GetKey` onde queria um toque único** → spam de ações. Prefira `GetKeyDown` para confirmações.
2. **Ler input fora do `Update` (ou equivalente por frame)** → perde o instante do Down/Up ou lê estado “velho”.
3. **Achar que `mousePosition` é posição 3D da carta** → é tela; o elo com Collider/Prefab vem depois.
4. **Esquecer o índice do botão** → `GetMouseButtonDown()` sem argumento não existe; precisa de `0`, `1` ou `2`.
5. **Testar só no Scene view** → input do jogo é no **Game** view (ou build). Scene view é para editar.
6. **Active Input Handling só no pacote novo** → `UnityEngine.Input` falha; use `Both`/`Old` nesta aula, ou migre para o Input System novo.

---

## 6. Boas práticas

- **Down para intenções discretas** (confirmar, selecionar, cancelar); **hold** só quando o design pede “enquanto segura”.
- **Um script (ou método) claro por responsabilidade** no início: ex. `DebugInput` só para atalhos de teste, separado da lógica da carta.
- **Logs com significado** (“confirmou turno”, não só “Space”) — facilita quando o WebSocket entrar na história.
- **Não misturar ainda “clique” com “qual Prefab foi atingido”** — primeiro detecte o clique; a mira 3D é outra lição.
- Se vários objetos precisam da mesma tecla, **evite** copiar o mesmo `if (GetKeyDown)` em dez Prefabs — um ouvinte central evita caos (ideia; arquitetura vem depois).

---

## 7. Resumo da aula

- Input clássico = **consultar** teclado/mouse, em geral no `Update`.
- **Down / Hold / Up** mudam o significado da mesma tecla ou botão.
- Mouse: botões por índice + `mousePosition` em **coordenadas de tela**.
- Prefabs (2.6) dão as cartas; input (2.7) dá a **intenção** do jogador — o elo “clique → esta carta” vem mais à frente.

---

## 8. Exercício

Imagine a mesa do card game com o Prefab `CardProxy` já na cena (como nas aulas anteriores).

Crie (ou descreva) um script `PlayerIntentInput` em um GameObject vazio na Hierarchy (ex.: `Input`) que, **somente no `Update`**:

1. Com **Space** (`GetKeyDown`): logue `"Intent: ConfirmTurn"`.
2. Com **clique esquerdo** (`GetMouseButtonDown(0)`): logue `"Intent: PrimaryClick"` **e** a posição `Input.mousePosition` (x e y).
3. Com **clique direito** (`GetMouseButtonDown(1)`): logue `"Intent: Cancel"`.
4. Com **Escape** (`GetKeyDown`): logue `"Intent: OpenPause"`.
5. **Não** use `GetKey` / `GetMouseButton` contínuos neste exercício — só as variantes **Down**.
6. Em uma frase, explique por que este script **não** precisa estar no Prefab da carta para “ouvir” Space e cliques.

Critério de sucesso: script no `Update` só com Down, quatro intents, posição no clique esquerdo, e justificativa do item 6.

---

## 9. Resposta do exercício

```csharp
using UnityEngine;

public class PlayerIntentInput : MonoBehaviour
{
    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
            Debug.Log("Intent: ConfirmTurn");

        if (Input.GetMouseButtonDown(0))
        {
            Vector3 screenPos = Input.mousePosition;
            Debug.Log($"Intent: PrimaryClick em tela: x={screenPos.x}, y={screenPos.y}");
        }

        if (Input.GetMouseButtonDown(1))
            Debug.Log("Intent: Cancel");

        if (Input.GetKeyDown(KeyCode.Escape))
            Debug.Log("Intent: OpenPause");
    }
}
```

### Item 6

Este script não precisa estar no Prefab da carta porque ele só captura entrada do jogador (intenção), não a interação com um GameObject específico. O input ouve teclado/mouse do sistema; a carta é o alvo da interação — por isso um GameObject vazio `Input` na Hierarchy basta.

**Pontos-chave da solução:**

- Só variantes Down (sem hold contínuo)
- Intents nomeados nos logs
- `mousePosition` é coordenada de tela
- Input central ≠ script no Prefab da carta
