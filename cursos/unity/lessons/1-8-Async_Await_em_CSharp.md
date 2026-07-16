---
module_number: 1
lesson_in_module: 8
lesson_number: 1-8
lesson_name: Async/Await em C#
captured_date: 2026-07-16
course: unity
---

# Lição 1.8 — Async/Await em C#

**Tópico 1:** Fundamentos de C# para Programadores  
**Objetivo:** Trabalhar com operações assíncronas para WebSocket  
**Pré-requisito:** Lição 1.7 — Tratamento de exceções

---

## 1. Introdução

Na aula passada você aprendeu a capturar e lançar erros com `try`/`catch`/`finally` — inclusive na “borda” da rede (JSON inválido, mensagem estranha). Agora entra a peça que falta antes do Unity e do WebSocket: **como não travar o programa enquanto espera o servidor**.

Nesta aula você vai aprender:

- A diferença entre código **síncrono** e **assíncrono**
- O que são `Task` e `Task<T>`
- Como usar `async` e `await`
- Como exceções se comportam em métodos assíncronos (eco da 1.7)
- Padrões seguros para I/O (conexão, envio, espera de mensagem)

**Por que importa?** No card game multiplayer, quase toda comunicação com o backend é I/O: conectar, autenticar, enviar jogada, esperar resposta. Se isso for síncrono e “bloquear”, a UI congela e o jogo parece morto.

**Onde usa no projeto?** Cliente WebSocket (Tópico 3): conectar, receber mensagens, reconectar — tudo assíncrono. Unity também exige cuidado para não bloquear a thread principal; o fundamento começa aqui, em C# puro.

---

## 2. Teoria

### 2.1 O problema

Código síncrono espera até terminar:

```csharp
string json = DownloadMessage(); // trava aqui até o servidor responder
Process(json);
```

Enquanto espera, **nada mais roda** nesse fluxo. Em jogo, isso é péssimo: animação para, clique não responde, tela “congela”.

Assíncrono significa: **iniciar a operação e continuar quando o resultado chegar**, sem segurar a thread à toa.

### 2.2 Comparação rápida com o que você já conhece

| Conceito | TypeScript / JS | Go (ideia) | C# |
|----------|-----------------|------------|-----|
| Operação futura | `Promise` | canal / retorno depois | `Task` / `Task<T>` |
| Esperar resultado | `await` | `<-ch` / sync wait | `await` |
| Função async | `async function` | goroutine + sync | `async` method |

A sintaxe `async`/`await` do C# é bem parecida com a do TypeScript. A diferença principal: em C# o tipo de retorno costuma ser **`Task`** ou **`Task<T>`**, não a Promise “solta”.

### 2.3 `Task` e `Task<T>`

- **`Task`** — operação assíncrona **sem** valor de retorno (como `Promise<void>`)
- **`Task<T>`** — operação que **produz** um valor `T` (como `Promise<T>`)

```csharp
Task ConnectAsync();           // só completa (sucesso/falha)
Task<string> ReceiveAsync();   // completa e devolve uma string
```

Por convenção, métodos assíncronos terminam com o sufixo **`Async`**.

### 2.4 `async` e `await`

- **`async`** marca o método: “aqui dentro posso usar `await`”
- **`await`** espera a `Task` **sem bloquear** a thread da forma antiga (`Task.Wait()` / `.Result`)

```csharp
async Task<string> FetchCardNameAsync(string id)
{
    // simula I/O (rede, disco, etc.)
    await Task.Delay(500); // “espera” 500ms de forma assíncrona
    return $"Carta-{id}";
}
```

Fluxo mental:

1. Chama `FetchCardNameAsync("c1")` → recebe uma `Task<string>`
2. Em algum ponto: `string name = await FetchCardNameAsync("c1");`
3. Enquanto a task não completa, o método **libera** o controle; quando completa, continua com o valor (ou com a exceção)

### 2.5 Assíncrono encadeado

Um método async quase sempre **propaga** async para cima:

```csharp
async Task PlayTurnAsync()
{
    string msg = await ReceiveAsync();
    await SendAsync("ACK:" + msg);
}
```

Quem chama `PlayTurnAsync` também usa `await` (ou trata a `Task`). Não “desça” para síncrono no meio (`Wait`/`Result`) — isso é fonte clássica de travamento.

### 2.6 Exceções + async (ponte com a 1.7)

