---
module_number: 3
lesson_in_module: 10
lesson_number: 3-10
lesson_name: Heurísticas de Análise
captured_date: 2026-07-07
course: modelagem-de-dominio-ddd
---

# Módulo 3 — Análise de Conceitos
## Aula 10: Heurísticas de Análise

---

## 1. Introdução

Nas aulas anteriores deste módulo, você aprendeu a **dissecar** um conceito de forma sistemática: responsabilidades, comportamentos, estados, invariantes, relacionamentos, e quando dividir ou unir conceitos.

Essa análise completa é valiosa — mas, na prática, você não vai aplicar os nove passos em cada palavra que aparece numa entrevista. Você precisa de **atalhos mentais confiáveis** para tomar decisões rápidas sem perder qualidade.

**Heurísticas de análise** são exatamente isso: regras práticas que aceleram decisões sobre conceitos. Elas não substituem a análise profunda, mas indicam *quando* vale a pena aprofundar e *para onde* olhar primeiro.

**Por que isso importa?** Em sessões de descoberta de domínio, o tempo é limitado e a informação chega desorganizada. Heurísticas bem aplicadas evitam dois extremos: paralisia por análise excessiva e modelos superficiais que ignoram nuances importantes.

**Onde você vai usar isso?** Em entrevistas com especialistas, workshops de Event Storming, revisões de modelos existentes e refatorações de design — sempre que precisar decidir rapidamente se algo é um conceito, como nomeá-lo, ou se deve ser dividido.

---

## 2. Teoria

### O que é uma heurística?

Uma heurística é uma **regra prática baseada em experiência**, não uma lei matemática. Ela aponta uma direção provável, mas pode falhar em casos específicos. Por isso, heurísticas funcionam melhor como **filtros de atenção**: "isso merece investigação?" — não como respostas definitivas.

Pense nelas como os sinais de trânsito da modelagem: não dizem exatamente o que fazer, mas alertam para situações que costumam exigir cuidado.

### Categorias de heurísticas

Organizamos as heurísticas em cinco grupos, alinhados com o que você já estudou neste módulo.

#### Grupo 1 — Heurísticas de identificação

*Como reconhecer que algo é (ou não é) um conceito?*

| Heurística | Pergunta-guia |
|---|---|
| **Verbo no domínio** | Especialistas usam verbos para descrever isso? ("aprovar pedido", "reservar assento") → provável conceito com comportamento |
| **Substantivo com ciclo de vida** | Isso nasce, muda de estado e pode ser encerrado? → candidato forte a conceito |
| **Pergunta "quem?"** | Quando perguntamos "quem faz X no negócio?", a resposta é uma pessoa/papel específico? → o papel ou a entidade que ele manipula pode ser um conceito |
| **Aparece no glossário natural** | Especialistas usam o termo de forma consistente, sem precisar explicar? → já é parte da linguagem ubíqua |

**Intuição:** se o termo aparece em frases completas do dia a dia do negócio ("o pedido foi cancelado porque o pagamento expirou"), provavelmente é um conceito real — não apenas um campo de banco de dados.

#### Grupo 2 — Heurísticas de responsabilidade

*O conceito tem um "dono" claro das suas regras?*

| Heurística | Sinal |
|---|---|
| **Responsabilidade única** | Se você não consegue completar a frase "X é responsável por..." em uma linha, o conceito provavelmente está sobrecarregado |
| **Teste do especialista** | Pergunte ao expert: "Se essa regra quebrar, quem é culpado no negócio?" A resposta aponta para o conceito certo |
| **Regra órfã** | Uma regra que não pertence claramente a nenhum conceito → candidata a **serviço de domínio** ou indica que falta um conceito |
| **Dado sem dono** | Um atributo que ninguém sabe quem atualiza → sinal de responsabilidade mal definida ou conceito mal delimitado |

#### Grupo 3 — Heurísticas de fronteira (split/merge)

*Quando separar ou unir?*

