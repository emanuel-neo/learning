---
module_number: 3
lesson_in_module: 7
lesson_number: 3-7
lesson_name: Resiliência e reconexão automática
captured_date: 2026-07-28
course: unity
---

# Lição 3.7 — Resiliência e reconexão automática

**Tópico 3:** Networking e WebSocket  
**Objetivo:** Recuperação de falhas de rede  
**Pré-requisito:** Lição 3.6 — Sincronização de estado do jogo

---

## 1. Introdução

Na 3.5, a sessão já sabe **detectar** a queda: `Ready` → cabo morto → `Disconnected`, `CanSendGameActions = false`, e um botão “Reconectar” que faz Connect + Auth de novo. Na 3.6, o `MatchState` é o caderno que copia o placar — e você já viu que, depois de um buraco, um **snapshot** é mais seguro do que um evento solto.

Agora imagine a partida no meio do turno. A Wi‑Fi cai por três segundos. O jogador clica “jogar carta” duas vezes. Sem política, o que acontece?

- A UI grita “sem conexão”, o jogador clica “Reconectar”… e a partida do oponente já avançou.  
- Ou o cliente tenta religar **dez vezes por segundo** e o celular esquenta.  
- Ou religa, volta a `Ready`, e aplica o próximo `CardPlayed` em cima de um `MatchState` **furado** — mesa “quase certa”, o pior bug.

Na 3.5 o reconnect era **manual e sem política**. Aqui o problema muda: **como o cliente se recupera sozinho, sem martelar o servidor, sem perder a partida de vista e sem mentir o estado?**

**O que vamos aprender:** reconexão automática com limite de tentativas e espera crescente (backoff), o que fazer com intenções durante o buraco, e como reconciliar o `MatchState` quando o canal volta.

**Por que importa:** queda de rede é normal em multiplayer. Profissionais tratam falha como estado previsto — não como “deu ruim, o jogador que se vire”.

**Onde usa:** Wi‑Fi instável, troca de rede no celular, servidor reiniciando o socket, banner “reconectando…”, retomada da mesa sem o jogador precisar “sair e entrar de novo”.

---

## 2. Teoria

### 2.1 O que você já tem (e o que falta)

| Camada | O que faz | O que ainda não faz bem |
|--------|-----------|-------------------------|
| Estados + eventos (3.5) | Detecta queda; reconnect = Connect + Auth | Tentativa **única** / botão; sem política |
| `MatchState` (3.6) | Espelha o servidor; snapshot reconcilia | Não decide **quando** pedir snapshot após o buraco |
| Codec + sessão | Envia / recebe quando `Ready` | Não sabe o que fazer com cliques **durante** o buraco |
| **Esta aula** | Automação + backoff + reconciliação | — |

Detectar a queda ≠ sobreviver à queda.

### 2.2 Intuição: o elevador e a fila

Pense num elevador que para entre andares:

1. As portas **travam** (não manda `PlayCard`).  
2. O sistema **tenta ligar de novo** — não a cada milissegundo; espera um pouco, tenta, espera mais.  
3. Enquanto isso, ninguém “anda pelo poço” inventando andar.  
4. Quando sobe de novo, o display **não continua do último piso adivinhado** — consulta o **andar oficial** (snapshot).

Resiliência de rede no card game é isso: **travar envio → tentar com calma → reconciliar a verdade → só então liberar jogadas**.

### 2.3 Reconnect automático ≠ atalho para `Ready`

Na 3.5: reconnect = `Connecting` → `Connected` → Auth → `Ready`.

Isso **não muda**. Automático só significa: a sessão **inicia** essa sequência sozinha ao ver `Disconnected` (ou erro de canal), em vez de esperar o botão.

```text
Ready ──queda──► Disconnected
                      │
                      ▼
              Reconnecting (tentativa N)
                      │
         ┌────────────┴────────────┐
         ▼                         ▼
   Connect ok → Auth → Ready    falhou → espera (backoff) → tenta de novo
                                      ou desiste → Disconnected + UI
```

`Reconnecting` ainda **não** permite `PlayCard`. É o mesmo “Connecting” com cara de retry.

