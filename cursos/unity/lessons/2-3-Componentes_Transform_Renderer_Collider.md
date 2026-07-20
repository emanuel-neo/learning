---
module_number: 2
lesson_in_module: 3
lesson_number: 2-3
lesson_name: Componentes (Transform, Renderer, Collider)
captured_date: 2026-07-20
course: unity
---

# Lição 2.3 — Components (Transform, Renderer, Collider)

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Usar componentes essenciais  
**Pré-requisito:** Lição 2.2 — Scenes, GameObjects e Hierarchy

---

## 1. Introdução

Na aula 2.2 você montou a cena: GameObjects, Hierarchy e âncoras vazias. Nesta aula abrimos a “caixa” — o que cada objeto **faz** e **mostra** depende dos **componentes**.

Nesta aula você vai aprender:

- O que é um **componente** e como ele se relaciona com o GameObject
- **Transform** — posição, rotação, escala e local vs mundial (com mais rigor)
- **Renderer** — o que torna o objeto visível
- **Collider** — o volume que a engine usa para “tocar” / detectar o objeto

**Por que importa?** No Unity, quase nada é “só código”: comportamento e aparência vêm de componentes no Inspector. Sem Transform, Renderer e Collider bem entendidos, cartas, mesa e clique no card game não fecham.

**Onde usa no projeto?** Posicionar cartas nas âncoras (`DeckAnchor`, `HandAnchor`), fazer a mesa e as cartas aparecerem na tela, e depois (nas aulas de física/input) detectar clique na carta pelo Collider.

---

## 2. Teoria

### 2.1 Componente = capacidade anexada

Na 2.2: GameObject = caixa com nome.

Agora: **componente** = peça que você **anexa** à caixa. Cada peça dá uma capacidade:

| Componente | Capacidade |
|------------|------------|
| Transform | Existir no espaço 3D e na Hierarchy |
| Mesh Filter + Mesh Renderer | Ter forma e ser desenhado |
| Collider | Ter volume “tocável” |
| Script (MonoBehaviour) | Lógica custom (aula 2.4) |

Você **não** cria “uma carta” do zero no código puro: cria um GameObject e empilha os componentes certos.

No Inspector, cada bloco cinza é um componente. O botão **Add Component** adiciona outro.

Regra mental: **GameObject organiza; componentes fazem**.

### 2.2 Transform — sempre presente

Todo GameObject tem **exatamente um** Transform. Não dá para remover.

Ele controla:

1. **Position** — onde está  
2. **Rotation** — para onde aponta  
3. **Scale** — tamanho  
4. **Parent** — de quem é filho (o que você já viu na Hierarchy)

No Inspector, Position/Rotation/Scale são, por padrão, **locais** (em relação ao pai).

**Local vs mundial (agora com rigor):**

- Pai `Gameplay` em world `(2, 0, 0)`
- Filho `DeckAnchor` com Position local `(0, 1, 0)`
- Posição mundial do `DeckAnchor` ≈ `(2, 1, 0)` (pai + offset local)

Por isso, na 2.2, ao mover `Gameplay`, os âncoras “andaram junto”: o Transform local deles não mudou; o mundo deles mudou porque o pai mudou.

**Gizmos na Scene:**

- **W** Move → Position  
- **E** Rotate → Rotation  
- **R** Scale → Scale  

O toggle **Global / Local** na toolbar muda se as setas seguem o mundo ou o eixo do objeto.

**Unidades:** 1 unidade Unity ≈ 1 metro por convenção. Em card game 3D, você ajusta escala visual; o importante é ser consistente.

### 2.3 Renderer — o que a câmera “vê”

**Renderer** é a família de componentes que **desenham** o objeto.

Para um Cube/Plane/Sphere criados pelo menu:

- **Mesh Filter** — guarda a malha (a forma)  
- **Mesh Renderer** — diz *como* desenhar (materiais, sombras, etc.)

Sem Mesh Renderer (ou equivalente), o objeto pode existir na Hierarchy e ter Transform, mas **não aparece** na Game View.

Pontos úteis no Mesh Renderer (por enquanto):

- **Materials** — lista de materiais (cor/textura; aprofundamos no Tópico 4)
- **Shadows** — se projeta/recebe sombra
- Checkbox do componente / do GameObject — desligar some visualmente

Câmera e luz também “renderizam” de outro jeito (Camera, Light) — hoje o foco é o Renderer do objeto 3D na mesa/carta.

Empty (`DeckAnchor`) **não tem** Mesh Renderer: por isso é invisível e ainda assim útil como âncora.

