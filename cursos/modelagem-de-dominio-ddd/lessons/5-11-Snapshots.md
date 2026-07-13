---
module_number: 5
lesson_in_module: 11
lesson_number: 5-11
lesson_name: Snapshots
captured_date: 2026-07-12
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 11: Snapshots

**Progresso:** 47/129 aulas · Módulo 5 em andamento  
**Objetivo:** aplicar snapshots quando forem necessários para desempenho.

---

## 1. Introdução

Na aula de **Repositórios**, o fluxo ficou claro: obter o agregado, aplicar a operação no domínio e devolver o resultado. O repositório esconde *como* o agregado é guardado — mas ainda precisa **reconstituí-lo** antes de devolvê-lo ao domínio.

Às vezes essa reconstituição é barata (ler um documento ou um conjunto de tabelas). Em outros cenários — em especial quando o estado atual se monta a partir de uma **longa história de eventos** — recomeçar do zero a cada `obterPorId` fica caro.

Um **snapshot** é um “retrato” do estado do agregado em um ponto da história. Em vez de reler tudo desde o nascimento, você carrega o último retrato e aplica só o que veio depois.

**Por que importa:** performance de carregamento sem mudar as regras do domínio.  
**Onde será útil:** agregados com histórico longo, event sourcing, auditoria com reconstituição, e qualquer repositório que precise montar o agregado a partir de muitos fatos.

> Esta aula é sobre **quando e por que** usar snapshot na modelagem de acesso. Implementação detalhada de persistência fica para o Módulo 13.

---

## 2. Teoria

### O que é um Snapshot?

No DDD, snapshot é um **estado serializado do agregado em um momento conhecido** (em geral, uma versão ou um número de sequência), usado para **acelerar a reconstituição**.

| Ideia | Significado |
|---|---|
| **Retrato** | Estado válido do agregado naquele instante |
| **Ponto de partida** | A reconstituição começa dali, não do zero |
| **Otimização** | Não muda regras, invariantes nem linguagem ubíqua |
| **Complemento do repositório** | O repositório *usa* o snapshot; o domínio *não precisa saber* |

Fluxo conceitual (com histórico de eventos):

```
Eventos: E1 → E2 → E3 → … → E500
Snapshot na versão 400 (estado do agregado após E400)
Reconstituição: carregar snapshot(400) + aplicar E401…E500 → agregado atual
```

Sem snapshot: aplicar E1…E500 toda vez.

### Snapshot não é conceito de negócio

Isso é importante para não confundir com entidades, políticas ou eventos:

| Conceito | Pertence ao domínio? | Papel |
|---|---|---|
| **Entidade / Agregado** | Sim | Modelo do negócio |
| **Evento de domínio** | Sim | Fato significativo do negócio |
| **Repositório** | Interface de modelagem | Acesso a agregados |
| **Snapshot** | Não (mecanismo) | Acelerar como o repositório reconstitui |

O especialista do domínio fala em “Reserva confirmada”, não em “snapshot da reserva”. O snapshot é ferramenta de **infraestrutura/estratégia de reconstituição**, alinhada ao repositório.

### Quando o snapshot aparece?

Três situações típicas:

1. **Histórico longo** — o agregado acumulou muitos eventos (ou muitas mutações) e remontar tudo a cada carga é lento.
2. **Leitura frequente** — o mesmo agregado é carregado muitas vezes; o custo de reconstituição se multiplica.
3. **Estratégia baseada em eventos** — o estado atual não está “pronto” numa linha; ele é o resultado de aplicar a história.

Se o agregado já é carregado de forma barata (documento/estado atual), snapshot **pode ser desnecessário**.

### Relação com Fábrica e Repositório

Você já viu a distinção:

- **Fábrica** — *nascimento* válido do agregado  
- **Repositório** — *obter / guardar* agregado existente  

O snapshot entra no caminho do **repositório** (e, às vezes, de uma reconstituição interna):

```
Repositorio.obterPorId(id)
  → localiza snapshot mais recente (se houver)
  → aplica eventos posteriores (se houver)
  → devolve agregado válido ao domínio
```

O domínio continua vendo só `Reserva`. Ele não chama `carregarSnapshot`.

### Versão e consistência

Um snapshot útil precisa de:

1. **Identidade do agregado** — de qual raiz é o retrato  
2. **Versão / sequência** — até onde o retrato está atualizado  
3. **Estado suficiente** — o necessário para continuar a reconstituição

Sem versão, você não sabe se o snapshot está atrasado nem quais eventos faltam aplicar.

### Snapshot vs. cache

Parecem similares, mas a intenção muda:

| | Cache | Snapshot (DDD / reconstituição) |
|---|---|---|
| Objetivo | Resposta rápida genérica | Ponto de partida na reconstituição do agregado |
| Validade | Expira / invalida com frequência | Amarrado a uma versão da história |
| Papel no modelo | Infraestrutura ampla | Estratégia do repositório ao montar o agregado |

