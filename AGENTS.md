# Agentes

## Estrutura de Arquivos

### Skills e Rules
As **skills** e **rules** devem ficar na pasta `.agents/`:

```
.agents/
├── skills/
│   └── [skill-name]/
│       └── SKILL.md
└── rules/
    └── [rule-name].md
```

- **Skills**: Conhecimento especializado reutilizável para automação de tarefas
- **Rules**: Regras e instruções para comportamento consistente dos agentes. Arquivos em `.agents/rules/` são sempre aplicados.

## Convenções

- Organize skills por domínio ou funcionalidade
- Use nomes descritivos para as pastas e arquivos
- Mantenha a documentação atualizada em SKILL.md
