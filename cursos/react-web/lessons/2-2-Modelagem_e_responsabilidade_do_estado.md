---
module_number: 2
lesson_in_module: 2
lesson_number: 2-2
lesson_name: Modelagem e responsabilidade do estado
captured_date: 2026-09-20
course: react-web
---

# Aula 2.2 — Modelagem e responsabilidade do estado

**Módulo:** Estado, Hooks e Formulários  
**Duração estimada:** 45–60 minutos  
**Objetivo:** decidir quais informações precisam ser estado, evitar dados duplicados e identificar qual componente deve ser responsável por cada informação.

## 1. Introdução

Na aula 2.1, aprendemos a utilizar `useState`, atualizar informações e compreender por que cada renderização trabalha com um snapshot do estado. Agora surge uma questão de arquitetura: **onde cada estado deve ficar?**

Imagine uma tela de catálogo de cursos de um LMS. Ela possui uma busca, uma lista de cursos e um indicador da quantidade de resultados. O usuário digita na busca e a lista é filtrada.

Uma implementação inicial poderia criar três estados independentes:

```tsx
const [search, setSearch] = useState('')
const [filteredCourses, setFilteredCourses] = useState(courses)
const [resultCount, setResultCount] = useState(courses.length)
```

Agora precisamos manter três valores sincronizados sempre que a busca ou a lista original mudar. Se a busca for atualizada, mas a quantidade de resultados não for, a interface fica inconsistente. Se o componente receber novos cursos por props, `filteredCourses` pode continuar com a lista antiga.

O problema não está no `useState`: está em **armazenar separadamente informações que podem ser calculadas a partir de outras**.

Nesta aula, vamos aprender a modelar o estado mínimo e a posicioná-lo no componente que realmente precisa controlá-lo. Na próxima aula, estudaremos as regras de execução dos Hooks e as referências; depois, aplicaremos esses fundamentos aos formulários controlados.

## 2. Teoria

### Nível básico — Estado mínimo

Antes de criar um `useState`, pergunte: **essa informação precisa ser lembrada entre renderizações ou pode ser calculada com os dados que já tenho?**

No catálogo, a busca precisa ser lembrada. Já a lista filtrada e a quantidade de resultados podem ser calculadas a partir da busca e da lista original.

```tsx
type Course = {
  id: string
  title: string
}

type CourseCatalogProps = {
  courses: Course[]
}

function CourseCatalog({ courses }: CourseCatalogProps) {
  const [search, setSearch] = useState('')

  const filteredCourses = courses.filter(course =>
    course.title.toLowerCase().includes(search.toLowerCase())
  )

  const resultCount = filteredCourses.length

  return (
    <section>
      <input
        value={search}
        onChange={event => setSearch(event.target.value)}
        placeholder="Buscar curso"
      />

      <p>{resultCount} cursos encontrados</p>

      {filteredCourses.map(course => (
        <p key={course.id}>{course.title}</p>
      ))}
    </section>
  )
}
```

Agora existe uma única fonte de verdade para a busca. A lista filtrada e a contagem são **valores derivados**. Em cada renderização, o React executa o componente com os valores atuais de `courses` e `search`. As variáveis derivadas são calculadas novamente, sem setters próprios.

Isso não significa que todos os cálculos devam ser colocados diretamente dentro do JSX. Variáveis locais podem tornar o código legível.

**Recapitulando:** armazene o mínimo necessário e calcule o restante a partir das informações existentes.

### Nível típico — Evitando estados contraditórios

```tsx
const [isEnrolled, setIsEnrolled] = useState(false)
const [buttonLabel, setButtonLabel] = useState('Matricular-se')
```

Esses valores representam a mesma decisão. Se `isEnrolled` mudar e `buttonLabel` não mudar, a interface ficará inconsistente. Uma alternativa é manter apenas a informação principal:

```tsx
const [isEnrolled, setIsEnrolled] = useState(false)

const buttonLabel = isEnrolled
  ? 'Continuar curso'
  : 'Matricular-se'
```

Se uma tela permite selecionar um único curso, armazenar o ID costuma ser suficiente:

```tsx
const [selectedCourseId, setSelectedCourseId] =
  useState<string | null>(null)

const selectedCourse = courses.find(
  course => course.id === selectedCourseId
) ?? null
```

Isso evita manter uma cópia do objeto inteiro no estado, que poderia ficar desatualizada caso os dados originais mudassem.

Há exceções: se o usuário está editando uma cópia temporária dos dados de um curso, essa cópia pode representar um estado próprio. A decisão depende de a informação ser apenas uma representação dos dados existentes ou uma alteração independente que precisa ser preservada.