| Heurística | Direção |
|---|---|
| **Mudam juntos?** | Se A e B sempre mudam no mesmo momento e pelas mesmas razões → considere **merge** |
| **Mudam independentemente?** | Se A pode mudar sem B e vice-versa → considere **split** |
| **Invariantes diferentes** | Conceitos com regras que devem sempre valer de formas distintas → provavelmente devem ser separados |
| **Estados independentes** | Se A pode estar "aprovado" enquanto B está "pendente" → são conceitos distintos |
| **Perguntas diferentes** | Se você faz perguntas completamente diferentes sobre A e sobre B → provavelmente são conceitos distintos |
| **Mesma pergunta, respostas conflitantes** | Se dois "conceitos" respondem à mesma pergunta de formas diferentes → provavelmente são o mesmo conceito com nomes diferentes (merge) |

#### Grupo 4 — Heurísticas de relacionamento

*Como conceitos se conectam?*

| Heurística | Aplicação |
|---|---|
| **Navegação natural** | "Dado um Pedido, o que você quer saber primeiro?" → define navegação e cardinalidade |
| **Dono da verdade** | Em um relacionamento, quem é a fonte autoritativa da informação? → define direção e ownership |
| **Dependência de criação** | Se B não pode existir sem A → composição ou agregação forte |
| **Referência fraca** | Se B pode existir e ser referenciado por muitos A sem afetar seu ciclo de vida → associação simples |

#### Grupo 5 — Heurísticas de priorização

*Nem todo conceito merece o mesmo esforço agora.*

| Heurística | Critério |
|---|---|
| **Regra de ouro** | Concentre análise profunda nos conceitos **core** — os que diferenciam o negócio |
| **Teste da dor** | Onde o negócio perde dinheiro, tempo ou qualidade quando algo dá errado? → priorize esse conceito |
| **Teste da mudança** | Conceitos que mudam frequentemente ou têm regras complexas merecem mais atenção na modelagem |
| **Periférico estável** | Conceitos periféricos com regras simples e estáveis podem ter modelagem mais leve |

### Como usar heurísticas na prática

Um fluxo mental útil durante uma sessão de descoberta:

```text
Termo aparece na conversa
        ↓
[Heurística de identificação] → É conceito?
        ↓ sim
[Heurística de priorização] → É core? → análise profunda
        ↓
[Heurística de responsabilidade] → Quem é dono?
        ↓
[Heurística de fronteira] → Um ou vários conceitos?
        ↓
[Heurística de relacionamento] → Como se conecta?
        ↓
Validar com especialista
```

As heurísticas **não eliminam** a validação com especialistas — elas direcionam *onde* e *como* perguntar.

---

## 3. Exemplos Simples

### Exemplo 1 — Sistema de reservas de hotel

Durante uma entrevista, o gerente diz: *"Quando o hóspede faz check-in, o quarto fica ocupado e a reserva muda para ativa."*

**Aplicando heurísticas:**

- **Verbo no domínio:** "faz check-in" → comportamento identificado
- **Estados independentes:** Reserva pode estar "confirmada" enquanto Quarto ainda está "disponível" (antes do check-in) → **conceitos separados** (Reserva e Quarto)
- **Mudam juntos?** No momento do check-in, ambos mudam — mas não sempre. Antes do check-in, são independentes → **não fazer merge**
- **Responsabilidade:** "Quem é responsável por confirmar que o quarto está disponível?" → o conceito **Quarto** (ou um serviço de disponibilidade)

**Decisão rápida:** Reserva e Quarto são conceitos distintos, conectados por um relacionamento, com transição coordenada no check-in.

### Exemplo 2 — E-commerce: "Pedido" e "Entrega"

O especialista usa os dois termos como sinônimos: *"O pedido saiu para entrega"* e *"A entrega do pedido 1234 foi feita"*.

**Aplicando heurísticas:**

- **Mesma pergunta, respostas conflitantes?** Não — usam os termos de forma intercambiável
- **Estados independentes?** Não conseguimos imaginar Pedido "entregue" sem que a entrega também esteja concluída
- **Mudam juntos?** Sim, sempre

**Decisão rápida:** provável **merge** — "Entrega" pode ser um estado ou fase do Pedido, não um conceito separado. Validar com o expert: *"Vocês rastreiam entregas independentemente de pedidos?"*

