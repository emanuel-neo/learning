---
module_number: 2
lesson_in_module: 2
lesson_number: 2-2
lesson_name: Conduzindo Entrevistas
captured_date: 2026-07-04
course: modelagem-de-dominio-ddd
---

# Aula: Conduzindo Entrevistas

## 1. Introdução

## O que você aprenderá
Nesta aula, você aprenderá a planejar e executar entrevistas eficazes com especialistas de domínio e stakeholders para extrair conhecimento valioso sobre o negócio.

## Por que isso importa
Entrevistas são a ferramenta primária do Knowledge Crunching. Sem entrevistas bem conduzidas, você não consegue acessar o conhecimento tácito que os especialistas possuem — aquele conhecimento que não está documentado em lugar nenhum, mas que é essencial para criar um modelo de domínio preciso.

## Onde será útil
- Início de projetos novos
- Refatoração de sistemas legados
- Entendimento de regras de negócio complexas
- Criação de Ubiquitous Language
- Qualquer situação onde você precisa entender "como as coisas realmente funcionam"

---

# 2. Theory

## Preparação da Entrevista

### Antes da entrevista
1. **Defina objetivos claros**: O que você precisa descobrir?
2. **Identifique participantes**: Quem são os especialistas relevantes?
3. **Pesquise o contexto**: Entenda o básico do domínio antes de entrevistar
4. **Prepare perguntas abertas**: Evite perguntas fechadas (sim/não)
5. **Agende com antecedência**: Dê tempo para o especialista se preparar

### Estrutura recomendada
- **15 min**: Aquecimento e contextualização
- **45 min**: Exploração do domínio
- **15 min**: Perguntas de aprofundamento
- **15 min**: Próximos passos e follow-ups

## Durante a entrevista

### Técnicas de questioning
- **Pergunte "por quê?"**: Entenda o raciocínio por trás das respostas
- **Peça exemplos concretos**: "Me dê um exemplo real de quando..."
- **Explore exceções**: "E quando isso não acontece?"
- **Valide a compreensão**: "Deixa eu ver se entendi..."

### Tipos de perguntas eficazes

| Tipo | Exemplo | Propósito |
|------|---------|-----------|
| **Contextual** | "Qual o contexto desta decisão?" | Entender o cenário |
| **Comportamental** | "O que acontece quando X ocorre?" | Mapear fluxos |
| **Comparativa** | "Qual a diferença entre A e B?" | Distinguir conceitos |
| **Histórica** | "Por que foi decidido assim?" | Entender evolução |
| **Estratégica** | "Qual o objetivo principal aqui?" | Capturar intenção |

### Observação e escuta ativa
- **Deixe o especialista falar**: Você aprende mais ouvindo
- **Observe reações emocionais**: frustração ou entusiasmo indicam pontos importantes
- **Anote em tempo real**: Peça permissão para gravar ou fazer anotações
- **Reconheça conhecimento**: Mostre que você valoriza a experiência deles

## Após a entrevista

1. **Documente imediatamente**: Enquanto a memória está fresca
2. **Identifique ambiguidades**: Termos que precisam de clarificação
3. **Extraia termos do domínio**: Palavras que são parte da linguagem ubíqua
4. **Relacione conceitos**: Conecte ideias mencionadas
5. **Prepare follow-ups**: Questões que surgiram durante a conversa

---

# 3. Simple Examples

## Exemplo 1: Entrevista sobre Sistema de Pedidos

**Contexto**: Você precisa modelar um sistema de pedidos para um e-commerce.

**Pergunta inicial ruim**: ❌
```
"Você faz pedidos?"
```
*(Gera resposta curta: "Sim")*

**Pergunta inicial boa**: ✅
```
"Pode me explicar como funciona o processo desde que um cliente decide fazer 
um pedido até o pedido ser entregue? Me dê um exemplo real da última semana."
```

**Follow-ups úteis**:
- "O que acontece se o produto estiver sem estoque no momento do pedido?"
- "Quem mais precisa ser notificado quando um pedido é criado?"
- "Quais informações são obrigatórias para criar um pedido?"

## Exemplo 2: Identificando Conceitos de Domínio

**Durante a entrevista, o especialista diz**:
> "Quando o cliente faz o pedido, nós geramos uma reserva. Se pagar, confirmamos. 
> Se não pagar em 10 minutos, cancelamos a reserva e liberamos o estoque."

