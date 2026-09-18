---
module_number: 1
lesson_in_module: 3
lesson_number: 1-3
lesson_name: Props, Eventos e Comunicação entre Componentes
captured_date: 2026-09-18
course: react-web
---

# Aula 1.3 — Props, eventos e comunicação entre componentes

## 1. Introdução

Estamos no terceiro passo de **Fundamentos e fluxo de dados**:

1. estrutura e execução da aplicação;
2. componentes, JSX e composição;
3. **props, eventos e comunicação**;
4. renderização condicional, coleções e chaves.

Na aula anterior, transformamos a interface do LMS em uma árvore:

```text
App
└── CourseCatalog
    └── CourseCard
```

Mas nosso `CourseCard` ainda possuía dados fixos:

```tsx
function CourseCard() {
  return (
    <article>
      <h2>React Web</h2>
      <p>33 aulas</p>
    </article>
  )
}
```

Agora precisamos exibir vários cursos e permitir que o usuário selecione um deles.

Isso cria duas necessidades:

- O componente pai precisa enviar os dados do curso ao filho.
- O componente filho precisa comunicar que o usuário realizou uma ação.

No React, essa comunicação normalmente segue uma direção explícita:

```text
Pai ──dados por props──▶ Filho
Pai ◀──ação por callback── Filho
```

Ao final desta aula, você deverá conseguir criar contratos TypeScript para componentes, passar dados por propriedades e comunicar ações por funções callback.

**Recapitulando:** props levam informações ao componente; callbacks permitem que ele comunique ações ao responsável.

---

## 2. Teoria

### Nível básico — props são entradas do componente

Uma função comum pode receber parâmetros:

```ts
function formatCourseTitle(title: string) {
  return `Curso: ${title}`
}
```

Um componente também recebe informações, mas React reúne essas entradas em um único objeto chamado `props`.

```tsx
type CourseCardProps = {
  title: string
  lessonCount: number
}

function CourseCard(props: CourseCardProps) {
  return (
    <article>
      <h2>{props.title}</h2>
      <p>{props.lessonCount} aulas</p>
    </article>
  )
}
```

O componente pai fornece os valores:

```tsx
function CourseCatalog() {
  return (
    <CourseCard
      title="React Web com TypeScript"
      lessonCount={33}
    />
  )
}
```

O fluxo é:

```text
CourseCatalog
    │
    │ title e lessonCount
    ▼
CourseCard
```

Strings literais podem ser passadas com aspas. Números, objetos, arrays, funções e outras expressões JavaScript são passados entre chaves.

