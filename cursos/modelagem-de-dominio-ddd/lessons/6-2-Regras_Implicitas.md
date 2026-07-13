---
module_number: 6
lesson_in_module: 2
lesson_number: 6-2
lesson_name: Regras Implícitas
captured_date: 2026-07-12
course: modelagem-de-dominio-ddd
---

# Módulo 6 — Modelagem de Regras
## Aula 2: Regras Implícitas

## 1. Introdução

Na aula anterior, vimos as **regras explícitas**: regras que o especialista consegue declarar diretamente, como “mensalistas recebem 50% de desconto”.

Agora estudaremos as **regras implícitas**: restrições e decisões que fazem parte do negócio, mas que ninguém formulou claramente.

Elas costumam aparecer em frases como:

- “Sempre fazemos desse jeito.”
- “Isso nunca acontece.”
- “O sistema antigo não permite.”
- “Só a Ana sabe tratar esses casos.”
- “É óbvio que não pode.”

Descobri-las é importante porque uma regra desconhecida não deixa de existir. Ela apenas fica escondida em procedimentos manuais, planilhas, decisões individuais, dados históricos ou comportamentos do sistema legado.

Essa habilidade será útil durante entrevistas, análise de processos, investigação de incidentes e evolução de sistemas existentes.

## 2. Teoria

### O que é uma regra implícita?

Uma **regra implícita** é uma regra de domínio sugerida pelo comportamento ou pelo contexto, mas que ainda não foi claramente declarada e validada.

Considere este diálogo:

> Desenvolvedor: “Posso cancelar uma reserva depois do check-in?”
> Especialista: “Nunca tentamos fazer isso.”

A resposta não apresenta uma regra formal. Entretanto, ela revela uma possível restrição: uma reserva não pode ser cancelada depois do check-in.

Isso ainda é apenas uma **hipótese de regra**. Precisamos perguntar se o cancelamento é realmente proibido, se existe outro procedimento, se alguém pode autorizar uma exceção ou se o sistema antigo apenas não oferece essa função.

Uma regra implícita não deve ser convertida imediatamente em código. Primeiro, precisa ser descoberta, formulada e validada.

### Regra implícita não significa regra secreta

Normalmente, ninguém está escondendo a regra. Ela permanece implícita porque o especialista:

- aplica a decisão automaticamente;
- considera a regra óbvia;
- conhece o contexto que falta ao desenvolvedor;
- aprendeu pela experiência, não por documentação;
- conhece exceções demais para formular uma frase simples.

O conhecimento pode estar presente na prática mesmo quando está ausente nos documentos.

### Indício, hipótese e regra validada

| Estágio | Exemplo |
|---|---|
| Indício | “Pedidos assim sempre vão para análise.” |
| Hipótese | Pedidos acima de determinado risco precisam de análise manual. |
| Regra validada | Pedidos com risco superior a 70 exigem aprovação de um analista. |

O indício inicia a investigação. A hipótese torna a ideia discutível. Somente depois da confirmação do especialista temos uma regra adequada para o modelo.

### Onde encontrar regras implícitas?

**1. Exceções e contornos manuais**

Planilhas paralelas, anotações e aprovações por mensagem frequentemente compensam algo que o processo oficial não representa.

**2. Sequências repetidas**

Se uma atividade sempre acontece antes de outra, pode existir uma pré-condição ainda não declarada. Por exemplo, o pagamento sempre ser confirmado antes da emissão do ingresso pode indicar que um ingresso só pode ser emitido após a confirmação do pagamento.

**3. Estados que nunca aparecem**

Se os dados nunca contêm determinada combinação, talvez ela seja proibida. Porém, a ausência também pode ser coincidência ou limitação dos dados.

**4. Permissões e autoridades**

Quando apenas determinada pessoa executa uma operação, pode haver uma regra de autorização. É preciso verificar se isso é regra do negócio ou apenas a configuração atual do sistema.

**5. Vocabulário impreciso**

Palavras como “normalmente”, “geralmente”, “adequado” e “caso especial” escondem critérios. Expressões como “cliente antigo” precisam ser transformadas em condições observáveis.

**6. Falhas e incidentes**

Incidentes revelam expectativas que só se tornam visíveis quando são violadas. Se dois atendentes reservaram a mesma vaga e o especialista afirma que isso não poderia acontecer, pode existir uma regra de exclusividade.

