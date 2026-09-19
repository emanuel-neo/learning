---
module_number: 2
lesson_in_module: 1
lesson_number: 2-1
lesson_name: Estado local e ciclo de renderização
captured_date: 2026-09-19
course: react-web
---

# Aula 2.1 — Estado local e ciclo de renderização

**Módulo:** Estado, Hooks e Formulários  
**Duração estimada:** 45–60 minutos  
**Objetivo:** compreender como um componente preserva informações entre renderizações, reage às interações e atualiza a interface.

## 1. Introdução

No módulo anterior, estudamos componentes, props, eventos, renderização condicional, coleções e chaves. Neste módulo, avançamos por estado local e ciclo de renderização, modelagem e responsabilidade do estado, regras dos Hooks e referências, e formulários controlados.

Imagine um catálogo de cursos de um LMS. Cada curso possui um botão para expandir ou ocultar sua descrição. A interface precisa lembrar se a descrição está aberta. Como preservar essa informação entre execuções do componente e solicitar a atualização visual após um clique?

Uma variável local comum não resolve o problema:

```tsx
function CourseDetails() {
  let expanded = false

  function handleClick() {
    expanded = true
  }

  return (
    <section>
      <button onClick={handleClick}>Ver descrição</button>
      {expanded && <p>Descrição do curso</p>}
    </section>
  )
}
```

A alteração da variável não solicita uma nova renderização. Além disso, uma nova execução da função recriaria a variável com `false`. O estado local resolve esses dois problemas.

## 2. Teoria

### Nível básico — Estado local e useState

O React mantém o estado associado à identidade e à posição do componente na árvore. O Hook `useState` disponibiliza o valor do estado da renderização atual e uma função para solicitar sua atualização:

```tsx
import { useState } from 'react'

function CourseDetails() {
  const [expanded, setExpanded] = useState(false)

  function handleClick() {
    setExpanded(true)
  }

  return (
    <section>
      <button onClick={handleClick}>Ver descrição</button>
      {expanded && <p>Descrição do curso</p>}
    </section>
  )
}
```

Em `const [expanded, setExpanded] = useState(false)`, `expanded` é o valor atual, `setExpanded` solicita uma atualização e `false` é o valor inicial da montagem. O valor inicial não é reaplicado a cada renderização.

**Recapitulando:** estado preserva informações entre renderizações e permite refletir suas alterações na interface.

### Nível típico — Alternância e seleção

Um botão pode alternar a descrição:

```tsx
import { useState } from 'react'

function CourseDetails() {
  const [expanded, setExpanded] = useState(false)

  function handleToggle() {
    setExpanded(!expanded)
  }

  return (
    <section>
      <button onClick={handleToggle}>
        {expanded ? 'Ocultar' : 'Ver descrição'}
      </button>
      {expanded && <p>Aprenda React com TypeScript.</p>}
    </section>
  )
}
```

Um estado também pode representar alternativas nomeadas, com TypeScript:

```tsx
import { useState } from 'react'

function CourseTabs() {
  const [activeTab, setActiveTab] =
    useState<'content' | 'reviews'>('content')

  return (
    <section>
      <button onClick={() => setActiveTab('content')}>Conteúdo</button>
      <button onClick={() => setActiveTab('reviews')}>Avaliações</button>
      {activeTab === 'content'
        ? <p>Conteúdo do curso</p>
        : <p>Avaliações dos alunos</p>}
    </section>
  )
}
```

Um único estado deve representar a informação necessária, sem criar variáveis redundantes para o texto do botão e a visibilidade da descrição.

**Recapitulando:** o tipo e o nome do estado devem representar claramente a informação controlada.

### Ciclo de renderização

O fluxo de uma atualização possui três etapas:

1. **Disparar:** um evento solicita uma alteração de estado.
2. **Renderizar:** o React executa o componente para calcular a interface com os valores atualizados.
3. **Commit:** o React aplica ao DOM as alterações necessárias.

Renderizar não significa reconstruir todo o DOM. Se não houver diferença visual relevante, o React pode preservar os elementos existentes.

**Recapitulando:** uma atualização pode disparar uma renderização, mas renderização e modificação do DOM são operações distintas.

### Um passo além — O estado é um snapshot

```tsx
import { useState } from 'react'

function LessonCounter() {
  const [completed, setCompleted] = useState(0)

  function handleComplete() {
    setCompleted(completed + 1)
    console.log(completed)
  }

  return (
    <button onClick={handleComplete}>
      Aulas concluídas: {completed}
    </button>
  )
}
```