### Exemplo 3 — Sistema bancário: "Transferência" e "Transação"

O analista propõe dois conceitos. O especialista diz: *"Toda transferência gera uma transação, mas nem toda transação é uma transferência — pagamento de boleto também é transação."*

**Aplicando heurísticas:**

- **Perguntas diferentes?** Sim — "quanto foi transferido?" vs "qual o tipo de movimentação?"
- **Estados independentes?** Transação pode estar "pendente" por motivos que não se aplicam a Transferência
- **Invariantes diferentes?** Transferência exige conta origem e destino; Transação pode ter regras mais amplas

**Decisão rápida:** **split** — Transação é o conceito mais amplo; Transferência é um tipo específico. Relacionamento: Transferência *é um tipo de* Transação.

---

## 4. Casos de Borda

- **Heurística contradiz o especialista:** as heurísticas sugerem merge, mas o expert insiste que são coisas diferentes. Nesse caso, a opinião do expert prevalece — a heurística errou porque não capturou um contexto de negócio que só o especialista conhece.
- **Conceito que parece periférico mas é core:** um campo como "CPF" parece simples, mas em sistemas de saúde ou financeiros, regras de validação e privacidade do CPF podem ser altamente complexas. A heurística de priorização pode enganar se você não conhece bem o domínio.
- **Mudam juntos agora, mas não no futuro:** dois conceitos que hoje sempre mudam juntos podem se separar quando o negócio evolui. Modelos devem ser revisados — heurísticas capturam o estado *atual* do entendimento.
- **Falso positivo de verbo:** "processar" pode ser um verbo técnico genérico, não um comportamento de domínio. Diferencie verbos da linguagem ubíqua dos verbos de implementação ("salvar", "buscar", "enviar email").
- **Conceito sem nome:** às vezes o expert descreve um comportamento importante sem ter um substantivo para ele. A heurística de identificação falha — mas a heurística de responsabilidade ("quem é responsável por X?") pode revelar um conceito oculto que precisa ser nomeado.

---

## 5. Erros Comuns

- **Tratar heurística como regra absoluta:** "mudam juntos, então merge" sem validar com o expert é um atalho perigoso. Heurísticas geram hipóteses, não conclusões.
- **Aplicar todas as heurísticas em tudo:** gastar 30 minutos analisando um conceito periférico porque "a metodologia manda" é desperdício. Use a heurística de priorização primeiro.
- **Ignorar heurísticas e ir direto para código:** pular a análise e modelar baseado em tabelas de banco de dados existentes, sem questionar se os conceitos fazem sentido no domínio.
- **Confundir heurística de identificação com heurística de fronteira:** primeiro decida *se* é conceito; depois decida *quantos* conceitos existem.
- **Não documentar a decisão:** quando uma heurística levou a uma decisão de split ou merge, registre o raciocínio.

---

## 6. Boas Práticas

1. **Comece pela priorização:** identifique os 3–5 conceitos core e aprofunde neles primeiro.
2. **Use heurísticas como perguntas, não afirmações:** transforme “deve ser assim” em perguntas de validação.
3. **Mantenha um catálogo de decisões:** registre nome, heurísticas aplicadas, decisão e validação.
4. **Revise heurísticas após mudanças de negócio:** decisões antigas podem ficar inválidas.
5. **Combine heurísticas:** a combinação é mais confiável do que uma heurística isolada.
6. **Ensine heurísticas ao time:** acelera discussões e aumenta consistência.

---

## 7. Resumo da Aula

- Heurísticas são atalhos práticos que aceleram decisões sem substituir validação com especialistas.
- Funcionam melhor como filtros de atenção e geradores de hipóteses.
- Priorize análise profunda nos conceitos core.
- Combine heurísticas para maior confiabilidade.
- Sempre valide com especialistas e documente decisões.

---

## 8. Exercício

Considere um sistema de **biblioteca universitária**. Durante uma entrevista, a bibliotecária diz:

