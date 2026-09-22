---
module_number: 3
lesson_in_module: 1
lesson_number: 3-1
lesson_name: Fluxo assíncrono e consumo de APIs
captured_date: 2026-09-21
course: react-web
---

# Aula 3.1 — Fluxo assíncrono e consumo de APIs

**Duração estimada:** 45–60 minutos.  
**Objetivo:** entender como uma aplicação React obtém dados de uma API, por que essa operação é assíncrona e como transformar a resposta em dados utilizáveis pela interface.

## 1. Introdução

O tópico 3, **APIs e Efeitos**, segue a sequência: 3.1 Fluxo assíncrono e consumo de APIs; 3.2 Efeitos e sincronização externa; 3.3 Dependências, limpeza e efeitos desnecessários; 3.4 Carregamento, falha, cancelamento e concorrência. Nesta primeira aula, estudamos a requisição e seu resultado; não automatizamos a consulta na montagem do componente.

Na aula 2.4, o formulário de matrícula do LMS recebia dados digitados pelo usuário. Agora o catálogo de cursos precisa obter dados de outro sistema, por uma conexão de rede. A resposta pode chegar rapidamente, demorar ou falhar; o navegador não deve congelar a interface enquanto espera.

Ao final, o estudante deve explicar operações assíncronas, usar fetch e async/await, interpretar respostas HTTP e JSON, tipar o contrato esperado e distinguir erros de rede, HTTP e formato.

**Resumo:** dados remotos, diferentemente dos dados locais do formulário, não ficam disponíveis imediatamente.

## 2. Teoria

### 2.1. Intuição básica: por que a requisição é assíncrona?

No navegador, a aplicação aguarda o servidor sem bloquear toda a interface.

