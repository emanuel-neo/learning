---
module_number: 2
lesson_in_module: 2
lesson_number: 2-2
lesson_name: Scenes, GameObjects e Hierarchy
captured_date: 2026-07-16
course: unity
---

# Lição 2.2 — Scenes, GameObjects e Hierarchy

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Estruturar cenas e hierarquias  
**Pré-requisito:** Lição 2.1 — Interface e navegação

---

## 1. Introdução

Na aula 2.1 você aprendeu a se mover no Editor: painéis, Scene vs Game, Project vs Hierarchy e Play Mode. Agora vamos montar o **mundo do jogo** de verdade — cenas, objetos e a árvore pai/filho.

Nesta aula você vai aprender:

- O que é uma **Scene** (cena) e o que ela contém
- O que é um **GameObject** e por que quase tudo no Unity “é” um
- Como a **Hierarchy** organiza objetos em árvore (pai/filho)
- Posição **local** vs **mundial** (ideia inicial; o Transform aprofunda na 2.3)
- Como criar, renomear, ativar/desativar e agrupar objetos

**Por que importa?** O card game não é um arquivo de código solto: é uma (ou várias) cenas com mesa, âncoras de deck, câmera, luz e cartas. Se a hierarquia for bagunçada, achar e mover coisas vira caos.

**Onde usa no projeto?** Cena da mesa, cena de menu, grupos `Table`, `PlayerHand`, `DeckAnchor` — a estrutura visual e lógica começa aqui.

---

## 2. Teoria

### 2.1 Scene — o “documento” do mundo

Uma **Scene** é um arquivo (`.unity`) que guarda o estado de um pedaço do jogo naquele momento de edição:

- Quais GameObjects existem
- Como estão organizados (pai/filho)
- Posições, ativações, referências entre objetos da cena

Analogia: a Scene é um **documento** (como um `.html` ou um layout). O Project guarda as peças; a Scene diz *quais peças estão montadas agora e onde*.

No card game, é comum ter, por exemplo:

- `MainMenu.unity`
- `CardTable.unity`
- talvez `Bootstrap.unity` depois (ainda não precisa)

Só a cena **aberta** (ou carregada) “existe” no jogo naquele instante. Objetos de outra cena não aparecem na Hierarchy até você abrir/carregar essa cena.

### 2.2 GameObject — o recipiente universal

Um **GameObject** é o “nó” básico do Unity: um objeto nomeado na cena que **pode** ter componentes anexados.

No começo, pense assim:

- GameObject = **caixa com nome**
- Componentes (Transform, Mesh, scripts…) = o que a caixa **faz** e **mostra**

Todo GameObject tem pelo menos um **Transform** (posição, rotação, escala e relação pai/filho). Sem Transform não há lugar no espaço 3D.

Exemplos mentais no card game:

| GameObject | Ideia |
|------------|--------|
| `Table` | Mesa 3D |
| `DeckAnchor` | Ponto vazio onde o deck “nasce” |
| `Main Camera` | Olho do jogador |
| `Directional Light` | Sol / luz principal |

Um GameObject **não precisa** ter mesh. Muitos são só “marcadores” vazios para organizar a hierarquia — isso é normal e saudável.

### 2.3 Hierarchy — a árvore da cena

A **Hierarchy** lista os GameObjects da **cena atual**, em árvore:

```
CardTable (Scene)
├── Main Camera
├── Directional Light
├── Environment
│   └── Table
└── Gameplay
    ├── DeckAnchor
    └── HandAnchor
```

- Indentação = filho de alguém
- Arrastar um objeto para cima de outro = tornar **filho**

**Pai/filho** significa: quando o pai se move/roda/escala, os filhos acompanham *relativamente*.

Exemplo: se `HandAnchor` é filho de `CameraRig`, e você move o rig, a mão “vai junto”. Se a carta for filha da mesa, ela se move com a mesa.

### 2.4 Posição local vs mundial (intuição)

- **Mundial (world):** onde o objeto está no mundo da cena
- **Local:** onde o objeto está **em relação ao pai**

