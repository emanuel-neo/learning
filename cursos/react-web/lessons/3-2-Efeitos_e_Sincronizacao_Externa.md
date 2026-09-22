---
module_number: 3
lesson_in_module: 2
lesson_number: 3-2
lesson_name: Efeitos e sincronização externa
captured_date: 2026-09-22
course: react-web
---

# Aula 3.2 — Efeitos e sincronização externa

**Duração estimada:** 45–60 minutos.  
**Objetivo:** identificar quando usar \`useEffect\` para sincronizar componentes React com recursos externos, distinguindo sincronização, renderização e eventos.

## 1. Introdução

Na aula 3.1, consultamos o catálogo LMS ao clicar em um botão. Agora a página de detalhes recebe \`courseId = 10\` e precisa consultar automaticamente os dados do curso selecionado. A consulta não deve ser iniciada no corpo do componente, pois uma renderização pode acontecer várias vezes. Precisamos de um mecanismo para sincronizar o componente com o recurso externo após a atualização da interface.

Este é o papel do \`useEffect\`. Nesta aula, distinguimos renderização, interação e sincronização externa, identificamos efeitos legítimos e entendemos como \`courseId\` determina o recurso consultado.

**Resumo:** um efeito sincroniza o componente com algo fora do React; não é um lugar genérico para executar código depois da renderização.

## 2. Teoria

### 2.1. Nível básico — Renderizar não é sincronizar

\`\`\`tsx
type CourseTitleProps = { title: string };

function CourseTitle({ title }: CourseTitleProps) {
  return <h1>{title}</h1>;
}
\`\`\`

O React calcula o JSX a partir de props. Não há sistema externo a sincronizar.

\`\`\`tsx
function CourseDetails({ courseId }: { courseId: number }) {
  fetch(\`/api/courses/\${courseId}\`);
  return <h1>Detalhes do curso</h1>;
}
\`\`\`

Esse segundo componente inicia uma requisição durante a renderização; cada nova renderização pode iniciar outra requisição. O problema não é a assincronia, mas produzir interação externa enquanto o React calcula a interface.

\`\`\`tsx
import { useEffect } from "react";

useEffect(() => {
  // Sincronização com um sistema externo.
}, []);
\`\`\`

O primeiro argumento descreve a sincronização; o segundo é a lista de dependências. As dependências representam valores que determinam qual sincronização está sendo realizada; suas regras e a limpeza serão aprofundadas na aula 3.3.

**Resumo:** renderização calcula a interface; efeito sincroniza com um sistema externo após a atualização da interface.

### 2.2. Nível típico — Consultar o curso selecionado

\`\`\`ts
type Course = {
  id: number;
  title: string;
  durationHours: number;
};

async function getCourse(courseId: number): Promise<Course> {
  const response = await fetch(\`/api/courses/\${courseId}\`);
  if (!response.ok) throw new Error(\`HTTP \${response.status}\`);
  return (await response.json()) as Course;
}
\`\`\`

\`\`\`tsx
import { useEffect, useState } from "react";

type Course = {
  id: number;
  title: string;
  durationHours: number;
};

type CourseDetailsProps = { courseId: number };

function CourseDetails({ courseId }: CourseDetailsProps) {
  const [course, setCourse] = useState<Course | null>(null);

  useEffect(() => {
    async function loadCourse() {
      const result = await getCourse(courseId);
      setCourse(result);
    }

    void loadCourse();
  }, [courseId]);

  return (
    <section>
      <h1>{course?.title ?? "Consultando curso..."}</h1>
    </section>
  );
}
\`\`\`

Fluxo: o componente recebe \`courseId\`, o React renderiza com o estado disponível, o efeito consulta a API após a atualização da interface, a Promise é resolvida, \`setCourse\` atualiza o estado e o React renderiza novamente. A interface precisa representar a ausência temporária de dados. O exemplo é mínimo e não trata rejeições nem respostas obsoletas.

\`[courseId]\` significa que o efeito depende do identificador do recurso externo. Quando ele muda de 10 para 20, a sincronização deve acompanhar o novo curso. Omitir \`courseId\` usando \`[]\` não acompanha corretamente mudanças de seleção.

**Resumo:** o efeito consulta o recurso externo e \`courseId\` identifica o recurso a sincronizar.

### 2.3. Outro caso típico — Título da aba

\`\`\`tsx
import { useEffect } from "react";

type LessonPageProps = { lessonTitle: string };

function LessonPage({ lessonTitle }: LessonPageProps) {
  useEffect(() => {
    document.title = \`\${lessonTitle} | LMS\`;
  }, [lessonTitle]);

  return <h1>{lessonTitle}</h1>;
}
\`\`\`

\`document.title\` pertence ao navegador e está fora da árvore de componentes React. Atualizá-lo conforme \`lessonTitle\` é sincronização externa. Já calcular \`const heading = \`\${lessonTitle} | LMS\`\` para usar no JSX é renderização normal e não exige efeito.

**Resumo:** alterar um recurso externo pode justificar um efeito; calcular um valor para JSX não.

### 2.4. Um passo mais difícil — Nem toda operação assíncrona pertence a um efeito

Evite transformar uma confirmação de matrícula em estado intermediário observado por efeito:

\`\`\`tsx
const [shouldEnroll, setShouldEnroll] = useState(false);

useEffect(() => {
  if (shouldEnroll) {
    // Enviar matrícula...
  }
}, [shouldEnroll]);
\`\`\`

Se o envio decorre de um clique específico, use o manipulador do evento:

\`\`\`tsx
async function handleEnroll() {
  await enrollStudent();
}

return (
  <button type="button" onClick={handleEnroll}>
    Confirmar matrícula
  </button>
);
\`\`\`

Consultar detalhes do curso decorre do recurso atualmente exibido e pode pertencer ao efeito. Enviar matrícula decorre de uma interação e pertence ao evento. Somar as horas de cursos já carregados é cálculo durante a renderização.

**Resumo:** efeito para sincronização decorrente do recurso exibido; evento para ação específica do usuário.

### 2.5. Ponto mais difícil — “Mudou o estado” não basta para justificar um efeito

\`\`\`tsx
const totalHours = courses.reduce(
  (total, course) => total + course.durationHours,
  0
);
\`\`\`

O total deriva de dados existentes; não há sistema externo a sincronizar. Criar estado redundante para \`totalHours\` e atualizá-lo por efeito adiciona uma etapa e pode produzir renderização temporariamente desatualizada.

**Analogia:** se você já tem os preços dos itens, basta somá-los; não precisa telefonar para alguém a cada mudança. O telefonema só faria sentido para consultar ou atualizar algo fora da lista.

**Resumo:** identifique o sistema externo antes de decidir usar um efeito.

## 3. Casos especiais

### 3.1. Respostas fora de ordem

O usuário seleciona o curso 10 e inicia a requisição A; seleciona o curso 20 e inicia B. B termina primeiro e exibe o curso 20; A termina depois e tenta sobrescrever a interface com o curso 10. O exemplo mínimo não resolve isso. A aula 3.3 tratará limpeza; a 3.4 aprofundará cancelamento e concorrência. Usar \`useEffect\` não torna automaticamente a consulta segura contra resultados obsoletos.

### 3.2. Execução adicional no desenvolvimento

Com \`StrictMode\`, o React pode executar um ciclo adicional de configuração e limpeza de efeitos no desenvolvimento para revelar problemas. Não presuma que um efeito sempre executa exatamente uma vez. Operações não repetíveis, como cobrança ou criação de matrícula, não devem ser iniciadas automaticamente apenas porque um componente apareceu.

### 3.3. O callback do efeito não deve ser async

\`\`\`tsx
// Evite: uma função async retorna Promise.
useEffect(async () => {
  const response = await fetch("/api/courses");
}, []);
\`\`\`

O callback do \`useEffect\` deve retornar nada ou uma função de limpeza. Declare a função assíncrona dentro dele:

\`\`\`tsx
useEffect(() => {
  async function loadCourses() {
    const response = await fetch("/api/courses");
    // ...
  }

  void loadCourses();
}, []);
\`\`\`

O exemplo demonstra a estrutura, mas ainda precisa tratar rejeições.

**Resumo:** considere ciclo de vida, repetição e o contrato do callback do efeito.

## 4. Erros comuns

| Erro | Consequência e alternativa |
|---|---|
| Fazer fetch durante a renderização | Pode iniciar requisições a cada renderização; sincronize por efeito quando a consulta depender do recurso exibido. |
| Usar efeito para calcular valores derivados | Cria estado redundante; calcule durante a renderização. |
| Usar efeito para responder a um clique | Introduz estado intermediário; use o manipulador do evento. |
| Omitir courseId das dependências | A consulta pode não acompanhar o curso atual; declare os valores reativos usados. |
| Passar função async diretamente ao efeito | Retorna Promise em vez de função de limpeza; declare função async interna. |
| Supor que o efeito executa uma única vez | Ignora remontagens e verificações de desenvolvimento; projete sincronização para tolerar novas execuções. |

**Resumo:** não atribua ao efeito responsabilidades da renderização ou dos eventos.

## 5. Boas práticas

Identifique a causa da operação: clique específico indica evento; necessidade de acompanhar um recurso externo indica possível efeito. Mantenha a renderização pura. Declare dependências reativas usadas pela sincronização, sem removê-las apenas para evitar execuções não compreendidas. Não use efeitos para manter valores derivados em estado redundante. Considere mudanças de recurso e desmontagem durante operações pendentes; a limpeza será abordada na próxima aula.

**Resumo:** um efeito bem escolhido tem finalidade externa identificável e acompanha os valores que definem essa sincronização.

## 6. Resumo da aula

Na aula 3.1, aprendemos como consultar uma API; nesta, quando a consulta pertence a um efeito. \`useEffect\` sincroniza componentes com sistemas externos após a atualização da interface. Consultar o curso selecionado e atualizar o título da aba são exemplos; enviar matrícula por clique pertence ao evento; somar horas disponíveis pertence à renderização.

### Termos-chave

| Termo | Definição e uso |
|---|---|
| useEffect | Hook que declara sincronização com um sistema externo, como API ou título da aba. |
| Renderização | Cálculo da interface a partir de props e estado, inclusive valores derivados para JSX. |
| Sistema externo | Recurso fora do fluxo de renderização React, como API ou navegador. |
| Sincronização | Processo de manter componente e recurso externo coerentes conforme o recurso relevante muda. |
| Dependência | Valor reativo usado pelo efeito para determinar a sincronização; courseId identifica o curso. |
| Manipulador de evento | Função executada por interação; local adequado para enviar matrícula após confirmação. |
| StrictMode | Recurso de desenvolvimento que ajuda a identificar problemas, inclusive em configuração e limpeza de efeitos. |

## 7. Esclarecimentos adicionais apresentados após a aula

### 7.1. É possível consultar novamente o mesmo courseId?

Sim. Uma nova renderização com \`courseId\` inalterado não reexecuta o efeito apenas porque houve renderização. Se o usuário clica em “Atualizar curso”, pode chamar diretamente a função de consulta no manipulador do evento:

\`\`\`tsx
import { useEffect, useState } from "react";

type Course = {
  id: number;
  title: string;
  durationHours: number;
};

type Props = { courseId: number };

function CourseDetails({ courseId }: Props) {
  const [course, setCourse] = useState<Course | null>(null);

  async function loadCourse() {
    const result = await getCourse(courseId);
    setCourse(result);
  }

  useEffect(() => {
    void loadCourse();
  }, [courseId]);

  return (
    <section>
      <h1>{course?.title ?? "Consultando curso..."}</h1>
      <button type="button" onClick={() => void loadCourse()}>
        Atualizar curso
      </button>
    </section>
  );
}
\`\`\`

Este exemplo é didático: ainda precisa de tratamento de erros, prevenção de respostas antigas e atenção ao linter de dependências dos Hooks, que pode exigir considerar \`loadCourse\` nas dependências. A aula 3.3 abordará a estrutura correta.

Se a intenção for reexecutar o próprio efeito, uma dependência adicional pode representar a solicitação de atualização:

\`\`\`tsx
const [refreshVersion, setRefreshVersion] = useState(0);

useEffect(() => {
  async function loadCourse() {
    const result = await getCourse(courseId);
    setCourse(result);
  }

  void loadCourse();
}, [courseId, refreshVersion]);

function handleRefresh() {
  setRefreshVersion((version) => version + 1);
}
\`\`\`

Assim, o mesmo curso pode ser consultado novamente quando \`refreshVersion\` mudar, mas essa alternativa altera estado. Não existe uma chamada imperativa genérica \`executeEffect()\`. Para uma ação direta de clique, chamar a função no evento costuma ser mais simples.

### 7.2. useEffect existe porque React não possui SSR?

Não. React oferece suporte a SSR (*Server-Side Rendering*), que pode produzir HTML no servidor. Renderização calcula a interface; SSR define onde e como produzir HTML inicial; \`useEffect\` sincroniza o componente com sistemas externos após a atualização da interface no cliente.

Em uma aplicação renderizada no cliente, a página pode renderizar inicialmente sem os dados, o efeito iniciar a consulta e o estado ser atualizado quando a resposta chegar. Com SSR, o servidor pode obter dados antes de produzir o HTML inicial e entregar uma página já com os detalhes do curso. \`useEffect\` não executa durante a renderização no servidor; se a consulta depender exclusivamente dele, o HTML inicial do servidor não terá os dados dessa consulta.

SSR e efeitos podem coexistir: SSR responde “onde e como gerar o HTML inicial?”; \`useEffect\` responde “qual recurso externo este componente precisa sincronizar enquanto está ativo no navegador?”. Estratégias de renderização e frameworks serão estudados posteriormente no curso.

## Continuidade

A aula foi marcada como concluída a pedido do estudante. Modelo mental, recall ativo, exercício, respostas e notas de revisão não foram apresentados e, por isso, não foram inventados neste snapshot.
