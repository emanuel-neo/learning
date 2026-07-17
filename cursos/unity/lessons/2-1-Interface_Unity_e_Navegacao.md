---
module_number: 2
lesson_in_module: 1
lesson_number: 2-1
lesson_name: Interface Unity e navegação
captured_date: 2026-07-16
course: unity
---

# Lição 2.1 — Interface Unity e navegação

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Conhecer o editor e layout  
**Pré-requisito:** Lição 1.8 — Async/Await em C#

---

## 1. Introdução

Você fechou o Tópico 1 com C#: sintaxe, OOP, collections, exceções e `async`/`await` — a base para falar com o backend sem travar o jogo. Agora mudamos de terreno: **sair do código puro e entrar no editor Unity**, onde o card game 3D vai ser montado.

Nesta aula você vai aprender:

- O que é o **Unity Editor** e para que serve cada painel principal
- Como **navegar** na Scene View (orbitar, pan, zoom)
- A diferença entre **Scene View** e **Game View**
- Como o **layout** do editor se organiza e como personalizá-lo
- O fluxo mental: Project → Hierarchy → Inspector → Scene

**Por que importa?** Sem dominar a interface, tudo fica lento: achar assets, posicionar a câmera, inspecionar um GameObject, ler erros. O editor é o “IDE visual” do jogo — tão importante quanto o Visual Studio Code para o código.

**Onde usa no projeto?** Em todas as aulas seguintes: cenas de mesa, cartas 3D, UI, prefabs, debugging. Antes de scripts e componentes, você precisa se mover com confiança no editor.

---

## 2. Teoria

### 2.1 O que é o Unity Editor

O Unity Editor é o aplicativo onde você:

- Monta **cenas** (a mesa do card game, menus, etc.)
- Organiza **assets** (modelos, texturas, scripts, áudio)
- Configura **objetos** e seus **componentes**
- Pressiona Play para **testar** o jogo

Pense assim: C# descreve *comportamento*; o Editor descreve *o que existe no mundo* e *como está configurado*. Os dois se encontram nos scripts anexados aos objetos.

### 2.2 Os cinco painéis essenciais

Na instalação padrão (layout *Default*), você costuma ver:

| Painel | Função |
|--------|--------|
| **Hierarchy** | Lista os objetos **da cena atual** (árvore pai/filho) |
| **Scene View** | Visão 3D para **editar** a cena (câmera do editor, não a do jogo) |
| **Game View** | O que a **câmera do jogo** enxerga — o que o jogador verá |
| **Inspector** | Detalhes do objeto **selecionado** (Transform, componentes, propriedades) |
| **Project** | Todos os **arquivos** do projeto (Assets, pastas, scripts) |

Há ainda o **Console**: mensagens, avisos e erros (`Debug.Log`, exceções em runtime).

Fluxo típico de trabalho:

1. No **Project**, você acha ou cria um asset  
2. Na **Hierarchy**, você vê (ou cria) o GameObject na cena  
3. No **Inspector**, você ajusta propriedades  
4. Na **Scene View**, você posiciona visualmente  
5. No **Game View** + Play, você valida o resultado  

### 2.3 Scene View vs Game View

Essa distinção confunde no começo:

- **Scene View** = oficina. Você orbita, corta paredes, vê gizmos, edita com liberdade. A “câmera” aqui é só do editor.
- **Game View** = produto. Mostra o que a **Main Camera** (ou câmeras ativas) renderiza. Layout de tela, aspect ratio, e o que o jogador experimenta.

No card game: na Scene você posiciona a mesa e as cartas; na Game View você confere se a perspectiva PSX e o enquadramento estão bons.

### 2.4 Hierarchy e Project — não são a mesma coisa

- **Project** = disco / pasta `Assets`. Tudo que o projeto *tem*.
- **Hierarchy** = o que está *instanciado nesta cena agora*.

Analogia: Project é o armário de peças; Hierarchy é a mesa montada. Um prefab de carta no Project só aparece no jogo quando existe (ou é criado em runtime) um objeto correspondente na Hierarchy/cena.

### 2.5 Inspector — o painel “seleção atual”