Se o pai está em `(0, 2, 0)` e o filho tem posição local `(0, 0, 1)`, o filho fica “um passo à frente do pai”, não necessariamente em `(0, 0, 1)` no mundo.

Na aula 2.3 você vai ver isso no Transform com mais rigor. Por agora: **filho herda o movimento do pai**.

### 2.5 Criar, nomear, ativar

Operações básicas na Hierarchy:

| Ação | Como (típico) |
|------|----------------|
| Criar vazio | Create Empty (`Ctrl+Shift+N` em muitos layouts) |
| Criar 3D | Create → 3D Object → Cube / Plane / etc. |
| Renomear | Clique lento no nome, ou F2 |
| Ativar/desativar | Checkbox no topo do Inspector |
| Duplicar | `Ctrl+D` |
| Apagar | Delete |

Objeto **desativado** some da renderização e (em geral) para de “viver” no jogo — útil para esconder UI, fases, ou placeholders.

### 2.6 Empty parents — organização

Padrão muito usado: GameObjects **vazios** só para agrupar:

```
Gameplay          ← empty
├── DeckAnchor    ← empty (só Transform)
├── DiscardAnchor
└── BoardSlots
    ├── Slot_0
    ├── Slot_1
    └── ...
```

Benefício: mover o grupo `Gameplay` move tudo de uma vez; a Hierarchy fica legível; depois Prefabs e scripts encontram âncoras pelo nome/caminho.

### 2.7 Scene vs Hierarchy (fechando o elo da 2.1)

Na 2.1: Project = disco; Hierarchy = objetos na cena.

Agora:

- **Scene** = o arquivo/container
- **Hierarchy** = a visão em árvore **dessa** Scene aberta
- **GameObject** = cada nó da árvore

Salvar a Scene (`Ctrl+S`) persiste a Hierarchy atual no arquivo `.unity`.

---

## 3. Exemplos simples

### Exemplo A — Cena mínima de mesa

1. File → New Scene (ou use a cena SampleScene)
2. Hierarchy → Create Empty → renomeie para `Environment`
3. Crie um Plane (Create → 3D Object → Plane) e arraste para dentro de `Environment`; renomeie para `Table`
4. Create Empty → `Gameplay`
5. Dentro de `Gameplay`, dois empties: `DeckAnchor` e `HandAnchor`
6. Salve a cena como `Assets/Scenes/CardTable.unity`

Você montou esqueleto de cena sem código.

### Exemplo B — Filho acompanha o pai

1. Crie um Cube `Parent`
2. Crie um Sphere e arraste para cima de `Parent` (fica indentada)
3. Com Move (W), mova só o `Parent`
4. A Sphere se move junto — ela não precisa ser movida “à mão”

Isso é a hierarquia trabalhando.

### Exemplo C — Empty como âncora

1. Empty `DeckAnchor` em `(0, 1, 0)`
2. Depois (em aulas futuras) você instancia cartas **nessa posição**
3. Hoje: só garante que o ponto existe e está nomeado

No card game, âncoras vazias evitam “adivinhar” posições no código.

### Exemplo D — Ativar/desativar

1. Selecione `Table`
2. Desmarque o checkbox no topo do Inspector
3. A mesa some na Scene/Game
4. Remarque — volta

Útil para testar layouts sem apagar objetos.

---

## 4. Casos extremos

- **Duas cenas abertas (multi-scene editing):** a Hierarchy pode mostrar mais de uma raiz de cena. Objetos de cenas diferentes não são a mesma árvore — cuidado ao arrastar.
- **Filho com escala estranha:** pai com escala não-uniforme distorce filhos. Prefira escala `(1,1,1)` em pais organizacionais.
- **Objeto “sumiu” mas está na Hierarchy:** desativado, escala zero, longe da câmera, ou atrás de outro objeto.
- **Cena não salva:** asterisco no nome da cena / prompt ao sair. Sem Save, a Hierarchy volta ao último save.
- **DontDestroyOnLoad (futuro):** objetos que sobrevivem à troca de cena — ainda não é o foco; saiba que “tudo some ao trocar de cena” é o comportamento padrão.

