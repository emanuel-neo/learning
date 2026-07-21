---
module_number: 2
lesson_in_module: 5
lesson_number: 2-5
lesson_name: Lifecycle (Awake, Start, Update)
captured_date: 2026-07-21
course: unity
---

# Lição 2.5 — Lifecycle (Awake, Start, Update)

**Tópico 2:** Introdução à Engine Unity  
**Objetivo:** Executar código nos momentos corretos do ciclo de vida  
**Pré-requisito:** Lição 2.4 — Scripts e MonoBehaviour

---

## 1. Introdução

Na aula 2.4 você criou o `CardProxy`, anexou como componente e preencheu campos no Inspector. O script **existia** na cena — mas ainda não falamos **quando** o código dele roda.

Nesta aula você vai aprender o **ciclo de vida** do `MonoBehaviour`: os métodos que a Unity chama sozinha em momentos específicos — principalmente `Awake`, `Start`, `Update` e `LateUpdate`.

**Por que importa?** Se você inicializar no momento errado, a carta pode ler dados que ainda não existem, ou gastar CPU todo frame sem necessidade. No card game, setup (IDs, referências) e lógica por frame (animações, input depois) precisam de ganchos diferentes.

**Onde usa?** Em quase todo script: `CardProxy` no `Awake`/`Start`, layouts da mão no `Update` (quando fizer sentido), e, mais à frente, sincronização com rede em momentos controlados — não “espalhado” em qualquer lugar.

---

## 2. Teoria

### 2.1 A Unity chama; você implementa

Em um `MonoBehaviour`, métodos com nomes especiais são **mensagens de ciclo de vida**. Você não chama `Start()` manualmente no Play Mode — a engine chama quando chega a hora.

```csharp
public class CardProxy : MonoBehaviour
{
    void Awake() { /* ... */ }
    void Start() { /* ... */ }
    void Update() { /* ... */ }
}
```

Se o método não existir, a Unity simplesmente não chama nada daquele tipo nesse script. Se existir com a assinatura certa, ela entra na fila.

### 2.2 Ordem mental: nascer → preparar → viver frame a frame

Pense no GameObject como alguém que entra no jogo:

| Momento | Método | Ideia |
|---------|--------|--------|
| Objeto “nasce” / fica ativo | `Awake` | Configuração interna, o mais cedo possível |
| Tudo acordou, pronto para começar | `Start` | Usar outros objetos / referências com mais segurança |
| Cada frame | `Update` | Lógica contínua (movimento, checagens leves) |
| Depois do Update (mesmo frame) | `LateUpdate` | Ajustes que devem ver o resultado do Update (ex.: câmera seguindo) |

Há outros métodos (`OnEnable`, `OnDisable`, `FixedUpdate` para física…) — hoje o foco é o núcleo: **Awake / Start / Update / LateUpdate**.

### 2.3 Awake vs Start — a diferença que importa

- **`Awake`**: roda quando o script/instância é carregada (objeto ativo na cena ao entrar em Play, ou ao ser criado/ativado). Ideal para: guardar referências internas, ler `[SerializeField]`, preparar estado **deste** objeto.
- **`Start`**: roda **antes do primeiro Update**, mas **depois** que os `Awake` relevantes já rodaram. Ideal para: falar com **outros** componentes/objetos que também precisam ter acordado.

Regra prática para card game:

- `Awake` → “eu me organizo”
- `Start` → “eu me conecto ao resto da mesa”

### 2.4 Update e LateUpdate — o pulso do jogo

- **`Update`**: uma vez por frame. Tempo entre frames **não é fixo** (máquina rápida ≠ máquina lenta). Use `Time.deltaTime` quando quiser movimento independente do FPS.
- **`LateUpdate`**: também por frame, **depois** de todos os `Update`. Use quando precisa reagir ao que o Update já mudou (ex.: câmera olhando a carta que acabou de se mover).

