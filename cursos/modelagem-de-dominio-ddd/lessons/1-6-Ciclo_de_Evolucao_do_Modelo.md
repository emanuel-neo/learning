---
module_number: 1
lesson_in_module: 6
lesson_number: 1-6
lesson_name: Ciclo de Evolução do Modelo
captured_date: 2026-07-04
course: modelagem-de-dominio-ddd
---

# Aula: Ciclo de Evolução do Modelo

## 1. Introduction

Nesta aula, você aprenderá como modelos de domínio evoluem ao longo do tempo em resposta a feedback e mudanças nos requisitos do negócio.

**Por que isso importa:** Modelos não são criados uma vez e mantidos para sempre. Eles são artefatos vivos que devem se adaptar conforme o entendimento do domínio amadurece e o negócio muda.

**Onde será útil:** Em qualquer projeto de software onde você precisa manter alinhamento entre código e regras de negócio ao longo de sprints, releases ou anos de desenvolvimento.

## 2. Theory

### O Ciclo de Evolução do Modelo

Um modelo de domínio passa por um ciclo contínuo de refinamento:

**Fase 1: Modelo Inicial**
- Baseado no conhecimento disponível no momento
- Contém conceitos explícitos claros
- Inclui suposições explícitas e implícitas

**Exemplo prático:**
```
Sistema de biblioteca - Modelo inicial:
- Livro (título, autor, ISBN)
- Usuário (nome, email)
- Empréstimo (data_devolução)

Conceitos implícitos não documentados:
- Um livro pode ter múltiplas cópias
- Usuários têm prazo de empréstimo baseado em categoria
```

**Fase 2: Descoberta de Lacunas**
- Novos requisitos surgem
- Cenários não previstos aparecem
- Especialistas de domínio revelam nuances

Exemplo de descoberta:
```
"Precisamos de reservas quando todas as cópias estão emprestadas"
"Professores têm prazo dobrado"
"Há livros de referência que não saem da biblioteca"
```

**Fase 3: Refinamento Iterativo**
- Modelo é ajustado para acomodar descobertas
- Novos conceitos são adicionados
- Conceitos existentes são refinados ou divididos

Resultado do refinamento:
```
Modelo atualizado:
- Livro (título, autor, ISBN, tipo: normal/referência)
- Exemplar (código único, estado: disponível/reservado/emprestado)
- Usuário (nome, email, categoria: normal/professor)
- Categoria (prazo_dias)
- Empréstimo (data_devolução_calculada)
- Reserva (fila_de_espera)
```

**Fase 4: Validação**
- Validar com especialistas de domínio
- Testar em cenários reais
- Garantir que invariantes são preservadas

**Fase 5: Ciclo Reinicia**
- Novas mudanças de negócio
- Novos aprendizados
- Retorno à Fase 2

### Princípios de Evolução

**Iteração sobre big-bang:** Mudanças pequenas e frequentes são preferíveis a reformulações completas.

**Por quê:** Reduz risco, permite validação contínua e mantém o modelo utilizável durante todo o processo.

**Feedback como input:** Cada interação com o sistema e cada reunião com especialistas são oportunidades de aprendizado.

**Documentação:** Mantenha registro de mudanças e motivações para decisões tomadas.

### Sinais queindicam Necessidade de Evolução

1. **Regras de negócio novas não se encaixam:** Conceito atual não suporta novo requisito sem hack ou exceção
2. **Validações espalhadas:** Mesma regra implementada em múltiplos lugares
3. **Especialistas usam termos não mapeados:** Vocabulário do código difere do vocabulário dos especialistas
4. **Testes difíceis:** Lógica de domínio é complexa de testar devido a estrutura atual

## 3. Simples Examples

**Exemplo 1: Sistema de Pedidos**

**Iteração 1 (MVP simples):**
```python
class Pedido:
    def __init__(self, cliente, itens, total):
        self.cliente = cliente
        self.itens = itens
        self.total = total
        self.status = "criado"
```

**Descoberta após primeira release:**
- Clientes VIP têm desconto progressivo
- Pedidos podem ser parcelados
- Alguns itens possuem estoque limitado

**Iteração 2:**
```python
class Pedido:
    def __init__(self, cliente, itens):
        self.cliente = cliente
        self.itens = self._validar_itens(itens)
        self.status = "rascunho"
        self.descontos = []
        self.parcelamento = None
    
    def calcular_total(self):
        subtotal = sum(item.preco for item in self.itens)
        return subtotal - sum(d.valor for d in self.descontos)
    
    def confirmar(self):
        if not self._verificar_estoque():
            raise EstoqueInsuficienteError()
        self.status = "confirmado"
```

## 4. Edge Cases

**Evolução sem quebra de contrato:**
- Quando mudar conceitos existentes, considere impacto em código existente
- Use versionamento ou adapters para transições graduais

