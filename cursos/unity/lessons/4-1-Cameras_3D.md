---
module_number: 4
lesson_in_module: 1
lesson_number: 4-1
lesson_name: Câmeras 3D
captured_date: 2026-08-08
course: unity
---

# Lição 4.1 — Câmeras 3D

**Tópico 4:** Renderização 3D e Estilo PSX  
**Objetivo:** Posicionar câmeras para perspectiva PSX  
**Pré-requisito:** Tópico 3 completo (Networking e WebSocket) — Lição 3.8

---

## 1. Introdução

Na 3.8 você fechou o Tópico 3: o tráfego WebSocket ficou visível com `MessageTrace`. A mesa **sincroniza**; falta a mesa **aparecer** com cara de card game. Começamos o Tópico 4 pela câmera — o olho que define se a mesa parece um tabuleiro PSX ou um cubo flutuando no vazio.

Imagine a cena `CardTable` que você já montou: âncoras, proxies de carta, Hierarchy limpa. Você aperta Play.

Na **Game View** aparece… metade da mesa, cartas cortadas, ou o chão infinito sem enquadrar nada. Na **Scene View** tudo está “certo”; no jogo, não.

Por quê? Porque orbitar o editor **não** move a câmera do jogador. A Scene View é a sua lanterna de trabalho; a **Main Camera** é o olho do produto. Sem decidir posição, rotação e tipo de projeção, o card game não tem “mesa vista de cima/diagonal” — tem um acidente de enquadramento.

Jogos de cartas clássicos (e muitos títulos com vibe PSX) quase nunca deixam a câmera livre como num FPS. Eles **fixam um olhar**: diagonal sobre a mesa, mão embaixo, campo do oponente no fundo. Esse olhar é design — não um detalhe técnico.

**O que vamos aprender:** o componente Camera em Unity — projeção, campo de visão, clipping e como posicionar uma câmera fixa para uma mesa de cartas com cara de perspectiva retro.

**Por que importa:** profissionais tratam câmera como composição. Errar FOV ou altura muda o clima inteiro do jogo sem você mexer em um único modelo.

**Onde usa:** enquadrar a mesa, preparar o look PSX (aulas seguintes de materiais/shaders vão “vestir” esse olhar), e evitar o clássico “na Scene está bom, no Play está torto”.

---

## 2. Teoria

### 2.1 O que você já sabe

| Peça | Papel |
|------|--------|
| GameObject `Main Camera` | Objeto na Hierarchy (você já viu na 2.1 / 2.2) |
| `Transform` | Position / Rotation / Scale — onde o olho está e para onde aponta |
| Game View | O que a câmera **ativa** renderiza para o jogador |
| Scene View | Vista do editor; independente da câmera do jogo |

A câmera **não** é “a Scene View salva”. É um componente em um GameObject.

### 2.2 Intuição: olho, lente e quadro

Pense em três decisões de um fotógrafo na mesa:

1. **Onde fica** (position) e **para onde olha** (rotation)  
2. **Que lente usa** — ângulo largo ou tele (campo de visão)  
3. **Quão perto / longe** ainda enxerga (planos de corte)

Só depois disso entram textura, luz e shader. Sem o olhar certo, o resto não salva o enquadramento.

### 2.3 Projeção: perspectiva vs ortográfica

| Modo | O que faz | Sensação |
|------|-----------|----------|
| **Perspective** | Objetos longe parecem menores | Profundidade, “mundo 3D”, típico de PSX |
| **Orthographic** | Tamanho não muda com distância | Vista “chata”, boa para UI 2D / alguns board games top-down puros |

Para o estilo **PSX / low-poly atmosférico** do MVP, o padrão é **Perspective**. Ortográfica pode servir em protótipos 2D-like, mas não é o olhar retro 3D que o plano mira.

#### Comparação com exemplos

A diferença central: **o tamanho na tela muda com a distância ou não?**

**Perspectiva — exemplos:**

1. **Mesa de cartas** — duas cartas iguais: uma no `HandAnchor` (perto) e outra no `OpponentHandAnchor` (longe). Em perspectiva, a da mão ocupa mais pixels; a do oponente parece menor. Isso ajuda a ler “perto = eu, longe = adversário”.  
2. **Corredor** — um cubo a 2 m e outro idêntico a 20 m: o de longe é pequenininho na Game View.  
3. **PSX / 3D clássico** — profundidade “barata”: só a lente já vende mundo 3D, sem shader especial.

