---
name: subagent-selector
description: Tablas para elegir el modelo y el esfuerzo de un subagente según la tarea, entre los modelos disponibles en T3 Code. Úsala cuando ya se decidió delegar y falta elegir el modelo, o cuando el usuario pregunte qué modelo conviene para una tarea. No lanza subagentes ni decide si delegar.
---

# Elegir el modelo de un subagente

Las tablas ya están calculadas: no busques benchmarks ni cambies el orden por tu cuenta. La idea es usar lo más barato que alcanza para la tarea y subir solo si falla.

## Pasos

1. Si el usuario nombró un modelo, usa ese y no sigas.
2. Elige el perfil por lo más difícil de la tarea. Entre dos, el más exigente.
3. Toma la primera opción de la fila. Descártala y pasa a la siguiente si:
   - el arnés no la ofrece ahora (en T3 Code, `orchestrator_capabilities`) o agotó su cuota;
   - la tarea no cabe en su contexto;
   - lleva ⚠ y la tarea incluye código privado, datos personales o secretos. Los secretos no van en ningún encargo.
4. Usa el esfuerzo de la fila. Si el modelo no lo tiene, el siguiente más alto que ofrezca.
5. En «Revisión», elige un modelo de otra familia que la del autor del trabajo.
6. Los modelos de cobro «api» cuestan dinero en cada uso: nunca los elijas por tu cuenta. Si las demás opciones no sirven, propón el de la columna «Solo con permiso (API)» y espera la respuesta del usuario.
7. Si nada sirve, dilo y pregunta; no uses un modelo fuera de las tablas.

Al lanzar en T3 Code, «Arnés» es `providerInstanceId`, «Modelo» es `model`, y el esfuerzo va en `options` con el nombre de su columna.

## Si el resultado no sirve

1. Devuelve los hallazgos una vez al mismo subagente.
2. Si vuelve a fallar, pasa a la siguiente opción que tenga mejor nota en la columna del perfil: «General» en Exploración, Diseño y Visual; «Código» en el resto.
3. Si no queda ninguna, sube de perfil o detente y cuéntaselo al usuario.

Al terminar, di en una línea qué modelo usaste, para qué perfil y si acertó: con eso el usuario corrige las tablas.

## Tablas

