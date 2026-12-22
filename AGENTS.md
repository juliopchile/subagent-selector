# AGENTS.md

Lee `README.md` y `DECISIONS.md`; `docs/fuentes.md`, solo si vas a tocar la descarga o las notas.

## Reglas

- Las tablas de `skills/subagent-selector/SKILL.md`, entre las marcas `tablas:inicio` y `tablas:fin`, se generan: cambia `config/` y corre `make tablas`. El resto del archivo se edita a mano.
- `subagent-selector` se queda en un solo archivo, sin scripts ni llaves, y no manda a lanzar nada: solo ayuda a elegir.
- `orchestrating-agents` se edita a mano, no repite tablas ni nombra modelos, y no lleva reglas de un proyecto: esas van en el `AGENTS.md` de cada uno. Está en inglés, con los prompts también en español.
- Un cambio en `skills/` llega al instante a los proyectos que las enlazan: si cambias el nombre de una carpeta o un paso que la otra skill cita, ajusta las dos.
- Un dato que falta se deja vacío; nunca se inventa una nota ni se copia la de otra versión del modelo.
- `tools/` usa solo la biblioteca estándar de Python.
- No abras `.env` ni imprimas la llave. `data/` no va a git.
- Git lo ejecuta el usuario: propón el mensaje en una línea, `<tipo>: <resumen>`.
- `make check` antes de entregar.
- Documentación en español y breve: `README.md` hasta 80 líneas, los demás hasta 50. Un plan activo va en `PLAN.md`, que se borra al cerrarlo.

## Receta: actualizar las tablas

1. Mira qué ofrece cada arnés: `make novedades` para OpenCode y, en T3 Code, `orchestrator_capabilities` para los demás; con `search` salen los que la lista corta omite.
2. Un modelo nuevo entra en `config/acceso.json` con su id exacto en T3 Code (`modelo`), en OpenRouter (`openrouter`) y en models.dev (`models_dev`, como `<proveedor>/<id>`). Si no conviene, va en `excluidos` con el motivo.
3. En los gratuitos, lee la política de datos del proveedor (para Zen, <https://opencode.ai/docs/zen>) y pon `cuidado: true` si puede entrenar con ellos o no se sabe.
4. `make actualizar`, y revisa en el diff si cambió la primera opción de algún perfil.
5. Si cambió la versión del índice o las notas se movieron en bloque, revisa los mínimos de `config/perfiles.json` y su `indice_version`: no son comparables entre versiones.

## Receta: anotar una experiencia

Si un modelo falla o sorprende en una tarea real, se escribe en su `nota`. Si no tiene nota medida pero sirvió, el perfil va en `por_uso`. Si falla seguido, pasa a `excluidos` con el motivo.