Selecione um objeto na Hierarchy (ou um asset no Project):

- Objeto na cena → Transform, Mesh Renderer, Collider, scripts, etc.
- Asset no Project → import settings (modelo, textura), metadados do script

Regra prática: **selecionou → Inspector muda**. Se “sumiu” uma propriedade, confira se o objeto certo está selecionado.

### 2.6 Navegação na Scene View

Controles clássicos (mouse + teclado; podem variar um pouco com o layout, mas a ideia é esta):

| Ação | Controles comuns |
|------|------------------|
| **Orbitar** (girar em torno do ponto) | Alt + botão esquerdo (ou botão do meio, conforme config) |
| **Pan** (deslizar a vista) | Alt + botão do meio / botão do meio |
| **Zoom** | Scroll do mouse |
| **Focar no selecionado** | Tecla **F** (Frame Selected) |
| **Mover / Rotacionar / Escalar** o objeto | Ferramentas **W / E / R** (Move / Rotate / Scale) |

Dica de ouro: selecione o objeto e pressione **F**. A câmera do editor “abraça” o objeto — evita ficar perdido no espaço 3D vazio.

Também existe o **Hand tool** (Q) para navegar sem transformar objetos, e o gizmo de eixos no canto da Scene View para alinhar a vista (topo, frente, perspectiva).

### 2.7 Layout e organização do editor

Você pode:

- Arrastar abas para reorganizar painéis
- Separar Game View e Scene View lado a lado (muito útil)
- Salvar layouts (menu Layout) — por exemplo um layout “Card Game” com Console sempre visível

Para networking e debugging depois, ter **Console** sempre à vista evita perder erros de conexão.

### 2.8 Play Mode — aviso importante

O botão **Play** roda o jogo *dentro do editor*. Enquanto estiver em Play:

- Mudanças na Hierarchy/Inspector **podem ser perdidas** ao sair do Play Mode
- Use Play para testar; configure valores “de verdade” com o Play **desligado**

Isso é um dos primeiros hábitos que separam quem perde trabalho de quem não perde.

---

## 3. Exemplos simples

### Exemplo A — Tour mental de um projeto novo

1. Abra o Unity Hub → New project (3D Core ou URP, conforme seu setup)  
2. Observe: Hierarchy tem pelo menos **Main Camera** e **Directional Light**  
3. Clique em Main Camera → Inspector mostra Position, Rotation, Camera component  
4. Clique na pasta `Assets` no Project → quase vazia no começo  
5. Abra a aba Console — deve estar limpa  

Nada de código ainda: só mapear *onde* cada informação vive.

### Exemplo B — Não se perder no espaço 3D

1. Hierarchy → Create → 3D Object → Cube  
2. Com o Cube selecionado, pressione **F**  
3. Use orbit/pan/zoom até ver o cubo claramente  
4. Pressione **W** e arraste o eixo Y (verde) para cima  
5. Olhe o Inspector: o campo **Position** do Transform muda  

Você acabou de ligar: manipulação visual ↔ dados no Inspector.

### Exemplo C — Scene vs Game

1. Com o Cube na cena, olhe a **Scene View** (você vê o cubo de qualquer ângulo do editor)  
2. Clique em **Game** — o cubo só aparece se estiver no frustum da Main Camera  
3. Selecione Main Camera, mova na Scene View, e veja a Game View mudar  

Isso prepara o olhar para enquadramento da mesa do card game.

### Exemplo D — Project vs Hierarchy

1. No Project, clique com o botão direito em Assets → Create → Folder → `Models`  
2. A pasta existe no Project, mas **não** aparece na Hierarchy  
3. Só quando você arrasta um modelo para a Scene/Hierarchy ele “entra no mundo”  

---

## 4. Casos extremos

