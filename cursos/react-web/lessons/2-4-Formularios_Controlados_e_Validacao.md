---
module_number: 2
lesson_in_module: 4
lesson_number: 2-4
lesson_name: Formulários Controlados e Validação
captured_date: 2026-09-20
course: react-web
---

# Aula 2.4 — Formulários controlados e validação

**Duração estimada:** 45–60 minutos.  
**Objetivo:** construir um formulário tipado e interativo em que o React controla os valores, aplica validações e decide quando os dados podem ser enviados.

## 1. Introdução

Na aula anterior, estudamos as regras dos Hooks e a diferença entre `useState` e `useRef`. Agora aplicamos esses conhecimentos a um formulário de matrícula em uma plataforma LMS. O aluno informa nome, e-mail e curso. Precisamos armazenar os valores, validar campos obrigatórios e formato do e-mail, apresentar erros e impedir o envio de dados inválidos. Formulários controlados permitem manter a interface sincronizada com os dados da aplicação.

**Resumo:** o formulário precisa de uma fonte de verdade consistente para os valores exibidos e enviados.

## 2. Teoria

### 2.1. O que é um formulário controlado?

Em HTML tradicional, o navegador mantém o valor digitado no elemento. Em um formulário controlado, o estado do React determina o valor exibido e `onChange` atualiza esse estado.

```tsx
import { useState } from "react";

function EnrollmentForm() {
  const [name, setName] = useState("");

  return (
    <input
      type="text"
      value={name}
      onChange={(event) => {
        setName(event.target.value);
      }}
    />
  );
}
```

O estado começa como string vazia; `value={name}` determina o texto exibido; `event.target.value` obtém o novo texto; `setName` solicita uma atualização de estado e o React renderiza o valor atualizado. Em uma demonstração interativa, o texto exibido como estado e a contagem de caracteres acompanharam a digitação.

### 2.2. Controlado versus não controlado

```tsx
// Controlado: React mantém o valor no estado.
const [email, setEmail] = useState("");
<input value={email} onChange={(event) => setEmail(event.target.value)} />;

// Não controlado: o elemento mantém o valor; a aplicação consulta quando necessário.
const emailRef = useRef<HTMLInputElement>(null);
<input ref={emailRef} />;
const emailValue = emailRef.current?.value;
```

O campo não controlado pode ser suficiente para ler um valor apenas no envio. O controlado facilita atualizar prévias, apresentar mensagens e habilitar ações conforme a digitação. No formulário de matrícula, a abordagem controlada permite acompanhar e validar os dados.

### 2.3. Controlando vários campos com TypeScript

```tsx
import { useState } from "react";

type EnrollmentFormData = {
  name: string;
  email: string;
};

function EnrollmentForm() {
  const [form, setForm] = useState<EnrollmentFormData>({
    name: "",
    email: "",
  });

  function updateName(value: string) {
    setForm((current) => ({ ...current, name: value }));
  }

  function updateEmail(value: string) {
    setForm((current) => ({ ...current, email: value }));
  }

  return (
    <form>
      <input
        value={form.name}
        onChange={(event) => updateName(event.target.value)}
      />
      <input
        type="email"
        value={form.email}
        onChange={(event) => updateEmail(event.target.value)}
      />
    </form>
  );
}
```

O tipo descreve o contrato dos dados. O operador spread preserva os campos não alterados, pois atualizar um objeto com `useState` substitui o objeto anterior. A forma funcional de `setForm` calcula o próximo estado a partir do anterior. Não mutar diretamente: `form.name = "Andrey"` não solicita uma atualização de estado ao React.

**Resumo:** use estados separados ou um objeto conforme a responsabilidade do formulário, mantendo atualizações imutáveis e previsíveis.

### 2.4. Validação dos campos

O preenchimento não garante validade. Uma função pura pode receber os dados e devolver mensagens de erro:

```tsx
type EnrollmentFormData = {
  name: string;
  email: string;
};

type EnrollmentFormErrors = {
  name?: string;
  email?: string;
};

function validateEnrollment(
  form: EnrollmentFormData
): EnrollmentFormErrors {
  const errors: EnrollmentFormErrors = {};

  if (!form.name.trim()) {
    errors.name = "Informe seu nome.";
  }

  if (!form.email.trim()) {
    errors.email = "Informe seu e-mail.";
  } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
    errors.email = "Informe um e-mail válido.";
  }

  return errors;
}
```

Um objeto vazio significa que nenhuma regra falhou. A expressão regular verifica apenas o formato básico do endereço, não sua existência. A função não depende de React, o que facilita reutilização e testes.

No envio:

```tsx
const [errors, setErrors] = useState<EnrollmentFormErrors>({});

function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
  event.preventDefault();

  const validationErrors = validateEnrollment(form);
  setErrors(validationErrors);

  if (Object.keys(validationErrors).length > 0) {
    return;
  }

  // Os dados passaram pela validação local.
}
```

