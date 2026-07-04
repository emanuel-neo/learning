---
lesson_number: 2-3
lesson_name: Asking the Right Questions
captured_date: 2026-07-04
course: modelagem-de-dominio-ddd
module: Module 2 — Knowledge Crunching
---

# 📚 Aula: Asking the Right Questions

**Curso:** Modelagem de Domínio e Domain-Driven Design  
**Módulo 2 — Knowledge Crunching**  
**Lição:** Asking the Right Questions

---

## 1. Introdução

Nesta aula, você vai aprender a formular perguntas estratégicas que revelam a estrutura, as intenções e as restrições do domínio durante as entrevistas com especialistas.

**Por que isso é importante?**  
Saber fazer as perguntas certas é a diferença entre coletar informações superficiais e descobrir o verdadeiro modelo do negócio. Um entrevistador habilidoso consegue extrair conceitos, regras e relacionamentos que os especialistas nem sabem que sabem.

**Onde será útil?**  
Em toda interação com domain experts — entrevistas formais, reuniões de discovery, sessões de Event Storming, validação de modelos, e até na leitura de documentação existente.

---

## 2. Teoria

### O problema das perguntas ruins

Perguntas genéricas como *"O que você faz?"* ou *"Como funciona esse processo?"* geram respostas vagas. O especialista não sabe o que você precisa saber, então ele responde no nível mais alto possível.

### O princípio fundamental: pergunte sobre o **concreto**, não sobre o **abstrato**

Especialistas pensam em termos de casos específicos, exceções que ocorreram, decisões difíceis que tomaram. Se você perguntar sobre o fluxo "normal", vai perder 80% do conhecimento valioso.

### Tipos de pergunta

| Tipo | Objetivo | Exemplo |
|------|----------|---------|
| **Abertas** | Explorar território desconhecido | "Conte-me sobre um dia difícil no trabalho." |
| **Fechadas** | Confirmar um entendimento | "Então o pedido só pode ser cancelado antes do faturamento?" |
| **Hipotéticas** | Testar limites do modelo | "O que aconteceria se um cliente tentasse comprar um produto esgotado?" |
| **Comparativas** | Descobrir critérios de decisão | "Qual a diferença entre um cliente VIP e um cliente comum?" |
| **De rastreamento** | Seguir uma cadeia de eventos | "E depois que o pagamento é aprovado, o que acontece?" |
| **De exceção** | Revelar regras implícitas | "Já aconteceu de algo dar errado nesse processo? O que foi feito?" |

### A técnica dos 5 Porquês

Pergunte "por quê?" sucessivamente para cavar mais fundo:

1. "Por que o pedido foi rejeitado?" → "Crédito insuficiente."
2. "Por que o crédito era insuficiente?" → "O cliente tinha uma dívida anterior."
3. "Por que a dívida anterior não foi detectada antes?" → "O sistema de crédito não se comunica com o sistema de cobrança."

Cada resposta revela um conceito ou regra do domínio.

### Perguntas para descobrir conceitos

- "Quais são as coisas mais importantes com que você lida no seu dia?"
- "Que palavras ou termos são usados aqui que um novo funcionário precisaria aprender?"
- "O que precisa existir para que [ação] aconteça?"
- "Quem pode autorizar [decisão]?"
- "O que acontece quando [regra] é violada?"

---

## 3. Exemplos Simples

### Exemplo 1: Sistema de biblioteca

**Pergunta genérica (ruim):**  
> "Como funciona o empréstimo de livros?"

**Perguntas concretas (boas):**  
- "O que impede um usuário de pegar um livro emprestado?" → *Regras: multa pendente, limite de livros atingido, livro reservado.*
- "O que acontece se um livro for devolvido com danos?" → *Conceito: responsabilidade por danos, taxa de reparo.*
- "Quem pode fazer uma reserva de livro?" → *Conceito: tipos de usuário (aluno, professor, visitante).*

### Exemplo 2: E-commerce

**Pergunta genérica (ruim):**  
> "Como funciona o checkout?"

