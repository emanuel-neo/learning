---
module_number: 3
lesson_in_module: 4
lesson_number: 3-4
lesson_name: Carregamento, falha, cancelamento e concorrência
captured_date: 2026-09-25
course: react-web
---

# Aula 3.4 — Carregamento, falha, cancelamento e concorrência

## 1. Introdução

Na aula 3.3, vimos que a limpeza de um efeito pode impedir que uma resposta antiga atualize o componente. Agora vamos completar esse fluxo: o que a tela mostra enquanto espera, o que acontece quando a consulta falha e como lidar com duas consultas que terminam fora de ordem.

Imagine o aluno abrindo o curso 10 no LMS e, logo depois, escolhendo o curso 20. A consulta do curso 20 termina primeiro. Se a do curso 10 terminar depois e substituir os dados na tela, o título exibido já não corresponde à seleção do aluno. Para evitar isso, precisamos representar o estado da consulta e garantir que somente a solicitação ainda válida possa atualizar a interface.

**Resumo:** uma consulta precisa informar seu estado à tela e impedir que resultados antigos tomem o lugar do resultado atual.

## 2. Teoria

### Nível básico — A consulta tem estados visíveis

Uma consulta não produz imediatamente um curso. Ela começa em **carregamento** e termina em **sucesso** ou **falha**. Esses estados orientam a interface:

| Estado | O que a tela pode mostrar |
|---|---|
| Carregando | “Carregando curso…” |
| Sucesso | Dados do curso |
| Falha | Mensagem de erro e opção de tentar novamente |

Uma forma de representar isso em TypeScript é usar um tipo em que cada estado possui apenas os dados que fazem sentido para ele:

```tsx
type CourseRequest =
  | { status: "loading" }
  | { status: "success"; course: Course }
  | { status: "error"; message: string };
```

Ao verificar `status === "success"`, o TypeScript sabe que `course` está disponível. Isso evita combinações confusas, como `loading === true` junto de um erro e dados de outro curso.

**Resumo:** o estado da consulta deve deixar claro o que a interface pode apresentar em cada momento.

### Nível típico — Duas situações do LMS

**Primeira abertura:** o aluno entra nos detalhes de um curso. A tela mostra carregamento; quando a API responde, mostra o curso ou uma falha. Uma resposta HTTP de erro precisa ser tratada explicitamente: `fetch` não rejeita a Promise apenas porque recebeu, por exemplo, um status 404.

**Troca rápida de curso:** o aluno seleciona o curso 10 e depois o 20. A resposta do 10 já não interessa à tela, mesmo que chegue com sucesso. Na aula anterior, usamos uma variável local para ignorá-la. Podemos também pedir o cancelamento da operação com `AbortController`, passando seu `signal` ao `fetch`.

O exemplo abaixo reúne os dois cuidados. Ele pressupõe que `Course` é o tipo do curso e que a resposta da API foi validada conforme discutido na aula 3.1.

```tsx
useEffect(() => {
  const controller = new AbortController();
  let active = true;

  async function loadCourse() {
    setRequest({ status: "loading" });

    try {
      const response = await fetch(`/api/courses/${courseId}`, {
        signal: controller.signal,
      });

      if (!response.ok) {
        throw new Error(`Falha HTTP: ${response.status}`);
      }

      const course: Course = await response.json();

      if (active) {
        setRequest({ status: "success", course });
      }
    } catch (error) {
      if (!active) return;

      setRequest({
        status: "error",
        message: "Não foi possível carregar o curso.",
      });
    }
  }

  void loadCourse();

  return () => {
    active = false;
    controller.abort();
  };
}, [courseId]);
```

Quando `courseId` muda, a limpeza marca aquela execução como inativa e solicita o cancelamento. A nova execução começa seu próprio carregamento. O teste `active` continua útil porque expressa a regra da interface: **uma execução antiga não pode alterar o estado atual**, inclusive se houver processamento assíncrono além do `fetch`.

**Resumo:** cancelar uma solicitação e impedir uma atualização obsoleta são cuidados relacionados, mas têm funções diferentes.

### Um passo mais difícil — Nem toda concorrência significa “a última resposta vence”

Suponha que o aluno selecione o curso 10 e, depois, o 20:

1. Começa a consulta do curso 10.
2. Começa a consulta do curso 20.
3. Chega a resposta do curso 20.
4. Chega a resposta do curso 10.

A resposta **mais recente no relógio** é a do curso 10, mas ela pertence à **seleção anterior**. A regra correta para esta tela é: só a consulta associada ao curso atualmente selecionado pode apresentar dados ou erro. Também por isso o `catch` verifica `active`: uma falha antiga não deve substituir o sucesso do curso atual.

Há outra decisão de interface: ao trocar de curso, mostramos carregamento no exemplo, em vez de continuar exibindo os dados anteriores como se fossem do novo curso. Manter os dados anteriores pode ser uma escolha deliberada, mas a tela precisa sinalizar claramente que eles pertencem à seleção anterior.

**Ponto mais difícil — O resultado válido depende do contexto, não da ordem de chegada.** Pense em duas encomendas para endereços diferentes: a que chegou por último não passa a pertencer ao endereço que está selecionado agora.

**Resumo:** compare cada resultado com a solicitação que o originou; a ordem em que as respostas chegam não define qual delas pertence à tela atual.

