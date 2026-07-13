---
module_number: 5
lesson_in_module: 12
lesson_number: 5-12
lesson_name: Catálogos
captured_date: 2026-07-12
course: modelagem-de-dominio-ddd
---

# Módulo 5 — Descobrindo Objetos de Domínio
## Aula 12: Catálogos

**Progresso:** 48/129 aulas · Módulo 5 em andamento  
**Objetivo:** projetar catálogos para dados de consulta (lookup).

---

## 1. Introdução

Nas aulas anteriores, você montou o “elenco” do domínio: entidades, objetos de valor, agregados, serviços, políticas, especificações, fábricas, eventos, repositórios e — na última aula — **snapshots**, um mecanismo para o repositório reconstituir o agregado sem reler a história inteira.

Agora falta um tipo que aparece o tempo todo no negócio e costuma ser mal classificado: o **catálogo**.

Catálogos modelam **dados de referência** — estáticos ou quase estáticos — que o domínio consulta para decidir, classificar ou validar. Exemplos: tipos de pagamento, categorias de produto, unidades de medida, motivos de cancelamento, códigos de status permitidos.

**Por que importa:** se você trata catálogo como agregado com ciclo de vida completo (ou como “tabela solta” sem lugar no modelo), ou o domínio fica inchado, ou a linguagem ubíqua some e sobra só CRUD.

**Onde será útil:** qualquer domínio com listas de referência, configurações de negócio estáveis, opções que o especialista “consulta” em vez de “opera”, e a distinção clara entre *dado mutável com regras* e *dado de lookup*.

Esta é a última aula do Módulo 5.

---

## 2. Teoria

### O que é um catálogo?

Um **catálogo** é um conjunto de **itens de referência** que o domínio usa para **consultar**, não para conduzir um fluxo rico de ciclo de vida.

| Ideia | Significado |
|---|---|
| **Referência** | O item existe para ser citado / escolhido / validado |
| **Lookup** | Acesso típico: “quais opções existem?” / “este código é válido?” |
| **Estável ou semiestável** | Muda pouco; quando muda, costuma ser administração, não operação do dia a dia |
| **Compartilhado** | Muitos agregados podem apontar para o mesmo item |

O especialista diz: “os **motivos de cancelamento** são estes”, “só aceitamos estas **moedas**”, “o produto entra em uma destas **categorias**”.

### Catálogo ≠ agregado de negócio

Compare:

| | Agregado (ex.: Reserva) | Catálogo (ex.: MotivosDeCancelamento) |
|---|---|---|
| Identidade de negócio | Forte; ciclo de vida próprio | Itens são referência; o “ciclo” é manutenção da lista |
| Mutação frequente | Sim (confirmar, cancelar…) | Rara |
| Invariantes ricos | Muitos | Poucos (unicidade de código, item ativo…) |
| Uso típico | Comandar / mudar estado | Consultar / validar escolha |

Uma **Reserva** *usa* um motivo do catálogo ao cancelar. O catálogo não “vive” o cancelamento.

### O que costuma entrar em catálogo

- Códigos e descrições oficiais (motivos, tipos, categorias)
- Unidades e classificações (kg, cm, NCM, faixas)
- Opções configuráveis estáveis (formas de pagamento aceitas)
- Dados de referência compartilhados por vários contextos/agregados

### O que *não* deve virar catálogo só porque “é uma lista”

- Pedidos, reservas, contas, contratos → **agregados/entidades**
- Regras que decidem comportamento (“se VIP, desconto X”) → **política** / **especificação**
- “Lista temporária na tela” sem significado de domínio → UI, não catálogo de domínio

Regra prática: se o especialista **opera** o conceito (criar, avançar estados, aplicar regras), não é catálogo. Se ele **consulta a lista oficial** para escolher ou validar, candidato forte a catálogo.

### Como o domínio usa o catálogo

Fluxo típico:

```
Agregado precisa de uma escolha válida
  → consulta o catálogo (por código / id / especificação)
  → se o item existe e está ativo, usa a referência
  → se não, rejeita a operação
```