`preventDefault` impede o envio/navegação padrão do navegador. A decisão usa `validationErrors`, resultado local atual, e não `errors` logo após `setErrors`, pois a atualização de estado não altera imediatamente os valores da renderização corrente.

### 2.5. Quando validar?

- **Durante a digitação (`onChange`):** feedback imediato, como requisitos de senha.
- **Ao sair do campo (`onBlur`):** evita apresentar erros antes de terminar o preenchimento.
- **Ao enviar (`onSubmit`):** verifica todos os campos antes de continuar.

É possível combinar estratégias: apresentar o erro após o primeiro `onBlur` e atualizá-lo nas alterações posteriores. Mesmo com validação antecipada, execute novamente as regras no envio para decidir com os dados atuais.

### 2.6. Exemplo interativo: formulário de matrícula

A demonstração da aula apresentou nome, e-mail e seleção de curso (React Web, Go Backend ou TypeScript), com estado atualizado conforme a interação, validação local ao acionar “Validar matrícula”, mensagens próximas aos campos e confirmação quando todos os dados estavam válidos. A demonstração não enviou dados nem persistiu matrícula no servidor.

### 2.7. Ponto mais difícil: estado do formulário versus estado de validação

O valor do campo e a mensagem de erro representam informações diferentes. Se o usuário corrige um e-mail após receber uma mensagem de erro, atualizar o campo não atualiza automaticamente o resultado da validação anterior. É preciso revalidar no momento apropriado ou derivar o erro dos valores atuais, conforme a estratégia escolhida.

**Analogia:** corrigir uma informação em um formulário de papel não apaga automaticamente a observação do revisor; é preciso revisar novamente.

**Resumo:** os valores atuais e os resultados de validação precisam permanecer coerentes durante a interação.

## 3. Casos especiais

### 3.1. Valores `undefined` e `null`

Inicialize campos de texto controlados com string vazia. Começar com `undefined` e depois fornecer string pode alternar inesperadamente entre modos não controlado e controlado.

```tsx
const [name, setName] = useState("");
<input value={name} onChange={(event) => setName(event.target.value)} />;
```

### 3.2. Campos numéricos

`event.target.value` retorna string mesmo em `type="number"`. Manter a string durante a edição e converter quando necessário permite representar o campo vazio sem confundi-lo com um número válido.

```tsx
const [duration, setDuration] = useState("");
<input
  type="number"
  value={duration}
  onChange={(event) => setDuration(event.target.value)}
/>;
```

### 3.3. Frontend e backend

A validação no React melhora a experiência do usuário, mas uma requisição pode ser enviada diretamente à API. As regras necessárias para aceitar uma matrícula também precisam ser verificadas no backend.

**Resumo:** considere tipos e valores vazios e não confunda validação da interface com garantia de integridade dos dados.

## 4. Erros comuns

| Erro | Consequência |
|---|---|
| `value` sem `onChange` em campo editável | O usuário não consegue alterar normalmente o valor. |
| Mutar diretamente o objeto de estado | O React não recebe uma solicitação adequada de atualização. |
| Consultar `errors` imediatamente após `setErrors` | A decisão pode utilizar o resultado da renderização anterior. |
| Mostrar erros antes de qualquer interação | A interface pode apresentar mensagens prematuras. |
| Validar apenas no navegador | A API pode receber dados inválidos por outros meios. |

**Resumo:** evite inconsistências entre valor exibido, estado armazenado e resultado da validação.

## 5. Boas práticas

Para formulários pequenos, comece com recursos nativos do React. Tipar os dados e manter validações em funções independentes dos componentes facilita a manutenção. Não armazene informações redundantes que possam ser derivadas. Apresente erros próximos dos campos e associe rótulos aos inputs. Valide antes de enviar e aplique as regras de aceitação também no backend.

**Resumo:** separe dados informados, regras de validação e decisão de envio.

## 6. Resumo da aula

Um formulário controlado usa o estado do React para determinar os valores exibidos. `onChange` atualiza os valores; uma função de validação identifica erros; `onSubmit` verifica os dados antes de continuar. Valores e mensagens de erro são informações distintas.

### Termos-chave

| Termo | Definição e uso |
|---|---|
| Formulário controlado | Campo cujo valor é determinado pelo estado do React; facilita sincronizar interface e dados. |
| `value` | Propriedade que determina o valor exibido por um campo controlado. |
| `onChange` | Evento usado para capturar alterações do usuário e atualizar o estado. |
| Validação | Verificação dos dados de acordo com regras estabelecidas antes do envio. |
| `onSubmit` | Evento que trata a tentativa de envio do formulário. |
| `preventDefault` | Impede a ação padrão associada ao evento, como a navegação do envio HTML. |
| Estado de erros | Representa problemas encontrados em uma execução da validação e permite apresentá-los ao usuário. |

## 7. Continuidade da aula

A aula foi marcada como concluída a pedido do estudante. O modelo mental, as perguntas de recall ativo, o exercício, as respectivas respostas e as notas de revisão não foram apresentados na conversa e, por isso, não foram adicionados a este snapshot.
