---
module_number: 4
lesson_in_module: 2
lesson_number: 4-2
lesson_name: Cartões CRC
captured_date: 2026-07-08
course: modelagem-de-dominio-ddd
---

# Módulo 4 — Análise Orientada a Objetos (OOA)
## Aula 2: Cartões CRC

---

## 1. Introdução

Na aula anterior, você aprendeu a **mapear conceitos de domínio para estruturas orientadas a objetos**: classes, atributos, métodos e colaborações. Esse mapeamento já produz um rascunho útil — mas ainda falta uma ferramenta leve para **explorar e discutir** o design antes de fixar diagramas ou código.

**Cartões CRC** (*Class-Responsibility-Collaborator*) são exatamente isso: fichas simples em que cada cartão representa uma classe candidata, com suas **responsabilidades** e os **colaboradores** com quem ela interage para cumpri-las.

**Por que isso importa?** CRC cards forçam você a pensar em **quem faz o quê e com quem conversa** — o coração da OOA — sem se distrair com detalhes de implementação. Eles são baratos, colaborativos e excelentes para validar o modelo com especialistas de domínio.

**Onde você vai usar isso?** Ao transformar glossários e análises de conceitos (Módulo 3) em designs OO concretos; em workshops com a equipe; antes de aplicar os padrões GRASP (próximas aulas); e sempre que precisar decidir *onde* colocar uma responsabilidade.

**Objetivo desta aula:** criar cartões CRC para os conceitos-chave do domínio.

---

## 2. Teoria

### O que é um cartão CRC?

CRC significa três elementos:

| Elemento | Significado | Pergunta-guia |
|---|---|---|
| **C** — Class (Classe) | O nome da classe candidata | *Qual objeto do domínio estamos modelando?* |
| **R** — Responsibilities (Responsabilidades) | O que essa classe **sabe** e **faz** | *Por que essa classe existe? O que ela garante?* |
| **C** — Collaborators (Colaboradores) | Outras classes com as quais ela **interage** para cumprir suas responsabilidades | *De quem ela precisa para executar cada responsabilidade?* |

Um cartão CRC típico tem este formato:

```
┌─────────────────────────────┐
│         Consulta            │  ← Class
├─────────────────────────────┤
│ Responsabilidades:          │
│  • controlar ciclo de vida  │
│  • validar se pode finalizar│
│  • vincular diagnóstico     │
├─────────────────────────────┤
│ Colaboradores:              │
│  • Pet                      │
│  • Tutor                    │
│  • Veterinario              │
│  • Diagnostico              │
└─────────────────────────────┘
```

Note: **não há atributos nem tipos de retorno**. Isso é intencional. CRC cards modelam **intenção e colaboração**, não implementação.

### Por que CRC veio antes dos diagramas UML?

CRC cards foram criados por Kent Beck e Ward Cunningham nos anos 1980, quando OO ainda era novo. A ideia era usar **cartões físicos de index** que a equipe passava de mão em mão durante um **role-playing**: alguém "interpretava" a classe e dizia o que faria em cada cenário.

Vantagens que persistem até hoje:

- **Baixo custo** — papel, quadro branco ou ferramenta digital simples
- **Foco em responsabilidade** — não em estrutura de dados
- **Conversação** — especialistas de domínio entendem "quem faz o quê" sem precisar ler UML
- **Iteração rápida** — adicionar, remover ou mover responsabilidades é trivial

### A diferença entre CRC e diagrama de classes

| CRC Cards | Diagrama de Classes |
|---|---|
| Foco em **responsabilidades** e **colaborações** | Foco em **atributos**, **métodos** e **multiplicidades** |
| Rascunho exploratório | Documentação mais formal |
| Feito cedo, em grupo | Refinado depois |
| Responde: *"Quem deveria fazer isso?"* | Responde: *"Como a estrutura se organiza?"* |

CRC **precede** o diagrama de classes — não o substitui. Depois de estabilizar os cartões, você traduz para um diagrama com atributos e métodos concretos.

### Como escrever responsabilidades

Uma responsabilidade em CRC deve ser:

1. **Expressa em linguagem de domínio** — verbos que especialistas usam
2. **Atômica** — uma ideia por linha
3. **Orientada a comportamento ou conhecimento** — o que a classe sabe ou faz

Dois tipos de responsabilidade:

- **Conhecimento (information):** *"saber se está atrasado"*, *"conhecer o tutor dono"*
- **Ação (behavior):** *"registrar devolução"*, *"calcular subtotal"*, *"validar CPF"*

Evite responsabilidades vagas como *"gerenciar pedido"* — isso esconde várias responsabilidades distintas.

### Como identificar colaboradores

Para cada responsabilidade, pergunte: **"Preciso de informação ou ação de outra classe?"**

