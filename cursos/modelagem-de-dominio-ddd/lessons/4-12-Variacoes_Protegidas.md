---
module_number: 4
lesson_in_module: 12
lesson_number: 4-12
lesson_name: Variações Protegidas
captured_date: 2026-07-10
course: modelagem-de-dominio-ddd
---

# Módulo 4 — Análise Orientada a Objetos (OOA)
## Aula 12: Variações Protegidas (Protected Variations)

**Progresso:** 36/129 aulas · Módulo 4 (última aula do módulo)  
**Objetivo:** projetar para mudança usando variações protegidas.

---

## 1. Introdução

Nas aulas anteriores do Módulo 4, você construiu um conjunto de ferramentas para distribuir responsabilidades e reduzir acoplamento: **Especialista em Informação**, **Baixo Acoplamento**, **Alta Coesão**, **Polimorfismo**, **Fabricação Pura** e **Indireção**.

A aula de Indireção terminou com uma pista importante: o domínio deve depender de **contratos estáveis**, não de implementações concretas. Mas *por quê*? E *onde* exatamente aplicar isso?

A heurística **Variações Protegidas** (Protected Variations) responde:

> **Identifique os pontos de instabilidade previstos e crie uma interface estável ao redor deles, de modo que as variações não impactem o restante do sistema.**

Imagine um sistema de reservas de hotel. Hoje ele envia confirmação por e-mail. Amanhã, o negócio quer adicionar SMS, WhatsApp e push notification. Se o `Reserva` ou o `ConfirmarReservaController` chamam diretamente `ServicoEmailSmtp`, cada novo canal exige alterar código que já funciona — e que não deveria saber *como* a notificação é enviada.

Variações Protegidas diz: encontre o ponto que **vai mudar** (o canal de notificação), defina um contrato estável (`NotificadorReserva`) e deixe cada implementação concreta do outro lado da fronteira. O domínio permanece intacto quando o negócio adiciona um canal novo.

Isso importa porque software de domínio vive em ambientes que mudam — regras de negócio evoluem, integrações são trocadas, regulamentações aparecem. Um modelo que não antecipa *onde* a mudança vai acontecer vira um emaranhado de `if/switch` e dependências frágeis. Variações Protegidas é a heurística que fecha o Módulo 4: ela transforma todas as outras (indireção, polimorfismo, baixo acoplamento) em uma **estratégia consciente de design para mudança**.

Você vai usar isso ao modelar integrações externas (pagamento, frete, notificação), regras que variam por contexto, persistência, e qualquer ponto onde o especialista de domínio diga: *"isso pode mudar no futuro"*.

---

## 2. Teoria

### O que é Variações Protegidas?

É a heurística GRASP que diz:

> **Identifique os elementos que provavelmente mudarão. Crie uma interface estável que os encapsule. Todos os outros elementos do sistema devem depender dessa interface, não das implementações concretas.**

A palavra-chave é **proteger**: o restante do modelo fica **protegido** das mudanças que ocorrem em pontos instáveis.

### A analogia da tomada elétrica

Pense na tomada da parede:

```
❌ Sem variações protegidas:
   Cada aparelho tem fio soldado direto na fiação da casa.
   Trocar um aparelho = mexer na fiação inteira.

✅ Com variações protegidas:
   A tomada (interface estável) é o ponto de conexão.
   Qualquer aparelho (implementação) se conecta à mesma tomada.
   Trocar aparelho = plugar outro, sem mexer na fiação.
```

A **tomada** não sabe se vai receber um ventilador, uma lâmpada ou um carregador. Ela define um **contrato estável** (formato, voltagem, pinos). As **variações** (cada aparelho) ficam do outro lado.

### Ponto de variação vs. ponto de estabilidade

| Conceito | O que é | Exemplo |
|---|---|---|
| **Ponto de variação** | Onde a mudança é esperada | Canal de notificação, gateway de pagamento, cálculo de frete |
| **Ponto de estabilidade** | O que não deve mudar quando a variação muda | Regra de negócio de confirmar reserva, invariantes do pedido |
| **Interface estável** | O contrato que separa os dois | `NotificadorReserva`, `ProcessadorPagamento`, `CalculadorFrete` |

O objetivo não é tornar *tudo* flexível — é **isolar** a instabilidade onde ela realmente existe.

### Como Variações Protegidas se conecta às outras heurísticas

```
Variações Protegidas (estratégia)
    ├── Indireção (mecanismo: intermediário entre colaboradores)
    ├── Polimorfismo (mecanismo: variação por tipo/subtipo)
    ├── Baixo Acoplamento (resultado: menos dependências diretas)
    ├── Alta Coesão (resultado: cada implementação coesa em seu propósito)
    └── Fabricação Pura (ferramenta: classe artificial para encapsular variação técnica)
```

