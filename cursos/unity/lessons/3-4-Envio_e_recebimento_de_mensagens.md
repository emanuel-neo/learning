---
module_number: 3
lesson_in_module: 4
lesson_number: 3-4
lesson_name: Envio e recebimento de mensagens
captured_date: 2026-07-26
course: unity
---

# Lição 3.4 — Envio e recebimento de mensagens

**Tópico 3:** Networking e WebSocket  
**Objetivo:** Serializar e desserializar JSON  
**Pré-requisito:** Lição 3.3 — Conexão e autenticação com API

---

## 1. Introdução

Na 3.3, o fluxo de auth ficou assim (didático):

```csharp
await _socket.SendTextAsync(
    "{\"type\":\"Auth\",\"token\":\"" + token + "\"}");

string reply = await _socket.ReceiveTextAsync();
if (reply.Contains("AuthOk"))
    IsAuthenticated = true;
```

Funciona no exemplo. Quebra no jogo real.

Imagine: o token veio com aspas, ou o servidor mandou `AuthOkay` / `AuthOk` dentro de outro campo, ou chegou `{"type":"CardPlayed",...}` e o código ainda procura `"AuthOk"` no texto. Você não tem um objeto — tem uma string que “parece” JSON.

O problema desta aula não é “abrir o socket de novo”. É: **como transformar intenções e eventos em JSON confiável (e de volta)**, para a sessão despachar pelo `type` sem adivinhar pelo meio da string.

**O que vamos aprender:** serializar (objeto → JSON) e desserializar (JSON → objeto) no caminho do `IGameSocket`.

**Por que importa:** profissionais tratam o contrato de mensagens como dados tipados. Colagem de string e `Contains` viram bugs silenciosos em multiplayer.

**Onde usa:** Auth, PlayCard, CardPlayed, Draw — tudo que entra e sai pelo WebSocket depois que a sessão está pronta.

---

## 2. Teoria

### 2.1 O que você já tem (e o que falta)

| Camada | O que faz | O que ainda não faz |
|--------|-----------|---------------------|
| `IGameSocket` (3.2) | Envia/recebe **texto** | Não entende `PlayCard` vs `AuthOk` |
| Sessão auth (3.3) | Conecta + autentica | Ainda olha string “no olho” |
| **Esta aula** | JSON ↔ objetos C# | — |

O socket continua burro de propósito: só transporta string. A inteligência do protocolo fica **acima** — na sessão / no roteador de mensagens.

### 2.2 Intuição: duas direções

Pense no que você já faz em Go/TypeScript:

| Direção | Nome | Ideia |
|---------|------|--------|
| Objeto → texto JSON | **Serializar** | “Empacotar” para mandar pelo tubo |
| Texto JSON → objeto | **Desserializar** | “Desempacotar” o que chegou |

```text
PlayCardIntent { cardId = "c12" }
        │  serializar
        ▼
{ "type": "PlayCard", "cardId": "c12" }   ← string no SendAsync
        │  rede
        ▼
{ "type": "CardPlayed", "cardId": "c12", "owner": "p1" }
        │  desserializar
        ▼
CardPlayedEvent { ... }  → UI / mesa aplica
```

Na 3.1: intenção ≠ estado confirmado. Agora isso vira **dois formatos de mensagem**, não dois `Contains` diferentes.

### 2.3 Envelope com `type` (contrato)

Quase todo jogo usa um **envelope**: um campo comum (`type` ou `event`) + payload.

```text
{ "type": "PlayCard", "cardId": "c12", "target": "slot3" }
{ "type": "CardPlayed", "cardId": "c12", "owner": "p1" }
{ "type": "AuthOk", "playerId": "p1" }
```

Fluxo de recebimento:

1. Chega string no `MessageReceived` / loop da sessão  
2. Desserializa o suficiente para ler `type`  
3. Desserializa de novo (ou o payload) no tipo certo  
4. Despacha: AuthOk → sessão; CardPlayed → mesa; etc.

Nesta aula o foco é o passo 2–3 (JSON). Roteamento fino e sync de estado entram depois (3.6).