```
Responsabilidade: "calcular total do pedido"
  → Precisa dos itens → Colaborador: ItemPedido

Responsabilidade: "agendar consulta"
  → Precisa validar pet e tutor → Colaboradores: Pet, Tutor
  → Precisa verificar disponibilidade → Colaborador: Veterinario
```

Um colaborador aparece no cartão **somente se for necessário para alguma responsabilidade listada**. Não liste todos os objetos "relacionados" — liste quem **participa ativamente** da colaboração.

### O processo prático de criação

```
1. Liste os conceitos core (do glossário / análise do Módulo 3)
2. Crie um cartão por conceito candidato a classe
3. Para cada cartão, escreva responsabilidades (conhecimento + ação)
4. Para cada responsabilidade, identifique colaboradores
5. Faça role-playing: simule um fluxo de negócio passando os cartões
6. Ajuste: responsabilidade no cartão errado? Colaborador faltando?
7. Repita até o fluxo fazer sentido para o especialista de domínio
```

### Role-playing: a técnica mais poderosa

Simule um cenário concreto. Exemplo — *tutor agenda consulta*:

```
[Narrador]: "Um tutor quer agendar consulta para seu pet com o Dr. Silva."

[Tutor]: "Preciso agendar uma consulta."
  → Responsabilidade: agendar consulta
  → Colaboradores: Pet, Veterinario, Consulta
  → "Consulta, nasça! Você está agendada."

[Consulta]: "Recebi pet, tutor e veterinário. Status: Agendada."
  → Responsabilidade: controlar ciclo de vida
  → Colaboradores: Pet, Tutor, Veterinario
```

Se em algum momento ninguém souber o que fazer, ou duas classes disputarem a mesma ação, o cartão está mal distribuído — ajuste e repita.

---

## 3. Exemplos Simples

### Exemplo 1 — Biblioteca (3 cartões)

**Cartão: Livro**
```
Classe: Livro
Responsabilidades:
  • saber quantos exemplares estão disponíveis
  • indicar se pode ser emprestado
  • reservar um exemplar
Colaboradores:
  • (nenhum — auto-suficiente para estas responsabilidades)
```

**Cartão: Empréstimo**
```
Classe: Empréstimo
Responsabilidades:
  • registrar data de empréstimo e devolução prevista
  • saber se está atrasado
  • registrar devolução
Colaboradores:
  • Livro
  • Membro
```

**Cartão: Membro**
```
Classe: Membro
Responsabilidades:
  • solicitar empréstimo de um livro
  • listar empréstimos ativos
Colaboradores:
  • Livro
  • Empréstimo
```

**Role-playing do fluxo "membro pega livro emprestado":**
1. `Membro` solicita empréstimo → precisa de `Livro`
2. `Livro` confirma disponibilidade
3. `Membro` cria `Empréstimo` (registra datas, referencia livro e membro)
4. `Livro` reserva exemplar

Observe: quem **cria** o `Empréstimo`? Neste rascunho, `Membro` — mas isso pode mudar quando aplicarmos o padrão Creator (aula futura). CRC é rascunho; refinar é esperado.

### Exemplo 2 — Clínica veterinária (continuação da aula anterior)

**Cartão: Consulta**
```
Classe: Consulta
Responsabilidades:
  • controlar ciclo de vida (agendada → em atendimento → finalizada)
  • validar se pode ser finalizada (exige diagnóstico)
  • aceitar e vincular diagnóstico
  • cancelar (irreversível)
Colaboradores:
  • Pet
  • Tutor
  • Veterinario
  • Diagnostico
```

**Cartão: Tutor**
```
Classe: Tutor
Responsabilidades:
  • cadastrar pet
  • agendar consulta para um pet
  • validar CPF
Colaboradores:
  • Pet
  • Consulta
  • Veterinario
```

**Cartão: Diagnostico**
```
Classe: Diagnostico
Responsabilidades:
  • registrar conclusão clínica
  • saber a qual consulta pertence
  • permitir revisão
Colaboradores:
  • Consulta
```

**Cartão: Veterinario**
```
Classe: Veterinario
Responsabilidades:
  • iniciar atendimento de consulta agendada
  • registrar diagnóstico em consulta em andamento
  • finalizar consulta
Colaboradores:
  • Consulta
  • Diagnostico
```

**Role-playing — fluxo completo:**
```
Tutor → "Quero agendar consulta para meu pet Rex com Dr. Ana"
  → Tutor.agendarConsulta → colabora com Pet, Veterinario, Consulta

Veterinario → "Vou iniciar a consulta agendada"
  → Veterinario.iniciarAtendimento → colabora com Consulta
  → Consulta muda status para EmAtendimento

Veterinario → "Registro o diagnóstico: otite leve"
  → Veterinario.registrarDiagnostico → colabora com Consulta, Diagnostico
  → Consulta.adicionarDiagnostico → Diagnostico nasce vinculado

Veterinario → "Finalizo a consulta"
  → Veterinario.finalizarConsulta → colabora com Consulta
  → Consulta.finalizar → valida diagnóstico presente
```

