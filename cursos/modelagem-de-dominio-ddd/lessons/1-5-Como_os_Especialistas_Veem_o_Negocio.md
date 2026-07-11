---
module_number: 1
lesson_in_module: 5
lesson_number: 1-5
lesson_name: Como os Especialistas Veem o Negócio
captured_date: 2026-07-03
course: modelagem-de-dominio-ddd
---

# Aula: Como os Especialistas Veem o Negócio

## 1. Introdução

Nesta aula, vamos aprender a olhar o negócio como um especialista o vê. Muitas vezes, a equipe de desenvolvimento recebe descrições do domínio de forma incompleta ou fragmentada. O desafio não é apenas ouvir o que as pessoas dizem, mas entender como elas pensam, quais objetivos possuem e quais restrições consideram naturais.

Essa habilidade é importante porque um modelo de domínio não é feito apenas com regras formais. Ele precisa refletir a forma como o negócio realmente funciona na cabeça de quem o conhece bem.

## 2. Teoria

Especialistas de domínio costumam ter um modelo mental do negócio formado por experiência, contexto e prática cotidiana. Esse modelo nem sempre é explícito, e pode diferir da forma como um desenvolvedor enxerga a mesma situação.

Ao estudar como os especialistas veem o negócio, buscamos descobrir:
- seus objetivos;
- os problemas que desejam resolver;
- o vocabulário que usam;
- as restrições que consideram importantes;
- as exceções que lidam rotineiramente.

Uma forma útil de pensar é esta: especialistas não descrevem apenas processos. Eles também explicam significados. Eles podem dizer:
- “Isso é urgente porque...”
- “Só fazemos isso quando...”
- “Essa regra existe para evitar...”

Portanto, o papel do analista é traduzir essas perspectivas em um modelo útil para o design de software.

## 3. Exemplos Simples

Imagine um restaurante:

- um garçom enxerga o negócio como fluxo: receber clientes, anotar pedidos, servir comida e fechar a conta;
- um cozinheiro enxerga como coordenação de preparo, tempo e qualidade;
- um gerente enxerga como receita, giro das mesas e satisfação do cliente.

Todos falam do mesmo negócio, mas estão focando em partes diferentes dele.

Outro exemplo é um hospital:
- uma enfermeira foca em segurança do paciente e urgência;
- uma recepcionista foca em agendamento e disponibilidade;
- um administrador foca em conformidade e custo.

Cada perspectiva revela algo importante sobre o domínio.

## 4. Casos Limites

Nem todos os especialistas descrevem o domínio da mesma forma. Alguns podem:
- focar apenas no caminho “feliz”;
- omitir exceções porque parecem óbvias;
- usar termos ambíguos;
- descrever o negócio a partir de uma perspectiva muito restrita da função.

Além disso, especialistas podem não conseguir explicar tudo de forma clara. Muitas vezes, eles sabem mais do que conseguem verbalizar. Por isso, é preciso combinar escuta com observação, exemplos e perguntas de acompanhamento.

## 5. Erros Comuns

Erros comuns nesta aula:
- assumir que a visão de um único especialista é suficiente;
- ouvir apenas o que parece “formal” e ignorar o contexto;
- confundir processo com intenção;
- aceitar termos vagos sem perguntar o que eles significam;
- tratar o domínio como uma sequência de tarefas, e não como um conjunto de significados e objetivos.

## 6. Boas Práticas

Algumas boas práticas:
- perguntar “por que isso é importante?”;
- pedir exemplos reais e contraexemplos;
- buscar entender o objetivo de cada regra;
- comparar diferentes perspectivas de especialistas;
- registrar termos usados e perguntar sobre seu significado;
- observar o contexto em que as decisões acontecem.

A ideia central é: não procure apenas “o que eles fazem”, mas também “como eles entendem o problema”.

## 7. Resumo da Aula

Especialistas veem o negócio por meio de sua experiência, objetivos e restrições. Entender essas perspectivas é essencial para construir um bom modelo de domínio. O modelador precisa aprender a interpretar não apenas procedimentos explícitos, mas também os modelos mentais por trás deles.

## 8. Exercício

Escolha um processo de um domínio que você conheça bem, como atendimento, vendas, logística, educação ou saúde. Liste:
- 3 objetivos importantes para os especialistas desse processo;
- 3 restrições ou regras que eles consideram naturais;
- 2 termos usados por eles que podem ter significados diferentes para outras pessoas.

Depois, escreva uma frase explicando como uma pessoa de outra função poderia interpretar esse mesmo processo de maneira diferente.

Resposta possível:

- Objetivos importantes:
  - garantir que o atendimento seja rápido;
  - evitar erros no processo;
  - manter a satisfação do cliente.

- Restrições ou regras naturais:
  - um pedido só pode ser finalizado se todos os dados obrigatórios estiverem preenchidos;
  - um produto não pode ser entregue sem confirmação de pagamento;
  - situações de emergência precisam ter prioridade.

- Termos que podem ter significados diferentes:
  - “prioridade”;
  - “cliente fiel”;
  - “atendimento urgente”.

- Diferente interpretação de outra função:
  - para o time de suporte, “prioridade” pode significar rapidez no atendimento, enquanto para o financeiro pode significar proteção contra fraude ou risco de perda.