> "Quando o aluno pega um livro emprestado, geramos um empréstimo. O livro fica com status 'emprestado'. Se o aluno não devolver em 14 dias, o empréstimo fica 'atrasado' e aplicamos uma multa. A multa é calculada por dia de atraso. O aluno pode pagar a multa independentemente de devolver o livro."

Usando as heurísticas desta aula:

1. Liste os **candidatos a conceito** que você identifica (heurísticas de identificação).
2. Para cada par relevante (Empréstimo/Livro, Empréstimo/Multa, Multa/Aluno), aplique as **heurísticas de fronteira** e indique se devem ser conceitos separados ou unidos — justifique com pelo menos duas heurísticas por decisão.
3. Identifique qual conceito é **core** neste domínio e qual é periférico, usando as heurísticas de priorização.
4. Formule **duas perguntas de validação** que você faria à bibliotecária para confirmar suas decisões.

---

## Resposta do Exercício

### 1) Candidatos a conceito (heurísticas de identificação)

- **Aluno**: substantivo + papel claro no domínio (“o aluno pega/ devolve/ paga”).
- **Livro**: substantivo central do domínio + possui **estado** relevante (“emprestado/disponível”).
- **Empréstimo**: substantivo com **ciclo de vida** (“geramos um empréstimo”, “atrasado”) + comportamento/regra (prazo 14 dias).
- **Multa**: substantivo com regra própria (“calculada por dia”) + pode existir/ser paga em momentos específicos.
- **Pagamento (de multa)** (candidato): há um verbo relevante (“pagar”) e uma independência (“pode pagar independentemente de devolver”), sugerindo um evento/registro próprio no domínio.

### 2) Fronteiras (split/merge) com justificativa por heurísticas

#### Empréstimo ↔ Livro: conceitos separados

- **Estados independentes**: Livro pode estar “emprestado” por causa de um empréstimo, mas o Livro continua existindo e sendo o mesmo objeto do acervo; o Empréstimo pode estar “atrasado” enquanto o Livro está “emprestado”.
- **Invariantes diferentes**: Empréstimo tem regra de prazo (14 dias) e atraso; Livro tem regras de acervo/ disponibilidade/ status.
- **Perguntas diferentes**: sobre Livro: “qual status/onde está?”; sobre Empréstimo: “vence quando/está atrasado/quantos dias?”.

#### Empréstimo ↔ Multa: conceitos separados

- **Mudam independentemente**: Empréstimo muda para “atrasado” ao passar 14 dias; Multa muda diariamente (valor por dia) e pode ser quitada em outro momento.
- **Estados/vida própria**: Multa pode ter estados do tipo “em aberto”/“paga” e isso não é o mesmo que o status do Empréstimo.
- **Dono de regra**: “multa é calculada por dia de atraso” é uma regra específica que cabe bem como responsabilidade de Multa.

#### Multa ↔ Aluno: conceitos separados

- **Dono da verdade**: Aluno é a pessoa/papel; Multa é uma obrigação gerada por atraso.
- **Mudam independentemente**: Multa pode ser paga, recalculada ou perdoada sem mudar a identidade do Aluno.
- **Perguntas diferentes**: Aluno: “quem é/está regular?”; Multa: “quanto deve/está paga/quantos dias de atraso?”.

### 3) Core vs periférico (priorização)

- **Core (mais provável): Empréstimo**
  - **Teste da dor**: atraso, devolução e regras de prazo são o coração operacional de uma biblioteca.
  - **Teste da mudança/complexidade**: políticas de prazo/atraso/renovação tendem a evoluir.
- **Periféricos (prováveis):**
  - **Livro**: importante, mas frequentemente mais estável.
  - **Multa/Pagamento**: geralmente extensão do processo (salvo cobrança complexa).

### 4) Duas perguntas de validação

1. **“Pode existir mais de um Empréstimo ativo para o mesmo Livro ao mesmo tempo (por exemplo, reserva/fila), ou o Livro sempre garante exclusividade de um único empréstimo ativo?”**
2. **“Quando a multa é paga, o que acontece com o Empréstimo e com o Livro? A multa para de aumentar imediatamente mesmo se o Livro não for devolvido?”**