O catálogo responde perguntas como:

- Quais itens estão disponíveis?
- Este código é válido neste contexto?
- Este item ainda está ativo?

Ele **não** costuma ser o lugar onde a regra de negócio complexa mora — a regra fica no agregado, na política ou na especificação; o catálogo fornece o **vocabulário de opções**.

### Catálogo vs. repositório

Você já viu: **repositório** acessa **agregados**.

| | Repositório | Catálogo (como conceito de acesso) |
|---|---|---|
| Alvo | Raízes de agregado | Itens / conjuntos de referência |
| Metáfora | Coleção de agregados | Lista oficial / tabela de referência |
| Operações | obter, guardar | obter por código, listar ativos, existe? |

Na prática, o acesso a catálogo *pode* ser uma interface parecida com repositório — mas o **tipo de coisa** que você modela é outro. Não misture “RepositorioDeReservas” com “CatálogoDeMotivos” no mesmo papel mental.

### Item de catálogo: entidade ou objeto de valor?

Depende do domínio:

- Se o item tem **identidade estável** e pode mudar a descrição mantendo o mesmo código → frequentemente tratado como **entidade de referência** (identidade = código).
- Se o que importa é só o **valor** imutável (ex.: um código ISO de moeda sem ciclo próprio no seu modelo) → pode ser **objeto de valor** apontando para o catálogo.

O ponto da aula não é forçar uma implementação: é reconhecer o **papel de referência**.

### Catálogo e linguagem ubíqua

Nomeie como o negócio fala:

- `CatalogoDeMotivosDeCancelamento`
- `FormasDePagamentoAceitas`
- `CategoriasDeProduto`

Evite nomes genéricos como `LookupTable1` ou `TabelaAuxiliar` — isso apaga o domínio.

---

## 3. Exemplos Simples

### Exemplo 1 — Motivos de cancelamento

```
Catálogo: MotivosDeCancelamento
Itens: CLIENTE_DESISTIU, SEM_ESTOQUE, FRAUDE_SUSPEITA, ...

Reserva.cancelar(motivoCodigo):
  se MotivosDeCancelamento.naoContemAtivo(motivoCodigo) → rejeitar
  senão → aplicar cancelamento com esse motivo
```

A **Reserva** muda de estado. O **catálogo** só valida a escolha.

### Exemplo 2 — Moedas aceitas

```
Catálogo: MoedasAceitas
Itens: BRL, USD, EUR

Pedido.definirMoeda(codigo):
  se MoedasAceitas.naoContem(codigo) → rejeitar
```

Aqui o catálogo protege o domínio de valores inventados na interface.

### Exemplo 3 — O que *não* é catálogo

```
ListaDePedidosAbertos  → não é catálogo (são agregados em um estado)
HistoricoDeCancelamentos → não é catálogo (é fato / consulta operacional)
PoliticaDeDescontoVip → não é catálogo (é regra)
```

---

## 4. Casos-Limite

1. **Catálogo que muda com frequência**  
   Se a “lista” muda o tempo todo e carrega regras (preços dinâmicos, faixas por cliente), talvez seja **agregado** ou **política**, não catálogo simples.

2. **Item inativado, mas já referenciado**  
   Cancelamentos antigos ainda citam um motivo desativado. O catálogo precisa distinguir “válido para *novas* escolhas” vs. “ainda compreensível no histórico”.

3. **Mesmo nome, significados diferentes por contexto**  
   “Status” no checkout ≠ “Status” no frete. Catálogos também respeitam limites de linguagem — um catálogo por significado, não uma lista global ambígua.

4. **Catálogo enorme tratado como agregado gigante**  
   Carregar “todos os CEPs do Brasil” como se fosse um único agregado de consistência costuma ser desastre. Catálogo de referência ≠ fronteira de invariante de negócio.

5. **Configuração técnica disfarçada**  
   Timeout de API, feature flags de infra → não são catálogo de domínio, mesmo que sejam “listas”.

---

## 5. Erros Comuns

