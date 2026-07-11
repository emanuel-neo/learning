---
module_number: 3
lesson_in_module: 2
lesson_number: 3-2
lesson_name: Conceitos Centrais vs Periféricos
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Aula: Conceitos Centrais vs Periféricos
**Módulo 3 — Concept Analysis**

---

## 1. Introdução

Na aula anterior, você aprendeu a decompor qualquer conceito em cinco partes: **nome**, **responsabilidades**, **comportamentos**, **estado** e **restrições**. Isso é poderoso — mas também consome tempo. Um glossário de 40 conceitos analisados com o mesmo nível de detalhe pode levar semanas, e nem todos merecem esse investimento.

**O que vamos aprender hoje:** Como distinguir **conceitos centrais** (core) dos **periféricos** (peripheral) e priorizar onde investir sua energia de análise.

**Por que isso importa?** Domínios reais têm dezenas ou centenas de conceitos. Se você tratar todos como iguais, vai gastar tempo demais em detalhes irrelevantes e de menos nos conceitos que realmente definem o negócio. Priorizar é uma habilidade de modelador — não de burocrata.

**Onde será útil?** Ao decidir qual conceito merece anatomia completa, ao planejar entrevistas com especialistas, ao escolher onde aplicar regras rigorosas e ao preparar o terreno para padrões táticos do DDD (Módulo 5) e para o DDD estratégico (Módulo 10).

---

## 2. Teoria

### O problema da lista plana

Depois do Knowledge Crunching, você provavelmente tem algo assim:

```
Pedido, Item, Cliente, Cupom, Endereço, Categoria,
Frete, Pagamento, NotaFiscal, Usuário, Carrinho,
Estoque, Fornecedor, Devolução, Avaliação...
```

Todos parecem importantes. Mas pergunte ao especialista: *"Se o sistema só pudesse fazer uma coisa perfeitamente, qual seria?"* A resposta revela o **coração** do domínio.

Conceitos não nascem iguais. Alguns são o **motivo do sistema existir**; outros existem para **apoiar** esses centrais.

---

### Core Concepts (conceitos centrais)

Um conceito é **central** quando:

| Critério | Pergunta-guia |
|---|---|
| **Valor de negócio** | Este conceito representa o que o negócio vende ou entrega? |
| **Diferenciação** | É aqui que a empresa se diferencia da concorrência? |
| **Complexidade** | As regras mais difíceis e sutis vivem aqui? |
| **Atenção dos especialistas** | Os experts passam mais tempo discutindo este conceito? |
| **Frequência nos cenários** | Aparece em quase todo fluxo de negócio importante? |
| **Risco** | Erros aqui causam prejuízo financeiro, legal ou reputacional? |

**Conceitos centrais** são onde o domínio "acontece de verdade". Modelá-los mal significa construir o sistema errado.

**Exemplos por domínio:**

| Domínio | Conceitos centrais |
|---|---|
| E-commerce | `Pedido`, `Carrinho`, `Pagamento` |
| Biblioteca | `Empréstimo`, `Exemplar` |
| Hospital | `Consulta`, `Prescrição`, `Internação` |
| Banco | `Conta`, `Transferência`, `Empréstimo` |

---

### Peripheral Concepts (conceitos periféricos)

Um conceito é **periférico** quando:

| Critério | Pergunta-guia |
|---|---|
| **Suporte** | Existe principalmente para servir um conceito central? |
| **Simplicidade** | Tem poucas regras e comportamentos previsíveis? |
| **Commodity** | Poderia ser substituído por solução genérica sem perder diferenciação? |
| **Estabilidade** | Raramente muda ou gera discussão com especialistas? |
| **Baixo risco** | Erros aqui são incômodos, mas não catastróficos? |

**Conceitos periféricos** são necessários, mas não definem o negócio. Modelá-los com profundidade excessiva é desperdício; modelá-los de forma descuidada pode gerar bugs chatos, mas raramente destrói o produto.

**Exemplos por domínio:**

