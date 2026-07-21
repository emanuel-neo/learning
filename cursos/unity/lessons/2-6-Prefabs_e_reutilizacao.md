---
module_number: 2
lesson_in_module: 6
lesson_number: 2-6
lesson_name: Prefabs e reutilização
captured_date: 2026-07-21
course: unity
---

# Lição 2.6 — Prefabs e reutilização

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Criar templates de objetos (base para cartas)  
**Pré-requisito:** Lição 2.5 — Lifecycle (Awake, Start, Update)

---

## 1. Introdução

Na aula 2.5 você viu **quando** o `CardProxy` roda (`Awake` → `Start` → eventualmente `Update`). Até agora, porém, cada carta na Hierarchy era um objeto **montado à mão**. Nesta aula você aprende **Prefabs**: templates reutilizáveis — a base para ter dezenas de cartas iguais na estrutura, com dados diferentes.

Um **Prefab** é um GameObject “salvo como modelo” na pasta do projeto. A partir dele você cria **instâncias** na cena (ou em runtime) sem remontar Mesh, Collider e script do zero.

**Por que importa?** No card game você não vai arrastar 40 cartas manualmente. Você define **uma** carta-modelo (`CardProxy` + visual + collider) e instancia cópias — na mão, no campo, no descarte.

**Onde usa?** Toda peça repetível: carta, token, efeito visual, slot. Hoje o foco é o conceito e o fluxo no Editor; spawn por código aparece de leve (e volta com mais força depois).

---

## 2. Teoria

### 2.1 Três papéis que não são a mesma coisa

| Papel | Onde vive | Ideia |
|--------|-----------|--------|
| **Prefab (asset)** | Project (arquivo `.prefab`) | O modelo / receita |
| **Instância** | Hierarchy (cena) | Cópia ligada ao modelo |
| **Objeto “solto”** | Só na cena, sem Prefab | Montagem pontual, sem template |

Pense: o Prefab é o **molde**; a Hierarchy mostra **cópias** (ou objetos que ainda não têm molde).

### 2.2 Por que Prefab e não só duplicar na Hierarchy?

Duplicar (`Ctrl+D`) copia o estado **atual**. Se amanhã você mudar o Collider ou o script em **uma** cópia, as outras não acompanham.

Com Prefab:

1. Você altera o **modelo**
2. As instâncias **herdam** a mudança (salvo o que você sobrescreveu de propósito)

Isso é o que escala: uma carta-base, muitas mãos.

### 2.3 Criar um Prefab (fluxo mental)

1. Monte o GameObject na Hierarchy (ex.: `CardProxy` sob `HandAnchor`, como nas aulas 2.3–2.5)
2. Arraste esse objeto da Hierarchy para uma pasta no Project (ex.: `Assets/Prefabs/`)
3. O objeto na Hierarchy vira **instância** (ícone azul / vínculo com o asset)
4. O asset no Project é o Prefab

A partir daí: arrastar o Prefab do Project para a Hierarchy = nova instância.

### 2.4 Overrides — “igual ao molde, exceto…”

Em uma instância você pode mudar posição, `cardId`, `displayName`, `attack` no Inspector. Isso são **overrides**: diferenças locais em relação ao Prefab.

- Mudança **só na instância** → não altera o asset (ótimo para dados por carta)
- Mudança **no Prefab** → atualiza o que as instâncias ainda herdam (ótimo para Collider, hierarquia interna, script padrão)

Regra prática no card game:

- **Prefab** guarda estrutura e comportamento padrão
- **Instância** (ou spawn) recebe IDs e stats daquela carta

### 2.5 Prefab Mode vs editar na cena

- Editar o Prefab **aberto** (Prefab Mode / seta no Inspector) = mexer no molde
- Editar a instância na Hierarchy = override local (ou Apply, se você decidir “empurrar” de volta ao molde)

No início: prefira **abrir o Prefab** para mudanças estruturais; use a cena para posição e dados por carta.

### 2.6 Instanciar em runtime (ideia)

Além de arrastar no Editor, o código pode criar cópias:

```csharp
Instantiate(cardPrefab, handAnchor);
```

Isso cria um GameObject novo a partir do Prefab. O ciclo de vida da aula 2.5 (`Awake`/`Start`) roda **nessa** cópia. Você ainda não precisa de um spawner completo — só guardar a ideia: Prefab + `Instantiate` = fábrica de cartas.

---

## 3. Exemplos simples

### Exemplo A — da carta solta ao Prefab

1. Na Hierarchy: `CardProxy` (com Mesh, Collider, script `CardProxy`)
2. Pasta `Assets/Prefabs/`
3. Arraste `CardProxy` → Project → surge `CardProxy.prefab`
4. Na Hierarchy o objeto fica vinculado ao Prefab

Agora você tem um **template de carta**, não só um objeto da mesa.

### Exemplo B — duas cartas, mesmos ossos, dados diferentes

1. Arraste `CardProxy.prefab` duas vezes para sob `HandAnchor`
2. Renomeie: `Card_A`, `Card_B`
3. No Inspector de cada uma: `cardId` / `displayName` / `attack` diferentes
4. Posições locais diferentes (lado a lado)

Estrutura e script vêm do Prefab; identidade vem do override. No Play, cada uma roda seu próprio `Awake`/`Start` (como na 2.5).

### Exemplo C — mudar o molde uma vez

1. Abra o Prefab `CardProxy`
2. Ajuste o Box Collider (tamanho um pouco maior)
3. Salve e volte à cena

As instâncias que **não** tinham override nesse Collider herdam o novo tamanho. Você não editou carta por carta.

### Exemplo D — Instantiate (ilustrativo, mínimo)

```csharp
using UnityEngine;

public class HandSpawner : MonoBehaviour
{
    [SerializeField] private GameObject cardPrefab;
    [SerializeField] private Transform handAnchor;

    void Start()
    {
        // uma cópia filha da âncora — ainda sem lógica de deck
        Instantiate(cardPrefab, handAnchor);
    }
}
```

`HandSpawner` é um `MonoBehaviour`: anexe a um GameObject da cena — tipicamente um empty sob a área de gameplay (ex.: `HandSpawner` ao lado de `HandAnchor`, ou no próprio `HandAnchor`). No Inspector, arraste o Prefab `CardProxy` em `cardPrefab` e o `HandAnchor` em `handAnchor`.

Não coloque esse script **dentro** do Prefab da carta: a carta é o que nasce; o spawner é quem pede o `Instantiate`.

Papéis separados:

- **Protótipo** = Prefab no Project
- **Âncora** (`HandAnchor`) = ponto pai das cartas (não fabrica sozinha)
- **Fábrica** = script com `Instantiate` (só fabrica se estiver na cena e referenciar o Prefab)
- **Instâncias manuais na cena** = opcionais para testar layout; no jogo muitas vezes a mão começa vazia e as cartas nascem no Play

---

## 4. Casos extremos

- **Desconectar do Prefab** (Unpack) — a instância vira objeto solto; deixa de receber updates do molde. Use só quando for consciente.
- **Override “esquecido”** — você acha que mudou o Prefab, mas só mudou uma instância. Sintoma: outras cópias não mudam.
- **Prefab com filho que também é Prefab** (aninhado) — útil depois; por agora, um Prefab de carta “fechado” basta.
- **`Instantiate` sem parent** — a cópia nasce na raiz da Hierarchy; no card game quase sempre você quer parent (`handAnchor`, slot, etc.).
- **Editar Prefab com a cena em Play** — mudanças em Play Mode somem ao sair (regra geral do Editor). Prefabs editados **fora** de Play persistem.

---

## 5. Erros comuns