No Inspector: Projection = **Perspective** → o knop que importa é **Field of View** (ângulo da lente).

**Ortográfica — exemplos:**

1. **Jogo 2D de plataforma** — o personagem no chão e uma nuvem “atrás” no Z: na tela eles não encolhem por estarem mais longe; você controla camadas por sorting, não por perspectiva.  
2. **UI / HUD no mundo** (às vezes) — ícones que precisam manter tamanho fixo independente da profundidade.  
3. **Board game “de cima”, mapa tátil** — vista planta: todas as peças do mesmo tipo com o mesmo tamanho na tela, como um diagrama.

No Inspector: Projection = **Orthographic** → some o FOV; aparece **Size** (metade da altura visível em unidades do mundo).

**O mesmo cenário, dois olhares** — três cubos iguais no eixo Z (perto, meio, longe):

| | Perspectiva | Ortográfica |
|---|-------------|-------------|
| Tamanhos na tela | Grande → médio → pequeno | Os três iguais |
| Sensação | Profundidade, “estou no espaço” | Planta / desenho técnico |
| Controles | FOV + posição/rotação | Size + posição (rotação ainda aponta) |
| MVP card game PSX | **Escolha padrão** | Só se quiser look 2D/top-down proposital |

**Armadilha comum:** modelos 3D low-poly com câmera em **Orthographic** sem querer (template 2D) — a profundidade por tamanho nunca foi ligada; não é culpa do modelo.

### 2.4 Campo de visão (FOV)

Em perspectiva, o **Field of View** (FOV) é o “ângulo da lente”, em graus (eixo vertical na Unity, por padrão).

| FOV | Efeito na mesa |
|-----|----------------|
| Baixo (~30–40) | Zoom “tele”, mesa “achatada”, menos distorção nas bordas |
| Médio (~50–60) | Equilíbrio comum |
| Alto (~70+) | Mais “olho de peixe”, bordas esticadas — às vezes útil no clima PSX, fácil exagerar |

Não existe número mágico único. O que importa: **escolher de propósito** e julgar na Game View com o aspect ratio do alvo (ex.: 16:9).

### 2.5 Planos Near e Far (Clipping)

A câmera só desenha entre **Near** e **Far**:

- **Near** muito alto → cartas perto da lente somem  
- **Far** muito baixo → fundo da mesa some  
- **Far** absurdamente alto → em projetos maiores pode custar precisão; no MVP da mesa, mantenha um far razoável (ex.: cobrir a sala, não “o planeta”)

Para um card game de mesa pequena: near baixo o suficiente para não cortar a mão; far só o necessário para o ambiente.

### 2.6 Clear Flags e fundo (e onde achar no URP)

| Clear Flags (Built-in) | Uso típico |
|------------------------|------------|
| **Skybox** | Céu/ambiente (padrão comum) |
| **Solid Color** | Cor chapada — ótimo para protótipo e looks controlados |
| **Depth only / Don't Clear** | Várias câmeras compostas — fora do foco desta aula |

Nesta lição, uma câmera principal basta.

**Nota URP (Universal Render Pipeline):** no Inspector moderno da Camera, as seções vêm recolhidas (`Projection`, `Rendering`, `Stack`, `Environment`, `Output`). O antigo **Clear Flags** aparece como **Background Type** dentro de **Environment**. Perspective/Orthographic, FOV e Near/Far ficam em **Projection**.

### 2.7 Câmera fixa vs câmera livre (card game)

No gênero card game:

- **Fixa (ou quase fixa)** — enquadra mesa + mão + oponente; o jogador não “anda” pelo mundo  
- **Livre / FPS** — outro gênero; conflita com leitura clara de cartas

Padrão útil na Hierarchy:

```text
CameraRig          ← empty: posição/rotação “do olhar”
└── Main Camera    ← só ajustes finos de lente (FOV, near/far)
```

Mover o `CameraRig` reposiciona o olhar; a Camera fica com os knobs ópticos.

### 2.8 Como apontar a câmera para a mesa

Três jeitos válidos no Editor (sem script obrigatório nesta aula):

