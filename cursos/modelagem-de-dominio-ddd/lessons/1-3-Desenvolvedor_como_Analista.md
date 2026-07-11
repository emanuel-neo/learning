---
module_number: 1
lesson_in_module: 3
lesson_number: 1-3
lesson_name: Desenvolvedor como Analista
captured_date: 2026-07-03
course: modelagem-de-dominio-ddd
---

# Aula: Desenvolvedor como Analista

### 1. Introdução
Nesta aula, você vai aprender que, em modelagem de domínio, o desenvolvedor não atua apenas como quem escreve código. Ele também desempenha um papel importante como analista, ajudando a transformar conhecimento do negócio em um modelo claro e útil. Esse papel é essencial porque muitas decisões de design dependem de compreender corretamente o problema antes de implementar qualquer solução.

### 2. Teoria
Em DDD, o desenvolvedor muitas vezes precisa agir como um intermediário entre o negócio e a tecnologia.

Isso significa que ele deve:
- ouvir especialistas e stakeholders;
- fazer perguntas para descobrir o que realmente importa;
- identificar termos ambíguos;
- transformar conhecimento implícito em conceitos explícitos;
- ajudar a construir uma visão compartilhada do domínio.

Em outras palavras, o desenvolvedor não apenas “implementa requisitos”; ele também ajuda a descobrir, estruturar e validar o conhecimento do domínio.

Essa postura é importante porque:
- o problema nem sempre está completamente descrito;
- diferentes pessoas podem entender o mesmo conceito de forma diferente;
- software ruim costuma nascer de interpretação equivocada do negócio.

Portanto, ser um “developer as analyst” é assumir responsabilidade por compreender o domínio, não só por codificar.

### 3. Exemplos simples
Imagine que alguém diga: “Preciso de um sistema para gerenciar reservas”.

Um desenvolvedor que atua como analista perguntaria:
- O que exatamente é uma reserva?
- Quem pode criar uma reserva?
- Quando ela é válida?
- O que acontece se ela for cancelada?

Em um sistema de duelo, por exemplo, se alguém fala em “campo”, o desenvolvedor deveria perguntar:
- O que é uma zona de campo?
- Quantos slots existem?
- Uma carta pode ocupar mais de um slot?
- O que acontece se um slot estiver vazio?

Essas perguntas ajudam a transformar ideias vagas em conceitos claros.

### 4. Edge Cases
Alguns cenários exigem ainda mais cuidado:
- especialistas podem dar respostas incompletas ou inconsistentes;
- um termo pode ter significados diferentes para pessoas diferentes;
- algumas regras do negócio são conhecidas apenas implicitamente;
- o que parece óbvio para o negócio pode não ser óbvio para a implementação.

Nesses casos, o papel do desenvolvedor como analista é justamente reduzir incertezas e tornar o entendimento mais explícito.

### 5. Erros comuns
Alguns erros são frequentes:
- assumir que os requisitos já estão completos;
- começar a codificar sem entender o contexto;
- aceitar termos sem validar o significado;
- esquecer que o domínio pode mudar durante o processo;
- tratar análise como algo opcional ou secundário.

Esses erros geram modelos confusos e software que não representa bem o negócio.

### 6. Boas práticas
Algumas práticas ajudam bastante:
- faça perguntas simples e objetivas;
- capture suposições e dúvidas;
- use exemplos concretos para validar entendimento;
- registre termos importantes em uma espécie de glossário;
- valide ideias com pessoas que conheçam o domínio;
- revise o modelo continuamente.

A melhor análise não é a mais longa, mas a mais útil.

### 7. Resumo
O papel do desenvolvedor como analista é essencial em DDD. Ele não apenas implementa soluções, mas também ajuda a descobrir, organizar e validar o conhecimento do domínio. Essa habilidade torna o software mais alinhado ao negócio e reduz o risco de construir algo que não resolve o problema real.

### 8. Exercício
Escolha um domínio simples, como uma biblioteca ou um sistema de duelo, e escreva:
- três perguntas que você faria para esclarecer um conceito importante;
- uma suposição que seria importante validar antes de modelar.

Se quiser, eu posso corrigir sua resposta e então seguimos para a próxima aula.

### 9. Exemplos adicionais de análise de domínio

A partir do contexto de duelo, a análise pode evoluir para perguntas mais específicas:

- O que é um Slot?
  - É uma posição disponível em um Campo onde uma Carta pode ser colocada.

- Quem realiza essa ação?
  - O Jogador é quem posiciona a Carta em um Slot.

- O que acontece?
  - A Carta passa a ocupar esse Slot e o estado do Campo é atualizado.

- Suposição de domínio:
  - O sistema precisa registrar a relação entre Carta e Slot para identificar a posição da Carta no duelo.

- Fluxo de dados:
  1. O Jogador escolhe uma Carta.
  2. O sistema identifica o Campo e o Slot escolhido.
  3. O sistema valida se o Slot está livre.
  4. O sistema associa a Carta ao Slot.
  5. O estado do Campo é atualizado.

### 10. Versão formal em linguagem de DDD

- Conceito: Slot
  - Representa uma posição válida dentro de um Campo.

- Regra de negócio:
  - Um Slot só pode conter uma Carta por vez.
  - Uma Carta só pode ser posicionada em um Slot disponível.

- Ação:
  - O Jogador realiza o posicionamento da Carta.

- Comportamento esperado:
  - O sistema registra a relação entre Carta e Slot e atualiza o estado do Campo.

- Invariante:
  - Não podem existir duas Cartas ocupando o mesmo Slot ao mesmo tempo.

- Evento de domínio:
  - CartaPosicionadaNoCampo
