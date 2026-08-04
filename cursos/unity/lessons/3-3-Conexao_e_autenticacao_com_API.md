---
module_number: 3
lesson_in_module: 3
lesson_number: 3-3
lesson_name: Conexão e autenticação com API
captured_date: 2026-07-25
course: unity
---

# Lição 3.3 — Conexão e autenticação com API

**Tópico 3:** Networking e WebSocket
**Objetivo:** Estabelecer conexão com backend
**Pré-requisito:** Lição 3.2 — Biblioteca WebSocket em C#

---

## 1. Introdução

Na 3.2 você montou o “tubo”: `IGameSocket` com Connect / Send / Disconnect / MessageReceived. E já ficou claro: **canal aberto ≠ jogador reconhecido**.

Imagine o fluxo real do card game:

1. O jogador abre o cliente Unity.
2. O socket conecta em `wss://api.seujogo.com/ws` — `IsConnected == true`.
3. Alguém manda `{ "type": "PlayCard", "cardId": "c12" }` na hora.

O servidor responde: *“quem é você?”* — ou pior, aceita a mensagem de um cliente anônimo e o estado fica inconsistente.

O problema desta aula não é “como abrir bytes”. É: **como provar identidade ao backend antes de qualquer intenção de jogo**, e só então considerar a sessão pronta.

**O que vamos aprender:** o fluxo conexão + autenticação (login HTTP → token → WebSocket → confirmação do servidor).

**Por que importa:** em multiplayer, o servidor só confia em quem autenticou. Sem isso, qualquer cliente “conectado” poderia fingir ser outro jogador.

**Onde usa:** bootstrap de rede (`Systems/Network`), tela de login e o momento em que a mesa fica liberada para jogar.

---

## 2. Teoria

### 2.1 Dois estados que parecem iguais (e não são)

| Estado | Significado |
|--------|-------------|
| **Conectado** | O tubo WebSocket está aberto (`IsConnected`) |
| **Autenticado** | O servidor validou quem você é e associou a conexão a um jogador/sessão |

Na 3.1: o servidor é a verdade. Na 3.2: o wrapper só abre o canal. Agora: **só depois da autenticação** o cliente está “pronto para intenções”.

### 2.2 O fluxo típico (intuição primeiro)

Na prática profissional, quase sempre há **duas etapas**:

```text
1) Login (HTTP)     →  usuário/senha (ou OAuth)  →  token (JWT, session id…)
2) Abrir WebSocket  →  apresentar o token
3) Esperar OK       →  servidor confirma auth
4) Só então         →  PlayCard, Draw, etc.
```

Por que HTTP no login? Porque login é request/response pontual (você já conhece isso de APIs REST). O WebSocket entra depois, para o canal contínuo do jogo.

### 2.3 Três jeitos comuns de “apresentar o token”

O backend define o contrato. Os padrões mais usados:

1. **Query na URL** — `wss://.../ws?token=eyJ...`  
   Simples; token pode aparecer em logs de proxy (cuidado).

2. **Header no handshake** — `Authorization: Bearer ...`  
   Limpo em APIs nativas; no WebGL pode ser limitado (lembra da 3.2: plataforma importa).

3. **Primeira mensagem após conectar** — conecta “nu”, envia `{ "type": "Auth", "token": "..." }`, espera `{ "type": "AuthOk" }`  
   Flexível e comum em jogos; encaixa bem no seu `SendAsync` + `MessageReceived`.

Para o card game Unity, o padrão **mensagem Auth** costuma ser o mais didático e portável: o wrapper continua genérico; o protocolo de auth fica numa camada acima.

### 2.4 Onde isso mora na arquitetura

```text
Systems
  └── Network
        ├── GameSocket      (IGameSocket — o tubo)
        └── SessionAuth     (login + token + “estamos autenticados?”)
```

- `GameSocket` — conectado ou não  
- `SessionAuth` — autenticado ou não; guarda o token; dispara “sessão pronta”

A mesa / `CardProxy` / input **só enviam PlayCard** quando a sessão está autenticada — não quando o socket “só abriu”.

### 2.5 “Sessão pronta” como conceito

Pense num flag mental:

```text
CanSendGameActions = IsConnected && IsAuthenticated
```

