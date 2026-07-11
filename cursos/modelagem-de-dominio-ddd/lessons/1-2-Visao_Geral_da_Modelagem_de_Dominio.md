---
module_number: 1
lesson_in_module: 2
lesson_number: 1-2
lesson_name: Visão Geral da Modelagem de Domínio
captured_date: 2026-07-03
course: modelagem-de-dominio-ddd
---

# Aula: Visão Geral da Modelagem de Domínio

### 1. Introdução
Nesta aula, você vai aprender o que é modelagem de domínio e por que ela é importante para criar software alinhado ao negócio. O objetivo não é apenas “descrever o sistema”, mas traduzir o conhecimento do domínio em uma representação útil para o design. Isso é essencial porque muitos problemas de software surgem quando o time não entende bem o problema que está resolvendo.

### 2. Teoria
Modelagem de domínio é a atividade de criar uma representação simplificada do domínio, destacando os conceitos mais importantes, suas relações e as regras que governam o comportamento do negócio.

Alguns pontos centrais:
- O modelo de domínio é uma abstração do problema, não uma cópia da realidade.
- Ele ajuda a conectar conhecimento de especialistas, requisitos e decisões de design.
- Um bom modelo revela o que importa no domínio: conceitos, regras, papéis e comportamentos.
- Diferente de banco de dados ou de código, o modelo de domínio está no nível do significado.

Em outras palavras, a modelagem de domínio serve para responder perguntas como:
- Quais conceitos são importantes?
- Como eles se relacionam?
- Quais regras precisam sempre ser respeitadas?

### 3. Exemplos simples
Em uma biblioteca, o modelo pode incluir:
- Livro
- Membro
- Empréstimo
- Multa

Esses conceitos ajudam a entender o funcionamento do sistema sem entrar ainda em detalhes técnicos.

Em um sistema de duelo, por exemplo:
- Duelo
- Jogador
- Carta
- Turno

Esses elementos formam uma visão conceitual do problema. O código posterior vai implementar essa ideia.

### 4. Edge Cases
- Nem tudo que existe no sistema é um conceito de domínio. Interface, logs e autenticação geralmente não são o foco principal do modelo.
- Um modelo pode ficar ruim se tentar descrever todos os detalhes do sistema logo no início.
- O mesmo termo pode ter significados diferentes dependendo do contexto.
- O modelo precisa evoluir conforme o conhecimento do domínio cresce.

### 5. Erros comuns
- Confundir modelo de domínio com modelo de banco de dados.
- Modelar apenas com base em tecnologia, e não em negócio.
- Ignorar termos usados pelos especialistas.
- Criar um modelo excessivamente detalhado logo no começo.
- Tratar o modelo como algo fixo, quando ele deveria mudar com o tempo.

### 6. Boas práticas
- Comece pelo problema e pelo entendimento do negócio.
- Converse com especialistas e pessoas que conheçam o contexto.
- Use a linguagem do domínio sempre que possível.
- Foque nos conceitos mais relevantes e nas regras importantes.
- Revise o modelo continuamente à medida que novas informações surgirem.

### 7. Resumo
Modelagem de domínio é o processo de transformar conhecimento sobre um problema em uma representação estruturada e útil. Ela ajuda a capturar conceitos, relações e regras essenciais, servindo como base para decisões de software. Um bom modelo não tenta ser perfeito desde o começo; ele deve ser claro, útil e evolutivo.

### 8. Exercício
Para o domínio de um sistema de duelo, liste:
- quatro conceitos importantes do domínio;
- duas relações entre esses conceitos;
- uma regra de negócio simples.

Se quiser, eu posso revisar sua resposta antes de seguirmos para a próxima aula.
