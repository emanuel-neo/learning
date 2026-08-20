---
module_number: 1
lesson_in_module: 1
lesson_number: 1-1
lesson_name: Por que performance importa
captured_date: 2026-08-20
course: otimizacao-e-performance
---

# Aula 1.1 — Por que performance importa

## Introdução

Este módulo cobre os fundamentos de performance em sistemas: por que ela importa, como ler métricas básicas, como achar gargalos, quais trocas você aceita ao otimizar, e quais ferramentas observam o sistema. Hoje é só o primeiro ponto: **por que performance é decisão de negócio, não só técnica**. Latência, gargalos e ferramentas vêm nas aulas seguintes — não vamos ensiná-los agora.

Imagine o checkout de uma loja online. O cliente já escolheu o produto, já colocou o cartão, e a tela gira. Oito segundos. Doze. Ele fecha a aba.

No dia seguinte, o time de engenharia diz: “está lento, precisamos otimizar.” O time de produto pergunta: “quanto isso está custando?” Ninguém sabe. Ninguém sabe quantas vendas caíram, se o suporte está lotado de reclamações, se o cliente grande do contrato está prestes a sair. Só existe a sensação de que “está lento.”

Esse é o problema desta aula. Sem um motivo de negócio, otimização vira hobby técnico: a gente acelera o que é interessante, não o que dói no caixa, na confiança do usuário ou no contrato.

Nesta aula você vai aprender a olhar para lentidão e perguntar **quem espera, com que frequência, e o que o negócio perde enquanto espera**. Isso importa porque tempo de engenharia é caro: otimizar o caminho errado é gastar dinheiro para não mudar o resultado. Vai ser útil sempre que alguém pedir para “deixar mais rápido”, quando você tiver que priorizar o que otimizar, e quando precisar defender (ou recusar) um trabalho de performance para produto, suporte ou gestão.

**Recapitulação:** performance só vira prioridade quando você consegue ligar a espera do usuário a um custo real para o negócio.

---

## Teoria

### Intuição básica

Performance, nesta aula, não é “fazer o código bonito” nem “usar o algoritmo mais esperto.” É o tempo que alguém — um cliente, um colega, um sistema parceiro — passa esperando o seu sistema responder.

Espera tem preço. Às vezes o preço é óbvio: a pessoa desiste e a venda some. Às vezes é silencioso: o time interno perde uma tarde por semana gerando um relatório. Às vezes é contratual: você prometeu um tempo máximo de resposta e não cumpriu.

A frase que você precisa internalizar: **lentidão só é problema na medida em que ela custa alguma coisa para alguém que importa para o negócio.** Um script que roda de madrugada e ninguém espera na tela pode ser lento e ainda assim estar aceitável. Um botão de pagar que trava no celular do cliente, não.

### Uso típico — três situações reais

**1. Caminho que gera dinheiro.**  
Uma loja processa mil checkouts por dia. Cada segundo a mais no pagamento reduz a chance de a pessoa terminar. Você não precisa da fórmula exata agora. Basta o raciocínio: muita gente passa por ali, o momento é frágil (ela já está decidida a pagar), e a alternativa (fechar a aba) é fácil. Otimizar esse caminho tem justificativa de negócio mesmo antes de você saber *como* otimizar.

**2. Caminho que gasta salário.**  
Um relatório financeiro demora 12 minutos. Só a controladoria usa, uma vez por dia. Não há cliente na tela. Ainda assim há custo: 12 minutos de uma pessoa cara, todo dia útil, o ano inteiro. A pergunta deixa de ser “está lento?” e vira “quanto tempo de gente isso come, e esse tempo poderia ir para outra coisa?”

**3. Caminho que segura um contrato.**  
Um cliente B2B tem um acordo de nível de serviço: a API de consulta precisa responder em até 2 segundos. Vocês estão em 3,5 segundos nos horários de pico. Aqui a lentidão não é só “experiência ruim.” É risco de multa, de não renovar o contrato, de o cliente ir para o concorrente. Performance vira item de risco, não de vaidade técnica.

