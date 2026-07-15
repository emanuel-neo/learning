# Pure Fabrication vs Nearby Patterns

| Pattern | Exists in expert vocabulary? | Role |
|---|---|---|
| **Pure Fabrication** | No — artificial for design | Technical duty (persist, map, format, adapt) |
| **Domain Service** | Yes — business operation | Cross-entity business op (`TransferenciaEntreContas`) |
| **Controller** | Usually technical name | Orchestrate use-case flow |
| **Value Object** | Yes — domain meaning | Identity by value (`Dinheiro`, `Endereco`) |

**Rule of thumb:** if the expert recognizes the operation as business → domain (entity/service/policy). If purely technical → Pure Fabrication. If flow orchestration → Controller.
