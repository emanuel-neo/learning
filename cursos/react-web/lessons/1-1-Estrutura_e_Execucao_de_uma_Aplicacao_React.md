---
module_number: 1
lesson_in_module: 1
lesson_number: 1-1
lesson_name: Estrutura e Execução de uma Aplicação React
captured_date: 2026-09-17
course: react-web
---

# Aula 1.1 — Estrutura e execução de uma aplicação React

## 1. Introdução

O primeiro tópico do curso constrói o modelo mental fundamental do React:

1. estrutura e execução da aplicação;
2. componentes, JSX e composição;
3. propriedades, eventos e comunicação;
4. renderização condicional, coleções e chaves.

Hoje estamos no primeiro ponto: entender o caminho percorrido entre os arquivos do projeto e a interface exibida no navegador.

Imagine que você entra em uma equipe e recebe um projeto React com dezenas de pastas. Alguém pede:

> “Execute a aplicação e descubra onde começa a tela do catálogo de cursos.”

Sem um modelo mental da estrutura, você pode até rodar comandos por tentativa e erro, mas terá dificuldade para responder:

- Qual arquivo realmente inicia a aplicação?
- O que roda no Node.js e o que roda no navegador?
- Como o HTML encontra o código React?
- Por que alterar um arquivo atualiza a tela?
- Qual é a diferença entre executar em desenvolvimento e gerar uma versão de produção?

Profissionais precisam dessa visão para navegar em projetos desconhecidos, diagnosticar erros de inicialização e distinguir problemas do React de problemas da ferramenta de construção.

Ao final desta aula, você deverá conseguir reconhecer a estrutura básica de uma aplicação React com TypeScript, seguir seu fluxo de inicialização e explicar os papéis de React, Vite, Node.js e navegador.

**Em uma frase:** antes de construir componentes, precisamos saber como a aplicação chega até o navegador.

---

## 2. Teoria

### Nível básico — React não executa o projeto sozinho

React é uma biblioteca para construir interfaces a partir de componentes. Ele descreve como a interface deve ser produzida, mas não fornece sozinho toda a infraestrutura de desenvolvimento.

Uma aplicação local normalmente envolve quatro participantes:

- **Node.js:** executa ferramentas de desenvolvimento no computador.
- **Gerenciador de pacotes:** instala dependências e executa comandos do projeto.
- **Vite:** prepara e entrega os arquivos durante o desenvolvimento e gera os arquivos de produção.
- **Navegador:** executa a aplicação final e exibe a interface.

Uma distinção essencial:

- Vite e seus comandos de desenvolvimento rodam usando Node.js.
- Os componentes interativos do React rodam no navegador em uma aplicação cliente tradicional.
- React não transforma o navegador em um servidor Node.js.