| Domínio | Conceitos periféricos |
|---|---|
| E-commerce | `Endereço`, `Categoria`, `Avaliação` |
| Biblioteca | `Categoria do Livro`, `Multa` (às vezes) |
| Hospital | `Contato de Emergência`, `TipoSanguíneo` |
| Banco | `Agência`, `Moeda` |

---

### O espectro, não a caixa

Core e peripheral **não são rótulos binários absolutos**. Pense num espectro:

```
PERIFÉRICO ◄────────────────────────────► CENTRAL
   baixa prioridade de análise          máxima prioridade
```

Alguns conceitos ficam no **meio** — importantes, mas não no coração. Exemplo: `Cupom` num e-commerce pode ser central (se descontos são o diferencial do negócio) ou periférico (se é só um detalhe do checkout).

A classificação depende do **contexto do negócio**, não de regras universais.

---

### Como classificar: o teste dos três círculos

Uma heurística prática para classificar conceitos:

```
        ┌─────────────────┐
        │  Cenários de    │
        │  negócio        │
        └────────┬────────┘
                 │
    ┌────────────┼────────────┐
    │            │            │
    ▼            ▼            ▼
┌───────┐  ┌──────────┐  ┌──────────┐
│Aparece│  │ Regras   │  │ Experts  │
│ em    │  │ complexas│  │ discutem │
│muitos │  │ ou       │  │ com      │
│fluxos?│  │ críticas?│  │ paixão?  │
└───┬───┘  └────┬─────┘  └────┬─────┘
    │           │             │
    └───────────┼─────────────┘
                │
                ▼
         2-3 "sim" → CORE
         0-1 "sim" → PERIPHERAL
         ambíguo   → MÉDIO (analisar depois)
```

Para cada conceito do glossário, responda:

1. Aparece em **muitos** cenários de negócio importantes?
2. Tem **regras complexas** ou consequências graves se violadas?
3. Os **especialistas** demonstram interesse ou preocupação especial com ele?

- **3 "sim"** → Core, anatomia completa imediatamente
- **2 "sim"** → Provavelmente core ou médio-alto
- **1 "sim"** → Provavelmente periférico ou médio-baixo
- **0 "sim"** → Periférico, anatomia resumida

---

### Níveis de análise por classificação

A classificação define **quanto** você investe na anatomia:

| Classificação | Nível de análise | O que documentar |
|---|---|---|
| **Core** | Anatomia completa | 5 dimensões + cenários + restrições inter-conceito |
| **Médio** | Anatomia parcial | Nome, responsabilidade, comportamentos principais |
| **Peripheral** | Ficha resumida | Nome, responsabilidade em uma linha, restrições óbvias |

**Ficha resumida (periférico):**

```
Conceito: Endereço
Classificação: Periférico
Responsabilidade: Representar localização para entrega ou cobrança
Restrições: CEP válido; campos obrigatórios conforme país
Notas: Provavelmente Value Object — detalhar no Módulo 5
```

**Ficha completa (core):** a que você preencheu na aula anterior para `Empréstimo`.

---

### Core não significa "grande" ou "com muitos campos"

Um erro de intuição: achar que conceito central = conceito complexo em código.

`Pedido` pode ter 5 campos e ser central. `Log de Auditoria` pode ter 20 campos e ser periférico.

O que define é **importância no domínio**, não tamanho técnico.

---

### Relação com o que vem depois

| Agora (Módulo 3) | Depois (Módulos futuros) |
|---|---|
| Core vs Peripheral **conceitos** | Core Domain vs Supporting Domain (Módulo 10) |
| Priorizar análise | Priorizar investimento de equipe e arquitetura |
| Onde fazer anatomia completa | Onde aplicar padrões ricos (Agregados, Domain Services) |

Hoje você classifica **conceitos**. No Módulo 10, classificará **subdomínios inteiros**. A lógica é a mesma — foco onde importa — mas em escalas diferentes.

---

## 3. Exemplos Simples

### Exemplo 1 — E-commerce de moda

