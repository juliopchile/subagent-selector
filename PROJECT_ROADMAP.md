# Project Roadmap

| Plan | Cierre | Resumen |
|---|---|---|
| Base | 2026-12-22 | Skill estática con 7 perfiles y 17 accesos en 4 arneses; descarga de OpenRouter y models.dev, y de Artificial Analysis con llave; tablas generadas y tests de las reglas |
| Orquestador | 2026-12-22 | `orchestrating-agents` llega desde el hub de nichonet, que ahora la enlaza junto al selector; delega con T3 Code y elige el modelo con las tablas |

## Candidatos

| Candidato | Cuándo |
|---|---|
| Probar la llave de Artificial Analysis | Al crearla: la unión por nombre está probada con la respuesta de ejemplo de sus docs, no con la real |
| Instalarlas en los demás proyectos | El hub de nichonet ya las enlaza y el selector se probó ahí; faltan sus otros repos, que aún copian la versión anterior del orquestador |
| Nota por nivel de esfuerzo | Si se paga Artificial Analysis Pro, el único nivel que la publica para agentes de código |
| Registro de resultados propios | Cuando haya unas decenas de tareas por perfil |
| Evaluación con tareas propias | Si las notas externas y el uso real se contradicen |

## Limitaciones conocidas

- La cuota restante no se consulta: el orquestador la descubre cuando el arnés falla.
- Las notas miden tareas en inglés y con otros encargos; no miden la redacción en español.
- Los índices cambian de versión y OpenRouter no dice cuál entrega: `indice_version` se anota a mano.