**Perguntas concretas (boas):**  
- "O que acontece se o estoque diminuir enquanto o cliente está pagando?" → *Regra: reserva de estoque temporária.*
- "Um pedido pode ser alterado depois de pago?" → *Conceito: estados do pedido (pendente, pago, em separação, enviado).*
- "Qual a diferença entre um cupom de desconto e um vale-presente?" → *Conceitos distintos com comportamentos diferentes.*

---

## 4. Edge Cases

- **Especialista que responde com "depende":** Isso é um sinal de que existe uma regra condicional. Pergunte: "Do que depende?" para revelar a condição.
- **Silêncio ou hesitação:** Pode indicar que o conceito é tão intuitivo para o especialista que ele nunca parou para formalizá-lo. Reformule a pergunta de outra maneira.
- **Respostas contraditórias:** O mesmo especialista pode dar respostas diferentes em momentos diferentes. Isso revela ambiguidades no domínio que precisam ser resolvidas.
- **Especialista que fala de solução técnica, não de domínio:** Redirecione: "Entendo que o sistema faz isso, mas *por que* essa regra existe? Qual o objetivo de negócio?"
- **Múltiplos especialistas com respostas diferentes:** Isso é comum e valioso — cada um tem uma visão parcial. Documente as diferenças e busque reconciliação.

---

## 5. Erros Comuns

| Erro | Por que acontece | Como evitar |
|------|-----------------|-------------|
| Fazer perguntas sim/não demais | Preguiça ou pressa | Prefira perguntas abertas no início |
| Aceitar a primeira resposta como verdade | Falta de ceticismo saudável | Pergunte "por quê?" pelo menos 3 vezes |
| Usar jargão técnico | Vício do desenvolvedor | Use a linguagem do especialista |
| Interromper o especialista | Ansiedade por respostas | Deixe o especialista terminar; o ouro está nos desvios |
| Fazer perguntas muito amplas | Falta de preparo | Estude o domínio básico antes da entrevista |
| Não registrar respostas literais | Confiar na memória | Anote frases exatas do especialista — elas revelam a linguagem ubíqua |

---

## 6. Melhores Práticas

1. **Prepare um roteiro, mas esteja pronto para abandoná-lo.** O roteiro dá direção; a flexibilidade captura o inesperado.
2. **Pergunte sobre exemplos específicos.** "Me conte sobre um caso real" gera respostas muito mais ricas que "me explique o processo".
3. **Use o silêncio a seu favor.** Depois de uma pergunta, espere. O especialista vai preencher o silêncio com mais informação.
4. **Valide seu entendimento em voz alta.** "Deixa eu ver se entendi: você está dizendo que..." — isso força o especialista a confirmar ou corrigir.
5. **Pergunte sobre o que **não** acontece.** "O que nunca poderia acontecer nesse cenário?" revela invariantes.
6. **Documente perguntas que funcionaram bem.** Crie um repositório pessoal de perguntas eficazes para reutilizar em projetos futuros.

---

## 7. Resumo da Aula

- Perguntas genéricas produzem respostas genéricas. Perguntas concretas revelam o domínio real.
- Use diferentes tipos de pergunta: abertas, fechadas, hipotéticas, comparativas, de rastreamento e de exceção.
- A técnica dos 5 Porquês ajuda a cavar fundo no conhecimento do especialista.
- Silêncio, hesitação e contradições são oportunidades, não problemas.
- Sempre registre as palavras exatas do especialista — elas são a matéria-prima da Linguagem Ubíqua.

---

## 8. Exercício

Você está modelando um sistema de **reservas de salas de reunião** em uma empresa. Você entrevistou o gerente administrativo e ele disse:

> "As salas podem ser reservadas por qualquer funcionário, mas algumas salas são prioritárias para diretores. Se um diretor precisar de uma sala que já está reservada, a reserva existente pode ser cancelada, mas o funcionário precisa ser avisado com pelo menos 2 horas de antecedência."