**Modelo "perfeito" é mito:**
- Busque "bom o suficiente" que resolve problemas atuais
- Deixe espaço para evolução, não tente prever todo futuro

**Resistência a mudanças:**
- Equipes podem se apegar a modelos antigos por familiaridade
- Mudanças requerem comunicação clara do porquê

**Performance vs Clareza:**
- Modelo conceitual ideal pode ter custo computacional
- Decisões arquiteturais devem balancear ambos

## 5. Common Mistakes

**Mistake 1: Over-engineering inicial**
- Criar modelo super complexo antecipando necessidades futuras
- **Solução:** Modele para necessidades atuais, deixe pontos de extensão

**Mistake 2: Modelo fossilizado**
- Nunca revisitar ou refatorar modelo após implementação inicial
- **Solução:** Reserve tempo em cada sprint para revisão do modelo

**Mistake 3: Mudanças sem documentação**
- Alterar código sem atualizar documentação conceitual
- **Solução:** Mantenha documentação sincronizada com código

**Mistake 4: Refatoração massiva frequentemente**
- Mudar tudo ao mesmo tempo sempre que aprende algo novo
- **Solução:** Priorize mudanças baseadas em valor de negócio

## 6. Best Practices

**Prática 1: Versionamento Semântico do Modelo**
- Documente versões do modelo com data e motivação
- Facilita comunicação e rollback quando necessário

**Prática 2: Event Storming Periódico**
- Reúna especialistas regularmente para revisitar modelo
- Identifique lacunas e ambiguidades proativamente

**Prática 3: Exemplos Executáveis**
- Mantenha código exemplo que ilustra uso do modelo
- Serve como documentação viva e teste de sanidade

**Prática 4: Feedback Contínuo**
- Estabeleça canal aberto com especialistas de domínio
- Cada reunião é oportunidade de validar/ajustar modelo

**Prática 5: Medição de Acoplamento/Coesão**
- Monitore métricas de qualidade do modelo
- Sinais de degradação indicam necessidade de refatoração

## 7. Lesson Summary

**Modelos evoluem inexoravelmente:**
- Eles são artefatos vivos, não documentos estáticos
- Evolução é normal e esperada, não sinal de falha

**O ciclo de evolução:**
1. Modelo inicial baseado em conhecimento atual
2. Descoberta de lacunas via uso e feedback
3. Refinamento iterativo do modelo
4. Validação contínua com especialistas
5. Retorno ao passo 2

**Sinais queindicam evolução necessária:**
- Novas regras não se encaixam naturalmente
- Mesma validação repetida em múltiplos lugares
- Vocabulário divergente entre código e especialistas
- Testes complexos desnecessariamente

**Práticas que ajudam:**
- Iteração pequena e frequente
- Documentação de mudanças e motivações
- Validação contínua com domínio
- Métricas de qualidade do modelo

## 8. Exercise

**Exercício: Evolução de Modelo de E-commerce**

Você recebeu um modelo inicial de sistema de e-commerce:

```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Pedido:
    def __init__(self, cliente, produtos):
        self.cliente = cliente
        self.produtos = produtos
        self.total = sum(p.preco for p in produtos)
```

**Cenário:** Após 3 meses em produção, os seguintes requisitos surgem:
1. Produtos podem ter variações (tamanho, cor) com preços diferentes
2. Clientes podem ter múltiplos endereços de entrega
3. Pedidos podem ter múltiplos itens do mesmo produto com quantidades
4. Há produtos que só vendem em unidades (não fracionáveis)
5. Cupons de desconto com regras variadas (valor fixo, percentual, mínimo)

**Tarefa:** Documente como você evoluiria este modelo:
- Liste os novos conceitos necessários
- Indique quais conceitos existentes precisam ser modificados
- Escreva pseudocódigo ou descrição textual das mudanças
- Justifique cada decisão baseando-se nos princípios desta aula

---

## Resposta do Exercício

### Novos Conceitos Necessários

1. **VariaçãoProduto** — representa uma combinação específica de atributos como tamanho e cor, com preço próprio
2. **Endereco** — entidade com identidade própria para múltiplos endereços de entrega
3. **ItemPedido** — entidade que representa a linha de item no pedido, incluindo produto, variação, quantidade e preço no momento da compra
4. **Cupom** — entidade com regras de aplicação, validade e cálculo de desconto
5. **TipoDesconto** — enumeração ou estratégia para diferentes regras de desconto

### Conceitos Existentes Modificados

**Produto (modificado):**
- Antes: Apenas nome e preço único
- Depois: Separar em Produto (pai, com atributos comuns) e VariaçãoProduto (combinações específicas)

**Pedido (modificado):**
- Antes: Lista simples de produtos
- Depois: Lista de objetos ItemPedido, com quantidades e referências a VariaçãoProduto

**Cliente (modificado):**
- Antes: Sem endereços
- Depois: Coleção de objetos Endereco, com indicação de endereço padrão

