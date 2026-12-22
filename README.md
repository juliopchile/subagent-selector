# subagent-selector

Una skill con tablas ya calculadas para que un agente orquestador elija el modelo y el esfuerzo de cada subagente, y las herramientas para mantenerlas al día.

## Qué es

- **La skill** (`skills/subagent-selector/SKILL.md`) es estática: un solo archivo, sin scripts, llaves ni red. Dice qué modelo usar según la tarea y a cuál subir si falla.
- **Este repo** baja las notas de Artificial Analysis y la metadata de los modelos, las cruza con lo que tus cuentas ofrecen y rehace las tablas.
- No lanza subagentes: de eso se encarga T3 Code.

```text
OpenRouter (notas de Artificial Analysis) ─┐
models.dev (contexto, precio, imágenes) ───┼─▶ tools/selector.py ─▶ tablas en SKILL.md
Artificial Analysis (opcional, con llave) ─┤
config/ (tus modelos y tus perfiles) ──────┘
```

## Cómo elige

1. Cada perfil de tarea pide una nota mínima, de código o general.
2. Entre los modelos que la alcanzan va primero lo gratis y después lo que menos cuota gasta. Solo «Diseño» ordena por nota. Lo que se paga por API va aparte y pide permiso.
3. Un modelo sin nota entra a un perfil únicamente si ya sirvió en el uso propio (`por_uso`).

## Actualizar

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

## Instalar la skill

Un enlace por equipo en la carpeta de skills de cada arnés; así una actualización llega a todos los proyectos sin copiar nada:

```bash
ln -s "$PWD/skills/subagent-selector" ~/.claude/skills/
ln -s "$PWD/skills/subagent-selector" ~/.agents/skills/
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
