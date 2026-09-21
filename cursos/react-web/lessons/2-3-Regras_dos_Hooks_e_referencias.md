---
module_number: 2
lesson_in_module: 3
lesson_number: 2-3
lesson_name: Regras dos Hooks e referências
captured_date: 2026-09-20
course: react-web
---

# Aula 2.3 — Regras dos Hooks e referências

**Módulo:** Estado, Hooks e Formulários  
**Duração estimada:** 45–60 minutos  
**Objetivo:** identificar onde um Hook pode ser chamado, escolher entre estado e referência e evitar erros relacionados a renderizações e valores mutáveis.

## 1. Introdução

Na aula 2.2, organizamos o estado de um catálogo de cursos: mantivemos apenas as informações necessárias e colocamos cada estado no componente responsável por coordená-lo.

Agora vamos entender as **regras de execução dos Hooks** e distinguir duas ferramentas que parecem semelhantes, mas têm responsabilidades diferentes: `useState` e `useRef`.

Imagine um formulário de busca no LMS. Ao clicar em “Buscar”, queremos colocar o foco no campo de texto caso ele esteja vazio. Precisamos de uma referência que permaneça disponível entre renderizações, sem que sua alteração provoque uma nova renderização. É para situações como essa que existe o `useRef`.

Antes de utilizá-lo, precisamos compreender uma regra fundamental: Hooks não são funções que podemos chamar em qualquer lugar do componente.

## 2. Teoria

### Nível básico — O que é um Hook?

Um **Hook** é uma função especial do React que permite utilizar recursos como estado e referências dentro de componentes. Você já utilizou um Hook:

```tsx
const [search, setSearch] = useState('');
```

Nesta aula, utilizaremos dois:

| Hook | Responsabilidade |
|---|---|
| `useState` | Preservar informações cuja atualização deve ser refletida na interface. |
| `useRef` | Preservar uma referência mutável entre renderizações sem solicitar uma nova renderização quando ela muda. |

### Regra 1 — Chame Hooks no nível superior do componente

O React associa as chamadas de Hooks ao componente durante suas renderizações. Para que essa associação permaneça consistente, as chamadas precisam ocorrer em uma ordem estável.

Este código é incorreto:

```tsx
function CourseDetails({ courseId }: { courseId: string | null }) {
  if (courseId === null) {
    return <p>Selecione um curso.</p>;
  }

  const [expanded, setExpanded] = useState(false);

  return <button onClick={() => setExpanded(!expanded)}>Expandir</button>;
}
```

O `useState` só é chamado quando existe um curso selecionado. Uma renderização pode chamar o Hook, enquanto outra pode retornar antes de chamá-lo.

Ajuste a ordem:

```tsx
function CourseDetails({ courseId }: { courseId: string | null }) {
  const [expanded, setExpanded] = useState(false);

  if (courseId === null) {
    return <p>Selecione um curso.</p>;
  }

  return <button onClick={() => setExpanded(!expanded)}>Expandir</button>;
}
```

**Regra prática:** declare os Hooks antes de retornos condicionais. Não os coloque dentro de `if`, `for`, `while`, callbacks de eventos ou funções comuns executadas durante a renderização. Você pode condicionar o JSX, os cálculos e os eventos; o que não pode é condicionar a chamada do Hook.

### Regra 2 — Chame Hooks somente em componentes React ou Hooks personalizados

Este código não é válido:

```tsx
function getCourseSearch() {
  const [search, setSearch] = useState('');
  return { search, setSearch };
}
```

`getCourseSearch` é uma função comum. Uma função que utiliza Hooks para compartilhar comportamento deve ser um **Hook personalizado**, com nome iniciado por `use`:

```tsx
function useCourseSearch() {
  const [search, setSearch] = useState('');
  return { search, setSearch };
}

function CourseCatalog() {
  const { search, setSearch } = useCourseSearch();

  return (
    <input
      value={search}
      onChange={event => setSearch(event.target.value)}
    />
  );
}
```

O prefixo `use` identifica a intenção da função e permite verificar suas regras; não autoriza chamadas condicionais nem transforma qualquer função em Hook. Hooks personalizados serão aprofundados posteriormente.

**Recapitulando:** Hooks devem ser chamados no nível superior de componentes React ou de outros Hooks.

### Nível típico — `useRef` para acessar um elemento HTML

Queremos que, ao clicar em “Buscar” com o campo vazio, o cursor seja colocado no campo de texto:

