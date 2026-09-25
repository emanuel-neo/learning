---
module_number: 3
lesson_in_module: 3
lesson_number: 3-3
lesson_name: Dependências, limpeza e efeitos desnecessários
captured_date: 2026-09-24
course: react-web
---

# Aula 3.3 — Dependências, limpeza e efeitos desnecessários

**Objetivo:** compreender as dependências do \`useEffect\`, a função de limpeza e como identificar efeitos desnecessários.

## 1. Introdução — Quando a sincronização anterior deixa de valer

Na aula 3.2, usamos \`useEffect\` para consultar o curso selecionado no LMS e discutimos como atualizar o mesmo curso sem alterar seu ID. Agora, imagine que o aluno esteja visualizando o curso 10 e que a consulta esteja pendente. Ele seleciona o curso 20. Se a resposta do curso 10 chegar por último, poderá sobrescrever os dados do curso atual.

Quando o usuário sai da página, o componente também pode deixar de existir, e uma conexão, temporizador ou evento registrado por ele talvez não deva continuar ativo.

Precisamos entender como o React identifica a necessidade de refazer uma sincronização, como encerrar a anterior e como reconhecer cálculos e ações que não precisam de efeitos.

**Resumo:** além de iniciar um efeito, precisamos saber quando a sincronização anterior termina e quando o efeito nem deveria existir.

## 2. Teoria

### 2.1. Nível básico — O ciclo de vida de um efeito

\`\`\`tsx
useEffect(() => {
  console.log("Sincronizando o curso:", courseId);
}, [courseId]);
\`\`\`

O efeito declara uma relação entre o componente e o curso identificado por \`courseId\`. Quando a dependência muda, a sincronização anterior deixa de representar o recurso atual. O efeito pode retornar uma função de limpeza:

\`\`\`tsx
useEffect(() => {
  console.log("Iniciando sincronização:", courseId);

  return () => {
    console.log("Encerrando sincronização:", courseId);
  };
}, [courseId]);
\`\`\`

Fluxo conceitual: (1) configurar a sincronização do curso 10; (2) a dependência muda para 20; (3) executar a limpeza referente ao curso 10; (4) configurar a sincronização do curso 20. A limpeza também ocorre quando o componente é desmontado.

Três formas de dependências:

\`\`\`tsx
// Sem array: executa após cada renderização confirmada.
useEffect(() => {
  // ...
});

// Array vazio: não depende de valores reativos do componente.
useEffect(() => {
  // ...
}, []);

// Dependência específica: sincroniza conforme courseId.
useEffect(() => {
  // ...
}, [courseId]);
\`\`\`

Um efeito com array vazio ainda pode ser configurado após remontagem ou nas verificações de desenvolvimento do \`StrictMode\`. No caso com dependência, o React compara o valor atual com o anterior.

**Resumo:** um efeito é um processo de configuração e, quando necessário, limpeza; dependências definem quando a sincronização deve ser refeita.

### 2.2. Nível típico — Limpar uma inscrição em eventos

Imagine que o LMS tenha um serviço ilustrativo \`subscribeToProgress\`, que registra um ouvinte e devolve uma função de cancelamento:

\`\`\`ts
type ProgressEvent = {
  courseId: number;
  percentage: number;
};
\`\`\`

\`\`\`tsx
useEffect(() => {
  const unsubscribe = subscribeToProgress(
    courseId,
    (event: ProgressEvent) => {
      setProgress(event.percentage);
    }
  );

  return () => {
    unsubscribe();
  };
}, [courseId]);
\`\`\`

Ao exibir o curso 10, o componente se inscreve em suas atualizações; ao selecionar o curso 20, cancela a inscrição antiga e cria a nova; ao desmontar, cancela a inscrição restante. \`subscribeToProgress\` é uma API ilustrativa do LMS, não uma função nativa do React.

**Resumo:** quando um efeito registra um recurso persistente, a limpeza desfaz a configuração anterior.

### 2.3. Nível típico — Limpar um temporizador

\`\`\`tsx
useEffect(() => {
  const intervalId = window.setInterval(() => {
    void checkLessonCompletion(lessonId);
  }, 30_000);

  return () => {
    window.clearInterval(intervalId);
  };
}, [lessonId]);
\`\`\`

\`checkLessonCompletion\` representa uma operação externa da aplicação. Se \`lessonId\` mudar, o intervalo antigo é encerrado antes da nova configuração. Na desmontagem, o intervalo restante é encerrado. O exemplo não resolve requisições simultâneas ou respostas atrasadas, assunto da aula 3.4.

**Resumo:** limpar um efeito é desfazer o que ele configurou, como encerrar um intervalo.

### 2.4. Um passo mais difícil — Dependências não são uma lista de preferências

\`\`\`tsx
function CourseDetails({
  courseId,
  language,
}: {
  courseId: number;
  language: string;
}) {
  useEffect(() => {
    document.title = \`\${courseId} — \${language} | LMS\`;
  }, [courseId]);

  return <h1>Detalhes do curso</h1>;
}
\`\`\`

O efeito usa \`courseId\` e \`language\`, mas declara apenas o primeiro. Se o idioma mudar sem alterar o curso, o título da aba poderá ficar desatualizado. A declaração coerente é:

\`\`\`tsx
useEffect(() => {
  document.title = \`\${courseId} — \${language} | LMS\`;
}, [courseId, language]);
\`\`\`

O React compara dependências com \`Object.is\`. Um novo objeto ou função pode ser considerado diferente mesmo com conteúdo aparentemente igual:

\`\`\`tsx
function CourseDetails({ courseId }: { courseId: number }) {
  const options = { courseId };

  useEffect(() => {
    console.log("Sincronizando:", options.courseId);
  }, [options]);

  return <h1>Curso {courseId}</h1>;
}
\`\`\`

\`options\` é recriado a cada renderização. Se o efeito precisa apenas de \`courseId\`, simplifique:

\`\`\`tsx
useEffect(() => {
  console.log("Sincronizando:", courseId);
}, [courseId]);
\`\`\`

Não omita \`options\` apenas para silenciar o linter; simplifique a lógica. Funções criadas no corpo do componente também recebem nova referência a cada renderização. Em certos casos, é melhor mover a lógica para dentro do efeito.

**Resumo:** dependências descrevem os valores reativos usados pelo efeito, não uma preferência arbitrária de frequência de execução.

### 2.5. Um passo mais difícil — Ignorar o resultado de uma consulta antiga

\`\`\`tsx
useEffect(() => {
  let active = true;

  async function loadCourse() {
    try {
      const result = await getCourse(courseId);

      if (active) {
        setCourse(result);
      }
    } catch (error) {
      if (active) {
        console.error("Falha ao consultar curso:", error);
      }
    }
  }

  void loadCourse();

  return () => {
    active = false;
  };
}, [courseId]);
\`\`\`

Quando \`courseId\` muda, a limpeza da execução anterior marca seu \`active\` como falso. Se a requisição antiga terminar depois, seu resultado não atualizará o estado. Isso **ignora o resultado antigo, mas não cancela a requisição**. Cancelamento e concorrência serão aprofundados na aula 3.4.

### Ponto mais difícil — Cada execução possui sua própria sincronização

Cada execução cria sua própria variável local \`active\` e sua própria limpeza. A limpeza invalida a execução anterior, não a nova.

**Analogia:** cada pedido à cozinha recebe uma comanda. Se o cliente troca o pedido, a comanda antiga deixa de ser válida. Mesmo que o prato antigo fique pronto depois, não deve substituir o pedido atual.

**Resumo:** a limpeza encerra ou invalida a sincronização anterior; a nova execução começa com seus próprios valores e recursos.

## 3. Casos especiais

### 3.1. StrictMode e execução adicional em desenvolvimento

Com \`StrictMode\` habilitado na raiz, o React pode executar uma sequência adicional de configuração → limpeza → configuração no desenvolvimento para revelar problemas. Não esconda configurações duplicadas usando uma referência que bloqueia novas execuções:

\`\`\`tsx
// Evite usar apenas para esconder configuração duplicada.
const hasRun = useRef(false);

useEffect(() => {
  if (hasRun.current) return;

  hasRun.current = true;
  subscribeToProgress(courseId, handleProgress);
}, [courseId]);
\`\`\`

Isso pode impedir a sincronização correta quando \`courseId\` mudar e esconder a ausência de limpeza. Torne configuração e limpeza coerentes.

### 3.2. Limpeza não desfaz operações já iniciadas

A limpeza não volta no tempo para impedir uma requisição já enviada. Ela pode cancelar inscrição, encerrar temporizador, invalidar resultado ou solicitar cancelamento quando a operação suportar. \`active = false\` não cancela \`fetch\`.

### 3.3. Dependências corretas não tornam necessário um efeito

\`\`\`tsx
const [courses, setCourses] = useState<Course[]>([]);
const [totalHours, setTotalHours] = useState(0);

useEffect(() => {
  setTotalHours(
    courses.reduce(
      (total, course) => total + course.durationHours,
      0
    )
  );
}, [courses]);
\`\`\`

Mesmo com dependências coerentes, não há sistema externo a sincronizar. Calcule diretamente:

\`\`\`tsx
const totalHours = courses.reduce(
  (total, course) => total + course.durationHours,
  0
);
\`\`\`

Isso evita estado redundante e atualização posterior desnecessária.

**Resumo:** limpeza não é cancelamento automático; dependências corretas não justificam um efeito desnecessário.

## 4. Erros comuns

| Erro | Por que é problema e como evitar |
|---|---|
| Omitir valores usados | Pode trabalhar com valores antigos; declare dependências reativas. |
| Depender de objeto recriado a cada renderização | Pode reexecutar desnecessariamente; dependa dos valores relevantes quando possível. |
| Registrar eventos sem removê-los | Inscrições antigas continuam ativas; retorne função que cancela a inscrição. |
| Criar intervalos sem encerrá-los | Temporizadores podem continuar após mudança de contexto; use \`clearInterval\`. |
| Confundir \`active = false\` com cancelamento de rede | A operação pode continuar; diferencie invalidação de cancelamento. |
| Atualizar estado derivado em efeito | Duplica dados; calcule durante a renderização. |

**Resumo:** represente o recurso sincronizado, desfaça configurações anteriores e evite estados redundantes.

## 5. Boas práticas

Descreva a sincronização como processo completo: o que está sendo configurado e o que deve ser desfeito na mudança de recurso ou desmontagem? Trate avisos do linter de Hooks como sinais para revisar a lógica, não para omitir dependências. Separe limpeza de cancelamento. Calcule valores derivados durante a renderização e execute ações específicas do usuário nos eventos. Não presuma execução única garantida: mudanças de dependências, remontagens e verificações do \`StrictMode\` fazem parte do modelo.

**Resumo:** efeitos confiáveis têm dependências fiéis à lógica, configuração e limpeza correspondentes e motivo concreto para interagir com algo externo.

## 6. Resumo da aula

\`useEffect\` representa uma sincronização que pode precisar ser substituída ou encerrada. Quando uma dependência muda, o React limpa a sincronização anterior antes de configurar a nova. A limpeza também ocorre na desmontagem. Dependências refletem valores reativos usados; objetos e funções recriados podem provocar execuções adicionais. Uma resposta antiga pode ser ignorada sem cancelar a requisição. Um efeito com dependências corretas ainda pode ser desnecessário se apenas calcular dados disponíveis.

### Termos-chave

| Termo | Definição e uso |
|---|---|
| Dependência reativa | Prop, estado ou valor declarado no componente usado pelo efeito; determina quando refazer sincronização. |
| Função de limpeza (cleanup) | Função retornada pelo efeito para desfazer ou invalidar configuração anterior. |
| Desmontagem | Remoção de componente da árvore React; provoca limpeza dos efeitos ativos. |
| Object.is | Comparação usada pelo React para verificar mudança de dependência. |
| Referência de objeto | Identidade de objeto ou função; nova referência pode ser diferente mesmo com conteúdo equivalente. |
| Resultado obsoleto | Resposta de operação que já não corresponde ao recurso atualmente exibido. |
| Valor derivado | Valor calculável a partir de props ou estado; normalmente não exige estado próprio nem efeito. |

## Continuidade

A aula foi marcada como concluída a pedido do estudante. Modelo mental, recall ativo, exercício, respostas e notas de revisão não foram apresentados e não foram adicionados ao snapshot.
