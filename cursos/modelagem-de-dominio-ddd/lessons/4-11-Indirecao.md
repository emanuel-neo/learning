---
module_number: 4
lesson_in_module: 11
lesson_number: 4-11
lesson_name: Indireção
captured_date: 2026-07-09
course: modelagem-de-dominio-ddd
---

# Módulo 4 — Análise Orientada a Objetos (OOA)
## Aula 11: Indireção (Indirection)

**Progresso:** 35/129 aulas · Módulo 4 (11/12)  
**Objetivo:** aplicar indireção para reduzir dependências diretas entre colaboradores.

---

## 1. Introdução

Nas aulas anteriores você aprendeu a distribuir responsabilidades, reduzir acoplamento, aumentar coesão e criar **Fabricações Puras** quando nenhum conceito de domínio deveria receber uma responsabilidade técnica. A recomendação da aula passada foi clara: o domínio deve depender de **interfaces** (contratos), não de implementações concretas.

Mas como fazer isso na prática?

A **Indireção** (Indirection) é a heurística GRASP que responde:

> **Quando dois objetos precisam colaborar, mas não devem conhecer um ao outro diretamente, introduza um intermediário entre eles.**

Imagine um `ConfirmarReservaController` que precisa persistir uma `Reserva`. Se ele chamar diretamente `ReservaRepositorioJdbc` (acesso a banco, SQL, conexões), o controller fica acoplado a detalhes de infraestrutura. Qualquer mudança no banco — trocar JDBC por JPA, ou usar um banco em memória nos testes — exige alterar o controller.

A indireção resolve isso inserindo um **contrato** (`ReservaRepositorio`) entre quem precisa do serviço e quem o executa. O controller conhece apenas o contrato; a implementação concreta fica do outro lado da fronteira.

Isso importa porque modelar bem não é só decidir *quem* faz *o quê* — é também decidir *quem conhece quem*. Dependências diretas entre partes instáveis tornam o modelo frágil. Indireção é a ferramenta para quebrar essas ligações sem perder a colaboração.

Você vai usar isso ao conectar domínio com infraestrutura, variar implementações (e-mail, pagamento, notificação), testar modelos isoladamente e preparar o terreno para a próxima aula: **Variações Protegidas**.

---

## 2. Teoria

### O que é Indireção?

É a heurística que diz:

> **Atribua a responsabilidade a um objeto intermediário para mediar entre outros elementos ou serviços, de modo que os elementos não se referenciem diretamente.**

A palavra-chave é **intermediário**: alguém fica *no meio* da comunicação, absorvendo a dependência que seria direta.

### A analogia do intermediário

Pense em uma locadora de carros:

```
❌ Sem indireção:
   Cliente → fala diretamente com o mecânico da oficina parceira
   (cliente precisa saber quem é o mecânico, horário, telefone...)

✅ Com indireção:
   Cliente → Atendente da Locadora → Oficina Parceira
   (cliente conhece apenas o atendente; a locadora resolve o resto)
```

O **Atendente** é o intermediário. Ele não faz a manutenção (não é Especialista em Informação para consertar o carro), mas **desacopla** o cliente dos detalhes da oficina.

### Indireção vs. outras heurísticas GRASP

| Heurística | Pergunta que responde | Foco |
|---|---|---|
| **Baixo Acoplamento** | "Como reduzir dependências?" | Meta/objetivo |
| **Fabricação Pura** | "Quem recebe essa responsabilidade técnica?" | Criar classe artificial |
| **Indireção** | "Como conectar sem depender diretamente?" | Introduzir intermediário |
| **Controller** | "Quem coordena o fluxo?" | Orquestração de caso de uso |

Indireção é frequentemente o **mecanismo** usado para alcançar Baixo Acoplamento. Fabricação Pura cria a classe concreta; Indireção cria o **ponto de acesso** estável a ela.

### Formas comuns de indireção

#### 1. Interface (contrato)

A forma mais usada em modelagem de domínio:

```
ConfirmarReservaController
        │
        │ depende de
        ▼
  ReservaRepositorio  ← interface (contrato)
        △
        │ implementa
        │
  ReservaRepositorioJdbc  ← fabricação pura (concreto)
```

O controller depende de `ReservaRepositorio` (estável, definido pelo domínio). A implementação JDBC (instável, detalhe técnico) fica isolada.

#### 2. Objeto intermediário (mediador)