```tsx
import { useRef, useState } from 'react';

function CourseSearch() {
  const [search, setSearch] = useState('');
  const inputRef = useRef<HTMLInputElement>(null);

  function handleSearch() {
    if (search.trim() === '') {
      inputRef.current?.focus();
      return;
    }

    // A busca será implementada em outra etapa.
  }

  return (
    <section>
      <input
        ref={inputRef}
        value={search}
        onChange={event => setSearch(event.target.value)}
      />
      <button onClick={handleSearch}>Buscar</button>
    </section>
  );
}
```

`search` contém o texto digitado. Como esse texto participa da interface, utilizamos `useState`. `inputRef` guarda uma referência ao elemento `<input>`. O React atribui o elemento à propriedade `inputRef.current` depois que ele é montado no DOM.

```tsx
inputRef.current?.focus();
```

O operador `?.` evita tentar chamar `focus()` quando `current` é `null`. O tipo `HTMLInputElement` informa ao TypeScript que a referência será associada a um campo de entrada HTML.

**Recapitulando:** `useRef` é útil para acessar elementos do DOM quando precisamos executar uma operação imperativa, como colocar o foco em um campo.

### `useRef` pode guardar valores que não aparecem na interface

```tsx
import { useRef } from 'react';

function CourseAccessButton() {
  const clickCountRef = useRef(0);

  function handleClick() {
    clickCountRef.current += 1;
    console.log('Cliques:', clickCountRef.current);
  }

  return <button onClick={handleClick}>Acessar curso</button>;
}
```

A propriedade `current` pode ser modificada diretamente e sua alteração **não solicita uma nova renderização**. Isso é adequado porque a contagem não aparece na tela. Se quiséssemos exibir a quantidade de cliques, precisaríamos de estado:

```tsx
const [clickCount, setClickCount] = useState(0);
```

**Recapitulando:** use uma referência para preservar informações que não precisam provocar uma atualização visual.

### Um passo além — Por que não usar `useRef` para tudo?

```tsx
function LearningProgress() {
  const completedRef = useRef(0);

  function handleComplete() {
    completedRef.current += 1;
  }

  return (
    <button onClick={handleComplete}>
      Aulas concluídas: {completedRef.current}
    </button>
  );
}
```

O valor interno aumenta, mas o React não recebe uma solicitação para renderizar novamente. O texto pode continuar exibindo a quantidade antiga. Uma outra atualização poderia mostrar o novo valor incidentalmente, mas isso não é confiável.

A solução adequada para um valor exibido é:

```tsx
function LearningProgress() {
  const [completed, setCompleted] = useState(0);

  function handleComplete() {
    setCompleted(previous => previous + 1);
  }

  return (
    <button onClick={handleComplete}>
      Aulas concluídas: {completed}
    </button>
  );
}
```

**Critério de escolha:** se a mudança precisa aparecer na interface, em geral utilize `useState`; se a informação precisa persistir, mas a mudança não deve provocar uma renderização, considere `useRef`; se o valor pode ser calculado a partir de props e estados existentes, calcule-o sem criar outro estado ou referência.

#### Ponto mais difícil

**`useRef` preserva um valor, mas não informa ao React que a interface precisa ser atualizada.**

Pense em um quadro de avisos e em um bloco de anotações. Alterar o quadro de avisos é uma mudança que todos devem enxergar; alterar uma anotação privada não modifica o quadro. O estado funciona como a informação que participa da interface. A referência funciona como a anotação privada que o componente pode consultar quando necessário.

## 3. Casos-limite

- **Uma referência começa com o valor inicial:** em `useRef<HTMLInputElement>(null)`, `current` começa como `null`; o elemento HTML é associado depois da montagem.
- **Não altere referências para controlar a saída durante a renderização:** evite ler ou escrever `ref.current` durante a renderização como fonte de resultado visual. Use referências em manipuladores de eventos ou pontos apropriados de integração com sistemas externos.
- **Cada componente tem suas próprias referências:** dois cartões que chamam `useRef(0)` mantêm contagens independentes.
- **Uma variável local pode bastar:** `const normalizedSearch = search.trim().toLowerCase()` não exige referência porque é calculável novamente.
- **Não chame Hooks dentro de `map`:** se a coleção mudar, o mesmo componente pode executar uma quantidade diferente de chamadas de Hooks. Extraia cada item para um componente próprio, quando precisar de estado local por item.

**Recapitulando:** referências possuem ciclo de vida próprio, e a ordem de chamada dos Hooks deve permanecer consistente em cada componente.

## 4. Erros comuns