Nesses três casos o mecanismo é o mesmo. Você não começa pela técnica. Você começa por: **quantas pessoas, com que frequência, o que acontece se elas esperarem.**

### Um passo mais difícil — julgar o caso bagunçado

Agora o time tem três pedidos na mesma sprint, todos “está lento”:

- O painel admin de um gerente, usado por duas pessoas, demora 6 segundos para abrir. O gerente reclama alto, todo dia, no canal da empresa.
- O checkout móvel demora 2,4 segundos. Ninguém do time interno reclama, porque quase ninguém do time compra pelo celular. Os dados de abandono de carrinho, porém, subiram no fim de semana.
- Um job noturno de conciliação demora 3 horas. Cabe na janela da madrugada. Um engenheiro acha “feio” e quer reescrever.

Quem está certo?

O volume da reclamação não é o volume do dano. O gerente é barulhento; o checkout é silencioso e caro. O job noturno pode ser lento *e* estar dentro do que o negócio aceita. O julgamento profissional aqui é: **priorize o impacto, não o barulho, não a elegância, não o que é mais divertido de otimizar.**

Um segundo julgamento: às vezes *não* otimizar é a decisão certa. Se o caminho é raro, o usuário espera com calma (e sabe que espera), e o custo de deixar mais rápido é alto, o dinheiro da sprint rende mais em outro lugar. Recusar uma otimização com um motivo de negócio é tão profissional quanto aceitar uma.

Cuidado para não confundir isso com “performance não importa.” Importa — nos lugares em que o negócio sente. O resto pode esperar, ou pode ser lento para sempre, sem drama.

**Ponto mais difícil — impacto versus barulho**  
A ideia mais difícil desta aula não é “rápido é bom.” É separar **quem reclama** de **quem o negócio perde**. Em linguagem simples: o problema mais alto nem sempre é o problema mais caro. Analogia: no hospital, a pessoa que grita na recepção não é automaticamente a que vai para a emergência. Quem decide a fila olha gravidade, não volume da voz.

**Recapitulação:** você justifica performance perguntando quem espera, com que frequência, e o que se perde — não perguntando se o código “poderia ser mais rápido.”

---

## Casos-limite

Nem toda espera é inimiga, e nem toda velocidade é vitória.

**Espera esperada.** Um export de planilha enorme, um fechamento mensal, um processamento de folha: o usuário já entendeu que aquilo não é um clique instantâneo. Se você avisa, mostra progresso e entrega no prazo combinado, a lentidão pode ser aceitável. O problema começa quando a espera é *surpreendente* — a pessoa achou que era um clique e ficou presa.

**Protótipo e base pequena.** Um sistema com 30 usuários internos pode ser “lento” no notebook do fundador e ainda assim não valer uma semana de otimização. O limite muda quando o mesmo fluxo vira o caminho de mil clientes pagantes. O tamanho da base altera o preço da espera.

**Correção acima de velocidade.** Em um fluxo de pagamento, de saúde ou de autorização, responder errado mais rápido é pior do que responder certo um pouco depois. Performance não ganha da regra de negócio. Se acelerar implica pular uma verificação que evita fraude ou erro grave, a decisão correta pode ser permanecer mais lento.

**Infraestrutura ociosa.** “Deixar tudo instantâneo” às vezes significa pagar servidor o ano inteiro para um pico de 20 minutos. O negócio também sente *custo de ser rápido demais* em caminhos que quase ninguém usa. Velocidade infinita não é o objetivo; o objetivo é velocidade onde o impacto paga a conta.

**Percepção versus relógio.** Uma tela que trava sem feedback parece mais lenta do que uma que demora o mesmo tempo mas diz “estamos processando.” Isso não autoriza ignorar o tempo real — só lembra que o dano ao negócio passa pela experiência da pessoa, não só pelo número no servidor. A medição fina fica para a próxima aula; aqui o ponto é: o prejuízo acontece na cabeça de quem espera.

