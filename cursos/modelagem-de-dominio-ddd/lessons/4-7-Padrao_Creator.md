---
module_number: 4
lesson_in_module: 7
lesson_number: 4-7
lesson_name: Padrão Creator
captured_date: 2026-07-08
course: modelagem-de-dominio-ddd
---

## Introdução

Nesta aula, o foco é o **Padrão Creator (Creator Pattern)** em Análise Orientada a Objetos (OOA).

Você aprendeu a:

- Decidir **quem cria o quê** no modelo de domínio
- Aplicar a heurística Creator para manter **baixo acoplamento** e **alta coesão**
- Proteger **invariantes** no momento da criação

Por que isso importa:

- Decisões de criação afetam acoplamento, coesão e clareza do modelo
- Evita espalhar `new` por todo o código sem critério de domínio
- Prepara o terreno para conceitos como Factories e Policies (módulos posteriores)

## Teoria

O **Creator** é uma heurística de design (muito usada em OOA/GRASP) para escolher qual objeto deve ser responsável por **criar** instâncias de outro.

Em geral, uma classe A é um bom candidato para criar B quando A:

- **contém** ou **agrega** B (ex.: `Pedido` contém `ItemDoPedido`)
- **registra** B (mantém uma coleção/lista de B)
- **usa intensamente** B (conhece bem como B é usado no fluxo)
- **tem os dados necessários** para inicializar B (reduz passagem excessiva de parâmetros)

A ideia central: **colocar a criação perto de onde faz sentido no domínio**, para manter baixo acoplamento e alta coesão.

Dois cuidados importantes:

- Creator **não é regra absoluta**: é uma heurística. Se aplicar Creator causar forte acoplamento com detalhes de construção, vale considerar Factory ou um serviço/fábrica bem nomeado.
- Creator **não é "qualquer um cria qualquer coisa"**: evite objetos-deus e objetos distantes criando coisas sem relação com eles.

## Exemplos simples

### Exemplo 1 — Composição/Agregação (Creator forte)

- Conceitos: `Pedido` e `ItemDoPedido`.
- Se `Pedido` mantém a lista de itens e precisa garantir invariantes (quantidade > 0, produto ativo, etc.), faz sentido `Pedido` criar `ItemDoPedido` ao adicionar um item.

### Exemplo 2 — Dados necessários para inicialização

- Conceitos: `Reserva` e `Periodo`.
- Se `Reserva` recebe `dataInicio`/`dataFim` e sempre precisa construir um `Periodo` válido, `Reserva` é bom Creator de `Periodo`.

### Exemplo 3 — Quando Creator começa a doer

- Conceitos: `Pagamento` exige muitos detalhes (meio de pagamento, antifraude, arredondamentos, moeda).
- Se o domínio exigir múltiplas variantes e regras complexas, Creator dentro de `Pedido` pode virar acoplamento pesado. Aí normalmente emerge um conceito explícito (ex.: `FabricaDePagamento`/`PoliticaDePagamento`).

## Casos de borda

- **Criação com invariantes fortes**: se a criação precisa validar regras, Creator tende a ficar em quem governa a consistência (frequentemente o root do agregado).
- **Ciclos de dependência**: se aplicar Creator cria dependência circular entre conceitos, é sinal para rever o recorte.
- **Muitos parâmetros**: pode indicar conceito faltando (objeto de valor) ou necessidade de encapsular a criação.
- **Persistência/infrastrutura vazando**: se Creator empurra a conhecer ORM/IDs de banco, é alerta de vazamento de responsabilidade.

## Erros comuns

- Centralizar criação em um "Manager/Service" genérico sem motivo do domínio
- Espalhar criação em qualquer lugar, criando inconsistência e duplicação de validações
- Confundir Creator com Factory
- Fazer o UI/Controller criar objetos de domínio diretamente sem necessidade

## Boas práticas

- Prefira que o "dono" da relação crie (especialmente quando precisa manter regras de consistência)
- Mantenha a criação expressiva na linguagem do domínio: `pedido.adicionarItem(...)` comunica mais que `new ItemDoPedido(...)` espalhado
- Use Creator para reduzir acoplamento: o criador ideal é quem já precisa conhecer o criado por motivos do domínio
- Reavalie quando a construção ficar complexa: deixe isso puxar um conceito novo (policy/spec/factory)

## Resumo

- **Creator** é uma heurística para escolher o responsável por criar objetos.
- Bons criadores: quem contém/registra/usa intensamente o objeto, ou quem tem os dados para inicializá-lo.
- Objetivo: baixo acoplamento, alta coesão e invariantes protegidas.
- Quando a criação fica complexa/variável, pode emergir a necessidade de Factories/Policies.

## Exercício

Escolha um mini-domínio (pode ser e-commerce, agenda, delivery, cursos, banco). Defina **3 conceitos** e **2 relações** entre eles. Então:

1. Liste quais objetos precisam criar quais outros no fluxo principal.
2. Para cada criação, diga quem é o Creator e justifique usando pelo menos 2 critérios.
3. Identifique uma criação que não deveria ficar no Creator e explique qual conceito poderia emergir depois.

## Resposta (exemplo)

Domínio escolhido: **delivery de comida**.

### Conceitos e relações

| Conceito | Papel |
|----------|-------|
| `Pedido` | Agregado que representa um pedido do cliente |
| `ItemDoPedido` | Linha de item dentro do pedido |
| `TaxaDeEntrega` | Valor calculado com base na zona/distância |

**Relações:**

1. `Pedido` **contém** vários `ItemDoPedido` (composição dentro do agregado)
2. `Pedido` **possui** uma `TaxaDeEntrega` (calculada a partir do endereço de entrega)

### 1) Objetos que precisam criar outros (fluxo principal)

| Criação | Momento no fluxo |
|---------|------------------|
| `Pedido` → `ItemDoPedido` | Ao adicionar um produto ao pedido |
| `Pedido` → `TaxaDeEntrega` | Ao confirmar o endereço de entrega |
| `Pedido` → `Pagamento` | Ao finalizar o checkout (candidato problemático) |

### 2) Creator e justificativas

#### `Pedido` cria `ItemDoPedido`

**Critérios aplicados:**

- **Registra**: `Pedido` mantém a coleção de itens
- **Tem os dados**: conhece produto, quantidade e preço unitário no momento da adição
- **Governa invariantes**: garante quantidade > 0, produto disponível, limite de itens

**Justificativa:** `Pedido` é o dono natural da relação; encapsular a criação em `adicionarItem(...)` protege regras e evita `ItemDoPedido` órfão fora do agregado.

#### `Pedido` cria `TaxaDeEntrega`

**Critérios aplicados:**

- **Contém/possui**: `TaxaDeEntrega` faz parte do estado do pedido confirmado
- **Tem os dados**: já possui endereço/zona e subtotal para calcular a taxa

**Justificativa:** a taxa é derivada do contexto do pedido; criar dentro de `confirmarEndereco(...)` ou `calcularEntrega(...)` mantém coesão.

### 3) Criação que NÃO deveria ficar no Creator simples

#### `Pedido` → `Pagamento` (problemático)

**Por quê não:**

- A criação de `Pagamento` envolve múltiplas variantes (cartão, PIX, voucher corporativo)
- Regras de antifraude, parcelamento e arredondamento por moeda aumentam complexidade
- `Pedido` ficaria acoplado a detalhes de meios de pagamento que mudam com frequência

**Conceito que poderia emergir:**

- `FabricaDePagamento` ou `PoliticaDePagamento` — responsável por escolher a estratégia correta e construir o `Pagamento` válido, mantendo `Pedido` focado no ciclo de vida do pedido
