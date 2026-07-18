# Plano de Estudo: Estatística aplicada a UX

**Criado em:** 2026-07-18  
**Nível do estudante:** Intermediário  
**Profundidade do conteúdo:** Aprofundado  
**Meta final:** Trabalho profissional

---

## Visão Geral

Este plano desenvolve competência intermediária e aprofundada em estatística aplicada a UX e produto. O foco é julgamento profissional: desenhar análises, auditar vieses e experimentos, interpretar métricas com cautela e comunicar evidência com incerteza — especialmente em ambientes de empresa sem rigor acadêmico formal. O objetivo é decidir melhor com dados “bons o suficiente”, sem confundir associação com causalidade nem exagerar conclusões.

---

## Pré-requisitos

- Experiência prática em UX, produto ou analytics (já ter estudado e aplicado conceitos básicos)
- Familiaridade com pesquisas de usuário, métricas de produto ou dashboards
- Capacidade de ler gráficos e tabelas simples
- Não exige derivação matemática formal nem programação estatística

---

## Estrutura dos Tópicos

### Tópico 1: Fundamentos de dados em UX

**Explicação:** Posicionar evidência quantitativa no ciclo de produto e transformar perguntas de negócio em planos de análise com critérios de decisão pré-definidos.

**Importância:** Alta

**Aulas:**
1. Evidência quantitativa no ciclo de produto — Posicionar análise no fluxo de discovery, delivery e pós-lançamento sem depender de rigor acadêmico da empresa
2. De pergunta de negócio a desenho de análise — Especificar hipótese, métrica primária, segmentação e critérios de decisão antes de olhar os dados
3. Critérios de decisão e pré-compromisso — Definir go/no-go e regras de interpretação antes de ver o resultado

---

### Tópico 2: Descrições e leitura de métricas

**Explicação:** Ler resumos, distribuições, funis e dashboards de forma crítica, incluindo efeitos de composição que distorcem a narrativa agregada.

**Importância:** Alta

**Aulas:**
1. Resumos que enganam em produto — Diagnosticar quando média, mediana ou agregados misturam segmentos e distorcem a realidade
2. Distribuições, caudas e heterogeneidade — Ler variação entre usuários, cohorts e outliers como sinal de produto
3. Taxas, funis e mudanças relativas — Interpretar baseline, pontos percentuais vs percentual e mudanças relativas com contexto
4. Efeito de composição e Simpson em dashboards — Identificar quando o total sobe e o segmento cai (e o inverso)

---

### Tópico 3: Amostragem e viés no mundo real

**Explicação:** Avaliar representatividade, vieses sistêmicos, poder/precisão com amostra imperfeita e falhas de instrumentação que geram dados inválidos.

**Importância:** Alta

**Aulas:**
1. Representatividade e generalização — Delimitar para quem uma conclusão de analytics ou pesquisa realmente vale
2. Viéses sistêmicos em UX/analytics — Auditar seleção, sobrevivência, instrumentação e resposta antes de confiar no achado
3. Poder, precisão e amostra imperfeita — Calibrar expectativa de evidência ao N pequeno ou dados sujos do contexto real
4. Instrumentação quebrada e dados fantasma — Detectar eventos duplicados, missingness e métricas que mentem por coleta

---

### Tópico 4: Comparações e inferência aplicada

**Explicação:** Montar comparações defensáveis, julgar incerteza vs impacto prático e decidir com ou sem experimento formal, calibrando risco de erro.

**Importância:** Alta

**Aulas:**
1. Desenhar comparações válidas — Montar controles, períodos, matching informal e grupos naturais defensáveis
2. Incerteza, significância e tamanho de efeito — Julgar resultados pela combinação evidência estatística + relevância de negócio
3. Decisão sem experimento formal — Formalizar triangulação, pré-registro informal e critérios de go/no-go quando A/B não é viável
4. Intervalos, erros Tipo I/II e custo de decisão errada — Calibrar rigor ao risco concreto do negócio

---

### Tópico 5: Experimentos e testes A/B

**Explicação:** Desenhar, interpretar e auditar experimentos de produto, incluindo efeitos heterogêneos, guardrails e falhas que invalidam conclusões.

**Importância:** Alta