**Recapitulando:** estados independentes devem representar informações realmente independentes.

### Quem deve ser responsável pelo estado?

Imagine dois componentes irmãos: `CourseSearch`, que apresenta o campo de busca, e `CourseList`, que apresenta os cursos filtrados. Se a busca estiver armazenada apenas dentro de `CourseSearch`, como `CourseList` saberá qual texto foi digitado?

O componente pai pode manter o estado e transmiti-lo aos filhos por props:

```tsx
type CourseSearchProps = {
  value: string
  onChange: (value: string) => void
}

function CourseSearch({ value, onChange }: CourseSearchProps) {
  return (
    <input
      value={value}
      onChange={event => onChange(event.target.value)}
      placeholder="Buscar curso"
    />
  )
}
```

O componente de busca não precisa ser o proprietário do estado. Ele recebe o valor e comunica as alterações.

```tsx
type CourseListProps = {
  courses: Course[]
}

function CourseList({ courses }: CourseListProps) {
  return (
    <ul>
      {courses.map(course => (
        <li key={course.id}>{course.title}</li>
      ))}
    </ul>
  )
}
```

O pai coordena os dois:

```tsx
function CourseCatalog({ courses }: CourseCatalogProps) {
  const [search, setSearch] = useState('')

  const filteredCourses = courses.filter(course =>
    course.title.toLowerCase().includes(search.toLowerCase())
  )

  return (
    <section>
      <CourseSearch value={search} onChange={setSearch} />
      <CourseList courses={filteredCourses} />
    </section>
  )
}
```

O fluxo é: `CourseCatalog` mantém `search` e calcula `filteredCourses`; `CourseSearch` recebe o valor e comunica alterações; `CourseList` recebe e apresenta a lista filtrada.

Esse processo é conhecido como **elevar o estado** (*lifting state up*). A regra prática é encontrar o ancestral comum mais próximo dos componentes que precisam compartilhar aquela informação. Isso não significa colocar todos os estados no componente raiz da aplicação.

Se apenas `CourseSearch` precisasse controlar um detalhe visual próprio, como a abertura de uma pequena dica de uso, esse estado poderia continuar dentro dele.

**Recapitulando:** o estado deve ficar no componente responsável por coordenar todos os consumidores que precisam compartilhar seu valor.

### Um passo além — Quando o estado pertence a cada item?

Imagine uma lista de cursos em que cada cartão possui um botão para expandir sua descrição. Se cada cartão controla apenas a própria expansão, o estado pode permanecer no `CourseCard`:

```tsx
type CourseCardProps = {
  course: Course
}

function CourseCard({ course }: CourseCardProps) {
  const [expanded, setExpanded] = useState(false)

  return (
    <article>
      <h2>{course.title}</h2>

      <button onClick={() => setExpanded(previous => !previous)}>
        {expanded ? 'Ocultar' : 'Ver descrição'}
      </button>

      {expanded && <p>Descrição do curso</p>}
    </article>
  )
}
```

Cada instância mantém seu estado independentemente. Mas se **somente um curso pode permanecer expandido por vez**, os cartões não podem decidir isoladamente: quando um abre, os demais precisam fechar. O pai deve coordenar a seleção.

```tsx
function CourseCatalog({ courses }: CourseCatalogProps) {
  const [expandedCourseId, setExpandedCourseId] =
    useState<string | null>(null)

  return (
    <section>
      {courses.map(course => {
        const expanded = expandedCourseId === course.id

        return (
          <article key={course.id}>
            <h2>{course.title}</h2>

            <button
              onClick={() => setExpandedCourseId(
                previous => previous === course.id
                  ? null
                  : course.id
              )}
            >
              {expanded ? 'Ocultar' : 'Ver descrição'}
            </button>

            {expanded && <p>Descrição do curso</p>}
          </article>
        )
      })}
    </section>
  )
}
```

| Requisito | Estado adequado |
|---|---|
| Cada cartão expande independentemente | Um booleano local por cartão |
| Apenas um cartão pode estar expandido | Um ID no componente pai |
| Nenhum cartão pode estar expandido | O ID pode ser `null` |

Não precisamos de um booleano para cada cartão quando a regra permite apenas um selecionado. Um único ID representa a restrição com mais clareza.

#### Ponto mais difícil

**A responsabilidade pelo estado depende de quem precisa coordenar sua alteração, não de quem o exibe.**

Pense em interruptores de iluminação. Se cada sala controla sua própria luz, cada sala pode ter seu interruptor. Se existe uma regra central para desligar todas as luzes, essa coordenação precisa existir em um ponto que conheça todas as salas envolvidas.

