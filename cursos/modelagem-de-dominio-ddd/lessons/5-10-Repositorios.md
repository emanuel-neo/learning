---
module_number: 5
lesson_in_module: 10
lesson_number: 5-10
lesson_name: Repositórios
captured_date: 2026-07-12
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 10: Repositórios (Repositories)

**Progresso:** 46/129 aulas · Módulo 5 em andamento  
**Objetivo:** projetar repositórios para acesso a agregados.

---

## 1. Introdução

Na aula anterior, você viu **Eventos de Domínio**: a raiz muda de estado, registra um fato (`ReservaConfirmada`) e deixa o restante do sistema reagir por fora.

Para isso acontecer no mundo real, alguém precisa **encontrar o agregado**, aplicar a operação e **devolver** o resultado persistido. Sem uma abstração clara, o domínio começa a “conhecer” banco, SQL, ORM e tabelas — e a modelagem vira infraestrutura disfarçada.

Um **repositório** é a peça que resolve isso na modelagem: ele oferece ao domínio uma **interface parecida com uma coleção em memória**, escondendo *como* o agregado é guardado e recuperado.

**Onde isso será útil:**

- **Proteger o domínio** — regras e agregados não dependem de banco ou ORM
- **Acesso por agregado** — você busca e persiste a **raiz**, não linhas soltas
- **Fechar o ciclo** — carregar → mutar → emitir eventos → salvar
- **Preparar consultas** — especificação (já vista) pode ser traduzida pelo repositório

> **Nota:** o Módulo 13 trata de *implementação* (ORM, estratégias de persistência). Aqui o foco é **modelar** o repositório: o que ele é, o que guarda e quais operações fazem sentido.

---

## 2. Teoria

### O que é um Repositório?

No DDD, um repositório é um **mecanismo de acesso a agregados** que aparenta ser uma coleção de objetos de domínio já reconstituidos.

| Característica | Significado |
|---|---|
| **Coleção conceitual** | “Dê-me a Reserva X”, “guarde este Pedido” |
| **Trabalha com agregados** | Unidade de acesso = agregado (via raiz) |
| **Esconde persistência** | Domínio não vê SQL, tabelas, cache, arquivos |
| **Devolve objetos de domínio** | Não devolve DTOs de infraestrutura “crus” para a regra usar |
| **Pertence à modelagem** | A *ideia* é do domínio; a *implementação* fica na borda |

Assinatura conceitual típica:

```
RepositorioDeReservas
├── obterPorId(reservaId) → Reserva | nada
├── adicionar(reserva)
├── remover(reserva)          // quando o domínio realmente remove
└── (opcional) satisfazendo(especificacao) → coleção / página
```

### Por que existe?

Sem repositório, o fluxo costuma misturar camadas:

```
Caso de uso
  → monta SQL / chama ORM
  → altera colunas
  → “esquece” invariantes do agregado
```

Com repositório:

```
Caso de uso / serviço de aplicação
  → repositorio.obterPorId(id)     // recebe agregado válido
  → reserva.confirmar()            // regras e eventos no domínio
  → repositorio.adicionar/salvar(reserva)
```

O domínio continua falando em **Reservas** e **Pedidos**, não em *rows*.

### Repositório vs. outros conceitos que você já viu

| Conceito | Papel | Relação com o repositório |
|---|---|---|
| **Agregado / Raiz** | Fronteira de consistência | Repositório **só** acessa pela raiz |
| **Fábrica** | Criação complexa (nascimento) | Fábrica *cria*; repositório *guarda/recupera* |
| **Especificação** | Predicado de negócio | Pode alimentar consulta: “encontre quem satisfaz” |
| **Evento de domínio** | Fato significativo | Emitido *depois* da mudança; persistência do agregado costuma acompanhar o fluxo |
| **DAO / acesso a dados genérico** | Persistência técnica | Mais próximo de tabelas; repositório é **coleção de agregados** |

Regra prática de modelagem:

- **Fábrica** responde: “como este agregado *nasce* válido?”
- **Repositório** responde: “como obtenho / devolvo este agregado *já existente*?”

### O que o repositório deve (e não deve) fazer

**Deve:**