Variações Protegidas é a heurística de **nível mais alto** do Módulo 4. As outras são os **mecanismos** que você usa para aplicá-la.

### O processo em 4 passos

1. **Identificar** o que provavelmente vai mudar (pergunte ao especialista de domínio, observe integrações, regras regionais, regulamentações).
2. **Definir** um contrato estável que capture *o que* precisa ser feito, sem dizer *como*.
3. **Encapsular** cada variação concreta atrás desse contrato (implementações, adaptadores).
4. **Fazer o restante depender do contrato**, nunca da implementação.

### O que vai numa interface estável?

Uma boa interface estável:

- Expressa **intenção de domínio** ou **capacidade necessária** ("notificar confirmação", "processar pagamento").
- É **mínima** — apenas o que o consumidor precisa saber.
- **Não vaza detalhes** de implementação (sem tipos de banco, protocolos HTTP, bibliotecas).
- Permanece **estável** mesmo quando implementações são adicionadas ou trocadas.

---

## 3. Exemplos simples

### Exemplo 1 — Notificação de reserva (conceitual)

**Situação:** ao confirmar uma reserva, o sistema deve notificar o hóspede. Hoje é e-mail; amanhã pode ser SMS ou WhatsApp.

**Sem variações protegidas:**

```
ConfirmarReservaController
    → chama ServicoEmailSmtp.enviar(reserva)
    (controller conhece SMTP, formato de e-mail, servidor...)
```

**Com variações protegidas:**

```
ConfirmarReservaController
    → chama NotificadorReserva.notificar(reserva)   ← contrato estável

Implementações (pontos de variação):
    EmailNotificador implements NotificadorReserva
    SmsNotificador implements NotificadorReserva
    WhatsAppNotificador implements NotificadorReserva
```

O controller não muda quando um canal novo aparece. Apenas uma nova implementação é criada e configurada.

### Exemplo 2 — Cálculo de frete em e-commerce

**Situação:** o frete pode ser calculado por transportadora própria, Correios ou API de terceiros. As fórmulas e integrações mudam; a regra "calcular frete antes de fechar pedido" é estável.

**Modelo:**

```
Pedido (domínio estável)
    → precisa de CalculadorFrete.calcular(cep, itens)   ← contrato

CorreiosFrete implements CalculadorFrete
TransportadoraPropriaFrete implements CalculadorFrete
ApiTerceirosFrete implements CalculadorFrete
```

O `Pedido` (ou o serviço de domínio que o representa) não sabe qual transportadora está ativa. Ele só sabe que precisa de um valor de frete.

### Exemplo 3 — Política de desconto variável

**Situação:** descontos mudam por temporada, perfil de cliente e campanhas promocionais. A operação "aplicar desconto ao subtotal" é estável.

**Modelo:**

```
AplicarDesconto (operação estável)
    → usa PoliticaDesconto.aplicar(subtotal, contexto)   ← contrato

DescontoTemporada implements PoliticaDesconto
DescontoFidelidade implements PoliticaDesconto
DescontoCampanha implements PoliticaDesconto
```

Cada política encapsula suas regras. Adicionar uma campanha nova = nova implementação, sem tocar no fluxo principal.

---

## 4. Casos extremos

### Mudança imprevista (não prevista no design)

Variações Protegidas protege contra mudanças **previstas**. Se algo muda de forma completamente inesperada — por exemplo, o conceito inteiro de "reserva" deixa de existir no negócio — nenhuma interface salva o modelo. Isso é refatoração de domínio, não variação de implementação.

### Over-engineering: proteger tudo

Nem tudo vai mudar. Criar interfaces para cada operação "por precaução" gera complexidade desnecessária. Aplique Variações Protegidas onde há **evidência** de instabilidade: integrações externas, regras que o negócio já mencionou como voláteis, requisitos regulatórios em transição.

### Interface instável disfarçada de estável

Se o contrato muda toda vez que uma implementação muda, ele não é estável — é apenas uma camada extra. Uma interface estável deve capturar a **capacidade abstrata**, não os detalhes de um fornecedor específico.

### Variação que pertence ao domínio (não à infraestrutura)

Nem toda variação deve virar interface técnica. Se "Pagamento por Cartão" e "Pagamento por Boleto" são **conceitos de domínio** com regras próprias, use **Polimorfismo de domínio** (subtipos de `Pagamento`), não uma interface genérica `ProcessadorPagamento` que esconde o significado de negócio.

A distinção:

| Tipo de variação | Mecanismo adequado |
|---|---|
| Variação de **negócio** (tipos com significado no domínio) | Polimorfismo de domínio (Entidades, VOs, Políticas) |
| Variação de **infraestrutura** (como algo é feito tecnicamente) | Interface estável + implementações (Variações Protegidas) |

### Múltiplas dimensões de variação ao mesmo tempo

Frete pode variar por transportadora **e** por região **e** por tipo de produto. Proteger cada dimensão com uma interface separada pode gerar combinações explosivas. Às vezes, uma única interface com parâmetros de contexto é mais simples; outras vezes, composição de estratégias resolve melhor. Não existe receita única — avalie a complexidade real.

---

## 5. Erros comuns

### 1. Confundir Variações Protegidas com Indireção

**Indireção** responde "como conectar sem depender diretamente?"  
**Variações Protegidas** responde "onde a mudança vai acontecer e como proteger o resto?"

Indireção é um mecanismo; Variações Protegidas é a estratégia. Você pode ter indireção sem proteger variações (ex.: um intermediário que ainda acopla a uma implementação específica).

### 2. Criar interface genérica demais

`ServicoGenerico.executar(dados)` protege variações, mas perde significado de domínio. Prefira contratos expressivos: `NotificadorReserva.notificar(reserva)`, não `Executor.processar(objeto)`.

### 3. Colocar lógica de domínio na implementação variável

As **regras de negócio** pertencem ao domínio. A implementação variável deve cuidar do **mecanismo** (enviar e-mail, chamar API, persistir em banco). Se a regra "só notificar após pagamento confirmado" ficar no `EmailNotificador`, o domínio perdeu controle.

### 4. Depender da implementação concreta "só por enquanto"

`new EmailNotificador()` espalhado pelo código é dívida técnica que anula a proteção. O ponto de entrada (configuração, injeção, factory) deve resolver qual implementação usar — o consumidor nunca instancia diretamente.

### 5. Ignorar o especialista de domínio

Os pontos de variação vêm do **negócio**, não só da tecnologia. Pergunte: *"Isso pode mudar? Com que frequência? Quem decide?"* Sem essa conversa, você protege os pontos errados.

---

## 6. Boas práticas

1. **Pergunte "o que pode mudar?" antes de modelar.** Use entrevistas e knowledge crunching para identificar pontos instáveis reais.

2. **Nomeie contratos com linguagem ubíqua.** `CalculadorFrete`, `PoliticaDesconto`, `NotificadorReserva` — nomes que o especialista de domínio reconhece.

3. **Mantenha interfaces mínimas.** Um contrato com um ou dois métodos bem definidos é melhor que um "faz-tudo".

4. **Separe variação de domínio de variação técnica.** Regras de negócio ficam no domínio (polimorfismo); mecanismos técnicos ficam atrás de interfaces (variações protegidas).

5. **Combine com Fabricação Pura quando necessário.** Se nenhum conceito de domínio deve receber a responsabilidade técnica, crie uma fabricação que implementa o contrato estável.

6. **Teste contra o contrato, não contra a implementação.** Mocks e stubs do contrato permitem testar o domínio sem infraestrutura real.

7. **Documente o motivo da proteção.** Em CRC cards ou diagramas, marque explicitamente: *"ponto de variação prevista — integração com gateway de pagamento"*.

---

## 7. Resumo da aula

- **Variações Protegidas** identifica pontos de instabilidade previstos e os encapsula atrás de interfaces estáveis.
- O **restante do sistema** depende do contrato, não das implementações concretas.
- É a heurística de **nível estratégico** do Módulo 4 — usa Indireção, Polimorfismo, Baixo Acoplamento e Fabricação Pura como mecanismos.
- Proteja onde há **evidência real** de mudança (integrações, regras voláteis, regulamentações) — não em tudo.
- Distinga **variação de domínio** (polimorfismo com significado de negócio) de **variação técnica** (interface estável para infraestrutura).
- Com esta aula, o **Módulo 4 está completo**. No próximo módulo, você passará de heurísticas de análise para **objetos de domínio concretos**: Entidades, Objetos de Valor, Agregados e mais.

---

## 8. Exercício

Considere um sistema de **biblioteca universitária** com as seguintes informações coletadas em entrevistas:

- Ao registrar um empréstimo, o sistema deve notificar o aluno.
- Hoje a notificação é por e-mail institucional.
- A coordenação mencionou que em 6 meses pode adotar notificação por app da universidade.
- O regulamento do CREA (órgão de fiscalização) pode exigir registro de empréstimos em sistema externo — ainda sem definição de qual sistema.
- A regra "um aluno não pode ter mais de 3 livros emprestados simultaneamente" é permanente e vem do regulamento interno da biblioteca.
- O fluxo de empréstimo envolve: verificar disponibilidade do livro, verificar limite do aluno, registrar empréstimo, notificar aluno.