Se `completed` era `0`, o console ainda exibirá `0` durante esse evento. O setter solicita uma próxima renderização, mas não modifica a variável capturada na execução atual.

Três chamadas no mesmo evento com o mesmo snapshot:

```tsx
setCompleted(completed + 1)
setCompleted(completed + 1)
setCompleted(completed + 1)
```

partindo de zero, solicitam o valor `1` três vezes. Para aplicar três incrementos sucessivos, use a forma funcional:

```tsx
setCompleted(previous => previous + 1)
setCompleted(previous => previous + 1)
setCompleted(previous => previous + 1)
```

Nesse caso, cada função recebe o resultado da anterior; o resultado final será `3`. O React pode agrupar atualizações para evitar renderizações intermediárias.

#### Ponto mais difícil

**Atualizar o estado não altera o snapshot da renderização atual.** Uma fotografia de um quadro com o número 5 continua mostrando 5 mesmo depois que alguém escreve 6 no quadro. A próxima fotografia mostra o valor novo. Do mesmo modo, o manipulador de eventos usa os valores capturados na renderização em que foi criado.

**Recapitulando:** quando a atualização depende do valor anterior, a forma funcional permite aplicar corretamente atualizações sequenciais.

## 3. Casos-limite

- **Mesmo valor:** o React compara o valor novo e o anterior com `Object.is` e pode ignorar uma atualização sem mudança.
- **Instâncias distintas:** dois componentes `CourseDetails` renderizados em posições diferentes mantêm estados locais independentes.
- **Remontagem:** remover um componente da árvore e montá-lo novamente normalmente reinicializa seu estado.
- **Inicialização custosa:** `useState(() => calculateInitialValue())` fornece uma função inicializadora; ela deve ser pura. Em Strict Mode no desenvolvimento, o React pode chamá-la duas vezes e descartar um dos resultados.
- **Eventos distintos:** um clique posterior normalmente utiliza o snapshot da renderização mais recente; o exemplo dos três incrementos utiliza o mesmo snapshot porque as chamadas ocorrem no mesmo evento.

**Recapitulando:** o estado pertence à identidade do componente e as atualizações são processadas segundo os valores disponíveis em cada renderização.

## 4. Erros comuns

- Modificar diretamente uma variável de estado, em vez de utilizar seu setter.
- Esperar que `console.log(completed)` mostre imediatamente o valor solicitado por `setCompleted` na mesma execução.
- Repetir `setCompleted(completed + 1)` esperando incrementos sequenciais no mesmo evento.
- Utilizar uma variável global para controlar uma interação que deveria pertencer à instância do componente.
- Executar incondicionalmente um setter durante a renderização, provocando um ciclo de atualizações.

**Recapitulando:** atualize o estado por meio do setter e respeite os valores capturados na renderização atual.

## 5. Boas práticas

- Use estado para informações que precisam persistir entre renderizações e afetar a interface.
- Prefira a forma funcional quando o próximo valor depende do anterior.
- Dê nomes que expressem a intenção, como `expanded` e `setExpanded`.
- Mantenha a renderização pura, sem efeitos colaterais.
- Explicite tipos quando a inferência não representar todas as alternativas válidas:

```tsx
const [selectedCourseId, setSelectedCourseId] =
  useState<string | null>(null)
```

**Recapitulando:** um estado bem modelado representa uma informação necessária, possui um tipo coerente e é atualizado de forma previsível.

## 6. Resumo da aula

O `useState` preserva informações entre renderizações e disponibiliza um setter para solicitar atualizações. Cada renderização possui seu próprio snapshot, que não muda retroativamente após uma chamada ao setter. O React pode agrupar atualizações; a forma funcional permite calcular o próximo valor a partir do resultado anterior. Renderizar um componente não implica necessariamente modificar o DOM.

### Termos-chave

| Termo | Definição e utilização |
|---|---|
| Estado local | Informação preservada pelo React para uma instância de componente; controla interações locais. |
| `useState` | Hook que disponibiliza o valor atual e sua função de atualização. |
| Setter | Função que solicita uma atualização do estado. |
| Renderização | Execução do componente para calcular a interface. |
| Snapshot | Valores disponíveis em determinada renderização. |
| Atualização funcional | Setter com função que recebe o valor anterior. |
| Commit | Aplicação das alterações necessárias ao DOM. |
| Batching | Agrupamento de atualizações para evitar renderizações intermediárias desnecessárias. |

---

**Nota de captura:** o exercício, a resposta do exercício, as perguntas de recall, suas respostas e o modelo mental não foram apresentados na conversa antes deste snapshot e, por isso, não foram incluídos.
