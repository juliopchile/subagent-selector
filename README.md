# subagent-selector

Dos skills para delegar en T3 Code: una elige el modelo y el esfuerzo de cada subagente con tablas ya calculadas, y la otra coordina un plan por fases. Incluye las herramientas para mantener las tablas al día.

## Qué es

- **`skills/subagent-selector/`** dice qué modelo usar según la tarea y a cuál subir si falla. Es estática: un solo archivo, sin scripts, llaves ni red.
- **`skills/orchestrating-agents/`** es la metodología: un subagente nuevo por fase, tres prompts en secuencia y verificación contra el repo. Usa la anterior para elegir el modelo. Está escrita a mano y sirve en cualquier proyecto con `AGENTS.md`, `README.md` y `PLAN.md`.
- **Este repo** baja las notas de Artificial Analysis y la metadata de los modelos, las cruza con lo que tus cuentas ofrecen y rehace las tablas.
- Lanzar los subagentes es cosa de T3 Code; aquí no hay código para eso.

```text
OpenRouter (notas de Artificial Analysis) ─┐
models.dev (contexto, precio, imágenes) ───┼─▶ tools/selector.py ─▶ tablas en subagent-selector/SKILL.md
Artificial Analysis (opcional, con llave) ─┤
config/ (tus modelos y tus perfiles) ──────┘
```

## Cómo elige el selector

1. Cada perfil de tarea pide una nota mínima, de código o general.
2. Entre los modelos que la alcanzan va primero lo gratis y después lo que menos cuota gasta. Solo «Diseño» ordena por nota. Lo que se paga por API va aparte y pide permiso.
3. Un modelo sin nota entra a un perfil únicamente si ya sirvió en el uso propio (`por_uso`).

## Actualizar las tablas

Requiere Python 3.11 o superior y `make`; no hay dependencias.

```bash
make novedades    # gratuitos de OpenCode que faltan o sobran
make actualizar   # baja los datos, rehace las tablas y comprueba
git diff skills/  # qué cambió
make help         # todos los comandos
```

Lo que se edita a mano está en `config/`:

| Archivo | Qué tiene |
|---|---|
| `acceso.json` | Los modelos que tus cuentas ofrecen, su cobro, el trato de los datos y lo aprendido al usarlos |
| `perfiles.json` | Los perfiles de tarea: nota que mira, mínimo, orden y esfuerzo |

La llave de Artificial Analysis es opcional: con ella (`cp .env.example .env`) las tablas suman el costo por tarea y la velocidad.

## Usarlas en un proyecto

Siempre las dos y por enlace, nunca copiadas. En un solo proyecto, clonado al lado de este repo (así está el hub de nichonet), desde su raíz:

```bash
ln -s ../../subagent-selector/skills/{subagent-selector,orchestrating-agents} skills/
```

En todos los proyectos del equipo, desde este repo; funciona también en los worktrees de T3 Code, donde el enlace relativo se rompe:

```bash
ln -s "$PWD"/skills/* ~/.claude/skills/
ln -s "$PWD"/skills/* ~/.agents/skills/
```

## Uso de los datos

**Mantén este repo privado.** Los términos de Artificial Analysis permiten el uso interno, pero no publicar sus datos en tablas ni ofrecer a terceros una guía de selección hecha con ellos. El detalle está en `docs/fuentes.md`.

## Documentación

| Archivo | Propósito |
|---|---|
| `AGENTS.md` | Reglas y recetas para agentes |
| `DECISIONS.md` | Decisiones vigentes |
| `PROJECT_ROADMAP.md` | Estado, candidatos y limitaciones |
| `docs/fuentes.md` | Qué da cada fuente, sus límites y sus términos |
