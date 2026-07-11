---
module_number: 1
lesson_in_module: 4
lesson_number: 1-4
lesson_name: Conhecimento Explícito e Implícito
captured_date: 2026-07-03
course: modelagem-de-dominio-ddd
---

# Aula: Conhecimento Explícito e Implícito

## 1. Introdução

Na modelagem de domínio, nem todo conhecimento necessário para construir um sistema está escrito em documentos, regras ou procedimentos. Muitas vezes, as pessoas sabem certas coisas de forma intuitiva porque fazem isso há muito tempo. Esse tipo de conhecimento é chamado de conhecimento implícito.

O problema é que, quando esse conhecimento não é tornado explícito, ele se torna invisível para a equipe. O resultado é que o sistema pode ser construído com base em suposições erradas, gerando bugs, conflitos e modelos incompletos.

## 2. Teoria

Conhecimento explícito é a informação que pode ser documentada, compartilhada e comunicada diretamente. Por exemplo:
- uma regra de negócio escrita em um manual;
- uma política formal da empresa;
- uma instrução clara para um processo.

Conhecimento implícito é aquilo que as pessoas “sabem”, mas não conseguem explicar facilmente. Pode incluir:
- intuição adquirida com experiência;
- convenções informais;
- hábitos da equipe;
- suposições que todos consideram óbvias.

Na prática, o trabalho de modelagem é transformar conhecimento implícito em conhecimento explícito. Isso é essencial porque:
- reduz ambiguidades;
- evita interpretações diferentes;
- melhora a comunicação entre especialistas de negócio e desenvolvedores;
- cria um modelo mais confiável.

Uma forma simples de pensar nisso é esta:
- conhecimento explícito é “o que é dito”;
- conhecimento implícito é “o que é assumido”.

## 3. Exemplos Simples

Exemplo 1:
Em uma loja, a regra “um cliente pode devolver um produto em até 7 dias” é explícita. Ela pode ser escrita e validada.

Por outro lado, a frase “clientes fiéis costumam receber prioridade no atendimento” pode ser implícita. Talvez ela não tenha sido formalizada, mas a equipe já entende que isso acontece.

Exemplo 2:
Em um sistema hospitalar, a instrução “pacientes críticos devem ser atendidos primeiro” pode ser explícita se for formalizada.

Mas a ideia “a equipe sempre prioriza o paciente mais urgente, mesmo quando há uma fila longa” pode ser implícita, porque está incorporada na cultura operacional.

## 4. Casos Limites

Nem todo conhecimento implícito é ruim. Algumas decisões são baseadas em experiência e funcionam bem. O problema é quando esse conhecimento nunca é questionado.

Algumas situações difíceis incluem:
- o conhecimento implícito muda com o tempo;
- especialistas diferentes têm versões diferentes do mesmo processo;
- uma regra que parece óbvia pode não ser verdadeira em todas as situações;
- um detalhe pequeno pode ser crucial para o domínio.

Por isso, não basta descobrir o que as pessoas fazem. Também é preciso entender por que fazem, quando fazem e quais exceções existem.

## 5. Erros Comuns

Erros comuns nessa etapa incluem:
- assumir que todo mundo entende o mesmo processo;
- confundir hábito com regra formal;
- documentar apenas o que já está escrito, sem perguntar o que está sendo deixado de lado;
- tratar o conhecimento implícito como irrelevante;
- não validar suposições com especialistas.

## 6. Boas Práticas

Algumas boas práticas são:
- fazer perguntas abertas durante entrevistas;
- pedir exemplos reais de situações;
- registrar suposições e discuti-las;
- separar “regra” de “hábito”;
- criar um glossário de termos do domínio;
- revisar o modelo com especialistas com frequência.

Uma regra prática útil é sempre perguntar:
- “Isso é sempre verdade?”
- “Existe alguma exceção?”
- “Por que isso acontece?”
- “Isso é uma regra formal ou apenas uma prática?”

## 7. Resumo da Aula

A diferença entre conhecimento explícito e implícito é central para a modelagem de domínio. O conhecimento explícito é claro e documentável. O conhecimento implícito existe em experiências, hábitos e suposições. O papel do modelador é descobrir esse conhecimento escondido, torná-lo visível e transformá-lo em algo que possa orientar a construção do sistema.

## 8. Exercício

Escolha um processo do seu dia a dia ou de um domínio que você conheça bem. Liste:
- 3 coisas que são explícitas;
- 3 coisas que são implícitas;
- 2 suposições que provavelmente não foram escritas formalmente.

Depois, transforme cada item implícito em uma regra ou em uma pergunta de esclarecimento.