### Perguntas que revelam regras implícitas

- O que precisa ser verdade antes disso?
- O que nunca pode acontecer?
- Como você percebe que algo está errado?
- Quem pode autorizar essa operação?
- O que acontece quando o procedimento normal não funciona?
- Por que esta etapa existe?
- Você já abriu uma exceção? Em que circunstância?
- Se removermos esta etapa, o que pode dar errado?
- O sistema permite algo que o negócio não deveria permitir?
- Qual decisão uma pessoa experiente toma sem consultar o manual?

Essas perguntas procuram restrições, dependências, autoridade, precedência e exceções.

### Regra de domínio ou limitação técnica?

Nem todo comportamento observado representa uma regra de negócio. Um limite de 30 caracteres para nomes pode ser exigência legal, decisão operacional, limite do banco de dados antigo ou restrição acidental da interface.

Para distinguir, use uma pergunta contrafactual:

> Se substituíssemos completamente o sistema amanhã, essa restrição ainda precisaria existir?

Se a resposta for “sim, porque o negócio exige”, provavelmente é uma regra de domínio. Se for “não, era apenas uma limitação do sistema”, não deve contaminar o novo modelo.

## 3. Exemplos simples

### Exemplo 1 — Estacionamento

Observação: quando resta apenas uma vaga, o atendente coloca um cone e não permite novas entradas.

Hipótese: a última vaga deve permanecer disponível para emergências.

Perguntas de validação:

- Para quais emergências?
- Isso vale em todos os horários?
- Quem pode liberar a vaga?
- A vaga é realmente a última ou é uma vaga específica?

Depois da validação, a regra poderia ser: durante o horário comercial, uma vaga deve ser reservada para veículos de emergência.

### Exemplo 2 — Biblioteca

Observação: os bibliotecários nunca emprestam o último exemplar de uma obra de referência.

Hipótese: pelo menos um exemplar de cada obra de referência deve permanecer na biblioteca.

Essa regra talvez não esteja documentada, mas protege uma necessidade do domínio: garantir consulta local.

### Exemplo 3 — Marketplace

Observação: pedidos de vendedores novos são revisados manualmente antes do pagamento.

Hipótese inicial: todo pagamento para vendedor novo precisa de revisão manual.

Após conversar com o especialista, surge uma regra mais precisa: nos primeiros 30 dias após a ativação, pagamentos superiores a R$ 2.000 exigem revisão antifraude.

A observação revelou a regra, mas somente a investigação encontrou seus verdadeiros critérios.

## 4. Casos-limite

- **Comportamento sem regra:** funcionários podem seguir um hábito que não representa obrigação do negócio.
- **Regra obsoleta:** o comportamento pode ter sido necessário no passado, mas já não ter justificativa.
- **Exceção confundida com regra:** uma decisão de emergência pode parecer o procedimento normal.
- **Dados incompletos:** a ausência de uma combinação nos dados não prova que ela seja proibida.
- **Especialistas em desacordo:** departamentos diferentes podem aplicar regras incompatíveis.
- **Regra dependente do contexto:** uma restrição pode valer apenas para certa filial, produto, canal ou período.
- **Sistema legado como falsa autoridade:** o sistema pode impor uma forma de trabalho sem que o negócio precise dela.

## 5. Erros comuns

- **Implementar a primeira hipótese:** um indício não é confirmação.
- **Perguntar apenas “qual é a regra?”:** exemplos, exceções e decisões revelam mais conhecimento.
- **Copiar o comportamento do sistema legado:** o legado mistura regras, decisões técnicas e acidentes históricos.
- **Ignorar procedimentos manuais:** planilhas e mensagens paralelas podem conter regras importantes.
- **Aceitar palavras vagas:** “cliente antigo” e “valor alto” precisam de critérios observáveis.
- **Não investigar exceções:** uma regra incompleta pode bloquear situações legítimas.
- **Tratar toda regularidade como obrigação:** algo acontecer sempre não significa que precise acontecer sempre.

## 6. Boas práticas