- **Scene View preta/cinza sem objetos visíveis:** câmera do editor longe demais, ou objetos na layer errada / muito pequenos. Use Hierarchy → selecione → **F**.
- **Game View azul/vazia mas Scene tem objetos:** Main Camera apontando para outro lugar, objeto atrás da câmera, ou objeto desativado (*checkbox* no topo do Inspector).
- **Inspector “vazio” ou genérico:** nada selecionado, ou seleção múltipla estranha. Clique de novo no objeto.
- **Dois monitores / layout quebrado:** aba “sumiu”. Window → General → Scene / Hierarchy / etc. para reabrir; depois Window → Layouts → Reset ou Default.
- **Play Mode ativo sem perceber:** barra superior fica diferente (muitas versões tingem a UI). Se editar Transform “definitivo” em Play, a mudança some ao parar.

---

## 5. Erros comuns

1. **Editar valores importantes em Play Mode** e achar que “salvou” — não salvou.  
2. **Confundir Scene View com a câmera do jogo** — orbitar o editor não move a Main Camera.  
3. **Procurar um script na Hierarchy** — scripts ficam no Project; na Hierarchy ficam os objetos que *usam* o script.  
4. **Achar que pasta no Project = objeto na cena** — são camadas diferentes.  
5. **Zoom infinito sem F** — perder o objeto no “vazio” e ficar frustrado. Frame Selected resolve a maioria dos casos.  
6. **Ignorar o Console** — erros silenciosos para quem não olha; depois parece que “o Unity bugou”.

---

## 6. Boas práticas

- Deixe **Scene + Game + Console** acessíveis no layout diário  
- Use **F** sempre que selecionar algo importante  
- Configure a cena com Play **off**; use Play só para validar  
- Nomeie objetos na Hierarchy com clareza (`Table`, `DeckAnchor`, `MainCamera`) — aulas seguintes agradecem  
- Não tenha medo de Window → Layouts → Reset se a UI “desandar”  
- Habitue-se ao trio: **selecionar → inspecionar → enquadrar (F)**

---

## 7. Resumo da aula

- O Editor se organiza em Hierarchy, Scene, Game, Inspector, Project (+ Console)  
- Project = assets no disco; Hierarchy = objetos na cena atual  
- Scene View edita; Game View mostra o que o jogador vê  
- Navegação: orbit/pan/zoom + **F** para focar  
- Play Mode testa, mas mudanças ali em geral **não persistem**  
- Dominar o layout acelera tudo o que vem no Tópico 2 (GameObjects, componentes, scripts)

---

## 8. Exercício

Sem escrever código de jogo — só exploração do editor:

1. Abra (ou crie) um projeto Unity 3D.  
2. Na Hierarchy, crie um **Cube** e uma **Sphere**.  
3. Posicione-os em lugares diferentes (ferramenta Move / W) e use **F** em cada um.  
4. Ajuste a **Main Camera** até que **os dois** objetos apareçam na **Game View** ao mesmo tempo.  
5. No Project, crie a pasta `Assets/Art` (ou `Assets/_Art`).  
6. Responda por escrito (pode ser no chat), em poucas linhas:  
   - Qual a diferença, na prática, entre o que você viu na Scene View e na Game View?  
   - O que acontece com a Position do Cube no Inspector quando você move o cubo na Scene?  
   - Por que a pasta `Art` não aparece na Hierarchy?

Critério de sucesso: você consegue explicar Project vs Hierarchy e Scene vs Game com as suas palavras, e enquadrar a cena na Game View sem “perder” os objetos.

---

## 9. Resposta do exercício

### Scene View vs Game View

- **Scene View:** oficina — você edita, orbita, move e modifica objetos com a câmera do editor.
- **Game View:** produto — você só vê o que a **Main Camera** enxerga na posição/rotação dela (o que o jogador verá).

### Position do Cube no Inspector

Ao mover o cubo na Scene View, os parâmetros de **Position** (X, Y, Z) no Inspector mudam em tempo real. Manipulação visual e dados do Transform são a mesma informação.

### Por que a pasta `Art` não aparece na Hierarchy

A **Hierarchy** só lista **objetos da cena**. A pasta `Art` é um **recurso no Project** (disco/`Assets`). Pastas e assets só “entram no mundo” quando algo é instanciado na cena.

**Pontos-chave da solução:**

- Scene = editar; Game = visão da Main Camera
- Mover na Scene atualiza Position no Inspector
- Project = assets; Hierarchy = objetos na cena
