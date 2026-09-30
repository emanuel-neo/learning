---
module_number: 4
lesson_in_module: 2
lesson_number: 4-2
lesson_name: Hierarquia e responsabilidade dos componentes
captured_date: 2026-09-30
course: react-web
---

# Aula 4.2 — Hierarquia e responsabilidade dos componentes

## 1. Introdução

Na aula 4.1, organizamos o LMS em páginas e layouts. Agora vamos olhar **dentro de uma página** e decidir como dividi-la em componentes.

Imagine que o catálogo tenha busca, filtro por categoria, quantidade de resultados, lista de cursos e botão de matrícula. Tudo funciona em um único componente, mas alterar o cartão de um curso exige percorrer também o código de filtros e busca.

O problema é decidir **qual parte da interface cada componente deve cuidar e como essas partes colaboram**. Essa decisão facilita mudanças e ajuda a localizar erros.

*Resumo:* vamos dividir a página por responsabilidades e manter claro o caminho dos dados e das ações.

## 2. Teoria

### Nível básico — Cada componente precisa ter um propósito compreensível

Observe esta divisão possível do catálogo:

| Componente | Responsabilidade |
|---|---|
| `CourseCatalogPage` | Coordenar o catálogo |
| `CourseFilters` | Apresentar os filtros e comunicar alterações |
| `CourseList` | Apresentar a coleção ou indicar que está vazia |
| `CourseCard` | Apresentar um curso e suas ações |

A página usa os filtros e a lista; a lista usa cartões. Essas relações formam a **hierarquia de componentes**.

Uma forma prática de avaliar a divisão é completar a frase: **“Este componente é responsável por…”**

“Apresentar um curso” é uma responsabilidade compreensível. “Apresentar um curso, controlar a busca do catálogo e decidir qual página abrir após uma matrícula” reúne decisões de partes diferentes da aplicação.

Isso não significa criar um componente para cada título, botão ou `<div>`. Uma divisão útil reúne elementos que pertencem ao mesmo propósito.

*Resumo:* os limites dos componentes devem acompanhar partes compreensíveis da interface.

### Nível típico — Como as partes colaboram

#### Caso 1: a página compõe a tela

Supondo que os componentes já existam, a composição poderia ser:

```tsx
return (
  <section>
    <h1>Catálogo de cursos</h1>

    <CourseFilters
      search={search}
      onSearchChange={setSearch}
    />

    <p>{visibleCourses.length} cursos encontrados</p>

    <CourseList
      courses={visibleCourses}
      onEnroll={handleEnroll}
    />
  </section>
);
```

A página conecta as partes:

- Os filtros recebem o texto atual e uma função para comunicar alterações.
- A quantidade e a lista usam a mesma coleção filtrada.
- A lista recebe a ação de matrícula que deve disponibilizar aos cartões.

O estado da busca precisa ficar em um componente que consiga coordenar todos os elementos que dependem dele. Aqui, a página é um lugar adequado. Esse raciocínio retoma a aula 2.2: identificar quem usa o estado e encontrar um ancestral comum que possa ser seu responsável.

#### Caso 2: o cartão comunica uma intenção

O cartão precisa mostrar um curso e permitir que o aluno solicite uma matrícula:

```tsx
type Course = {
  id: number;
  title: string;
};

type CourseCardProps = {
  course: Course;
  onEnroll: (courseId: number) => void;
};

function CourseCard({ course, onEnroll }: CourseCardProps) {
  return (
    <article>
      <h2>{course.title}</h2>

      <button onClick={() => onEnroll(course.id)}>
        Matricular
      </button>
    </article>
  );
}
```

O cartão informa: **“O aluno pediu matrícula neste curso.”**

Quem forneceu `onEnroll` decide o que essa intenção provoca. Por exemplo, a página pode iniciar a operação e atualizar o catálogo depois.

Os dados chegam por props. A função também chega por prop; quando o usuário clica, o filho chama essa função. Essa é a colaboração que estudamos na aula 1.3.

A lista pode apenas encaminhar `onEnroll` aos cartões. Isso é aceitável: ela organiza uma coleção de componentes que precisam daquela ação.

#### Caso 3: um componente fornece apenas uma estrutura visual

Um painel com borda e espaçamento pode receber seu conteúdo por `children`:

```tsx
<Panel>
  <CourseFilters
    search={search}
    onSearchChange={setSearch}
  />
</Panel>
```

