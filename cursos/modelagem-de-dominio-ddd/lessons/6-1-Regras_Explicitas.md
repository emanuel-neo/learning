---
module_number: 6
lesson_in_module: 1
lesson_number: 6-1
lesson_name: Regras Explícitas
captured_date: 2026-07-12
course: modelagem-de-dominio-ddd
---

# Módulo 6 — Modelagem de Regras (Rule Modeling)
## Aula 1: Regras Explícitas (Explicit Rules)

---

## 1. Introdução

Na aula anterior, você viu **Catálogos** — listas de referência que o domínio consulta para validar escolhas e oferecer opções estáveis. Catálogos respondem *"quais opções existem?"* e *"este código é válido?"*.

Agora vamos subir um degrau na complexidade: **regras de negócio explícitas**.

Enquanto um catálogo apenas *fornece* dados de referência, uma regra de negócio **decide** o que pode ou não acontecer, **calcula** um resultado, ou **determina** um comportamento. Regras explícitas são aquelas que o especialista consegue enunciar claramente: *"só sócio adimplente pode emprestar"*, *"desconto máximo é 15%"*, *"pedidos acima de R$ 1000 têm frete grátis"*.

**Por que isso importa:** regras de negócio são a parte mais valiosa e mutável do software. Se elas ficam espalhadas em condicionais soltas pela UI, controllers ou queries SQL, qualquer mudança vira um pesadelo. Modelar regras explicitamente — dar a elas um lar no domínio — é o que separa um sistema que *envelhece bem* de um que *vira uma bola de lama*.

**Onde será útil:** toda aplicação com lógica de negócio — e-commerce, bancos, planos de saúde, sistemas de reserva, ERPs. Sempre que alguém disser *"a regra é que…"*, você terá um lugar para colocar essa regra.

---

## 2. Teoria

### O que é uma regra explícita?

Uma **regra explícita** é uma afirmação de negócio que pode ser expressa em linguagem natural e verificada objetivamente. Ela diz o que **deve**, **pode** ou **não pode** acontecer em uma situação.

> Exemplo: *"Cliente com mais de 3 atrasos não pode alugar um novo livro."*

Características:
- **Declarada**: o especialista consegue dizê-la em palavras.
- **Verificável**: podemos perguntar "esta regra foi satisfeita ou violada?" e obter sim/não.
- **Mutável**: muda quando o negócio muda — e por isso **merece estar explícita no modelo**, não escondida em código.

### Regra explícita ≠ regra implícita

Na **próxima aula** veremos regras implícitas (aquelas que ninguém declara, mas estão lá no comportamento). Por enquanto, foque nas **explícitas**: as que o especialista já verbaliza.

| | Explícita | Implícita |
|---|---|---|
| Fonte | O especialista diz | Você descobre observando |
| Exemplo | "Só gerente pode cancelar pedido" | "Na prática, ninguém cancela após 7 dias" |
| Documentação | Fácil de capturar | Precisa de análise |

### Onde as regras explícitas vivem no modelo?

Depende do tipo de regra:

| Tipo de regra | Lar natural no DDD |
|---|---|
| Validação que protege invariante do agregado | **Dentro do agregado** |
| Regra que atravessa vários agregados | **Serviço de domínio** |
| Regra reutilizável que decide algo | **Especificação** |
| Regra que coordena comportamento | **Política** |
| Condição antes de executar um comando | **Pré-condição no método do agregado** |

O importante agora não é classificar perfeitamente, mas reconhecer: **a regra merece um lugar nomeado**, não um `if` solto no meio de um caso de uso.

### Anatomia de uma regra explícita

Toda regra explícita pode ser decomposta em:
1. **Contexto**: quando/onde a regra se aplica (ex.: "ao cancelar uma reserva")
2. **Condição**: o critério (ex.: "se já passou da data de início")
3. **Consequência**: o que acontece (ex.: "cancelamento requer autorização de gerente")

