---
module_number: 3
lesson_in_module: 6
lesson_number: 3-6
lesson_name: Sincronização de estado do jogo
captured_date: 2026-07-28
course: unity
---

# Lição 3.6 — Sincronização de estado do jogo

**Tópico 3:** Networking e WebSocket  
**Objetivo:** Manter o estado do cliente alinhado com o servidor  
**Pré-requisito:** Lição 3.5 — Tratamento de eventos de conexão

---

## 1. Introdução

Na 3.5, a sessão já sabe se o **tubo está vivo**: `Disconnected` → `Connecting` → `Connected` → `Ready`. Você só manda `PlayCard` quando `CanSendGameActions` é verdadeiro.

Agora imagine outro problema. A sessão está em `Ready`. O jogador clica numa carta. O cliente, ansioso, **já tira a carta da mão na Hierarchy** e coloca na mesa. Meio segundo depois chega um JSON do servidor: `{"type":"Error","reason":"not_your_turn"}`. A mesa local já mudou. O oponente, do outro lado, nunca viu essa jogada. Vocês dois estão jogando **partidas diferentes**.

Ou o inverso: o oponente joga. O servidor manda `CardPlayed`. Seu `CardProxy` na mão do oponente **não se mexe**, porque ninguém aplicou o evento ao estado local. A rede funcionou; a verdade visual, não.

O problema desta aula não é “abrir o socket” nem “montar o JSON”. É: **depois que a mensagem chega (ou a intenção sobe), quem manda no estado da mesa — e como o cliente se atualiza sem mentir?**

**O que vamos aprender:** tratar o servidor como fonte da verdade e manter um **estado de jogo local** que só muda quando eventos oficiais chegam (ou quando um snapshot reconcilia tudo).

**Por que importa:** em multiplayer, a Hierarchy e a UI são **espelho**, não lei. Profissionais separam “intenção do jogador” de “estado confirmado” e aplicam atualizações de forma explícita.

**Onde usa:** toda jogada, turno, draw, vida, mão do oponente — tudo que a mesa mostra depois do `Ready`.

---

## 2. Teoria

### 2.1 O que você já tem (e o que falta)

| Camada | O que faz | O que ainda não faz bem |
|--------|-----------|-------------------------|
| Sessão + estados (3.5) | Sabe se o canal está `Ready` | Não modela a **partida** |
| Codec (3.4) | JSON ↔ objetos por `type` | Não decide o que muda na mesa |
| Intenção vs confirmação (3.1) | Conceito | Falta o **lugar** onde o estado mora no cliente |
| **Esta aula** | Estado local + aplicar eventos do servidor | — |

Canal vivo ≠ mesa correta. Você pode estar `Ready` e ainda assim ter a Hierarchy desatualizada.

### 2.2 Intuição: o placar oficial

Pense num juiz de partida com um placar:

1. Você **pede** para marcar um ponto (intenção → `PlayCard`).
2. O juiz **valida** e atualiza o placar oficial (servidor).
3. Os dois times **olham o placar** e ajustam o que mostram (clientes aplicam eventos).

Se um time rabisca o placar no caderno sem olhar o juiz, o jogo vira briga. O estado local no Unity é o **caderno que copia o placar** — não o placar em si.

### 2.3 Dois tipos de verdade no cliente

| Tipo | Onde mora | Pode “adiantar”? | Quando vira definitivo |
|------|-----------|------------------|-------------------------|
| **Intenção** | Input / UI | Sim (feedback otimista opcional) | Nunca sozinha |
| **Estado confirmado** | Modelo de jogo no cliente | Não inventa | Só após evento/snapshot do servidor |

Na 3.1: intenção ≠ estado confirmado. Aqui isso vira regra de código:

```text
Input → (opcional) feedback visual temporário
     → Send PlayCard
     → espera CardPlayed / Error / StateUpdate
     → aplica no GameState local
     → Hierarchy / Prefabs refletem o GameState
```

`CardProxy` e Prefabs (Tópico 2) **seguem** o estado; não são a fonte.

### 2.4 Onde mora o estado no cliente

Uma peça só — por exemplo `GameState` ou `MatchState` — guarda o que a partida é **agora**:

- de quem é o turno  
- cartas na mão (ids)  
- cartas no campo  
- vida / mana / fase  

A sessão de rede **não** deve espalhar `hand.Count = 5` dentro do `CardProxy`. Fluxo mental:

```text
MessageReceived (texto)
    → MessageCodec (type)
    → MatchState.Apply(evento)
    → ViewBinder / UI atualiza proxies
```

Assim, um `CardPlayed` e um `TurnChanged` passam pelo **mesmo lugar**.

### 2.5 Eventos incrementais vs snapshot

O servidor costuma falar de dois jeitos:

| Modo | Exemplo | Ideia |
|------|---------|--------|
| **Evento incremental** | `CardPlayed`, `CardDrawn`, `TurnChanged` | “Aplique esta mudança em cima do que você já tem” |
| **Snapshot** | `MatchState` / `FullState` com a mesa inteira | “Esqueça o parcial; isto é a verdade agora” |

No MVP de card game:

- durante a partida → muitos eventos pequenos;  
- ao entrar / após buraco de rede → um **snapshot** (ou sequência oficial) para não ficar “meio sincronizado”.

Detalhe fino de fila durante reconnect fica na **3.7**. Aqui: **saiba que existe reconciliar com snapshot**, não só empilhar eventos cegamente.

### 2.6 Ordem e idempotência (visão didática)

Rede e despacho importam:

1. **Aplique na ordem** em que a sessão entrega (não processe `TurnChanged` antes do `CardPlayed` correspondente se o servidor mandou nessa ordem).  
2. Se o mesmo evento puder chegar duas vezes (retry futuro), o estado deve tolerar: “já apliquei `eventId` X” — ideia; implementação rica depois.  
3. Se chegar `Error` depois de feedback otimista, **reverte a UI** para o que o `MatchState` diz — não “deixe a carta na mesa e torça”.

### 2.7 Otimista vs conservador

| Estilo | O que o jogador vê ao clicar | Risco |
|--------|------------------------------|--------|
| **Conservador** | Carta só move depois de `CardPlayed` | Parece um pouco “lento” |
| **Otimista** | Move na hora; confirma ou desfaz com o servidor | Precisa de caminho de **rollback** |

Para card game turn-based, **conservador** costuma ser mais simples e seguro no começo. Otimista é opcional — e só se o estado confirmado continuar mandando.

### 2.8 Onde encaixa na arquitetura

```text
Systems/Network
  ├── GameSocket / Session (Ready, CanSend…)
  ├── MessageCodec
  └── (despacha por type)

Game / Match
  └── MatchState     ← fonte da verdade LOCAL (espelho do servidor)

Presentation
  └── CardProxy, UI  ← só refletem MatchState
```

Input manda intenção pela sessão; **nunca** “apura a regra final” sozinho na Hierarchy.

---

## 3. Exemplos simples

### Exemplo A — Estado mínimo da partida

```csharp
// Educacional — espelho local, não o servidor de verdade
public class MatchState
{
    public string CurrentTurnPlayerId { get; private set; }
    public List<string> MyHandIds { get; } = new();
    public List<string> BoardCardIds { get; } = new();

    public bool IsMyTurn(string myPlayerId) =>
        CurrentTurnPlayerId == myPlayerId;
}
```

A UI pergunta `IsMyTurn` aqui — não num boolean solto no `CardProxy`.

### Exemplo B — Aplicar um evento `CardPlayed`

```csharp
// Educacional
public void ApplyCardPlayed(string cardId, string ownerId, string myPlayerId)
{
    if (ownerId == myPlayerId)
        MyHandIds.Remove(cardId);

    BoardCardIds.Add(cardId);
    // depois: ViewBinder spawna / move o Prefab
}
```

O JSON já foi desserializado na 3.4. Aqui só **muda o modelo**.

### Exemplo C — Despacho por `type` → estado

```csharp
// Educacional — depois do codec
void OnGameMessage(string type, object payload)
{
    switch (type)
    {
        case "CardPlayed":
            var played = (CardPlayedEvent)payload;
            _match.ApplyCardPlayed(played.CardId, played.OwnerId, _myId);
            break;

        case "TurnChanged":
            var turn = (TurnChangedEvent)payload;
            _match.SetTurn(turn.PlayerId);
            break;

        case "Error":
            // não mexe na mesa como se a jogada tivesse validado
            // se houve otimista: reverter para o MatchState atual
            break;

        case "MatchState": // snapshot
            _match.ReplaceAll((FullMatchDto)payload);
            break;
    }

    _view.RefreshFrom(_match);
}
```

Um caminho: mensagem → estado → view.

### Exemplo D — Intenção sem “mentir” o estado

```csharp
// Educacional
public async Task TryPlayCardAsync(string cardId)
{
    if (!_session.CanSendGameActions) return;
    if (!_match.IsMyTurn(_myId)) return;
    if (!_match.MyHandIds.Contains(cardId)) return;

    // ainda NÃO remove da mão aqui (estilo conservador)
    await _session.SendPlayCardAsync(cardId);
    // remoção só em ApplyCardPlayed quando o servidor confirmar
}
```

Checagens locais evitam spam óbvio; a **autorização final** continua no servidor.

---

## 4. Casos extremos