Nesse caso, `Panel` cuida da estrutura visual. Ele não precisa receber `search` nem conhecer os filtros: recebe o conteúdo pronto para envolver. O React disponibiliza esse conteúdo na prop `children`.

*Resumo:* a página conecta as partes, os componentes recebem o necessário e as ações são comunicadas por funções.

### Um passo mais difícil — Componentes parecidos podem ter responsabilidades diferentes

Imagine dois cartões visualmente semelhantes:

- No catálogo, o cartão permite **matricular**.
- Em “Meus cursos”, permite **continuar estudando** e mostra o progresso.

Uma tentativa de reutilização seria adicionar várias opções ao mesmo componente: mostrar progresso, esconder matrícula, mostrar continuar, trocar o destino do botão.

Isso pode funcionar inicialmente. Porém, quando essas opções começam a interagir, fica difícil saber quais combinações são válidas.

Há duas escolhas razoáveis:

| Situação | Decisão possível |
|---|---|
| A estrutura e o comportamento continuam muito semelhantes | Manter um componente com poucas props claras |
| Cada contexto passa a ter decisões próprias | Separar os cartões e compartilhar somente a estrutura realmente comum |

Esse é um **critério de projeto**, não uma regra automática do React. A semelhança visual é uma pista; também precisamos observar como cada parte muda.

Se uma alteração no catálogo exige ajustar condições que só fazem sentido em “Meus cursos”, o componente compartilhado pode estar reunindo responsabilidades demais.

**Ponto mais difícil — Escolher o limite do componente.** Agrupe elementos que colaboram para um mesmo propósito e separe decisões que evoluem de maneira independente. Pense numa equipe: pessoas trabalham juntas por uma tarefa comum, e não apenas porque suas mesas ficam próximas.

*Resumo:* reutilizar é útil quando preserva responsabilidades claras.

## 3. Casos especiais

**Um componente pode ser útil mesmo aparecendo uma única vez.** Separar os filtros pode tornar seu comportamento mais compreensível, ainda que só o catálogo os utilize.

**Um componente pode ter estado próprio.** Se um cartão permite expandir a descrição e nenhuma outra parte precisa dessa informação, esse estado pode permanecer no cartão. Se várias partes precisam coordenar a expansão, reavalie quem deve controlá-la.

**A hierarquia de componentes não corresponde a cada elemento HTML.** Um componente pode renderizar vários elementos e outros componentes. A divisão deve expressar o propósito dessas partes, não copiar todas as caixas do HTML.

**Defina os componentes fora de outros componentes.** Declarar a função de um componente dentro da função da página cria uma nova definição a cada renderização da página, podendo reiniciar o estado daquela parte da interface.

*Resumo:* avalie propósito, necessidade de coordenação e identidade do componente.

## 4. Erros comuns

| Erro | Problema | Ajuste |
|---|---|---|
| Extrair cada pequeno trecho de JSX | A leitura exige navegar por muitos componentes sem ganhar clareza | Extraia partes com um propósito identificável |
| Fazer a página cuidar de todos os detalhes visuais | Alterações locais ficam misturadas à coordenação da tela | Delegue partes como filtros, lista e cartão |
| Cada componente manter sua própria cópia da busca | Quantidade e lista podem discordar | Use uma fonte de verdade compartilhada |
| O cartão decidir comportamentos de todas as páginas | Reutilizá-lo exige muitas condições | Comunique a intenção ou separe os contextos |
| Achar que repassar uma prop por um componente intermediário é sempre errado | A solução pode ficar mais complexa sem necessidade | Avalie se o caminho continua simples e compreensível |
| Separar componentes esperando melhorar desempenho automaticamente | A divisão não garante menos renderizações | Use a divisão para organizar responsabilidades |

*Resumo:* uma boa divisão reduz decisões misturadas e mantém a colaboração explícita.

## 5. Boas práticas

Antes de escrever os componentes, liste as partes que o usuário reconhece na tela: filtros, resultados, curso e ações. Para cada parte, defina o que ela apresenta, quais dados precisa receber e quais ações precisa comunicar.

Depois, identifique as informações compartilhadas. Busca, lista filtrada e quantidade precisam permanecer coerentes; a expansão de uma descrição pode ser independente.

Use nomes que revelem a intenção, como `CourseFilters` e `onEnroll`. Isso ajuda quem lê a entender a colaboração sem examinar toda a implementação.

Por fim, revise a divisão quando o produto mudar. Se surgirem muitas condições para atender contextos diferentes, reavalie o limite daquele componente.

*Resumo:* comece com responsabilidades claras e refine os limites conforme aparecem necessidades reais.