Um snapshot *pode* viver em cache, mas conceitualmente ele é “estado na versão N”, não “qualquer dado quente”.

---

## 3. Exemplos Simples

### Exemplo 1 — Conta bancária com muitos lançamentos

Agregado `Conta` (raiz). Cada depósito/saque gera um evento. Depois de anos, há milhares de eventos.

**Sem snapshot:**

```
obter Conta#42
  → aplicar todos os eventos desde a abertura
  → devolver Conta
```

**Com snapshot:**

```
Snapshot Conta#42 @ versão 9800 (saldo e estado naquele ponto)
obter Conta#42
  → carregar snapshot 9800
  → aplicar eventos 9801…9820
  → devolver Conta
```

O saldo e as regras continuam no domínio; o snapshot só evita reler 9800 eventos.

### Exemplo 2 — Pedido com estado atual simples

Agregado `Pedido` guardado como documento com o estado atual. Poucas mutações; reconstituição barata.

Aqui, **não há necessidade** de snapshot. O repositório lê o estado e devolve o agregado. Introduzir snapshot seria complexidade sem ganho.

### Exemplo 3 — O domínio não muda

Antes e depois do snapshot, o caso de uso é o mesmo:

```
reserva = repositorio.obterPorId(id)
reserva.confirmar()
repositorio.salvar(reserva)
```

Só muda o *interior* do `obterPorId`. Isso é o ponto: snapshot é otimização **atrás** da interface do repositório.

---

## 4. Casos Limite

- **Snapshot desatualizado ou corrompido** — a reconstituição precisa detectar versão inválida e, se necessário, remontar a partir de um ponto seguro (ou do início).
- **Mudança de modelo** — o formato do estado no snapshot pode ficar incompatível após evolução do agregado; aí entra versionamento do *formato* do snapshot (tema próximo ao Módulo 11).
- **Agregado pequeno / histórico curto** — snapshot adiciona custo de gravar e gerenciar retratos sem benefício claro.
- **Snapshot “no meio” de uma invariante quebrada** — nunca persista como snapshot um estado inválido; o retrato deve representar um agregado **válido** naquela versão.
- **Confundir snapshot com evento** — evento é fato de negócio; snapshot é atalho técnico. Não misture os dois no catálogo de linguagem ubíqua.

---

## 5. Erros Comuns

1. **Tratar snapshot como objeto de domínio** — “Classe SnapshotDeReserva” no núcleo do modelo, com regras de negócio.  
   *Evite:* mantenha como detalhe de reconstituição/persistência.

2. **Snapshot sem versão** — impossível saber o que ainda falta aplicar.  
   *Evite:* sempre amarre identidade + versão/sequência.

3. **Usar snapshot cedo demais** — complexidade prematura.  
   *Evite:* só quando a reconstituição do histórico for um problema real (ou claramente previsível).

4. **Expor snapshot na API do domínio** — `repositorio.obterSnapshot(...)` usado por casos de uso.  
   *Evite:* casos de uso pedem o agregado; o repositório decide como montar.

5. **Achar que snapshot substitui eventos/histórico** — em estratégias baseadas em eventos, o snapshot *acelera*; a história continua sendo a fonte da verdade (quando essa for a escolha).  
   *Evite:* apagar a história só porque existe um retrato, se o domínio ainda precisa do histórico.

---

## 6. Boas Práticas

1. **Comece pelo repositório** — a pergunta é: “montar este agregado está caro?”. Só então considere snapshot.
2. **Esconda atrás da interface** — o domínio continua falando em agregados.
3. **Grave snapshots em pontos estáveis** — após N eventos, ou periodicamente, sempre com agregado válido.
4. **Meça ou estime o custo** — snapshot é decisão de desempenho, não de “completude do modelo”.
5. **Separe linguagem** — glossário de negócio ≠ glossário de reconstituição.
6. **Um snapshot por agregado-raiz** (estratégia típica) — alinhado à granularidade do repositório.

---

## 7. Resumo da Aula

- Snapshot é um **retrato versionado** do estado do agregado para **acelerar reconstituição**.
- É **otimização de acesso**, não bloco tátil do domínio como Entidade ou Política.
- Encaixa no **repositório**: o domínio pede o agregado; o repositório pode usar snapshot + eventos posteriores.
- Vale a pena com **histórico longo** ou reconstituição cara; é opcional quando o estado atual já é barato de carregar.
- Sempre precisa de **identidade + versão** e deve representar estado **válido**.

---

## 8. Exercício

Domínio: **biblioteca**. Agregado-raiz `Emprestimo` (empréstimo de livro). O sistema registra cada mudança relevante como evento de domínio: `EmprestimoCriado`, `LivroRetirado`, `RenovacaoSolicitada`, `RenovacaoAprovada`, `EmprestimoDevolvido`, etc. Alguns empréstimos antigos têm centenas de eventos (renovações, lembretes, ajustes).