1. Obter agregado por identidade
2. Adicionar / persistir mudanças do agregado
3. Remover quando isso for significado de negócio (e não só “delete técnico”)
4. Opcionalmente, localizar por critérios expressos em linguagem de domínio (especificações, consultas nomeadas)

**Não deve:**

1. Conter regra de negócio (“só confirma se…”)
2. Orquestrar casos de uso inteiros
3. Expor filhos do agregado para edição fora da raiz
4. Virar “god query object” com dezenas de métodos sem intenção de domínio

### Granularidade: um repositório por tipo de agregado

Heurística clássica:

```
1 tipo de agregado-raiz  →  1 repositório
```

Exemplos:

| Agregado | Repositório |
|---|---|
| `Pedido` (raiz) | `RepositorioDePedidos` |
| `Cliente` (raiz) | `RepositorioDeClientes` |
| `ItemPedido` (interno) | **Não** tem repositório próprio |

Você **não** modela `RepositorioDeItensDePedido` se `ItemPedido` vive dentro do agregado `Pedido`. Acesso ao item passa pela raiz (e, portanto, pelo repositório do pedido).

### Coleção em memória: a metáfora certa

Pense no repositório como:

```
coleção de Reservas
  - get(id)
  - add(reserva)
  - remove(reserva)
  - filter(criterio)   // opcional, com cuidado
```

O que muda na implementação (SQL, documento, eventos) **não muda** essa intenção na modelagem.

### Consultas: cuidado com a “explosão de métodos”

Dois estilos comuns na modelagem:

1. **Métodos nomeados pelo domínio**  
   `obterConfirmadasDoCliente(clienteId)`  
   Bom quando a consulta é estável e faz parte da linguagem.

2. **Especificação / critério**  
   `satisfazendo(ReservaAtivaDoPeriodo)`  
   Bom quando o predicado já existe no domínio e você quer reutilizar.

Evite dezenas de `findByXAndYOrderByZ` sem significado de negócio — isso cheira a relatório/infra, não a modelo.

### Onde o repositório “mora” na conversa do modelo

```
┌──────────────────────┐
│  Domínio             │
│  Reserva (raiz)      │
│  ReservaConfirmada   │
│  PoliticaDe...       │
└──────────▲───────────┘
           │ usa (interface conceitual)
┌──────────┴───────────┐
│  RepositorioDeReservas│  ← contrato do modelo
└──────────▲───────────┘
           │ implementa (fora do núcleo)
┌──────────┴───────────┐
│  Infraestrutura      │
│  ORM / SQL / etc.    │
└──────────────────────┘
```

Na modelagem, o importante é o **contrato**: o domínio depende da ideia de coleção de agregados, não do mecanismo.

---

## 3. Exemplos Simples

### Exemplo 1 — Confirmar reserva

```
fluxo:
1. reserva = repositorioDeReservas.obterPorId(reservaId)
2. se não existir → erro de aplicação (“não encontrada”)
3. reserva.confirmar()          // invariantes + evento ReservaConfirmada
4. repositorioDeReservas.salvar(reserva)
```

O repositório **não** confirma. Ele só entrega e devolve o agregado.

### Exemplo 2 — Criar pedido (fábrica + repositório)

```
1. pedido = fabricaDePedidos.criar(cliente, itens, politicaDeFrete)
2. repositorioDePedidos.adicionar(pedido)
```

Nascimento na fábrica; entrada na “coleção” via repositório.

### Exemplo 3 — Consulta com especificação

```
especificacao = PedidosAbertosDoCliente(clienteId)
pedidos = repositorioDePedidos.satisfazendo(especificacao)
```

A regra “o que é pedido aberto do cliente” vive na especificação; o repositório traduz isso para busca.

### Exemplo 4 — O que *não* modelar

```
// ruim na modelagem de domínio
repositorioDeItens.obterPorId(itemId)
item.alterarQuantidade(3)
repositorioDeItens.salvar(item)
```

Se `Item` não é raiz, você furou o agregado. O correto é obter o `Pedido`, alterar via raiz, salvar o `Pedido`.

---

## 4. Casos-Limite

1. **Agregado não encontrado**  
   Isso costuma ser preocupação da **aplicação** (404 / “não existe”), não regra interna do agregado. O repositório reporta ausência; quem decide a reação é o caso de uso.

