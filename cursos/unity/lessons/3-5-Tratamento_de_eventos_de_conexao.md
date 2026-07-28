---
module_number: 3
lesson_in_module: 5
lesson_number: 3-5
lesson_name: Tratamento de eventos de conexão
captured_date: 2026-07-28
course: unity
---

# Lição 3.5 — Tratamento de eventos de conexão

**Tópico 3:** Networking e WebSocket  
**Objetivo:** Lidar com connect / disconnect / reconnect  
**Pré-requisito:** Lição 3.4 — Envio e recebimento de mensagens

---

## 1. Introdução

Na 3.4, a sessão já sabe **empacotar e despachar JSON** pelo `type`. O tubo (`IGameSocket`) carrega texto; o codec entende o protocolo.

Agora imagine a partida em andamento. O jogador joga uma carta, o `PlayCard` foi serializado e enviado. Meio segundo depois a Wi‑Fi cai. O socket fecha. O `CardProxy` ainda está na mesa. A UI ainda mostra “seu turno”. O próximo `SendAsync`… falha — ou pior: o código **ainda acha que está autenticado** e tenta mandar ações num canal morto.

O problema desta aula não é “como montar o JSON de novo”. É: **como a sessão fica sabendo que o tubo abriu, fechou ou precisa ser tentado de novo** — e o que fazer com `CanSendGameActions`, a UI e o estado mental do cliente quando isso acontece.

**O que vamos aprender:** eventos e estados de conexão (conectado, desconectado, erro) e como reagir a eles de forma explícita.

**Por que importa:** em multiplayer, queda de rede é normal. Profissionais modelam a conexão como **máquina de estados + eventos**, não como um boolean `conectado = true` esquecido depois do login.

**Onde usa:** banner “reconectando…”, bloquear jogadas sem canal, limpar sessão quando o socket morre, preparar o terreno para reconexão (detalhe fino na 3.7).

---

## 2. Teoria

### 2.1 O que você já tem (e o que falta)

| Camada | O que faz | O que ainda não faz bem |
|--------|-----------|-------------------------|
| `IGameSocket` (3.2) | Connect / Send / Disconnect / receive | Não “grita” para cima quando o tubo morre |
| Sessão auth (3.3) | Conectado ≠ autenticado | Pode ficar autenticada com socket morto |
| Codec (3.4) | JSON ↔ objetos | Não sabe se o canal ainda existe |
| **Esta aula** | Eventos + estados de conexão | — |

Na 3.3: **conectado ≠ autenticado**. Aqui entra o complemento: **autenticado ≠ canal vivo**. Se o socket cai, a autenticação da sessão anterior deixa de valer para *enviar* ações — até você reconectar e (quase sempre) autenticar de novo.

### 2.2 Intuição: o cabo e a luz

Pense num telefone com cabo:

1. Você **liga** (connect) → luz verde.  
2. Conversa (mensagens JSON).  
3. Alguém **puxa o cabo** (disconnect / erro de rede) → luz apaga.  
4. Você pode **tentar ligar de novo** (reconnect).

Se a UI continua falando como se o cabo estivesse plugado, o jogador clica e “nada acontece” — ou o cliente enfileira ações fantasmas. O evento de conexão é a **luz**: um sinal explícito para o resto do jogo.

### 2.3 Estados (visão didática)

Não precisa de uma FSM gigante. Quatro estados bastam para o card game:

| Estado | Significado | Pode enviar PlayCard? |
|--------|-------------|------------------------|
| `Disconnected` | Sem socket (ou fechado) | Não |
| `Connecting` | `Connect` em andamento | Não |
| `Connected` | Tubo aberto, **ainda sem** AuthOk | Não (ações de jogo) |
| `Ready` | Tubo aberto **e** autenticado | Sim (`CanSendGameActions`) |

Transições típicas:

```text
Disconnected ──connect──► Connecting ──ok──► Connected ──AuthOk──► Ready
     ▲                         │                  │                   │
     └──────── erro/close ─────┴──── close/erro ──┴──── close/erro ───┘
```

`Ready` → queda de rede → **volta para `Disconnected`** (e zera “autenticado”). Não fique em `Ready` com cabo morto.

### 2.4 Eventos que a camada de rede deve expor

Além de `MessageReceived` (texto JSON), o wrapper / sessão precisa de sinais de **ciclo de vida do canal**:

| Evento | Quando dispara | Reação típica da sessão |
|--------|----------------|-------------------------|
| `Connected` | Handshake do WebSocket ok | Ir para `Connected`; iniciar Auth |
| `Disconnected` | Close limpo ou tubo morto | Ir para `Disconnected`; `IsAuthenticated = false`; avisar UI |
| `ConnectionError` | Falha ao conectar / erro fatal no canal | Ir para `Disconnected` (ou ficar em Connecting→falha); log + UI |
| `Reconnecting` (opcional) | Tentativa de religar começou | UI “reconectando…”; ainda **não** enviar PlayCard |