- Registre descobertas inicialmente como **hipóteses**, não como fatos.
- Anote a evidência que originou cada hipótese.
- Use exemplos concretos para validar o entendimento.
- Peça contraexemplos: “Quando essa regra não se aplica?”
- Converse com pessoas que exercem papéis diferentes.
- Investigue o motivo da regra, não apenas sua forma atual.
- Separe regra de domínio, política operacional e limitação técnica.
- Transforme expressões vagas em critérios observáveis.
- Dê à regra validada um nome compatível com a linguagem ubíqua.
- Preserve a origem e a justificativa de regras sensíveis.

Um registro simples pode usar esta estrutura:

```text
Indício:
O que foi observado?

Hipótese:
Qual regra pode explicar o comportamento?

Perguntas abertas:
O que ainda precisa ser esclarecido?

Regra validada:
Qual afirmação foi confirmada pelo especialista?

Exceções:
Quando ela não se aplica?
```

## 7. Resumo da aula

- Regras implícitas aparecem no comportamento e no contexto, mas ainda não foram claramente declaradas.
- Um comportamento observado produz um **indício**, não uma regra definitiva.
- O indício deve virar uma hipótese e depois ser validado com especialistas.
- Processos manuais, sequências repetidas, permissões, incidentes e palavras vagas são fontes valiosas.
- Nem todo comportamento do sistema legado representa uma regra de domínio.
- Exemplos, contraexemplos e perguntas contrafactuais ajudam a revelar a regra real.

## 8. Exercício

Você está investigando o processo de uma **clínica médica** e observa estas situações:

1. A recepcionista nunca agenda dois retornos consecutivos para o mesmo médico.
2. Exames com resultado alterado são colocados manualmente no topo de uma planilha.
3. Somente uma funcionária modifica o convênio registrado depois que a consulta foi realizada.
4. O sistema não aceita observações com mais de 200 caracteres.

Para cada situação, descreva:

- o indício observado;
- uma possível regra implícita;
- duas perguntas que você faria ao especialista;
- como verificaria se é uma regra de domínio ou apenas um hábito/limitação técnica.

Não é necessário decidir onde a regra viveria no código. O objetivo é praticar a descoberta sem transformar hipóteses em certezas.

## 9. Resposta do exercício

### Situação 1 — Dois retornos consecutivos

- **Indício:** a recepcionista evita agendar dois retornos seguidos para o mesmo médico.
- **Hipótese:** deve existir um intervalo entre retornos para absorver atrasos ou permitir outra categoria de consulta.
- **Perguntas:** “Que problema dois retornos consecutivos causariam?” e “Existem médicos, horários ou circunstâncias em que isso é permitido?”
- **Verificação:** observar o processo de outros médicos e recepcionistas, procurar uma política clínica e simular o agendamento. Se for apenas preferência de uma pessoa, não é regra geral do domínio.

### Situação 2 — Exames alterados no topo

- **Indício:** resultados alterados recebem prioridade manual na planilha.
- **Hipótese:** exames alterados precisam ser avaliados antes dos resultados normais.
- **Perguntas:** “Quem ou o que determina que o resultado está alterado?” e “Qual prazo ou ação é exigido depois dessa classificação?”
- **Verificação:** consultar protocolos clínicos e entrevistar médicos e equipe de enfermagem. Uma obrigação baseada em risco clínico continua válida sem a planilha; a ordenação específica da planilha pode ser apenas solução operacional.

### Situação 3 — Alteração de convênio

- **Indício:** somente uma funcionária altera o convênio após a realização da consulta.
- **Hipótese:** alterações posteriores exigem autorização especial por impacto em faturamento ou auditoria.
- **Perguntas:** “Por que apenas essa funcionária realiza a alteração?” e “Qual papel deveria possuir formalmente essa autoridade?”
- **Verificação:** consultar regras de faturamento, auditoria e convênios. Se a autoridade estiver ligada a um papel e a uma responsabilidade do negócio, há uma regra; se somente essa pessoa conhece o procedimento, existe concentração acidental de conhecimento.

### Situação 4 — Limite de 200 caracteres

- **Indício:** o sistema rejeita observações acima de 200 caracteres.
- **Hipótese:** registros clínicos podem ter um tamanho máximo obrigatório.
- **Perguntas:** “O que os usuários fazem quando precisam registrar mais informações?” e “Alguma norma ou integração determina esse limite?”
- **Verificação:** analisar banco de dados, interface, integrações e requisitos regulatórios. Se um sistema novo puder remover o limite sem prejudicar o negócio, trata-se de limitação técnica, não de regra de domínio.
