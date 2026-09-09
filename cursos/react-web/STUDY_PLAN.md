# Plano de Estudo: React Web com TypeScript

**Criado em:** 2026-09-09  
**Nível do estudante:** Básico, avançando para intermediário  
**Profundidade do conteúdo:** Aprofundado  
**Meta final:** Desenvolver competência prática para trabalhar profissionalmente com React

---

## Visão Geral

Este plano conduz uma revisão intensiva de React Web, dos fundamentos à organização profissional de uma aplicação. O núcleo possui 20 aulas distribuídas em cinco dias e evolui uma única aplicação com TypeScript, componentes, formulários, API, rotas, estado compartilhado, testes e build. Após o núcleo, 13 aulas extras aprofundam bibliotecas e decisões comuns em aplicações maiores.

---

## Capacidade Final e Evidência

Ao concluir o núcleo, o estudante deverá ser capaz de estruturar, implementar, testar e gerar o build de uma aplicação React tipada, justificando a divisão de componentes, a localização dos estados, o uso de efeitos e a separação entre interface, regras de negócio e acesso a dados.

A evidência será uma aplicação evolutiva contendo:

- Componentes reutilizáveis e tipados
- Formulário controlado e validado
- Consumo de API com estados de carregamento e erro
- Navegação entre páginas
- Estado local e compartilhado
- Lógica extraída para Hooks personalizados
- Testes dos comportamentos principais
- Configuração por ambiente e build validado

---

## Pré-requisitos

- Conhecimento básico de HTML e CSS
- Conhecimento de JavaScript e noções de TypeScript
- Familiaridade básica com terminal e gerenciador de pacotes
- Node.js LTS instalado
- Editor de código, preferencialmente VS Code
- Navegador com ferramentas de desenvolvimento
- Ambiente Windows considerado nas instruções de execução

---

## Estrutura dos Tópicos

### Tópico 1: Fundamentos e fluxo de dados

**Explicação:** Reestabelece o modelo mental do React a partir da estrutura do projeto, da composição de componentes e do fluxo explícito de dados. As aulas formam a base necessária para compreender estado, formulários e arquitetura nas etapas seguintes.

**Importância:** Essencial

**Aulas:**

1. **1.1 Estrutura e execução de uma aplicação React** — Reconhecer a estrutura de uma aplicação React e executá-la localmente.
2. **1.2 Componentes, JSX e composição** — Decompor uma interface em componentes com responsabilidades claras.
3. **1.3 Props, eventos e comunicação entre componentes** — Construir componentes que recebam dados e comuniquem ações ao componente responsável.
4. **1.4 Renderização condicional, coleções e chaves** — Representar variações da interface e coleções mantendo identidade consistente entre renderizações.

### Tópico 2: Estado, Hooks e formulários

**Explicação:** Introduz a memória da interface e organiza as interações do usuário, partindo do estado local até formulários controlados. A sequência enfatiza o estado mínimo, as regras dos Hooks e a tipagem aplicada durante todo o módulo.

**Importância:** Essencial

**Aulas:**

1. **2.1 Estado local e ciclo de renderização** — Controlar interações locais utilizando estado e atualizações coerentes.
2. **2.2 Modelagem e posicionamento do estado** — Modelar o estado sem duplicações e posicioná-lo no componente responsável.
3. **2.3 Regras dos Hooks e referências** — Selecionar e utilizar Hooks básicos respeitando seu ciclo de execução.
4. **2.4 Formulários controlados e validação** — Construir um formulário tipado, interativo e validável.

### Tópico 3: APIs e efeitos

**Explicação:** Conecta a aplicação a sistemas externos e diferencia cálculo de interface de sincronização externa. As aulas avançam do consumo básico de dados para efeitos, limpeza, cancelamento, concorrência e tratamento explícito dos estados da requisição.

**Importância:** Essencial

**Aulas:**