A documentação oficial define props como as informações passadas para uma tag JSX. Componentes personalizados podem receber qualquer valor JavaScript, incluindo objetos, arrays e funções. [React — passando props para um componente](https://react.dev/learn/passing-props-to-a-component)

### Desestruturação das props

Como `props` é um objeto, podemos desestruturá-lo:

```tsx
type CourseCardProps = {
  title: string
  lessonCount: number
}

function CourseCard({
  title,
  lessonCount,
}: CourseCardProps) {
  return (
    <article>
      <h2>{title}</h2>
      <p>{lessonCount} aulas</p>
    </article>
  )
}
```

Estas duas formas são equivalentes:

```tsx
function CourseCard(props: CourseCardProps) {
  return <h2>{props.title}</h2>
}
```

```tsx
function CourseCard({ title }: CourseCardProps) {
  return <h2>{title}</h2>
}
```

A desestruturação reduz repetição, mas o componente continua recebendo um único objeto de propriedades.

### Props são somente leitura

O componente filho não deve modificar as props recebidas:

```tsx
function CourseCard({ title }: CourseCardProps) {
  title = title.toUpperCase() // Evite modificar a entrada

  return <h2>{title}</h2>
}
```

Ele pode calcular um novo valor local:

```tsx
function CourseCard({ title }: CourseCardProps) {
  const formattedTitle = title.toUpperCase()

  return <h2>{formattedTitle}</h2>
}
```

A diferença é importante:

- `title` representa uma entrada fornecida pelo pai;
- `formattedTitle` representa um cálculo local da renderização.

As props funcionam como um retrato das entradas daquela renderização. Se elas precisarem mudar, o pai deverá renderizar o filho novamente com outros valores.

**Recapitulando:** props são entradas de somente leitura, fornecidas pelo componente pai e tipadas como um contrato.

### Nível típico — objetos reduzem parâmetros relacionados

Um curso possui diversas informações relacionadas. Poderíamos criar uma propriedade para cada campo:

```tsx
<CourseCard
  id="react-web"
  title="React Web com TypeScript"
  description="React aplicado ao desenvolvimento profissional"
  lessonCount={33}
/>
```

Porém, quando esses dados formam uma mesma entidade, pode ser mais coerente passá-los como objeto:

```tsx
type Course = {
  id: string
  title: string
  description: string
  lessonCount: number
}

type CourseCardProps = {
  course: Course
}

function CourseCard({ course }: CourseCardProps) {
  return (
    <article>
      <h2>{course.title}</h2>
      <p>{course.description}</p>
      <span>{course.lessonCount} aulas</span>
    </article>
  )
}
```

O pai permanece responsável por possuir ou obter os dados:

```tsx
function CourseCatalog() {
  const course: Course = {
    id: 'react-web',
    title: 'React Web com TypeScript',
    description: 'React aplicado ao desenvolvimento profissional',
    lessonCount: 33,
  }

  return <CourseCard course={course} />
}
```

O componente não precisa saber se o curso veio de uma API, de um arquivo ou de um valor temporário. Ele apenas conhece sua entrada.

### Propriedades opcionais e valores padrão

Uma propriedade pode ser opcional:

```tsx
type CourseCardProps = {
  course: Course
  badge?: string
}
```

Podemos definir um valor padrão durante a desestruturação:

```tsx
function CourseCard({
  course,
  badge = 'Disponível',
}: CourseCardProps) {
  return (
    <article>
      <span>{badge}</span>
      <h2>{course.title}</h2>
    </article>
  )
}
```

O padrão é usado quando a propriedade não é enviada ou possui `undefined`. Ele não substitui `null`.

### `children` também é uma prop

Quando colocamos JSX dentro de um componente:

```tsx
<Panel>
  <CourseCard course={course} />
</Panel>
```

O conteúdo interno chega ao `Panel` pela propriedade especial `children`:

```tsx
import type { ReactNode } from 'react'

type PanelProps = {
  children: ReactNode
}

function Panel({ children }: PanelProps) {
  return (
    <section className="panel">
      {children}
    </section>
  )
}
```

Isso permite criar componentes de composição que definem estrutura visual sem conhecer previamente seu conteúdo. A documentação descreve `children` como um espaço que o componente pai pode preencher com JSX. [React — passando JSX como `children`](https://react.dev/learn/passing-props-to-a-component#passing-jsx-as-children)

**Recapitulando:** props podem transportar valores simples, entidades completas, configurações opcionais e até conteúdo JSX.

### Nível típico — eventos representam ações do usuário

Um componente pode responder a interações usando manipuladores de evento:

```tsx
function EnrollmentButton() {
  function handleClick() {
    console.log('Matrícula solicitada')
  }

  return (
    <button type="button" onClick={handleClick}>
      Matricular-se
    </button>
  )
}
```

`onClick={handleClick}` passa a função para React executar quando ocorrer o clique. `onClick={handleClick()}` executa a função imediatamente durante a renderização e passa seu resultado. Essa forma está incorreta para um manipulador comum.

A documentação oficial reforça que uma função de evento deve ser passada, não chamada durante a renderização. [React — respondendo a eventos](https://react.dev/learn/responding-to-events)

Por convenção:

- a prop começa com `on`: `onClick`, `onSelectCourse`;
- a função que trata a ação começa com `handle`: `handleClick`, `handleSelectCourse`.

**Recapitulando:** um manipulador de evento é uma função entregue ao React para execução futura, após uma interação.

### Comunicação do filho para o pai

Considere o `CourseCard`. Ele sabe que seu botão foi clicado, mas não deveria decidir sozinho como toda a aplicação responderá.

A ação pode significar abrir detalhes, selecionar o curso, registrar uma métrica, verificar autenticação ou iniciar uma matrícula. Essa decisão pertence ao componente responsável por coordenar o fluxo.

Definimos um callback no contrato:

```tsx
type CourseCardProps = {
  course: Course
  onViewCourse: (courseId: string) => void
}
```

O filho informa a ação:

```tsx
function CourseCard({
  course,
  onViewCourse,
}: CourseCardProps) {
  function handleViewCourse() {
    onViewCourse(course.id)
  }

  return (
    <article>
      <h2>{course.title}</h2>
      <p>{course.lessonCount} aulas</p>

      <button type="button" onClick={handleViewCourse}>
        Ver curso
      </button>
    </article>
  )
}
```

O pai decide o comportamento:

```tsx
function CourseCatalog() {
  const course: Course = {
    id: 'react-web',
    title: 'React Web com TypeScript',
    description: 'React aplicado ao desenvolvimento profissional',
    lessonCount: 33,
  }

  function handleViewCourse(courseId: string) {
    console.log(`Abrir curso: ${courseId}`)
  }

  return (
    <CourseCard
      course={course}
      onViewCourse={handleViewCourse}
    />
  )
}
```

Embora seja comum dizer que “o evento sobe”, tecnicamente o filho não envia algo automaticamente pela árvore. O pai entrega uma função ao filho, e o filho chama essa função quando a ação acontece.

**Recapitulando:** o pai fornece o callback; o filho o chama para relatar uma intenção do usuário.

### Um passo além — comunicar intenção, não detalhe físico

No domínio do LMS, um nome semântico costuma ser mais expressivo:

```tsx
type CourseCardProps = {
  onViewCourse: (courseId: string) => void
}
```

Elementos nativos continuam utilizando eventos da plataforma:

```tsx
<button onClick={handleViewCourse}>
```

Componentes personalizados podem expor eventos do domínio:

```tsx
<CourseCard onViewCourse={handleViewCourse} />
```

A documentação oficial recomenda nomes associados a conceitos da aplicação para os callbacks de componentes personalizados. [React — nomeando propriedades de eventos](https://react.dev/learn/responding-to-events#naming-event-handler-props)

### Enviar um valor exige criar uma função

Isto está incorreto:

```tsx
<button onClick={onViewCourse(course.id)}>
  Ver curso
</button>
```

Precisamos entregar uma função que execute a chamada posteriormente:

```tsx
<button onClick={() => onViewCourse(course.id)}>
  Ver curso
</button>
```

Ou criar um manipulador nomeado:

```tsx
function handleViewCourse() {
  onViewCourse(course.id)
}
```

### Ponto mais difícil

**O componente filho não muda as props nem controla diretamente o pai.**

Em termos simples:

- o pai diz ao filho o que ele deve exibir;
- o filho avisa ao pai o que o usuário tentou fazer;
- o pai decide o resultado.

É como um formulário entregue a um atendente: o sistema fornece os dados que devem ser apresentados; o atendente informa que o cliente solicitou uma matrícula; e a autoridade responsável decide e executa a matrícula.

**Recapitulando:** comunicação clara separa apresentação da decisão: dados descem; intenções sobem por callbacks.

---

## 3. Casos-limite

### Prop booleana abreviada

Estas formas são equivalentes:

```tsx
<CourseCard course={course} featured={true} />
<CourseCard course={course} featured />
```

### Callback sem parâmetros

Quando o pai já conhece o contexto, o filho pode apenas comunicar a ação:

```tsx
type EnrollmentButtonProps = {
  onEnroll: () => void
}
```

Quando o componente é reutilizado para vários cursos, enviar o identificador costuma ser mais prático:

```tsx
type CourseCardProps = {
  onViewCourse: (courseId: string) => void
}
```

### Callback opcional

Um callback pode ser opcional:

```tsx
type CourseCardProps = {
  onViewCourse?: (courseId: string) => void
}
```

Nesse caso, a chamada precisa tratar a ausência:

```tsx
onViewCourse?.(course.id)
```

Entretanto, se a ação é essencial para o componente, torná-la obrigatória produz um contrato mais seguro.

### Passar o objeto inteiro ou somente o ID

Estas duas assinaturas são possíveis:

```tsx
onViewCourse: (course: Course) => void
onViewCourse: (courseId: string) => void
```

Passe o menor dado que represente corretamente o evento. Se o responsável precisa apenas identificar o curso, o ID reduz acoplamento.

### Evento do navegador versus evento do domínio

Um componente de baixo nível pode precisar do objeto do evento:

```tsx
function handleClick(
  event: React.MouseEvent<HTMLButtonElement>,
) {
  console.log(event.currentTarget)
}
```

Componentes de negócio normalmente devem comunicar algo como `onEnroll(courseId)`, evitando obrigar o pai a interpretar detalhes do navegador.

**Recapitulando:** escolha contratos conforme a necessidade real, mantendo obrigatoriedade, payload e nível de abstração explícitos.

---

## 4. Erros comuns

### Alterar props recebidas

Props são entradas. Calcule um novo valor local ou solicite ao responsável uma mudança por callback.

### Executar o callback durante a renderização

```tsx
onClick={onViewCourse(course.id)}
```

Use:

```tsx
onClick={() => onViewCourse(course.id)}
```

### Criar contratos genéricos demais

```tsx
type CourseCardProps = {
  data: object
  action: Function
}
```

Prefira:

```tsx
type CourseCardProps = {
  course: Course
  onViewCourse: (courseId: string) => void
}
```

### Passar props que o componente não utiliza

Quando um filho recebe o usuário inteiro apenas para mostrar seu nome, seu contrato pode estar maior do que o necessário.

### Espalhar props indiscriminadamente

```tsx
<CourseCard {...props} />
```

A sintaxe é válida, mas pode esconder quais informações atravessam o componente. Contratos explícitos são mais fáceis de revisar.

### Misturar responsabilidade visual com decisão do fluxo

Um botão genérico não deveria decidir sozinho como navegar, salvar ou matricular. Ele deve comunicar a intenção ao componente responsável.

### Usar `div` clicável no lugar de botão

```tsx
<div onClick={handleViewCourse}>
  Ver curso
</div>
```

Para uma ação, prefira:

```tsx
<button type="button" onClick={handleViewCourse}>
  Ver curso
</button>
```

O botão oferece semântica e comportamento de teclado nativos.

**Recapitulando:** os principais erros são contratos vagos, mutação de entradas e execução de ações no momento errado.

---

## 5. Boas práticas

- Defina tipos específicos para as props.
- Trate props como valores de somente leitura.
- Passe apenas as informações necessárias.
- Agrupe campos quando eles representam uma entidade coerente.
- Use `onAlgumaAcao` para props de callback.
- Use `handleAlgumaAcao` para funções que tratam essa ação.
- Prefira nomes do domínio, como `onEnroll` ou `onViewCourse`.
- Passe a função ao evento; não a execute durante a renderização.
- Mantenha no pai a decisão que afeta outras partes da aplicação.
- Faça o filho comunicar uma intenção clara e um payload mínimo.
- Use elementos HTML compatíveis com a interação.
- Use `children` para composição visual quando o componente não precisa conhecer o conteúdo interno.
- Evite `...props` quando ele esconder o contrato real.

**Recapitulando:** bons contratos tornam o fluxo previsível, tipado e compreensível sem abrir a implementação dos componentes.

---

## 6. Resumo da aula

- Props são entradas fornecidas pelo componente pai.
- Um componente recebe um único objeto de props.
- TypeScript transforma props em um contrato verificável.
- Props devem ser tratadas como somente leitura.
- Valores padrão atendem propriedades ausentes ou `undefined`.
- `children` transporta JSX colocado dentro de um componente.
- Eventos executam funções em resposta à interação.
- Manipuladores devem ser passados, não chamados durante a renderização.
- O pai pode fornecer callbacks para o filho comunicar ações.
- Props de eventos personalizados devem representar intenções do domínio.
- Dados descem pela árvore; ações são comunicadas por callbacks.
- O componente responsável decide como a aplicação reagirá.

### Termos-chave

- **Props:** objeto de entradas recebido por um componente. É usado para fornecer dados e comportamentos de maneira explícita.
- **Contrato de props:** tipo TypeScript que define as entradas aceitas pelo componente. É usado para impedir combinações inválidas e documentar dependências.
- **Desestruturação:** extração de propriedades de um objeto para variáveis locais. É usada para acessar props com menos repetição.
- **Prop opcional:** propriedade que pode não ser fornecida. É usada quando o componente possui comportamento válido sem aquela entrada.
- **`children`:** prop especial que recebe o JSX aninhado dentro de um componente. É usada para criar estruturas visuais flexíveis.
- **Evento:** ocorrência gerada por uma interação, como clique, foco ou digitação. É usado para iniciar uma resposta da interface.
- **Manipulador de evento:** função executada quando determinado evento ocorre. É normalmente nomeada com o prefixo `handle`.
- **Callback:** função fornecida a outro componente para ser chamada posteriormente. É usada para o filho comunicar uma ação ao pai.
- **Fluxo unidirecional:** modelo no qual os dados são fornecidos do pai para o filho. É usado para tornar a origem das informações previsível.
- **Payload:** informação enviada junto de uma ação, como o ID de um curso. É usado para identificar o contexto necessário ao responsável.