| Erro | Consequência | Correção |
|---|---|---|
| Chamar `useState` após um retorno condicional | A ordem de Hooks pode variar entre renderizações | Declare Hooks antes dos retornos condicionais |
| Chamar `useRef` dentro de um evento | Viola as regras de chamada dos Hooks | Declare a referência no nível superior e utilize-a no evento |
| Usar `useRef` para um valor exibido na tela | A alteração não solicita uma nova renderização | Utilize `useState` |
| Acessar `inputRef.current.focus()` sem verificar a referência | `current` pode ser `null` | Trate a ausência do elemento |
| Criar um Hook dentro de uma função comum | A chamada fica fora do contexto permitido | Utilize um componente ou Hook personalizado |

**Recapitulando:** as regras de chamada protegem a consistência dos Hooks; a escolha entre estado e referência protege a consistência da interface.

## 5. Boas práticas

Mantenha os Hooks visíveis no início do componente. Escolha o tipo adequado para referências de elementos HTML, como `useRef<HTMLInputElement>(null)`. Use estado para valores que participam da renderização e referências para elementos HTML ou informações auxiliares. Não use referências para contornar o fluxo de dados: se vários componentes precisam compartilhar e apresentar uma informação, retome os critérios de responsabilidade do estado.

**Recapitulando:** mantenha a chamada dos Hooks previsível e escolha cada ferramenta conforme a responsabilidade do dado.

## 6. Resumo da aula

Os Hooks permitem utilizar recursos do React em componentes. Para preservar a associação correta entre suas chamadas, devemos utilizá-los no nível superior de componentes React ou Hooks personalizados, sem colocá-los em condições, laços ou manipuladores de eventos.

`useState` preserva um valor e permite solicitar uma nova renderização quando ele muda. `useRef` preserva uma referência mutável por meio de `current`, mas modificar essa propriedade não solicita uma nova renderização.

No LMS, usamos `useState` para o texto de busca e para a quantidade de aulas concluídas exibida na tela. Usamos `useRef` para acessar o campo de busca e colocar o foco nele quando necessário.

### Termos-chave

| Termo | Definição e utilização |
|---|---|
| Hook | Função especial do React que disponibiliza recursos como estado e referências; deve seguir regras de chamada. |
| Ordem de chamada | Sequência consistente em que Hooks são executados durante a renderização de um componente; preserva a associação de estados. |
| `useState` | Preserva um valor e fornece setter para solicitar atualizações; use quando a mudança precisa aparecer na interface. |
| `useRef` | Preserva um objeto de referência entre renderizações; use para elementos HTML ou valores auxiliares mutáveis. |
| `current` | Propriedade do objeto retornado por `useRef`; contém o elemento ou valor associado. |
| Hook personalizado | Função iniciada por `use` que utiliza Hooks para organizar comportamento reutilizável; deve ser chamada no nível superior permitido. |

---

## 7. Esclarecimentos adicionais da aula

### Por que não chamar Hooks dentro de `map`?

O problema **não é usar `useState` no componente pai**. O erro é chamá-lo dentro de um laço, condição ou callback que pode fazer a quantidade ou a ordem de Hooks variar entre renderizações da **mesma instância** de componente.

```tsx
function CourseCatalog({ courses }: CourseCatalogProps) {
  const [search, setSearch] = useState('');

  courses.map(course => {
    const [expanded, setExpanded] = useState(false); // Incorreto
    return course.title;
  });

  const [selectedCourseId, setSelectedCourseId] =
    useState<string | null>(null);

  // ...
}
```

Se há três cursos, o componente chama `useState` para `search`, depois para a expansão dos três cursos e finalmente para `selectedCourseId`: **cinco chamadas**. Se uma busca reduz a lista para dois cursos, são **quatro chamadas** e `selectedCourseId` muda da quinta para a quarta posição. O React depende da consistência da ordem para associar cada Hook ao estado correspondente.

Mesmo que o catálogo hoje tenha sempre três cursos, chamar Hooks dentro do `map` continua violando as regras. Uma mudança futura — filtro, remoção, adição ou reordenação — pode mudar a quantidade de chamadas ou associar o estado de um curso a outro. Não devemos depender da quantidade atual de itens.

A solução é criar um componente para cada item:

```tsx
function CourseCard({ course }: CourseCardProps) {
  const [expanded, setExpanded] = useState(false);

  return (
    <article>
      <h2>{course.title}</h2>
      <button onClick={() => setExpanded(previous => !previous)}>
        {expanded ? 'Ocultar' : 'Expandir'}
      </button>
      {expanded && <p>{course.description}</p>}
    </article>
  );
}

function CourseCatalog({ courses }: CourseCatalogProps) {
  return (
    <section>
      {courses.map(course => (
        <CourseCard key={course.id} course={course} />
      ))}
    </section>
  );
}
```