1. **3.1 Fluxo assíncrono e consumo de API** — Consumir uma API e representar seus dados em componentes.
2. **3.2 Efeitos e sincronização externa** — Decidir quando utilizar efeitos para sincronizar a aplicação com recursos externos.
3. **3.3 Dependências, limpeza e efeitos desnecessários** — Implementar o ciclo de um efeito e reconhecer lógica que deve permanecer fora dele.
4. **3.4 Carregamento, falhas, cancelamento e concorrência** — Construir um fluxo de API resistente a falhas, respostas obsoletas e mudanças rápidas de contexto.

### Tópico 4: Navegação e composição da aplicação

**Explicação:** Transforma componentes isolados em uma aplicação composta por páginas e layouts. A hierarquia visual passa a considerar navegação, limites de responsabilidade e crescimento da interface.

**Importância:** Alta

**Aulas:**

1. **4.1 Rotas, páginas e layouts** — Organizar a navegação de uma aplicação com múltiplas telas.
2. **4.2 Hierarquia e responsabilidade dos componentes** — Analisar uma interface e definir uma hierarquia sustentável de componentes.

### Tópico 5: Design de componentes, estado e responsabilidades

**Explicação:** Organiza a aplicação sem impor ao React uma arquitetura de camadas rígida. A sequência separa responsabilidades de interface, coordenação, domínio e infraestrutura, evoluindo para reutilização de lógica e compartilhamento controlado de estado.

**Importância:** Essencial

**Aulas:**

1. **5.1 Separação entre interface, estado, domínio e API** — Organizar uma funcionalidade distinguindo apresentação, coordenação, regras de negócio e acesso a dados.
2. **5.2 Hooks personalizados e reutilização de lógica** — Extrair comportamento reutilizável preservando componentes focados na interface.
3. **5.3 Reducers e transições complexas de estado** — Modelar transições relacionadas de maneira explícita e previsível.
4. **5.4 Context API e compartilhamento de estado** — Decidir quando compartilhar estado por contexto e delimitar seu alcance.

### Tópico 6: Qualidade e entrega profissional

**Explicação:** Fecha o núcleo com evidências de funcionamento e preparação da aplicação para distribuição. As aulas combinam testes, depuração, configuração e build para validar o resultado acumulado nos cinco dias.

**Importância:** Essencial

**Aulas:**

1. **6.1 Testes, depuração e diagnóstico de renderizações** — Validar comportamentos e localizar falhas funcionais ou renderizações inesperadas.
2. **6.2 Configuração, build e entrega da aplicação** — Produzir e verificar uma aplicação React pronta para publicação.

### Tópico 7: Formulários profissionais

**Explicação:** Amplia o módulo de formulários para cenários com mais campos, regras e mensagens. As aulas comparam o controle manual com ferramentas especializadas e centralizam a validação em contratos tipados.

**Importância:** Alta

**Aulas:**

1. **7.1 Formulários com React Hook Form** — Estruturar formulários maiores reduzindo a coordenação manual de campos e erros.
2. **7.2 Schemas, validação e contratos tipados** — Centralizar regras e integrar validação, mensagens e tipos.

### Tópico 8: Estado remoto e cache

**Explicação:** Separa dados mantidos pelo servidor do estado de interface e introduz um fluxo especializado para consultas e mutações. O módulo prepara decisões sobre cache, atualização e sincronização após alterações remotas.

**Importância:** Alta

**Aulas:**

1. **8.1 Consultas e cache com TanStack Query** — Organizar carregamento, cache e atualização de dados remotos.
2. **8.2 Mutações, invalidação e sincronização** — Manter a interface coerente após inclusões, alterações e exclusões.

### Tópico 9: Estado global

**Explicação:** Estabelece critérios antes de introduzir bibliotecas globais e compara alternativas conforme complexidade e governança. Context, Redux Toolkit e Zustand são tratados como escolhas situacionais, não como requisitos universais.

**Importância:** Alta

**Aulas:**

1. **9.1 Critérios para estado global** — Diferenciar estado local, compartilhado, remoto e verdadeiramente global.
2. **9.2 Estado global com Redux Toolkit** — Avaliar e aplicar um fluxo estruturado para estados globais complexos.
3. **9.3 Estado global com Zustand** — Avaliar uma alternativa menor para compartilhamento de estado.