---

## 4. Casos de Borda

### Quando um conceito não merece cartão próprio

Nem todo conceito do glossário vira cartão CRC:

- **Value Objects** (ex.: `CPF`, `Dinheiro`, `Endereco`) raramente têm cartão — aparecem como colaboradores implícitos ou são responsabilidades internas de outra classe
- **Enums de estado** (ex.: `StatusConsulta`) não são cartões — são conhecimento interno da classe dona
- **Regras que cruzam domínios** podem indicar um **Serviço de Domínio** (cartão separado, sem estado)

### Quando a mesma responsabilidade aparece em dois cartões

Isso é um **sinal de alerta**, não necessariamente erro. Pode significar:

- Responsabilidade mal distribuída → mova para um único cartão
- Colaboração legítima → um cartão **delega** ao outro (ex.: `Veterinario` inicia, `Consulta` muda status)

No role-playing, se dois cartões "falam ao mesmo tempo", revise a distribuição.

### Cartões demais vs. cartões de menos

- **Demais:** um cartão por substantivo da entrevista, sem análise prévia → classes anêmicas espalhadas
- **De menos:** tudo concentrado em `Sistema`, `Manager` ou `Service` → perde-se a granularidade do domínio

Use as heurísticas do Módulo 3 (core vs. periférico, quando dividir/fundir) para calibrar quantos cartões criar.

### Colaborador circular

```
Pedido → colabora com Cliente
Cliente → colabora com Pedido
Pedido → colabora com Cliente...
```

Ciclos de colaboração existem, mas **colaboração excessiva bidirecional** costuma indicar responsabilidades mal colocadas. Pergunte: *quem realmente inicia a ação no domínio?*

---

## 5. Erros Comuns

### 1. Escrever atributos em vez de responsabilidades

```
❌ Responsabilidades:
     • id: UUID
     • status: String
     • dataCriacao: Date

✅ Responsabilidades:
     • controlar ciclo de vida
     • saber se pode ser cancelado
     • calcular total
```

### 2. Listar colaboradores sem ligá-los a responsabilidades

Colaborador deve existir **por causa de responsabilidades**, não porque "está relacionado no diagrama ER".

### 3. Criar cartão `PedidoService` / `ConsultaManager`

Services e Managers concentram responsabilidades que deveriam estar nos objetos de domínio. Se o cartão não usa linguagem ubíqua, questione se ele deveria existir.

### 4. Pular o role-playing

Cartões estáticos escondem fluxos quebrados. Sempre simule pelo menos um cenário completo de negócio.

### 5. Tratar CRC como documento final

CRC é **rascunho exploratório**. O diagrama de classes e o código virão depois — e provavelmente refinarão o que os cartões mostraram.

---

## 6. Boas Práticas

1. **Comece pelos conceitos core** — 3 a 7 cartões iniciais bastam; expanda depois.

2. **Use linguagem ubíqua** nos nomes de classes e responsabilidades — se o especialista não entende o cartão, o design está errado.

3. **Uma responsabilidade por linha** — facilita mover responsabilidades entre cartões durante a revisão.

4. **Faça role-playing em grupo** — desenvolvedores + especialista de domínio; cada pessoa segura um cartão.

5. **Marque incertezas** — use `?` ou cor diferente para responsabilidades ainda não validadas.

6. **Revise após cada fluxo simulado** — cartões mudam; isso é sucesso, não fracasso.

7. **Transição para diagrama** — quando os cartões estabilizarem, traduza responsabilidades em métodos e colaboradores em associações.

---

## 7. Resumo da Aula

- **CRC** = Class (classe) + Responsibilities (responsabilidades) + Collaborators (colaboradores).
- Cartões CRC focam em **quem faz o quê e com quem colabora** — não em atributos ou tipos.
- São ferramenta **exploratória e colaborativa**, ideais antes de diagramas formais e código.
- **Role-playing** é a técnica central: simule fluxos de negócio passando os cartões.
- Colaboradores existem **por causa de responsabilidades**, não de relacionamentos genéricos.
- CRC é rascunho — refine com iteração, validação com especialistas e padrões GRASP (próximas aulas).

---

## 8. Exercício

**Cenário:** Você está modelando o domínio de um **sistema de delivery de comida**. Após entrevistas, identificou estes conceitos core:

| Conceito | Ideia central |
|---|---|
| **Pedido** | Solicitação de entrega com itens, endereço e status |
| **ItemPedido** | Um prato/ produto dentro do pedido, com quantidade |
| **Cliente** | Pessoa que faz pedidos |
| **Entrega** | Processo de levar o pedido até o cliente |