**Aulas:**
1. Desenho experimental de produto — Especificar unidade de randomização, métricas, duração e guardrails
2. Leitura avançada de resultados — Extrair decisão acionável a partir de lift, empates, efeitos e trade-offs (incluindo “manter como está”)
3. Falhas que invalidam experimentos — Auditar peeking, múltiplas comparações, novelty, sazonalidade e vazamento
4. Efeitos heterogêneos e segmentos — Identificar quando o efeito médio esconde ganhadores e perdedores
5. Métricas múltiplas, guardrails e trade-offs — Otimizar uma métrica sem destruir outra

---

### Tópico 6: Pesquisa com usuários e escalas

**Explicação:** Analisar escalas e métricas de percepção com responsabilidade, incluindo vieses introduzidos pelo próprio questionário.

**Importância:** Média–Alta

**Aulas:**
1. Análise responsável de escalas — Tratar Likert e ordinais sem agregação ou inferência ingênuas
2. NPS, CSAT e métricas de percepção — Integrar satisfação a hipóteses e ações sem tratá-las como verdade absoluta
3. Viés de resposta e desenho de pergunta — Reconhecer como o questionário distorce o que se “mede”

---

### Tópico 7: Causalidade e armadilhas

**Explicação:** Separar associação de causalidade, construir hipóteses rivais e usar quase-experimentos observacionais com limites explícitos.

**Importância:** Alta

**Aulas:**
1. Correlação, causalidade e identificabilidade — Separar o que os dados de produto permitem afirmar do que não permitem
2. Confounders, mediação e hipóteses rivais — Construir e priorizar explicações alternativas antes de recomendar mudança
3. Quase-experimentos no produto — Aplicar diff-in-diff informal, interrupções e limites de causalidade observacional

---

### Tópico 8: Comunicação e rigor adaptado

**Explicação:** Comunicar evidência para stakeholders, emoldurar incerteza como input de decisão e consolidar um playbook de rigor adaptado ao ambiente real — incluindo auditoria de cases frágeis.

**Importância:** Alta

**Aulas:**
1. Narrativa decisória com números — Estruturar pergunta → método → evidência → limites → recomendação
2. Incerteza, risco e trade-offs — Comunicar confiança e risco em linguagem de empresa, sem jargão acadêmico
3. Playbook profissional de evidência — Consolidar critérios reutilizáveis de “bom o suficiente” no dia a dia
4. Revisão de case: auditar um achado frágil — Aplicar o playbook a um cenário realista de empresa

---

## Caminho de Aprendizado

| Fase | Tópicos | Quantidade de aulas | Duração estimada |
|------|---------|---------------------|------------------|
| Fase 1 — Base analítica | Tópicos 1–2 | 7 | ~7–10 h |
| Fase 2 — Validade dos dados | Tópico 3 | 4 | ~4–6 h |
| Fase 3 — Comparar e decidir | Tópico 4 | 4 | ~4–6 h |
| Fase 4 — Experimentos | Tópico 5 | 5 | ~5–8 h |
| Fase 5 — Pesquisa e causalidade | Tópicos 6–7 | 6 | ~6–9 h |
| Fase 6 — Comunicação e rigor | Tópico 8 | 4 | ~4–6 h |
| **Total** | **8** | **30** | **~30–45 h** |

---

## Preferências do Estudante

- Nível intermediário (não iniciante absoluto)
- Foco em trabalho profissional
- Dificuldade central: aplicar estatística no dia a dia quando a empresa não opera com rigor acadêmico
- Preferência por rigor adaptado, decisão e comunicação — não por teoria matemática pura
- Aulas enxutas (cerca de 30–60 minutos), com aprofundamento em casos-limite e falhas

---

## Observações

- **Profundidade: Aprofundado** — inclui desenho de análise, auditoria de vieses/experimentos, trade-offs, modos de falha, quase-experimentos e comunicação decisória
- **Inclui:** julgamento profissional, critérios “bons o suficiente”, leitura crítica de dashboards, A/B, surveys e causalidade aplicada a produto/UX
- **Exclui:** derivação matemática formal, implementação de pipelines/SQL, bibliotecas estatísticas avançadas e teoria assintótica pura
- Este documento é imutável após a aprovação; o progresso é acompanhado apenas em `STUDY_PROGRESS.md`
