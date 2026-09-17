---
module_number: 1
lesson_in_module: 2
lesson_number: 1-2
lesson_name: Componentes, JSX e Composição
captured_date: 2026-09-17
course: react-web
---

# Aula 1.2 — Componentes, JSX e composição

## 1. Introdução

Estamos no segundo passo do tópico **Fundamentos e fluxo de dados**:

1. estrutura e execução da aplicação;
2. **componentes, JSX e composição**;
3. propriedades, eventos e comunicação;
4. renderização condicional, coleções e chaves.

Na aula anterior, seguimos o caminho:

```text
index.html → main.tsx → App.tsx → interface
```

Agora vamos abrir a última caixa desse fluxo. `App` não precisa conter a tela inteira: ele pode ser a raiz de uma árvore formada por componentes menores.

Imagine a página inicial do nosso LMS contendo:

- cabeçalho;
- apresentação da plataforma;
- catálogo de cursos;
- cartões de curso;
- resumo do progresso;
- rodapé.

Poderíamos escrever tudo dentro de `App.tsx`. Inicialmente funcionaria, mas cada alteração exigiria navegar por um arquivo enorme. Seria difícil entender qual trecho representa cada parte da interface e quais mudanças poderiam ser feitas com segurança.

Componentes resolvem esse problema ao transformar a tela em partes nomeadas e combináveis. JSX permite descrever a estrutura visual perto da lógica que a produz. Composição conecta essas partes em uma interface completa.

Profissionais usam essa organização para:

- compreender projetos desconhecidos;
- limitar o impacto de mudanças;
- testar e revisar partes da interface;
- reutilizar estruturas quando isso fizer sentido;
- distribuir responsabilidades entre arquivos e pessoas.

Ao final desta aula, você deverá conseguir decompor uma interface em componentes com responsabilidades claras, escrever JSX válido e montar uma árvore de componentes sem fragmentar excessivamente o código.

**Recapitulando:** saímos de `App` como um único bloco para `App` como raiz de uma interface composta.

---

## 2. Teoria

### Nível básico — componentes dão nomes às partes da interface

Considere esta versão de `App`:

```tsx
export default function App() {
  return (
    <main>
      <header>
        <h1>Plataforma de aprendizagem</h1>
      </header>

      <section>
        <h2>Cursos disponíveis</h2>
        <article>
          <h3>React Web com TypeScript</h3>
          <p>33 aulas</p>
        </article>
      </section>
    </main>
  )
}
```

Esse código é pequeno e compreensível. Ainda não há uma necessidade real de separá-lo.

Agora imagine que o cabeçalho recebe navegação, perfil do estudante e notificações; o catálogo ganha filtros e dezenas de cartões; e a página passa a exibir progresso e recomendações. O mesmo arquivo começa a concentrar responsabilidades diferentes.

Podemos nomear algumas dessas regiões:

```tsx
function AppHeader() {
  return (
    <header>
      <h1>Plataforma de aprendizagem</h1>
    </header>
  )
}

function CourseCatalog() {
  return (
    <section>
      <h2>Cursos disponíveis</h2>

      <article>
        <h3>React Web com TypeScript</h3>
        <p>33 aulas</p>
      </article>
    </section>
  )
}

export default function App() {
  return (
    <main>
      <AppHeader />
      <CourseCatalog />
    </main>
  )
}
```

Neste curso, trabalharemos principalmente com **componentes de função**. Eles são funções JavaScript ou TypeScript que descrevem uma parte da interface.

Há uma distinção visual importante:

```tsx
<header />       // elemento nativo
<AppHeader />    // componente criado pela aplicação
```

Tags iniciadas com letra minúscula representam elementos da plataforma, como `header`, `button` e `article`. Nomes de componentes começam com letra maiúscula, permitindo que React os diferencie dos elementos nativos.