### Tópico 10: Qualidade avançada

**Explicação:** Aprofunda a confiança, a eficiência e a inclusão da aplicação. As aulas conectam testes de integração, análise de desempenho e acessibilidade como atributos verificáveis do produto.

**Importância:** Alta

**Aulas:**

1. **10.1 Testes de integração e simulação de APIs** — Validar fluxos completos entre componentes e fronteiras externas.
2. **10.2 Desempenho e análise de renderizações** — Medir gargalos e justificar otimizações antes de aplicá-las.
3. **10.3 Acessibilidade em interfaces React** — Verificar semântica, navegação e interação inclusivas.

### Tópico 11: Ecossistema e arquitetura avançada

**Explicação:** Posiciona React dentro de arquiteturas de renderização e aplicações de maior escala. O módulo final compara estratégias e fornece critérios para escolher frameworks e organizar a evolução do projeto.

**Importância:** Média

**Aulas:**

1. **11.1 Estratégias de renderização** — Comparar renderização no cliente, no servidor e geração estática conforme as necessidades da aplicação.
2. **11.2 Frameworks React** — Identificar quando um projeto se beneficia de um framework React completo.
3. **11.3 Evolução arquitetural de aplicações maiores** — Planejar limites, dependências e organização por funcionalidades à medida que a aplicação cresce.

---

## Caminho de Aprendizado

| Fase | Tópicos | Quantidade de aulas | Duração estimada |
|------|---------|---------------------|------------------|
| Dia 1 | Fundamentos e fluxo de dados | 4 | 3–4 horas |
| Dia 2 | Estado, Hooks e formulários | 4 | 3–4 horas |
| Dia 3 | APIs e efeitos | 4 | 3–4 horas |
| Dia 4 | Navegação e design de responsabilidades | 4 | 3–4 horas |
| Dia 5 | Estado compartilhado, qualidade e entrega | 4 | 3–4 horas |
| Continuação 1 | Formulários profissionais e estado remoto | 4 | 3–4 horas |
| Continuação 2 | Estado global | 3 | 2–3 horas |
| Continuação 3 | Qualidade avançada | 3 | 2–3 horas |
| Continuação 4 | Ecossistema e arquitetura avançada | 3 | 2–3 horas |
| **Total** | **11 tópicos** | **33 aulas** | **24–32 horas** |

---

## Preferências do Estudante

- Revisão progressiva do básico ao avançado
- Foco no trabalho profissional e em situações práticas do dia a dia
- Núcleo intensivo limitado a cinco dias
- Aulas pequenas, com duração aproximada de 30 a 60 minutos
- Uma aplicação prática evolutiva como fio condutor
- TypeScript aplicado desde o início
- Atenção especial a Hooks, formulários, APIs e organização de responsabilidades
- Instruções de ambiente compatíveis com Windows

---

## Observações e Limites de Escopo

- A profundidade escolhida é **Aprofundado**. O professor deve usar a estrutura completa de aula, incluindo casos-limite, erros frequentes, boas práticas, alternativas e justificativas de decisão.
- O núcleo prioriza os recursos nativos do React antes de bibliotecas externas.
- TypeScript é transversal e deve aparecer em exemplos, contratos, propriedades, estado, formulários e respostas de API.
- O React não será apresentado como uma implementação obrigatória de MVC. A organização será orientada por responsabilidades e fluxo de dados.
- O núcleo não inclui implementação aprofundada de Redux Toolkit, Zustand, TanStack Query, React Hook Form ou frameworks; esses assuntos pertencem à continuação.
- React Native, criação de design systems completos, testes end-to-end, CI/CD e configuração detalhada de uma plataforma de hospedagem não fazem parte deste plano.
- A aplicação prática serve como evidência de aprendizagem e não deve se transformar em um projeto de produção extenso.
- O documento STUDY_PLAN.md é a fonte imutável do currículo após sua criação.