**Recapitulação:** lentidão aceitável existe; velocidade a qualquer custo também pode ser um erro de negócio.

---

## Erros comuns

**Otimizar porque “está lento no meu computador.”** Sua máquina, sua rede e o seu hábito de uso não são o cliente. O que é irritante para você pode ser irrelevante no fluxo que gera receita — ou o contrário: o que para você é “ok” pode estar matando conversão no 4G de um celular barato.

**Tratar performance como fase final.** “Primeiro a gente entrega, depois otimiza.” Em caminho crítico (login, pagamento, consulta do contrato), esperar o colapso para só então cuidar de espera costuma sair mais caro: você já perdeu usuário, já gerou ticket, já queimou confiança. Qualidade de espera nesses caminhos é parte do produto, não um enfeite posterior.

**Igualar todas as lentidões.** Três segundos no checkout e três segundos numa tela de configuração usada duas vezes por mês não são o mesmo problema. Quem trata os dois como iguais espalha esforço e não move o ponteiro do negócio.

**Otimizar o problema interessante.** Reescrever o job noturno “feio” enquanto o checkout manca é um erro clássico de engenheiro: a satisfação técnica não coincide com o dano. O barulho do gerente no admin cai na mesma armadilha, só que política em vez de técnica.

**Não saber dizer não.** Aceitar todo pedido de “deixa mais rápido” enche a sprint de micro-otimizações sem tese. Sem a pergunta de impacto, você vira um time que reage a reclamações, não um time que protege o que o negócio precisa que seja rápido.

**Recapitulação:** o erro típico não é ignorar performance — é gastar ela no lugar errado, ou tarde demais no caminho que já custa dinheiro.

---

## Boas práticas

**Comece pela pergunta de negócio, não pela técnica.** Antes de discutir cache, índice ou fila, escreva em uma frase: quem espera, quantas vezes por dia, e o que acontece se continuar assim (venda perdida, hora de pessoal, risco de contrato, ticket de suporte). Se ninguém consegue completar essa frase, ainda não há justificativa — há palpite.

**Proteja o caminho crítico primeiro.** Login, busca do produto, checkout, a API que o cliente grande chama. Esses fluxos merecem atenção mesmo quando o painel interno grita mais alto. O critério é frequência × gravidade da espera × dinheiro ou risco, não volume de mensagem no Slack.

**Separe espera na cara do usuário de trabalho em segundo plano.** O que trava a tela precisa de justificativa forte. O que pode ir para depois — e-mail, relatório, conciliação — pode ser lento *de propósito*, desde que caiba no prazo que o negócio combinou. Essa separação evita tratar o sistema inteiro como se fosse checkout.

**Anote o “porquê” antes do “como.”** Quando alguém abrir um cartão de “otimizar X”, o cartão deveria dizer o impacto esperado, não só a solução proposta. Isso protege o time na revisão: vocês avaliam se o jogo vale a pena, não se a solução é elegante.

**Ouça suporte e produto com filtro.** Reclamação é pista, não prioridade automática. Cruze o barulho com “quantas pessoas passam por isso” e “o que elas fazem quando cansa de esperar.” Pista boa vira tese; pista isolada fica na fila.

**Recapitulação:** a prática profissional é defender velocidade onde o negócio sente, e recusar velocidade onde ela só alimenta preferência técnica ou barulho.

---

## Resumo da aula

Performance importa porque espera custa: venda, tempo de gente, confiança, contrato. O trabalho do profissional não é deixar “tudo rápido.” É descobrir **onde a espera dói no negócio** e só então gastar engenharia ali. Barulho, elegância e lentidão no seu computador são pistas fracas. Frequência, gravidade da espera e o que se perde enquanto se espera são o critério. Há casos em que lento é aceitável — e casos em que ser instantâneo em caminho inútil é desperdício. A técnica (métricas, gargalos, ferramentas) só entra depois dessa decisão.