2. **Mesmo agregado carregado duas vezes**  
   Em uma operação, prefira **uma** instância por identidade. Duas cópias em memória convidam a sobrescrever mudanças e violar a ideia de consistência.

3. **Consultas que atravessam muitos agregados**  
   Relatórios (“todos os pedidos com total > X e cliente VIP”) às vezes **não** cabem bem em repositório de um único agregado. Podem ser consulta de leitura / modelo de leitura — sem fingir que ainda é a mesma coleção de escrita.

4. **Remover vs. cancelar**  
   Muitos domínios **não deletam**; marcam cancelado/encerrado. `remover` no repositório só faz sentido se o especialista realmente fala em exclusão do agregado.

5. **Reconstituição vs. criação**  
   Recuperar do banco não é “new Pedido()” casual. Objetos devem voltar **válidos** (invariantes preservadas). Isso dialoga com fábricas/reconstituição — sem misturar “criar novo” com “reidratar existente” no mesmo método confuso.

6. **Eventos e persistência**  
   Ordem típica de modelagem mental: mudar agregado → registrar eventos → persistir agregado (e, conforme desenho, publicar eventos). O repositório em si não é o “publicador de e-mail”; ele sustenta a coleção de agregados.

---

## 5. Erros Comuns

| Erro | Por que prejudica | Como evitar |
|---|---|---|
| Um repositório por tabela | Modelo vira espelho do banco | Um por **agregado-raiz** |
| Repositório com regra de negócio | Domínio anêmico / lógica no lugar errado | Regra na entidade, política, serviço ou especificação |
| Expor filhos para CRUD direto | Quebra fronteira do agregado | Só a raiz entra/sai pelo repositório |
| `salvarTudo()` genérico sem intenção | Contrato sem linguagem | Métodos alinhados ao uso do domínio |
| Misturar consulta analítica no repositório de escrita | Interface inchada e confusa | Separar necessidades de leitura quando necessário |
| Tratar repositório como Service God | Orquestra confirmação, e-mail, estoque… | Repositório só acessa agregados; orquestração fora |

---

## 6. Boas Práticas

1. **Modele o contrato em linguagem ubíqua** — `RepositorioDeReservas`, não `ReservaDaoJdbc`.
2. **Acesse só raízes** — se precisa de um interno, repense o agregado ou o caso de uso.
3. **Mantenha a metáfora de coleção** — obter, adicionar, remover; evite API de “unidade de trabalho de banco” no domínio.
4. **Prefira poucos métodos significativos** a dezenas de filtros técnicos.
5. **Use especificação** quando o critério já é conceito de negócio reutilizável.
6. **Deixe infraestrutura do lado de fora** — na modelagem, descreva *o que* o repositório oferece, não *como* o ORM mapeia.
7. **Alinhe com o ciclo do agregado** — carregar completo o que a operação precisa para preservar invariantes; não “patch” de campos soltos.

---

## 7. Resumo da Aula

- Repositório abstrai persistência como **coleção de agregados**.
- Em geral: **um repositório por tipo de agregado-raiz**.
- Ele **obtém e devolve** agregados; **não** aplica regras de negócio.
- Fábrica cria; repositório guarda/recupera; eventos anunciam o que aconteceu.
- Consultas devem carregar **intenção de domínio** (método nomeado ou especificação), não só filtros de tabela.
- Filhos do agregado **não** ganham repositório próprio.

---

## 8. Exercício

Domínio: **biblioteca universitária**.

Conceitos já acordados com o especialista:

- Agregado-raiz **Empréstimo** (`emprestimoId`), contendo itens internos de exemplar emprestado (não são raízes).
- Agregado-raiz **Membro** (`membroId`).
- Agregado-raiz **Exemplar** (`exemplarId`) — cópia física de um livro.
- Operações relevantes: `emprestimo.registrarDevolucao()`, que emite `EmprestimoDevolvido`.
- Existe a especificação de negócio **EmprestimoEmAtraso** (predicado sobre empréstimos).

**Tarefa:** modele (em texto ou diagrama simples):

1. Quais repositórios existem (e quais **não** existem)?
2. O contrato mínimo de cada repositório necessário para:  
   (a) registrar a devolução de um empréstimo existente;  
   (b) listar empréstimos que satisfazem `EmprestimoEmAtraso`.