### 2.4 Backoff: por que não tentar a cada frame

Se a rede está ruim e você chama `Connect` em loop apertado:

- satura CPU / bateria;  
- o servidor pode te tratar como ataque;  
- o jogador não ganha nada — o cabo ainda está morto.

**Backoff** = esperar cada vez um pouco mais entre tentativas.

Exemplo didático:

| Tentativa | Espera antes de tentar |
|-----------|-------------------------|
| 1 | 0–1 s |
| 2 | ~2 s |
| 3 | ~4 s |
| 4 | ~8 s |
| … | até um teto (ex.: 30 s) |

Isso é **exponencial com teto**. Não precisa ser perfeito; precisa ser **limitado** e **crescente**.

Também: **número máximo de tentativas** (ex.: 5 ou 8). Depois disso → `Disconnected` estável + botão “Tentar de novo” / “Voltar ao menu”. Automático sem fim deixa o jogador preso numa tela eterna.

### 2.5 O que fazer com cliques durante o buraco

Três políticas comuns (escolha **uma** e documente):

| Política | Comportamento | Quando faz sentido |
|----------|---------------|--------------------|
| **Descartar** | Clique durante `Disconnected`/`Reconnecting` não vira `PlayCard` | MVP conservador — mais simples |
| **Fila curta** | Guarda 1 intenção pendente; envia **só depois** de `Ready` + estado reconciliado | UX um pouco melhor; cuidado com turno expirado |
| **Otimista local** | Move carta na Hierarchy sem rede | Perigoso no buraco — evita no começo |

Para card game turn-based no início do curso: **descartar** (ou fila de **uma** intenção, com aviso “reconectando…”). Nunca envie a fila **antes** do snapshot / reconciliação — senão você joga no escuro.

### 2.6 Depois que o tubo volta: reconciliar o `MatchState`

Na 3.6: eventos incrementais assumem que o cliente já está alinhado. Durante a queda, você **pode ter perdido** `CardPlayed`, `TurnChanged`, etc.

Fluxo seguro após AuthOk de novo:

```text
Ready de novo
  → pedir / receber snapshot MatchState (ou FullState)
  → MatchState.Replace(snapshot)   // substitui o caderno inteiro
  → ViewBinder redesenha a mesa
  → só então CanSendGameActions de verdade para a partida
```

Detalhe importante: às vezes o canal já está `Ready` para **enviar**, mas a mesa ainda está **suspeita**. Na prática, muitos times usam um flag interno do tipo `IsMatchSynced` — só libera jogadas quando o snapshot chegou. Isso é o complemento da 3.5: `CanSendGameActions` = canal vivo **e** (se estiver em partida) estado reconciliado.

E o `MatchState` antigo durante o buraco? Em geral **não apague no disconnect**. Guarde o espelho (ou mostre UI “reconectando” em cima dele). Apagar cedo demais faz a Hierarchy sumir e voltar do zero de forma confusa. Substitua de uma vez quando o snapshot oficial chegar.

### 2.7 O que não é resiliência (ainda)

Fica fora do foco desta aula (ou é detalhe fino depois):

- fila de mensagens outbound sofisticada com ids e ack;  
- sync P2P;  
- anti-cheat;  
- “replay” completo de todos os eventos perdidos sem snapshot.

Para o MVP: **backoff + limite + snapshot pós-reconnect** já resolve o caso real mais comum.

### 2.8 Onde encaixa na arquitetura

```text
Systems/Network
  ├── GameSocket
  ├── Session (estados 3.5)
  │     └── ReconnectPolicy  ← tentativas, backoff, cancelar
  ├── MessageCodec
  └── (após Ready) pede / aplica snapshot → MatchState

Game / Match
  └── MatchState   ← não some no buraco; Replace no snapshot

Presentation
  └── UI “Reconectando… (tentativa 2/5)” + bloqueio de jogadas
```

---

## 3. Exemplos simples

### Exemplo A — Política de retry (ideia em C#)

