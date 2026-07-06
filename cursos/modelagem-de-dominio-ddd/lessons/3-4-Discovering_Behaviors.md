---
module_number: 3
lesson_in_module: 4
lesson_number: 3-4
lesson_name: Discovering Behaviors
captured_date: 2026-07-06
course: modelagem-de-dominio-ddd
---

# Lição: Discovering Behaviors

## 1. Introduction

Nesta lição, você aprenderá a identificar e documentar os **comportamentos** — ações e operações — que pertencem a cada conceito de domínio. Você entenderá por que comportamentos bem definidos diferenciam um modelo rico de uma simples estrutura de dados, e como eles encapsulam as regras de negócio do sistema. Essa habilidade é fundamental para transformar conceitos abstratos em objetos de software com responsabilidades claras.

## 2. Theory

### O que é um comportamento?

Um **comportamento** é uma ação ou operação que um conceito de domínio pode executar. Diferente de dados estáticos (atributos), comportamentos representam **o que o objeto faz**, não apenas o que ele é.

- Comportamentos são **verbos**: `depositar()`, `cancelar()`, `aprovar()`.
- Cada comportamento modific ou consulta o estado interno do objeto.
- Comportamentos encapsulam **regras de negócio** — apenas o próprio objeto deve alterar seu estado de forma consistente.

### Relação com responsibilities

Na lição anterior, vimos *responsibilities* como responsabilidades amplas. Aqui, refinamos: behaviors são os **métodos específicos** que implementam essas responsabilidades.

- Responsibility: "Gerenciar saldo" → **Behaviors**: `depositar(valor)`, `sacar(valor)`, `calcularJuros()`.
- Cada comportamento traduz uma responsabilidade em uma **operação executável**.

### Information Expert heuristic

Seguindo a Heurística do Information Expert (próximo módulo), atribuímos comportamentos à classe que possui as **informações necessárias** para executá-los.

Exemplo: `Conta` sabe seu saldo → ela deve implementar `sacar()`. Nenhuma outra classe deve modificar o saldo diretamente.

## 3. Simple Examples

**Domínio: Conta Bancária**
- `depositar(valor)`: aumenta o saldo, registra transação.
- `sacar(valor)`: reduz o saldo se houver limite.
- `transferir(destino, valor)`: movimenta recursos entre contas (comportamento composto).

**Domínio: Pedido de Loja**
- `adicionarItem(produto, quantidade)`: adiciona linha ao pedido.
- `removerItem(produto)`: remove item se permitido.
- `finalizar()`: transição de estado, não aceita mais alterações.

**Domínio: Nota Fiscal**
- `emitir()`: gera número, calcula impostos, persiste.
- `cancelar()`: apenas se dentro do prazo legal.

## 4. Edge Cases

1. **Comportamentos condicionais por estado**: `sacar()` é válido apenas se conta estiver ativa.
2. **Comportamentos que retornam valores**: `calcularTotal()` — consulta pura sem efeitos colaterais.
3. **Comportamentos compartilhados entre conceitos**: se duas classes precisam da mesma lógica, pode ser um **Domain Service** (não força-se comportamento em quem não tem os dados).
4. **Comportamentos dependentes de contexto**: regras diferentes por jurisdição, moeda ou perfil de cliente.
5. **Comportamentos assíncronos**: `confirmarPagamento()` que dispara eventos futuros (ônus eventual, compensações).

## 5. Common Mistakes

- **Modelo anêmico**: entidades só com getters/setters; lógica vai parar em serviços ou controllers. Isso quebra encapsulamento.
- **God object**: uma classe concentra todos os comportamentos do sistema, quebrando coesão e Single Responsibility.
- **Duplicação de comportamentos**: implementar `cancelar()` em Pedido e em NotaFiscal quando a regra é a mesma; melhor extrair para política ou service.
- **Parâmetros booleanos como flag**: `cancelar(porCliente)` polui a chamada; prefira métodos distintos ou estratégias.
- **Comportamento no lugar errado**: `Pedido` calcula imposto — mas imposto depende de regras tributárias externas; melhor Service ou domínio `Tributo`.

## 6. Best Practices

1. **Nomeie com verbos no imperativo**: `reservar()`, `liberar()`, `recalcular()`.
2. **Mantenha operações pequenas e específicas**: cada comportamento deve executar uma ação coerente.
3. **Valide invariantes dentro dos comportamentos**: se `valor` não pode ser negativo, rejeite no `depositar()`.
4. **Command–Query Separation (CQS)**: um método faz **ou** altera estado, **ou** retorna dado; evite ambos quando possível.
5. **Dispara eventos de domínio quando mudanças relevantes acontecem**: após `finalizar()`, emite `PedidoFinalizadoEvent`.
6. **Documente pré/pós-condições na linguagem ubíqua**: descreva quando e por que o comportamento é permitido.