Em React, o componente que apresenta uma informação não precisa necessariamente ser aquele que a armazena.

**Recapitulando:** escolha a posição do estado com base na regra de interação e no conjunto de componentes que precisam compartilhar a informação.

## 3. Casos-limite

### Props recebidas não são automaticamente estado local

Evite copiar uma prop para o estado sem uma necessidade específica:

```tsx
function CourseTitle({ title }: { title: string }) {
  const [localTitle] = useState(title)

  return <h2>{localTitle}</h2>
}
```

Se `title` mudar no componente pai, `localTitle` não acompanhará automaticamente essa mudança. O argumento inicial do `useState` não é reaplicado a cada renderização. Se o componente apenas exibe o título, utilize a prop diretamente.

### Uma cópia editável pode ser necessária

Se o usuário está editando um formulário e ainda não confirmou as alterações, o texto digitado possui um ciclo de vida próprio. Nesse caso, pode fazer sentido criar um estado local inicializado a partir de um dado recebido. Entretanto, será necessário definir o comportamento quando o dado de origem mudar durante a edição. Não existe uma sincronização automática entre a prop e a cópia local.

### Um ID selecionado pode deixar de existir

Se `selectedCourseId` contém um ID removido da lista, a busca pelo curso retornará `undefined`. A interface deve tratar explicitamente a ausência do curso selecionado, como no exemplo que usa `?? null`.

### Elevar demais o estado aumenta o acoplamento

Colocar no componente raiz um estado utilizado por apenas um pequeno cartão obriga componentes intermediários a participar de um fluxo que não lhes diz respeito. Prefira manter o estado tão próximo quanto possível dos seus consumidores, sem impedir a coordenação necessária.

**Recapitulando:** diferencie dados recebidos, valores derivados e informações editáveis; trate também a possibilidade de os dados de origem mudarem.

## 4. Erros comuns

- Criar estados separados para a busca, a lista filtrada e a contagem de resultados.
- Copiar props para o estado esperando que continuem sincronizadas automaticamente.
- Armazenar um objeto selecionado quando um ID estável seria suficiente.
- Manter o estado em um filho quando vários componentes irmãos precisam coordená-lo.
- Elevar todos os estados para o componente raiz sem necessidade.
- Representar uma seleção única com vários booleanos independentes, permitindo combinações inválidas.

**Recapitulando:** a modelagem incorreta geralmente cria fontes de verdade concorrentes ou posiciona a decisão longe de quem precisa coordená-la.

## 5. Boas práticas

Antes de criar um estado, responda:

1. A informação precisa persistir entre renderizações?
2. Ela pode ser calculada a partir de props ou de outro estado?
3. Quais componentes precisam ler ou alterar essa informação?
4. Existe alguma regra que exige coordenação entre esses componentes?
5. Qual é a menor representação capaz de expressar todos os estados válidos?

Para um catálogo com busca, a busca é estado; a lista filtrada é derivada; a contagem é derivada; e o componente pai que coordena o campo e a lista é o proprietário adequado da busca.

**Recapitulando:** estado mínimo e responsabilidade bem definida reduzem inconsistências e simplificam a manutenção.

## 6. Resumo da aula

Nem toda informação exibida precisa ser armazenada em `useState`. Valores calculáveis a partir de props e estados existentes devem, em geral, permanecer derivados.

**Elevar o estado** para o ancestral comum mais próximo permite coordenar componentes que precisam compartilhar uma decisão. Por outro lado, um estado utilizado exclusivamente por um componente pode continuar local.

A regra de negócio influencia a modelagem: cartões independentes podem manter booleanos próprios; uma seleção exclusiva pode ser representada por um único ID no pai.

### Termos-chave

| Termo | Definição e utilização |
|---|---|
| Estado mínimo | Menor conjunto de informações que precisa ser preservado entre renderizações. Evita duplicações. |
| Valor derivado | Informação calculada a partir de props ou estados existentes. Mantém a interface consistente sem setter próprio. |
| Fonte de verdade | Local responsável pelo valor utilizado pelos consumidores. Evita versões concorrentes da mesma informação. |
| Propriedade do estado | Responsabilidade de um componente por armazenar e atualizar determinada informação. |
| Elevar o estado | Mover o estado para um ancestral comum para coordenar componentes que precisam compartilhá-lo. |
| Estado independente | Informação que pode mudar sem exigir coordenação com outros componentes. Pode permanecer local. |

---

**Nota de captura:** o exercício, a resposta do exercício, as perguntas de recall, suas respostas e o modelo mental não foram apresentados na conversa antes deste snapshot e, por isso, não foram incluídos.