\`\`\`ts
const courses = fetch("/api/courses");
console.log(courses);
\`\`\`

O valor de \`courses\` não é uma lista de cursos: é uma \`Promise<Response>\`. Uma Promise representa o resultado futuro de uma operação, que pode estar pendente e depois ser resolvida ou rejeitada. O JavaScript inicia a requisição, o navegador pode continuar atendendo outras interações, e o código que aguarda o resultado prossegue quando a Promise é concluída.

**Resumo:** a requisição começa agora, mas seu resultado chega depois.

### 2.2. Consumindo uma API com fetch

O endpoint fictício \`GET /api/courses\` do LMS retorna:

\`\`\`json
[
  { "id": 1, "title": "React Web", "durationHours": 24 },
  { "id": 2, "title": "Go Backend", "durationHours": 32 }
]
\`\`\`

\`\`\`ts
fetch("/api/courses")
  .then((response) => response.json())
  .then((courses) => {
    console.log(courses);
  })
  .catch((error) => {
    console.error("Falha na requisição:", error);
  });
\`\`\`

\`fetch\` retorna \`Promise<Response>\`. O primeiro \`.then\` recebe o objeto \`Response\`; \`response.json()\` lê o corpo e retorna outra Promise; o segundo \`.then\` recebe o conteúdo interpretado; \`.catch\` trata rejeições da cadeia. O objeto \`Response\` contém status, ok e headers, mas não é a lista de cursos.

**Resumo:** receber a resposta HTTP e interpretar seu corpo são etapas diferentes.

### 2.3. async/await: a mesma sequência de maneira linear

\`\`\`ts
async function loadCourses() {
  try {
    const response = await fetch("/api/courses");
    const courses = await response.json();
    console.log(courses);
  } catch (error) {
    console.error("Falha na requisição:", error);
  }
}
\`\`\`

Uma função \`async\` sempre retorna uma Promise. \`await\` aguarda o resultado dentro da função assíncrona; não bloqueia a interface inteira. A sintaxe torna mais legível a sequência de operações dependentes, sem transformar a chamada em uma operação síncrona. A demonstração interativa simulou as etapas: iniciar a função, iniciar a requisição, permitir outras tarefas, receber a resposta e disponibilizar os dados, sem realizar uma chamada de rede real.

**Resumo:** o resultado da API continua assíncrono independentemente da sintaxe escolhida.

### 2.4. Criando uma função de consulta tipada

\`\`\`ts
type Course = {
  id: number;
  title: string;
  durationHours: number;
};

async function getCourses(): Promise<Course[]> {
  const response = await fetch("/api/courses");

  if (!response.ok) {
    throw new Error(
      \`Falha ao consultar cursos: HTTP \${response.status}\`
    );
  }

  const courses: Course[] = await response.json();
  return courses;
}
\`\`\`

\`Promise<Course[]>\` indica que a função entrega futuramente uma lista; \`const courses: Course[] = getCourses()\` está incorreto porque a chamada retorna uma Promise. Dentro de outra função assíncrona, podemos usar \`const courses: Course[] = await getCourses()\`.

\`fetch\` normalmente não rejeita a Promise apenas porque o servidor respondeu 404 ou 500. Ele entrega um \`Response\`; a aplicação precisa conferir \`response.ok\`, verdadeiro para status 200–299. Lançar um erro dentro de uma função assíncrona rejeita sua Promise e permite que o chamador trate a falha.

**Resumo:** o contrato tipado e a verificação explícita de status são responsabilidades diferentes.

### 2.5. Consumindo a função em uma ação do componente

A aula iniciou a consulta por um clique, não automaticamente na montagem:

\`\`\`tsx
import { useState } from "react";

type Course = {
  id: number;
  title: string;
  durationHours: number;
};

async function getCourses(): Promise<Course[]> {
  const response = await fetch("/api/courses");
  if (!response.ok) throw new Error(\`HTTP \${response.status}\`);
  return (await response.json()) as Course[];
}

export function CourseCatalog() {
  const [courses, setCourses] = useState<Course[]>([]);

  async function handleLoadCourses() {
    try {
      const result = await getCourses();
      setCourses(result);
    } catch (error) {
      console.error("Não foi possível consultar os cursos.", error);
    }
  }

  return (
    <section>
      <h2>Catálogo de cursos</h2>
      <button type="button" onClick={handleLoadCourses}>
        Consultar cursos
      </button>
      <ul>
        {courses.map((course) => (
          <li key={course.id}>
            {course.title} — {course.durationHours} horas
          </li>
        ))}
      </ul>
    </section>
  );
}
\`\`\`

O clique chama \`getCourses\`, que aguarda a resposta e o JSON. \`setCourses\` atualiza o estado e o React renderiza os cursos. \`getCourses\` conhece a comunicação HTTP; o componente conhece o momento da consulta e a apresentação. Uma lista vazia, neste exemplo, não diferencia “ainda não consultei” de “a consulta retornou zero cursos”; estados de requisição serão aprofundados na aula 3.4.

**Resumo:** uma ação pode iniciar a consulta e atualizar a interface quando os dados chegam.

### 2.6. Um passo mais difícil: TypeScript não valida o JSON recebido

\`\`\`ts
return (await response.json()) as Course[];
\`\`\`

A asserção \`as Course[]\` não verifica os dados em tempo de execução. A API pode retornar:

\`\`\`json
[
  { "id": "curso-1", "title": null, "durationHours": "vinte" }
]
\`\`\`

O código ainda pode compilar. Para conferir o formato, podemos receber os dados como \`unknown\` e validá-los:

\`\`\`ts
type Course = {
  id: number;
  title: string;
  durationHours: number;
};

function isCourse(value: unknown): value is Course {
  if (typeof value !== "object" || value === null) return false;

  const candidate = value as Record<string, unknown>;

  return (
    typeof candidate.id === "number" &&
    typeof candidate.title === "string" &&
    typeof candidate.durationHours === "number"
  );
}

async function getCourses(): Promise<Course[]> {
  const response = await fetch("/api/courses");
  if (!response.ok) throw new Error(\`HTTP \${response.status}\`);

  const data: unknown = await response.json();

  if (!Array.isArray(data) || !data.every(isCourse)) {
    throw new Error("A API retornou cursos em formato inesperado.");
  }

  return data;
}
\`\`\`

\`isCourse\` é uma *type guard*: verifica um valor durante a execução e permite restringir seu tipo. A necessidade de validação depende da confiabilidade do contrato e do impacto de dados inválidos.

### Ponto mais difícil — Resposta recebida não é necessariamente resultado válido

São três perguntas independentes: a comunicação funcionou? O status HTTP indica sucesso? O conteúdo tem o formato esperado? Receber uma encomenda não garante que o pedido foi atendido corretamente: a entrega pode ter ocorrido, mas o conteúdo pode ser diferente do solicitado.

**Resumo:** sucesso da conexão, sucesso HTTP e validade dos dados são verificações distintas.

## 3. Casos especiais

### 3.1. Resposta 204 sem corpo

\`\`\`ts
const response = await fetch("/api/courses/1", {
  method: "DELETE",
});

if (!response.ok) {
  throw new Error(\`HTTP \${response.status}\`);
}

// Não interpretar JSON de um corpo inexistente.
\`\`\`

Uma resposta 204 indica sucesso, mas não contém corpo. Chamar \`response.json()\` em uma resposta vazia causa falha de interpretação.

### 3.2. Resposta em texto ou HTML

Um servidor pode retornar HTML de erro ou texto em vez de JSON. \`response.json()\` pode rejeitar; isso é uma falha de formato, não um catálogo vazio.

### 3.3. Falha antes de receber resposta

Conexão, DNS ou restrições do navegador, como CORS, podem fazer \`fetch\` rejeitar sem disponibilizar um objeto \`Response\`. Nesse caso, não há necessariamente \`response.status\` para consultar. É diferente de receber uma resposta HTTP 500.

### 3.4. URL e ambiente de execução

\`fetch("/api/courses")\` resolve uma URL relativa a partir da origem da página. Se frontend e API estiverem em origens diferentes, pode ser necessário configurar um proxy ou usar a URL correta. \`localhost\` no navegador não aponta necessariamente para o mesmo ambiente de execução de um container Docker.

**Resumo:** a falha pode ocorrer antes da resposta, durante a leitura do corpo ou na validação dos dados.

## 4. Erros comuns

| Erro | Como evitar |
|---|---|
| Tratar o retorno de \`fetch\` como a lista pronta | Aguardar a resposta e a leitura do corpo. |
| Esquecer \`await\` em \`response.json()\` | Aguardar também a interpretação do corpo. |
| Supor que \`catch\` trata automaticamente HTTP 404 e 500 | Verificar \`response.ok\` ou \`response.status\`. |
| Supor que \`as Course[]\` valida JSON | Verificar dados externos em tempo de execução quando necessário. |
| Fazer a requisição diretamente no corpo do componente | Iniciá-la por uma ação; a sincronização automática será estudada na aula 3.2. |
| Retornar \`[]\` em qualquer erro | Preservar a diferença entre catálogo vazio e API indisponível. |

**Resumo:** não trate um resultado futuro como imediato nem qualquer resposta recebida como válida.

## 5. Boas práticas

Mantenha a consulta em uma função com contrato explícito, como \`getCourses(): Promise<Course[]>\`. Verifique respostas HTTP malsucedidas antes de interpretar o corpo. Não transforme falhas em listas vazias. Use TypeScript para documentar contratos e validação em tempo de execução quando o risco justificar. Separe o mecanismo da requisição do momento em que ela é iniciada.

**Resumo:** deixe claro o que a API deve devolver, como obter o resultado e como tratar violações do contrato.

## 6. Resumo da aula

Uma consulta HTTP não entrega seus dados imediatamente. \`fetch\` retorna uma Promise, \`await\` aguarda o resultado e \`response.json()\` interpreta o corpo. O React pode então armazenar os cursos no estado e renderizá-los. Falha de comunicação, status HTTP malsucedido e conteúdo incompatível são situações distintas e não devem ser confundidas com um catálogo vazio.

### Termos-chave

| Termo | Definição e uso |
|---|---|
| Operação assíncrona | Operação cujo resultado fica disponível depois; permite consultar a API sem bloquear a interface. |
| Promise | Representa a conclusão futura de uma operação; é retornada por \`fetch\` e funções \`async\`. |
| \`fetch\` | API do navegador para iniciar requisições HTTP; usada para consultar \`/api/courses\`. |
| \`async\` | Declara uma função que retorna Promise; usada em \`getCourses\`. |
| \`await\` | Aguarda uma Promise dentro de uma função assíncrona; usado para obter resposta e corpo. |
| Response | Objeto da resposta HTTP; permite consultar status, ok e corpo. |
| \`response.json()\` | Lê e interpreta o corpo como JSON de forma assíncrona; obtém os dados dos cursos. |
| \`response.ok\` | Indica status HTTP entre 200 e 299; usado para identificar respostas bem-sucedidas. |
| Type guard | Função que verifica um valor e restringe seu tipo; usada para conferir dados externos. |

## Continuidade

A aula foi marcada como concluída a pedido do estudante. Modelo mental, recall, exercício, respectivas respostas e notas de revisão não foram apresentados e, portanto, não foram adicionados a este snapshot.
