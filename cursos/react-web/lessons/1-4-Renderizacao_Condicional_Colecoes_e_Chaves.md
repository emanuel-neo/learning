---
module_number: 1
lesson_in_module: 4
lesson_number: 1-4
lesson_name: Renderização Condicional, Coleções e Chaves
captured_date: 2026-09-18
course: react-web
---

# Aula 1.4 — Renderização condicional, coleções e chaves

## 1. Introdução

Esta é a última aula do tópico **Fundamentos e fluxo de dados**:

1. estrutura e execução;
2. componentes, JSX e composição;
3. props, eventos e comunicação;
4. **renderização condicional, coleções e chaves**.

Na aula anterior, criamos um `CourseCard` que recebe um curso por props e comunica ações por callback:

```tsx
<CourseCard
  course={course}
  onViewCourse={handleViewCourse}
/>
```

Porém, um catálogo real não possui apenas um curso nem apresenta sempre a mesma interface.

Ele precisa responder a situações como:

- o curso está disponível ou encerrado;
- o estudante está matriculado ou não;
- existem vários cursos retornados pela API;
- uma busca não encontrou resultados;
- a ordem dos cursos mudou;
- um curso foi adicionado ou removido.

React precisa saber duas coisas:

1. Qual JSX deve aparecer em cada situação?
2. Quando uma lista muda, qual elemento atual corresponde a qual elemento anterior?

A primeira pergunta é respondida com renderização condicional. A segunda depende principalmente de chaves estáveis.

**Recapitulando:** condições determinam o que aparece; chaves ajudam React a reconhecer quem é cada item.

---

## 2. Teoria

### Nível básico — React usa condições do JavaScript

React não possui uma linguagem própria para condições. Usamos recursos normais do JavaScript para decidir qual JSX produzir.

Considere o contrato:

```tsx
type CourseStatus = 'available' | 'completed'

type Course = {
  id: string
  title: string
  status: CourseStatus
}
```

O componente pode retornar estruturas diferentes usando `if`:

```tsx
type CourseStatusBadgeProps = {
  status: CourseStatus
}

function CourseStatusBadge({
  status,
}: CourseStatusBadgeProps) {
  if (status === 'completed') {
    return <span>Concluído</span>
  }

  return <span>Disponível</span>
}
```

O `if` não fica “dentro do JSX”. Ele executa antes do retorno e determina qual JSX será retornado.

```text
props recebidas
      ↓
condição avaliada
      ↓
JSX escolhido
      ↓
React renderiza o resultado
```

