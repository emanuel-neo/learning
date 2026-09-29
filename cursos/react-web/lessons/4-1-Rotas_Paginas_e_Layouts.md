---
module_number: 4
lesson_in_module: 1
lesson_number: 4-1
lesson_name: Rotas, páginas e layouts
captured_date: 2026-09-29
course: react-web
---

# Aula 4.1 — Rotas, páginas e layouts

## 1. Introdução

O **Tópico 4** transforma as telas isoladas do LMS em uma aplicação navegável. Nesta aula veremos rotas, páginas e layouts; na próxima, examinaremos como dividir as responsabilidades entre componentes.

Na aula 3.4, a tela de detalhes precisava lidar com carregamento e respostas antigas ao trocar de curso. Agora imagine que o aluno queira copiar o endereço do curso 20, atualizar o navegador e voltar depois. Se a seleção existir apenas em um estado local, esse endereço não identifica a tela desejada.

Uma **rota** liga um endereço a uma parte da interface. Isso permite abrir diretamente o catálogo, compartilhar um curso específico e usar os botões Voltar e Avançar do navegador.

**Resumo:** o endereço passa a representar onde o usuário está na aplicação.

## 2. Teoria

### Nível básico — Endereço, página e layout

Pense nestes endereços do LMS:

| Endereço | Página apresentada |
|---|---|
| `/courses` | Catálogo de cursos |
| `/courses/20` | Detalhes do curso 20 |
| `/enrollments` | Matrículas do aluno |

A **rota** é a regra que reconhece o endereço. A **página** representa a tela correspondente. O **layout** contém partes compartilhadas, como cabeçalho e navegação.

Por exemplo, catálogo e matrículas podem aparecer dentro do mesmo layout. Ao navegar, o conteúdo central muda; o cabeçalho permanece. Isso evita repetir a estrutura comum em cada página.

**Resumo:** a rota escolhe a tela; o layout fornece a estrutura em que ela aparece.

### Nível típico — Configurando a navegação

No modo declarativo do React Router, `BrowserRouter` acompanha o endereço do navegador, `Routes` reúne as regras e cada `Route` associa um caminho a um elemento React. A instalação atual usa o pacote `react-router`.

Um exemplo pequeno, supondo que as páginas já existam:

```tsx
import {
  BrowserRouter,
  Link,
  Outlet,
  Route,
  Routes,
} from "react-router";

function LmsLayout() {
  return (
    <>
      <header>
        <Link to="/courses">Cursos</Link>
        {" | "}
        <Link to="/enrollments">Minhas matrículas</Link>
      </header>

      <main>
        <Outlet />
      </main>
    </>
  );
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<LmsLayout />}>
          <Route path="/courses" element={<CourseCatalogPage />} />
          <Route path="/courses/:courseId" element={<CourseDetailsPage />} />
          <Route path="/enrollments" element={<EnrollmentsPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
```

O `LmsLayout` não tem um caminho próprio: ele envolve as páginas filhas sem acrescentar um trecho ao endereço. O `<Outlet />` marca o lugar onde a página correspondente aparece. Já `<Link>` oferece a navegação entre telas da aplicação.

Observe dois casos:

- Ao abrir `/courses`, o layout mostra `CourseCatalogPage` dentro de `<main>`.
- Ao abrir `/enrollments`, o mesmo layout mostra `EnrollmentsPage` naquele lugar.

O segmento `:courseId` é variável. Assim, `/courses/20` e `/courses/35` usam a mesma página, com valores diferentes para `courseId`. A página pode ler esse valor com `useParams`.

```tsx
import { useParams } from "react-router";

function CourseDetailsPage() {
  const { courseId } = useParams();

  if (!courseId) {
    return <p>Curso não informado.</p>;
  }

  return <CourseDetails courseId={courseId} />;
}
```

`courseId` vem do endereço como **texto**. Se a API ou o domínio exigir um número, a página deve convertê-lo e verificar se o valor é válido antes de usá-lo.

**Resumo:** uma rota dinâmica permite reutilizar a página de detalhes, mantendo a identidade do curso no endereço.

### Um passo mais difícil — Navegar também muda o contexto dos dados

Suponha que o aluno abra `/courses/20` e depois `/courses/35`. A mesma página de detalhes pode continuar em uso, agora com outro `courseId`. Portanto, a lógica que busca os dados deve acompanhar esse parâmetro; não se deve presumir que entrar em outro endereço sempre reinicia todo o componente.