`Update` **não** é lugar para setup único. Setup vai em `Awake`/`Start`. `Update` é para o que precisa **continuar** acontecendo.

### 2.5 Ativo, desabilitado, ordem entre scripts

- GameObject **desativado** → ciclo de vida “pausado” (não recebe Update etc. enquanto inativo).
- Componente **desabilitado** (checkbox do script) → `Update`/`LateUpdate`/`Start` deixam de rodar; `Awake` em geral já rodou se o objeto estava ativo na carga.
- Ordem entre vários scripts: `Awake` de todos (em ordem da cena/config) → depois `Start` → depois o loop `Update` / `LateUpdate`. Não dependa de ordem frágil entre scripts irmãos; use `Awake`→`Start` para garantir dependências.

---

## 3. Exemplos simples

### Exemplo A — log da ordem (só para ver)

```csharp
using UnityEngine;

public class LifecycleProbe : MonoBehaviour
{
    void Awake()
    {
        Debug.Log($"{name}: Awake");
    }

    void Start()
    {
        Debug.Log($"{name}: Start");
    }

    void Update()
    {
        // propositalmente vazio — Update todo frame poluiria o Console
    }
}
```

Entre em Play e olhe o Console: `Awake` antes de `Start`. Dois objetos com o mesmo script → cada um com sua própria sequência.

### Exemplo B — CardProxy: setup no Awake, uso no Start

```csharp
using UnityEngine;

public class CardProxy : MonoBehaviour
{
    [SerializeField] private string cardId;
    [SerializeField] private string displayName;
    public int attack;

    void Awake()
    {
        // estado interno / validação leve
        if (string.IsNullOrEmpty(cardId))
            cardId = "unknown";
    }

    void Start()
    {
        // já seguro assumir que outros Awakes rodaram
        Debug.Log($"Carta pronta: {displayName} ({cardId}), atk={attack}");
    }
}
```

Aqui não há lógica por frame — e está certo para uma carta “parada” na mão.

### Exemplo C — movimento leve no Update (ilustrativo)

```csharp
using UnityEngine;

public class BobbingCard : MonoBehaviour
{
    [SerializeField] private float speed = 1f;
    [SerializeField] private float height = 0.05f;

    private Vector3 _baseLocalPos;

    void Awake()
    {
        _baseLocalPos = transform.localPosition;
    }

    void Update()
    {
        float y = Mathf.Sin(Time.time * speed) * height;
        transform.localPosition = _baseLocalPos + new Vector3(0f, y, 0f);
    }
}
```

`Awake` guarda a posição base **uma vez**. `Update` anima **todo frame**, usando tempo da engine.

### Exemplo D — LateUpdate em uma linha mental

Se um script move a carta no `Update` e a câmera deve olhar para ela **depois** do movimento, a câmera usa `LateUpdate`. Assim ela não “atrasa um frame” atrás do alvo.

---

## 4. Casos extremos

- **Objeto criado em runtime** (`Instantiate`) → `Awake` (e depois `Start` antes do Update dele) na criação; não espere o `Awake` da carga da cena.
- **Script adicionado em runtime** → também entra no ciclo; `Awake`/`OnEnable` podem rodar na hora do add.
- **`Update` vazio ou pesado** — método existe = custo de chamada. Evite `Update` “por desencargo” em centenas de cartas.
- **Desativar no meio do jogo** — para `Update`; ao reativar, `OnEnable` entra (ainda não é o foco profundo desta aula, mas saiba que existe).
- **Ordem Awake entre objetos** — não é contrato forte para lógica de negócio. Se A precisa de B pronto, prefira `Start` em A ou referências explícitas.

---

## 5. Erros comuns

1. **Fazer tudo no `Update`** — inclusive inicialização. Resultado: setup repetido ou lógica cara todo frame.
2. **No `Awake`, buscar outro objeto que ainda não acordou** — referências nulas ou estado incompleto. Prefira `Start` (ou padrões mais avançados depois).
3. **Esquecer `Time.deltaTime`** em movimento baseado em frame — velocidade muda com o FPS.
4. **Confundir `Start` com “só uma vez na vida do projeto”** — é uma vez **por instância ativa** no fluxo normal; novas instâncias têm seu próprio `Start`.
5. **Achar que precisa chamar `Update()`** — não chame; a engine chama.

