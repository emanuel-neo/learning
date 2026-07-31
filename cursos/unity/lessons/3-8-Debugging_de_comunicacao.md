---
module_number: 3
lesson_in_module: 8
lesson_number: 3-8
lesson_name: Debugging de comunicação
captured_date: 2026-07-31
course: unity
---

# Lição 3.8 — Debugging de comunicação

**Tópico 3:** Networking e WebSocket  
**Objetivo:** Inspecionar mensagens WebSocket  
**Pré-requisito:** Lição 3.7 — Resiliência e reconexão automática

---

## 1. Introdução

Na 3.7, o cliente já **sobrevive** à queda: backoff, limite de tentativas, descartar cliques no buraco, snapshot depois do Auth. Em teoria a mesa volta sincronizada.

Na prática, o bug chega assim: o jogador diz “joguei a carta e nada aconteceu”. Você olha o Console e vê… silêncio. Ou pior: três linhas `Debug.Log("ok")` que não dizem se o `PlayCard` saiu, se o servidor respondeu `CardPlayed`, se o `type` veio errado, ou se a mensagem caiu no buraco entre `Ready` e `IsMatchSynced = false`.

Sem inspeção, você fica adivinhando. Com inspeção, você **vê o tráfego**: o que saiu, o que entrou, em que ordem, com qual `type`.

**O que vamos aprender:** como inspecionar mensagens WebSocket no cliente — um rastro legível (direção, tipo, momento) em cima do que você já tem (socket, codec, sessão).

**Por que importa:** no multiplayer, “não funciona” quase sempre é contrato, ordem ou estado — não “a Unity quebrou”. Quem debuga rede olha mensagens, não chute.

**Onde usa:** carta que não some, Auth que “quase” funciona, reconnect que volta `Ready` sem snapshot, dessincronia de mão, alinhamento com o time de backend.

---

## 2. Teoria

### 2.1 O que você já tem (e o que falta)

| Camada | O que faz | O que ainda não faz bem |
|--------|-----------|-------------------------|
| Socket / sessão / codec | Conecta, autentica, serializa, sincroniza | Quando falha, o Console não conta a história |
| Reconnect + snapshot (3.7) | Recupera o canal e a mesa | Sem rastro, você não sabe se o snapshot **pediu** / **chegou** |
| **Esta aula** | Tornar o tráfego **visível e filtrável** | — |

Canal vivo ≠ mensagens certas. `Ready` ≠ `PlayCard` enviado. Snapshot pedido ≠ snapshot aplicado.

### 2.2 Intuição: o balcão e o carimbo

Pense num correio entre você e o servidor. Cada envelope tem carimbo:

- **saiu** ou **entrou**  
- **tipo** (`PlayCard`, `CardPlayed`, `MatchState`…)  
- **hora** (ordem dos eventos)  
- **trecho do conteúdo** (sem colar o token inteiro no log)

Debugging de comunicação é ter esse carimbo **sempre** — não só quando o bug aparece. Sem carimbo, você discute com o backend no escuro.

### 2.3 O que inspecionar (mínimo útil)

Para cada mensagem, registre pelo menos:

| Campo | Por quê |
|-------|---------|
| **Direção** | `Out` (cliente → servidor) vs `In` (servidor → cliente) |
| **`type`** | É o que o codec/roteador usa — o “assunto” do envelope |
| **Momento** | Relógio ou contador — ordem importa mais que o texto bonito |
| **Estado da sessão** | `Connecting` / `Ready` / `Reconnecting` — contexto do envio |
| **Payload resumido** | IDs relevantes (`cardId`, `turn`), **não** o JSON inteiro se for enorme |
| **Erros de parse** | JSON inválido ou `type` desconhecido — isso é bug de contrato |

Isso já resolve a maior parte dos “não aconteceu nada”.

### 2.4 Onde colocar o rastro (sem bagunçar a arquitetura)

Não espalhe `Debug.Log` dentro do `CardProxy` nem no meio do `MatchState`.

Um lugar limpo:

```text
Systems/Network
  ├── GameSocket          ← bytes / texto cru (opcional log baixo)
  ├── MessageCodec        ← serializa / desserializa
  ├── MessageTrace        ← carimba In/Out + type + resumo
  ├── Session             ← estados, Auth, reconnect
  └── MatchState          ← só aplica estado; não “debuga rede”
```

Fluxo mental:

```text
UI clica → Session.SendPlayCard
  → Codec.Serialize → Trace.Out("PlayCard", ...) → Socket.Send

Socket recebe texto
  → Trace.In(raw ou type) → Codec.Deserialize → roteia por type → MatchState / Auth
```