### 2.4 Por que não colar string?

```csharp
// Frágil
"{\"type\":\"Auth\",\"token\":\"" + token + "\"}"
```

- Aspas / escape no token quebram o JSON  
- Campos novos = editar várias concatenações  
- `Contains("AuthOk")` aceita falso positivo  

Serializar a partir de um objeto evita isso: a biblioteca escapa caracteres e monta o JSON válido.

### 2.5 Onde isso mora na arquitetura

```text
Systems/Network
  ├── GameSocket          (IGameSocket — texto puro)
  ├── SessionAuth         (conectado + autenticado)
  └── MessageCodec        (Serialize / Deserialize)  ← foco desta aula
```

Input / `CardProxy` **não** montam JSON na mão. Pedem: “envie esta intenção”; a camada de rede serializa.

Em Unity, ferramentas comuns: `JsonUtility` (built-in, com limites) ou bibliotecas tipo Newtonsoft / `System.Text.Json` (conforme plataforma). O conceito é o mesmo: **objeto ↔ string**. Os exemplos abaixo são educacionais.

---

## 3. Exemplos simples

### Exemplo A — Tipos de mensagem (envio)

```csharp
// Educacional — ilustra o contrato, não um cliente de produção
[Serializable]
public class PlayCardMessage
{
    public string type = "PlayCard";
    public string cardId;
    public string target;
}

public string SerializePlayCard(string cardId, string target)
{
    var msg = new PlayCardMessage
    {
        cardId = cardId,
        target = target
    };
    return JsonUtility.ToJson(msg);
    // Resultado: {"type":"PlayCard","cardId":"c12","target":"slot3"}
}
```

Uso na sessão (depois de `CanSendGameActions`):

```csharp
string json = SerializePlayCard("c12", "slot3");
await _socket.SendAsync(json);
```

### Exemplo B — Ler o `type` ao receber

```csharp
[Serializable]
public class MessageHeader
{
    public string type;
}

public void OnMessageReceived(string json)
{
    var header = JsonUtility.FromJson<MessageHeader>(json);

    if (header.type == "AuthOk")
    {
        // marcar autenticado (ideia da 3.3 — agora com parse de verdade)
    }
    else if (header.type == "CardPlayed")
    {
        // depois: FromJson<CardPlayedMessage>(json) e atualizar mesa
    }
}
```

Em vez de `reply.Contains("AuthOk")`, você compara **campo tipado**.

### Exemplo C — Auth com objeto (substitui a colagem da 3.3)

```csharp
[Serializable]
public class AuthMessage
{
    public string type = "Auth";
    public string token;
}

string json = JsonUtility.ToJson(new AuthMessage { token = accessToken });
await _socket.SendAsync(json);
```

Mesmo fluxo da 3.3; só muda **como** o JSON nasce.

---

## 4. Casos extremos

- **JSON inválido / truncado:** desserializar pode falhar ou devolver objeto “vazio”. Trate erro; não assuma que toda string do socket é mensagem válida.  
- **`type` desconhecido:** ignore com log ou enfileire — não derrube a sessão por um evento novo do backend.  
- **Campos opcionais / ausentes:** string vira `null` ou `""`; números viram `0`. Valide o que o contrato exige.  
- **Limites do `JsonUtility`:** não lida bem com `Dictionary`, polimorfismo rico ou propriedades sem `[Serializable]`. Para contratos complexos, o time costuma escolher outra lib — o *conceito* serialize/deserialize continua.  
- **Mensagem grande / fragmentada:** o wrapper (3.2) deve juntar frames até a mensagem completa **antes** de desserializar. JSON pela metade não parseia.

---

## 5. Erros comuns

1. **Continuar com `+` e `Contains`** — volta o bug que esta aula elimina.  
2. **Serializar dentro do `CardProxy`** — proxy visualiza; codec/rede empacota.  
3. **Confundir intenção e evento** — `PlayCard` (cliente→servidor) ≠ `CardPlayed` (servidor→clientes). Tipos separados.  
4. **Assumir ordem de campos ou texto exato** — parseie campos; não dependa de espaços ou ordem no JSON.  
5. **Tratar falha de parse como “desconectado”** — parse ruim ≠ socket fechado; trate como mensagem inválida.