**Você identifica**:
- **Conceitos**: Pedido, Reserva, Confirmação, Cancelamento
- **Estados**: Pendente, Confirmado, Cancelado
- **Regras**: Prazo de 10 minutos para pagamento
- **Atores**: Cliente, Sistema (automático)

**Ação**: Faça anotações sobre esses conceitos e continue explorando.

## Exemplo 3: Lidando com Linguagem Técnica

**Especialista diz**: "O sistema faz um reconciliation dos pagamentos batch na virada do dia."

**Resposta ruim**: Assumir que você entendeu. ❌

**Resposta boa**: Pedir esclarecimento. ✅
```
"Não estou familiarizado com o termo 'reconciliation' no seu contexto. 
Pode me explicar o que isso significa na prática? E 'batch' - você se refere 
a processamento em lote?"
```

**Resultado**: O especialista explica o processo, e você documenta o termo correto para a Ubiquitous Language.

---

# 4. Edge Cases

## Caso 1: Especialista não consegue explicar
**Situação**: Você pergunta algo e o especialista responde: "É sempre assim, não tem como ser diferente."

**Como lidar**:
1. Pergunte por exemplos específicos do passado
2. Explore alternativas hipotéticas: "E se...?"
3. Identifique quem mais poderia ter uma perspectiva diferente
4. Documente como "regra tácita" para validação posterior

## Caso 2: Múltiplos especialistas, respostas conflitantes
**Situação**: Dois especialistas explicam o mesmo processo de maneiras diferentes.

**Como lidar**:
1. Não tome partido — documente ambas as perspectivas
2. Identifique o contexto de cada resposta (podem ser casos diferentes)
3. Agende uma sessão conjunta para alinhar
4. Anote como "ambiguidade a resolver"

## Caso 3: Especialista fala em "exceções"
**Situação**: "Na maioria das vezes X acontece, mas tem alguns casos especiais..."

**Como lidar**:
- **Peça exemplos concretos**: "Quais são esses casos especiais?"
- **Quantifique**: "Com que frequência acontecem?"
- **Documente as exceções**: Elas revelam regras implícitas
- **Não normalize cedo**: Mantenha-as visíveis para análise posterior

## Caso 4: Entrevista remota
**Situação**: A entrevista é por videochamada.

**Considerações**:
- Compartilhe tela para anotações em tempo real
- Peça permissão para gravar (importante para documentação)
- Faça pausas mais frequentes
- Use quadro branco virtual para mapear processos juntos

---

# 5. Common Mistakes

## ❌ Erro 1: Perguntar "você faz X?"
**Por que é ruim**: Gera respostas fechadas e limita a exploração.

**Alternativa**: "Como funciona o processo de X na prática?"

## ❌ Erro 2: Chegar sem preparação
**Por que é ruim**: Você perde tempo com explicações básicas e não explora profundidade.

**Alternativa**: Pesquise antes para fazer perguntas inteligentes.

## ❌ Erro 3: Falar mais do que ouvir
**Por que é ruim**: Você não aprende; está compartilhando, não coletando.

**Alternativa**: Siga a regra 80/20: 80% do tempo o especialista fala, 20% você.

## ❌ Erro 4: Assumir que entendeu
**Por que é ruim**: Você cria um modelo baseado em suposições erradas.

**Alternativa**: Sempre valide com suas próprias palavras: "Deixa eu ver se entendi..."

## ❌ Erro 5: Anotar tudo e organizar depois
**Por que é ruim**: Você perde detalhes e nuances importantes.

**Alternativa**: Anote de forma estruturada durante a entrevista, organize depois.

## ❌ Erro 6: Não tratar o especialista como especialista
**Por que é ruim**: Você perde acesso ao conhecimento tácito valioso.

**Alternativa**: Mostre interesse genuíno, agradeça pelo tempo, reconheça a autoridade dele no assunto.

---

# 6. Best Practices

## ✅ Faça entrevistas one-on-one
**Por quê**: Grupos geram respostas genéricas; pessoas se sentem mais confortáveis individualmente.

## ✅ Use analogias e metáforas
**Como**: Peça: "Se você tivesse que explicar isso para um novo funcionário usando uma analogia, qual seria?"