Glossário descoberto: `Pedido`, `Item`, `Cliente`, `Endereço`, `Cupom`, `Categoria`, `Tamanho`, `Cor`, `Frete`, `Pagamento`, `Devolução`, `Avaliação`.

**Classificação:**

| Conceito | Classificação | Justificativa |
|---|---|---|
| `Pedido` | **Core** | Coração do negócio; coordena compra inteira |
| `Item` | **Core** | Regras de preço, estoque, promoção |
| `Pagamento` | **Core** | Risco financeiro; regras críticas |
| `Devolução` | **Core/Médio** | Importante em moda (alta taxa de devolução) |
| `Cupom` | **Médio** | Relevante, mas não é o diferencial se não for promoções agressivas |
| `Frete` | **Médio** | Necessário, mas frequentemente terceirizado |
| `Cliente` | **Médio** | Importante, mas muitas vezes CRUD simples |
| `Endereço` | **Periférico** | Suporta entrega; poucas regras próprias |
| `Categoria` | **Periférico** | Organização de catálogo |
| `Tamanho`, `Cor` | **Periférico** | Atributos de produto |
| `Avaliação` | **Periférico** | Nice-to-have; baixo risco |

**Decisão de análise:** começar anatomia completa em `Pedido`, `Item` e `Pagamento`. `Devolução` recebe atenção se o especialista confirmar que é diferencial competitivo.

---

### Exemplo 2 — Sistema de biblioteca (continuação da aula anterior)

| Conceito | Classificação | Justificativa |
|---|---|---|
| `Empréstimo` | **Core** | Especialista descreveu como conceito central; regras de prazo, limite, atraso |
| `Exemplar` | **Core** | Disponibilidade é o coração operacional |
| `Usuário` | **Médio** | Necessário, mas regras simples (limite de 3 empréstimos é inter-conceito) |
| `Livro` | **Médio** | Catálogo importante, mas mais estável |
| `Multa` | **Médio/Periférico** | Depende se multas são complexas ou só valor fixo |
| `Categoria` | **Periférico** | Organização do acervo |
| `Endereço do Usuário` | **Periférico** | Dado de contato |

**Decisão:** você já fez anatomia completa de `Empréstimo` (core). Próximo: `Exemplar`. `Usuário` recebe análise parcial.

---

### Exemplo 3 — Quando a classificação surpreende

Num marketplace de freelancers, a equipe assumiu que `Perfil do Freelancer` era core. Nas entrevistas, os especialistas falavam **90% do tempo** sobre `Contrato`, `Escrow` (retenção de pagamento) e `Disputa`.

Reclassificação:

| Conceito | Classificação inicial | Classificação corrigida |
|---|---|---|
| `Perfil do Freelancer` | Core | **Médio** — necessário, mas commodity |
| `Contrato` | Médio | **Core** — define obrigações e prazos |
| `Escrow` | Médio | **Core** — dinheiro retido é o diferencial de confiança |
| `Disputa` | Periférico | **Core** — regras complexas; alto risco |

**Lição:** a classificação vem do **domínio**, não da sua intuição técnica. Ouça onde os especialistas gastam energia.

---

## 4. Casos de Borda

### Conceito periférico que vira core

`Notificação` parece periférica — até o domínio ser **comunicação de emergência** (hospital, segurança). Contexto muda tudo. Reavalie quando o negócio mudar.

### Conceito core que parece simples

`Status` de um pedido pode parecer um campo simples. Mas se o domínio tem 12 status com regras diferentes por estado (Módulo 8), `Status` ou o próprio `Pedido` merece análise profunda.

### Dois conceitos core competindo

Em um ERP, `Fatura` e `Pedido` podem ser ambos centrais. Não force hierarquia artificial — documente ambos como core e analise a **relação** entre eles (aula futura: *Discovering Relationships*).

### Conceito que é core em um contexto e periférico em outro

`Cliente` é core num CRM, mas periférico num gateway de pagamento (lá, `Transação` é core). Isso antecipa **Bounded Contexts** — o mesmo termo pode ter classificações diferentes em contextos diferentes.

### Glossário pequeno (menos de 10 conceitos)

