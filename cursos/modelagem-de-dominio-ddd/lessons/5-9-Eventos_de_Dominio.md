---
module_number: 5
lesson_in_module: 9
lesson_number: 5-9
lesson_name: Eventos de Domínio
captured_date: 2026-07-12
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 9: Eventos de Domínio (Domain Events)

**Progresso:** 45/129 aulas · Módulo 5 em andamento  
**Objetivo:** modelar e emitir eventos de domínio.

---

## 1. Introdução

Na aula anterior, você viu **Fábricas**: objetos que encapsulam a criação complexa de agregados para que eles **nasçam válidos**. A fábrica cuida do nascimento; a raiz cuida do ciclo de vida depois.

Hoje entramos em outra peça do modelo: **Eventos de Domínio** (*Domain Events*).

Até aqui, o agregado muda de estado — `reserva.confirmar()`, `pedido.cancelar()` — e o restante do sistema “precisa saber” o que aconteceu. Sem eventos, isso costuma virar acoplamento: a raiz chama serviço de e-mail, notifica estoque, atualiza outro agregado… tudo misturado na mesma operação.

Um **evento de domínio** registra que **algo relevante para o negócio acabou de acontecer**. Ele é um fato imutável, nomeado no passado, e permite que outras partes reajam sem a raiz conhecer cada reação.

**Onde isso será útil:**

- **Desacoplar efeitos colaterais** — confirmação da reserva emite `ReservaConfirmada`; e-mail e fatura reagem fora do agregado
- **Expressar a linguagem ubíqua** — o evento usa o vocabulário do especialista (*“Pedido Cancelado”*, não *“status = 3”*)
- **Coordenar políticas** — políticas que você já estudou podem reagir a eventos
- **Auditoria e linha do tempo** — o histórico do domínio fica explícito

> **Nota:** o Módulo 7 aprofunda Event Storming, sagas e processos longos. Aqui o foco é o **objeto de domínio**: o que é um evento, quando modelá-lo e quem o emite.

---

## 2. Teoria

### O que é um Evento de Domínio?

Um evento de domínio é um **fato significativo que ocorreu no domínio** e que especialistas de negócio reconhecem como importante.

| Característica | Significado |
|---|---|
| **Fato passado** | Já aconteceu — não é pedido, intenção ou comando |
| **Nome no passado** | `PedidoConfirmado`, `PagamentoRecebido`, `IngressoCancelado` |
| **Imutável** | Depois de emitido, o conteúdo não muda |
| **Significado de negócio** | Não é log técnico; é linguagem do domínio |
| **Sem identidade de entidade** | Identifica-se pelo *que* aconteceu, *quando* e *sobre o quê* |

Assinatura conceitual típica:

```
PedidoConfirmado
├── ocorridoEm: instante
├── pedidoId: identidade do agregado
├── clienteId: (se relevante ao fato)
└── total: valor (dados necessários para quem reage)
```

### Evento vs. comando vs. mudança de estado

| Conceito | Pergunta que responde | Tempo verbal |
|---|---|---|
| **Comando** | “O que alguém *quer* que aconteça?” | Imperativo: `ConfirmarPedido` |
| **Mudança no agregado** | “O estado *passou* a ser válido?” | Interno: `pedido.confirmar()` |
| **Evento de domínio** | “O que *acabou* de acontecer e importa?” | Passado: `PedidoConfirmado` |

Fluxo típico:

```
Comando → Agregado aplica regra → Estado muda → Evento é emitido
```

O evento **não substitui** a mudança de estado. Ele **anuncia** que a mudança relevante ocorreu.

### Quem emite o evento?

Na prática de modelagem DDD:

- A **raiz do agregado** (ou a operação que ela executa) é a fonte natural do evento
- A emissão acontece **depois** que as invariantes foram garantidas
- Quem **reage** (política, serviço de aplicação, outro contexto) **não** fica dentro da raiz