**Regras de negócio relevantes:**
- Pedido só pode ser confirmado se tiver ao menos um item
- ItemPedido congela o preço no momento da adição
- Entrega só inicia após pedido confirmado
- Cliente não pode cancelar pedido já em entrega

**Tarefa:**

1. Crie **quatro cartões CRC** (um para cada conceito acima) com responsabilidades e colaboradores.
2. Faça **role-playing** (por escrito) do fluxo: *cliente monta pedido → confirma → entrega inicia*.
3. Identifique **uma responsabilidade** que ficou ambígua entre dois cartões e explique qual cartão você escolheu e por quê.

---

## 9. Resposta do Exercício

### 1. Cartões CRC

**Cartão: Cliente**
```
Classe: Cliente
Responsabilidades:
  • iniciar um novo pedido
  • adicionar item a um pedido em montagem
  • confirmar pedido em montagem
  • solicitar cancelamento de pedido (se permitido)
Colaboradores:
  • Pedido
  • ItemPedido
```

**Cartão: Pedido**
```
Classe: Pedido
Responsabilidades:
  • controlar ciclo de vida (montagem → confirmado → em entrega → entregue)
  • saber endereço de entrega
  • validar se pode ser confirmado (ao menos um item)
  • validar se pode ser cancelado (não em entrega)
  • calcular total a partir dos itens
  • aceitar e vincular itens
Colaboradores:
  • Cliente
  • ItemPedido
  • Entrega
```

**Cartão: ItemPedido**
```
Classe: ItemPedido
Responsabilidades:
  • representar produto com quantidade dentro do pedido
  • congelar preço no momento da adição
  • calcular subtotal (preço × quantidade)
  • validar quantidade positiva
Colaboradores:
  • Pedido
```

**Cartão: Entrega**
```
Classe: Entrega
Responsabilidades:
  • iniciar processo de entrega de pedido confirmado
  • saber status da entrega (pendente, em rota, concluída)
  • registrar conclusão da entrega
Colaboradores:
  • Pedido
```

### 2. Role-playing — fluxo completo

```
[Narrador]: "Maria quer pedir um hambúrguer e uma batata frita para entrega."

[Cliente]: "Quero fazer um pedido."
  → Responsabilidade: iniciar um novo pedido
  → Colaborador: Pedido
  → "Pedido, nasça em montagem com meu endereço."

[Pedido]: "Estou em montagem. Aguardo itens."
  → Responsabilidade: controlar ciclo de vida
  → Status: Montagem

[Cliente]: "Adiciono hambúrguer (qty 1) e batata (qty 2)."
  → Responsabilidade: adicionar item a pedido em montagem
  → Colaboradores: Pedido, ItemPedido

[Pedido]: "Recebo os itens."
  → Responsabilidade: aceitar e vincular itens
  → Colaborador: ItemPedido

[ItemPedido]: "Sou criado com preço congelado do cardápio."
  → Responsabilidade: congelar preço no momento da adição
  → (preço capturado na criação — colaboração implícita com catálogo, fora do escopo deste exercício)

[Cliente]: "Confirmo o pedido."
  → Responsabilidade: confirmar pedido em montagem
  → Colaborador: Pedido

[Pedido]: "Valido: tenho 2 itens. Confirmo!"
  → Responsabilidade: validar se pode ser confirmado
  → Status: Montagem → Confirmado

[Entrega]: "Pedido confirmado — inicio a entrega."
  → Responsabilidade: iniciar processo de entrega de pedido confirmado
  → Colaborador: Pedido
  → Status: Pendente → Em rota

[Pedido]: "Status atualizado: em entrega."
  → Responsabilidade: controlar ciclo de vida
  → Status: Confirmado → EmEntrega
```

### 3. Responsabilidade ambígua — Quem confirma o pedido?

**Ambiguidade:** A confirmação poderia estar em `Cliente` (quem clica "confirmar") ou em `Pedido` (quem valida e muda status).

| Opção | Argumento |
|---|---|
| **Cliente confirma** | No domínio, o cliente é quem toma a decisão de fechar o pedido |
| **Pedido confirma** | A invariante "ao menos um item" pertence ao ciclo de vida do pedido |

**Escolha recomendada: colaboração dividida**

- `Cliente` **solicita** a confirmação (intenção do ator)
- `Pedido` **executa e valida** a confirmação (invariantes e mudança de status)

```
Cliente.confirmarPedido(pedido):
    pedido.confirmar()    ← Pedido valida itens e muda status
```

No role-playing, `Cliente` inicia a ação, mas `Pedido` é quem **sabe** se pode confirmar. Isso evita que a lógica de validação fique no cliente e protege a invariante dentro do objeto correto — alinhado ao princípio de responsabilidade da OOA (aula anterior) e antecipando Information Expert (próxima aula).