Com poucos conceitos, classifique mesmo assim. Mesmo 8 conceitos se beneficiam de priorização — você saberá onde começar a anatomia.

### Conceito "médio" indefinido

Se após o teste dos três círculos o conceito ficar ambíguo, deixe como **médio** e avance. Na análise de relacionamentos (aula 3-6), a posição no modelo frequentemente esclarece a importância.

---

## 5. Erros Comuns

### Tratar tudo como core

**Erro:** analisar anatomia completa dos 50 conceitos do glossário.

**Problema:** paralisia por análise; entrega atrasada; energia gasta onde não importa.

**Como evitar:** classifique **antes** de analisar. Reserve anatomia completa para 20–30% dos conceitos (geralmente menos).

---

### Tratar core como periférico por preguiça

**Erro:** fazer ficha resumida de `Pedido` porque "já entendo e-commerce".

**Problema:** suposições não testadas em regras que parecem óbvias — e frequentemente não são.

**Como evitar:** conceitos core **sempre** recebem anatomia completa e validação com especialista, mesmo em domínios que você acha conhecer.

---

### Classificar sozinho, sem o domínio

**Erro:** decidir core/periférico apenas pela experiência técnica.

**Problema:** você otimiza para o que é fácil de implementar, não para o que importa ao negócio.

**Como evitar:** valide a classificação com uma pergunta ao especialista: *"Se tivéssemos que simplificar o sistema e cortar funcionalidades, o que seria intocável?"*

---

### Confundir frequência na UI com importância no domínio

**Erro:** classificar `Tela de Configurações` como core porque o usuário acessa todo dia.

**Problema:** telas ≠ conceitos. Configuração de tema é periférica mesmo sendo acessada frequentemente.

**Como evitar:** classifique **conceitos de domínio**, não telas ou endpoints.

---

### Nunca revisar a classificação

**Erro:** tratar a classificação inicial como definitiva.

**Problema:** o negócio evolui; um conceito médio pode virar core (ex.: compliance vira central após nova regulamentação).

**Como evitar:** revise a classificação ao final de cada ciclo de Knowledge Crunching ou quando o negócio mudar significativamente.

---

## 6. Boas Práticas

### Classifique cedo, refine depois

Logo após montar o glossário (Módulo 2), faça uma **classificação preliminar** em 30 minutos. Não precisa ser perfeita — precisa direcionar o trabalho.

### Use tags visuais no glossário

```
🔴 Core      — anatomia completa
🟡 Médio     — anatomia parcial
⚪ Periférico — ficha resumida
```

Facilita ver de relance onde investir tempo.

### Alinhe com especialistas em 15 minutos

Mostre a lista classificada e pergunte: *"Concorda com o que marcamos como intocável? Falta algo?"* Uma conversa curta evita semanas de análise mal direcionada.

### Analise core em ordem de dependência

Se `Item` depende de `Pedido` para fazer sentido, comece por `Pedido`. Conceitos core que são "pais" de outros merecem prioridade na ordem de análise.

### Documente o **porquê** da classificação

Não basta marcar 🔴. Escreva uma linha: *"Core porque coordena todo o fluxo de compra e concentra regras de negócio críticas."* Isso ajuda revisões futuras e onboarding de novos membros.

### Aceite imperfeição nos periféricos

Conceitos periféricos **podem** ter lacunas `[?]` por mais tempo. Isso é intencional — resolva quando o conceito central que eles servem estiver maduro.

---

## 7. Resumo da Aula

- Nem todos os conceitos do glossário merecem o mesmo nível de análise.
- **Conceitos centrais (core)** representam o coração do negócio: alto valor, complexidade, risco e atenção dos especialistas.
- **Conceitos periféricos** apoiam os centrais: necessários, mas com menor diferenciação e risco.
- A classificação é um **espectro**, não uma caixa binária — muitos conceitos ficam no meio.
- Use o **teste dos três círculos**: frequência em cenários, complexidade de regras, interesse dos experts.
- A classificação define o **nível de anatomia**: completa (core), parcial (médio), resumida (periférico).
- Valide a classificação com especialistas — o domínio decide, não a conveniência técnica.
- Revise quando o negócio evoluir.