```
┌─────────────────────────────────────────┐
│  Raiz: Reserva                          │
│  confirmar()                            │
│    ├── valida pré-condições             │
│    ├── muda estado → Confirmada         │
│    └── registra: ReservaConfirmada      │
└─────────────────────────────────────────┘
              │
              ▼
     [ eventos registrados ]
              │
              ▼
   Reatores externos (políticas, etc.)
```

### Quando modelar um Evento de Domínio?

Modele um evento quando **pelo menos um** destes sinais existir:

1. **Outras partes precisam reagir** sem acoplar a raiz a cada reação
2. **O especialista nomeia o fato** — “quando a reserva é confirmada, disparamos…”
3. **O fato tem valor próprio** — auditoria, integração, linha do tempo do negócio
4. **Quer separar “o que aconteceu” de “o que fazer em seguida”**

Não modele evento para cada alteração trivial de atributo. Evento é para **ocorrências que o domínio considera significativas**.

### O que carregar no evento?

| Incluir | Evitar |
|---|---|
| Identidade do agregado envolvido | Estado completo do agregado “por precaução” |
| Dados necessários para reagir ao fato | Dependências de infraestrutura (e-mail, HTTP) |
| Instantâneo do ocorrido | Mutabilidade ou “versão atualizável” do evento |
| Vocabulário ubíquo | Nomes técnicos genéricos (`EntityUpdated`) |

---

## 3. Exemplos Simples

### Exemplo 1 — Reserva de ingresso

```
Reserva.confirmar()
  → estado: Confirmada
  → emite: ReservaConfirmada {
        reservaId,
        ocorridoEm,
        quantidadeIngressos,
        total
      }
```

Reações possíveis (fora do agregado):

- política de envio de confirmação por e-mail
- atualização de disponibilidade em outro contexto
- registro para relatório

A raiz **não** precisa conhecer esses reatores.

### Exemplo 2 — Pedido de e-commerce

```
Pedido.cancelar(motivo)
  → estado: Cancelado
  → emite: PedidoCancelado {
        pedidoId,
        ocorridoEm,
        motivo,
        itensIds
      }
```

Quem reage: estoque (devolver itens), pagamento (estornar), notificação ao cliente.

### Exemplo 3 — Criação via fábrica

A fábrica cria a reserva válida. Se o **nascimento** for um fato de negócio relevante:

```
FabricaDeReservas.criar(...)
  → Reserva (nova)
  → emite: ReservaCriada { reservaId, ocorridoEm, ... }
```

Nem toda criação precisa de evento — só quando o domínio trata o nascimento como ocorrência significativa.

---

## 4. Casos Limites

**1. Evento sem mudança de estado**  
Às vezes o domínio registra um fato sem alterar o agregado (ex.: `TentativaDePagamentoRecusada`). É raro, mas válido se o especialista trata isso como fato relevante. Não force mudança de estado só para “justificar” o evento.

**2. Vários eventos na mesma operação**  
Uma operação pode emitir mais de um evento (`PedidoConfirmado` + `PagamentoAgendado`). Só faça isso se ambos forem fatos distintos e úteis — não “divida” um fato em pedaços artificiais.

**3. Evento interno vs. integração**  
O evento de domínio expressa o modelo. A mensagem que sai para outro sistema pode ser uma adaptação. Nesta aula, foque no fato de domínio; integração detalhada vem depois.

**4. Reprocessamento / duplicidade**  
Reatores devem tolerar receber o mesmo fato mais de uma vez (idempotência). Isso é preocupação de quem consome, não motivo para tornar o evento mutável.

**5. Evento “tudo aconteceu” genérico**  
`ReservaAtualizada` quase nunca é um bom evento de domínio: não diz o que aconteceu na linguagem do negócio.

---

## 5. Erros Comuns

| Erro | Por que atrapalha | Como evitar |
|---|---|---|
| Nome no presente/imperativo (`ConfirmarPedido`) | Confunde comando com fato | Use passado: `PedidoConfirmado` |
| Emitir antes de validar | Propaga fato falso | Emita só após invariantes ok |
| Raiz chamar e-mail/estoque diretamente | Alto acoplamento | Emita evento; reaja fora |
| Evento para todo `setX` | Ruído, modelo inchado | Só fatos que o negócio nomeia |
| Carregar o agregado inteiro no evento | Acoplamento e fragilidade | Só dados do fato |
| Tratar evento como entidade com ciclo de vida | Conceito errado | Evento é fato imutável |