**Tarefa:**

1. Identifique os **pontos de variação** e os **pontos de estabilidade** nesse cenário.
2. Para cada ponto de variação, proponha um **contrato estável** (nome + responsabilidade em uma frase).
3. Desenhe (em texto ou diagrama ASCII) como o fluxo de empréstimo ficaria estruturado, mostrando quais elementos dependem de contratos e quais são implementações variáveis.
4. Justifique por que a regra de "máximo 3 livros" **não** deve ficar atrás de uma interface de variação.

---

## Resposta do exercício

### 1. Pontos de variação e pontos de estabilidade

| Tipo | Elemento | Justificativa |
|---|---|---|
| **Variação** | Canal de notificação ao aluno | Hoje é e-mail; em 6 meses pode ser app da universidade |
| **Variação** | Registro em sistema externo de fiscalização (CREA) | Sistema externo ainda indefinido; integração é instável |
| **Estabilidade** | Fluxo de empréstimo (verificar → validar → registrar → notificar) | Sequência de operações é regra de negócio permanente |
| **Estabilidade** | Verificar disponibilidade do livro | Regra central do domínio bibliotecário |
| **Estabilidade** | Limite de 3 livros simultâneos por aluno | Regulamento interno permanente |
| **Estabilidade** | Registrar o empréstimo (criar registro com aluno, livro, data) | Operação central e estável do domínio |

---

### 2. Contratos estáveis para cada ponto de variação

| Ponto de variação | Contrato estável | Responsabilidade |
|---|---|---|
| Canal de notificação | `NotificadorEmprestimo` | Notificar o aluno sobre o empréstimo registrado |
| Registro externo (CREA) | `RegistradorEmprestimoExterno` | Registrar o empréstimo em sistema de fiscalização externo |

**Implementações possíveis:**

`NotificadorEmprestimo`:
- `NotificadorEmailInstitucional`
- `NotificadorAppUniversidade`

`RegistradorEmprestimoExterno`:
- `RegistradorCreaSistemaA` (quando definido)
- `RegistradorCreaNulo` (enquanto a exigência não estiver em vigor — implementação que não faz nada)

---

### 3. Estrutura do fluxo de empréstimo

```
RegistrarEmprestimoController (estável — coordena o caso de uso)
    │
    ├── Livro.verificarDisponibilidade()          ← domínio estável
    ├── Aluno.podeEmprestar()                     ← domínio estável (invariante: máx. 3)
    ├── Emprestimo.registrar(aluno, livro)        ← domínio estável
    │
    ├── NotificadorEmprestimo.notificar(emprestimo)     ← CONTRATO
    │       ├── NotificadorEmailInstitucional            ← implementação variável
    │       └── NotificadorAppUniversidade               ← implementação variável
    │
    └── RegistradorEmprestimoExterno.registrar(emprestimo)  ← CONTRATO
            ├── RegistradorCreaSistemaA                      ← implementação variável
            └── RegistradorCreaNulo                          ← implementação variável (no-op)
```

O controller e o domínio (`Livro`, `Aluno`, `Emprestimo`) dependem apenas dos **contratos**. As implementações concretas ficam na camada de infraestrutura e podem ser trocadas sem alterar o fluxo principal.

---

### 4. Por que "máximo 3 livros" NÃO deve ficar atrás de uma interface

A regra de limite de 3 livros é:

1. **Regra de domínio permanente** — vem do regulamento interno da biblioteca, não de uma integração técnica instável.
2. **Invariante do conceito `Aluno`** — faz parte do significado de negócio ("um aluno empresta no máximo 3 livros"), não de um mecanismo externo.
3. **Não há variação prevista** — ninguém mencionou que esse limite pode mudar de forma técnica; se mudar, será mudança de **regra de negócio** (refatoração de domínio), não troca de implementação.
4. **Esconder atrás de interface perderia clareza** — `PoliticaLimiteEmprestimo` com implementações `LimiteTres`, `LimiteCinco` transformaria uma regra fixa em algo aparentemente configurável, gerando complexidade sem benefício e obscurecendo o modelo.

A regra pertence diretamente ao domínio — no método `Aluno.podeEmprestar()` ou em um invariante verificado ao registrar o empréstimo — não atrás de um contrato de variação técnica.

---

## 9. Opções de próximo passo

1. Fazer uma pergunta sobre a resposta
2. Marcar aula como feita
3. Snapshot de aula (com resposta)
4. Realizar commit e push ou merge
