# Study Plan: Unity Card Game 3D (estilo PSX) com WebSocket Client

**Created:** 2026-07-02  
**Student Level:** Iniciante (com experiência em Go/Typescript)  
**Final Goal:** Desenvolver um MVP de Card Game multiplayer conectado a backend via WebSocket

---

## Overview

Este plano estrutura o aprendizado de **Unity** para criar um **Card Game 3D multiplayer** conectado a uma API WebSocket. O currículo foi personalizado para alguém que já programa mas é novo em C# e game development. Serão cobertos fundamentos de C#, conceitos essenciais de Unity, networking em tempo real, renderização 3D com estilo retro PSX, e padrões de arquitetura para card games. O objetivo final é ter um MVP funcional pronto para deploy.

---

## Prerequisites

- **Conhecimento de programação:** Go, Typescript ou similar (✅ você tem)
- **Hardware:** Computador capaz de rodar Unity Editor
- **Software:**
  - Unity 2021 LTS ou superior
  - Visual Studio Code ou Visual Studio
  - Git (para versionamento)
- **Conceitos recomendados:**
  - Noções básicas de redes (client-server)
  - Entendimento de JSON
  - Experiência com APIs REST/WebSocket (você tem em backend)

---

## Topic Structure

### Topic 1: Fundamentos de C# para Programadores

**Explanation:** Linguagem de programação para Unity com foco em paradigmas essenciais. Você já conhece Go/Typescript, então aprenderemos sintaxe C#, tipos, OOP, interfaces e async/await (fundamental para WebSocket).

**Importance:** 🔴 Crítica

**Lessons:**
1. Sintaxe C# essencial — Dominar tipos primitivos, variáveis e operadores
2. Controle de fluxo — Implementar if/loops/switch em C#
3. Funções e métodos — Organizar código com funções e entender escopo
4. OOP: Classes e herança — Criar hierarquias de classes para componentes
5. Interfaces e polimorfismo — Implementar abstrações reutilizáveis
6. Collections (Arrays, Lists, Dicts) — Gerenciar dados (crucial para deck)
7. Tratamento de exceções — Capturar e lidar com erros
8. Async/Await em C# — Trabalhar com operações assíncronas para WebSocket

---

### Topic 2: Introdução à Engine Unity

**Explanation:** Conceitos fundamentais de como a engine Unity funciona, navegação no editor, GameObjects, componentes, ciclo de vida de scripts e padrões básicos de desenvolvimento.

**Importance:** 🔴 Crítica

**Lessons:**
1. Interface Unity e navegação — Conhecer o editor e layout
2. Scenes, GameObjects e Hierarchy — Estruturar cenas e hierarquias
3. Components: Transform, Renderer, Collider — Usar componentes essenciais
4. Scripts e MonoBehaviour — Criar scripts Unity e entender padrão
5. Lifecycle: Awake, Start, Update, LateUpdate — Executar código nos momentos corretos
6. Prefabs e reutilização — Criar templates de objetos (base para cartas)
7. Input básico (teclado e mouse) — Capturar entrada do jogador
8. Tags, Layers e Find/GetComponent — Organizar e encontrar GameObjects

---

### Topic 3: Networking e WebSocket

**Explanation:** Implementar comunicação bidirecional em tempo real com seu backend usando WebSocket. Sincronizar estado do jogo, autenticação e resiliência de rede.

**Importance:** 🔴 Crítica

**Lessons:**
1. Conceitos de networking e WebSocket — Entender comunicação cliente-servidor real-time
2. Biblioteca WebSocket em C# — Integrar cliente WebSocket no Unity
3. Conexão e autenticação com API — Estabelecer conexão com backend
4. Envio e recebimento de mensagens — Serializar/desserializar JSON
5. Tratamento de eventos de conexão — Lidar com connect/disconnect/reconnect
6. Sincronização de estado do jogo — Manter estado atualizado com servidor
7. Resiliência e reconexão automática — Recuperação de falhas de rede
8. Debugging de comunicação — Inspecionar mensagens WebSocket

---

### Topic 4: Renderização 3D e Estilo PSX

**Explanation:** Técnicas de renderização 3D em Unity com foco em estilo low-poly retro PSX. Câmeras, modelos, materiais, iluminação e pós-processamento visual.

**Importance:** 🔴 Crítica

**Lessons:**
1. Câmeras 3D em Unity — Posicionar câmeras para perspectiva PSX
2. Modelos 3D: importação e setup — Importar e posicionar modelos low-poly
3. Materiais e texturas básicas — Aplicar cores e texturas
4. Iluminação 3D (Directional, Point, Spot) — Criar ambientes com iluminação retro
5. Shaders e pós-processamento para PSX — Aplicar efeitos visuais retro
6. Animações 3D básicas — Importar e usar animações de modelos
7. Otimização gráfica para PSX — Técnicas low-poly e performance
8. Particle systems para efeitos — Criar efeitos visuais

---

### Topic 5: Física em 3D

**Explanation:** Sistema de física do Unity para movimentação realista, detecção de colisões e interações (essencial para seleção e movimento de cartas).

**Importance:** 🟠 Alta

**Lessons:**
1. Rigidbodies e propriedades físicas — Adicionar física aos objetos
2. Colliders 3D (Box, Sphere, Mesh) — Definir áreas de colisão para cartas
3. Raycasting para interação — Detectar cliques em cartas
4. Detecção de colisões — Disparar eventos em colisões
5. Física de movimento (velocity, force) — Animar cartas com física
6. Constraints e limitações de movimento — Restringir movimento a posições válidas
7. Joints e articulações (opcional) — Conectar objetos com junções se necessário