Para este curso, partiremos de uma aplicação cliente criada com Vite e TypeScript. Essa escolha permite enxergar os fundamentos sem antecipar os frameworks estudados posteriormente. A própria documentação do React indica ferramentas como Vite para aprender ou montar uma aplicação cliente a partir do zero; para novas aplicações reais, ela também recomenda avaliar frameworks que já integrem decisões como rotas e carregamento de dados. O antigo Create React App está descontinuado. Consulte [React: construir uma aplicação do zero](https://react.dev/learn/build-a-react-app-from-scratch) e [React: instalação](https://react.dev/learn/installation).

Um projeto didático pode ser criado assim:

```powershell
npm create vite@latest lms-web -- --template react-ts
cd lms-web
npm install
npm run dev
```

Na documentação consultada durante a aula, o Vite exige versões recentes do Node.js — `20.19+` ou `22.12+` — e recomenda atualizar caso o gerenciador indique incompatibilidade. Consulte [Vite: primeiros passos](https://vite.dev/guide/).

Esse comando não “instala o React globalmente”. Ele cria uma pasta com arquivos de projeto, registra dependências e oferece comandos locais.

**Recapitulando:** React descreve a interface; Node.js e Vite sustentam o ambiente que permite desenvolvê-la e entregá-la ao navegador.

### Nível típico — acompanhando o fluxo de inicialização

Uma estrutura inicial costuma se parecer com esta:

```text
lms-web/
├── public/
├── src/
│   ├── assets/
│   ├── App.css
│   ├── App.tsx
│   ├── index.css
│   └── main.tsx
├── index.html
├── package.json
├── tsconfig.json
└── vite.config.ts
```

Os nomes podem variar, mas as responsabilidades permanecem reconhecíveis.

#### `package.json`: contrato operacional do projeto

Esse arquivo registra metadados, dependências e scripts.

Uma versão simplificada seria:

```json
{
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "...",
    "react-dom": "..."
  },
  "devDependencies": {
    "typescript": "...",
    "vite": "..."
  }
}
```

Os três scripts representam operações diferentes:

- `npm run dev`: inicia o servidor de desenvolvimento.
- `npm run build`: produz arquivos otimizados para publicação.
- `npm run preview`: serve localmente o resultado da construção para inspeção.

`preview` não substitui um servidor de produção. Sua finalidade é conferir localmente o resultado já construído.

O arquivo de bloqueio, como `package-lock.json`, registra as versões efetivamente resolvidas. Ele ajuda diferentes máquinas e ambientes de integração a instalar uma árvore de dependências consistente.

#### `index.html`: entrada da página

Em um projeto Vite, `index.html` fica na raiz e funciona como entrada da aplicação. O Vite trata essa posição como parte intencional de seu modelo. Consulte [Vite: primeiros passos](https://vite.dev/guide/).

Uma versão reduzida poderia conter:

```html
<body>
  <div id="root"></div>
  <script type="module" src="/src/main.tsx"></script>
</body>
```

Há dois pontos importantes:

1. `<div id="root"></div>` é um recipiente HTML inicialmente vazio.
2. O módulo `/src/main.tsx` inicia o código da aplicação.

O HTML não “entende componentes React”. Ele apenas fornece o ponto de montagem e solicita o módulo que fará a conexão.

#### `main.tsx`: ponto de montagem do React

Um arquivo de entrada típico contém:

```tsx
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App.tsx'
import './index.css'

const container = document.getElementById('root')

if (!container) {
  throw new Error('Elemento raiz não encontrado')
}

createRoot(container).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
```

A sequência é:

1. o navegador carrega `index.html`;
2. o HTML solicita `main.tsx`;
3. o código encontra o elemento `#root`;
4. `createRoot` cria uma raiz React ligada a esse elemento;
5. React renderiza `<App />` dentro dela.

`react` fornece recursos como `StrictMode`. `react-dom/client` contém a integração responsável por renderizar React no DOM do navegador.

O `StrictMode` habilita verificações adicionais somente durante o desenvolvimento. Ele pode executar certas operações mais de uma vez para revelar componentes impuros e efeitos sem limpeza adequada; isso não significa que a aplicação de produção naturalmente fará tudo duas vezes. A recomendação oficial é utilizá-lo em aplicações novas. Consulte [React: StrictMode](https://react.dev/reference/react/StrictMode).

#### `App.tsx`: raiz da árvore de componentes

Uma versão mínima para nosso LMS poderia ser:

```tsx
export default function App() {
  return (
    <main>
      <h1>Plataforma de aprendizagem</h1>
      <p>Catálogo de cursos em preparação.</p>
    </main>
  )
}
```

`App` não é obrigatoriamente “a aplicação inteira em um arquivo”. Ele é o primeiro componente da árvore que será composta nas próximas aulas.

A cadeia completa fica assim:

```text
index.html
    solicita
main.tsx
    monta
App.tsx
    produz
DOM visível no navegador
```

#### Arquivos de configuração e recursos

- `tsconfig.json` define como o TypeScript deve verificar o código.
- `vite.config.ts` guarda personalizações do Vite; projetos pequenos podem precisar de pouca configuração.
- `src/assets/` costuma conter recursos importados pelo código e processados pela ferramenta.
- `public/` é usado para arquivos servidos como estão, quando essa é realmente a necessidade.
- Arquivos CSS importados entram no grafo de módulos da aplicação.

Não precisamos memorizar cada configuração agora. A habilidade profissional inicial é reconhecer responsabilidades e saber onde investigar.

**Recapitulando:** o fluxo principal é `index.html → main.tsx → App.tsx → interface`, apoiado pelas dependências e configurações do projeto.

### Um passo além — desenvolvimento não é produção

Ao executar:

```powershell
npm run dev
```

o Vite inicia um servidor de desenvolvimento. Ele atende os módulos conforme o navegador os solicita e consegue atualizar módulos modificados rapidamente por meio de substituição de módulo a quente, ou HMR. Consulte [Vite: por que usar Vite](https://vite.dev/guide/why).

Esse ambiente favorece velocidade e diagnóstico. Ele não é o artefato que normalmente se publica.

Ao executar:

```powershell
npm run build
```

o Vite percorre o grafo de importações a partir da entrada, transforma o código e gera arquivos preparados para distribuição, normalmente em `dist/`. Por padrão, `index.html` é também a entrada da construção de produção. Consulte [Vite: construção para produção](https://vite.dev/guide/build).

Podemos pensar nos dois modos assim:

| Desenvolvimento | Produção |
|---|---|
| Favorece feedback rápido | Favorece entrega eficiente |
| Mantém servidor e ferramentas de diagnóstico | Gera arquivos distribuíveis |
| Atualiza módulos durante a edição | Agrupa, transforma e otimiza recursos |
| Executado com `npm run dev` | Gerado com `npm run build` |

Uma aplicação funcionar no servidor de desenvolvimento não prova automaticamente que a construção de produção funciona. Importações com capitalização incorreta, configurações ambientais e caminhos de recursos podem se comportar de maneira diferente quando construídos ou executados em outro sistema operacional.

#### O limite de responsabilidade

Considere um erro em que a tela fica branca:

- Se `npm run dev` nem inicia, investigue Node.js, dependências, scripts ou configuração do Vite.
- Se o servidor inicia, mas `main.tsx` não é carregado, investigue a entrada declarada no HTML e erros de transformação.
- Se `main.tsx` executa, mas não encontra `#root`, investigue o contrato entre HTML e código.
- Se React é montado, mas `App` falha, investigue a árvore de componentes.
- Se só a construção falha, investigue o caminho específico de produção.

O ganho não está apenas em conhecer arquivos; está em reduzir a área de investigação.

### Ponto mais difícil

**Separar o ambiente de desenvolvimento da aplicação executada.**

Em termos simples: o Node.js e o Vite preparam e entregam o código, enquanto o navegador executa a interface React cliente.

É como uma cozinha de restaurante: a cozinha prepara o prato, mas não viaja com ele até a mesa. Da mesma forma, o servidor de desenvolvimento prepara e entrega os módulos, mas isso não significa que o código da interface esteja rodando dentro do Node.js.

**Recapitulando:** saber onde cada parte executa permite diagnosticar falhas pela camada correta.

---

## 3. Casos-limite

### Aplicação React dentro de um sistema existente

React não precisa controlar a página inteira. Um sistema já existente pode fornecer um elemento como:

```html
<nav id="learning-navigation"></nav>
```

E uma raiz React pode ser montada apenas nesse ponto. A documentação oficial descreve essa adoção gradual para páginas existentes. Consulte [React: adicionar React a um projeto existente](https://react.dev/learn/add-react-to-an-existing-project).

### Mais de uma raiz

Uma página pode possuir múltiplas raízes React independentes. Isso aparece em migrações graduais, embora uma aplicação React cliente convencional geralmente use uma raiz principal.

### Aplicações com framework

Em frameworks React, talvez você não veja um `main.tsx` chamando `createRoot`, pois o framework controla essa etapa. O princípio continua existindo, mas a infraestrutura o abstrai.

### Arquivo ausente ou elemento incorreto

Se o HTML contém `id="app"` e o código procura `id="root"`, não existe ponto de montagem correspondente. Uma asserção TypeScript pode esconder o problema do verificador, mas não criar o elemento em tempo de execução.

**Recapitulando:** a estrutura pode variar, mas sempre existe algum mecanismo que conecta uma entrada, uma raiz React e uma região da página.

---

## 4. Erros comuns

### Confundir React com Vite

React constrói interfaces. Vite oferece infraestrutura de desenvolvimento e construção. Um erro de porta ocupada pertence ao servidor; um erro ao renderizar JSX pertence à aplicação.

### Usar Create React App em material novo

Tutoriais antigos ainda ensinam `create-react-app`, mas a ferramenta foi oficialmente descontinuada. Para este curso, usamos Vite para manter a estrutura explícita e atual. Consulte [React: descontinuação do Create React App](https://react.dev/blog/2025/02/14/sunsetting-create-react-app).

### Editar `node_modules`

Essa pasta contém dependências instaladas e pode ser recriada. Alterações diretas nela não são uma forma sustentável de modificar a aplicação.

### Ignorar o diretório atual do terminal

Scripts são resolvidos a partir do projeto atual. Executar `npm run dev` fora da pasta que contém o `package.json` correto provoca erros ou inicia outro projeto.

### Achar que `npm run dev` valida a entrega

O servidor local confirma o fluxo de desenvolvimento. A entrega exige ao menos validar `npm run build` e, quando apropriado, inspecionar o resultado com `npm run preview`.

### Ocultar a possibilidade de `null` sem verificar

Isto apenas silencia o TypeScript:

```tsx
document.getElementById('root')!
```

Se o elemento não existir, o erro continuará ocorrendo em execução. Uma verificação explícita produz uma falha mais clara.

**Recapitulando:** a maioria dos erros iniciais vem da confusão entre camadas ou de contratos implícitos entre arquivos.

---

## 5. Boas práticas

- Leia primeiro os scripts do `package.json`; eles são a porta de entrada operacional do projeto.
- Use uma versão do Node.js compatível e padronize-a na equipe.
- Mantenha `main.tsx` pequeno: sua responsabilidade principal é inicializar a aplicação.
- Trate `App.tsx` como raiz de composição, não como depósito de toda a interface.
- Preserve o `StrictMode` durante o desenvolvimento, corrigindo os comportamentos que suas verificações revelarem.
- Não versione `node_modules`; versione o manifesto e o arquivo de bloqueio.
- Execute a construção periodicamente, não apenas na véspera da entrega.
- Ao diagnosticar uma falha, siga o fluxo na ordem: comando → servidor → HTML → entrada → raiz → componente.
- Não adicione configuração antecipadamente. Personalize o Vite ou o TypeScript quando houver uma necessidade concreta.

**Recapitulando:** uma boa estrutura torna o caminho de execução previsível e cada falha mais fácil de localizar.

---

## 6. Resumo da aula

- React é responsável pela interface, mas depende de uma infraestrutura para desenvolvimento e entrega.
- Node.js executa as ferramentas locais; o navegador executa a aplicação React cliente.
- `package.json` declara dependências e comandos.
- `index.html` fornece o elemento raiz e carrega o módulo inicial.
- `main.tsx` liga o React ao DOM e renderiza `App`.
- `App.tsx` inicia a árvore de componentes.
- `npm run dev`, `npm run build` e `npm run preview` representam etapas diferentes.
- O melhor caminho de diagnóstico acompanha a própria inicialização da aplicação.

### Termos-chave

- **React:** biblioteca que representa interfaces como árvores de componentes. É usada para declarar o que deve aparecer e como a interface reage a mudanças.
- **Node.js:** ambiente que executa as ferramentas de desenvolvimento fora do navegador. É usado por comandos como instalação e construção.
- **Vite:** ferramenta responsável pelo servidor de desenvolvimento e pela construção dos artefatos distribuíveis. É usada para transformar, servir e agrupar os módulos do projeto.
- **Ponto de entrada:** primeiro recurso a partir do qual a aplicação é carregada. No fluxo estudado, o HTML conduz a `main.tsx`.
- **Raiz React:** conexão entre uma árvore React e um elemento do DOM. É criada por `createRoot`.
- **DOM:** representação da página mantida pelo navegador. React atualiza essa estrutura para refletir a interface.
- **Grafo de módulos:** rede formada pelos arquivos e suas importações. A ferramenta o percorre para servir ou construir a aplicação.
- **HMR:** atualização de módulos durante o desenvolvimento sem reconstruir toda a aplicação. É usada para acelerar o ciclo de edição e feedback.
- **Construção de produção:** transformação do código-fonte em arquivos preparados para distribuição. É gerada pelo script `build`.
- **Strict Mode:** conjunto de verificações adicionais executadas durante o desenvolvimento. É usado para revelar determinados problemas antecipadamente.

---

## Simplificação do ponto mais difícil

Pense em uma peça de teatro:

- **Node.js e Vite são os bastidores:** preparam o cenário, organizam os recursos e permitem ajustes rápidos durante os ensaios.
- **O navegador é o palco:** é nele que o público realmente vê a apresentação.
- **React organiza a apresentação:** determina quais elementos aparecem no palco e como eles mudam.

Quando você executa:

```powershell
npm run dev
```

o Node.js inicia o Vite. O Vite entrega os arquivos ao navegador, mas a interface React é executada pelo navegador.

```text
Node.js executa Vite
        ↓
Vite entrega os arquivos
        ↓
Navegador executa React
        ↓
A interface aparece
```

Quando você executa:

```powershell
npm run build
```

o Vite prepara o “pacote final” da aplicação. O servidor de desenvolvimento não faz parte desse pacote: ele era uma ferramenta usada nos bastidores.

A pergunta prática para identificar o ambiente é:

> Este código está preparando a aplicação ou está produzindo a interface?

- Instalar dependências e executar Vite → Node.js.
- Procurar `document.getElementById('root')` → navegador.
- Renderizar `<App />` → React atuando no navegador.
- Gerar a pasta `dist` → Vite executado pelo Node.js.

**Ideia central:** Node.js e Vite ajudam a desenvolver a aplicação; o navegador executa a interface React entregue ao usuário.