1. Selecionar a câmera → ajustar **Position** e **Rotation** no Inspector enquanto olha a **Game View**  
2. Posicionar a Scene View no enquadramento desejado → menu **GameObject → Align With View** (com a câmera selecionada) — a Main Camera “copia” aquele olhar  
3. Criar um empty `TableFocus` no centro da mesa e, visualmente, apontar a câmera para ele

**Inverso (Scene View olhar como a Game View):** com a Main Camera selecionada → **GameObject → Align View to Selected** — a Scene View entra no olho da câmera. Orbitar de novo a Scene **não** altera o Play.

Regra de ouro: **sempre valide na Game View**, não só na Scene.

### 2.9 O olhar “PSX de mesa” (composição, não shader)

Ainda sem shader da 4.5, você já define grande parte da vibe com:

- Câmera **acima e um pouco atrás** do jogador local (mão embaixo do quadro)  
- Inclinação para baixo olhando o centro da mesa  
- Oponente na metade superior da tela  
- FOV escolhido para cartas legíveis  
- Câmera **estável** — sem balançar a cada turno

---

## 3. Exemplos simples

### Exemplo A — Valores de partida para uma mesa

| Propriedade | Valor ilustrativo | Intenção |
|-------------|-------------------|----------|
| Position | `(0, 8, -10)` | Acima e atrás |
| Rotation (Euler) | `(35, 0, 0)` | Olhando para baixo/frente |
| Projection | Perspective | Profundidade PSX |
| Field of View | `50` | Começar sóbrio |
| Near / Far | `0.1` / `50` | Mesa perto, sala coberta |
| Clear Flags / Background Type | Solid Color | Fundo controlado no protótipo |

### Exemplo B — Hierarchy sugerida

```text
CardTable
├── Environment
├── Gameplay
│   ├── HandAnchor
│   ├── BoardAnchor
│   └── OpponentHandAnchor
└── CameraRig
    └── Main Camera
```

`CameraRig` em `(0, 8, -10)` com rotação `(35, 0, 0)`; Main Camera local em `(0,0,0)` com FOV `50`.

### Exemplo C — Lembrete mínimo em código (educacional)

```csharp
// Ilustração: ler onde a câmera está (não é arquitetura final)
using UnityEngine;

public class CameraFramingNote : MonoBehaviour
{
    [SerializeField] private Camera tableCamera;

    private void Start()
    {
        Debug.Log($"FOV={tableCamera.fieldOfView}, pos={tableCamera.transform.position}");
    }
}
```

O trabalho desta aula continua sendo **composição no Editor**.

---

## 4. Casos extremos

- **Aspect ratio diferente** — enquadramento bom em 16:9 pode cortar em 4:3 ou ultrawide; teste a Game View no ratio do alvo.  
- **Duas câmeras com áudio** — só uma deve ter Audio Listener ativo (senão a Unity avisa).  
- **Câmera desativada** — Game View preta/azul sem “erro” óbvio na Hierarchy.  
- **Escala não-1 no pai** — `CameraRig` com scale estranho distorce o mundo visualmente; deixe scale `(1,1,1)`.  
- **Near pequeno demais + Far enorme** — em cenas grandes pode gerar z-fighting; na mesa pequena raramente dói, mas não abuse.

---

## 5. Erros comuns

1. **Achar que mover a Scene View move a câmera do jogo** — Play usa a Main Camera.  
2. **FOV extremo “porque PSX”** — PSX era resolução e affine distortion; FOV 120 sozinho só deixa tudo peixe.  
3. **Câmera no chão ou dentro da mesa** — Near corta geometria; parece bug de modelo.  
4. **Ortográfica sem querer** — mesa “plana” e você culpa o modelo low-poly.  
5. **Ajustar só Position e ignorar Rotation** — você “está no lugar certo” olhando para o céu.  
6. **Colocar lógica de rede/estado na Camera** — câmera enquadra; `MatchState` continua no Systems.  
7. **Procurar “Clear Flags” no topo do Inspector URP** — no URP o equivalente está em **Environment → Background Type**.

---

## 6. Boas práticas