### 2.4 Collider — volume de interação

**Collider** define um volume (geralmente invisível) usado para:

- Colisão física (com Rigidbody — Tópico 5)
- Detecção de “o mouse clicou *nesta* carta?” (raycast — depois)
- Triggers (“entrou na zona”)

Tipos comuns em 3D:

| Tipo | Ideia | Bom para |
|------|--------|----------|
| Box Collider | Caixa | Cartas, mesa, slots |
| Sphere Collider | Esfera | Itens redondos, aproximações |
| Capsule Collider | Cápsula | Personagens (menos no card game) |
| Mesh Collider | Segue a malha | Formas irregulares (mais caro) |

**Collider ≠ mesh visual.** A carta pode *parecer* fina e ter um Box Collider um pouco maior para facilitar o clique — isso é comum e desejável.

**Is Trigger:** se marcado, o volume detecta entrada/saída sem “empurrar” fisicamente. Para clique em carta, muitas vezes você só precisa do Collider + raycast; física completa vem depois.

Objetos 3D primitivos já vêm com Collider. Empties **não**.

### 2.5 Como os três trabalham juntos

Pense numa carta na mesa:

```
Card (GameObject)
├── Transform     → onde está, rotação “deitada”, escala
├── Mesh Filter   → formato da carta
├── Mesh Renderer → material/textura visível
└── Box Collider  → área clicável
```

- Sem Transform → impossível (Unity exige)
- Sem Renderer → existe, mas invisível
- Sem Collider → aparece, mas clique/física não “acham” o volume

Para o MVP do card game: Transform posiciona nas âncoras; Renderer mostra; Collider prepara a interação.

### 2.6 Add Component e cópia

- **Add Component** no Inspector → busca “Box Collider”, “Mesh Renderer”, etc.
- Menu do componente (⋮) → Remove, Copy, Paste Component
- Duplicar GameObject (`Ctrl+D`) copia **todos** os componentes e valores

Ainda não vamos escrever scripts; só entender o Inspector como “painel de peças”.

---

## 3. Exemplos simples

### Exemplo A — Ler o Transform de um âncora

1. Abra `CardTable` (ou a cena da 2.2)
2. Selecione `DeckAnchor`
3. No Inspector, veja só Transform (Position, Rotation, Scale)
4. Mude Position Y para `0.1` e pressione **F** na Scene

Você reposicionou a âncora só editando o componente Transform.

### Exemplo B — O que o Renderer controla

1. Selecione `Table` (Plane/Cube)
2. Localize **Mesh Renderer**
3. Desmarque o checkbox do Mesh Renderer (não o do GameObject inteiro)
4. A mesa some visualmente; o GameObject continua na Hierarchy
5. Remarque — volta

Diferença: desativar o **GameObject** desliga tudo; desativar só o **Renderer** esconde a aparência.

### Exemplo C — Collider maior que o visual

1. Crie um Cube, renomeie para `CardProxy`, escala `(0.7, 0.02, 1)` (carta fina)
2. No **Box Collider**, aumente um pouco **Size** (ex.: Y um pouco maior que a malha)
3. Na Scene, o gizmo verde do Collider fica maior que a malha fina

Clique futuro fica mais tolerante — UX melhor em card games.

### Exemplo D — Filho + Transform local

1. Deixe `CardProxy` filho de `HandAnchor`
2. Zere a Position local de `CardProxy` para `(0, 0, 0)`
3. Mova só o `HandAnchor`

A carta “cola” na âncora: Transform local zero = “no mesmo ponto do pai”.

---

## 4. Casos extremos

- **Escala do pai ≠ (1,1,1):** distorce filhos e Colliders. Prefira escala 1,1,1 em empties organizacionais; escale o mesh filho.
- **Rotation em Euler:** no Inspector são ângulos; por baixo há quaternions. Ângulos extremos (tipo 90/180 empilhados) podem confundir — ajuste com o gizmo **E** quando travar.
- **Mesh Collider em tudo:** preciso, mas pesado. Para cartas, Box costuma bastar.
- **Renderer sem material:** objeto rosa/magenta (shader/material faltando) — existe, mas o material está quebrado.
- **Vários Colliders no mesmo objeto:** permitido (compostos). No começo, um Box por carta é suficiente.
- **Transform “travado”:** cadeado no Inspector (se ativo) impede edição acidental.

### Notas de reforço (conceitos citados na aula)