- **Evento para carta que o cliente não tem na mão:** pode ser dessincronia; snapshot ou pedir estado de novo (ideia) — não invente a carta “do nada” sem regra.  
- **Dois clientes, mesmos eventos, views diferentes:** o `MatchState` deve convergir; se a Hierarchy diverge, o bug está no binder, não “na rede”.  
- **`Error` com mesa já alterada otimisticamente:** rollback obrigatório para o último estado confirmado.  
- **Snapshot no meio da partida:** substitui o estado local inteiro; cuidado para não aplicar depois um evento **antigo** que chegou atrasado.  
- **Canal `Ready` mas ainda sem nenhum `MatchState`:** UI em “carregando partida”, não mesa vazia jogável.

---

## 5. Erros comuns

1. **Usar a Hierarchy como verdade** — `transform` da carta “prova” que ela está no campo; o servidor discorda.  
2. **Aplicar a intenção no `MatchState` no clique** — aí `Error` deixa lixo permanente.  
3. **Atualizar UI direto no handler de socket** sem passar pelo estado — vira lógica espalhada e impossível de reconciliar.  
4. **Ignorar snapshot** e só somar eventos depois de um buraco — estado “quase certo” é o pior tipo de bug.  
5. **Misturar conexão com partida** — `Disconnected` (3.5) bloqueia envio; não apague o `MatchState` sem política clara (às vezes você guarda para reconciliar na 3.7).

---

## 6. Boas práticas

- **Uma fonte local:** `MatchState` (ou equivalente) espelha o servidor.  
- **View só reflete** o estado depois de `Apply` / `ReplaceAll`.  
- **Prefira conservador** no MVP: move carta após confirmação.  
- **Todo `type` de jogo** que muda a mesa passa pelo mesmo aplicador.  
- **Separe** “posso enviar?” (`CanSendGameActions`) de “qual é a mesa?” (`MatchState`).  
- Combine com codec (3.4) e estados de conexão (3.5); não misture os três num único God-script.

---

## 7. Resumo

- Servidor é o placar oficial; o cliente copia para um `MatchState`.  
- Intenção (clique / `PlayCard`) ≠ estado confirmado (`CardPlayed`, snapshot).  
- Eventos incrementais mudam fatias; snapshot reconcilia o todo.  
- Aplique no modelo, depois atualize Prefabs/UI.  
- Otimista exige rollback; conservador é mais simples para começar.  
- Canal `Ready` permite falar; sincronização de estado mantém a partida coerente.

---

## 8. Exercício

Cenário: card game multiplayer. Sessão em `Ready`. O jogador clica na carta `c12` na mão. O cliente envia `PlayCard`. Em seguida o servidor manda, nesta ordem:  
`{"type":"CardPlayed","cardId":"c12","owner":"p1"}`  
e depois  
`{"type":"TurnChanged","playerId":"p2"}`.

Responda em texto (sem projeto Unity completo):

1. No estilo **conservador**, o `MatchState` deve remover `c12` da mão no **clique** ou só após qual mensagem? Por quê?  
2. Descreva em 3–4 passos o caminho desde o JSON `CardPlayed` até o `CardProxy` mudar de lugar (cite codec, estado e view).  
3. Se, em vez de `CardPlayed`, viesse `{"type":"Error","reason":"not_your_turn"}` e o cliente **já tivesse** tirado a carta da mão no clique, o que deveria acontecer?  
4. Após uma queda de rede e reconnect (ideia da 3.5), por que um **snapshot** `MatchState` costuma ser mais seguro do que só “continuar aplicando o próximo evento solto”?

---

## 9. Resposta do exercício

**1. Remoção da mão (estilo conservador)**

Só após a mensagem `CardPlayed` (quando o servidor confirma). No clique você só envia a intenção (`PlayCard`). Remover no clique mentiria o estado se vier `Error` depois.

**2. Caminho JSON → CardProxy**

1. Texto chega no socket / sessão (`MessageReceived`).  
2. `MessageCodec` desserializa e identifica `type = CardPlayed`.  
3. `MatchState.ApplyCardPlayed(...)` remove `c12` da mão (se for sua) e coloca no campo.  
4. View / binder (`RefreshFrom`) move ou reposiciona o `CardProxy` / Prefab conforme o estado.

**3. `Error` com UI otimista**

Rollback: devolver a carta à mão (e qualquer posição visual) de acordo com o último `MatchState` confirmado — ou reaplicar a view a partir do estado que **não** foi alterado pelo clique. Não deixar a mesa “como se a jogada tivesse valido”.

**4. Snapshot após reconnect**

Durante a queda você pode ter perdido eventos incrementais. Um evento solto assume que o cliente já está alinhado; se não estiver, a mesa fica “quase certa”. O snapshot substitui o estado local inteiro pela verdade oficial do servidor e reconcilia de uma vez.