## ✅ Documente o "contexto de decisão"
**Como**: Anote: "Por que essa regra existe?" ao lado de cada regra descoberta.

## ✅ Peça "histórias de guerra"
**Como**: "Me conte sobre um problema recente que aconteceu..." — Revela regras e exceções.

## ✅ Valide continuamente
**Como**: A cada 10 minutos, resuma em voz alta o que você entendeu.

## ✅ Mantenha o contexto do projeto visível
**Como**: Inicie lembrando o objetivo: "Estamos mapeando o domínio de X para construir Y."

## ✅ Registre termos com significados
**Como**: Crie uma lista: "Termo X = Significado Y no contexto de Z."

## ✅ Planeje follow-ups estruturados
**Como**: Termine perguntando: "Qual outra pessoa eu deveria entrevistar para entender melhor X?"

---

# 7. Lesson Summary

**Nesta aula, você aprendeu sobre entrevistas em Knowledge Crunching:**

1. **Objetivo**: Extrair conhecimento tácito de especialistas
2. **Preparação**: Pesquise, defina objetivos, prepare perguntas abertas
3. **Estrutura**: Aquecimento → Exploração → Aprofundamento → Follow-up
4. **Perguntas eficazes**: Use tipos contextual, comportamental, comparativa, histórica e estratégica
5. **Escuta ativa**: Deixe o especialista falar 80% do tempo; valide constantemente
6. **Documentação**: Registre termos, conceitos, regras e ambiguidades imediatamente
7. **Edge cases**: Prepare-se para especialistas que não explicam, respostas conflitantes e exceções
8. **Evite erros comuns**: Não pergunte sim/não, não assuma entendimento, não fale mais do que ouve
9. **Práticas recomendadas**: Entrevistas individuais, validação contínua, documentação de contexto

---

# 8. Exercise

## Tarefa: Planeje uma entrevista

**Contexto**: Você vai começar a modelar um sistema de biblioteca.

**Seu objetivo**: Planejar entrevistas com dois especialistas:
1. Um bibliotecário responsável pelo empréstimo de livros
2. Um gestor responsável pelo acervo e políticas da biblioteca

**Requisito**: Crie um documento contendo:

1. **Objetivos da entrevista** (3-5 objetivos claros)
2. **Perguntas preparadas** (pelo menos 8 perguntas, variando tipos)
3. **Estrutura da entrevista** (tempo estimado por seção)
4. **Lista de termos a esclarecer** (pelo menos 5 termos que você suspeita que tenham significados específicos no domínio)
5. **Possíveis ambiguidades** antecipadas (o que pode ser interpretado de forma diferente)

**Dicas**:
- Imagine o que você precisa saber para modelar: empréstimo, devolução, reserva, multa, acervo
- Pense nos fluxos principais: pegar livro emprestado, devolver, renovar
- Considere regras: prazos, quantidades máximas, tipos de usuários
- Antecipe exceções: livros atrasados, danificados, perdidos

**Desafio extra**: Identifique pelo menos 3 conceitos de domínio iniciais que você espera descobrir.

---

# 9. Exercise Answer

## Resposta do Exercício: Planejamento de Entrevista — Sistema de Biblioteca

### 1. Objetivos da Entrevista

**Entrevista com o Bibliotecário (Empréstimos):**
1. Mapear o fluxo completo de empréstimo, devolução e renovação de livros
2. Identificar regras de negócio relacionadas a prazos, multas e limites
3. Descobrir exceções comuns no dia a dia (livros danificados, perdidos, atrasados)
4. Entender como diferentes tipos de usuários são tratados
5. Capturar a linguagem usada no balcão de atendimento

**Entrevista com o Gestor (Acervo e Políticas):**
1. Entender as políticas de aquisição e descarte de livros
2. Mapear regras de acesso ao acervo (categorias, restrições)
3. Descobrir como decisões estratégicas afetam o empréstimo
4. Identificar relatórios e métricas importantes para a gestão
5. Validar regras de negócio descobertas com o bibliotecário

---

### 2. Perguntas Preparadas

**Para o Bibliotecário:**

