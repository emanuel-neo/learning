---
module_number: 5
lesson_in_module: 1
lesson_number: 5-1
lesson_name: Separando interface, estado, domínio e API
captured_date: 2026-10-03
course: react-web
---

# Aula 5.1 — Separando interface, estado, domínio e API

## 1. Introdução

Na aula 4.2, dividimos o catálogo em página, filtros, lista e cartões. Isso resolveu **quem apresenta cada parte da tela**. Agora o aluno clica em “Matricular” e surgem outras decisões: o botão pode ser usado? Como mostrar a espera? Quem chama a API? O que acontece se o servidor recusar a matrícula?

O **Tópico 5** trata da organização dessas responsabilidades. Hoje vamos separar interface, coordenação do estado, regra de negócio e acesso à API. Nas próximas aulas, veremos formas de reutilizar lógica, organizar transições mais complexas e compartilhar estado.

Essa separação ajuda a mudar uma regra de matrícula sem procurar por ela no JSX inteiro e a trocar a forma de apresentar uma falha sem alterar a chamada HTTP.

*Resumo:* além de dividir a tela em componentes, precisamos identificar que tipo de decisão cada trecho de código toma.

## 2. Teoria

### Nível básico — Quatro perguntas para um mesmo clique

Imagine o clique em **Matricular** no cartão de um curso:

| Pergunta | Responsabilidade |
|---|---|
| O que o aluno vê e onde pode clicar? | **Interface** |
| A operação está aguardando, terminou ou falhou? | **Estado e coordenação do fluxo** |
| Pelas informações disponíveis, a matrícula é permitida? | **Regra de domínio** |
| Como enviar a solicitação ao servidor? | **Acesso à API** |

A interface apresenta o botão, o carregamento e a mensagem. A coordenação recebe o clique, inicia a operação e atualiza o estado da tela. A regra de domínio expressa o significado de “pode solicitar matrícula”. O acesso à API conhece endereço HTTP, método e resposta.

Essas são **responsabilidades**, não quatro pastas obrigatórias. Num exemplo pequeno, duas delas podem estar próximas no código. O importante é conseguir apontar onde cada decisão acontece.

*Resumo:* classifique a decisão pelo que ela faz, antes de escolher um arquivo para ela.

### Nível típico — Do cartão até a resposta

**Primeiro caso: uma regra que pode ser calculada.** Suponha que o LMS informe se as matrículas estão abertas e se o aluno já está matriculado. Podemos expressar a decisão sem depender de React ou de uma chamada HTTP:

```ts
type Course = {
  id: string;
  enrollmentOpen: boolean;
};

function canRequestEnrollment(
  course: Course,
  alreadyEnrolled: boolean
): boolean {
  return course.enrollmentOpen && !alreadyEnrolled;
}
```

Essa função responde a uma pergunta do domínio. Ela não precisa saber como o botão é desenhado. Como depende de valores já disponíveis, seu resultado pode ser calculado quando a interface renderiza; não precisamos criar outro estado só para guardar a mesma informação.

**Segundo caso: a comunicação com o servidor.** Uma função de acesso à API conhece os detalhes da requisição:

```ts
async function createEnrollment(courseId: string): Promise<void> {
  const response = await fetch("/api/enrollments", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ courseId }),
  });

  if (!response.ok) {
    throw new Error(`Falha HTTP: ${response.status}`);
  }
}
```

O exemplo apenas mostra a fronteira HTTP. Em uma aplicação real, o tratamento da resposta seguiria o contrato da API estudado na aula 3.1.

**Terceiro caso: coordenar o clique.** A página ou outra parte responsável pelo fluxo liga a ação da interface à operação e ao estado visível:

```tsx
async function handleEnroll(courseId: string) {
  setEnrollmentStatus("loading");

  try {
    await createEnrollment(courseId);
    setEnrollmentStatus("success");
  } catch {
    setEnrollmentStatus("error");
  }
}
```

O cartão pode receber `onEnroll={handleEnroll}` e apenas comunicar o clique, como vimos na aula anterior. A tela usa `enrollmentStatus` para apresentar espera, sucesso ou falha.

A chamada acontece em resposta à ação do aluno. Um manipulador de evento é o lugar natural para esse fluxo; não precisamos alterar um estado apenas para fazer um efeito perceber o clique e enviar a matrícula depois.

*Resumo:* a regra responde **se pode**, a API executa a comunicação, a coordenação acompanha o resultado e a interface o apresenta.

### Um passo mais difícil — Uma decisão pode combinar responsabilidades

Para definir se o botão fica habilitado, talvez seja preciso considerar tanto a regra de matrícula quanto o andamento da operação:

```ts
const canClickEnroll =
  enrollmentStatus !== "loading" &&
  canRequestEnrollment(course, alreadyEnrolled);
```