Quando dois conceitos de domínio precisam interagir, mas a interação é complexa demais para ser direta:

```
Pedido ──→ CalculadorDeFrete ──→ Transportadora
```

Em vez de `Pedido` conhecer `Transportadora` diretamente, um intermediário (`CalculadorDeFrete`) medeia. Isso pode ser um Serviço de Domínio ou uma fabricação, dependendo do contexto.

#### 3. Adaptador

Quando um sistema externo tem interface incompatível com o seu modelo:

```
Domínio ──→ AdaptadorDePagamento ──→ API do Gateway Externo
```

O adaptador é o intermediário que traduz entre os dois mundos.

### Quando aplicar Indireção

Use indireção quando:

1. **Um objeto depende de implementação concreta instável** — banco, API externa, sistema de arquivos.
2. **Você precisa variar implementações** — enviar e-mail via SMTP ou serviço terceiro; pagar via cartão ou PIX.
3. **Dois objetos se acoplam demais** — cada um precisa conhecer detalhes internos do outro.
4. **Testes precisam de substitutos** — você quer testar o domínio sem banco real, usando um repositório em memória.
5. **A direção da dependência está errada** — o domínio depende de infraestrutura (deveria ser o contrário).

### Quando **não** aplicar

Indireção tem custo: mais uma classe, mais uma abstração, mais indireção cognitiva. Evite quando:

- Os dois objetos são **conceitos estáveis do domínio** com colaboração natural (ex.: `Pedido` e `ItemPedido`).
- A implementação **não vai mudar** e não precisa ser testada isoladamente.
- A indireção criaria um intermediário **sem responsabilidade clara** — apenas "passa adiante" sem agregar valor.

### O padrão mental

```
1. Identifique uma dependência direta entre A e B
2. Pergunte: "A precisa conhecer B concretamente?"
3. Se não:
   a. Defina um contrato (interface) que descreve o que A precisa
   b. Faça B implementar esse contrato
   c. A depende apenas do contrato
4. Se B é responsabilidade técnica → Fabricação Pura implementa o contrato
5. Se B é conceito de domínio → Serviço de Domínio ou mediador pode ser o intermediário
```

---

## 3. Exemplos simples

### Exemplo 1 — Repositório com interface

**Cenário:** sistema de biblioteca. O controller precisa salvar um empréstimo.

**Sem indireção:**

```
RegistrarEmprestimoController
    └── conhece diretamente → EmprestimoRepositorioJdbc
                                  └── SQL, conexão, tabela...
```

Problema: controller acoplado a JDBC. Testes precisam de banco. Trocar persistência = alterar controller.

**Com indireção:**

```
RegistrarEmprestimoController
    └── depende de → EmprestimoRepositorio (interface: salvar, buscarPorId)
                          △
                          ├── EmprestimoRepositorioJdbc (produção)
                          └── EmprestimoRepositorioMemoria (testes)
```

O controller conhece apenas `salvar(emprestimo)` e `buscarPorId(id)`. Não sabe *como* isso acontece.

### Exemplo 2 — Notificação variável

**Cenário:** ao confirmar uma reserva, o sistema envia notificação ao cliente.

**Sem indireção:**

```
ConfirmarReservaController
    └── chama diretamente → ServicoDeEmailSmtp
                              └── configuração SMTP, templates...
```

**Com indireção:**

```
ConfirmarReservaController
    └── depende de → NotificadorDeReserva (interface: notificar(reserva))
                          △
                          ├── NotificadorPorEmail
                          ├── NotificadorPorSms
                          └── NotificadorPorPush
```

O controller não sabe *como* o cliente será notificado. A implementação pode mudar sem tocar no fluxo de confirmação.

### Exemplo 3 — Adaptador para API externa

**Cenário:** sistema de e-commerce precisa consultar CEP em API dos Correios.

**Sem indireção:**

```
CalcularFreteService
    └── chama diretamente → API dos Correios (formato XML, URL específica)
```

**Com indireção:**

```
CalcularFreteService
    └── depende de → ConsultorDeCep (interface: buscar(cep) → Endereco)
                          △
                          ├── AdaptadorCorreiosApi
                          └── AdaptadorViaCepApi
```

O serviço de domínio trabalha com `Endereco` (conceito do domínio). Os adaptadores traduzem entre o domínio e cada API externa.

---

## 4. Casos de borda