O `IGameSocket` da 3.2 pode crescer com eventos (ou a sessão observa close/erro do loop de receive). O importante: **alguém acima do texto bruto** precisa ser notificado.

### 2.5 Disconnect vs “mensagem de erro do jogo”

Cuidado para não misturar:

| Tipo | Exemplo | O que fazer |
|------|---------|-------------|
| Evento de **conexão** | Socket fechou, timeout de rede | Estado → `Disconnected`; parar envios |
| Mensagem de **protocolo** | `AuthFail`, `Error` com JSON válido | Canal ainda pode estar aberto; trate pelo `type` (3.4) |

`AuthFail` **não** é automaticamente “desconectou”. Pode ser token expirado **com socket ainda aberto**. Na 3.3: sessão decide; na 3.4: parseia `type`. Aqui: só o **fechamento / falha do tubo** mexe no estado de conexão.

### 2.6 Reconnect (ideia — sem a política completa)

**Reconnect** = voltar ao fluxo: `Connecting` → `Connected` → Auth de novo → `Ready`.

Nesta aula você precisa saber:

1. Detectar que caiu (`Disconnected` / erro).  
2. Bloquear ações de jogo.  
3. Oferecer (ou iniciar) uma nova tentativa de `Connect` + Auth.  
4. Só depois disso liberar `CanSendGameActions`.

**Backoff, quantas tentativas, fila de mensagens durante o buraco** — isso é resiliência fina e fica na **3.7**. Aqui o foco é **não mentir o estado** e **reagir aos eventos**.

### 2.7 Onde mora na arquitetura

```text
Systems/Network
  ├── GameSocket       (texto + sinais Connected/Disconnected/Error)
  ├── SessionAuth      (estados + CanSendGameActions + reação aos eventos)
  └── MessageCodec     (JSON — só com canal vivo e, para jogo, Ready)
```

UI / `CardProxy` **não** abrem socket. Escutam (via sessão ou um “connection status”) se podem jogar ou se devem mostrar “offline”.

---

## 3. Exemplos simples

### Exemplo A — Estados e `CanSendGameActions`

```csharp
// Educacional — ilustra estados, não um cliente de produção
public enum ConnectionState
{
    Disconnected,
    Connecting,
    Connected,
    Ready
}

public class GameSession
{
    public ConnectionState State { get; private set; }
        = ConnectionState.Disconnected;

    public bool CanSendGameActions =>
        State == ConnectionState.Ready;
}
```

Mesma ideia da 3.3 (`CanSendGameActions`), agora amarrada a um estado que **cai** quando o tubo morre.

### Exemplo B — Reagir aos eventos do socket

```csharp
// Educacional
void WireSocketEvents(IGameSocket socket)
{
    socket.Connected += () =>
    {
        State = ConnectionState.Connected;
        // em seguida: enviar Auth (objeto + codec da 3.4)
    };

    socket.Disconnected += () =>
    {
        State = ConnectionState.Disconnected;
        // autenticado deixa de valer para envio
    };

    socket.ConnectionError += (msg) =>
    {
        State = ConnectionState.Disconnected;
        // UI: mostrar falha; logar msg
    };
}
```

Quando o loop de receive da 3.2/3.3 termina porque o socket fechou, isso deve virar `Disconnected` — não um silêncio eterno.

### Exemplo C — Tentativa simples de reconnect (manual)

```csharp
// Educacional — uma tentativa explícita, sem política automática
public async Task ReconnectAsync(string url, string accessToken)
{
    if (State == ConnectionState.Connecting)
        return; // evita clicar duas vezes e abrir dois sockets

    State = ConnectionState.Connecting;

    try
    {
        await _socket.ConnectAsync(url);
        // Connected event → State = Connected
        // depois Auth → AuthOk → State = Ready
        await SendAuthAsync(accessToken);
    }
    catch
    {
        State = ConnectionState.Disconnected;
        throw;
    }
}
```

O jogador (ou um botão “Reconectar”) chama isso. Automação com retry/backoff = 3.7.

### Exemplo D — UI só olha o estado

```text
Ready        → mesa interativa
Connecting / Reconnecting → “Conectando…”
Disconnected → “Sem conexão” + botão Reconectar
Connected    → “Autenticando…” (Auth em voo)
```

Input (2.7) pode continuar lendo tecla — mas a sessão **recusa** `PlayCard` se `!CanSendGameActions`.

---

## 4. Casos extremos

- **Close limpo vs queda brusca:** ambos devem terminar em `Disconnected`. A UI pode diferenciar a mensagem (“saiu” vs “rede caiu”), o estado base é o mesmo.  
- **Erro no meio do Auth:** tubo abriu (`Connected`), Auth falhou ou o socket caiu antes do AuthOk → **não** vá para `Ready`.  
- **Dois Connect ao mesmo tempo:** risco de dois sockets / dois loops de receive. Guarde `Connecting` e ignore novo pedido até terminar.  
- **Mensagem JSON chega depois do close:** ignore ou descarte; não atualize mesa como se a sessão ainda estivesse `Ready`.  
- **Servidor fecha com código/razão:** ainda é evento de conexão; o texto da razão é log/UI, não substitui o `type` das mensagens de jogo.