Exceções em métodos `async` **ainda sobem**, mas “dentro” da `Task`. Com `await`, o `try`/`catch` funciona de forma natural:

```csharp
try
{
    string data = await ReceiveAsync();
}
catch (InvalidOperationException ex)
{
    Console.WriteLine($"Falha na rede: {ex.Message}");
}
```

Ou seja: a disciplina da aula 1.7 continua válida — só muda **quando** o erro aparece (ao completar a task).

### 2.7 `async Task` vs `async void`

| Forma | Uso |
|-------|-----|
| `async Task` / `async Task<T>` | padrão — quem chama pode `await` e capturar erro |
| `async void` | quase só para handlers de evento; **não dá** para `await`; exceções são mais difíceis de tratar |

Para o nosso curso: **prefira sempre `Task`/`Task<T>`**.

---

## 3. Exemplos simples

### Exemplo 1 — Esperar sem “travar o pensamento”

```csharp
async Task DemoDelayAsync()
{
    Console.WriteLine("Conectando...");
    await Task.Delay(1000); // simula latência de rede
    Console.WriteLine("Conectado.");
}
```

`Task.Delay` é o “timer assíncrono” — útil para simular rede nas aulas.

### Exemplo 2 — Retornar um valor

```csharp
async Task<int> DrawCountFromServerAsync()
{
    await Task.Delay(200);
    return 5; // servidor diz: compre 5
}

async Task TurnStartAsync()
{
    int draws = await DrawCountFromServerAsync();
    Console.WriteLine($"Comprar {draws} cartas");
}
```

### Exemplo 3 — Várias operações em sequência

```csharp
async Task LoginAndJoinAsync(string token)
{
    await ConnectAsync();
    await AuthenticateAsync(token);
    await JoinMatchAsync();
    Console.WriteLine("Entrou na partida.");
}
```

Cada etapa só começa depois da anterior — padrão típico de handshake WebSocket.

### Exemplo 4 — Exceção assíncrona (eco da 1.7)

```csharp
async Task<string> ReceiveOrFailAsync(bool fail)
{
    await Task.Delay(100);
    if (fail)
        throw new InvalidOperationException("Conexão perdida.");
    return "{\"type\":\"turn_start\"}";
}

async Task SafeReceiveAsync()
{
    try
    {
        string msg = await ReceiveOrFailAsync(true);
        Console.WriteLine(msg);
    }
    catch (InvalidOperationException ex)
    {
        Console.WriteLine(ex.Message); // "Conexão perdida."
    }
}
```

### Exemplo 5 — Método “entry point” async

Em app de console moderno:

```csharp
class Program
{
    static async Task Main()
    {
        await DemoDelayAsync();
    }
}
```

`Main` pode ser `async Task` — assim você não precisa de `.Wait()` no topo.

---

## 4. Casos de borda

**`.Result` e `.Wait()`**  
Forçam espera síncrona. Em UI/Unity isso pode **travar** ou até **deadlock**. Prefira `await` de ponta a ponta.

**Fire-and-forget**  
Chamar um método async **sem** `await` e ignorar a `Task`:

```csharp
_ = SendAsync("ping"); // inicia e “esquece”
```

Às vezes é intencional; o risco é **perder a exceção**. Se importar o erro, `await` ou trate a task.

**Cancelamento**  
Operações longas (reconexão, download) podem usar `CancellationToken` — conceito importante depois no WebSocket. Nesta aula, saiba que existe; não precisa dominar ainda.

**Várias tasks em paralelo**  
`Task.WhenAll` espera várias de uma vez. Útil depois; por enquanto foque em sequência com `await`.

**Exceção depois do `await`**  
Se a task falhou, o `await` **relança** a exceção no ponto do `await` — por isso o `try`/`catch` ao redor do `await` funciona.

---

## 5. Erros comuns

1. **Esquecer `await`** — a task começa, mas você segue como se já tivesse o resultado (ou ignora a falha).
2. **Usar `.Result` / `.Wait()`** — “resolve” o async virando sync e reintroduz travamento.
3. **`async void` por hábito** — dificulta teste e tratamento de erro.
4. **Método `async` sem `await`** — o compilador avisa; muitas vezes o método não precisava ser async.
5. **Tratar async como “thread nova mágica”** — async é sobretudo para **esperar I/O** sem bloquear, não para paralelismo CPU pesado.

---

## 6. Boas práticas

