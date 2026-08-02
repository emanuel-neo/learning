---
module_number: 3
lesson_in_module: 2
lesson_number: 3-2
lesson_name: Biblioteca WebSocket em C#
captured_date: 2026-07-25
course: unity
---

# Lição 3.2 — Biblioteca WebSocket em C#

**Tópico 3:** Networking e WebSocket
**Objetivo:** Integrar cliente WebSocket no Unity
**Pré-requisito:** Lição 3.1 — Conceitos de networking e WebSocket

---

## 1. Introdução

Na 3.1 você já sabe *o que* o canal faz: cliente envia intenção, servidor empurra eventos, verdade fica no backend. Falta a peça prática: **como o Unity abre e mantém esse canal em C#**.

Imagine: o jogador clica numa carta. Seu `PlayerIntentInput` (aula 2.7) detecta o clique. Você sabe que precisa mandar algo tipo `{ "type": "PlayCard", ... }` pelo WebSocket.

Aí aparece o problema: se você espalhar `ClientWebSocket` direto no script da carta, no da mesa e no do UI…

- cada um tenta conectar do seu jeito
- o `Update` trava esperando rede
- no WebGL a API nativa some e o jogo quebra

**O que vamos aprender:** como encapsular o cliente WebSocket atrás de uma interface simples (`IGameSocket`), com um loop assíncrono de recebimento — sem misturar rede com proxy de carta.

**Por que importa:** profissionais isolam I/O de rede. O resto do jogo só fala "conecte / envie / desconecte".

**Onde usa:** base de todo o Tópico 3 (auth, mensagens, reconexão).

---

## 2. Teoria

### 2.1 O problema concreto

Na Unity, rede **não pode** bloquear o frame. Conectar e receber mensagens são operações longas → entram com `async`/`await` (aula 1.8).

O .NET traz `System.Net.WebSockets.ClientWebSocket`: abre `ws://` / `wss://`, envia/recebe bytes, fecha.

Mas a API crua é verbosa (buffers, `WebSocketReceiveResult`, estados). Por isso usamos um **wrapper**.

### 2.2 Duas camadas

| Camada | Responsabilidade |
|--------|------------------|
| **Biblioteca / `ClientWebSocket`** | Bytes, estados da conexão, low-level |
| **Seu wrapper (`IGameSocket`)** | `ConnectAsync`, `SendAsync`, `DisconnectAsync`, evento "chegou texto" |

O jogo (mesa, UI, input) **só** conhece o wrapper.

### 2.3 Contrato mínimo

```csharp
public interface IGameSocket
{
    bool IsConnected { get; }
    Task ConnectAsync(string url);
    Task SendAsync(string message);
    Task DisconnectAsync();
    event Action<string> MessageReceived;
}
```

- `IsConnected` — canal aberto? (ainda **não** é "está autenticado"; isso é 3.3)
- `MessageReceived` — texto chegou; quem escuta decide o que fazer (JSON fica para 3.4)

### 2.4 Loop de receive

Depois de conectar, alguém precisa **ficar escutando**:

```text
enquanto conectado:
  await ReceiveAsync(buffer)
  juntar pedaços até mensagem completa
  disparar MessageReceived(texto)
```

Esse loop vive no wrapper, **não** no `Update` da carta. O `Update` só reage a eventos já recebidos.

### 2.5 WebGL vs nativo (alerta cedo)

| Plataforma | Situação típica |
|------------|-----------------|
| Editor / Windows / etc. | `ClientWebSocket` costuma funcionar |
| **WebGL** | API nativa muitas vezes **indisponível**; usa-se bridge JS / lib específica |

Por isso a interface: amanhã você troca a implementação (`NativeGameSocket` vs `WebGlGameSocket`) sem reescrever a mesa.

### 2.6 Onde isso mora na Hierarchy

Rede não é carta. Padrão mental (como empties da 2.2):

```text
Systems
  └── Network
        └── GameSocket (MonoBehaviour que segura o IGameSocket)
```

`CardProxy` continua visual. Networking é sistema.

Nesta aula **não** entramos em token/login (3.3) nem em parse de JSON (3.4) — só o "tubo" e o envelope.

