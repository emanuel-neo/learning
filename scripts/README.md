Mark Progress CLI
=================

Small Python CLI to validate and mark a lesson as completed in `STUDY_PROGRESS.md`.

Usage:

```bash
python scripts/mark_progress.py cursos/unity 1.1 --student "Nome" --evidence "Teste" --yes
```

The script will:
- verify the lesson exists in `STUDY_PROGRESS.md`
- ensure previous lessons in the same topic are completed
- mark the lesson as completed (replace `- [ ]` with `- [x]`)
- update the overall progress percentage and `Última Atualização`
- append a row to the `Progress Timeline` table

The script creates a backup `STUDY_PROGRESS.md.bak` before changes.