<!-- tablas:inicio -->
Datos del 2026-12-22. Notas: [Artificial Analysis](https://artificialanalysis.ai), por OpenRouter; la selección es propia y Artificial Analysis no la respalda.

### Elección por tarea

| Perfil | Primera opción | Alternativas, en orden | Solo con permiso (API) | Esfuerzo |
| --- | --- | --- | --- | --- |
| **Mecánica**: renombrar, mover, formatear, extraer datos, cambios repetidos | `opencode/deepseek-v4.1-flash-free` | `opencode/muse-ember-1.1-free`, `openrouter/z-ai/glm-5.3:free` ⚠, `claude-haiku-5-5`, `opencode/mimo-v2.6-flash-free` | `openai/gpt-6-luna` | `low` |
| **Exploración**: buscar en el repo, leer mucho y resumir, investigar en la web | `opencode/deepseek-v4.1-flash-free` | `opencode/muse-ember-1.1-free`, `gemini-helium`, `gemini-4-hydrogen`, `claude-sonnet-5-6` | `openai/gpt-6.1-terra` | `medium` |
| **Implementación acotada**: una fase con encargo claro, tests, refactorización, documentación | `opencode/deepseek-v4.1-flash-free` | `opencode/muse-ember-1.1-free`, `gemini-4-hydrogen`, `gemini-helium`, `claude-sonnet-5-6` | `openai/gpt-6.1-terra` | `high` |
| **Implementación difícil**: depurar sin causa conocida, cambios que cruzan módulos, trabajo autónomo largo | `claude-sonnet-5-6` | `claude-opus-5-6` | `openai/gpt-6.3-astra` | `high` |
| **Diseño**: arquitectura, planes, decisiones abiertas | `claude-opus-5-6` | `claude-sonnet-5-6`, `gemini-helium` | `openai/gpt-6.3-astra` | `high` |
| **Revisión**: revisar un diff o un plan ajeno, auditoría | `gemini-4-hydrogen` | `gemini-helium`, `claude-sonnet-5-6`, `claude-opus-5-6` | `openai/gpt-6.2-sol` | `high` |
| **Visual**: revisar capturas, diseño web, documentos con imágenes | `opencode/deepseek-v4.1-flash-free` | `opencode/muse-ember-1.1-free`, `gemini-helium`, `gemini-4-hydrogen`, `opencode/nemotron-3.5-super-vl-free` ⚠ | `openai/gpt-6.1-terra` | `medium` |

### Modelos disponibles

| Modelo | Arnés | Código | General | Cobro | Contexto | Imágenes | Esfuerzo | Datos | Notas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `claude-opus-5-6` | `claudeAgent` | 60 | 65 | cuota (20) | 1000K | sí | `effort`: low, medium, high, xhigh, max | según tu cuenta |  |
| `claude-sonnet-5-6` | `claudeAgent` | 57 | 59 | cuota (10) | 1000K | sí | `effort`: low, medium, high, xhigh, max | según tu cuenta |  |
| `openai/gpt-6.3-astra` | `opencode` | 55 | 61 | api (40) | 1050K | sí | `variant`: low, medium, high, xhigh, max | según tu cuenta |  |
| `gemini-4-hydrogen` | `antigravity` | 52 | 50 | cuota (7.5) | 1048K | sí | `thought_level`: low, medium, high, xhigh | según tu cuenta | segunda cuenta en `antigravity_2` |
| `gemini-helium` | `antigravity` | 50 | 55 | cuota (7.5) | 1048K | sí | `thought_level`: low, medium, high, xhigh | según tu cuenta | segunda cuenta en `antigravity_2` |
| `openai/gpt-6.2-sol` | `opencode` | 50 | 54 | api (10) | 1050K | sí | `variant`: low, medium, high, xhigh, max | según tu cuenta |  |
| `openai/gpt-6.1-terra` | `opencode` | 49 | 47 | api (5) | 1050K | sí | `variant`: low, medium, high, xhigh, max | según tu cuenta |  |
| `opencode/deepseek-v4.1-flash-free` | `opencode` | 49 | 38 | gratis | 200K | sí | `variant`: low, high, max | no entrena | el mejor gratuito en el uso propio |
| `opencode/muse-ember-1.1-free` | `opencode` | 46 | 37 | gratis | 1048K | sí | `variant`: low, medium, high, xhigh, max | no entrena, retiene 30 días |  |
| `openrouter/z-ai/glm-5.3:free` ⚠ | `opencode` | 40 | — | gratis | 1048K | no | `variant`: low, high, max | según el proveedor | límite diario de OpenRouter |
| `claude-haiku-5-5` | `claudeAgent` | 30 | 34 | cuota (0.5) | 1000K | sí | `effort`: low, medium, high, xhigh, max | según tu cuenta |  |
| `gpt-6-luna` | `codex` | 26 | 24 | cuota (0.5) | 1050K | sí | `reasoningEffort`: low, medium, high, xhigh, max | según tu cuenta |  |
| `openai/gpt-6-luna` | `opencode` | 26 | 24 | api (0.5) | 1050K | sí | `variant`: low, medium, high, xhigh, max | según tu cuenta | en `codex` va por cuota: prefiere ese |
| `opencode/hy4-flash-free` | `opencode` | — | 22 | gratis | 1048K | sí | `variant`: high | no entrena |  |
| `opencode/nemotron-3.5-super-vl-free` ⚠ | `opencode` | — | 13 | gratis | 1048K | sí | `variant`: low, medium, high, xhigh | puede entrenar | sirvió para revisar capturas |
| `opencode/mimo-v2.6-flash-free` | `opencode` | — | — | gratis | 200K | sí | — | no entrena | sirvió para refactorizar |
| `opencode/flint-v1.1-free` ⚠ | `opencode` | — | — | gratis | 262K | no | — | puede entrenar |  |
<!-- tablas:fin -->

## Cómo leerlas

- **Código** es el Coding Agent Index y **General**, el Intelligence Index, de 0 a 100. Cada nota es la mejor que logró el modelo en cualquier esfuerzo: con uno bajo rinde menos. Dos o tres puntos no son una diferencia.
- **—** es sin medir, no cero. Un modelo sin nota solo aparece en un perfil si ya sirvió en el uso propio.
- **Cobro**: «gratis» tiene límites de uso; «cuota» gasta la suscripción; «api» se paga en dinero. El número es el precio de API en USD por millón de tokens de salida: en «cuota» solo sirve para comparar cuánto gasta uno frente a otro.
- Con datos de más de 45 días, avisa al usuario que toca actualizarlas y úsalas igual.
