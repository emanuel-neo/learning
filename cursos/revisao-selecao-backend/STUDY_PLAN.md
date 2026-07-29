# Plano de Estudo: Revisão Técnica para Seleção Backend

**Criado em:** 2026-07-28  
**Nível do estudante:** Intermediário  
**Profundidade do conteúdo:** Núcleo (Essencial)  
**Meta final:** Entrevista / seleção profissional

---

## Visão Geral

Plano de revisão intensiva (~1 semana) para consolidar o vocabulário, os trade-offs e o raciocínio técnico cobrados em seleções de vagas backend/plataforma. O estudante já estudou e construiu projetos nesses temas (sem experiência profissional formal) e precisa explicar e justificar decisões com clareza de entrevista. O currículo cobre 14 tópicos e 27 aulas, com foco em Java, APIs, dados NoSQL, microsserviços, sistemas distribuídos, mensageria, batch, boas práticas, CI/CD/DevOps e AWS, além dos diferenciais Specification-Driven Development e Front-End.

---

## Pré-requisitos

- Experiência prévia com Java e construção de APIs/serviços (mesmo que não profissional)
- Familiaridade básica com Git, SQL (modelagem, queries, índices, transações) e REST (recursos, verbos, status codes, autenticação)
- Noções conceituais de cloud; pouca experiência hands-on em AWS é esperada
- Disponibilidade para ritmo intenso (~3–4 aulas/dia) durante aproximadamente uma semana
- Editor de código e ambiente local apenas para exemplos pontuais de revisão (não é um curso de implementação)

---

## Estrutura dos Tópicos

### Tópico 1: Java

**Explicação:** Revisão ampla da linguagem e do runtime para perguntas típicas de entrevista: OOP, coleções, Streams, exceções, concorrência e JVM.

**Importância:** Alta

**Aulas:**
1. OOP e fundamentos Java — Explicar o modelo OOP do Java com clareza de entrevista
2. Coleções e Streams — Escolher estruturas e expressar processamento de dados de forma idiomática
3. Exceções e concorrência essencial — Raciocinar sobre erros e execução concorrente em cenários típicos
4. JVM, memória e GC — Responder perguntas comuns de runtime e performance em Java

---

### Tópico 2: Engenharia de Software

**Explicação:** Ciclo de vida de software e decisões com trade-offs. Fora de escopo: SOLID, design patterns e clean code.

**Importância:** Alta

**Aulas:**
1. Ciclo de vida e trade-offs — Descrever o ciclo de software e justificar trade-offs sem recorrer a catálogos de padrões

---

### Tópico 3: Git

**Explicação:** Revisão rápida em uma única aula; o estudante já conhece o fluxo.

**Importância:** Média

**Aulas:**
1. Revisão rápida de Git em time — Demonstrar domínio prático de Git em cenário de equipe

---

### Tópico 4: APIs REST

**Explicação:** Versionamento, contratos e boas práticas de design. Fora de escopo: recursos, verbos HTTP, status codes e autenticação (já conhecidos).

**Importância:** Alta

**Aulas:**
1. Versionamento e evolução de APIs — Comparar formas de versionar e evoluir APIs sem quebrar clientes
2. Contratos e boas práticas de design — Avaliar qualidade de um contrato de API e propor melhorias

---

### Tópico 5: Banco de Dados (foco NoSQL)

**Explicação:** Fundamentos e padrões NoSQL; SQL apenas como ponte breve. O estudante já domina modelagem, queries, índices e transações SQL.

**Importância:** Alta

**Aulas:**
1. Fundamentos NoSQL e escolha do modelo — Decidir quando NoSQL faz sentido e qual família usar
2. Consistência, partições e casos de uso NoSQL — Explicar limitações e padrões típicos de NoSQL em sistemas reais

---

### Tópico 6: Arquitetura de Microsserviços

**Explicação:** Decomposição, comunicação, resiliência, dados entre serviços e anti-padrões.

**Importância:** Alta

**Aulas:**
1. Decomposição e limites de serviço — Justificar como e por que dividir um sistema em serviços
2. Comunicação entre serviços — Escolher o estilo de comunicação adequado a um cenário
3. Resiliência, dados e anti-padrões — Analisar falhas parciais e anti-padrões clássicos de microsserviços

---

### Tópico 7: Arquitetura Distribuída e Escalabilidade

**Explicação:** Fundamentos de sistemas distribuídos, consistência/CAP, escala, cache, balanceamento e tolerância a falhas.

**Importância:** Alta

**Aulas:**
1. Fundamentos de sistemas distribuídos — Explicar por que sistemas distribuídos se comportam diferente de monolitos
2. Consistência, CAP e escala — Relacionar consistência, disponibilidade e escalabilidade em decisões de desenho
3. Cache, balanceamento e tolerância a falhas — Montar raciocínio de alta escala com trade-offs explícitos