Em código, isso vira algo como:
```
if (reserva.estaEmAndamento() && usuario.ehOperador()) {
    // autorizado
}
```

Mas o **nome da regra** importa mais que a implementação inicial: `soPodeCancelarComAutorizacaoSeEmAndamento` já comunica a intenção.

### Por que modelar regras explicitamente?

1. **Visibilidade**: outro desenvolvedor (ou IA) encontra a regra sem caçar condicionais.
2. **Testabilidade**: você testa a regra isoladamente, sem precisar rodar o fluxo inteiro.
3. **Mutabilidade**: quando a regra muda, você sabe exatamente onde mexer.
4. **Linguagem ubíqua**: o time usa o mesmo nome da regra nas conversas, no código e nos testes.

---

## 3. Exemplos Simples

### Exemplo 1 — Regra dentro do agregado

Contexto: uma biblioteca. O especialista diz: *"livro com status 'emprestado' não pode ser emprestado de novo."*

```
class Livro {
    private Status status;

    void emprestarPara(Membro membro) {
        if (this.status == EMPRESTADO) {
            throw new RegraViolada("Livro já está emprestado");
        }
        this.status = EMPRESTADO;
    }

    boolean podeSerEmprestado() {
        return this.status == DISPONIVEL;
    }
}
```

### Exemplo 2 — Regra como especificação reutilizável

*"só sócios adimplentes podem fazer empréstimo."*

```
class SocioAdimplente implements Especificacao<Membro> {
    boolean satisfaz(Membro membro) {
        return !membro.temMultasAbertas() && membro.emprestimosAtivos() < 5;
    }
}
```

### Exemplo 3 — Regra no serviço de domínio

*"Cliente com mais de R$ 5000 em compras no mês tem frete grátis."*

```
class ServicoDeFrete {
    boolean temFreteGratis(Cliente cliente, Periodo mes) {
        return cliente.totalComprasNo(mes) > 5000;
    }
}
```

---

## 4. Casos-Limite

1. **Regra que parece explícita mas tem exceções** — *"Só gerente pode cancelar"*, mas supervisor também pode em feriados.
2. **Regra que contradiz outra** — "Cliente VIP tem frete grátis" vs. "Frete grátis só para sul e sudeste". Qual prevalece?
3. **Regra que depende de momento exato** — "Promoção vale até meia-noite". De que fuso?
4. **Regra válida para um contexto, mas não para outro** — Desconto máximo 10% no B2C, 25% no B2B.
5. **Regra que nunca foi questionada** — "Sempre foi assim", mas ninguém sabe o porquê.

---

## 5. Erros Comuns

| Erro | Por que atrapalha | Como evitar |
|---|---|---|
| Regra dentro do caso de uso | A regra some no código de aplicação | Coloque no agregado, serviço ou especificação |
| Regra em comentário | O comentário desatualiza, o código fica mudo | Extraia um método com o nome da regra |
| Magic number sem nome | `if (total > 5000)` — por que 5000? | `LIMITE_FRETE_GRATIS = 5000` |
| Uma regra em vários lugares | Mudar em um, esquecer no outro | Um único ponto de verdade |
| Confundir regra com validação de campo | Campo obrigatório não é regra de negócio | Validação técnica na borda; regra no domínio |

---

## 6. Boas Práticas

1. Nomeie a regra com a linguagem do negócio
2. Extraia a regra para um método assim que aparecer um `if` com significado de negócio
3. Prefira uma pergunta (`podeEmprestar()`) a uma exceção genérica
4. Documente a precedência quando regras conflitam
5. Coloque constantes mágicas com nome e justificativa
6. Teste a regra isoladamente
7. Comece explícito mesmo para regras "óbvias"

---

## 7. Resumo da Aula