Sem isso, você repete o erro da 3.2 em escala de produto: canal aberto tratado como “já posso jogar”.

Nesta aula **não** entramos em parse tipado completo de todas as mensagens (3.4) nem em reconnect automático (3.5/3.7). Foco: **entrar no servidor de forma reconhecida**.

---

## 3. Exemplos simples

### Exemplo A — Login HTTP (conceito)

```csharp
// Educacional — não é cliente de produção
public async Task<string> LoginAsync(string user, string password)
{
    // POST /auth/login  →  { "token": "..." }
    // Em Go/TS você já fez isso; em Unity costuma ser UnityWebRequest ou HttpClient
    var token = await CallLoginApiAsync(user, password);
    return token;
}
```

O ponto: o token nasce **fora** do WebSocket.

### Exemplo B — Auth por primeira mensagem

```csharp
public async Task AuthenticateSessionAsync(IGameSocket socket, string token)
{
    await socket.ConnectAsync("wss://api.exemplo.com/ws");

    // Ainda string bruta; tipagem rica na 3.4
    await socket.SendAsync(
        "{\"type\":\"Auth\",\"token\":\"" + token + "\"}");

    // Na prática: esperar MessageReceived com type AuthOk
    // (aqui só ilustramos a intenção do protocolo)
}
```

### Exemplo C — Guardar antes de jogar

```csharp
public bool CanPlayCard => _socket.IsConnected && _isAuthenticated;

async void OnPlayClicked(string cardId)
{
    if (!CanPlayCard)
    {
        Debug.Log("Sessão ainda não autenticada");
        return;
    }

    await _socket.SendAsync(
        "{\"type\":\"PlayCard\",\"cardId\":\"" + cardId + "\"}");
}
```

Mesma ideia da 3.1: clique ≠ verdade; e agora: **clique sem auth ≠ intenção válida para o servidor**.

---

## 4. Casos extremos

- **Token expirado no meio da partida:** socket ainda aberto, mas o servidor rejeita ações. Autenticado “de verdade” depende do backend, não só do flag local.
- **Connect ok, Auth falha:** canal existe, sessão não. UI deve voltar ao login / mostrar erro — não liberar a mesa.
- **AuthOk atrasado:** se você enviar `PlayCard` antes do `AuthOk`, corre condição de corrida. Espere a confirmação.
- **WebGL + header Authorization:** o handshake pode não permitir o mesmo header do Editor. Por isso muitos jogos preferem auth por mensagem ou query acordada com o backend.
- **Reconectar:** novo socket quase sempre exige **reautenticar** (detalhe fino nas aulas de resiliência).

---

## 5. Erros comuns

1. **Tratar `IsConnected` como “pode jogar”** — o erro que a 3.2 já apontou; aqui ele vira bug de segurança/UX.
2. **Embutir usuário/senha no WebSocket forever** — login pontual via HTTP; no canal contínuo, token/sessão.
3. **Hardcodar token no Prefab / Inspector de produção** — ok para mock de estudo; péssimo para build real.
4. **Autenticar dentro do `CardProxy`** — auth é do sistema de sessão, não da carta.
5. **Ignorar resposta `AuthFail`** — conectar e “torcer” não basta; trate rejeição.

---

## 6. Boas práticas

- **Separe tubo (`IGameSocket`) de sessão (`IsAuthenticated` / token)**
- **Alinhe o contrato com o backend** (query vs header vs mensagem Auth) *antes* de codificar a mesa
- **Só liberar UI de jogo após AuthOk**
- **Não logar o token completo** em builds compartilhados
- **Um fluxo claro:** Login → Connect → Auth → Ready → intenções de jogo

---

## 7. Resumo

- Conectar abre o canal; autenticar prova identidade.
- Fluxo usual: login HTTP → token → WebSocket → confirmação do servidor.
- Token pode ir na URL, no header ou na primeira mensagem — o backend manda no contrato.
- `CanSendGameActions = conectado && autenticado`.
- JSON tipado amplo e reconexão ficam para as próximas aulas.

---

## 8. Exercício

Você está no bootstrap de rede do card game. O backend combinou:

- `POST /auth/login` devolve `{ "token": "..." }`
- Depois do WebSocket abrir, o cliente envia `{ "type": "Auth", "token": "..." }`
- O servidor responde `{ "type": "AuthOk" }` ou `{ "type": "AuthFail", "reason": "..." }`

Responda em texto (sem projeto Unity completo):

1. Liste, em ordem, os passos desde “jogador digitou senha” até “mesa pode enviar `PlayCard`”.
2. Por que `IsConnected == true` **ainda não** basta nesse fluxo?
3. Onde você colocaria a responsabilidade de “estamos autenticados?” — no `NativeGameSocket` (implementação do `IGameSocket`) ou numa camada de sessão acima? Por quê?
4. O cliente recebe `AuthFail` com reason `token_expired`. O socket ainda está aberto. O que a UI / sessão deve fazer (em alto nível), e o que **não** deve fazer?

---

## 9. Resposta do exercício

**1. Passos em ordem**

1. Jogador informa usuário/senha.
2. Cliente chama `POST /auth/login` e recebe `{ "token": "..." }`.
3. Cliente abre o WebSocket (`ConnectAsync`).
4. Cliente envia `{ "type": "Auth", "token": "..." }`.
5. Cliente espera `{ "type": "AuthOk" }`.
6. Sessão marca `IsAuthenticated = true` (e só então a mesa pode enviar `PlayCard`).

**2. Por que `IsConnected == true` não basta**

Porque isso só diz que o **tubo** está aberto. Ainda não houve validação de identidade pelo servidor. Sem `AuthOk`, enviar `PlayCard` é misturar “conectado” com “pronto para jogar”.

**3. Onde fica “estamos autenticados?”**

Na **camada de sessão acima** do `IGameSocket` (ex.: `SessionAuth`), não no `NativeGameSocket`. O socket é transporte (bytes / Connect / Send). Auth é protocolo de sessão (token, AuthOk/AuthFail, liberar a mesa). Misturar os dois impede trocar implementação (WebGL) e polui o wrapper.

**4. `AuthFail` com `token_expired` (socket ainda aberto)**

**Deve:** marcar sessão como não autenticada; informar o jogador; pedir novo login (ou refresh de token); opcionalmente desconectar o socket limpo.

**Não deve:** liberar a mesa; continuar enviando `PlayCard`; fingir que `IsConnected` resolve o problema.

---

## 10. Perguntas e respostas da sessão

### 10.1 Exemplo concreto: socket vs sessão auth

Fluxo de uma partida:

1. **Login (HTTP)** — ainda sem socket:

```text
POST https://api.meu-jogo.com/login
{ "username": "ana", "password": "..." }

→ { "accessToken": "eyJhbGciOi..." }
```

2. **Abre o canal (transporte)** — `IsConnected = true`, mas ainda **não** é sessão de jogo:

```text
ConnectAsync("wss://api.meu-jogo.com/ws")
→ WebSocket State = Open
```

O cabo existe. O servidor ainda **não** amarrou esse cabo à jogadora Ana.

3. **Auth (padrão mensagem)** — prova a identidade:

```text
Cliente → { "type": "Auth", "token": "eyJhbGciOi..." }
Servidor → { "type": "AuthOk", "playerId": "p1", "matchId": "m42" }
```

Agora: `IsAuthenticated = true`. Esse socket = Ana na partida `m42`.

4. **Só então jogar:**

```text
Cliente → { "type": "PlayCard", "cardId": "c12" }
Servidor → { "type": "CardPlayed", ... }
```

Se no passo 3 viesse `AuthFail`, o socket poderia até continuar aberto (`IsConnected`), mas **não** haveria sessão (`IsAuthenticated = false`) — e o cliente não deveria mandar `PlayCard`.

**Resumo:** o socket é o **canal**; a sessão auth é o **“este canal é a Ana na partida m42”**.

### 10.2 Duas classes C#: transporte vs sessão

**Só socket (`IsConnected`):**

```csharp
public class GameWebSocketClient : IGameSocket
{
    private ClientWebSocket _ws = new ClientWebSocket();

    public bool IsConnected =>
        _ws.State == WebSocketState.Open;

    public async Task ConnectAsync(string url)
    {
        await _ws.ConnectAsync(new Uri(url), CancellationToken.None);
        // Canal aberto. Ainda NÃO sabemos quem é o jogador.
    }

    public async Task SendTextAsync(string text) { /* SendAsync... */ }
    public async Task<string> ReceiveTextAsync() { /* ReceiveAsync... */ return ""; }
    public async Task CloseAsync() { /* CloseAsync... */ }
}
```