- **Indireção em excesso (over-indirection):** criar interface para tudo, mesmo quando há um único conceito de domínio colaborando com outro de forma estável. Resultado: complexidade sem benefício. Ex.: `Pedido` chamar `adicionarItem()` em `ItemPedido` não precisa de intermediário.

- **Intermediário que vira "God Object":** o objeto intermediário acumula lógica de negócio, persistência, notificação e validação. Isso viola Alta Coesão — o intermediário deve **mediar**, não **fazer tudo**.

- **Interface definida pelo lado errado:** se a interface é criada pela infraestrutura (ex.: `JdbcRepositorio` define o contrato), o domínio fica refém dos detalhes técnicos. O contrato deve ser definido por **quem consome** (domínio), não por quem implementa (infraestrutura).

- **Indireção sem inversão de dependência:** criar a interface mas fazer o domínio instanciar a implementação concreta (`new ReservaRepositorioJdbc()`) anula o benefício. A implementação deve ser **injetada** de fora (construtor, factory, container).

- **Testes que ignoram a indireção:** usar a implementação real nos testes de domínio quando existe contrato. O ponto da indireção é justamente permitir substitutos.

---

## 5. Erros comuns

1. **Criar interface "por precaução"** — interface sem motivo real de variação ou teste vira ruído. Pergunte: "vai existir mais de uma implementação? preciso testar sem o concreto?"

2. **Intermediário sem responsabilidade** — classe que apenas repassa chamadas (`delegar()` sem lógica) sem desacoplar nada. Se o intermediário não reduz dependência, é complexidade gratuita.

3. **Confundir Indireção com Controller** — Controller coordena fluxo de caso de uso; intermediário de indireção **desacopla** colaboradores. `ConfirmarReservaController` orquestra; `ReservaRepositorio` desacopla de JDBC.

4. **Contrato vazando detalhes técnicos** — interface `ReservaRepositorio` com métodos como `executarQuery(sql)` em vez de `salvar(reserva)`. O contrato deve falar a **linguagem do domínio**, não da infraestrutura.

5. **Esquecer Fabricação Pura na implementação** — definir `PedidoRepositorio` (interface no domínio) mas colocar SQL dentro de `Pedido` (domínio). A implementação concreta (`PedidoRepositorioJdbc`) é fabricação pura; o domínio conhece apenas o contrato.

---

## 6. Boas práticas

- **Defina contratos na linguagem do domínio:** `salvar(reserva)`, `buscarPorId(id)`, `notificar(cliente)` — não `executeUpdate()`, `sendSmtp()`.
- **Quem consome define o contrato:** o domínio declara o que precisa; a infraestrutura implementa.
- **Combine com Fabricação Pura:** interface no domínio + implementação fabricada na infraestrutura é o padrão mais comum e eficaz.
- **Use indireção onde há instabilidade:** APIs externas, banco de dados, serviços de terceiros — tudo que pode mudar.
- **Mantenha intermediários coesos:** um contrato por responsabilidade. Não misture persistência com notificação na mesma interface.
- **Teste com substitutos:** se você criou a indireção, use-a nos testes — repositório em memória, notificador que apenas registra chamadas.
- **Documente o motivo:** em revisões, anote "indireção — desacopla domínio de [infraestrutura X]" para evitar que alguém remova a interface achando que é complexidade desnecessária.

---

## 7. Resumo da aula

- **Indireção** introduz um **intermediário** entre colaboradores para que não dependam diretamente um do outro.
- É o mecanismo principal para alcançar **Baixo Acoplamento** quando há dependência de implementações instáveis.
- A forma mais comum é a **interface (contrato)**: domínio define o que precisa; infraestrutura implementa.
- Combine com **Fabricação Pura**: contrato no domínio, implementação concreta fabricada na camada externa.
- Evite indireção excessiva em colaborações estáveis de domínio e intermediários sem responsabilidade clara.
- A próxima aula (**Variações Protegidas**) generaliza essa ideia: proteger pontos de mudança futura atrás de interfaces estáveis.

---

## 8. Exercício

Considere um sistema de **assinaturas de streaming** com os conceitos de domínio: `Assinatura`, `Plano`, `Assinante`, `Pagamento`.

Para cada cenário abaixo:

1. Identifique a **dependência direta problemática**
2. Proponha um **intermediário** (nome da interface/contrato)
3. Liste **duas implementações possíveis** do intermediário
4. Explique em 1–2 frases **por que** a indireção é necessária aqui