---

## 8. Exercício

Considere um sistema de **reservas de restaurante** com o seguinte glossário descoberto no Knowledge Crunching:

`Reserva`, `Mesa`, `Cliente`, `Cardápio`, `Item do Cardápio`, `Horário de Funcionamento`, `Lista de Espera`, `Ocorrência` (no-show), `Preferência Alimentar`, `Garçom`, `Turno`

Para cada conceito:

1. Classifique como **Core**, **Médio** ou **Periférico**
2. Justifique em **uma frase** usando pelo menos um dos critérios da aula
3. Indique o **nível de anatomia** recomendado (completa, parcial ou resumida)
4. Defina a **ordem de análise** dos conceitos core — qual você analisaria primeiro, segundo e terceiro? Por quê?

**Dica:** imagine que o dono do restaurante disse: *"O que me tira o sono é mesa vazia quando tem gente na fila, e gente que reserva e não aparece."*

---

## Resposta do Exercício

### Contexto do especialista

O dono do restaurante revelou duas dores centrais:

1. **Mesa vazia com gente na fila** → conecta `Mesa`, `Lista de Espera` e `Reserva`
2. **Reserva sem comparecimento (no-show)** → conecta `Reserva` e `Ocorrência`

Essas declarações são o critério principal de classificação — não a intuição técnica.

---

### Classificação completa

| Conceito | Classificação | Justificativa | Nível de anatomia |
|---|---|---|---|
| `Reserva` | 🔴 **Core** | É o fluxo principal do sistema e concentra as regras que o dono mais teme (no-show). | Completa |
| `Mesa` | 🔴 **Core** | É o recurso escasso que o dono quer otimizar — "mesa vazia" é a dor explícita. | Completa |
| `Lista de Espera` | 🔴 **Core** | Resolve diretamente a dor "gente na fila com mesa vazia"; regras de encaixe são complexas. | Completa |
| `Ocorrência` (no-show) | 🔴 **Core** | O dono citou no-show como preocupação central; regras de penalidade e liberação de mesa são críticas. | Completa |
| `Cliente` | 🟡 **Médio** | Necessário em todo fluxo de reserva, mas regras próprias são simples (dados de contato, histórico). | Parcial |
| `Turno` | 🟡 **Médio** | Define janelas de disponibilidade para `Reserva` e `Mesa`, mas muda pouco e tem regras estáveis. | Parcial |
| `Garçom` | 🟡 **Médio** | Relevante para operação do salão, mas não aparece nas dores do dono sobre reservas. | Parcial |
| `Horário de Funcionamento` | ⚪ **Periférico** | Restrição de suporte que limita quando reservas podem existir; poucas regras próprias. | Resumida |
| `Cardápio` | ⚪ **Periférico** | Dado de catálogo estável; não impacta o fluxo de reserva nem as dores citadas. | Resumida |
| `Item do Cardápio` | ⚪ **Periférico** | Atributo de catálogo sem regras complexas no contexto de reservas. | Resumida |
| `Preferência Alimentar` | ⚪ **Periférico** | Informação útil para experiência, mas não central para ocupação de mesas ou no-show. | Resumida |

---

### Detalhamento por conceito

#### 🔴 Core

**Reserva**
- Aparece em quase todo cenário de negócio do sistema
- Regras complexas: confirmação, cancelamento, tolerância de atraso, no-show
- O dono mencionou explicitamente reservas que não se concretizam

**Mesa**
- Recurso finito que o negócio precisa maximizar
- Estado (livre, ocupada, reservada) é central para resolver "mesa vazia"
- Toda `Reserva` e toda entrada da `Lista de Espera` depende de mesa disponível

**Lista de Espera**
- Resposta direta à dor "gente na fila com mesa vazia"
- Regras de prioridade, tempo de espera e encaixe quando mesa libera
- Interage com `Reserva`, `Mesa` e `Ocorrência` (no-show libera mesa → oportunidade de encaixe)

