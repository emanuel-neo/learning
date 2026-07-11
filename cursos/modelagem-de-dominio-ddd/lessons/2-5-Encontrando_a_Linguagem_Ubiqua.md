---
module_number: 2
lesson_in_module: 5
lesson_number: 2-5
lesson_name: Encontrando a Linguagem Ubíqua
captured_date: 2026-07-04
course: modelagem-de-dominio-ddd
---

# Aula: Encontrando a Linguagem Ubíqua

## 1. Introdução

Nesta aula, você aprenderá o que é a **Linguagem Ubíqua** e como descobri-la a partir das conversas com especialistas do domínio.

**Por que isso importa?** Um dos maiores problemas no desenvolvimento de software é a **falta de comunicação**. O time de negócio usa um termo, os desenvolvedores usam outro, e o código acaba usando um terceiro. Isso gera bugs, retrabalho e um modelo que não reflete a realidade. A Linguagem Ubíqua resolve isso criando um vocabulário compartilhado e preciso entre todos os envolvidos.

**Onde será útil?** Em qualquer projeto onde você precise modelar um domínio. Desde o primeiro esboço de conceitos até a implementação final, a Linguagem Ubíqua será a base que mantém o código, as conversas e a documentação alinhados.

---

## 2. Teoria

### O que é a Linguagem Ubíqua?

A Linguagem Ubíqua é um conceito central do Domain-Driven Design, introduzido por Eric Evans. É um **vocabulário compartilhado** que descreve o domínio com precisão, usado por todos — especialistas, desenvolvedores, analistas, gerentes — em todas as comunicações e artefatos do projeto.

**Características fundamentais:**

- **Compartilhada:** Todos usam os mesmos termos com os mesmos significados.
- **Precisa:** Cada termo tem uma definição clara, sem ambiguidades.
- **Ubíqua (onipresente):** Está em todo lugar — conversas, reuniões, código, documentação, quadros, diagramas.
- **Evolutiva:** Muda conforme o entendimento do domínio se aprofunda.

### Como ela surge?

A Linguagem Ubíqua não é inventada por um arquiteto ou imposta de cima para baixo. Ela **emerge** do processo de Knowledge Crunching — das entrevistas, conversas e análise do domínio. Você a descobre ouvindo como os especialistas falam sobre o trabalho deles.

### Diferença entre jargão técnico e Linguagem Ubíqua

| Jargão Técnico | Linguagem Ubíqua |
|---|---|
| "Persistir o registro na tabela" | "Salvar o pedido" |
| "Instanciar um objeto do tipo Cliente" | "Criar um novo cliente" |
| "Executar uma query com join" | "Buscar os itens do pedido" |

A Linguagem Ubíqua usa termos do **domínio**, não da tecnologia.

### O papel dos nomes

Na Linguagem Ubíqua, **nomes importam**. Um termo mal escolhido pode esconder um conceito importante ou criar confusão. Por exemplo, se o especialista chama algo de "reserva" e outro chama de "agendamento", você tem uma ambiguidade para resolver.

---

## 3. Exemplos Simples

### Exemplo 1: Biblioteca

Suponha que você está modelando um sistema de biblioteca. Durante uma entrevista, a bibliotecária diz:

> "Quando um **membro** quer pegar um **livro**, ele faz uma **solicitação de empréstimo**. Se o livro está **disponível**, a solicitação é **aprovada** e o **empréstimo** é **registrado**. O membro tem **14 dias** para devolver."

Dessa frase, você já extrai candidatos para a Linguagem Ubíqua:

- **Membro** — quem usa a biblioteca
- **Livro** — o item físico que pode ser emprestado
- **Solicitação de empréstimo** — o pedido feito pelo membro
- **Disponível** — estado do livro que pode ser emprestado
- **Aprovada** — estado da solicitação
- **Empréstimo** — o registro de que um livro foi retirado
- **Registrado** — estado do empréstimo ativo
- **14 dias** — prazo de devolução (uma regra)

Cada um desses termos deve ser usado **exatamente assim** no código, nas conversas e na documentação.

### Exemplo 2: E-commerce

Um especialista de e-commerce diz:

> "O **cliente** adiciona **itens** ao **carrinho**. Depois ele **finaliza a compra**, que vira um **pedido**. O **pedido** pode estar **pendente**, **pago**, **enviado** ou **entregue**."

Termos candidatos:

- **Cliente**
- **Item**
- **Carrinho**
- **Finalizar compra** (ação/evento)
- **Pedido**
- **Pendente, Pago, Enviado, Entregue** (estados do pedido)

---

## 4. Casos de Borda (Edge Cases)

### Termos que mudam de significado entre contextos

Um mesmo termo pode ter significados diferentes em partes diferentes do sistema. Por exemplo, "Cliente" pode significar "quem compra" no contexto de vendas, mas "quem recebe" no contexto de logística. Isso é um sinal de que você precisa de **Bounded Contexts** (que veremos em módulos futuros). Por enquanto, apenas **documente a ambiguidade**.

### Especialistas que usam termos inconsistentes

Às vezes o próprio especialista usa termos diferentes para a mesma coisa. Por exemplo, ele pode dizer "cliente" em uma reunião e "consumidor" em outra. Isso não significa que são conceitos diferentes — pode ser apenas variação linguística. Você precisa **perguntar** para confirmar.

### Termos que não existem em português

Se o domínio tem termos em inglês sem tradução natural (ex: "checkout", "pipeline", "workflow"), você pode mantê-los em inglês, desde que todos os usem consistentemente. O importante é o **acordo coletivo**.

