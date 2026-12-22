# Decisiones vigentes

**Dos skills en un repo, sin fusionarlas.** `orchestrating-agents` depende del selector para elegir y para escalar, así que se versionan juntas. Siguen separadas porque elegir un modelo para un encargo suelto no necesita la metodología, y porque las tablas cambian seguido y la metodología casi nunca. Los proyectos las enlazan, sin copias que se desalineen; a cambio, dependen de tener este repo clonado.

**Skill estática, herramientas en el repo.** El orquestador lee un archivo ya calculado; la red, la llave y el cálculo quedan aquí. Así elegir no cuesta llamadas y dos agentes con la misma tarea eligen lo mismo. A cambio, las tablas envejecen: llevan su fecha y la skill avisa a los 45 días.

**Un mínimo y después lo más barato, sin pesos.** Una suma ponderada de calidad, precio y velocidad esconde el motivo y deja que un modelo barato compense no ser capaz. Un mínimo por perfil se entiende, se discute y se corrige con un número. Los mínimos son criterio propio, puestos donde hoy se separan los modelos disponibles.

**Subir solo si falla.** Se parte por lo más barato que alcanza y se escala tras un reintento, para reservar la cuota de Claude. «Diseño» es la excepción y ordena por nota, porque un error ahí se paga en todas las fases siguientes.

**Lo que se paga por API pide permiso.** Los modelos de OpenAI por OpenCode cuestan dinero en cada uso y el usuario casi nunca los usa. Van en su propia columna, fuera de las alternativas, y el orquestador solo los propone.

**El precio de API representa el gasto de cuota.** Las suscripciones no publican cuánto consume cada modelo de forma comparable. El precio de salida ordena bien dentro de un proveedor y es solo una aproximación entre proveedores. Con la llave de Artificial Analysis lo reemplaza el costo por tarea, si lo tienen todos los modelos de cuota.

**Las notas llegan por OpenRouter.** Su catálogo público republica los índices de Artificial Analysis sin llave e incluye el Coding Agent Index, que la API gratuita de Artificial Analysis no da.

**Una entrada por acceso, no por modelo.** Lo que se elige es un modelo en un arnés: cambian el cobro, el contexto y el trato de los datos aunque el modelo sea el mismo.

**Sin registro automático de resultados.** El orquestador informa en una línea y el usuario corrige `config/acceso.json`. Un registro con tasas de éxito espera a que haya tareas suficientes para que digan algo.