---

## 3. Exemplos simples

### Exemplo A — Esqueleto do wrapper (conceitual)

```csharp
public class NativeGameSocket : IGameSocket
{
    private ClientWebSocket _ws = new ClientWebSocket();
    private CancellationTokenSource _cts;

    public bool IsConnected =>
        _ws.State == WebSocketState.Open;

    public event Action<string> MessageReceived;

    public async Task ConnectAsync(string url)
    {
        _cts = new CancellationTokenSource();
        await _ws.ConnectAsync(new Uri(url), _cts.Token);
        _ = ReceiveLoopAsync(_cts.Token); // dispara o loop, não espera no Connect
    }

    public async Task SendAsync(string message)
    {
        var bytes = Encoding.UTF8.GetBytes(message);
        await _ws.SendAsync(
            new ArraySegment<byte>(bytes),
            WebSocketMessageType.Text,
            endOfMessage: true,
            _cts.Token);
    }

    // ReceiveLoopAsync / DisconnectAsync: omitidos de propósito (foco no contrato)
}
```

### Exemplo B — Quem usa no jogo

```csharp
// Em algum bootstrap / NetworkManager — NÃO no CardProxy
_socket.MessageReceived += OnMessage;

async void OnPlayClicked()
{
    // Ainda é string bruta; contrato tipado vem na 3.4
    await _socket.SendAsync("{\"type\":\"PlayCard\",\"cardId\":\"c12\"}");
}

void OnMessage(string raw)
{
    Debug.Log($"Servidor disse: {raw}");
}
```

Repare: a carta não cria `ClientWebSocket`. Ela (ou o input) pede ao sistema de rede.

---

## 4. Casos extremos

- **Mensagem fragmentada:** um JSON grande pode chegar em vários `ReceiveAsync`. O loop precisa juntar até `EndOfMessage`.
- **Fechar no meio do receive:** cancelar o `CancellationToken` e tratar `OperationCanceledException` / estado `Aborted`.
- **Conectar duas vezes:** sem guarda, você sobe dois loops. Antes de reconectar, desconecte e limpe o CTS.
- **WebGL no Editor:** testar só no Editor não prova build WebGL — a implementação pode ser outra.

---

## 5. Erros comuns

1. **Chamar rede no `Update` de forma síncrona** → frame freeze. Use async + eventos.
2. **`ClientWebSocket` dentro do Prefab da carta** → N conexões, N loops. Um socket por sessão de jogo.
3. **Confundir "conectado" com "autenticado"** → canal aberto ≠ servidor te reconhece (próxima aula).
4. **Ignorar WebGL cedo** → surpresa no build. A interface existe justamente para isso.
5. **Parsear JSON no meio do receive loop** → misture responsabilidades; o loop só entrega string (ou bytes).

---

## 6. Boas práticas

- **Uma interface, implementações por plataforma**
- **Um dono do socket** (objeto `Systems/Network`)
- **Cancelamento explícito** ao sair da cena / fechar app
- **Logs curtos** no desenvolvimento (`Connected`, `Message length=…`) — sem spam por frame
- **Não bloquear:** `ConnectAsync` sobe o loop e retorna; quem precisa esperar confirmação espera um evento de protocolo (aulas seguintes)

---

## 7. Resumo

- `ClientWebSocket` é a ferramenta low-level; o jogo fala com um **wrapper**.
- `IGameSocket` isola Connect / Send / Disconnect / MessageReceived.
- Receive roda em **loop assíncrono**, fora do `Update`.
- WebGL pode exigir outra implementação — por isso a interface.
- Auth e JSON tipado vêm nas aulas 3.3 e 3.4.

---

## 8. Exercício

Você está montando o bootstrap de rede do card game. Responda em texto (sem projeto Unity completo):

1. Escreva a interface `IGameSocket` com os quatro membros essenciais desta aula e, em uma frase cada, o que cada um faz.
2. Por que `CardProxy` **não** deve implementar `IGameSocket` nem criar `ClientWebSocket`?
3. O build alvo inclui **WebGL**. Que decisão de arquitetura desta aula reduz o risco de reescrever a mesa inteira depois?
4. O canal acabou de abrir (`IsConnected == true`), mas o servidor ainda não validou o jogador. Isso é suficiente para enviar `PlayCard`? Por quê? (use só o que vimos até aqui + a 3.1)