**Socket + sessão auth (`IsConnected` e `IsAuthenticated`):**

```csharp
public class AuthenticatedGameSession // ~ SessionAuth da aula
{
    private readonly IGameSocket _socket;
    public bool IsConnected => _socket.IsConnected;
    public bool IsAuthenticated { get; private set; }

    public AuthenticatedGameSession(IGameSocket socket) => _socket = socket;

    public async Task ConnectAndAuthAsync(string wsUrl, string token)
    {
        IsAuthenticated = false;

        await _socket.ConnectAsync(wsUrl); // transporte

        await _socket.SendTextAsync(
            "{\"type\":\"Auth\",\"token\":\"" + token + "\"}");

        string reply = await _socket.ReceiveTextAsync();

        if (reply.Contains("AuthOk")) // didático; na 3.4 parseia JSON de verdade
            IsAuthenticated = true;
        else
        {
            await _socket.CloseAsync();
            throw new Exception("Auth falhou");
        }
    }
}
```

Diferença: a primeira classe só abre o canal; a segunda **só marca autenticação depois do `AuthOk`**.

### 10.3 Onde fica o loop de recebimento?

O **receive bruto** (ler bytes/texto) fica no **socket**. O **loop de mensagens de jogo** só começa **depois do auth**, na **sessão** (ou no orquestrador que ela dispara).

```csharp
public class AuthenticatedGameSession
{
    private readonly IGameSocket _socket;
    private CancellationTokenSource _cts;
    public bool IsAuthenticated { get; private set; }

    public AuthenticatedGameSession(IGameSocket socket) => _socket = socket;

    public async Task ConnectAndAuthAsync(string wsUrl, string token)
    {
        IsAuthenticated = false;
        await _socket.ConnectAsync(wsUrl);

        await _socket.SendTextAsync(
            "{\"type\":\"Auth\",\"token\":\"" + token + "\"}");

        string reply = await _socket.ReceiveTextAsync(); // receive pontual (auth)
        if (!reply.Contains("AuthOk"))
        {
            await _socket.CloseAsync();
            throw new Exception("Auth falhou");
        }

        IsAuthenticated = true;
        _cts = new CancellationTokenSource();
        _ = RunGameReceiveLoopAsync(_cts.Token); // loop de jogo sobe AQUI
    }

    private async Task RunGameReceiveLoopAsync(CancellationToken ct)
    {
        while (_socket.IsConnected && IsAuthenticated && !ct.IsCancellationRequested)
        {
            string json = await _socket.ReceiveTextAsync(); // usa o socket
            // na 3.4: parsear type e despachar (CardPlayed, etc.)
            HandleGameMessage(json);
        }
    }

    private void HandleGameMessage(string json) { /* depois */ }
}
```

`GameWebSocketClient` = **como** ler; `AuthenticatedGameSession` / `SessionAuth` = **quando** ficar em loop de partida (só com `IsAuthenticated`).

### 10.4 Como quebrar o loop em falha? O `while` gasta CPU?

Não: o `await ReceiveTextAsync()` **suspende** a `Task` até chegar mensagem, fechar o socket ou dar erro. Enquanto espera, **não** gasta CPU em busy-wait. A condição do `while` só é reavaliada **depois** de cada receive (ou cancelamento).

**Como quebrar o loop:**

1. **Cancelar** — sair da partida / logout: `_cts.Cancel()` + `CloseAsync()`.
2. **Fechar o socket** — rede caiu ou auth inválida: `CloseAsync()` → próximo receive falha / `IsConnected` vira false.
3. **Mensagem do servidor** — ex.: `SessionExpired` → `IsAuthenticated = false`, cancelar e fechar.

Padrão com `try/catch/finally`:

```csharp
private async Task RunGameReceiveLoopAsync(CancellationToken ct)
{
    try
    {
        while (_socket.IsConnected && IsAuthenticated && !ct.IsCancellationRequested)
        {
            string json = await _socket.ReceiveTextAsync();
            HandleGameMessage(json);
        }
    }
    catch (OperationCanceledException) { /* saída pedida */ }
    catch (WebSocketException) { /* queda de rede / close */ }
    finally
    {
        IsAuthenticated = false;
        // avisar UI / marcar desconectado (ideia da 3.5)
    }
}
```

### 10.5 Isso não seria polling?

**Não.** Polling seria “tem algo?” a cada X ms / frame. O loop da aula é **espera bloqueante assíncrona**: uma iteração só avança quando `ReceiveAsync` completa (mensagem, close ou erro).

| | Polling | `await ReceiveAsync` |
|--|---------|----------------------|
| Ideia | “Tem algo?” periodicamente | “Me avisa quando chegar” |
| CPU | Acorda e checa várias vezes | Fica **suspenso** até I/O |

Exemplo de polling (o que **não** é o nosso caso):

```csharp
while (true) {
    if (TryGetMessage(out var msg)) Handle(msg);
    await Task.Delay(50); // ficar perguntando
}
```

### 10.6 Continuação prática: Access Auth + `SessionAuth`

Nesta continuação alinhamos a aula ao contrato real **Access Auth**:

| Etapa | Onde | Contrato |
|-------|------|----------|
| Login | HTTP (`HttpAccessClient` concreto, **sem** interface) | `POST /access/login` → `{ token, expiresAt }` |
| Canal | `IGameSocket` | `ConnectAsync` em `GET /ws` |
| Handshake | primeira mensagem WS | `access:handshake` com `{ token }` |
| OK | evento recebido | `access:handshake_succeeded` com `{ playerId }` |
| Jogo | só depois do OK | mensagens de duelo no mesmo socket (sem reenviar token) |
| Refresh | HTTP + reconnect | `POST /access/refresh` → novo token; WS fecha; handshake de novo |

Papéis:

- `HttpAccessClient` — request/response pontual (login/refresh)
- `IGameSocket` — tubo (Connect / Send / Disconnect / `MessageReceived`)
- `SessionAuth` — orquestra o fluxo e só marca `IsAuthenticated` após `handshake_succeeded`; `CanSendGameActions = IsConnected && IsAuthenticated`

Com `MessageReceived` (evento), o “loop” pós-auth é orientado a eventos: o receive bruto continua no socket; a sessão decide **quando** tratar a mensagem como de jogo.

### 10.7 O que significa `using var`?

```csharp
using var content = new StringContent(json, Encoding.UTF8, "application/json");
```

`using var` cria a variável **e agenda `Dispose()` automático** ao sair do escopo (fim do método/bloco), inclusive se houver exceção.

Equivalente explícito:

```csharp
using (var content = new StringContent(...))
{
    // usar content
} // Dispose() aqui
```

### 10.8 O que é `Dispose`? Por que usar?

`Dispose` diz: **“acabei de usar este objeto; libera o que ele segura fora da memória gerenciada.”**

| Tipo de recurso | Exemplos | Quem limpa? |
|-----------------|----------|-------------|
| Gerenciado | objetos, strings, listas | GC |
| Não gerenciado / “caros” | conexão HTTP, arquivo, handle do SO | você via `Dispose` / `using` |

O GC não fecha conexões na hora certa. Classes como `StringContent` e `HttpResponseMessage` implementam `IDisposable` justamente por isso.

Analogia: alugar uma mesa — o GC “limpa o salão eventualmente”; `Dispose` é **devolver a mesa agora**.

No cliente HTTP da sessão, `using var` em `content` e `response` evita acumular conexões/handles a cada login/refresh.

### 10.9 `Dispose` é como o `defer` do Go?

Quase — a comparação correta é:

| Conceito | Papel |
|----------|--------|
| `Dispose()` | o cleanup em si (≈ `Close()` / liberar recurso) |
| `using` / `using var` | o mecanismo que garante chamar esse cleanup (≈ `defer`) |

Em Go, `defer` agenda **qualquer** chamada ao sair da função. Em C#, `using` agenda tipicamente `Dispose()` de um `IDisposable`.

```go
defer resp.Body.Close()
```

```csharp
using var response = await _http.PostAsync(...);
// ao sair → response.Dispose()
```