O `map` pode criar quantas instâncias de `CourseCard` forem necessárias. Cada instância executa seus próprios Hooks em ordem estável. A `key={course.id}` identifica o componente na lista, mas **não autoriza** chamar Hooks dentro do callback do `map`.

Quando somente um curso pode ficar expandido, o pai pode manter **um único estado compartilhado** no seu nível superior e passar `expanded` e `onToggle` aos filhos:

```tsx
function CourseCatalog({ courses }: CourseCatalogProps) {
  const [expandedCourseId, setExpandedCourseId] =
    useState<string | null>(null);

  return (
    <section>
      {courses.map(course => (
        <CourseCard
          key={course.id}
          course={course}
          expanded={expandedCourseId === course.id}
          onToggle={() => setExpandedCourseId(previous =>
            previous === course.id ? null : course.id
          )}
        />
      ))}
    </section>
  );
}
```

Nesse exemplo, `CourseCard` recebe as props `expanded` e `onToggle`; sua implementação deve utilizá-las em vez de manter estado próprio para a mesma informação. **`useState` no pai é permitido; `useState` dentro do `map` do pai, não.**

### Leitura do texto de busca: `useState`, `useRef` ou DOM nativo?

Para um campo em que a interface precisa acompanhar o texto digitado, use `useState`:

```tsx
function CourseSearch() {
  const [search, setSearch] = useState('');

  function handleSearch() {
    const query = search.trim();
    if (!query) return;
    console.log('Buscar cursos:', query);
  }

  return (
    <section>
      <input
        value={search}
        onChange={event => setSearch(event.target.value)}
      />
      <button onClick={handleSearch}>Buscar</button>
    </section>
  );
}
```

Se basta ler o campo no clique, uma referência permite consultar o valor mantido pelo próprio elemento HTML, sem armazenar cada caractere na referência:

```tsx
function CourseSearch() {
  const inputRef = useRef<HTMLInputElement>(null);

  function handleSearch() {
    const query = inputRef.current?.value.trim() ?? '';

    if (!query) {
      inputRef.current?.focus();
      return;
    }
    console.log('Buscar cursos:', query);
  }

  return (
    <section>
      <input ref={inputRef} />
      <button onClick={handleSearch}>Buscar</button>
    </section>
  );
}
```

Esse é um **campo não controlado**: o navegador administra o texto do campo, e o React o consulta quando necessário.

**`document.querySelector` também funciona** no navegador:

```tsx
const input = document.querySelector<HTMLInputElement>('#course-search');
const query = input?.value.trim() ?? '';
```

Entretanto, `querySelector` procura no documento inteiro. Se duas instâncias de um componente reutilizarem o mesmo `id`, a consulta poderá selecionar o campo errado. Uma `ref` está associada ao elemento da própria instância, sem depender de seletor global. Consultas diretas ao DOM podem ser apropriadas em integrações externas; para um elemento criado pelo próprio componente, prefira `useRef`. Evite também alterar diretamente com `document` o conteúdo controlado pelo React.

Há ainda a opção de ler os dados no envio nativo de um formulário:

```tsx
function CourseSearch() {
  function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formData = new FormData(event.currentTarget);
    const query = String(formData.get('search') ?? '').trim();
    if (!query) return;
    console.log('Buscar cursos:', query);
  }

  return (
    <form onSubmit={handleSubmit}>
      <input name="search" />
      <button type="submit">Buscar</button>
    </form>
  );
}
```

Esse modelo permite enviar a busca pelo botão ou pela tecla Enter, sem criar estado ou referência apenas para ler o valor no envio.

| Necessidade | Abordagem |
|---|---|
| Filtrar cursos enquanto digita ou exibir o texto em outros componentes | `useState` no componente responsável |
| Ler o texto apenas ao enviar a busca | `useRef` ou dados do formulário no envio |
| Colocar foco em um campo específico | `useRef` |
| Integrar uma biblioteca externa que exige uma consulta ao DOM | `document.querySelector`, quando necessário |

A decisão depende de **quem precisa conhecer o valor, em qual momento e para qual finalidade**.

---

**Nota de captura:** a conversa não apresentou modelo mental, perguntas de recall, exercício ou respostas; esses materiais não foram criados apenas para compor o snapshot.
