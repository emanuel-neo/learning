# Controller — Common Errors

| Error | Problem | Fix |
|---|---|---|
| **Fat Controller** | Business rules migrate here; domain anemic | Move rules to domain objects |
| **UI as Controller** | Screen knows the whole object graph | Insert use-case Controller |
| **One Controller for everything** | 40 methods — low cohesion | One Controller per relevant use case |
| **Controller creates without being Creator** | Violates Creator; artificial coupling | Delegate creation to natural Creator |
| **Confused with MVC** | Presentation mixed with orchestration | Separate presentation from application |
| **Direct DB access** | Infrastructure leak | Use repositories/interfaces |