## 3. Casos especiais

- **Cancelamento não é falha para o usuário.** Ao abortar um `fetch`, a operação pode rejeitar com `AbortError`. Na troca de curso, isso é esperado; não devemos mostrar “Não foi possível carregar” por causa da limpeza. No exemplo, `active` já foi marcado como falso antes de chamar `abort()`.
- **Cancelar no navegador não desfaz trabalho concluído no servidor.** O cancelamento controla aquela operação do cliente; não deve ser interpretado como reversão de uma alteração que o servidor já efetuou.
- **A falha pode ocorrer depois da resposta HTTP.** Ler o corpo da resposta também é uma etapa assíncrona e pode falhar; por isso está dentro do `try`. Um abortamento durante a leitura do corpo também pode resultar em `AbortError`.
- **Duas consultas para o mesmo ID ainda podem disputar a tela.** Um botão de atualizar pode iniciar uma nova consulta do curso 20 enquanto outra do curso 20 continua pendente. Comparar apenas o ID não distingue essas duas tentativas; nesse caso, cada tentativa precisa ser invalidada ou identificada separadamente.

**Resumo:** trate cancelamento, falha real e resultado obsoleto como situações distintas.

## 4. Erros comuns

| Erro | Consequência | Ajuste |
|---|---|---|
| Guardar `course`, `loading` e `error` sem definir combinações válidas | A tela pode mostrar dados e erro incompatíveis | Modele os estados possíveis de modo explícito |
| Considerar qualquer resposta do `fetch` um sucesso | Um HTTP 404 pode seguir para a leitura do corpo | Verifique `response.ok` |
| Proteger apenas `setCourse` | Uma falha antiga ainda pode sobrescrever o estado atual | Proteja também erro e encerramento do carregamento |
| Tratar um abortamento esperado como erro visível | A troca normal de curso mostra uma mensagem falsa de falha | Ignore o resultado da execução invalidada |
| Achar que `abort()` sozinho resolve toda disputa | Outra etapa assíncrona pode terminar depois | Mantenha a regra de validade do resultado |

**Resumo:** a proteção contra respostas antigas precisa abranger todos os caminhos que alteram a interface.

## 5. Boas práticas

Comece definindo o que a tela deve mostrar em carregamento, sucesso e falha. Depois associe cada solicitação ao contexto que a iniciou. Na limpeza do efeito, invalide essa solicitação e peça seu cancelamento quando a ferramenta utilizada oferecer esse recurso. Finalmente, confira se **sucesso e falha** respeitam a mesma regra de validade.

Para uma nova consulta do mesmo curso iniciada por um clique em “Atualizar”, o evento pode iniciar a operação diretamente, como discutimos na aula 3.2. O critério de proteção continua igual: uma tentativa anterior não deve sobrescrever a tentativa que a tela considera atual.

**Resumo:** organize primeiro os estados da tela e aplique a regra de validade em todos os resultados da consulta.

## 6. Resumo da aula

Uma consulta de API precisa representar carregamento, sucesso e falha. Quando o contexto muda ou uma nova tentativa substitui a anterior, respostas antigas não devem alterar a tela. `AbortController` solicita o cancelamento de operações compatíveis; a invalidação do resultado garante que uma execução antiga não atualize o estado.

### Termos-chave

| Termo | Definição e uso |
|---|---|
| Estado da consulta | Situação atual da operação; permite mostrar carregamento, dados ou erro corretamente. |
| `AbortController` | Objeto usado para solicitar o cancelamento; seu `signal` pode ser passado ao `fetch`. |
| Resultado obsoleto | Resposta de uma solicitação que deixou de representar o contexto atual; deve ser ignorada. |
| Concorrência entre consultas | Existência de solicitações pendentes ao mesmo tempo; exige uma regra sobre qual resultado pode atualizar a tela. |

## Esclarecimento posterior — Quem oferece o cancelamento?

Quem precisa oferecer cancelamento é a ferramenta que faz a requisição no cliente, como `fetch` ou Axios; o endpoint do LMS não precisa oferecer uma rota especial para isso.

| Cliente HTTP | Como solicitar o cancelamento |
|---|---|
| `fetch` | Passar `signal` de um `AbortController` e chamar `abort()`. |
| Axios | Passar `signal` e chamar `abort()` nas versões que oferecem esse recurso. |
| `XMLHttpRequest` | Chamar seu método `abort()`. |
| Função própria, como `getCourse(id)` | Depende de como foi escrita. Se não receber um `signal` nem expuser outra forma de cancelar, quem a chama não consegue solicitar o cancelamento diretamente. |

Para saber, consulte a assinatura e a documentação da **função que você está chamando**. No caso de uma função própria, siga-a até o cliente HTTP usado internamente e veja se ela repassa o sinal. Por exemplo, `getCourse(id, signal)` só permite cancelar de fato se passar esse `signal` ao `fetch` ou a outro cliente compatível.

Mesmo com cancelamento, **não presuma que o servidor interrompeu o trabalho**: ele pode já ter recebido e processado a requisição. Para a tela React, a garantia essencial continua sendo ignorar qualquer resultado da solicitação que deixou de ser atual.

## Continuidade

A aula foi marcada como concluída a pedido do estudante. Modelo mental, recall ativo, exercício, respostas e notas de revisão não foram apresentados e não foram adicionados ao snapshot.