---

## 6. Boas práticas

- **Awake = eu; Start = nós** — preparação local vs. integração com a cena.
- **Update só com motivo** — animação, input (aula 2.7), checagem contínua justificada.
- **LateUpdate para “depois de todo mundo se mover”** — câmera, follow, correções visuais.
- **Logs de lifecycle só em debug** — nunca spam permanente no `Update`.
- **Campos do Inspector no Awake** — leia/normalize `[SerializeField]` cedo; use no `Start` quando depender de outros.

---

## 7. Resumo

- A Unity chama `Awake` → `Start` → (`Update` / `LateUpdate` por frame).
- `Awake`: setup interno cedo; `Start`: depois que o “acordar” geral aconteceu.
- `Update`: por frame; `LateUpdate`: por frame, depois do Update.
- Setup ≠ loop: não misture os dois no mesmo método sem motivo.
- Ativo/desabilitado muda quem recebe essas mensagens.

---

## 8. Exercício

No `CardProxy` da aula 2.4 (anexado à carta sob `HandAnchor`):

1. Implemente:
   - `Awake`: se `cardId` estiver vazio, defina `"card_unset"`; guarde `transform.localPosition` em um campo privado (ex.: `_spawnLocalPos`).
   - `Start`: faça um `Debug.Log` com `displayName`, `cardId`, `attack` e `_spawnLocalPos`.
   - **Não** implemente `Update` (de propósito).
2. Entre em Play Mode uma vez e confira o Console.
3. Responda por escrito:
   - Por que o log ficou no `Start` e não no `Awake` neste exercício? (mesmo que, neste caso simples, os dois “funcionassem”)
   - Se você adicionasse um `Update` só com `Debug.Log("frame")`, o que veria no Console e por que isso é um problema?
   - Se duplicar a carta na Hierarchy e der Play, quantas linhas de log do `Start` espera ver? Por quê?

Critério de sucesso: Play mostra o log esperado uma vez por carta, sem spam de frame, e as três respostas alinhadas à aula.

---

## 9. Resposta do exercício

### Implementação de referência

```csharp
using UnityEngine;

public class CardProxy : MonoBehaviour
{
    [SerializeField] private string cardId;
    [SerializeField] private string displayName;
    public int attack;

    private Vector3 _spawnLocalPos;

    void Awake()
    {
        if (string.IsNullOrEmpty(cardId))
            cardId = "card_unset";

        _spawnLocalPos = transform.localPosition;
    }

    void Start()
    {
        Debug.Log(
            $"Carta: {displayName} ({cardId}), atk={attack}, spawnLocal={_spawnLocalPos}"
        );
    }
}
```

### Por que o log ficou no `Start` e não no `Awake`?

Por hábito seguro: `Awake` prepara o **próprio** objeto; `Start` é o momento natural para “anunciar” / integrar, depois que os outros `Awake` relevantes já rodaram. Neste exercício simples ambos funcionariam, mas o padrão treina a separação correta.

### Se adicionasse `Update` só com `Debug.Log("frame")`?

Veria **centenas/milhares** de linhas por segundo (um log por frame). Isso polui o Console, atrasa o Editor e é o erro clássico de colocar no loop o que deveria ser único ou sob demanda.

### Se duplicar a carta e der Play, quantas linhas de `Start`?

**Duas** — uma por instância. Cada GameObject tem seu próprio `CardProxy` e seu próprio ciclo de vida.

**Pontos-chave da solução:**

- `Awake` = setup interno; `Start` = log/integração uma vez por instância
- Sem `Update` desnecessário = sem spam
- Duplicar objeto = duplicar ciclo de vida (N cartas → N `Start`)