`canRequestEnrollment` expressa a regra conhecida sobre o curso e o aluno. `enrollmentStatus !== "loading"` evita que a interface inicie outra tentativa enquanto aguarda. A expressão junta os dois resultados **onde a tela precisa decidir se aceita o clique**.

Isso não transforma o estado `"loading"` em regra de domínio. Da mesma forma, uma resposta HTTP de sucesso não prova, por si só, que devemos escrever a regra inteira dentro da função que faz `fetch`.

Há uma distinção decisiva: o botão desabilitado ajuda a experiência do usuário, mas os dados da tela podem estar desatualizados. O servidor precisa validar a matrícula ao receber a solicitação. Se as vagas acabaram nesse intervalo, a API pode recusá-la; a coordenação deve tratar essa resposta e a interface deve explicá-la.

**Ponto mais difícil — Separar responsabilidades não significa impedir que elas se encontrem.** Elas se encontram no fluxo que coordena a ação, cada uma contribuindo com sua decisão. Pense em um pedido de compra: a tela recebe o pedido, uma regra verifica as condições conhecidas e o serviço confirma o resultado atual.

*Resumo:* combine as decisões no ponto de coordenação, preservando a origem e o propósito de cada uma.

## 3. Casos especiais

- **Regra conhecida apenas pelo servidor:** se a elegibilidade depende de vagas e restrições que a tela não possui, a interface pode solicitar a matrícula e apresentar a resposta. Não invente uma decisão local baseada em dados incompletos.
- **Falha de rede e recusa de negócio:** ambas impedem a conclusão, mas podem pedir mensagens e ações diferentes. Uma indisponibilidade pode permitir nova tentativa; “aluno já matriculado” pede que a tela reflita a situação atual.
- **Dados que mudam após o sucesso:** se a matrícula altera “Meus cursos” ou a disponibilidade de vagas, o fluxo precisa atualizar o que a interface mostra. Esse cuidado se conecta às aulas de consumo de API.
- **Regra pequena usada em um único lugar:** ela não precisa virar uma arquitetura extensa. Uma função clara, próxima da funcionalidade, pode ser suficiente.

*Resumo:* as fronteiras ajudam a interpretar o resultado real da operação, inclusive quando ele difere do que a tela previa.

## 4. Erros comuns

| Erro | Consequência | Ajuste |
|---|---|---|
| Fazer `fetch` diretamente no corpo do componente durante a renderização | Renderizar passa a provocar uma operação externa | Inicie a ação no evento apropriado |
| Duplicar `canClickEnroll` em um `useState` | O valor armazenado pode discordar de `course` e do estado da operação | Calcule-o a partir dos dados atuais |
| Confiar no botão desabilitado como validação final | Outra solicitação ainda pode chegar ao servidor | Valide a matrícula no servidor |
| Colocar mensagens e elementos JSX na função de acesso à API | A comunicação HTTP fica presa a uma apresentação específica | Devolva um resultado que o fluxo possa interpretar |
| Criar uma pasta para cada responsabilidade antes de existir uma necessidade | A navegação pelo código fica mais difícil | Defina limites claros e organize os arquivos conforme a funcionalidade cresce |

A renderização dos componentes deve continuar sendo um cálculo da interface; ações externas pertencem a eventos ou à sincronização apropriada.

*Resumo:* evite misturar uma decisão com os detalhes das outras e evite armazenar resultados que pode calcular.

## 5. Boas práticas

Ao revisar uma funcionalidade, acompanhe uma ação concreta do início ao fim: **clique → regra conhecida → solicitação → resultado → tela**. Em cada trecho, pergunte o que precisaria mudar se a apresentação, a regra ou a API mudasse. Se uma alteração simples obriga a editar decisões sem relação direta, há uma oportunidade de separá-las.

Mantenha explícitos os dados que atravessam cada limite: o cartão recebe um curso e uma função; a função de API recebe o ID; a coordenação recebe sucesso ou falha e atualiza o estado. Isso facilita entender o fluxo sem impor um modelo rígido de camadas ao React.

Na aula 5.2 veremos quando faz sentido extrair lógica reutilizável para um Hook. Por enquanto, o objetivo é reconhecer as responsabilidades, mesmo que o fluxo ainda esteja coordenado na página.

*Resumo:* organize o caminho de uma ação real e extraia estruturas quando elas tornarem esse caminho mais claro.

## 6. Resumo da aula

No fluxo de matrícula, a **interface** apresenta e recebe a ação; o **estado e a coordenação** acompanham a operação; o **domínio** expressa regras; e o **acesso à API** comunica-se com o servidor. Essas responsabilidades colaboram sem exigir uma estrutura fixa de pastas. A validação final da matrícula pertence ao servidor.

### Termos-chave