---

## 6. Boas Práticas

1. **Nomeie com a linguagem ubíqua** — se o especialista não reconhece o nome, revise.
2. **Emita a partir da operação que garante as regras** — tipicamente a raiz.
3. **Separe fato de reação** — política/serviço reagem; a raiz não orquestra tudo.
4. **Seja econômico** — poucos eventos claros valem mais que dezenas genéricos.
5. **Documente o significado** — o que o fato afirma e quem costuma se importar.
6. **Mantenha imutabilidade** — o passado não se reescreve; correções são novos fatos.

---

## 7. Resumo da Aula

- Evento de domínio = **fato significativo que já ocorreu**, em linguagem de negócio, no passado.
- Complementa (não substitui) a mudança de estado do agregado.
- A **raiz** registra o evento após garantir invariantes; **reatores** ficam de fora.
- Serve para desacoplar, comunicar e tornar explícita a linha do tempo do domínio.
- Modele só ocorrências que o negócio realmente reconhece — não cada alteração técnica.

---

## 8. Exercício

No domínio de **reservas de ingresso** (o mesmo das aulas anteriores), a operação `reserva.confirmar()` já existe na raiz.

1. Proponha **um** evento de domínio adequado para essa operação (nome + campos essenciais).
2. Liste **duas** reações que poderiam ocorrer **fora** do agregado ao receber esse evento.
3. Explique em 2–3 frases por que **não** seria bom a raiz chamar diretamente “enviar e-mail” e “atualizar estoque” dentro de `confirmar()`.
4. Digá se `ReservaAtualizada` seria um bom nome aqui — e por quê.

---

## 9. Resposta do Exercício

### 1. Evento proposto

```
ReservaConfirmada
├── reservaId
├── ocorridoEm
├── quantidadeIngressos
└── total
```

(Opcional, se útil aos reatores: `clienteId`, `eventoId` do show.)

### 2. Duas reações fora do agregado

1. Enviar e-mail/notificação de confirmação ao comprador  
2. Atualizar disponibilidade de ingressos / painel de ocupação (outro contexto ou serviço)

Outras válidas: emitir comprovante, registrar métrica de negócio, acionar política de upgrade VIP.

### 3. Por que não chamar e-mail e estoque dentro de `confirmar()`?

A raiz ficaria acoplada a infraestrutura e a outros contextos. Cada nova reação (SMS, fatura, relatório) forçaria mudar o agregado. Com o evento, `confirmar()` só garante regras de negócio e anuncia o fato; reatores evoluem independentemente.

### 4. `ReservaAtualizada` seria um bom nome?

**Não.** É genérico demais: não diz *o que* aconteceu na linguagem do negócio. `ReservaConfirmada` nomeia o fato específico que o especialista reconhece.

---

## 10. Conteúdo extra — Perguntas da sessão

### 10.1 Vários eventos na mesma operação para compor um output?

Sim. Uma operação pode registrar **vários eventos**, e o resultado típico é uma **coleção de ocorrências**.

A ideia não é montar um JSON genérico de API, e sim: a operação produziu **vários fatos distintos** que o domínio reconhece.

```
pedido.confirmar()
  → PedidoConfirmado
  → PagamentoAgendado   // se isso for outro fato de negócio
```

Use vários eventos quando cada um tem significado próprio, reatores diferentes se importam com fatos diferentes, ou você quer composição por lista de fatos.

Evite fatiar artificialmente um único fato ou usar eventos só para “empacotar output técnico”.

**Regra prática:** um evento = um fato de negócio. A composição é a lista `[evento1, evento2, ...]`.

### 10.2 Como os eventos chegam aos reatores?

A raiz **não chama** os reatores. Ela **registra** os eventos. Quem entrega é a **camada de aplicação / infraestrutura**, depois que a operação terminou com sucesso.