| Erro | Por que atrapalha | Como evitar |
|---|---|---|
| Transformar tudo que é “lista” em catálogo | Dilui o modelo | Pergunte: é referência estável ou operação de negócio? |
| Tratar catálogo como agregado rico | Complexidade sem ganho | Catálogo consulta; agregado decide e muta |
| Hardcodar opções na UI e no domínio de formas diferentes | Linguagem diverge | Uma fonte de verdade nomeada no domínio |
| Apagar item em vez de inativar | Quebra histórico | Prefira ativo/inativo quando houver referências |
| Misturar regra com lista | Política escondida no catálogo | Lista = opções; regra = política/especificação |

---

## 6. Boas Práticas

1. **Nomeie pelo negócio** — o catálogo deve aparecer no glossário da linguagem ubíqua.
2. **Separe consulta de comando** — operação do dia a dia no agregado; manutenção da lista à parte (admin / contexto adequado).
3. **Valide por referência** — agregados checam o catálogo em vez de aceitar string livre sem significado.
4. **Modele ativação** — “existe” e “pode ser escolhido agora” são perguntas diferentes.
5. **Não force snapshot/event sourcing em catálogo** — a aula de snapshots era sobre reconstituição de agregados; catálogo costuma ser leitura simples de referência.
6. **Comece simples** — se a lista tem 5 itens estáveis e quase não muda, um catálogo enxuto basta.

---

## 7. Resumo da Aula

- **Catálogo** modela dados de **referência / lookup**, estáticos ou semiestáveis.
- Serve para **consultar e validar opções**, não para carregar o ciclo de vida do negócio.
- Difere de **agregado**, de **política** e de **repositório de agregados**.
- Itens podem ser tratados com identidade de referência; o papel central é a **lista oficial**.
- Cuide de inativação, histórico e limites de contexto.
- Com esta aula, o Módulo 5 (Descobrindo Objetos de Domínio) se completa.

---

## 8. Exercício

No domínio de uma **biblioteca**, o especialista descreveu:

1. Livros podem ser emprestados e devolvidos; cada empréstimo tem datas e status.  
2. Ao cadastrar um livro, a pessoa escolhe um **gênero** entre opções oficiais (Romance, Técnico, Infantil…). Gêneros quase não mudam; às vezes um gênero deixa de ser oferecido para novos cadastros, mas livros antigos ainda mostram o gênero.  
3. Existe uma regra: “só sócio adimplente pode emprestar”.  
4. Há uma lista na tela de “empréstimos em atraso” para a equipe.

Classifique cada um abaixo como **Catálogo**, **Agregado/Entidade**, **Política/Regra** ou **Consulta operacional (não é catálogo)** — e justifique em uma frase:

- A) Gêneros literários oficiais  
- B) Empréstimo  
- C) “Sócio adimplente pode emprestar”  
- D) Empréstimos em atraso  

---

## 9. Esclarecimento — Catálogo em JSON, código, VO/entidade/enum e uso no agregado

**Pergunta:** como um catálogo pode parecer quando vive em arquivos JSON e é carregado? Exemplos com e sem código; se necessariamente é entidade, objeto de valor ou enum; e fluxo de uso em agregado / serviço de domínio.

**Resposta:** no domínio, o catálogo continua sendo a **lista oficial de referência**. O JSON é só a **forma de guardar/carregar** — parecido com o repositório escondendo SQL: o agregado não precisa saber se veio de arquivo, banco ou API.

Fluxo mental:

```
Infra carrega JSON → monta Catálogo em memória → domínio consulta
```

Exemplo de arquivo (com código):

```json
{
  "motivosCancelamento": [
    { "codigo": "CLIENTE_DESISTIU", "nome": "Cliente desistiu", "ativo": true },
    { "codigo": "SEM_ESTOQUE", "nome": "Sem estoque", "ativo": true },
    { "codigo": "FRAUDE", "nome": "Suspeita de fraude", "ativo": false }
  ]
}
```

Exemplo sem código (só rótulos oficiais):

```json
{
  "generos": [
    { "nome": "Romance", "ativo": true },
    { "nome": "Técnico", "ativo": true },
    { "nome": "Infantil", "ativo": false }
  ]
}
```