Quando encontra `<AppHeader />`, React utiliza esse componente para descobrir qual estrutura deve aparecer naquela posição. A documentação oficial caracteriza componentes como os blocos usados para compor interfaces inteiras. [React: seu primeiro componente](https://react.dev/learn/your-first-component)

#### Componente não significa necessariamente reutilização

Um componente pode valer a pena mesmo que apareça apenas uma vez.

`CourseCatalog`, por exemplo, oferece:

- um nome para uma região significativa;
- um limite claro de responsabilidade;
- um lugar previsível para futuras alterações;
- redução da quantidade de detalhes visíveis em `App`.

A reutilização é uma vantagem possível, não a única justificativa para criar um componente.

**Recapitulando:** um componente é uma unidade nomeada de interface, criada para concentrar uma responsabilidade compreensível.

### Nível típico — JSX descreve o resultado visual

O conteúdo retornado pelos componentes anteriores utiliza **JSX**.

JSX é uma extensão de sintaxe para JavaScript. Ele se parece com HTML, mas não é um arquivo HTML nem uma string contendo HTML. Ferramentas do projeto transformam essa sintaxe em instruções JavaScript que descrevem os elementos que React deverá renderizar. JSX e React são tecnologias distintas, embora normalmente sejam usadas juntas. [React: escrevendo marcação com JSX](https://react.dev/learn/writing-markup-with-jsx)

Esta expressão:

```tsx
const heading = <h2>Cursos disponíveis</h2>
```

produz uma descrição de elemento. Ela não cria imediatamente uma tag na tela. React interpreta essa descrição durante a renderização e a reconcilia com a interface existente.

#### Caso 1 — incluir expressões JavaScript

Chaves abrem uma “janela” para expressões JavaScript dentro do JSX:

```tsx
function CourseSummary() {
  const availableCourses = 12

  return <p>{availableCourses} cursos disponíveis</p>
}
```

Dentro das chaves podemos usar uma expressão que produz um valor:

```tsx
<p>{availableCourses + 1} cursos em breve</p>
```

Mas não colocamos diretamente uma instrução completa como `if`, `for` ou uma declaração `const` dentro delas. JSX aceita expressões nessas posições, não qualquer trecho arbitrário de JavaScript. [React: JavaScript em JSX com chaves](https://react.dev/learn/javascript-in-jsx-with-curly-braces)

#### Caso 2 — obedecer às regras do JSX

Um componente precisa retornar uma única raiz lógica:

```tsx
function CourseIntro() {
  return (
    <section>
      <h2>React Web</h2>
      <p>Aprenda React com TypeScript.</p>
    </section>
  )
}
```

Se não quisermos adicionar um elemento ao DOM apenas para agrupar o conteúdo, podemos usar um fragmento:

```tsx
function CourseIntro() {
  return (
    <>
      <h2>React Web</h2>
      <p>Aprenda React com TypeScript.</p>
    </>
  )
}
```

O fragmento `<>...</>` agrupa os elementos para o retorno do componente sem produzir um contêiner adicional no HTML.

JSX também é mais rigoroso que HTML:

```tsx
<img src="/react-cover.png" alt="Capa do curso React" />
```

A tag precisa ser fechada. Além disso, muitos atributos seguem nomes das propriedades do DOM:

```tsx
<article className="course-card">
  Conteúdo
</article>
```

Usamos `className`, não `class`. Muitos atributos compostos usam `camelCase`, embora `aria-*` e `data-*` preservem os hífens.

#### Caso 3 — compor componentes

Composição acontece quando um componente utiliza outros componentes em seu JSX:

```tsx
function AppHeader() {
  return <header>Plataforma de aprendizagem</header>
}

function CourseCatalog() {
  return (
    <section>
      <h2>Cursos disponíveis</h2>
      <article>React Web com TypeScript</article>
    </section>
  )
}

function ProgressSummary() {
  return <aside>1 de 33 aulas concluída</aside>
}

export default function App() {
  return (
    <>
      <AppHeader />

      <main>
        <CourseCatalog />
        <ProgressSummary />
      </main>
    </>
  )
}
```

A estrutura agora forma uma árvore:

```text
App
├── AppHeader
└── main
    ├── CourseCatalog
    └── ProgressSummary
```

`App` conhece a organização geral da página, enquanto cada componente conhece os detalhes de sua própria região.

Ainda não estamos passando informações diferentes para esses componentes. Na próxima aula, propriedades permitirão parametrizá-los e estabelecer comunicação explícita. Por enquanto, nosso foco é reconhecer unidades e compô-las.

**Recapitulando:** JSX descreve elementos, e composição organiza essas descrições em uma árvore de componentes.

### Um passo além — encontrar o limite correto

O desafio profissional não é saber extrair uma função. É decidir **onde começa e termina uma responsabilidade visual**.

Considere duas abordagens extremas.

#### Componente grande demais

```tsx
function App() {
  return (
    // cabeçalho, catálogo, progresso, perfil,
    // recomendações e rodapé em centenas de linhas
  )
}
```

O componente conhece detalhes demais. Uma alteração localizada exige compreender uma área muito maior.

#### Fragmentação excessiva

```tsx
function CourseTitle() {
  return <h3>React Web</h3>
}

function CourseLessonCount() {
  return <p>33 aulas</p>
}

function CourseArticle() {
  return (
    <article>
      <CourseTitle />
      <CourseLessonCount />
    </article>
  )
}
```

Essa separação pode não oferecer benefício. Para compreender um cartão simples, o leitor precisa saltar entre várias funções que não possuem responsabilidades independentes.

Uma divisão costuma ser útil quando pelo menos um destes sinais aparece:

- a região tem um nome relevante no domínio, como `CourseCatalog`;
- ela possui uma responsabilidade diferente do restante;
- seus detalhes escondem o propósito do componente pai;
- ela aparece mais de uma vez;
- muda por uma razão diferente;
- sua complexidade pode crescer de maneira independente;
- representa uma unidade visual reconhecível.

Um componente como `CourseCard` pode ser uma boa fronteira, pois “cartão de curso” é um conceito visível e relevante no LMS. Já transformar cada título e parágrafo em um componente próprio, sem comportamento ou significado adicional, normalmente acrescenta navegação sem melhorar a compreensão.

#### Composição é relação, não apenas separação de arquivos

Criar cinco arquivos independentes não garante uma boa composição. Precisamos conseguir ler o componente pai e compreender a estrutura geral:

```tsx
function LearningDashboard() {
  return (
    <main>
      <WelcomePanel />
      <CurrentCourse />
      <ProgressSummary />
    </main>
  )
}
```

O JSX funciona quase como um índice da página. Os nomes revelam as partes principais sem expor todos os detalhes.

Ao mesmo tempo, o componente não deveria alterar valores externos enquanto está renderizando. React espera que, para as mesmas entradas, o componente produza o mesmo resultado. Essa previsibilidade permite recalcular, interromper ou repetir uma renderização com segurança. A aula 2.1 aprofundará o ciclo de renderização; por enquanto, retenha a regra: **renderizar deve descrever a interface, não produzir alterações externas**. [React: componentes e Hooks devem ser puros](https://react.dev/reference/rules/components-and-hooks-must-be-pure)

### Ponto mais difícil

**Escolher componentes por responsabilidade, e não por quantidade de linhas.**

Em linguagem simples: não extraímos uma parte apenas porque ela ocupa espaço; extraímos quando dar um nome àquela parte torna a estrutura e sua razão de mudança mais claras.

É como organizar uma empresa. “Atendimento ao estudante” pode ser um departamento porque possui uma responsabilidade reconhecível. Criar um departamento separado para “pessoa que escreve a saudação do e-mail” provavelmente seria uma divisão artificial.

**Recapitulando:** bons limites reduzem o que precisamos compreender de uma vez sem esconder a interface atrás de abstrações irrelevantes.

---

## 3. Casos-limite

### Componente que não renderiza conteúdo

Um componente pode retornar `null`:

```tsx
function MaintenanceNotice() {
  return null
}
```

Isso é válido, embora ainda não tenhamos estudado as condições que normalmente determinam esse retorno.

### Componente usado apenas uma vez

Ele pode continuar sendo útil quando representa uma responsabilidade importante, como `EnrollmentPanel`. A extração não precisa ser justificada por repetição.

### Fragmento ou elemento semântico

Fragmentos evitam elementos desnecessários, mas não devem substituir elementos com significado. Se o conteúdo realmente forma uma seção, `<section>` pode ser mais apropriado do que `<>...</>`.

### Componentes definidos dentro de componentes

Evite isto:

```tsx
function CoursePage() {
  function CourseHeader() {
    return <h1>React Web</h1>
  }

  return <CourseHeader />
}
```

A cada renderização de `CoursePage`, uma nova definição de `CourseHeader` é criada. Isso também dificulta a identidade do componente e pode provocar comportamentos inesperados. Componentes devem ser declarados no nível superior do módulo. [React: seu primeiro componente](https://react.dev/learn/your-first-component)

### Função auxiliar não é automaticamente componente

Uma função que apenas calcula um texto não precisa virar JSX:

```tsx
function formatLessonCount(count: number) {
  return `${count} aulas`
}
```

Ela é uma função auxiliar. Componentes representam partes da interface e são usados como `<Nome />`.

**Recapitulando:** componentes são flexíveis, mas seus limites devem preservar significado, semântica e identidade estável.

---

## 4. Erros comuns

### Tratar JSX como HTML copiado literalmente

Usar `class`, deixar tags abertas ou retornar elementos irmãos sem agrupamento causa erros ou avisos.

### Nomear componentes com letra minúscula

```tsx
function courseCard() {
  return <article>React Web</article>
}
```

Ao usar `<courseCard />`, React o interpreta como uma tag nativa desconhecida, não como o componente esperado. Use `CourseCard`.

### Executar o componente como uma função comum

Evite:

```tsx
const content = CourseCatalog()
```

Use a composição declarativa:

```tsx
const content = <CourseCatalog />
```

Dessa forma, React controla a execução e a identidade do componente dentro da árvore.

### Criar componentes para cada elemento

Transformar todo `h2`, `p` ou `div` em componente aumenta a indireção. Extraia responsabilidades, não tags isoladas sem significado próprio.

### Manter tudo em `App`

No extremo oposto, `App` não deveria conhecer a marcação detalhada de todas as regiões. Ele funciona melhor como raiz de composição.

### Usar chaves como se aceitassem qualquer código

Isto não é válido:

```tsx
<p>{if (completed) "Concluído"}</p>
```

As chaves recebem expressões. As formas de decidir o que será renderizado serão estudadas especificamente na aula 1.4.

### Produzir efeitos durante a renderização

Alterar uma variável externa ou iniciar uma operação apenas porque o componente foi executado torna o resultado dependente da ordem de renderização. O corpo deve calcular a descrição da interface.

**Recapitulando:** os erros mais comuns confundem JSX com HTML ou componentes declarativos com funções imperativas comuns.

---

## 5. Boas práticas

- Dê aos componentes nomes baseados no papel que cumprem: `CourseCatalog`, não `BlueBox`.
- Declare componentes no nível superior do arquivo.
- Faça o componente pai revelar a estrutura geral e delegar detalhes.
- Mantenha juntas a marcação e a lógica de apresentação que mudam juntas.
- Prefira elementos HTML semânticos dentro dos componentes.
- Extraia uma região quando o nome dela reduzir a carga mental do leitor.
- Não exija reutilização para justificar um componente importante.
- Evite componentes tão pequenos que apenas renomeiem uma única tag sem acrescentar significado.
- Mantenha a renderização previsível: mesmos dados de entrada, mesma descrição de interface.
- Comece com uma fronteira simples e extraia componentes quando a responsabilidade ficar visível; não tente prever toda a arquitetura.
- Em projetos maiores, separar componentes em arquivos ajuda a navegação, mas um arquivo por componente não é uma lei. Componentes pequenos e fortemente relacionados podem permanecer juntos.
- Leia o JSX do componente pai como uma árvore: se ele comunica bem a tela sem revelar todos os detalhes, a composição está cumprindo seu papel.

**Recapitulando:** a melhor composição equilibra clareza local, visão do conjunto e custo de navegação entre abstrações.

---

## 6. Resumo da aula

- Componentes são unidades nomeadas que descrevem partes da interface.
- Componentes de função usam JavaScript ou TypeScript e normalmente retornam JSX.
- Nomes de componentes começam com letra maiúscula; elementos nativos usam minúsculas.
- JSX é uma extensão de sintaxe para JavaScript, não HTML nem uma string.
- Chaves inserem expressões JavaScript no JSX.
- JSX exige uma raiz lógica, fechamento explícito das tags e nomes de atributos apropriados.
- Fragmentos agrupam conteúdo sem criar um elemento adicional no DOM.
- Composição acontece quando componentes incluem outros componentes, formando uma árvore.
- Reutilização é uma possível vantagem, mas responsabilidade clara também justifica um componente.
- A boa fronteira não é determinada pela quantidade de linhas, e sim por significado, responsabilidade e razão de mudança.
- O corpo de um componente deve calcular a interface sem alterar valores externos.

### Termos-chave

- **Componente:** unidade nomeada que descreve uma parte da interface. É usado para organizar a tela por responsabilidades.
- **Componente de função:** função JavaScript ou TypeScript utilizada por React como componente. É a forma principal adotada neste curso.
- **JSX:** extensão de sintaxe que permite escrever marcação semelhante a HTML dentro de JavaScript. É usada para descrever os elementos que o componente produzirá.
- **Elemento nativo:** tag da plataforma, como `button`, `section` ou `article`. É escrita com inicial minúscula.
- **Expressão JSX:** valor escrito com sintaxe JSX, como `<CourseCatalog />`. Representa uma descrição de interface.
- **Fragmento:** agrupador JSX que não adiciona um contêiner ao DOM. É usado quando precisamos de uma raiz lógica sem uma nova tag.
- **Composição:** construção de uma interface por meio do encaixe de componentes. É usada para formar a árvore da aplicação.
- **Árvore de componentes:** relação hierárquica entre componentes pais e componentes que eles renderizam. É usada para compreender a estrutura da interface.
- **Responsabilidade:** papel coerente atribuído a um componente. É usada como principal critério para decidir suas fronteiras.
- **Renderização pura:** cálculo previsível da interface sem alteração de valores externos durante a renderização. É usada para manter o comportamento dos componentes seguro e compreensível.

---

## 7. Aprofundamento — efeitos durante a renderização

A ideia central é: **o corpo do componente pode ser executado mais vezes do que você imagina**. Por isso, ele deve apenas calcular “como a tela deve ficar”, sem provocar alterações fora desse cálculo.

Considere:

```tsx
function CourseCard() {
  return <article>React Web</article>
}
```

Quando React renderiza esse componente, ele executa `CourseCard()` para obter uma descrição da interface:

```text
Entrada atual → componente calcula JSX → React atualiza a tela
```

React pode fazer esse cálculo novamente quando precisar atualizar, verificar ou até abandonar uma renderização. Em desenvolvimento, o `StrictMode` também pode executar componentes novamente para revelar comportamentos impuros.

### O problema da variável externa

```tsx
let numberOfCards = 0

function CourseCard() {
  numberOfCards = numberOfCards + 1

  return <article>Cartão número {numberOfCards}</article>
}
```

A variável `numberOfCards` existe fora do componente. Cada execução altera essa variável:

```text
Primeira execução  → numberOfCards = 1
Segunda execução   → numberOfCards = 2
Terceira execução  → numberOfCards = 3
```

Assim, o mesmo componente, sem receber nenhuma informação diferente, produz resultados diferentes apenas porque foi executado novamente. Isso quebra a expectativa:

```text
Mesmas entradas → mesmo JSX
```

O problema fica mais evidente se React executar o componente duas vezes para verificar sua pureza. O usuário poderia visualizar “Cartão número 2” mesmo existindo apenas um cartão.

A correção é fazer o número chegar como uma entrada explícita:

```tsx
type CourseCardProps = {
  position: number
}

function CourseCard({ position }: CourseCardProps) {
  return <article>Cartão número {position}</article>
}
```

Agora `<CourseCard position={1} />` sempre produz `<article>Cartão número 1</article>`. O componente não precisa saber quantas vezes já foi executado.

### O problema de iniciar operações

Também não devemos iniciar operações externas diretamente durante a renderização:

```tsx
function CourseCatalog() {
  fetch('/api/courses')

  return <section>Catálogo</section>
}
```

Cada vez que React executar o componente, uma nova requisição poderá ser iniciada:

```text
Renderização 1 → requisição 1
Renderização 2 → requisição 2
Renderização 3 → requisição 3
```

Isso pode causar requisições duplicadas, consumo desnecessário de recursos, respostas chegando fora de ordem e comportamento difícil de diagnosticar. Buscar dados é legítimo, mas precisa acontecer em um mecanismo apropriado de sincronização ou em uma camada responsável pelo carregamento — assunto das aulas sobre APIs e efeitos.

### O que pode existir no corpo do componente?

Cálculos locais são seguros:

```tsx
type CourseSummaryProps = {
  completedLessons: number
  totalLessons: number
}

function CourseSummary({
  completedLessons,
  totalLessons,
}: CourseSummaryProps) {
  const remainingLessons = totalLessons - completedLessons
  const message = `${remainingLessons} aulas restantes`

  return <p>{message}</p>
}
```

Aqui, `remainingLessons` e `message` são criados durante aquela execução. Eles não modificam nada fora do componente.

Uma boa pergunta para avaliar o código é:

> Se React executar este componente duas vezes e descartar uma das execuções, alguma coisa externa terá sido alterada?

- Calcular `total - completed` → não.
- Criar uma variável local → não.
- Montar uma string → não.
- Alterar uma variável externa → sim.
- Enviar uma requisição → sim.
- Salvar no `localStorage` → sim.
- Modificar o DOM manualmente → sim.

### E quando a alteração foi solicitada pelo usuário?

Nesse caso, usamos um manipulador de evento:

```tsx
function EnrollmentButton() {
  function handleClick() {
    console.log('Matrícula solicitada')
  }

  return (
    <button onClick={handleClick}>
      Matricular-se
    </button>
  )
}
```

`onClick={handleClick}` passa a função para ser executada depois, quando houver um clique. Já `onClick={handleClick()}` a executaria durante a renderização.

```text
Renderização → calcula como a interface deve ficar
Evento       → realiza uma ação solicitada pelo usuário
```

Operações que precisam sincronizar o componente com algo externo, mas não são causadas diretamente por um clique, normalmente usam mecanismos como efeitos. Isso será aprofundado no tópico 3.

### Analogia

Pense na renderização como a elaboração de um orçamento.

O profissional pode consultar os valores recebidos, realizar cálculos, organizar os itens e produzir o documento final. Ele não deveria, durante a elaboração, cobrar o cartão do cliente, alterar o estoque, enviar o pedido ou modificar outro orçamento.

O orçamento apenas **descreve** o que deverá acontecer. A cobrança ou o envio são ações separadas. Da mesma maneira, o componente deve calcular o JSX. Alterações externas pertencem a eventos ou mecanismos específicos de sincronização.

> Renderizar é descrever a interface; não é executar as consequências da interface.

A documentação oficial define essa propriedade como pureza: componentes devem ser idempotentes, não produzir efeitos durante a renderização e não modificar valores não locais. [React: componentes e Hooks devem ser puros](https://react.dev/reference/rules/components-and-hooks-must-be-pure)