- **Regra explícita** é uma afirmação de negócio que o especialista consegue declarar.
- Ela merece um **lar nomeado** no modelo: agregado, serviço, especificação ou política.
- Regras explícitas são **testáveis**, **visíveis** e **mutáveis**.
- Anatomia: contexto + condição + consequência.
- Cuidado com exceções, contradições e regras "óbvias" não documentadas.

---

## 8. Exercício

Você está modelando um sistema de **estacionamento**. O especialista declarou as seguintes regras:

1. "Veículo não pode ficar mais de 12 horas no mesmo dia."
2. "Mensalista tem desconto de 50% na diária."
3. "Se o estacionamento estiver lotado (100% das vagas ocupadas), a entrada é bloqueada."
4. "Cliente com mais de 3 multas por atraso no pagamento perde o benefício de mensalista."

**Tarefa:** para cada regra acima, responda:
- A) Ela é explícita ou precisaria ser descoberta?
- B) Onde ela deveria viver no modelo (agregado, serviço de domínio, especificação, política)?
- C) Qual seria um bom nome para ela em código?

Justifique cada escolha em uma frase.

---

## 9. Resposta do Exercício

### Regra 1: "Veículo não pode ficar mais de 12 horas no mesmo dia."

- **A) Explícita?** Sim. O especialista declarou claramente o limite.
- **B) Onde vive?** **Dentro do agregado** (ex.: `Estadia` ou `Ticket`). O próprio agregado conhece seu horário de entrada e pode calcular se já excedeu 12h no dia. É um invariante do ticket de estacionamento.
- **C) Nome em código:** `veiculoExcedeuLimiteDiario()` ou `podePermanececer()`.

**Justificativa:** a regra protege um invariante interno do ticket (duração máxima), então pertence ao agregado que gerencia a permanência do veículo.

### Regra 2: "Mensalista tem desconto de 50% na diária."

- **A) Explícita?** Sim. O especialista declarou o percentual.
- **B) Onde vive?** **Política** ou **Especificação**. O cálculo de desconto pode variar (mensalista, conveniado, promoção) e conviver em uma `PoliticaDeDesconto`.
- **C) Nome em código:** `PoliticaDeDescontoMensalista` ou `CalculadorDeDiaria.comDescontoPara(membro)`.

**Justificativa:** a regra de desconto pode mudar independentemente do ticket e pode ser reutilizada em diferentes contextos (emissão, relatório, reembolso).

### Regra 3: "Se o estacionamento estiver lotado (100% das vagas ocupadas), a entrada é bloqueada."

- **A) Explícita?** Sim. O especialista declarou a condição e a consequência.
- **B) Onde vive?** **Serviço de domínio** (ex.: `ServicoDeControleDeAcesso`). A regra coordena o estado atual das vagas (um agregado ou todos os tickets ativos) com a decisão de permitir entrada. Atravessa o conceito de "vaga" e "ticket".
- **C) Nome em código:** `ServicoDeControleDeAcesso.entradaPermitida()` ou `Estacionamento.temVagaDisponivel()`.

**Justificativa:** a regra precisa consultar o conjunto de tickets ativos para saber se há vagas — isso atravessa vários agregados, então serviço de domínio é mais adequado.

### Regra 4: "Cliente com mais de 3 multas por atraso no pagamento perde o benefício de mensalista."

- **A) Explícita?** Sim. O especialista declarou a condição numérica e a consequência.
- **B) Onde vive?** **Especificação** (ex.: `MensalistaElegivel`). A regra pode ser perguntada em vários momentos (ao renovar mensalidade, ao processar pagamento, ao emitir novo ticket). Ser uma especificação reutilizável permite isso.
- **C) Nome em código:** `MensalistaElegivel.satisfaz(cliente)` ou `Cliente.podeSerMensalista()`.

**Justificativa:** a regra é uma condição reutilizável que pode ser usada em diferentes fluxos (cadastro, renovação, bloqueio), e uma especificação encapsula isso perfeitamente.