| # | Cenário |
|---|---|
| 1 | Ao renovar uma assinatura, o sistema precisa cobrar o cartão do assinante via gateway de pagamento |
| 2 | O controller de "Cancelar Assinatura" precisa persistir a mudança de status no banco |
| 3 | Ao criar assinatura, o sistema envia e-mail de boas-vindas com template personalizado |
| 4 | O serviço de domínio `CalcularDesconto` precisa consultar a tabela de preços vigente (hoje em planilha, amanhã em API) |

Para o cenário **4**, explique também **por que** `CalcularDesconto` não deveria acessar a planilha diretamente.

---

## Resposta do exercício

### 1. Cobrar cartão via gateway de pagamento

**Dependência direta problemática:** o serviço ou controller de renovação conhece diretamente a API de um gateway específico (ex.: Stripe, PagSeguro), incluindo URLs, formatos de requisição e códigos de erro.

**Intermediário:** `ProcessadorDePagamento` (interface com método como `cobrar(assinante, valor) → ResultadoPagamento`)

**Implementações possíveis:**
- `ProcessadorPagamentoStripe`
- `ProcessadorPagamentoPagSeguro`

**Por que a indireção é necessária:** o gateway de pagamento é infraestrutura instável — pode ser trocado por contrato, região ou custo. O domínio precisa apenas saber se a cobrança foi aprovada ou recusada, não como o gateway processa internamente.

---

### 2. Persistir mudança de status no banco

**Dependência direta problemática:** `CancelarAssinaturaController` conhece diretamente `AssinaturaRepositorioJdbc` (SQL, conexões, mapeamento de tabelas).

**Intermediário:** `AssinaturaRepositorio` (interface com métodos como `salvar(assinatura)` e `buscarPorId(id)`)

**Implementações possíveis:**
- `AssinaturaRepositorioJdbc` (produção)
- `AssinaturaRepositorioMemoria` (testes)

**Por que a indireção é necessária:** o controller coordena o fluxo de cancelamento, mas não deveria saber *como* os dados são persistidos. A indireção permite trocar o mecanismo de armazenamento e testar o fluxo sem banco real.

---

### 3. Enviar e-mail de boas-vindas

**Dependência direta problemática:** o fluxo de criação de assinatura chama diretamente um serviço SMTP (`ServicoDeEmailSmtp`), acoplando-se a protocolo, templates HTML e configuração de servidor.

**Intermediário:** `NotificadorDeBoasVindas` (interface com método como `notificar(assinante, plano)`)

**Implementações possíveis:**
- `NotificadorBoasVindasPorEmail`
- `NotificadorBoasVindasPorPush`

**Por que a indireção é necessária:** o canal de notificação pode variar (e-mail hoje, push ou SMS amanhã) sem alterar o fluxo de criação da assinatura. O domínio declara *o que* precisa comunicar; a infraestrutura decide *como*.

---

### 4. Consultar tabela de preços vigente

**Dependência direta problemática:** `CalcularDesconto` acessa diretamente uma planilha (ou, no futuro, uma API REST de preços), conhecendo formato de arquivo, colunas e regras de parsing.

**Intermediário:** `ConsultorDePrecos` (interface com método como `obterPrecoVigente(plano) → Dinheiro`)

**Implementações possíveis:**
- `ConsultorDePrecosPlanilha`
- `ConsultorDePrecosApi`

**Por que a indireção é necessária:** a fonte de dados de preços é instável — hoje é planilha, amanhã pode ser API. O serviço de domínio precisa apenas do preço vigente, não da origem técnica.

**Por que `CalcularDesconto` não deveria acessar a planilha diretamente:**
- A planilha é um **detalhe de infraestrutura**, não um conceito de domínio — nenhum especialista falaria em "acessar planilha".
- Acesso direto **viola Baixo Acoplamento**: se o formato da planilha mudar (colunas, abas, arquivo), a lógica de desconto quebra.
- Acesso direto **viola Alta Coesão**: `CalcularDesconto` passaria a misturar regra de negócio (quando aplicar desconto) com parsing de arquivo.
- Sem indireção, **testes ficam difíceis**: cada teste de desconto precisaria de uma planilha real no disco.

---

## 9. Opções de próximo passo

1. Fazer uma pergunta sobre a resposta
2. Snapshot de aula (com resposta)
3. Marcar aula como feita
4. Realizar commit e push ou merge