---

### Tópico 8: Mensageria (brokers/streaming)

**Explicação:** Filas, tópicos, garantias de entrega, idempotência e diferença entre mensageria clássica e streaming.

**Importância:** Alta

**Aulas:**
1. Filas, tópicos e padrões — Explicar padrões de mensageria e quando aplicá-los
2. Entrega, idempotência e streaming — Justificar escolha entre fila e streaming com foco em confiabilidade

---

### Tópico 9: Batch Processing

**Explicação:** Processamento em lote, jobs, agendamento, volume e reprocessamento de falhas.

**Importância:** Média

**Aulas:**
1. Jobs, agendamento e reprocessamento — Desenhar mentalmente um fluxo batch robusto

---

### Tópico 10: Boas práticas

**Explicação:** Testes, segurança, monitoramento e documentação no contexto de backend.

**Importância:** Alta

**Aulas:**
1. Testes e segurança — Defender abordagem de testes e controles de segurança básicos
2. Monitoramento e documentação — Explicar como tornar um sistema observável e bem documentado

---

### Tópico 11: CI/CD e DevOps

**Explicação:** Pipelines, ambientes, deploy/release e cultura DevOps (agrupados pelo prazo de uma semana).

**Importância:** Alta

**Aulas:**
1. Pipelines CI/CD — Descrever um pipeline completo e seu valor
2. Deploy, ambientes e cultura DevOps — Relacionar automação de entrega com práticas DevOps

---

### Tópico 12: Cloud (AWS)

**Explicação:** Fundamentos AWS e serviços essenciais; experiência hands-on limitada é esperada — ênfase conceitual e mapeamento problema → serviço.

**Importância:** Alta

**Aulas:**
1. Fundamentos AWS e serviços core — Mapear problemas comuns aos serviços AWS mais cobrados
2. Integração e arquiteturas típicas na AWS — Esboçar uma arquitetura AWS simples e justificar os serviços

---

### Tópico 13: Specification-Driven Development

**Explicação:** Diferencial: contratos/especificações antes da implementação (ex.: OpenAPI) e o fluxo spec-first.

**Importância:** Média (diferencial)

**Aulas:**
1. SDD e contratos antes do código — Explicar SDD e seu valor como diferencial na seleção

---

### Tópico 14: Front-End

**Explicação:** Diferencial: visão geral suficiente para conversar na seleção e relacionar front com APIs.

**Importância:** Baixa-Média (diferencial)

**Aulas:**
1. Front-end e integração com APIs — Conversar sobre front-end no nível esperado para um diferencial de backend

---

## Caminho de Aprendizado

| Fase | Tópicos | Quantidade de aulas | Duração estimada |
|------|---------|---------------------|------------------|
| Fase 1 — Fundamentos | Java, Engenharia de Software, Git | 6 | ~1–1,5 dias |
| Fase 2 — APIs e dados | APIs REST, Banco de Dados (NoSQL) | 4 | ~1 dia |
| Fase 3 — Arquitetura | Microsserviços, Distribuída/Escalabilidade, Mensageria, Batch | 9 | ~2–2,5 dias |
| Fase 4 — Entrega e cloud | Boas práticas, CI/CD e DevOps, AWS | 6 | ~1,5–2 dias |
| Fase 5 — Diferenciais | SDD, Front-End | 2 | ~0,5 dia |

**Total:** 27 aulas · ritmo sugerido: 3–4 aulas/dia em ~7 dias

---

## Preferências do Estudante

- Revisão resumida e orientada a entrevista (não implementação profissional)
- Prazo aproximado de 1 semana até a seleção
- Já construiu projetos, mas não em contexto profissional formal
- AWS: poucos serviços usados na prática; priorizar conceitos e serviços mais cobrados
- Escopo reduzido onde já há domínio (Git condensado; REST básico e SQL profundo fora; SOLID/design patterns/clean code fora)

---

## Observações

### Profundidade: Núcleo (Essencial)

**Inclui:**
- Conceitos e vocabulário de entrevista
- Trade-offs típicos e raciocínio aplicável a cenários comuns
- Capacidade de explicar, comparar e justificar decisões

**Exclui:**
- Labs longos e implementação de projeto completo
- Edge cases avançados de produção e aprofundamento de especialização
- SOLID, design patterns e clean code
- REST básico (recursos, verbos, status codes, autenticação)
- SQL profundo (modelagem, queries, índices, transações) — apenas ponte para NoSQL
- Hands-on profundo em AWS (foco conceitual + mapeamento de serviços)

### Limites de escopo

- Este plano **não ensina do zero**; assume base intermediária e experiência prévia de construção
- Diferenciais (SDD e Front-End) ficam no final e em profundidade de conversa, não de especialização
- CI/CD e DevOps permanecem agrupados para caber no prazo de uma semana