3. Em uma frase cada: o que a **fábrica**, o **repositório** e o **evento** fazem nesse cenário — sem misturar os papéis.

---

## 9. Esclarecimento — `satisfazendo(especificacao)`

**Pergunta:** se existir mais de um `satisfazendo` pelo tipo da especificação, a linguagem sabe qual método usar?

**Resposta:** não exatamente. A ideia de modelagem é **um** contrato:

```
repositorio.satisfazendo(especificacao)
```

O repositório recebe **uma especificação** (predicado de domínio) e devolve os agregados que a satisfazem. Diferentes especificações são **objetos diferentes** passados para a **mesma** operação — não vários métodos `satisfazendo` que a linguagem “adivinha”.

| Abordagem | O que acontece |
|---|---|
| **Uma operação + interface comum** | Todas as especificações implementam algo como “é satisfeita por este agregado?” / “traduzível para consulta”; o repositório trata isso de forma uniforme |
| **Métodos nomeados** | Em vez de `satisfazendo`, você tem `obterAbertosDoCliente(...)` quando a consulta é estável na linguagem ubíqua |
| **Sobrecarga por tipo** | Tecnicamente possível em algumas linguagens, mas costuma virar explosão de métodos — não é o foco do DDD aqui |

A variação está no **objeto de critério**, não num menu mágico de métodos.

---

## 10. Resposta do Exercício

### 1. Quais repositórios existem (e quais não existem)?

**Existem** (um por agregado-raiz):

| Repositório | Agregado-raiz |
|---|---|
| `RepositorioDeEmprestimos` | `Emprestimo` |
| `RepositorioDeMembros` | `Membro` |
| `RepositorioDeExemplares` | `Exemplar` |

**Não existem:**

| O que não modelar | Por quê |
|---|---|
| `RepositorioDeItensEmprestados` (ou similar) | Item interno do agregado `Emprestimo` — não é raiz |
| Repositório genérico de “linhas de devolução” | Persistência técnica, não coleção de agregados |

Para devolução, o fluxo principal passa pelo `RepositorioDeEmprestimos`. Se `registrarDevolucao()` também altera o estado do `Exemplar` (ex.: voltar a “disponível”), pode ser necessário carregar e salvar o `Exemplar` via `RepositorioDeExemplares` — mas ainda **sem** repositório para filhos internos do empréstimo.

### 2. Contrato mínimo

#### (a) Registrar devolução de empréstimo existente

```
RepositorioDeEmprestimos
├── obterPorId(emprestimoId) → Emprestimo | nada
└── salvar(emprestimo)       // ou adicionar, conforme convenção
```

Fluxo:

```
1. emprestimo = repositorioDeEmprestimos.obterPorId(emprestimoId)
2. se não existir → erro de aplicação
3. emprestimo.registrarDevolucao()   // regras + evento EmprestimoDevolvido
4. repositorioDeEmprestimos.salvar(emprestimo)
```

Se a devolução também muda o `Exemplar`:

```
RepositorioDeExemplares
├── obterPorId(exemplarId)
└── salvar(exemplar)
```

O repositório **não** registra a devolução — só entrega e persiste o agregado.

#### (b) Listar empréstimos que satisfazem `EmprestimoEmAtraso`

```
RepositorioDeEmprestimos
└── satisfazendo(EmprestimoEmAtraso) → coleção de Emprestimo
```

A regra “o que é empréstimo em atraso” vive na **especificação**; o repositório traduz o predicado para busca.

Alternativa válida se a consulta for muito estável na linguagem:

```
obterEmAtraso() → coleção de Emprestimo
```

Mas, como `EmprestimoEmAtraso` já existe como conceito de negócio, `satisfazendo` é o encaixe natural.

### 3. Papéis em uma frase cada

| Peça | Papel no cenário |
|---|---|
| **Fábrica** | Cria um **novo** `Emprestimo` válido quando um empréstimo *nasce* — não entra no fluxo de devolução de empréstimo existente. |
| **Repositório** | Obtém agregados existentes (`Emprestimo`, e eventualmente `Exemplar`) e persiste as mudanças depois da operação de domínio. |
| **Evento** | Anuncia o fato **`EmprestimoDevolvido`** depois que a raiz executa `registrarDevolucao()` com sucesso — sem aplicar regra nem persistir. |
