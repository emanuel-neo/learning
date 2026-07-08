---
module_number: 4
lesson_in_module: 6
lesson_number: 4-6
lesson_name: Alta Coesão
captured_date: 2026-07-08
course: modelagem-de-dominio-ddd
---

## Introdução

Nesta aula, o foco é **Alta Coesão (High Cohesion)** em Análise Orientada a Objetos (OOA).

Você aprendeu a:

- Manter responsabilidades que “pertencem juntas” no mesmo lugar
- Evitar classes/módulos “faz-tudo”

Por que isso importa:

- Aumenta legibilidade e clareza do modelo
- Reduz efeitos colaterais e mudanças em cascata
- Facilita evoluir o design sem quebrar regras de negócio

## Teoria

**Coesão** é o “quão bem as partes de algo combinam entre si” para cumprir um propósito claro.

- **Alta coesão**: uma classe/módulo tem um objetivo bem definido; suas operações são fortemente relacionadas a esse objetivo.
- **Baixa coesão**: a classe/módulo vira um “depósito” de responsabilidades diferentes, com muitas razões para mudar.

Heurísticas práticas:

- Se você descreve uma classe com “**e**” demais (“faz A e B e C…”), tende a estar pouco coesa.
- Se uma classe tem muitas razões diferentes para mudar, a coesão provavelmente está baixa.

Em modelagem de domínio, alta coesão ajuda porque:

- Regras e comportamentos ficam perto dos dados/estado que protegem
- O modelo fica mais expressivo (o domínio “fala” pelo design)
- Mudanças no negócio tendem a afetar menos pontos

## Exemplos simples

### Exemplo: domínio de pedidos

**Pouco coeso**:

- Um “PedidoService” que calcula totais, valida cupons, decide se pode cancelar, envia e-mail, registra auditoria e fala com gateway de pagamento.

Problema: mistura responsabilidades de domínio, aplicação e infraestrutura.

**Mais coeso**:

- O **Pedido** concentra regras ligadas ao seu estado (por exemplo, “pode cancelar?”).
- Uma **política/regra de desconto** concentra decisões de desconto (por exemplo, elegibilidade de cupom).
- Um componente de **notificação** cuida de envio de e-mail (normalmente fora do domínio).

Objetivo: agrupar o que muda junto e separar o que muda por motivos diferentes — sem “microclasses” por esporte.

## Casos de borda (edge cases)

- **Alta coesão local, baixa coesão global**: classes podem ser internamente coesas, mas com limites errados (responsabilidades no conceito errado). Isso costuma indicar linguagem ubíqua confusa.
- **“God Object” disfarçado**: nomes vagos (“GerenciadorDeTudo”) mascaram baixa coesão; se não dá para nomear bem, desconfie.
- **Coesão vs performance**: otimizações podem tentar juntar responsabilidades. Prefira otimizar preservando limites (domínio vs infraestrutura).

## Erros comuns

- Confundir coesão com “tamanho”
- Criar “Utils” genéricos como forma de organizar (normalmente sinal de baixa coesão)
- Colocar regra de domínio no lugar conveniente (ex.: controller), espalhando comportamento

## Boas práticas

- **Nome como teste**: se não dá para nomear claramente, há mistura de responsabilidades.
- **Agrupe pelo motivo de mudança**: coisas com motivos diferentes para mudar devem ficar separadas.
- **Domínio rico em comportamento** (quando fizer sentido): regras perto do estado aumentam coesão.
- Evite responsabilidades técnicas dentro do domínio (serialização, persistência, logging, IO).

## Resumo

- Alta coesão = responsabilidades relacionadas e propósito claro.
- Ajuda a manter o modelo expressivo, seguro para mudanças e com menos efeito cascata.
- Sinais de baixa coesão: “faz tudo”, muitos “e”, nome vago, muitas razões para mudar.

## Exercício

Escolha um domínio simples (ex.: carrinho de compras, reserva de sala, assinatura de streaming).

Para **3 classes/conceitos**, escreva:

- Propósito em 1 frase
- 3 responsabilidades
- 1 responsabilidade que você deliberadamente NÃO colocaria nele (e onde colocaria)

## Resposta (exemplo)

Domínio escolhido: **Reserva de sala de reunião**.

### 1) `Reserva`

**Propósito (1 frase)**  
Representar uma reserva específica de uma sala em um intervalo de tempo, garantindo regras do ciclo de vida da reserva.

**3 responsabilidades**
- Manter o estado essencial da reserva (sala, período, solicitante, status).
- Validar transições do ciclo de vida (ex.: de “ativa” para “cancelada”) conforme regras do domínio.
- Expor decisões do domínio baseadas no estado (ex.: “pode cancelar agora?”).

**1 responsabilidade que NÃO colocaria aqui**  
Enviar e-mail de confirmação/cancelamento.  
**Onde colocaria**: em um componente de notificação/aplicação (fora do domínio), reagindo ao resultado do caso de uso ou a um evento de domínio.

### 2) `Sala`

**Propósito (1 frase)**  
Representar a sala e suas características relevantes para reservas.

**3 responsabilidades**
- Guardar atributos que influenciam reserva (capacidade, recursos, local).
- Fornecer informações para validações (ex.: “tem projetor?”, “capacidade mínima?”).
- Definir restrições próprias da sala (ex.: horários bloqueados para manutenção), se essas regras pertencerem ao conceito “Sala”.

**1 responsabilidade que NÃO colocaria aqui**  
Verificar conflitos entre várias reservas existentes (consulta ao “calendário” de reservas).  
**Onde colocaria**: em uma política/serviço de domínio (ou especificação) que avalie disponibilidade com base em um conjunto de reservas.

### 3) `PoliticaDeDisponibilidade` (ou `DisponibilidadeDeSala`)

**Propósito (1 frase)**  
Decidir se uma sala está disponível para um período solicitado, aplicando as regras de conflito e bloqueios.

**3 responsabilidades**
- Avaliar se existe sobreposição de períodos com reservas já existentes.
- Considerar bloqueios (manutenção, feriados internos, regras especiais).
- Produzir uma decisão explicável (disponível/indisponível e por quê).

**1 responsabilidade que NÃO colocaria aqui**  
Persistir/consultar dados diretamente em banco.  
**Onde colocaria**: em repositórios/infraestrutura; a política recebe os dados necessários (ou colabora com interfaces).

