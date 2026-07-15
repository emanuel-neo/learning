# GRASP Controller vs MVC Controller

| Dimension | GRASP Controller | MVC / web Controller |
|---|---|---|
| Purpose | Orchestrate a system event / use case | Handle HTTP and views |
| Layer | Application | Presentation |
| Business rules | Forbidden here | Often accumulate wrongly |
| Naming | Use-case verbs (`FinalizarPedido`) | Resource/route nouns |
| Domain modeling name | Prefer Application Service / Use-Case Handler if clearer | Framework-specific |

Use GRASP Controller when answering *who receives the external trigger and coordinates?* — not when naming HTTP routes.
