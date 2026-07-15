# High Cohesion — Edge Cases

## High local cohesion, wrong global cut

Classes look cohesive internally but sit on the wrong concept — usually a Ubiquitous Language problem.

## Disguised God Object

Vague names (`GerenciadorDeTudo`) hide low cohesion. If you cannot name it well, suspect a mix.

## Cohesion vs performance

Optimization may tempt merging responsibilities. Prefer optimizing while preserving boundaries (domain vs infrastructure).