---

## 5. Erros comuns

1. **Jogar tudo na raiz da Hierarchy** — vira lista infinita. Use empties `Environment` / `Gameplay` / `UI`.
2. **Nomes genéricos** (`GameObject`, `Cube (1)`) — depois `Find` e debugging viram inferno. Nomeie de propósito.
3. **Fazer mesh ser pai de tudo** — melhor empty pai + mesh filho, ou grupo claro.
4. **Confundir Scene com Prefab** — Prefab (aula 2.6) é template reutilizável; Scene é o arranjo concreto.
5. **Mover filho esperando coordenadas “absolutas”** — no Inspector você edita local; o mundo depende do pai.
6. **Não salvar a Scene** depois de organizar — perde o trabalho de hierarquia.

---

## 6. Boas práticas

- Uma pasta `Assets/Scenes` e nomes claros (`CardTable`, `MainMenu`)
- Agrupe com empties; deixe a raiz limpa
- Use âncoras vazias para pontos importantes (deck, mão, slots)
- Nomes em inglês ou português — **consistentes** (o plano do repo prefere nomes de artefato em inglês; no Editor, escolha um padrão e mantenha)
- Salve a Scene com frequência (`Ctrl+S`)
- Hierarquia legível > hierarquia “esperta demais” no começo

---

## 7. Resumo da aula

- **Scene** = documento do mundo (arquivo `.unity`)
- **GameObject** = nó nomeado; sempre tem Transform
- **Hierarchy** = árvore pai/filho da cena aberta
- Filhos acompanham o movimento do pai (posição local vs mundial)
- Empties organizam e servem de âncoras
- Ativar/desativar e nomear bem são hábitos diários

---

## 8. Exercício

Monte a estrutura base da mesa (sem scripts):

1. Crie (ou limpe) uma Scene e salve como `Assets/Scenes/CardTable.unity`.
2. Na Hierarchy, organize exatamente esta árvore (nomes iguais):

```
Environment
└── Table          (Plane ou Cube achatado)
Gameplay
├── DeckAnchor     (Empty)
├── DiscardAnchor  (Empty)
└── HandAnchor     (Empty)
UI                 (Empty, pode ficar vazio)
```

3. Posicione `DeckAnchor`, `DiscardAnchor` e `HandAnchor` em lugares **visivelmente diferentes** na mesa (use Move + **F**).
4. Mova o empty `Gameplay` inteiro alguns unidades no eixo X. Confirme que os três âncoras se movem juntos.
5. Desative `Table` pelo checkbox, confirme que some, e reative.
6. Responda por escrito (pode ser no chat), em poucas linhas:
   - O que é uma Scene, na prática?
   - Por que `DeckAnchor` pode ser um GameObject vazio?
   - O que aconteceu com os âncoras quando você moveu `Gameplay`, e por quê?

Critério de sucesso: a Hierarchy bate com a árvore acima, a Scene está salva, e você explica Scene / empty / pai-filho com as suas palavras.

---

## 9. Resposta do exercício

### O que é uma Scene, na prática?

É o **ambiente/mundo** onde os objetos vivem em hierarquia pai/filho — a âncora raiz do que está montado. Na prática, também é o **arquivo/documento** (`.unity`) que *guarda* esse arranjo. A Hierarchy é a visão em árvore **dessa** Scene aberta; a Scene é o container salvo no Project.

### Por que `DeckAnchor` pode ser um GameObject vazio?

Porque ele serve como **ponto de referência** para outros objetos (onde o deck “nasce” ou cartas são instanciadas). Não precisa de mesh — só o Transform com nome e posição claros.

### O que aconteceu com os âncoras ao mover `Gameplay`, e por quê?

Eles **se movem juntos**, porque são **filhos** do pai `Gameplay`. Quando o pai se move, os filhos acompanham relativamente (posição local em relação ao pai).

**Pontos-chave da solução:**

- Scene = documento do mundo (arquivo + arranjo)
- Empty = âncora / ponto de referência
- Filhos acompanham o movimento do pai