## 7. Lesson Summary

- Comportamentos são ações executáveis de conceitos de domínio.
- Devem ser nomeados como verbos e alocados ao *Information Expert*.
- Encapsulam regras e invariantes, evitando modelos anêmicos.
- CQS e eventos ajudam a manter clareza e rastreabilidade.

## 8. Exercise

**Contexto:** Um sistema de gerenciamento de inventário com conceitos: `Produto`, `Estoque`, `Pedido`, `Fornecedor`.

1. Para cada conceito, liste **pelo menos três comportamentos** coerentes com o domínio.
2. Indique para cada comportamento uma **pré-condição** e uma **pós-condição**.
3. Identifique ao menos um comportamento que, se implementado em `Produto`, violaria a heurística do Information Expert; explique por que e proponha onde ele deve residir.

Resolva usando apenas o conteúdo desta lição.

---

## Exercise Answer

**Contexto:** Sistema de gerenciamento de inventário com conceitos: `Produto`, `Estoque`, `Pedido`, `Fornecedor`.

### 1. Comportamentos por conceito

**Produto**
- `atualizarPreco(novoPreco)`: altera preço do produto.
- `reclassificarCategoria(novaCategoria)`: muda categoria.
- `descontinuar()`: marca como descontinuado.

**Estoque**
- `adicionarLote(produto, quantidade, validade)`: entrada de estoque.
- `removerLote(loteId, quantidade)`: saída de estoque.
- `verificarDisponibilidade(produto, quantidade)`: checa disponibilidade.

**Pedido**
- `adicionarItem(produto, quantidade)`: adiciona item.
- `removerItem(produto)`: remove item.
- `finalizar()`: confirma pedido.

**Fornecedor**
- `cadastrarProduto(produto)`: associa produto ao fornecedor.
- `atualizarPrazoEntrega(novoPrazo)`: altera prazo padrão.
- `avaliarDesempenho(nota)`: registra avaliação.

### 2. Pré e pós-condições

**Produto**
- `atualizarPreco(novoPreco)`: Pré: `novoPreco > 0` | Pós: preço atualizado.
- `reclassificarCategoria(novaCategoria)`: Pré: categoria existe no catálogo | Pós: categoria atualizada.
- `descontinuar()`: Pré: produto ativo | Pós: produto indisponível para venda.

**Estoque**
- `adicionarLote(produto, quantidade, validade)`: Pré: quantidade > 0 e validade futura | Pós: lote adicionado, quantidade em estoque aumentada.
- `removerLote(loteId, quantidade)`: Pré: quantidade <= disponível no lote | Pós: quantidade reduzida, lote removido se zerado.
- `verificarDisponibilidade(produto, quantidade)`: Pré: quantidade > 0 | Pós: retorna `boolean`.

**Pedido**
- `adicionarItem(produto, quantidade)`: Pré: produto ativo e quantidade <= estoque disponível | Pós: item adicionado, valor total recalculado.
- `removerItem(produto)`: Pré: pedido pendente | Pós: item removido, valor total recalculado.
- `finalizar()`: Pré: itens presentes e estoque reservado | Pós: pedido finalizado, estoque baixado.

**Fornecedor**
- `cadastrarProduto(produto)`: Pré: fornecedor ativo e produto válido | Pós: produto associado.
- `atualizarPrazoEntrega(novoPrazo)`: Pré: `novoPrazo > 0` | Pós: prazo atualizado.
- `avaliarDesempenho(nota)`: Pré: nota entre 0 e 5 | Pós: média recalculada.

### 3. Violação do Information Expert

**Comportamento inadequado em `Produto`:** `reservarEstoque(quantidade)`

**Por que viola:** Reservar estoque depende do estado atual do `Estoque` (quantidade disponível, lotes) e de regras de reserva que pertencem ao contexto de inventário. O `Produto` não possui essas informações — ele descreve o que é o produto, não onde ele está armazenado ou quantas unidades existem.

**Proposta correta:** O comportamento deve residir em `Estoque` (ex.: `reservar(produto, quantidade)`) ou em um *Domain Service* `ReservaService` se a lógica envolver múltiplos repositórios de estoque.

</parameter>
</write_to_file>