---

## 9. Resposta do exercício

**1. Interface `IGameSocket`**

```csharp
public interface IGameSocket
{
    bool IsConnected { get; }
    Task ConnectAsync(string url);
    Task SendAsync(string message);
    Task DisconnectAsync();
    event Action<string> MessageReceived;
}
```

- `IsConnected` — indica se o canal WebSocket está aberto.
- `ConnectAsync` — abre a conexão com a URL (`ws://` / `wss://`).
- `SendAsync` — envia uma mensagem de texto pelo canal.
- `DisconnectAsync` — fecha a conexão e encerra o loop de receive.
- `MessageReceived` — avisa o resto do jogo quando chega texto do servidor.

(Os quatro membros "essenciais" eram Connect / Send / Disconnect / MessageReceived; `IsConnected` completa o contrato mínimo da aula.)

**2. Por que `CardProxy` não implementa isso**

`CardProxy` é camada **visual** (Transform, Renderer, Prefab). Rede é um **sistema de sessão**: um socket, um loop de receive. Se cada carta criar `ClientWebSocket`, você multiplica conexões, mistura responsabilidades e quebra o modelo "servidor = verdade / cliente = apresentação".

**3. WebGL**

Programar contra `IGameSocket` (e não contra `ClientWebSocket` direto na mesa). No WebGL você troca a implementação (`WebGlGameSocket` via bridge JS, etc.) sem reescrever input, proxies nem UI.

**4. `IsConnected == true` basta para `PlayCard`?**

**Não.** Canal aberto ≠ jogador autenticado/autorizado. `IsConnected` só diz que o tubo existe. Na 3.1, jogada válida depende do servidor validar; auth entra na 3.3. Enviar `PlayCard` só porque o socket abriu é misturar "conectado" com "pronto para jogar".

---

## 10. Revisão no chat (2026-08-02)

Conteúdo didático extraído da sessão de revisão desta aula.

### 10.1 `GameWebSocketClient` (implementação simplificada)

O jogo só conhece `IGameSocket`. A implementação segura o `ClientWebSocket` e o loop de receive.

- `ConnectAsync` abre o tubo e **dispara** o loop (não espera o loop terminar).
- `SendAsync` empurra texto.
- O loop junta pedaços até `EndOfMessage` e dispara `MessageReceived`.
- `DisconnectAsync` cancela o `CancellationToken` e fecha.