- **Rotation em Euler:** os três ângulos X, Y e Z (em graus) que você edita no Inspector — forma humana de ler rotação.
- **Quaternions:** forma interna do Unity para guardar rotação (4 números). Quase não se edita no começo; evita travamentos de ângulos empilhados.
- **Gizmo:** desenho de ajuda na Scene View (setas, caixa verde do Collider, ícones) — não aparece no jogo final; serve para ver e arrastar o que o componente controla.

---

## 5. Erros comuns

1. **Achar que Position no Inspector é sempre mundial** — com pai, é local.
2. **Mover a malha na mão em vez de usar âncora** — no card game, posicione via `HandAnchor` / `DeckAnchor`.
3. **Remover Collider “porque não uso física ainda”** — você vai precisar para clique; deixe o Box.
4. **Escalar o empty pai para “diminuir a carta”** — escala o Collider e os filhos juntos; melhor escalar o filho com mesh.
5. **Confundir desativar GameObject com desativar Renderer** — um para de “existir” no fluxo; o outro só some visualmente.
6. **Ignorar o gizmo do Collider** — se o volume estiver longe da malha, o clique “erra” a carta.

---

## 6. Boas práticas

- Empties de organização: Transform com escala `(1,1,1)` e rotação limpa
- Cartas/proxies: Transform + Renderer + Box Collider desde cedo
- Collider um pouco generoso para clique, mesh fiel ao visual
- Nomeie objetos pelo papel (`CardProxy`, `Table`), não pelo shape (`Cube (3)`)
- Ajuste Position local dos filhos em relação às âncoras, não “números mágicos” soltos no mundo
- Use **F** para enquadrar e conferir gizmo de Collider na Scene

---

## 7. Resumo da aula

- **Componente** = capacidade anexada ao GameObject
- **Transform** (obrigatório) = posição, rotação, escala, pai; Inspector mostra **local**
- **Renderer** (ex.: Mesh Renderer) = torna o objeto visível
- **Collider** = volume para física/clique; independente da malha visual
- Carta típica = Transform + mesh/renderer + Box Collider
- Âncoras vazias = só Transform; objetos visíveis = Transform + Renderer (+ Collider)

---

## 8. Exercício

Na cena `CardTable` (ou equivalente da 2.2):

1. Crie um Cube chamado `CardProxy` e deixe-o **filho** de `HandAnchor`.
2. Ajuste o Transform de `CardProxy`:
   - Position local `(0, 0.05, 0)`
   - Scale algo no formato de carta (ex.: `(0.7, 0.02, 1)` — pode variar, desde que fique “fina”)
3. Confirme no Inspector: Mesh Filter, Mesh Renderer e Box Collider presentes.
4. Ajuste o **Box Collider** para ficar um pouco maior que a malha no eixo Y (mais fácil de “acertar”).
5. Mova só o `HandAnchor` e confirme que `CardProxy` acompanha.
6. Desative **apenas** o Mesh Renderer de `CardProxy` (não o GameObject). Observe o que some e o que permanece na Scene (gizmos).
7. Responda por escrito, em poucas linhas:
   - Qual a diferença entre desativar o Mesh Renderer e desativar o GameObject?
   - Por que Position `(0, 0.05, 0)` no `CardProxy` não significa “quase a origem do mundo”?
   - Para que serve o Collider numa carta, mesmo antes de programar física?

Critério de sucesso: `CardProxy` filho de `HandAnchor`, componentes certos no Inspector, e as três respostas coerentes com a aula.

---

## 9. Resposta do exercício

### Qual a diferença entre desativar o Mesh Renderer e desativar o GameObject?

- **Mesh Renderer off:** a malha some (objeto fica invisível), mas o GameObject continua ativo — Transform, Collider e demais componentes seguem “vivos”.
- **GameObject off:** o objeto inteiro para de participar do jogo — some visualmente e o comportamento associado deixa de rodar.

### Por que Position `(0, 0.05, 0)` no `CardProxy` não significa “quase a origem do mundo”?

Porque, com pai (`HandAnchor`), a Position no Inspector é **local** — relativa ao pai, não à origem mundial. O ponto no mundo depende de onde está o `HandAnchor`.

### Para que serve o Collider numa carta, mesmo antes de programar física?

Define o **volume clicável/detectável** da carta (ex.: raycast do mouse). Física de empurrar/colidir vem depois; o Collider já marca *onde* a carta “existe” para interação.

**Pontos-chave da solução:**

- Renderer controla visibilidade; GameObject controla existência/ativação
- Position no Inspector com pai = coordenadas locais
- Collider = volume de interação, não só “física de empurrar”