1. **(Contextual)** "Pode me descrever o passo a passo desde o momento em que um usuário chega querendo pegar um livro emprestado até ele sair com o livro?"
2. **(Comportamental)** "O que acontece quando um usuário tenta pegar um livro que já está emprestado?"
3. **(Comparativa)** "Qual a diferença entre um empréstimo normal e uma reserva?"
4. **(Histórica)** "Como era o processo antes de ter o sistema atual? O que mudou?"
5. **(Estratégica)** "Na sua opinião, qual a parte mais crítica do processo de empréstimo?"
6. **(Exceção)** "Me conte sobre a última vez que algo deu errado com um empréstimo. O que aconteceu?"
7. **(Validação)** "Se eu entendi corretamente, o usuário pode renovar o empréstimo quantas vezes quiser, desde que não haja reserva. Estou certo?"
8. **(Exploração)** "Existem tipos diferentes de usuários? Eles têm regras diferentes?"

**Para o Gestor:**

1. **(Contextual)** "Como funciona o processo de adicionar um novo livro ao acervo?"
2. **(Comportamental)** "O que acontece quando um livro é danificado? Quem decide o que fazer?"
3. **(Comparativa)** "Qual a diferença entre uma categoria de livro e outra em termos de regras de empréstimo?"
4. **(Histórica)** "Por que algumas regras de empréstimo foram criadas? Por exemplo, o limite de 3 livros por usuário?"
5. **(Estratégica)** "Qual o objetivo principal da biblioteca: maximizar empréstimos, preservar o acervo, ou ambos?"
6. **(Exceção)** "Existem livros que nunca saem para empréstimo? Como eles são tratados?"
7. **(Validação)** "Então a multa é calculada por dia de atraso, mas há um valor máximo? Correto?"
8. **(Exploração)** "Que relatórios você consulta regularmente para tomar decisões sobre o acervo?"

---

### 3. Estrutura da Entrevista

| Seção | Duração | Atividade |
|-------|---------|-----------|
| **Aquecimento** | 10 min | Apresentação, contexto do projeto, objetivo da entrevista |
| **Exploração do Domínio** | 30 min | Perguntas abertas sobre fluxos principais |
| **Aprofundamento** | 20 min | Perguntas sobre exceções, regras, casos especiais |
| **Validação e Encerramento** | 10 min | Resumo do que foi entendido, próximos passos |
| **Total** | **70 min** | |

---

### 4. Termos a Esclarecer

| Termo | Por que precisa ser esclarecido |
|-------|--------------------------------|
| **Empréstimo** | Pode significar o ato de pegar o livro OU o período que o livro está com o usuário |
| **Reserva** | Pode ser uma "fila de espera" ou uma "garantia de que o livro estará disponível em X dias" |
| **Multa** | Como é calculada? Por dia? Valor fixo? Progressiva? Tem teto? |
| **Renovação** | É uma extensão do empréstimo atual ou um novo empréstimo? |
| **Acervo** | Inclui apenas livros físicos? E-books? Periódicos? Materiais de referência? |
| **Categoria** | Classificação por assunto, por público-alvo, por tipo de material, ou tudo isso? |
| **Usuário** | Aluno, professor, funcionário, comunidade externa — cada um com regras diferentes? |

---

### 5. Possíveis Ambiguidades Antecipadas

1. **"Livro disponível"** — Pode significar: (a) não está emprestado, (b) está na estante, (c) pode ser emprestado (não é referência), (d) está em boas condições
2. **"Devolução"** — O ato de entregar o livro OU o registro no sistema? E se o livro for devolvido na caixa de devolução fora do horário?
3. **"Atraso"** — Dias corridos ou dias úteis? O que conta como "dia de atraso"?
4. **"Usuário bloqueado"** — Bloqueado por multa? Por livro não devolvido? Por prazo? Temporário ou permanente?
5. **"Livro danificado"** — O que é considerado danificado? Um rasgo na capa? Uma página rasgada? Anotações a lápis? Quem avalia?

---

### Desafio Extra: 3 Conceitos de Domínio Iniciais

1. **Empréstimo (Loan)** — Período em que um livro está sob posse de um usuário, com data de início, data prevista de devolução, e regras associadas (renovação, multa)
2. **Exemplar (Copy)** — Uma instância física específica de um livro no acervo, com seu próprio estado (disponível, emprestado, danificado, perdido, reservado)
3. **Usuário (Patron)** — Pessoa cadastrada na biblioteca com permissão para realizar empréstimos, sujeita a regras baseadas em seu tipo (aluno, professor, etc.)