A documentação oficial apresenta `if`, operador ternário e `&&` como formas de controlar a renderização usando JavaScript. [React — renderização condicional](https://react.dev/learn/conditional-rendering)

### Retorno antecipado

O retorno antecipado é útil quando uma situação interrompe o fluxo normal:

```tsx
type CourseDetailsProps = {
  course: Course | null
}

function CourseDetails({
  course,
}: CourseDetailsProps) {
  if (!course) {
    return <p>Curso não encontrado.</p>
  }

  return (
    <article>
      <h1>{course.title}</h1>
      <CourseStatusBadge status={course.status} />
    </article>
  )
}
```

Depois do `if`, TypeScript também entende que `course` não é mais `null`.

Em geral, trate primeiro os casos que impedem o fluxo principal e depois descreva o cenário normal.

**Recapitulando:** `if` e retornos antecipados são adequados quando cada condição produz uma estrutura completa ou interrompe o fluxo principal.

### Nível típico — operador ternário para duas alternativas

Quando precisamos escolher entre dois valores dentro de uma mesma estrutura, o operador ternário é conveniente:

```tsx
type EnrollmentButtonProps = {
  enrolled: boolean
}

function EnrollmentButton({
  enrolled,
}: EnrollmentButtonProps) {
  return (
    <button type="button">
      {enrolled ? 'Continuar curso' : 'Matricular-se'}
    </button>
  )
}
```

A expressão segue o formato:

```ts
condition ? valueWhenTrue : valueWhenFalse
```

No exemplo:

```text
enrolled é true  → "Continuar curso"
enrolled é false → "Matricular-se"
```

Também podemos alternar elementos completos:

```tsx
function EnrollmentAction({
  enrolled,
}: EnrollmentButtonProps) {
  return enrolled
    ? <button type="button">Continuar curso</button>
    : <button type="button">Matricular-se</button>
}
```

O ternário funciona melhor quando existem exatamente duas alternativas, a expressão permanece curta e as alternativas são fáceis de comparar.

Evite ternários aninhados:

```tsx
const label = status === 'completed'
  ? 'Concluído'
  : status === 'in_progress'
    ? 'Em andamento'
    : status === 'available'
      ? 'Disponível'
      : 'Indisponível'
```

Uma função ou condição explícita costuma comunicar melhor a intenção.

**Recapitulando:** use o ternário para escolhas simples entre duas alternativas; quando a leitura piorar, prefira controle de fluxo explícito.

### Operador `&&` para conteúdo opcional

Quando queremos exibir algo apenas se a condição for verdadeira, podemos usar `&&`:

```tsx
type CourseCardProps = {
  course: Course
  featured: boolean
}

function CourseCard({
  course,
  featured,
}: CourseCardProps) {
  return (
    <article>
      {featured && <span>Curso em destaque</span>}
      <h2>{course.title}</h2>
    </article>
  )
}
```

Se `featured` for `true`, a expressão resulta no `<span>`. Se for `false`, React não renderiza nada naquela posição.

Use `&&` quando existe conteúdo somente para o caso verdadeiro, não existe alternativa para o caso falso e a condição é realmente booleana.

#### O problema do número zero

Evite:

```tsx
{courses.length && (
  <p>{courses.length} cursos encontrados</p>
)}
```

Quando `courses.length` for `0`, a expressão produzirá `0`, e React poderá exibir esse número na tela.

Prefira uma condição booleana explícita:

```tsx
{courses.length > 0 && (
  <p>{courses.length} cursos encontrados</p>
)}
```

A documentação oficial chama atenção especificamente para valores numéricos no lado esquerdo de `&&`. [React — armadilha do `&&`](https://react.dev/learn/conditional-rendering#pitfall)

**Recapitulando:** `&&` representa “exiba isto ou nada”, mas sua condição deve produzir claramente um booleano.

### Retornar `null`

Um componente pode retornar `null` para não produzir interface:

```tsx
type EnrollmentNoticeProps = {
  enrolled: boolean
}

function EnrollmentNotice({
  enrolled,
}: EnrollmentNoticeProps) {
  if (!enrolled) {
    return null
  }

  return <p>Você está matriculado neste curso.</p>
}
```

Isso é válido, mas não significa que o componente deixou de ser executado. Ele foi chamado, avaliou suas entradas e decidiu não produzir JSX.

Frequentemente, a decisão fica mais visível no componente pai:

```tsx
{enrolled && (
  <EnrollmentNotice />
)}
```

Se somente o próprio componente entende quando deve desaparecer, `null` pode fazer sentido. Se o pai controla claramente a presença daquela região, a condição pode ficar no pai.

**Recapitulando:** `null` representa ausência de interface, mas a condição deve permanecer no componente que realmente possui essa decisão.

### Nível típico — renderizar coleções com `map`

Agora nosso catálogo recebe vários cursos:

```tsx
type CourseCatalogProps = {
  courses: Course[]
  onViewCourse: (courseId: string) => void
}
```

O método `map` transforma cada objeto em JSX:

```tsx
function CourseCatalog({
  courses,
  onViewCourse,
}: CourseCatalogProps) {
  return (
    <section>
      <h1>Catálogo de cursos</h1>

      <div>
        {courses.map((course) => (
          <CourseCard
            key={course.id}
            course={course}
            onViewCourse={onViewCourse}
          />
        ))}
      </div>
    </section>
  )
}
```

O processo é:

```text
Course[]
   ↓ map
CourseCard[]
   ↓
interface
```

`map` não modifica o array original. Ele cria um novo array contendo o resultado da transformação. A documentação oficial recomenda métodos como `map` e `filter` para transformar coleções de dados em coleções de componentes. [React — renderizando listas](https://react.dev/learn/rendering-lists)

### Retorno implícito e retorno explícito

Com parênteses, a arrow function retorna a expressão implicitamente:

```tsx
courses.map((course) => (
  <CourseCard
    key={course.id}
    course={course}
    onViewCourse={onViewCourse}
  />
))
```

Quando abrimos um bloco com chaves, precisamos escrever `return`:

```tsx
courses.map((course) => {
  return (
    <CourseCard
      key={course.id}
      course={course}
      onViewCourse={onViewCourse}
    />
  )
})
```

Sem `return`, cada chamada resulta em `undefined`.

**Recapitulando:** `map` transforma cada dado em JSX; ao usar um corpo com chaves, o retorno precisa ser explícito.

### Filtrar antes de renderizar

Para mostrar apenas cursos disponíveis:

```tsx
const availableCourses = courses.filter(
  (course) => course.status === 'available',
)
```

Depois, renderizamos o resultado:

```tsx
function CourseCatalog({
  courses,
  onViewCourse,
}: CourseCatalogProps) {
  const availableCourses = courses.filter(
    (course) => course.status === 'available',
  )

  return (
    <section>
      <h1>Cursos disponíveis</h1>

      {availableCourses.map((course) => (
        <CourseCard
          key={course.id}
          course={course}
          onViewCourse={onViewCourse}
        />
      ))}
    </section>
  )
}
```

Separar as operações torna o fluxo legível:

```text
courses
  ↓ filter
availableCourses
  ↓ map
CourseCard[]
```

Também podemos encadear `filter` e `map`. O encadeamento é adequado quando permanece fácil de ler; variáveis nomeadas ajudam quando há muitas transformações ou regras.

**Recapitulando:** `filter` decide quais dados permanecem; `map` decide como cada dado será representado.

### Estado vazio da coleção

Uma coleção vazia não é necessariamente um erro. Ela pode significar que não há cursos publicados, nenhum corresponde ao filtro ou o estudante ainda não possui matrículas.

```tsx
function CourseCatalog({
  courses,
  onViewCourse,
}: CourseCatalogProps) {
  return (
    <section>
      <h1>Catálogo de cursos</h1>

      {courses.length === 0 ? (
        <p>Nenhum curso disponível.</p>
      ) : (
        courses.map((course) => (
          <CourseCard
            key={course.id}
            course={course}
            onViewCourse={onViewCourse}
          />
        ))
      )}
    </section>
  )
}
```

A melhor forma é aquela que deixa as alternativas evidentes sem duplicar estruturas grandes nem criar expressões difíceis de ler.

**Recapitulando:** vazio é um estado válido da interface e deve ser representado conscientemente.

### Um passo além — `key` representa identidade

Ao renderizar uma coleção, React precisa relacionar os elementos da renderização anterior com os elementos da próxima.

```tsx
const courses = [
  { id: 'react', title: 'React' },
  { id: 'typescript', title: 'TypeScript' },
  { id: 'testing', title: 'Testes' },
]
```

Renderizamos:

```tsx
{courses.map((course) => (
  <CourseCard
    key={course.id}
    course={course}
  />
))}
```

Se os cursos forem reordenados, as chaves permitem compreender que cada entidade apenas mudou de posição:

```text
"testing"    mudou da posição 3 para 1
"react"      mudou da posição 1 para 2
"typescript" mudou da posição 2 para 3
```

Uma `key` deve ser:

- única entre os elementos irmãos daquela coleção;
- estável entre renderizações;
- derivada da identidade real do dado.

A documentação explica que as chaves permitem associar cada elemento da coleção ao item correspondente, especialmente quando itens são inseridos, removidos ou reordenados. [React — mantendo itens em ordem com `key`](https://react.dev/learn/rendering-lists#keeping-list-items-in-order-with-key)

### Por que o índice costuma ser uma chave ruim?

Este código parece funcionar:

```tsx
{courses.map((course, index) => (
  <CourseCard
    key={index}
    course={course}
  />
))}
```

Mas o índice descreve a posição, não o curso.

Antes da reordenação:

```text
key 0 → React
key 1 → TypeScript
key 2 → Testes
```

Depois:

```text
key 0 → Testes
key 1 → React
key 2 → TypeScript
```

React encontra as mesmas chaves nas mesmas posições e pode associar a identidade anterior ao dado errado. Isso pode fazer foco, campos internos, animações ou estado local acompanharem a posição em vez da entidade.

O índice pode ser aceitável quando a coleção é realmente estática: não recebe inserções, remoções, reordenação nem possui identidade melhor. Mesmo assim, um ID do domínio comunica melhor a intenção.

### Não gere a chave durante a renderização

Evite:

```tsx
<CourseCard
  key={Math.random()}
  course={course}
/>
```

Cada renderização gera outra chave. React entende que o item anterior desapareceu e que um item completamente novo foi criado.

Um UUID pode ser gerado quando o dado é criado e persistido nele:

```tsx
const newCourse = {
  id: crypto.randomUUID(),
  title: 'Novo curso',
}
```

Depois, esse mesmo ID estável pode ser utilizado como chave.

### `key` não chega nas props

Este componente:

```tsx
<CourseCard
  key={course.id}
  course={course}
/>
```

não recebe `key` dentro de `CourseCard`. A chave é uma informação reservada para React. Se o componente também precisa do ID, passe-o explicitamente ou mantenha-o dentro de `course`.

### Ponto mais difícil

**A chave identifica o item, não sua posição nem sua renderização.**

Em linguagem simples: uma chave responde “quem é este item?”, não “onde ele está agora?”.

Pense em pessoas esperando atendimento. A posição na fila muda, alguém pode sair e outra pessoa pode entrar, mas o documento da pessoa permanece o mesmo.

Usar o índice como chave é identificar alguém por “terceira pessoa da fila”. Usar `course.id` é identificar pela identidade que continua válida mesmo após movimentações.

**Recapitulando:** chaves estáveis permitem que React acompanhe a mesma entidade através de inserções, remoções e reordenações.

---

## 3. Casos-limite

### Chaves precisam ser únicas apenas entre irmãos

Duas listas diferentes podem reutilizar os mesmos IDs. Cada `map` cria seu próprio conjunto de irmãos.

### A chave fica no elemento diretamente retornado pelo `map`

Correto:

```tsx
courses.map((course) => (
  <article key={course.id}>
    <CourseCard course={course} />
  </article>
))
```

Incorreto:

```tsx
courses.map((course) => (
  <article>
    <CourseCard
      key={course.id}
      course={course}
    />
  </article>
))
```

O elemento diretamente pertencente à coleção é `article`; portanto, é nele que React precisa da chave.

### Fragmentos em listas

A sintaxe curta não aceita `key`. Para retornar vários elementos por item sem criar uma `div`, use `Fragment` explicitamente:

```tsx
import { Fragment } from 'react'

courses.map((course) => (
  <Fragment key={course.id}>
    <h2>{course.title}</h2>
    <p>{course.description}</p>
  </Fragment>
))
```

### IDs duplicados

Se dois irmãos possuem o mesmo ID, a chave não consegue distingui-los. Isso normalmente indica um problema no dado ou a escolha de um campo que não é realmente único.

### Nomes e títulos como chave

Um título pode parecer estável, mas pode mudar ou se repetir. Prefira um identificador persistente.

### Filtrar antes ou dentro do `map`

Quando a intenção principal é selecionar os itens, geralmente é mais claro separar `filter` e `map`:

```tsx
courses
  .filter((course) => course.status === 'available')
  .map((course) => (
    <CourseCard
      key={course.id}
      course={course}
    />
  ))
```

**Recapitulando:** a chave pertence à coleção imediata, deve ser realmente única naquele contexto e precisa acompanhar a identidade do dado.

---

## 4. Erros comuns

### Usar `&&` com um número

```tsx
{courses.length && <CourseCatalog />}
```

Quando o tamanho for zero, a interface poderá renderizar `0`. Use uma comparação booleana explícita.

### Criar ternários profundamente aninhados

Condições compactas demais escondem os estados possíveis. Use retornos antecipados, variáveis ou componentes menores.

### Esquecer o `return` no `map`

```tsx
courses.map((course) => {
  <CourseCard course={course} />
})
```

O bloco não retorna nada.

### Colocar a chave no elemento interno errado

A chave deve ficar no elemento diretamente retornado pelo `map`, pois é ele que pertence à coleção do pai.

### Usar índice em coleções mutáveis

O índice muda quando a posição muda. Isso associa identidade visual à ordem atual.

### Gerar chave aleatória durante a renderização

Isso força React a tratar cada item como novo em todas as renderizações.

### Usar `key` apenas para remover o aviso

O aviso desaparece com qualquer valor aparentemente único, mas o problema real pode continuar. `key` não é uma exigência burocrática; é parte do modelo de identidade.

### Alterar o array original para ordenar

Evite:

```tsx
courses.sort(compareCourses)
```

`sort` altera o array recebido. Como props são somente leitura, crie uma cópia:

```tsx
const sortedCourses = [...courses].sort(compareCourses)
```

**Recapitulando:** a maioria dos problemas vem de condições ambíguas, transformações sem retorno ou chaves que representam posição em vez de identidade.

---

## 5. Boas práticas

- Use `if` e retorno antecipado para casos que interrompem o fluxo principal.
- Use ternário para duas alternativas curtas.
- Use `&&` apenas quando o caso falso significa “não renderizar”.
- Converta números em condições booleanas explícitas.
- Represente conscientemente coleções vazias.
- Use `filter` para selecionar dados e `map` para transformá-los em JSX.
- Dê nomes intermediários às transformações quando isso melhorar a leitura.
- Preserve os arrays recebidos; não faça mutações durante a renderização.
- Coloque a `key` no elemento diretamente retornado pelo `map`.
- Use IDs persistentes provenientes dos dados.
- Garanta que a chave seja única entre os irmãos.
- Nunca gere chaves durante a renderização.
- Não espere receber `key` como prop.
- Evite o índice quando itens podem mudar de posição, entrar ou sair.
- Trate a chave como parte da modelagem da identidade, não apenas como correção de um aviso.

**Recapitulando:** renderizações previsíveis dependem de condições legíveis, transformações puras e identidades estáveis.

---

## 6. Resumo da aula

- React utiliza condições normais do JavaScript.
- `if` e retorno antecipado são adequados para estruturas completas.
- O ternário escolhe entre duas alternativas.
- `&&` exibe algo ou nada, mas números exigem cuidado.
- Um componente pode retornar `null`.
- `map` transforma dados de uma coleção em elementos JSX.
- `filter` seleciona os itens que devem permanecer.
- Arrow functions com corpo em chaves precisam de `return`.
- Coleções vazias são estados válidos da interface.
- `key` identifica um item entre seus irmãos.
- Chaves precisam ser únicas e estáveis.
- Um ID persistente é normalmente a melhor chave.
- Índices são frágeis em listas mutáveis.
- Chaves aleatórias recriam os itens a cada renderização.
- `key` é usada internamente por React e não chega nas props.

### Termos-chave

- **Renderização condicional:** escolha do JSX produzido conforme uma condição. É usada para representar diferentes estados da interface.
- **Retorno antecipado:** encerramento da função antes do fluxo principal. É usado para tratar ausência, erro ou outra condição impeditiva.
- **Operador ternário:** expressão que escolhe entre dois valores. É usada para alternativas curtas dentro do JSX.
- **Operador `&&`:** expressão que produz o lado direito somente quando o lado esquerdo é verdadeiro. É usada para conteúdo opcional.
- **Coleção:** conjunto de dados representado normalmente por um array. É usado para produzir grupos de componentes semelhantes.
- **`map`:** método que transforma cada item em um novo valor. É usado para converter dados em JSX.
- **`filter`:** método que cria um array apenas com itens aprovados por uma condição. É usado antes da renderização para selecionar dados.
- **Estado vazio:** situação válida em que uma coleção não possui itens. É representado por uma mensagem ou interface apropriada.
- **`key`:** identificador estável de um elemento entre seus irmãos. É usada por React para relacionar itens entre renderizações.
- **Identidade:** característica que permite reconhecer a mesma entidade apesar de mudanças de posição. É normalmente representada pelo ID do domínio.
- **Fragmento com chave:** agrupador sem elemento adicional no DOM que aceita `key` em sua forma explícita. É usado quando cada item precisa produzir vários elementos irmãos.