## 6. Resumo da aula

A hierarquia organiza como os componentes se compõem. Os limites de cada componente devem reunir elementos com um propósito compreensível. A página coordena as partes, props fornecem dados e funções permitem comunicar ações. O estado fica onde existe a necessidade de coordenar seus consumidores.

### Termos-chave

- **Hierarquia de componentes:** relações entre componentes que renderizam outros componentes. Use-a para entender a composição da tela.
- **Responsabilidade:** propósito e decisões de uma parte da interface. Use-a para avaliar o limite de um componente.
- **Composição:** construção da interface combinando componentes. Use-a para montar páginas e compartilhar estruturas.
- **Contrato de props:** dados e funções que um componente recebe. Use-o para tornar sua colaboração explícita.
- **Dono do estado:** componente responsável por manter e alterar uma informação. Escolha-o considerando quem precisa dessa informação.

## 7. Modelo mental e esclarecimento posterior

O modelo mental desta aula é: **a página coordena, os componentes apresentam suas partes e as ações voltam para quem deve decidir o que fazer.**

```mermaid
flowchart TD
    P["Página: coordena o catálogo"]
    F["Filtros: apresentam a busca"]
    L["Lista: apresenta os resultados"]
    C["Cartão: apresenta um curso"]

    P -->|"Busca atual"| F
    F -->|"Comunica alteração"| P
    P -->|"Cursos filtrados"| L
    L -->|"Dados e função de matrícula"| C
    C -->|"Comunica pedido de matrícula"| P
```

A função de matrícula passa pela lista até o cartão. Quando o cartão a chama, executa o comportamento definido pela página.

**Agora, onde declarar esses componentes?**

Há uma diferença entre **usar um componente dentro de outro** e **declarar sua função dentro de outro**:

| Situação | Significado |
|---|---|
| A página renderiza `<CourseCard />` | Compõe a interface — comportamento esperado |
| A função `CourseCard` é declarada dentro da função da página | Sua definição é recriada quando a página renderiza |

Observe este exemplo:

```tsx
import { useState } from "react";

function CoursePage() {
  const [counter, setCounter] = useState(0);

  // Esta função é criada novamente a cada renderização da página.
  function CourseCard() {
    const [expanded, setExpanded] = useState(false);

    return (
      <article>
        <button onClick={() => setExpanded(value => !value)}>
          Mostrar descrição
        </button>

        {expanded && <p>Aprenda os fundamentos de React.</p>}
      </article>
    );
  }

  return (
    <>
      <button onClick={() => setCounter(value => value + 1)}>
        Contador: {counter}
      </button>

      <CourseCard />
    </>
  );
}
```

Imagine esta sequência:

1. Você clica em **Mostrar descrição**. O estado do cartão fica `true`.
2. Você clica no botão do **contador**. Isso atualiza o estado da página.
3. O React executa `CoursePage` novamente.
4. Essa execução cria **outra função `CourseCard`**.
5. O React encontra um tipo de componente diferente naquela posição e substitui o cartão anterior. O novo começa com `expanded = false`.

Por isso, a descrição desaparece. **O problema é a identidade da função usada como componente ter mudado.** O mesmo nome `CourseCard` não garante que seja o mesmo objeto de função.

A organização correta mantém a definição fora da página:

```tsx
import { useState } from "react";

function CourseCard() {
  const [expanded, setExpanded] = useState(false);

  return (
    <article>
      <button onClick={() => setExpanded(value => !value)}>
        Mostrar descrição
      </button>

      {expanded && <p>Aprenda os fundamentos de React.</p>}
    </article>
  );
}

function CoursePage() {
  const [counter, setCounter] = useState(0);

  return (
    <>
      <button onClick={() => setCounter(value => value + 1)}>
        Contador: {counter}
      </button>

      <CourseCard />
    </>
  );
}
```

Agora, atualizar o contador executa novamente a página, mas ela continua usando **a mesma definição de `CourseCard`**. Mantendo o mesmo tipo e a mesma posição na árvore, o React preserva o estado do cartão.

Não precisa estar em outro arquivo: as duas funções podem ficar no mesmo arquivo, como acima. Se o cartão precisar de dados da página, receba-os por **props**.

## Continuidade

A aula foi marcada como concluída a pedido do estudante. O modelo mental e o esclarecimento sobre definições aninhadas foram apresentados e incluídos. Recall ativo, exercício, respostas e notas de revisão não foram apresentados e não foram adicionados ao snapshot.