Outro agregado, `CategoriaDeLivro` (catálogo simples: nome, código), muda raramente e é carregado como estado atual.

Responda:

1. Para `Emprestimo`, faria sentido o repositório usar **snapshot**? Por quê?
2. Para `CategoriaDeLivro`, faria sentido? Por quê?
3. Em uma frase, o que o caso de uso `renovarEmprestimo` deve pedir ao repositório — o snapshot ou o agregado — e por quê?

---

## 9. Esclarecimento — Persistência do snapshot

**Pergunta:** como fica a modelagem persistida para o snapshot, com exemplos de bancos?

**Resposta:** o snapshot não muda o modelo de domínio. É um detalhe de como o repositório reconstitui o agregado. Na persistência, costuma existir um lugar separado só para esses retratos.

Campos conceituais típicos:

| Campo conceitual | Para quê |
|---|---|
| `aggregate_id` | Qual raiz (ex.: Empréstimo #42) |
| `version` / `sequence` | Até qual ponto da história o retrato vale |
| `payload` | Estado serializado do agregado naquela versão |
| (opcional) `created_at` | Quando o retrato foi gravado |

Fluxo do repositório em `obterPorId`:

1. Lê o snapshot mais recente daquele id  
2. Lê os eventos depois daquela `version` (se a estratégia for baseada em eventos)  
3. Monta o agregado e devolve ao domínio  

O caso de uso nunca lê a “tabela de snapshot” direto.

Exemplos por estilo de banco:

| Estilo | Como costuma aparecer |
|---|---|
| **Event store + SQL** | Tabela `events` + tabela `snapshots` (`aggregate_id`, `version`, `payload`) |
| **PostgreSQL / MySQL com estado atual** | Se o estado atual já está numa tabela, snapshot costuma ser redundante |
| **Document DB** | Coleção `emprestimo_snapshots` com `{ emprestimoId, version, estado }` |
| **Key-value / blob** | Chave `emprestimo:{id}:snapshot:{version}` → payload |

Regra prática: modelagem de domínio = agregado, eventos, repositório; modelagem persistida do snapshot = tabela/coleção técnica com id + versão + payload.

---

## 10. Esclarecimento — SQL vs não relacional para agregados

**Pergunta:** é preferível usar banco não relacional só para atender agregados, ou SQL é vantagem por normalização?

**Resposta:** não há preferência automática. O DDD pede persistir e carregar o agregado como unidade (pela raiz). SQL e document store conseguem isso.

| Abordagem | Encaixe |
|---|---|
| **Document store** | Conveniente quando o agregado é naturalmente um documento; snapshot vira documento/campo com id + version + payload |
| **SQL** | Forte em transações, restrições, relatórios e ferramentas; snapshot = tabela `snapshots` funciona bem |

Atenção: o problema não é “SQL é ruim para agregado”. É **normalização demais atravessando a fronteira do agregado**.

| Abordagem | Efeito |
|---|---|
| Normalizar *dentro* do que o repositório monta como um agregado | Ok, se ainda devolve a raiz completa e consistente |
| Espalhar o agregado e montar com queries soltas no domínio | Quebra a ideia de fronteira / repositório |
| Normalizar dados de referência fora do agregado | Costuma ser saudável |

Heurística: escreve/carrega pela raiz → qualquer banco serve; agregado como documento mental → document store reduz mapeamento; muitas consultas e integridade declarativa → SQL brilha; event sourcing + snapshots → escolha operacional, não “mais DDD”.

---

## 11. Resposta do Exercício

### 1. Para `Emprestimo`, faria sentido usar snapshot?

**Sim, faz sentido considerar.** O agregado é reconstruído a partir de uma **longa história de eventos**, e empréstimos antigos podem ter centenas de eventos. Sem snapshot, cada `obterPorId` reaplicaria tudo desde `EmprestimoCriado`. Com snapshot, o repositório carrega o último retrato válido e aplica só os eventos posteriores.

### 2. Para `CategoriaDeLivro`, faria sentido?

**Em geral, não.** O agregado muda raramente e já é carregado como **estado atual**. A reconstituição é barata; snapshot adicionaria complexidade sem ganho claro de desempenho.

### 3. O que `renovarEmprestimo` deve pedir?

O caso de uso deve pedir o **agregado** (`Emprestimo`), nunca o snapshot. Exemplo de intenção:

```
emprestimo = repositorioDeEmprestimos.obterPorId(id)
emprestimo.renovar(...)
repositorioDeEmprestimos.salvar(emprestimo)
```

O snapshot, se existir, fica **atrás** do `obterPorId` — detalhe de reconstituição, não contrato do domínio.