1. **Duplicar só na Hierarchy e achar que tem Prefab** — cópia sem asset não é template versionável/reutilizável de verdade.
2. **Colocar dados únicos no Prefab e nunca sobrescrever** — todas as cartas nascem com o mesmo `cardId`. Dados por carta = override ou preenchimento após `Instantiate`.
3. **Mudar estrutura só em uma instância** — Collider “certo” em uma carta e “errado” nas outras. Estrutura → Prefab.
4. **Misturar “objeto de cena único” com “peça repetível”** — mesa/câmera podem ser só cena; cartas devem ser Prefab.
5. **Esquecer que cada instância tem ciclo de vida próprio** — N Prefabs instanciados = N `Awake`/`Start` (aula 2.5).

---

## 6. Boas práticas

- **Uma pasta `Prefabs/`** (ou `Prefabs/Cards/`) — encontre o molde rápido.
- **Nome estável** — `CardProxy` / `CardView`, não `Cube (3)`.
- **Estrutura no Prefab; identidade na instância** — Mesh/Collider/script vs `cardId`/stats.
- **Testar o Prefab com 2–3 instâncias** antes de achar que “uma carta na cena” basta.
- **Não Unpack sem motivo** — perde o vínculo que justifica o Prefab.

---

## 7. Resumo

- Prefab = template no Project; instância = cópia na Hierarchy (ou via `Instantiate`).
- Duplicar na cena ≠ ter Prefab.
- Overrides: dados/posição por carta; mudanças estruturais no molde.
- Instâncias herdam o Prefab e cada uma tem seu próprio ciclo de vida.
- Base do card game: um molde de carta, muitas cópias.

---

## 8. Exercício

Partindo da carta `CardProxy` das aulas anteriores (sob `HandAnchor`, com script e lifecycle):

1. Crie a pasta `Assets/Prefabs/` (se ainda não existir) e transforme essa carta em Prefab `CardProxy`.
2. Garanta **duas** instâncias sob `HandAnchor` (arraste o Prefab de novo se precisar), com:
   - nomes diferentes na Hierarchy
   - `cardId`, `displayName` e `attack` diferentes no Inspector
   - posições locais diferentes (visíveis na Scene)
3. Abra o Prefab e faça **uma** mudança estrutural pequena (ex.: escala do visual ou tamanho do Collider). Volte à cena e confirme que **as duas** instâncias refletiram essa mudança (se não houver override nesse campo).
4. Responda por escrito:
   - O que é Prefab e o que é instância neste exercício?
   - Por que `cardId` diferente em cada carta **não** deve ir “fixado” só no asset Prefab sem override?
   - Se você mudar só o `attack` de uma instância na Hierarchy, a outra muda? Por quê?

Critério de sucesso: Project com `CardProxy.prefab`, duas instâncias com dados distintos, mudança estrutural propagada, e as três respostas alinhadas à aula.

---

## 9. Resposta do exercício

### Passos no Editor

1. Pasta `Assets/Prefabs/` → arrastar a carta da Hierarchy para o Project → asset `CardProxy.prefab`.
2. Duas instâncias sob `HandAnchor` (ex.: `Card_A`, `Card_B`) com `cardId` / `displayName` / `attack` e posições locais diferentes.
3. Abrir o Prefab → mudar escala do visual ou tamanho do Collider → salvar → as duas instâncias herdam (sem override nesse campo).

### O que é Prefab e o que é instância?

- **Prefab** = o asset no Project (`CardProxy.prefab`), o molde.
- **Instância** = cada cópia na Hierarchy ligada a esse molde (`Card_A`, `Card_B`).

### Por que `cardId` diferente não deve ficar “fixado” só no Prefab sem override?

Porque o Prefab é compartilhado: se o `cardId` viver só no asset sem override por instância, **todas** as cartas nascem com o mesmo ID. Identidade por carta = override na instância (ou preenchimento após `Instantiate`).

### Se mudar só o `attack` de uma instância, a outra muda?

**Não.** Isso é override local daquela instância. A outra continua herdando o valor do Prefab (ou o override dela mesma). Só mudanças **no Prefab** (nos campos sem override) se propagam para as cópias.

**Pontos-chave da solução:**

- Prefab no Project = molde; Hierarchy = cópias
- Estrutura no Prefab; dados por carta na instância
- Override em uma instância não altera as irmãs