**Sua tarefa:** Formule **5 perguntas** que você faria para descobrir conceitos, regras e ambiguidades escondidas nessa afirmação. Para cada pergunta, explique:
- O tipo de pergunta (aberta, fechada, hipotética, etc.)
- Qual conceito ou regra você espera descobrir com ela

---

## Resposta do Exercício

### Pergunta 1 — Hipotética

**"O que acontece se um diretor precisar de uma sala prioritária com menos de 2 horas de antecedência? A reserva existente não pode ser cancelada?"**

- **Tipo:** Hipotética (testa o limite da regra)
- **Conceito/Regra esperado:** A regra dos "2 horas" é um limite rígido ou flexível? Existe uma hierarquia de prioridade que pode sobrepor a regra em emergências? Isso revela se há **exceções à regra** e se existem **níveis de prioridade** entre diretores.

### Pergunta 2 — Comparativa

**"Qual a diferença entre uma sala prioritária e uma sala comum? Elas são fisicamente diferentes ou é apenas uma classificação?"**

- **Tipo:** Comparativa
- **Conceito/Regra esperado:** O conceito de **tipo de sala** (prioritária vs. comum). Isso pode ser um atributo ou uma categoria com regras próprias. Também revela se a "prioridade" é uma propriedade da sala ou uma permissão associada ao cargo do funcionário.

### Pergunta 3 — De rastreamento

**"Quando a reserva existente é cancelada por um diretor, o funcionário que perdeu a sala pode fazer alguma coisa? Ele pode contestar? Pode pedir outra sala?"**

- **Tipo:** De rastreamento (segue a cadeia de eventos após o cancelamento)
- **Conceito/Regra esperado:** O **fluxo de compensação** — o sistema oferece uma sala alternativa? O funcionário tem direito de prioridade em outra reserva? Isso revela se existe um **processo de notificação e resolução** e se há **garantias** para o funcionário prejudicado.

### Pergunta 4 — De exceção

**"Já aconteceu de dois diretores quererem a mesma sala no mesmo horário? Como foi resolvido?"**

- **Tipo:** De exceção (busca casos reais de conflito)
- **Conceito/Regra esperado:** A **hierarquia entre diretores** — existe uma ordem de precedência (diretor mais antigo, diretor de área específica)? Ou a regra é "quem pedir primeiro"? Isso revela se há **níveis dentro do próprio cargo de diretor** e como o **conflito de mesma prioridade** é resolvido.

### Pergunta 5 — Aberta + 5 Porquês

**"Por que algumas salas são prioritárias para diretores?"**  
*(após a resposta, perguntar "por quê?" novamente)*

- **Tipo:** Aberta (exploratória) + técnica dos 5 Porquês
- **Conceito/Regra esperado:** A **motivação de negócio** por trás da regra. Pode ser: confidencialidade de reuniões de diretoria, necessidade de salas maiores para mais participantes, status organizacional, etc. Cada "porquê" revela uma camada mais profunda do domínio. Exemplo:
  1. "Por que são prioritárias?" → "Porque diretores tomam decisões importantes."
  2. "Por que isso exige prioridade?" → "Porque reuniões de diretoria não podem esperar."
  3. "Por que não podem esperar?" → "Porque decisões estratégicas têm prazos."
  
  Isso revela o **propósito real** da regra, que pode levar a um modelo mais fiel.

### Conceitos descobertos com essas perguntas:

| Conceito | Descrição |
|----------|-----------|
| **Tipo de Sala** | Sala comum vs. sala prioritária |
| **Hierarquia de Prioridade** | Diretores têm prioridade, mas pode haver níveis entre eles |
| **Janela de Cancelamento** | Regra dos 2 horas — pode ter exceções |
| **Compensação** | O que o funcionário prejudicado recebe em troca |
| **Conflito de Mesma Prioridade** | Como resolver quando dois diretores disputam a mesma sala |
| **Motivação de Negócio** | Por que a regra existe (decisões estratégicas, prazos, confidencialidade) |