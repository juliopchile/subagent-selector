# Fuentes de datos

Verificado el 2026-12-22.

| Fuente | Qué se usa | Acceso |
|---|---|---|
| [OpenRouter](https://openrouter.ai/api/v1/models) | `benchmarks.artificial_analysis`: `coding_agent_index` e `intelligence_index` | Público, sin llave |
| [models.dev](https://models.dev/api.json) | Contexto, tipos de entrada y precio | Público, sin llave |
| [Artificial Analysis](https://artificialanalysis.ai/data-api/docs), `/api/v2/language/models/free` | Costo por tarea y velocidad | Llave gratuita, 100 solicitudes cada 24 h; una descarga usa unas 2 |
| T3 Code, `orchestrator_capabilities` | Qué modelos hay y sus esfuerzos | Solo desde un agente en T3 Code |

## Qué mide cada nota

- **Intelligence Index** (v5.1): trabajo de conocimiento, código, ciencia y conocimiento general, 25 % cada uno.
- **Coding Agent Index:** agentes de código completos en tareas de repositorio y terminal. Se mide aparte del anterior.
- OpenRouter publica la **mejor** nota entre las configuraciones evaluadas: las dos notas de un modelo pueden venir de esfuerzos distintos.

## Trampas

- Artificial Analysis retiró el Coding Index y el Agentic Index: esos campos vienen siempre nulos, también en los planes pagados.
- El Engineering Index no es de software: el código pesa 15 %.
- Las notas por esfuerzo, la ventana de contexto y la tabla de agentes de código (`/language/agents/coding`) son de Pro.
- No hay API para el recomendador de su sitio ni una fórmula publicada en sus docs.
- El bloque `performance` está obsoleto y viene nulo; se usa `performance_v3`.
- Una variante gratuita puede no tener notas aunque el modelo de pago sí. Solo se apunta a otro id si es el mismo modelo y versión: el `canonical_model_id` de models.dev lo dice.

## Términos de Artificial Analysis

De sus [términos de la plataforma de datos](https://artificialanalysiscdn.com/legal/ProDataPlatformTerms.pdf), que rigen también el nivel gratuito. Es una lectura propia, no asesoría legal.

- **Se puede:** uso interno, y citas breves de datos sueltos con «Source: Artificial Analysis (artificialanalysis.ai)».
- **No se puede:** publicar los datos en tablas o archivos (2.3 y 2.4), ofrecer a terceros una guía de selección de modelos hecha con ellos (2.5), ni usarlos para entrenar modelos.
- Por eso el repo es privado, `data/` queda fuera de git y las tablas llevan la fuente. Para publicarlo, habría que pedir permiso o quitar los datos y las tablas y dejar solo las herramientas.