```csharp
public class ReconnectPolicy
{
    public int MaxAttempts { get; set; } = 5;
    public float BaseDelaySeconds { get; set; } = 1f;
    public float MaxDelaySeconds { get; set; } = 30f;

    public float DelayForAttempt(int attempt)
    {
        // attempt: 1, 2, 3...
        float delay = BaseDelaySeconds * (float)Math.Pow(2, attempt - 1);
        return Math.Min(delay, MaxDelaySeconds);
    }
}
```

Uso mental: tentativa 1 → ~1 s; 2 → ~2 s; 3 → ~4 s; … até o teto.

### Exemplo B — Loop de reconexão (esqueleto didático)

```csharp
async Task TryReconnectLoopAsync(string url, string token, CancellationToken ct)
{
    var policy = new ReconnectPolicy();
    SetState(ConnectionState.Reconnecting);

    for (int attempt = 1; attempt <= policy.MaxAttempts; attempt++)
    {
        ct.ThrowIfCancellationRequested();
        float wait = policy.DelayForAttempt(attempt);
        // UI: "Reconectando… tentativa attempt/MaxAttempts"
        await Task.Delay(TimeSpan.FromSeconds(wait), ct);

        try
        {
            await ConnectAndAuthenticateAsync(url, token, ct); // 3.3 + 3.5
            await RequestAndApplyMatchSnapshotAsync(ct);       // 3.6 + esta aula
            SetState(ConnectionState.Ready);
            return;
        }
        catch
        {
            // continua o for; na última, cai fora
        }
    }

    SetState(ConnectionState.Disconnected);
    // UI: "Não foi possível reconectar" + botão manual
}
```

Educational only: mostra a **ordem** (espera → connect/auth → snapshot → Ready), não um cliente de produção.

### Exemplo C — Clique durante o buraco

```csharp
public void OnPlayCardClicked(string cardId)
{
    if (!CanSendGameActions || !IsMatchSynced)
    {
        // feedback: "Aguarde a reconexão"
        return; // política descartar
    }

    session.SendPlayCard(cardId); // intenção; MatchState só muda com CardPlayed
}
```

### Exemplo D — Snapshot após voltar

```csharp
async Task RequestAndApplyMatchSnapshotAsync(CancellationToken ct)
{
    IsMatchSynced = false;
    await session.SendAsync(codec.Serialize(new { type = "RequestMatchState" }), ct);
    // quando chegar type == "MatchState":
    // matchState.ReplaceFromSnapshot(payload);
    // viewBinder.RefreshAll();
    // IsMatchSynced = true;
}
```

O nome `RequestMatchState` depende do contrato com o backend — o importante é o **papel**: pedir a verdade completa após o buraco.

---

## 4. Casos extremos

- **Queda no meio do Auth:** volta para `Disconnected` / nova tentativa; não fique em `Connected` “quase autenticado” para sempre.  
- **AuthOk, mas snapshot nunca chega:** canal vivo, mesa suspeita — mantenha jogadas bloqueadas (`IsMatchSynced = false`) e mostre “sincronizando partida…”.  
- **Servidor rejeita o token no reconnect:** `AuthFail` ≠ disconnect do tubo (3.5); pode precisar de **novo login HTTP** antes de tentar de novo — não loop infinito de Auth com token morto.  
- **Jogador cancela / sai da tela:** cancele o `CancellationToken` do loop; senão a sessão reconecta “fantasma” em background.  
- **Dois reconnects ao mesmo tempo:** uma só tentativa ativa; ignore cliques repetidos em “Reconectar” enquanto `Reconnecting`.  
- **Snapshot + evento atrasado antigo:** depois do `Replace`, ignore eventos com sequência/id anterior ao snapshot (ideia; detalhe fino com o backend).  
- **Oponente jogou durante o buraco:** sem snapshot, sua mão/campo ficam errados; com snapshot, a view “pula” para o estado correto — isso é desejável.

---

## 5. Erros comuns