**Ocorrência (no-show)**
- Segunda dor explícita do dono
- Consequências: liberação de mesa, possível penalidade ao `Cliente`, impacto em política de reservas
- Regras sobre quando registrar, tolerância de atraso vs. no-show `[?]`

#### 🟡 Médio

**Cliente**
- Participa de todo fluxo, mas a responsabilidade principal é identificar quem reserva
- Regras inter-conceito (ex.: bloquear cliente com muitos no-shows) dependem de `Ocorrência` estar analisada

**Turno**
- Define períodos de serviço (almoço, jantar) que afetam disponibilidade
- Importante, mas estável — muda raramente

**Garçom**
- Operacional do salão; pode ser periférico se o sistema focar apenas em reservas
- Mantido como médio porque restaurantes frequentemente associam mesa a garçom/turno na operação

#### ⚪ Periférico

**Horário de Funcionamento**, **Cardápio**, **Item do Cardápio**, **Preferência Alimentar**
- Dados de suporte ou catálogo
- Poucas regras próprias no contexto de reservas
- Fichas resumidas suficientes até os conceitos core estarem maduros

---

### Ordem de análise dos conceitos core

| Ordem | Conceito | Por quê |
|---|---|---|
| **1º** | `Mesa` | É o **recurso fundamental** — toda dor do dono gira em torno de mesa vazia ou ocupada; sem entender `Mesa`, os outros conceitos não têm onde "aterrizar" |
| **2º** | `Reserva` | É a **ação principal** sobre a mesa — bloqueia disponibilidade e inicia o compromisso com o cliente |
| **3º** | `Lista de Espera` | É o **mecanismo alternativo** de ocupação — só faz sentido depois de entender mesa e reserva, pois compete pelo mesmo recurso |
| **4º** | `Ocorrência` (no-show) | É uma **exceção que altera o estado** de Reserva e Mesa — analisar por último porque depende dos três anteriores para modelar consequências (liberar mesa → encaixar da fila) |

**Lógica da ordem:**

```
Mesa (recurso)
  ↓
Reserva (compromisso sobre o recurso)
  ↓
Lista de Espera (demanda alternativa pelo recurso)
  ↓
Ocorrência (evento que devolve o recurso ao pool)
```

---

### Glossário visual sugerido

```
🔴 Reserva          — anatomia completa (2º na ordem)
🔴 Mesa             — anatomia completa (1º na ordem)
🔴 Lista de Espera  — anatomia completa (3º na ordem)
🔴 Ocorrência       — anatomia completa (4º na ordem)
🟡 Cliente          — anatomia parcial
🟡 Turno            — anatomia parcial
🟡 Garçom           — anatomia parcial
⚪ Horário de Funcionamento — ficha resumida
⚪ Cardápio         — ficha resumida
⚪ Item do Cardápio — ficha resumida
⚪ Preferência Alimentar   — ficha resumida
```

---

### Cenários de validação com o dono

| # | Pergunta para confirmar classificação |
|---|---|
| 1 | "Se cortássemos funcionalidades, reservas e controle de mesas seriam intocáveis?" → valida core |
| 2 | "Cardápio impacta como vocês decidem ocupar mesas?" → provavelmente não → valida periférico |
| 3 | "Quando alguém não aparece, o que acontece com a mesa e com a fila?" → valida ordem Ocorrência por último |
| 4 | "Garçom influencia reservas ou só operação depois que o cliente senta?" → pode rebaixar Garçom para periférico |

---

### O que essa resposta demonstra

| Técnica aplicada | Onde |
|---|---|
| Classificação guiada pela fala do especialista | Dores do dono como critério principal |
| Teste dos três círculos | Tabela de classificação |
| Níveis de anatomia por classificação | Coluna "Nível de anatomia" |
| Ordem por dependência de conceitos | Seção "Ordem de análise" |
| Espectro (não binário) | Garçom e Turno como médio, não forçados para extremos |
| Lacunas documentadas | `[?]` em tolerância de atraso vs. no-show |