### Termos-chave

- **Performance (nesta aula)** — o tempo que alguém passa esperando o sistema responder, visto pelo custo que essa espera gera. Use o termo para falar do problema de negócio, não como sinônimo de “código otimizado.”
- **Caminho crítico** — o fluxo que o negócio não pode deixar lento (pagamento, login, API do contrato). Use-o para decidir o que proteger primeiro.
- **Impacto de negócio** — o que a espera realmente custa: receita, salário, risco, reputação. Use-o para aceitar ou recusar um pedido de otimização.
- **Barulho versus dano** — a diferença entre quem reclama mais alto e quem o negócio realmente perde. Use-o quando a fila de “está lento” estiver cheia e contraditória.

---

## Simplificação da parte difícil — impacto versus barulho

A parte difícil não é “rápido é bom.” É esta: **quem reclama mais alto não é automaticamente o problema mais caro.**

Em linguagem bem simples:

- **Barulho** = alguém irritado, falando muito, pedindo na sua cara.
- **Dano** = o negócio realmente perdendo dinheiro, cliente, contrato ou tempo caro.

Os dois às vezes coincidem. Muitas vezes, não.

Pense numa lanchonete no horário de almoço. Um fornecedor liga três vezes, bravo, porque o portal de pedidos dele demora. Ao mesmo tempo, a fila do caixa está andando lenta e cinco clientes desistem sem falar nada. O telefone é barulho. A fila silenciosa é dano: venda que saiu pela porta. Se você largar o caixa para acalmar o fornecedor, a lanchonete perde o almoço — mesmo com a pessoa “mais barulhenta” atendida.

No sistema é a mesma coisa. O gerente que reclama do painel todo dia ocupa sua atenção. O checkout lento no celular quase não aparece no Slack, mas é lá que o dinheiro some. O job noturno “feio” pode incomodar o engenheiro e mesmo assim não custar nada ao negócio.

A pergunta curta, quando alguém disser “está lento”:

1. Quantas pessoas passam por isso?
2. O que elas fazem se cansarem de esperar? (desistem, reclamam, esperam de boa?)
3. Isso mexe em venda, contrato ou tempo caro — ou só em incômodo?

Se a resposta for só incômodo de pouca gente, pode esperar. Se for muita gente desistindo em silêncio, isso passa na frente do grito.

---

## Notas de revisão

**Pontos de ouro**

- Performance, nesta aula, é o tempo que alguém espera — e o custo dessa espera para o negócio, não “código mais esperto.”
- Justifique otimizar com três perguntas: quem espera, com que frequência, o que se perde enquanto espera.
- Barulho ≠ dano: quem reclama mais alto não é automaticamente o problema mais caro.
- Recusar uma otimização com motivo de negócio também é decisão profissional; lento pode ser aceitável fora do caminho crítico.
- Proteja primeiro o fluxo que o negócio não pode deixar lento (pagamento, login, API do contrato).

**Vocabulário**

- **Performance** — espera vista pelo custo que ela gera, não sinônimo de código otimizado.
- **Caminho crítico** — fluxo que o negócio não pode deixar lento; o que proteger primeiro.
- **Impacto de negócio** — receita, salário, risco ou reputação perdidos na espera; critério para aceitar ou recusar o pedido.
- **Barulho versus dano** — reclamação alta versus perda real; use quando a fila de “está lento” estiver cheia.

**Erro mais comum**

Gastar engenharia no lugar errado: o que é lento no seu computador, o que o gerente grita no Slack, ou o job “feio” que é divertido de reescrever — em vez do caminho silencioso onde o negócio realmente perde.

---

## Modelo mental