### Modelo Evoluído

```python
class Produto:
    def __init__(self, nome, sku):
        self.nome = nome
        self.sku = sku
        self.variacoes = []
        self.vendido_por_unidade = False
    
    def adicionar_variacao(self, variacao):
        self.variacoes.append(variacao)

class VariaçãoProduto:
    def __init__(self, produto, atributos, preco, codigo_barras):
        self.produto = produto
        self.atributos = atributos  # {"tamanho": "M", "cor": "Azul"}
        self.preco = preco
        self.codigo_barras = codigo_barras

class Endereco:
    def __init__(self, rua, numero, cidade, cep, principal=False):
        self.rua = rua
        self.numero = numero
        self.cidade = cidade
        self.cep = cep
        self.principal = principal

class Cliente:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
        self.enderecos = []
    
    def adicionar_endereco(self, endereco):
        if endereco.principal:
            for e in self.enderecos:
                e.principal = False
        self.enderecos.append(endereco)
    
    def endereco_principal(self):
        for e in self.enderecos:
            if e.principal:
                return e
        return self.enderecos[0] if self.enderecos else None

class ItemPedido:
    def __init__(self, variacao, quantidade, endereco_entrega):
        self.variacao = variacao
        self.quantidade = quantidade
        self.endereco_entrega = endereco_entrega
        self.preco_unitario = variacao.preco
    
    def subtotal(self):
        return self.preco_unitario * self.quantidade

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.itens = []
        self.cupons = []
        self.status = "rascunho"
        self.data_criacao = datetime.now()
    
    def adicionar_item(self, variacao, quantidade):
        if variacao.produto.vendido_por_unidade and quantidade != 1:
            raise ValueError("Produto só pode ser vendido em unidades")
        endereco = self.cliente.endereco_principal()
        item = ItemPedido(variacao, quantidade, endereco)
        self.itens.append(item)
    
    def adicionar_cupom(self, cupom):
        if cupom.valido():
            self.cupons.append(cupom)
    
    def calcular_subtotal(self):
        return sum(item.subtotal() for item in self.itens)
    
    def calcular_descontos(self):
        total_descontos = 0
        subtotal = self.calcular_subtotal()
        for cupom in self.cupons:
            total_descontos += cupom.calcular_desconto(subtotal)
        return total_descontos
    
    def total(self):
        return self.calcular_subtotal() - self.calcular_descontos()
    
    def confirmar(self):
        if not self.itens:
            raise ValueError("Pedido vazio")
        self.status = "confirmado"

class Cupom:
    def __init__(self, codigo, tipo, valor, valor_minimo=None, validade=None):
        self.codigo = codigo
        self.tipo = tipo  # "percentual", "valor_fixo"
        self.valor = valor
        self.valor_minimo = valor_minimo
        self.validade = validade
    
    def valido(self):
        if self.validade and datetime.now() > self.validade:
            return False
        return True
    
    def calcular_desconto(self, subtotal):
        if self.valor_minimo and subtotal < self.valor_minimo:
            return 0
        if self.tipo == "percentual":
            return subtotal * (self.valor / 100)
        elif self.tipo == "valor_fixo":
            return min(self.valor, subtotal)
        return 0
```

### Justificativa das Decisões

**Separação Produto/Variação:**
- Princípio aplicado: Refinamento iterativo com base em descoberta de novos requisitos
- Justificativa: Necessário modelar múltiplos atributos (cor, tamanho) com preços distintos sem duplicar dados comuns

**ItemPedido como entidade separada:**
- Princípio aplicado: Capturar quantidades e preços no momento da compra (imutabilidade histórica)
- Justificativa: Evita que mudanças futuras no preço da variação alterem pedidos já feitos

**Endereco como entidade própria:**
- Princípio aplicado: Responsabilidade única e identidade
- Justificativa: Clientes podem ter múltiplos endereços com diferentes propósitos (casa, trabalho)

**Cupom com Strategy pattern:**
- Princípio aplicado: Evitar condicionais complexos
- Justificativa: Novos tipos de desconto podem ser adicionados sem modificar lógica existente

**Validações no domínio:**
- Princípio aplicado: Validar regras de negócio próximo aos dados que operam
- Justificativa: Impede estado inválido antes mesmo de persistir

### Sinais de Evolução Ilustrados

1. ✅ Regras que não se encaixavam (produtos com variações)
2. ✅ Validações centralizadas (quantidade por unidade)
3. ✅ Vocabulário alinhado com especialistas (usando termos como "variação", "cupom")
4. ✅ Evolução incremental sem quebra de modelo conceitual inicial

### Próximos Passos Possíveis (não implementados agora)

- Estoque por variação
- Histórico de preços
- Regras de aplicação de cupom por categoria de produto
- Endereços com contexto (tipo: entrega/cobrança)