O **trace** observa; não decide regras do jogo.

### 2.5 Níveis de visibilidade

| Nível | O que mostra | Quando usar |
|-------|--------------|-------------|
| **Resumo** | `Out PlayCard card=c2` / `In CardPlayed` | Dia a dia, MVP |
| **Payload curto** | campos principais do JSON | Contrato suspeito |
| **Raw** | string completa (cuidado com token) | Só em desenvolvimento, filtro ligado |

Em produção / build de teste com outras pessoas: **nunca** logar token, senha ou payload completo com dados sensíveis. Mascarar: `token=***`.

### 2.6 Ferramentas além do Console

Para o curso, o Console da Unity + um `MessageTrace` bastam.

Complementos (só noção):

- **WebGL no browser:** aba Network / WS mostra frames — útil para ver se o binário/texto saiu do cliente.  
- **Backend logs:** o espelho do outro lado — “cliente diz que enviou; servidor diz que não recebeu”.  
- Wireshark etc.: fora do foco agora.

O hábito profissional: **mesmo formato** de log nos dois lados (`type` + ids), para cruzar conversas.

### 2.7 Debugging ≠ “print até achar”

Bom rastro responde perguntas concretas:

1. O `PlayCard` **saiu**?  
2. Em que **estado** da sessão?  
3. Chegou **alguma** resposta (`CardPlayed`, erro, nada)?  
4. O `type` bate com o contrato?  
5. Depois do reconnect, houve `RequestMatchState` / `MatchState`?

Se a resposta for “não sei”, o rastro ainda está fraco.

---

## 3. Exemplos simples

### Exemplo A — Entrada de rastro (ideia)

```csharp
public enum MessageDirection { In, Out }

public class TraceEntry
{
    public MessageDirection Direction;
    public string Type;       // "PlayCard", "CardPlayed", "?"
    public string Summary;    // "cardId=c2"
    public string SessionState; // "Ready"
    public float Time;        // Time.realtimeSinceStartup
}
```

Educational only: modelo do carimbo, não um sistema completo.

### Exemplo B — Trace no envio e no recebimento

```csharp
public class MessageTrace
{
    public bool Enabled = true;

    public void Log(MessageDirection dir, string type, string summary, string sessionState)
    {
        if (!Enabled) return;
        // Console da Unity — uma linha legível
        UnityEngine.Debug.Log(
            $"[WS {dir}] t={UnityEngine.Time.realtimeSinceStartup:0.00} " +
            $"state={sessionState} type={type} {summary}");
    }
}
```

Uso mental na sessão:

```csharp
// ao enviar
string json = codec.SerializePlayCard(cardId);
trace.Log(MessageDirection.Out, "PlayCard", $"cardId={cardId}", State.ToString());
await socket.SendAsync(json, ct);

// ao receber (depois de ler o type do envelope)
trace.Log(MessageDirection.In, type, Summarize(payload), State.ToString());
```

### Exemplo C — Parse que falhou (o bug invisível)

```csharp
try
{
    var envelope = codec.Deserialize(raw);
    trace.Log(MessageDirection.In, envelope.Type, Summarize(envelope), State.ToString());
    Route(envelope);
}
catch (Exception ex)
{
    trace.Log(MessageDirection.In, "?", $"PARSE_FAIL len={raw?.Length} err={ex.Message}", State.ToString());
    // não engolir em silêncio
}
```

Sem essa linha, JSON quebrado vira “o servidor não mandou nada”.

### Exemplo D — Filtro por tipo (quando o log vira chuva)

```csharp
// só interessa combate e sync, não ping
bool Interesting(string type) =>
    type is "PlayCard" or "CardPlayed" or "TurnChanged"
         or "MatchState" or "Auth" or "AuthOk" or "AuthFail";
```

No reconnect, filtre mentalmente: sequência deve mostrar Connect/Auth… e depois pedido/resposta de snapshot — senão a 3.7 ficou pela metade.

---

## 4. Casos extremos

- **Mensagem sem `type`:** trace marca `?` e você trata como contrato quebrado — não “ignora e segue”.  
- **Dois `PlayCard` Out e zero `CardPlayed` In:** problema no servidor, na validação, ou no roteamento — não na Hierarchy.  
- **`CardPlayed` In sem `PlayCard` Out seu:** oponente ou servidor agiu; o rastro prova que não foi “eco” do seu clique.  
- **Log no Update a cada frame:** mata performance e esconde o sinal no ruído — trace é por **mensagem**, não por frame.  
- **Token no raw log:** vazamento em printscreen / log compartilhado — mascarar sempre.  
- **Ordem invertida no Console:** threads/async — use timestamp; não confie só na ordem visual se houver vários logs misturados.  
- **WebGL vs Editor:** falha só num dos dois — compare o mesmo rastro nos dois ambientes.