Isso conecta a navegação à aula 3.4: se a consulta do curso 20 terminar após a do 35, ela continua sendo um **resultado obsoleto**. O endereço informa qual curso a tela deve representar; a consulta precisa respeitar essa identidade.

Há também uma decisão sobre o que merece uma rota. “Qual curso está aberto?” costuma merecer um endereço compartilhável. “O menu do cabeçalho está expandido?” geralmente é apenas um estado temporário da interface. A pergunta prática é: **faz sentido alguém copiar este endereço e chegar à mesma tela?**

**Ponto mais difícil — A rota representa a identidade da tela, mas não resolve sozinha o carregamento dos dados.** É como o endereço de uma sala: ele diz aonde ir; a sala ainda precisa mostrar o conteúdo certo quando você chega.

**Resumo:** ao mudar o parâmetro da rota, a página deve atualizar seus dados e preservar a proteção contra respostas antigas.

## 3. Casos especiais

- **Página inicial de um grupo:** uma rota `index` pode apresentar o conteúdo padrão no `<Outlet />` do pai, sem acrescentar outro trecho ao endereço.
- **Endereço desconhecido:** planeje uma página para caminhos que não correspondem às rotas do LMS; ela deve ajudar o usuário a voltar a uma tela conhecida.
- **Atualização direta do navegador:** numa aplicação de página única, o servidor de hospedagem precisa encaminhar endereços como `/courses/20` à entrada da aplicação. Caso contrário, navegar por um link dentro do app pode funcionar enquanto atualizar essa mesma URL retorna erro do servidor.
- **ID com formato válido, mas curso inexistente:** reconhecer `/courses/999` como rota não significa que o curso exista. A página ainda precisa lidar com a resposta da API.

**Resumo:** reconhecer um endereço, servir a aplicação e encontrar os dados solicitados são verificações diferentes.

## 4. Erros comuns

| Erro | Consequência | Ajuste |
|---|---|---|
| Guardar o curso selecionado só em `useState` quando ele define a página | Um link copiado não abre aquele curso | Coloque a identidade do curso na rota |
| Criar um layout pai sem `<Outlet />` | O cabeçalho aparece, mas a página filha não | Indique onde a página filha deve renderizar |
| Tratar `courseId` como número automaticamente | Validações e chamadas podem usar um valor incorreto | Converta e valide o parâmetro |
| Presumir que a mudança de rota cancela toda consulta anterior | Dados antigos podem aparecer na nova tela | Aplique a invalidação ou cancelamento estudados na aula 3.4 |
| Testar apenas cliques dentro do aplicativo | Uma URL aberta diretamente pode falhar na hospedagem | Teste também colar a URL e atualizar a página |

**Resumo:** a navegação precisa funcionar tanto pelo clique quanto pelo endereço aberto diretamente.

## 5. Boas práticas

Comece desenhando poucas URLs que representem telas reais do usuário: catálogo, detalhes e matrículas. Depois associe cada uma à sua página e identifique a estrutura que elas compartilham.

Use `<Link>` para navegação comum. Se um item da navegação precisar indicar visualmente que está ativo, `<NavLink>` oferece esse estado. Reserve a navegação por código para situações em que a aplicação precisa decidir o destino, como após uma ação concluída.

Por fim, verifique três trajetos para cada página importante: chegar por um link, abrir a URL diretamente e atualizar o navegador nela. Isso revela problemas distintos de rota, dados e hospedagem.

**Resumo:** bons endereços tornam as telas identificáveis e verificáveis.

## 6. Resumo da aula

Uma rota associa uma URL a uma página. O layout compartilha a estrutura entre páginas e usa `<Outlet />` para exibir a filha. Parâmetros como `:courseId` identificam o recurso exibido; quando mudam, os dados da página precisam acompanhar a nova identidade.

### Termos-chave

- **Rota:** regra que associa um caminho à interface. Use-a para definir qual tela aparece em cada endereço.
- **Página:** tela correspondente a uma rota. Use-a como ponto de entrada de uma área, como catálogo ou detalhes.
- **Layout:** estrutura compartilhada entre páginas. Use-o para manter cabeçalho e navegação comuns.
- **`Outlet`:** ponto em que uma rota filha é exibida. Use-o no layout que envolve páginas filhas.
- **Parâmetro de rota:** trecho variável do endereço, como `courseId`. Use-o para identificar o curso mostrado pela página.

## Continuidade

A aula foi marcada como concluída a pedido do estudante. Modelo mental, recall ativo, exercício, respostas e notas de revisão não foram apresentados e não foram adicionados ao snapshot.