1. **Retry sem espera** — martela `Connect` e piora a situação.  
2. **Retry infinito sem UI de desistência** — jogador preso.  
3. **Voltar a `Ready` e liberar `PlayCard` sem snapshot** — mesa “quase certa”.  
4. **Apagar o `MatchState` no disconnect** sem política — flash de mesa vazia e confusão.  
5. **Enfileirar várias jogadas** e despejar tudo ao reconectar — turno/regras já mudaram.  
6. **Tratar `AuthFail` como “só tenta Connect de novo”** — token pode estar inválido; precisa de refresh/login.  
7. **Esquecer de cancelar** o loop ao destruir a cena / sair do match.

---

## 6. Boas práticas

- **Uma política explícita:** max tentativas + backoff com teto + o que acontece ao desistir.  
- **UI honesta:** “Reconectando (2/5)…” ≠ “seu turno”.  
- **Ordem sagrada:** Connect → Auth → snapshot → liberar jogadas da partida.  
- **Conservador no buraco:** não envie intenções até estar sincronizado.  
- **Alinhe com o backend:** endpoint/evento de snapshot pós-reconnect; o cliente não inventa a mesa.  
- **Separe** “canal vivo” de “partida sincronizada” — os dois precisam estar ok para jogar.

---

## 7. Resumo da aula

- Detectar queda (3.5) é o começo; **sobreviver** exige política automática.  
- Reconnect automático ainda é Connect + Auth — não um atalho mágico.  
- **Backoff + limite** de tentativas protege cliente, servidor e bateria.  
- Durante o buraco: **não minta** o estado; descarte ou segure no máximo uma intenção.  
- Ao voltar: **snapshot** no `MatchState`, depois redesenhar a view, depois liberar jogadas.  
- `Ready` do tubo ≠ mesa confiável até reconciliar.

---

## 8. Exercício

Cenário: partida em andamento, sessão em `Ready`, `MatchState` com sua mão `[c1, c2, c3]` e turno seu. A Wi‑Fi cai. O jogador clica em `c2` **duas vezes** enquanto a UI mostra “reconectando…”. O cliente tenta reconectar com backoff.

Responda:

1. Com a política **descartar**, o que acontece com esses dois cliques? O `MatchState` local muda nesse momento?  
2. Liste a sequência mínima de passos (estados + ações) desde a queda até o jogador poder enviar `PlayCard` de novo com mesa confiável. Inclua Auth e snapshot.  
3. Por que esperar ~1 s, depois ~2 s, depois ~4 s entre tentativas é melhor do que tentar a cada 100 ms? Cite pelo menos dois motivos.  
4. Se após AuthOk o cliente **não** pedir snapshot e só esperar o próximo `CardPlayed` do oponente, qual risco concreto para a mão `[c1, c2, c3]`?

---

## 9. Resposta do exercício

**1. Cliques com política descartar**

Os dois cliques **não** viram `PlayCard` (e não entram em fila). O `MatchState` local **não muda** nesse momento — a mão continua `[c1, c2, c3]`. A UI só avisa que está reconectando / sem canal.

**2. Sequência mínima até jogar de novo**

1. Queda → `Disconnected` (zera autenticação efetiva para envio; bloqueia ações).  
2. Entra em `Reconnecting` / loop com backoff (tentativa N).  
3. `Connect` ok → `Connected` → Auth → `AuthOk` → canal pode ir a `Ready`.  
4. Pedir / receber snapshot `MatchState` → `Replace` no estado local → view redesenha → `IsMatchSynced = true`.  
5. Só então liberar envio de `PlayCard` com mesa confiável.

**3. Backoff vs retry a cada 100 ms**

Motivos válidos (qualquer dois): não satura CPU/bateria; não martela o servidor (pode parecer ataque / rate limit); enquanto a rede está morta, tentar mais rápido **não** recupera mais cedo de forma útil; com espera crescente você dá tempo da rede voltar sem spam.

**4. Risco sem snapshot**

Durante o buraco o oponente (ou o servidor) pode ter mudado a mesa — cartas jogadas, turno trocado, mão alterada. Sem snapshot, o cliente continua com `[c1, c2, c3]` e aplica um `CardPlayed` **em cima de estado furado**. Resultado: mão/campo “quase certos” (dessincronia), o pior tipo de bug visual/lógico.