---

## 5. Erros comuns

1. **Só logar “conectado”** — não prova que Auth ou `PlayCard` aconteceram.  
2. **`Debug.Log(json)` em todo lugar** — bagunça arquitetura e vaza segredo.  
3. **Não logar falha de parse** — o pior silêncio.  
4. **Debugar pela Hierarchy** (“a carta não moveu”) sem olhar o tráfego — trata sintoma, não causa.  
5. **Esquecer direção** — não saber se o problema é envio ou recebimento.  
6. **Rastro só no feliz** — ligue o trace também em `Reconnecting`, `AuthFail`, disconnect.

---

## 6. Boas práticas

- **Uma linha por mensagem**, formato estável: fácil de colar no Discord com o backend.  
- **`type` primeiro** na leitura humana.  
- **Ligar/desligar** o trace (flag) — barulho zero quando não precisa.  
- **Resumo > raw** no dia a dia; raw só sob demanda.  
- **Cruzar com estado da sessão** e com `IsMatchSynced` quando o bug for pós-reconnect.  
- **Alinhar nomes** com o contrato (`PlayCard` igual nos dois lados).

---

## 7. Resumo da aula

- Multiplayer se debuga olhando **mensagens**, não só a tela.  
- Rastro mínimo: direção, `type`, momento, estado da sessão, resumo seguro.  
- Coloque o trace **perto do codec/sessão**, não na view da carta.  
- Parse que falha precisa aparecer no log.  
- Depois da 3.7, o rastro também prova se o **snapshot** foi pedido e aplicado.

---

## 8. Exercício

Cenário: partida em `Ready`, `IsMatchSynced = true`. O jogador clica em `c2`. Na tela, a carta **não** sai da mão. O `MatchState` local continua com `[c1, c2, c3]`. Com a política da 3.6/3.7, isso pode ser normal (intenção sem confirmação) — ou o `PlayCard` nunca saiu, ou o `CardPlayed` nunca entrou, ou o `type` veio errado.

Você liga o `MessageTrace` e reproduz o clique **uma vez**.

Responda:

1. Quais **duas** linhas de rastro (direção + `type` + resumo) você espera ver no caminho feliz (clique válido aceito pelo servidor)?  
2. Se o Console mostra só `Out PlayCard cardId=c2` e **nada** de `In` nos próximos segundos, onde você investiga primeiro: Hierarchy/`CardProxy`, ou contrato/servidor/roteamento? Por quê?  
3. Por que logar o **estado da sessão** junto com a mensagem ajuda a distinguir “não enviei porque estava `Reconnecting`” de “enviei e o servidor ignorou”?  
4. O backend manda um JSON válido **sem** campo `type`. O que o trace deve registrar, e o que **não** deve acontecer em silêncio?

---

## 9. Resposta do exercício

**1. Caminho feliz — duas linhas esperadas**

- `Out PlayCard cardId=c2` (cliente enviou a intenção)  
- `In CardPlayed …` com resumo ligando a `c2` (servidor confirmou; aí sim o `MatchState` muda)

Ordem: primeiro Out, depois In. Sem o In, a mão local continuar `[c1, c2, c3]` ainda é coerente com a política conservadora.

**2. Só Out, nenhum In**

Investigue primeiro **contrato / servidor / roteamento** (e se a mensagem chegou do outro lado). O `Out` prova que o cliente enviou; a Hierarchy/`CardProxy` só reflete o `MatchState`, que só muda com confirmação. Mexer na carta na tela sem olhar o tráfego trata o sintoma.

**3. Estado da sessão no log**

- Se não há `Out` e o estado era `Reconnecting` / `Disconnected` → o cliente **bloqueou** o envio (política do buraco).  
- Se há `Out` com `state=Ready` e nenhum `In` correspondente → o envio saiu; o problema está depois (rede, servidor, parse, roteamento).

Sem o estado no carimbo, esses dois casos parecem o mesmo “não aconteceu nada”.

**4. JSON sem `type`**

O trace deve registrar algo como `In type=?` (ou `MISSING_TYPE` / falha de contrato), com resumo seguro. **Não** deve engolir em silêncio nem rotear como mensagem válida — contrato quebrado precisa aparecer no log.