```
1. Caso de uso carrega o agregado
2. Chama reserva.confirmar()
3. Agregado muda estado e acumula eventos
4. Persistência salva o agregado
5. Infra/aplicação coleta os eventos registrados
6. Publica / despacha para os reatores
7. Reatores reagem
```

Formas comuns: coleta explícita (`eventosPendentes()`), Unit of Work / outbox, barramento interno, mensagem para outro contexto.

### 10.3 Caso — sequência de fatos como output para o front

A operação acumula fatos e a aplicação **devolve a lista** na resposta. O front consome síncronamente — não precisa de event bus se ninguém mais reage.

Cada item continua sendo fato de negócio (`AssentoReservado`), não passo de UI (`MostrarSpinner`).

```
classe Reserva:
  eventos = []

  metodo confirmar(pagamento):
    se nao podeConfirmar(): erro
    this.estado = Confirmada
    this.registrar(ReservaConfirmada(this.id, agora()))
    comprovante = emitirComprovante()
    this.registrar(ComprovanteEmitido(this.id, comprovante.codigo, agora()))

  metodo puxarEventos():
    lista = eventos.copiar()
    eventos.limpar()
    retornar lista


funcao ConfirmarReserva(reservaId, dadosPagamento):
  reserva = repositorio.buscar(reservaId)
  reserva.confirmar(dadosPagamento)
  repositorio.salvar(reserva)
  fatos = reserva.puxarEventos()
  retornar {
    reservaId: reserva.id,
    estado: reserva.estado,
    ocorrencias: fatos
  }
```

### 10.4 Caso — reatores + event bus (em memória e variantes)

Os reatores se **registram na aplicação/infra**, não no agregado.

**A) Barramento em memória**

```
interface ManipuladorDeEvento<E>:
  executar(evento: E)

classe BarramentoEmMemoria:
  manipuladores = mapa<TipoEvento, lista<Manipulador>>

  metodo registrar(tipo, manipulador):
    manipuladores[tipo].adicionar(manipulador)

  metodo publicar(eventos):
    para cada evento em eventos:
      para cada h em manipuladores[tipoDe(evento)]:
        h.executar(evento)


bus = BarramentoEmMemoria()
bus.registrar(ReservaConfirmada, EnviarEmailConfirmacao())
bus.registrar(ReservaConfirmada, AtualizarPainelOcupacao())

funcao ConfirmarReserva(...):
  reserva.confirmar(...)
  repositorio.salvar(reserva)
  bus.publicar(reserva.puxarEventos())
```

**B) Coletor explícito sem bus nomeado** — a aplicação despacha com `se/então` para cada tipo.

**C) Outbox** — na mesma transação: salvar agregado + salvar eventos na outbox; worker publica depois.

**D) Fila / mensageria** — adaptar evento de domínio para mensagem de integração.

| Situação | Caminho |
|---|---|
| Front precisa da sequência de fatos | Devolver `ocorrencias` no output |
| E-mail, painel, outro contexto reagem | Bus / outbox / fila |
| Ambos | Coletar uma vez; devolver ao front **e** publicar |

### 10.5 O que são os reatores?

**Reator** não é um building block fixo do DDD. É o **papel**: “algo que reage a um evento”.

| Tipo de reação | O reator costuma ser | Camada |
|---|---|---|
| Decisão/regra de negócio | Política ou serviço de domínio | Domínio |
| Orquestração do caso de uso | Serviço/manipulador de aplicação | Aplicação |
| Efeito técnico (e-mail, fila, API) | Adaptador de infraestrutura | Infra |
| Outro bounded context | Consumidor de integração | Fora / borda |

- O **evento** é de domínio.
- O **registro no bus** é da aplicação/composition root, não do agregado.
- O reator pode ser domínio, aplicação ou infra — conforme a **natureza da reação**.

Exemplo com `ReservaConfirmada`:

- Política VIP → domínio  
- Carregar Estoque e mutar outro agregado → aplicação  
- Enviar e-mail → infra  