No modelo, isso vira algo como `CatalogoDeMotivos` / `CatalogoDeGeneros`, com operações de consulta: `contemAtivo(...)`, `obter(...)`, `listarAtivos()`.

### Com código vs. sem código

| Estilo | Quando usar | Exemplo |
|---|---|---|
| **Com código** | Precisa de identidade estável, i18n, integração, histórico | `SEM_ESTOQUE` permanece mesmo se o texto mudar |
| **Sem código** | Lista curta e o próprio nome já é a identidade no negócio | Gênero `"Romance"` é o valor oficial |

Com código, o agregado guarda o **código** (referência).  
Sem código, guarda o **nome/valor** oficial — desde que esse valor seja estável o suficiente.

### Precisa ser entidade, VO ou enum?

Não há obrigação fixa. Escolha pelo significado:

| Forma | Quando faz sentido |
|---|---|
| **Enum** | Conjunto **fechado e compilado** (quase nunca muda; mudança = release). Ex.: `StatusEmprestimo { Ativo, Devolvido }` se for fixo no modelo. |
| **Objeto de valor** | O valor *é* a identidade (ex.: código `"BRL"`, ou nome `"Romance"`) e é imutável no uso. |
| **Entidade de referência** | O item tem identidade estável e metadados que mudam (nome, ativo, ordem) sem mudar o código. |
| **Catálogo + itens** | O *conjunto* é o conceito; cada item pode ser VO ou entidade de referência. |

JSON + carregamento em runtime favorece **catálogo com VO/entidade de referência**, não enum — porque enum não “nasce” de arquivo sem recompilar.

Regra prática:

- Muda por configuração/arquivo → **catálogo** (não enum)
- Fechado no modelo de domínio → **enum** pode bastar
- Precisa só do valor → **VO**
- Precisa de ciclo admin (ativar, renomear, ordenar) → item como **entidade de referência** dentro/atrás do catálogo

### Onde usar: agregado vs. serviço de domínio

**No agregado (caso mais comum)** — o agregado valida a escolha consultando o catálogo:

```
Bibliotecario solicita cancelamento/emprestimo
  → Caso de uso carrega CatálogoDeGeneros (do JSON)
  → Livro.definirGenero(nomeOuCodigo, catalogo)
       se catalogo.naoContemAtivo(...) → rejeita
       senão → guarda a referência no agregado
  → Repositório salva o Livro
```

Aqui o **agregado decide** com a informação do catálogo (Information Expert + validação de referência).

**No serviço de domínio** — quando a regra atravessa mais de um conceito:

```
ServicoDeEmprestimo.emprestar(socio, livro, catalogoDeTiposDeSocio):
  tipo = catalogoDeTiposDeSocio.obter(socio.tipo)
  se tipo.naoPermiteEmprestimo → rejeita
  senão → criar Emprestimo(...)
```

Use serviço de domínio quando a consulta ao catálogo + regra **não cabe bem** em um único agregado, ou coordena **dois agregados** + referência do catálogo. Se a regra é só “este livro só aceita gênero oficial”, prefira **no agregado `Livro`**.

Resumo: JSON é persistência/carga; no domínio o catálogo é a API de lookup. Código é opcional. Enum / VO / entidade dependem de estabilidade e identidade — não de “ser catálogo”.

---

## 10. Resposta do Exercício

| Item | Classificação | Justificativa |
|---|---|---|
| **A) Gêneros literários oficiais** | **Catálogo** | Lista de referência estável; o domínio consulta/valida a escolha e pode inativar para novos cadastros sem apagar o histórico. |
| **B) Empréstimo** | **Agregado/Entidade** | Tem ciclo de vida (emprestar, devolver, status, datas) e regras operacionais — não é lookup. |
| **C) “Sócio adimplente pode emprestar”** | **Política/Regra** | Decide se a operação é permitida; não é uma lista de opções. |
| **D) Empréstimos em atraso** | **Consulta operacional** | Visão filtrada de agregados existentes para a equipe — não é catálogo de referência. |
