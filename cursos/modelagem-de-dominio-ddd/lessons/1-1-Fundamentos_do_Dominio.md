---
module_number: 1
lesson_in_module: 1
lesson_number: 1-1
lesson_name: Fundamentos do Domínio
captured_date: 2026-07-02
course: modelagem-de-dominio-ddd
---

# Aula: Fundamentos do Domínio

### 1. Introdução

Nesta lição você vai aprender o que significa “domínio” em software e por que esse conceito é a base para modelagem efetiva. Compreender o domínio é essencial para construir sistemas cujo design reflita corretamente as regras e necessidades do negócio. Isso é útil sempre que você precisa transformar conhecimentos de especialistas em software confiável e alinhado à realidade.

### 2. Teoria

- Um **domínio** é o conjunto de conceitos, regras e atividades que descrevem um campo específico da realidade que o software deve suportar.
- Em DDD, o domínio não é o código: é o conhecimento sobre o negócio.
- Exemplos de domínios: vendas, saúde, logística, educação, finanças.
- O objetivo da modelagem de domínio é criar um modelo que capture a essência dessa área e sirva como base para as decisões do software.
- Um bom modelo de domínio:
  - foca nos termos e regras usados pelos especialistas;
  - separa o que pertence ao negócio do que pertence à tecnologia;
  - ajuda a evitar que o software seja guiado apenas por detalhes de implementação.

### 3. Exemplos simples

- Em um sistema de comércio eletrônico, o domínio inclui termos como `Pedido`, `Cliente`, `Produto`, `Preço`, `Pagamento` e `Entrega`.
- Em uma biblioteca, o domínio inclui `Livro`, `Empréstimo`, `Membro`, `Vencimento` e `Multa`.
- Note que a mesma implementação técnica pode existir em vários contextos; o que muda é o significado desses conceitos no domínio.

### 4. Edge Cases

- Nem tudo na aplicação faz parte do domínio. Por exemplo, autenticação de usuário ou logs são geralmente infraestrutura, não domínio.
- Alguns domínios são muito amplos. “Financeiro” sozinho pode ser vago; é preferível identificar subdomínios como `Contas a Pagar` ou `Conciliação Bancária`.
- Às vezes há vários domínios em um mesmo sistema. Isso exige cuidado para não misturar conceitos de domínios diferentes.

### 5. Erros comuns

- Confundir domínio com tecnologia: pensar que o domínio é “SQL”, “API REST” ou “microserviço”.
- Modelar antes de entender: criar classes e tabelas sem primeiro compreender as regras e o vocabulário do negócio.
- Usar termos ambíguos ou técnicos no lugar da linguagem dos especialistas.
- Tratar o domínio como detalhe menor em vez de como núcleo do design.

### 6. Boas práticas

- Comece pelo negócio: escute especialistas e identifique os principais termos e regras.
- Use a **linguagem ubíqua**: adote os nomes que o domínio já usa e faça-os prevalecer no modelo.
- Separe o domínio da infraestrutura: mantenha o conhecimento do negócio isolado de detalhes técnicos.
- Valide rapidamente com pessoas que conhecem o domínio para evitar suposições erradas.
- Mantenha o modelo simples no início; adicione complexidade somente quando o domínio realmente exigir.

### 7. Resumo

O domínio é o conhecimento do negócio que o software deve representar. Entender o domínio é crucial porque orienta a modelagem, reduz erros e faz o sistema ficar mais alinhado com as necessidades reais. Não confunda domínio com tecnologia: o primeiro é sobre significado e regras, o segundo é sobre como o software será construído.

### 8. Exercício

Descreva o domínio de um sistema para gerenciar uma biblioteca de empréstimo de livros. Identifique:
- O que é o domínio principal;
- Pelo menos três termos importantes do domínio;
- Uma regra simples que esse domínio deve respeitar.

Se quiser, posso revisar sua descrição antes de prosseguirmos para a próxima lição.