### Novatos vs. Especialistas

Um especialista experiente pode usar termos que um novato não entende. A Linguagem Ubíqua deve refletir o conhecimento dos especialistas, mas também precisa ser **ensinável** para novos membros do time.

---

## 5. Erros Comuns

### Erro 1: Usar termos técnicos no lugar de termos de domínio

❌ "Vamos criar um CRUD de usuários com autenticação JWT."
✅ "Vamos permitir que o **membro** faça **login** na biblioteca."

### Erro 2: Forçar uma linguagem "mais bonita"

Às vezes o time tenta "melhorar" os termos do domínio. Se o especialista chama de "boleto", não chame de "instrumento de cobrança" no código. Use o termo real.

### Erro 3: Ignorar contradições

Se duas pessoas usam o mesmo termo com significados diferentes, não ignore. Isso é um **alerta vermelho** de que o entendimento do domínio está incompleto.

### Erro 4: Criar a linguagem sozinho

A Linguagem Ubíqua não é criada por um desenvolvedor no computador. Ela é **negociada** com os especialistas. Se você inventar termos, eles não serão "ubíquos".

### Erro 5: Não documentar

Se a linguagem só existe na cabeça das pessoas, ela se perde. Documente os termos em um **glossário** vivo.

---

## 6. Melhores Práticas

### Crie um glossário vivo

Mantenha um documento simples (pode ser uma planilha, um arquivo markdown ou um quadro) com:

| Termo | Definição | Sinônimos (evitar) | Contexto |
|---|---|---|---|
| Pedido | Solicitação de compra feita por um cliente | Ordem, compra | Vendas |
| Cliente | Pessoa ou empresa que compra | Consumidor, comprador | Vendas, Logística |

### Use a linguagem em todo lugar

- No código: nomes de classes, métodos, variáveis
- Nos commits: mensagens descritivas
- Nas reuniões: force o time a usar os termos corretos
- Nos testes: nomes de testes devem refletir a linguagem

### Valide com os especialistas

Periodicamente, mostre o glossário para os especialistas e pergunte: "Isso está correto? Falta alguma coisa?"

### Aceite que a linguagem evolui

Conforme você descobre mais sobre o domínio, termos podem mudar. Isso é normal. Apenas mantenha todos atualizados.

### Prefira termos concretos

"Item" é vago. "Livro" é concreto. "Transação" é vago. "Pagamento" é concreto. Quanto mais específico, melhor.

---

## 7. Resumo da Aula

- **Linguagem Ubíqua** é um vocabulário compartilhado e preciso usado por todos no projeto.
- Ela **emerge** do processo de Knowledge Crunching, não é inventada.
- Deve estar presente em **conversas, código, documentação e diagramas**.
- **Nomes importam** — use os termos exatos dos especialistas.
- **Documente** em um glossário vivo.
- **Valide** com os especialistas regularmente.
- **Evolua** conforme o entendimento do domínio cresce.
- Evite jargão técnico, termos inventados e ambiguidades ignoradas.

---

## 8. Exercício

Você está modelando um sistema de **clínica médica**. Durante uma entrevista, a recepcionista diz:

> "O **paciente** liga para **agendar uma consulta**. A **consulta** pode ser **confirmada**, **cancelada** ou **realizada**. Se o paciente **faltar**, a consulta fica como **não compareceu**. O **médico** registra o **prontuário** depois da consulta."

**Tarefa:** Liste todos os termos candidatos para a Linguagem Ubíqua que você identifica nessa frase. Para cada termo, escreva uma breve definição (1-2 frases) baseada no contexto fornecido.

---

## Resposta do Exercício

### Termos Candidatos para a Linguagem Ubíqua

| Termo | Definição |
|---|---|
| **Paciente** | Pessoa que utiliza os serviços da clínica e agenda consultas. |
| **Médico** | Profissional que realiza as consultas e registra o prontuário. |
| **Agendar consulta** | Ação realizada pelo paciente para marcar um horário com um médico. |
| **Consulta** | Evento onde paciente e médico se encontram para avaliação médica. |
| **Confirmada** | Estado da consulta que foi aceita e garantida. |
| **Cancelada** | Estado da consulta que foi desmarcada antes de acontecer. |
| **Realizada** | Estado da consulta que ocorreu com sucesso. |
| **Faltar** | Ação do paciente de não comparecer à consulta agendada. |
| **Não compareceu** | Estado da consulta quando o paciente não apareceu. |
| **Prontuário** | Registro médico feito pelo médico após a consulta, contendo informações sobre o atendimento. |

### Estrutura por Tipo

**Substantivos (coisas/entidades):**
- Paciente
- Médico
- Consulta
- Prontuário

**Ações/Eventos:**
- Agendar consulta
- Faltar
- Registrar prontuário

**Estados da Consulta:**
- Confirmada
- Cancelada
- Realizada
- Não compareceu

### Observações

- **"Não compareceu"** parece ser um estado, não uma ação. O paciente *faltou* (ação), e a consulta fica *não compareceu* (estado).
- **"Prontuário"** só é registrado *depois* que a consulta é realizada — há uma restrição temporal aqui.
- **Consultas** só podem ser canceladas se ainda não foram realizadas (regra implícita).
- O termo **"Cliente"** não aparece — o domínio usa **"Paciente"**, que é mais específico e deve ser mantido.
- **"Médico"** e **"Paciente"** são papéis diferentes, possivelmente com comportamentos distintos no modelo.