- **Interface:** parte que apresenta dados e recebe ações do usuário. Use-a para mostrar botão, carregamento e mensagens.
- **Coordenação:** sequência que liga uma ação à regra, à operação e à atualização da tela. Use-a para conduzir o clique de matrícula.
- **Regra de domínio:** decisão que expressa o significado de uma operação no LMS. Use-a para representar condições de matrícula conhecidas.
- **Acesso à API:** código que conhece os detalhes da comunicação HTTP. Use-o para enviar a solicitação e interpretar a resposta.
- **Estado derivado:** valor calculado a partir de dados e estados existentes. Use-o, por exemplo, para decidir se o botão pode receber um clique.

## 7. Exemplo completo em TypeScript — esclarecimento posterior

O cartão recebe o clique, a página coordena a operação, uma função expressa a regra conhecida pelo cliente e outra faz a requisição HTTP. O exemplo pressupõe que o projeto React já existe e que `POST /api/enrollments` é um endpoint do LMS.

**`src/domain/enrollment.ts` — dados e regra**

```ts
export type Course = {
  id: string;
  title: string;
  enrollmentOpen: boolean;
};

export function canRequestEnrollment(
  course: Course,
  alreadyEnrolled: boolean
): boolean {
  return course.enrollmentOpen && !alreadyEnrolled;
}
```

**`src/api/enrollment.ts` — comunicação HTTP**

```ts
export class EnrollmentApiError extends Error {
  constructor(public readonly status: number) {
    super(`Falha ao criar matrícula: HTTP ${status}`);
  }
}

export async function createEnrollment(courseId: string): Promise<void> {
  const response = await fetch("/api/enrollments", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ courseId }),
  });

  if (!response.ok) {
    throw new EnrollmentApiError(response.status);
  }
}
```

**`src/App.tsx` — interface e coordenação**

```tsx
import { useState } from "react";
import {
  canRequestEnrollment,
  type Course,
} from "./domain/enrollment";
import {
  createEnrollment,
  EnrollmentApiError,
} from "./api/enrollment";

type RequestState =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "success" }
  | { status: "error"; message: string };

type CourseCardProps = {
  course: Course;
  alreadyEnrolled: boolean;
  canEnroll: boolean;
  loading: boolean;
  onEnroll: (courseId: string) => void;
};

function CourseCard({
  course,
  alreadyEnrolled,
  canEnroll,
  loading,
  onEnroll,
}: CourseCardProps) {
  return (
    <article>
      <h2>{course.title}</h2>

      <button
        type="button"
        disabled={!canEnroll}
        onClick={() => onEnroll(course.id)}
      >
        {alreadyEnrolled
          ? "Matriculado"
          : loading
            ? "Matriculando..."
            : "Matricular"}
      </button>
    </article>
  );
}

const course: Course = {
  id: "react-web",
  title: "React Web com TypeScript",
  enrollmentOpen: true,
};

export default function App() {
  const [alreadyEnrolled, setAlreadyEnrolled] = useState(false);
  const [request, setRequest] = useState<RequestState>({
    status: "idle",
  });

  const loading = request.status === "loading";

  const canEnroll =
    !loading && canRequestEnrollment(course, alreadyEnrolled);

  async function handleEnroll(courseId: string) {
    if (!canEnroll) return;

    setRequest({ status: "loading" });

    try {
      await createEnrollment(courseId);

      setAlreadyEnrolled(true);
      setRequest({ status: "success" });
    } catch (error) {
      const message =
        error instanceof EnrollmentApiError && error.status === 409
          ? "A matrícula foi recusada. Atualize os dados do curso."
          : "Não foi possível concluir a matrícula. Tente novamente.";

      setRequest({ status: "error", message });
    }
  }

  return (
    <main>
      <h1>Catálogo de cursos</h1>

      <CourseCard
        course={course}
        alreadyEnrolled={alreadyEnrolled}
        canEnroll={canEnroll}
        loading={loading}
        onEnroll={handleEnroll}
      />

      {request.status === "success" && (
        <p role="status">Matrícula realizada com sucesso.</p>
      )}

      {request.status === "error" && (
        <p role="alert">{request.message}</p>
      )}
    </main>
  );
}
```

O caminho é: `CourseCard` chama `onEnroll(course.id)` → `App` verifica a regra e mostra carregamento → `createEnrollment` envia a requisição → `App` apresenta sucesso ou falha. `canEnroll` é calculado a partir dos estados existentes, sem uma cópia em `useState`.

O curso e `alreadyEnrolled` começam com valores de exemplo. Mesmo que o botão esteja habilitado, **o servidor deve conferir as condições atuais da matrícula**; a resposta dele determina se a operação foi concluída.

## Continuidade

A aula foi marcada como concluída a pedido do estudante. O exemplo completo em TypeScript foi apresentado e incluído. Modelo mental, recall ativo, exercício, respostas e notas de revisão não foram apresentados e não foram adicionados ao snapshot.