---

## 6. Boas práticas

- **Um tipo C# por mensagem de contrato** (ou envelope + payload) alinhado com o backend  
- **Sempre serializar a partir de objeto** no envio  
- **Ler `type` primeiro**, depois o payload específico  
- **Manter o socket só com string** — codec na camada de rede/sessão  
- **Combinar nomes de campos com o backend** (`cardId` vs `card_id`) *antes* de integrar a mesa  

---

## 7. Resumo

- Serializar = objeto → JSON; desserializar = JSON → objeto.  
- O `IGameSocket` continua transportando texto; o codec entende o protocolo.  
- Envelope com `type` permite despachar AuthOk, PlayCard, CardPlayed sem `Contains`.  
- Colagem de string e busca por substring são frágeis; objetos + parser resolvem escape e contrato.  
- Eventos de conexão/reconnect e sync de estado ficam para as próximas aulas.

---

## 8. Exercício

O backend do card game combinou estas mensagens (JSON):

**Cliente → servidor**

- `{ "type": "Auth", "token": "..." }`  
- `{ "type": "PlayCard", "cardId": "...", "target": "..." }`  

**Servidor → cliente**

- `{ "type": "AuthOk", "playerId": "..." }`  
- `{ "type": "AuthFail", "reason": "..." }`  
- `{ "type": "CardPlayed", "cardId": "...", "owner": "..." }`  

A sessão já tem `IGameSocket` e, após AuthOk, um loop que chama `OnRawMessage(string json)`.

Responda em texto (sem projeto Unity completo):

1. Por que `if (json.Contains("AuthOk"))` é insuficiente quando também podem chegar `AuthFail` e `CardPlayed`?  
2. Descreva o fluxo (passos) de **enviar** um `PlayCard` a partir de `cardId` + `target` até o `SendAsync` — incluindo serialização.  
3. Descreva o fluxo de **receber** uma string no loop até decidir se é `AuthOk`, `AuthFail` ou `CardPlayed`.  
4. Onde você colocaria a responsabilidade “JSON ↔ objeto”: no `NativeGameSocket`, no `CardProxy`, ou numa camada tipo `MessageCodec` / sessão? Por quê?

---

## 9. Resposta do exercício

**1. Por que `Contains("AuthOk")` é insuficiente**

Porque procura substring no texto bruto, não o campo `type`. Pode dar falso positivo (ex.: outro campo contendo a palavra), não distingue bem `AuthFail` de outras mensagens, e não entrega `playerId`, `reason`, `cardId` tipados. Com várias mensagens no canal, você precisa ler o envelope (`type`) e só então o payload.

**2. Fluxo de envio de `PlayCard`**

1. Com `CanSendGameActions` verdadeiro, montar um objeto (ex.: `PlayCardMessage` com `type`, `cardId`, `target`).  
2. **Serializar** o objeto → string JSON (`ToJson` / equivalente).  
3. Chamar `SendAsync(json)` no `IGameSocket`.  
4. Não colar string na mão; não montar JSON no `CardProxy`.

**3. Fluxo de recebimento**

1. O loop / `MessageReceived` entrega a string completa.  
2. **Desserializar** um header mínimo (`MessageHeader` com `type`).  
3. Conforme `type`:  
   - `AuthOk` → desserializar payload (`playerId`) e marcar autenticado;  
   - `AuthFail` → ler `reason`, não autenticar / avisar UI;  
   - `CardPlayed` → desserializar (`cardId`, `owner`) e encaminhar à mesa.  
4. `type` desconhecido → log/ignorar, sem derrubar a sessão.

**4. Onde fica “JSON ↔ objeto”**

Na camada **`MessageCodec` / sessão** (acima do socket, fora do `CardProxy`).  
- `NativeGameSocket` só transporta texto.  
- `CardProxy` só representa a carta na cena.  
- Codec/sessão conhecem o contrato e fazem serialize/deserialize.