- **Sufixo `Async`** nos métodos assíncronos (`ConnectAsync`, `SendAsync`).
- **Retorne `Task`/`Task<T>`**, não `void`.
- **Propague `await`** até a borda da aplicação (`Main`, handler de mensagem).
- **Combine com a 1.7:** `try`/`catch` em torno dos `await` na borda da rede.
- **Simule I/O com `Task.Delay`** enquanto estuda; depois troca por chamadas reais de WebSocket.
- **Não misture** validação de regras do jogo com espera de rede no mesmo “bolo” — rede na borda, regras no miolo (mesma ideia da aula de exceções).

---

## 7. Resumo

- Síncrono espera e segura; assíncrono espera **sem** travar o fluxo da aplicação
- `Task` / `Task<T>` representam trabalho em andamento
- `async` + `await` são a forma idiomática em C# (parecida com TypeScript)
- Exceções com `await` se capturam com `try`/`catch` como na 1.7
- Evite `.Result`, `.Wait()` e `async void`
- Esse é o alicerce do cliente WebSocket do card game

---

## 8. Exercício

Em C# puro (sem Unity), modele um **cliente de mensagens** bem simples, só com async:

1. Classe `CardMessage` com `Type` (`string`) e `Payload` (`string`).
2. Classe `FakeGameServer` com:
   - `async Task ConnectAsync()` — imprime `"Conectando..."`, `await Task.Delay(300)`, imprime `"Conectado."`
   - `async Task<CardMessage> WaitMessageAsync()` — `await Task.Delay(200)`, retorna uma mensagem com `Type = "draw"` e `Payload = "2"`
   - `async Task SendAsync(CardMessage message)` — se `message` for `null`, lance `ArgumentNullException`; senão `await Task.Delay(100)` e imprima `Type` e `Payload`
3. Classe `GameClient` com:
   - `async Task RunHandshakeAsync()` — chama `ConnectAsync`, depois `WaitMessageAsync`, depois responde com `SendAsync` de um `CardMessage` com `Type = "ack"` e o mesmo `Payload` recebido
   - Se qualquer etapa falhar, capture a exceção e imprima a mensagem (use `try`/`catch`)
4. No `Main` (`async Task Main`): instancie servidor + cliente e `await client.RunHandshakeAsync()`.

Use só o conteúdo desta aula (+ classes/exceções das anteriores). Não precisa de WebSocket de verdade.

---

## 9. Resposta do Exercício

```csharp
using System;
using System.Threading.Tasks;

class CardMessage
{
    public string Type { get; set; }
    public string Payload { get; set; }
}

class FakeGameServer
{
    public async Task ConnectAsync()
    {
        Console.WriteLine("Conectando...");
        await Task.Delay(300);
        Console.WriteLine("Conectado.");
    }

    public async Task<CardMessage> WaitMessageAsync()
    {
        await Task.Delay(200);
        return new CardMessage { Type = "draw", Payload = "2" };
    }

    public async Task SendAsync(CardMessage message)
    {
        if (message == null)
            throw new ArgumentNullException(nameof(message));

        await Task.Delay(100);
        Console.WriteLine($"Enviado: {message.Type} / {message.Payload}");
    }
}

class GameClient
{
    private readonly FakeGameServer server;

    public GameClient(FakeGameServer server)
    {
        this.server = server;
    }

    public async Task RunHandshakeAsync()
    {
        try
        {
            await server.ConnectAsync();

            CardMessage incoming = await server.WaitMessageAsync();

            CardMessage ack = new CardMessage
            {
                Type = "ack",
                Payload = incoming.Payload
            };

            await server.SendAsync(ack);
        }
        catch (Exception ex)
        {
            Console.WriteLine(ex.Message);
        }
    }
}

class Program
{
    static async Task Main()
    {
        FakeGameServer server = new FakeGameServer();
        GameClient client = new GameClient(server);

        await client.RunHandshakeAsync();
    }
}
```

**Saída esperada:**

```
Conectando...
Conectado.
Enviado: ack / 2
```

**Pontos-chave da solução:**

- Cada etapa do handshake usa `await` em sequência (conectar → receber → enviar)
- `SendAsync` valida `null` com `ArgumentNullException` (eco da 1.7)
- `RunHandshakeAsync` envolve o fluxo em `try`/`catch` para capturar falhas na borda
- `Main` é `async Task` e propaga `await` até o entry point — sem `.Wait()` ou `.Result`