```csharp
namespace Assets.Network
{
    using System;
    using System.Net.WebSockets;
    using System.Text;
    using System.Threading;
    using System.Threading.Tasks;

    public class GameWebSocketClient : IGameSocket
    {
        private ClientWebSocket _ws;
        private CancellationTokenSource _cts;

        public bool IsConnected =>
            _ws != null && _ws.State == WebSocketState.Open;

        public event Action<string> MessageReceived;

        public async Task ConnectAsync(string url)
        {
            // Evita dois loops se Connect for chamado de novo
            if (IsConnected)
                await DisconnectAsync();

            _ws = new ClientWebSocket();
            _cts = new CancellationTokenSource();

            await _ws.ConnectAsync(new Uri(url), _cts.Token);

            // Dispara o loop e NÃO espera ele terminar aqui
            _ = ReceiveLoopAsync(_cts.Token);
        }

        public async Task SendAsync(string message)
        {
            if (!IsConnected)
                throw new InvalidOperationException("Socket is not connected.");

            byte[] bytes = Encoding.UTF8.GetBytes(message);

            await _ws.SendAsync(
                new ArraySegment<byte>(bytes),
                WebSocketMessageType.Text,
                endOfMessage: true,
                _cts.Token);
        }

        public async Task DisconnectAsync()
        {
            // Avisa o loop para parar
            _cts?.Cancel();

            if (_ws != null &&
                (_ws.State == WebSocketState.Open ||
                 _ws.State == WebSocketState.CloseReceived))
            {
                try
                {
                    await _ws.CloseAsync(
                        WebSocketCloseStatus.NormalClosure,
                        "client disconnect",
                        CancellationToken.None);
                }
                catch
                {
                    // Em estudo: fechar pode falhar se a conexão já caiu
                }
            }

            _ws?.Dispose();
            _cts?.Dispose();
            _ws = null;
            _cts = null;
        }

        private async Task ReceiveLoopAsync(CancellationToken token)
        {
            // Buffer pequeno de propósito — mensagens grandes chegam em pedaços
            var buffer = new byte[1024];
            var message = new StringBuilder();

            try
            {
                while (!token.IsCancellationRequested && IsConnected)
                {
                    WebSocketReceiveResult result = await _ws.ReceiveAsync(
                        new ArraySegment<byte>(buffer),
                        token);

                    // Servidor pediu fechamento
                    if (result.MessageType == WebSocketMessageType.Close)
                    {
                        await DisconnectAsync();
                        break;
                    }

                    // Junta o pedaço de texto
                    message.Append(Encoding.UTF8.GetString(buffer, 0, result.Count));

                    // Só dispara quando a mensagem está completa
                    if (result.EndOfMessage)
                    {
                        string text = message.ToString();
                        message.Clear();

                        // Entrega string crua — parse JSON é aula 3.4
                        MessageReceived?.Invoke(text);
                    }
                }
            }
            catch (OperationCanceledException)
            {
                // Cancelamento esperado no Disconnect
            }
            catch (WebSocketException)
            {
                // Conexão caiu no meio do receive
            }
        }
    }
}
```

Mapeamento com a aula:

| Parte | Papel |
|--------|--------|
| `IsConnected` | canal aberto — ainda **não** é “autenticado” |
| `ConnectAsync` | abre e sobe o loop com `_ = ReceiveLoopAsync(...)` |
| `ReceiveLoopAsync` | junta fragmentos até `EndOfMessage`, depois dispara o evento |
| `MessageReceived` | o resto do jogo só escuta string |
| `DisconnectAsync` | cancela o CTS e fecha limpo |

Uso mínimo:

```csharp
IGameSocket socket = new GameWebSocketClient();

socket.MessageReceived += raw =>
{
    // Ainda é string bruta — tipagem vem na 3.4
    UnityEngine.Debug.Log($"Recebido: {raw}");
};

await socket.ConnectAsync("ws://localhost:8080/game");
await socket.SendAsync("{\"type\":\"Ping\"}");
await socket.DisconnectAsync();
```

Pontos que o esqueleto da aula omitia e esta versão deixa explícitos: guarda contra segundo connect, montagem de mensagem fragmentada e cancelamento no disconnect.

### 10.2 Como funciona `public event Action<string> MessageReceived`

`MessageReceived` é um **evento**: um ponto de notificação onde outros objetos se **inscrevem** para serem avisados quando chega uma mensagem.

```csharp
public event Action<string> MessageReceived;
```

- `Action<string>` — um método que recebe `string` e não devolve nada (`void`).
- `event` — só a própria classe pode **disparar** o evento; de fora, só dá para **assinar** (`+=`) ou **desassinar** (`-=`).

Quem escuta se registra assim:

```csharp
socket.MessageReceived += OnMessage;

void OnMessage(string raw)
{
    Debug.Log(raw);
}
```

Fluxo:

1. O loop recebe texto do servidor.
2. A classe do socket dispara: `MessageReceived?.Invoke(text);`
3. O `?.` evita erro se ninguém estiver inscrito.
4. Todos os métodos inscritos rodam, um após o outro, recebendo o mesmo `text`.

É o padrão **publicar / assinar**: o socket publica; a mesa, o UI ou o bootstrap assinam — sem o socket conhecer esses objetos.

Por que `event` e não só `Action`? Sem `event`, alguém de fora poderia fazer `socket.MessageReceived = null` e apagar todos os ouvintes. Com `event`, de fora só existem `+=` e `-=`.

Ligação com a aula: o wrapper só entrega string. Quem faz `+=` decide o que fazer (log, fila, depois parse JSON na 3.4). Rede não precisa saber de carta nem de UI.