---

## 5. Erros comuns

1. **Deixar `IsAuthenticated = true` depois do disconnect** — o jogador “joga” no vazio.  
2. **Tratar `AuthFail` como disconnect automático** — às vezes o canal segue aberto; decida de propósito (fechar socket ou só negar auth).  
3. **UI e sessão dessincronizadas** — UI mostra online, sessão já está `Disconnected` (ou o contrário). Uma fonte de verdade: o estado da sessão.  
4. **Reconnect sem novo Auth** — em muitos backends o token de sessão WebSocket morreu com o canal; religar ≠ continuar `Ready`.  
5. **Engolir exceção do `SendAsync` sem mudar estado** — falha de envio pode ser o primeiro sinal de tubo morto; investigue e alinhe com `Disconnected`.

---

## 6. Boas práticas

- **Uma fonte de verdade** para “posso jogar?” → `CanSendGameActions` / estado `Ready`.  
- **Todo close/erro do socket** notifica a sessão (evento ou fim do loop de receive).  
- **Ao desconectar:** zere autenticação efetiva, pare envios de jogo, atualize UI.  
- **Reconnect = Connect + Auth de novo**, não um atalho mágico para `Ready`.  
- **Separe** evento de conexão de mensagem de protocolo (`type` no JSON).  
- Deixe política automática (retry, fila) para a **3.7**; aqui deixe o comportamento **previsível e explícito**.

---

## 7. Resumo

- Conexão é ciclo de vida: abrir, usar, cair, (talvez) religar — não um boolean esquecido.  
- Estados úteis: `Disconnected` → `Connecting` → `Connected` → `Ready`.  
- Autenticado com socket morto **não** pode enviar ações de jogo.  
- Eventos `Connected` / `Disconnected` / `ConnectionError` alimentam a sessão e a UI.  
- `AuthFail` (JSON) ≠ disconnect (tubo); trate cada um no lugar certo.  
- Reconnect manual = novo Connect + Auth; automação rica vem na 3.7.

---

## 8. Exercício

Cenário: partida de card game. A sessão estava em `Ready`. O jogador tinha acabado de enviar um `PlayCard` serializado (3.4). A rede cai; o `IGameSocket` fecha.

Responda em texto (sem projeto Unity completo):

1. Qual deve ser o novo estado da sessão logo após o close? O que acontece com `CanSendGameActions`?  
2. Liste **três** reações concretas que a sessão (ou a UI via sessão) deve ter ao receber `Disconnected` nesse momento.  
3. O servidor, *antes* da queda, tinha enviado um JSON `{"type":"AuthFail","reason":"token_expired"}` com o socket ainda aberto. Isso é o mesmo que um evento `Disconnected`? Por quê?  
4. O jogador clica “Reconectar”. Descreva a sequência de estados até poder jogar de novo (`PlayCard`), incluindo Auth.

---

## 9. Resposta do exercício

**1. Novo estado e `CanSendGameActions`**

Estado → `Disconnected`. `CanSendGameActions` passa a ser **falso** (só é verdadeiro em `Ready`). A sessão não pode continuar como se ainda estivesse autenticada com canal vivo.

**2. Três reações concretas ao `Disconnected`**

Exemplos válidos (qualquer três nesse espírito):

1. Zerar autenticação efetiva / sair de `Ready` (não enviar mais `PlayCard`).  
2. Atualizar a UI (“Sem conexão” / offline; mesa não interativa para ações de rede).  
3. Parar ou cancelar o loop de receive / não processar envios pendentes como se o canal existisse.  
4. (Alternativa) Expor botão ou caminho para reconnect; logar o close.

**3. `AuthFail` ≠ `Disconnected`**

Não. `AuthFail` é **mensagem de protocolo** (JSON com `type`), parseada pelo codec (3.4), com o **socket ainda aberto**. `Disconnected` é **evento de ciclo de vida do canal** (tubo fechou). Você trata `AuthFail` no despacho por `type` (negar auth, avisar UI); só close/erro de rede mexe o estado de conexão para `Disconnected`.

**4. Sequência ao clicar “Reconectar”**

1. `Disconnected` → `Connecting` (inicia `ConnectAsync`).  
2. Handshake ok → `Connected` (tubo aberto, ainda sem AuthOk).  
3. Envia `Auth` (objeto serializado) → aguarda `AuthOk`.  
4. `AuthOk` → `Ready` → `CanSendGameActions` verdadeiro → pode enviar `PlayCard` de novo.

Se Connect ou Auth falhar no meio, volta para `Disconnected` (não pule direto para `Ready`).