---

### Topic 6: Arquitetura de Jogos de Cartas

**Explanation:** Padrões de design específicos para card games: gerenciamento de deck, estados de cartas, turn systems e sincronização multiplayer com backend.

**Importance:** 🟠 Alta

**Lessons:**
1. Padrões de card game design — Entender estrutura de turn-based games
2. Gerenciamento de Deck — Criar, embaralhar e distribuir cartas
3. Estados de carta — Rastrear estado de cada carta (mão, jogo, descartada)
4. Turn system e game flow — Implementar turnos sincronizados com servidor
5. Ações e validação de regras — Validar ações com backend
6. Sincronização multiplayer — Atualizar estado de ambos jogadores
7. UI de informações de cartas — Exibir detalhes (dano, efeitos, etc)
8. Histórico e replay de ações — Rastrear movimentos para debug/UX

---

### Topic 7: UI/UX em Unity

**Explanation:** Criar interfaces de usuário responsivas, menus, feedback visual e integração com sistema de rede para comunicação em tempo real com servidor.

**Importance:** 🟠 Alta

**Lessons:**
1. Canvas e RectTransform — Criar interface responsiva
2. Elementos UI básicos (Button, Text, Image) — Construir menus e displays
3. Layouts (VerticalLayout, GridLayout) — Organizar elementos dinamicamente
4. Event System e interação — Responder a cliques e inputs
5. Animações UI (fade, scale, slide) — Dar feedback visual
6. Feedback do servidor em tempo real — Atualizar UI com mensagens WebSocket
7. Menus (principal, pausa, resultado) — Estruturar fluxo de telas
8. Acessibilidade e responsividade — Suportar diferentes resoluções

---

### Topic 8: Assets e Importação

**Explanation:** Integração de recursos externos: modelos 3D, texturas, animações, otimização e organização de projeto para escalabilidade.

**Importance:** 🟡 Média

**Lessons:**
1. Importação de modelos 3D (FBX, OBJ) — Carregar assets
2. Texturas e materiais custom — Aplicar customizações visuais
3. Organizção de Assets (pastas, naming) — Estruturar projeto
4. Otimização de modelos (LOD, mesh optimization) — Reduzir draw calls
5. Animações e rigs — Importar e usar animações
6. Recursos da Asset Store — Encontrar assets úteis

---

### Topic 9: Sistema de Som e Feedback Visual

**Explanation:** Adicionar áudio e efeitos visuais para criar imersão e feedback ao jogador sobre eventos (ações, turnos, erros).

**Importance:** 🟡 Média

**Lessons:**
1. Áudio Listener e AudioSource — Adicionar som ao jogo
2. Efeitos sonoros para ações — Feedback auditivo (cartas, turnos)
3. Música de fundo e ambience — Criar atmosfera
4. Particle systems avançados — Efeitos visuais de habilidades
5. Visual feedback sincronizado com rede — Feedback imediato durante espera

---

### Topic 10: Otimização e Build para MVP

**Explanation:** Técnicas de performance, profiling, preparação para deploy e lançamento inicial do MVP.

**Importance:** 🟡 Média

**Lessons:**
1. Profiling e Performance Analysis — Identificar gargalos
2. Otimização de memória e CPU — Melhorar performance
3. Build Settings e versioning — Preparar para deploy
4. Testing e QA básico — Validar funcionalidades críticas
5. Deploy em plataforma alvo — Publicar MVP (WebGL, PC, Mobile)

---

## Learning Path

| Fase | Tópicos | Lições | Duração Estimada |
|------|---------|--------|------------------|
| **Phase 1: Fundamentos** | 1, 2, 3 | 24 | ~12h |
| **Phase 2: Visual & Física** | 4, 5 | 15 | ~8h |
| **Phase 3: Mecânicas & UI** | 6, 7 | 16 | ~8h |
| **Phase 4: Polish & Deploy** | 8, 9, 10 | 11 | ~6h |
| **TOTAL** | 10 | 57 | ~34h |

---

## Student Preferences

- Experiência em Go/Typescript (aprenderá rápido paradigmas comuns)
- Objetivo prático: MVP funcional de Card Game 3D
- Multiplayer com backend WebSocket (não single-player)
- Estilo visual retro PSX (low-poly, atmosférico)
- Card game específico (não FPS, RPG ou outros gêneros)
- Sem foco em arte 3D profunda (reutilização de assets)

---

## Scope & Boundaries

**Incluído:**
- ✅ Desenvolvimento de client Unity
- ✅ Integração WebSocket com backend
- ✅ Mecânicas de card game turn-based
- ✅ Renderização 3D estilo PSX
- ✅ UI/UX para card games
- ✅ MVP funcional e deploy básico

**NÃO Incluído:**
- ❌ Desenvolvimento de backend (você já tem)
- ❌ Design 3D profundo (modelagem, rigging avançado)
- ❌ Anti-cheat e segurança avançada
- ❌ Matchmaking ou lobby system complexo
- ❌ Monetização ou analytics
- ❌ Suporte multiplataforma completo (focus WebGL/PC)

---

## Notes

- **Sequência recomendada:** Siga rigorosamente a Phase 1 antes de avançar (C# é crítico)
- **Prática contínua:** Cada lição deve ter exercício prático, não apenas teoria
- **Integração com backend:** Desde Phase 1, mantenha comunicação com seus desenvolvedores backend
- **Checkpoints:** A cada tópico completado, teste integração end-to-end com seu backend
- **Repositório Git:** Use versionamento desde o início

---

**Criado em:** 2026-07-02