- Trate o enquadramento como **decisão de design**: anote FOV e pose que funcionaram.  
- Use `CameraRig` (empty) + Camera filha para separar pose e lente.  
- Ajuste com **Game View** aberta lado a lado com Scene.  
- Prefira câmera **fixa** no MVP de card game; movimento de câmera é tempero, não base.  
- Nomeie com clareza (`CameraRig`, `Main Camera`).  
- Não comece shader PSX antes do enquadramento estar legível.

---

## 7. Resumo da aula

- Game View = olho da **Camera**, não da Scene View.  
- Para o look 3D/PSX da mesa: **Perspective** + pose diagonal fixa + FOV consciente.  
- Near/Far evitam cortes estranhos; Clear Flags / Background Type define o fundo do protótipo.  
- `CameraRig` separa “onde olho” de “qual lente”.  
- Composição vem **antes** de materiais, luz e shaders (próximas aulas do tópico).

---

## 8. Exercício

Você vai definir o **olhar oficial** da mesa do MVP.

**Situação:** na cena do card game existem (ou você cria com cubes/empties) três referências visuais:

- `BoardAnchor` — centro da mesa  
- `HandAnchor` — lado do jogador local  
- `OpponentHandAnchor` — lado oposto  

**Tarefa:**

1. Crie um empty `CameraRig` com `Main Camera` filha (ou reorganize a Main Camera existente sob o rig).  
2. Posicione o rig para uma vista **diagonal fixa** de card game: mão local na parte **inferior** do quadro, centro do board no meio, oponente na parte **superior**.  
3. Use **Perspective**. Escolha um FOV entre 40 e 60 e justifique em uma frase (legibilidade vs dramaticidade).  
4. Ajuste Near/Far para nada essencial da mesa ser cortado.  
5. Na Game View (ratio 16:9), descreva o enquadramento final: Position e Rotation do `CameraRig`, FOV, Near, Far.  
6. Responda: se alguém orbitar a Scene View e achar o ângulo “mais bonito”, isso muda o que o jogador vê no Play? Por quê?

---

## 9. Resposta do exercício

Valores ilustrativos (podem variar com a escala da mesa). O importante é a **composição** e a justificativa.

### 1–2. Hierarchy e pose

```text
CameraRig
└── Main Camera
```

Com `BoardAnchor` no centro, mão local em Z negativo e oponente em Z positivo, um ponto de partida válido:

| Propriedade | Valor |
|-------------|--------|
| `CameraRig` Position | `(0, 8, -10)` |
| `CameraRig` Rotation (Euler) | `(35, 0, 0)` |
| `Main Camera` local Position | `(0, 0, 0)` |
| Projection | **Perspective** |

Na Game View 16:9: mão na **parte inferior**, board no **meio**, oponente na **parte superior**.

### 3. FOV (exemplo)

**FOV = 50**

Justificativa: equilíbrio entre legibilidade das cartas e um pouco de profundidade, sem distorção forte nas bordas (40 seria mais “tele”; 60 mais dramático).

### 4. Near / Far (exemplo)

| Near | Far |
|------|-----|
| `0.1` | `50` |

Near baixo o suficiente para não cortar a mão; Far só o necessário para cobrir mesa + ambiente próximo.

### 5. Enquadramento final (modelo)

- Position do `CameraRig`: `(0, 8, -10)`  
- Rotation: `(35, 0, 0)`  
- FOV: `50`  
- Near: `0.1` / Far: `50`  
- Clear Flags / Background Type (opcional no protótipo): Solid Color  

(Se usar `Align With View`, os números podem diferir — desde que a composição na Game View cumpra mão embaixo / board no meio / oponente em cima.)

### 6. Scene View vs Play

**Não.** Orbitar a Scene View só muda a vista do **editor**. No Play, o jogador vê o que a **Main Camera** (ativa) renderiza. O enquadramento “oficial” vive no Transform da câmera/`CameraRig`, não no ângulo em que você está olhando a cena enquanto edita.

---

## 10. Q&A da sessão

### Clear Flags no URP

No Camera URP, abra **Environment**. O equivalente a Clear Flags é **Background Type** (Skybox, Solid Color, etc.). Perspective/FOV/Near/Far ficam em **Projection**.

### Scene View igual à Game View

Com a Main Camera selecionada: **GameObject → Align View to Selected** faz a Scene View entrar no olho da câmera. O inverso (**Align With View**) faz a câmera copiar a Scene. São painéis diferentes; alinhar não funde os dois permanentemente.