```mermaid
flowchart TD
  espera[Alguém espera]
  perguntas["Quem? Com que frequência? O que se perde?"]
  impacto{Há impacto de negócio?}
  otimiza[Justifica otimizar]
  recusa[Recusa ou adia]
  tecnica[Só então vem a técnica]

  espera --> perguntas --> impacto
  impacto -->|venda, contrato, tempo caro, risco| otimiza --> tecnica
  impacto -->|só barulho, elegância ou incômodo raro| recusa
```

A seta importante é a do meio: **espera não vira trabalho sozinha**. Barulho (reclamação alta, código “feio”) entra como pista, não como prioridade. Caminho crítico — o fluxo que o negócio não pode deixar lento — tende a cair no lado esquerdo.

---

## Recall ativo

1. Por que “está lento” não é, sozinho, um problema técnico a resolver?
2. Um relatório interno demora 10 minutos, uma vez por semana. O checkout demora 4 segundos em toda venda. Qual você otimiza primeiro, e por quê?
3. O que o negócio pode perder quando a espera acontece num caminho crítico?
4. Em que situação uma lentidão pode ser aceitável — e ainda assim profissional?
5. Qual o erro de otimizar o que parece lento no *seu* computador?

### Respostas do recall

1. Lentidão só vira trabalho se custar alguma coisa ao negócio. Sem impacto, é palpite ou preferência — não necessariamente um defeito a corrigir.
2. Checkout primeiro. Passeia por toda venda (frequência alta) e a espera pode matar a receita. O relatório dói pouco: uma pessoa, uma vez por semana.
3. Venda/receita é o núcleo. Também pode perder confiança, contrato ou tempo caro de gente — mas no checkout o dano típico é receita.
4. Quando ninguém espera na tela e cabe no prazo combinado (job noturno, export, fechamento). Também vale se o usuário já sabe que vai esperar.
5. Sua máquina e o seu uso não são o cliente. Você gasta engenharia no que *te* irrita, não no que o negócio perde.

---

## Exercício

Você é a pessoa de backend de um e-commerce pequeno. Na segunda-feira aparecem **três** pedidos de “está lento”, todos na mesma sprint. Só cabe **um**.

| Item | O que está lento | Quem usa | Frequência | O que acontece se a pessoa cansa de esperar |
|------|------------------|----------|------------|-----------------------------------------------|
| A | Tela de configuração de cupom no admin | 1 analista de marketing | Umas 3 vezes por semana | Espera. Reclama no Slack todo dia. |
| B | Checkout no celular (após clicar em “pagar”) | Clientes | Centenas de vezes por dia | Parte fecha a aba. Abandono de carrinho subiu no fim de semana. |
| C | Job que gera o relatório fiscal da madrugada | Ninguém na tela; o contador pega o arquivo de manhã | 1 vez por noite | Hoje termina às 4h; o contador chega às 8h. Um engenheiro acha o código feio. |

Faça três coisas, só com o que esta aula ensinou:

1. **Ordene** A, B e C do que deve entrar na sprint agora ao que pode esperar (ou ser recusado).
2. Para o **primeiro** da sua lista, escreva em **uma frase** o impacto de negócio.
3. Para o item que você **recusaria ou adiaria**, escreva o argumento para o time — sem falar de técnica (sem cache, índice, fila, etc.).

### Resposta do exercício

**Ordem:** B → A → C

**Impacto de B:** checkout no celular é caminho crítico de venda — centenas de vezes por dia, abandono em silêncio. Impacto típico: receita perdida agora (confiabilidade e crescimento podem ser consequências, mas o argumento direto é conversão/receita).

**Recusar ou adiar (C):** o job fiscal da madrugada. Ninguém espera na tela; termina às 4h e o contador só chega às 8h. “Código feio” não é impacto. Argumento: hoje não custa ao negócio; só vira prioridade se estourar a janela ou atrasar o contador. Manter alerta/métrica é aceitável sem gastar a sprint.

**Nota sobre A:** reclamação alta de uma pessoa; adiável com “primeiro o que mexe em receita”.
