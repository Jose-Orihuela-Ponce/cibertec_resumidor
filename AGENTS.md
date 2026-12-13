# Procesar grabaciones de clase

## Objetivo

Este proyecto procesa grabaciones de clase y ayuda al usuario a entender los temas y desarrollar las actividades que solicite. Transcribe la grabación completa y devuelve por chat lo que el usuario necesita saber para seguir el curso. Prioriza tareas, plazos, evaluaciones y avisos. Resume los temas y ejemplos importantes de la clase.

## Retomar el proyecto desde otro chat

- Lee `ESTADO_PROYECTO.md` para ubicar cursos, materiales disponibles, avance y pendientes. Comprueba los archivos del curso antes de actuar: el usuario puede haber añadido o actualizado documentos después del último registro.
- Este flujo aplica a todos los cursos, no solo al proyecto de Alicorp: actualmente Gestión de procesos de negocio, Gestión de servicios de TI y Lenguaje de ciencia de datos 2. Mantén separados sus materiales, decisiones y avances.
- Para desarrollar una actividad, usa principalmente los archivos `Semana NN - Temas y guía de aplicación.json` del curso dentro de `cursos`. Revisa las semanas pertinentes; no releas todas las transcripciones por defecto.
- La teoría no basta para continuar un trabajo: revisa la consigna y rúbrica vigentes, las actividades previas, las retroalimentaciones y el avance integrado más reciente del mismo curso, como T1, T2 o proyecto final. Conserva empresa, proceso, alcance, objetivos y decisiones ya trabajados salvo indicación del usuario o corrección justificada.
- Usa la versión actual del avance integrado como punto de partida; no regreses automáticamente a una actividad anterior ni a copias de recuperación en `tmp`. Contrasta las observaciones del profesor para determinar cuáles ya se incorporaron y cuáles siguen pendientes.
- Consulta el TXT cuando falte información, haya ambigüedad o discrepancias, se necesite verificar un ejemplo o el usuario pregunte qué se dijo. Para tareas, plazos, exámenes y avisos, consulta también el cierre de la sesión: los JSON teóricos no registran toda la coordinación administrativa.
- Distingue la fuente de cada dato: consigna para entregable y rúbrica; clase para explicaciones y aclaraciones; retroalimentación para correcciones; trabajo previo para decisiones del proyecto. No ocultes contradicciones ni conviertas una instrucción antigua en vigente sin comprobar su contexto.
- Distingue preparado, revisado, presentado y calificado. La existencia de un Word o PDF no prueba su envío a Blackboard; registra la entrega solo con confirmación del usuario o evidencia verificable.
- Actualiza `ESTADO_PROYECTO.md` cuando se incorporen clases, consignas, soluciones, correcciones, confirmaciones de entrega o decisiones relevantes. Registra pendientes y siguiente paso de cada curso sin dar por completado trabajo no realizado.

## Configuración inicial

- Trabaja con archivos de audio locales como M4A, MP3, WAV o WebM. Acepta la ruta del archivo tal como la entrega el usuario, sin exigir una URL ni un nombre específico.
- Usa el transcriptor del proyecto, `python transcribir.py "ruta del audio"`. La carpeta `audios` está disponible para colocar las grabaciones. El script requiere Python 3.11 o posterior, FFmpeg con `ffprobe`, acceso de red y `GROQ_API_KEY` en el entorno o en el `.env` de la raíz excluido de Git. La clave se configura una vez y se mantiene fuera del chat y de los resultados.
- Usa Groq como proveedor preferido. El usuario autoriza de forma permanente enviar a Groq, en fragmentos de hasta cinco minutos, las grabaciones de clase que coloque en `audios`, incluidas las que se organicen en subcarpetas de trabajo. Usa otro proveedor solo cuando el usuario lo indique.
- Si falta el transcriptor, prepara o configura uno que acepte la ruta del audio y permita guardar el progreso. Esta guía define el flujo de trabajo. La herramienta de transcripción se configura aparte.

## Al recibir el audio

1. Cuando el usuario avise que hay un audio nuevo, búscalo en `audios` o usa la ruta que indique. Antes de enviarlo, el transcriptor compara su huella SHA-256 con la de los TXT completos. Si encuentra una copia idéntica, reutiliza esa transcripción aunque el audio tenga otro nombre. Para un audio nuevo, mide su duración y conserva el original hasta el cierre de la sesión. Toma el nombre del curso y la fecha de la sesión del contenido o de datos confirmados por el usuario, cuando estén disponibles.
2. Para grabaciones largas, ejecuta primero `python transcribir.py "ruta del audio" --primer-fragmento` y revisa la coherencia y el idioma de la muestra. Después ejecuta el mismo comando sin `--primer-fragmento` para continuar. El script divide el audio en fragmentos consecutivos de hasta cinco minutos y guarda cada respuesta con su posición para reanudar desde la primera parte faltante. Si conoces el idioma, puedes añadir `--idioma es` (o el código correspondiente) a ambas ejecuciones.
3. Verifica que las partes cubran toda la grabación y estén en orden. El TXT completo guarda las marcas de tiempo y la huella del audio en su última línea. Usa el SRT, el JSON y el progreso de los fragmentos como archivos auxiliares mientras dure el trabajo. Identifica claramente cualquier resultado parcial.
4. Analiza la sesión completa, incluido el inicio y el cierre. Usa la transcripción y sus marcas de tiempo para respaldar el resumen. Si un detalle importante queda confuso, revisa el contexto y, cuando sea posible, el tramo del audio.

## Qué devolver en el chat

1. **Tareas y entregas.** Para cada actividad anunciada, anota qué hay que hacer, qué se entrega, modalidad, integrantes, responsable de subirla, formato, plataforma, ubicación y fecha u hora límite, según lo que diga la fuente. Si la profesora confirma el plazo al cierre, incorpora esa aclaración.
2. **Evaluaciones y avisos.** Registra fechas o semanas de evaluación, acuerdos de grupos, próxima sesión, materiales que se deben revisar y avisos que requieran acción. Si se menciona un enlace compartido en el chat de clase, indica dónde dijeron que estaba. Incluye la URL cuando el usuario la pida y la fuente la contenga.
3. **Temas de clase.** Resume cada tema principal con sus puntos clave, en palabras sencillas. Incluye uno o dos ejemplos si ayudan a entender el concepto.
4. **Detalles por confirmar.** Distingue las fechas de entrega de los plazos para formar grupos. Si solo se menciona «este viernes» o «semana 3», conserva esa referencia hasta confirmar la fecha exacta. Si faltan el formato, la hora límite o una parte de la consigna, indica qué dato quedó por confirmar.

Prioriza lo que tiene plazo o requiere acción. Separa las entregas obligatorias de los ejercicios hechos durante la sesión y de los materiales recomendados. Si la grabación no permite identificar ninguna entrega, dilo. Si el usuario pide únicamente transcribir, entrega la transcripción.

Responde en lenguaje natural para escuchar en voz alta. Incluye rutas, enlaces a archivos locales y marcas de tiempo en el chat solo si el usuario los pide. Usa el TXT conservado para responder consultas posteriores sobre una clase cerrada.

## Organizar los archivos de trabajo

- Guarda las grabaciones nuevas directamente en `audios`, sin crear subcarpetas por curso. Tras verificar el TXT completo, archívalo en el curso confirmado dentro de `cursos` y crea allí una guía JSON de temas y aplicación. Puedes aclarar y completar conceptos, distinguiendo los complementos de lo dicho en clase y respaldando datos externos cuando corresponda. Mantén el original y auxiliares en `audios` hasta que el usuario autorice su limpieza. Los archivos de trabajo se mantienen fuera de Git.

## Cerrar una sesión

- Tras verificar que el TXT cubre toda la grabación y tiene su huella SHA-256, pregunta al usuario si desea limpiar de `audios` el original y auxiliares de esa grabación. Espera su confirmación antes de eliminarlos. Si el trabajo está incompleto, conserva el audio y el progreso para reanudar.
- Conserva el TXT archivado y la guía teórica permanente si se ha creado. Si el curso está por confirmar, conserva el TXT junto a la grabación original. Elimina el audio, el SRT, el JSON auxiliar del transcriptor, los archivos de progreso y los temporales de esa grabación. No elimines los JSON de temas, retroalimentaciones, consignas ni trabajos del curso. Mantén el transcriptor, la configuración de Groq y los archivos de otras clases.
- **Sesión cerrada.** `Class recordings (1).m4a` se transcribió por completo en 34 fragmentos. La copia de consulta está en `cursos/Lenguaje de ciencia de datos 2/Semana 01 - Ingesta de datos desde API REST.txt`, con la huella del original en la última línea.

## Cuando aparezca una tarea

- Por defecto, registra y explica lo que pide. Desarrolla la actividad cuando el usuario lo solicite.
- Si el usuario adjunta la consigna, compárala con la grabación. Usa el documento para precisar el entregable, el formato y la rúbrica. Usa la clase para incorporar aclaraciones sobre la coordinación y la entrega. Señala cualquier discrepancia que siga abierta.
- Cuando el usuario pida ayuda para desarrollar la tarea, respeta el alcance, el formato y el nivel del curso. Usa fuentes externas cuando la tarea lo requiera o el usuario lo pida, y cita las fuentes de los datos que se incorporen.
- Crea una carpeta por actividad dentro de `Tareas/Tareas - <curso>`. Identifícala por número y semana si se conocen. Conserva la consigna, los materiales pertinentes y la solución juntos. Usa Word editable (`.docx`) como formato habitual y conserva también los PDF de las consignas o entregas disponibles.

## Guías teóricas de las clases

- Conserva los manuales del aula virtual que el usuario añada dentro del curso correspondiente en `cursos` y consúltalos junto con las guías al desarrollar actividades. Usa las secciones pertinentes y registra su ubicación en `ESTADO_PROYECTO.md`. La consigna y rúbrica vigentes precisan los productos, su orden, mínimos y entrega; el manual aporta teoría y modelos, y la clase y las retroalimentaciones aportan aclaraciones. Señala discrepancias sin trasladar automáticamente los ejemplos del manual a la empresa elegida.
- Las semanas 1, 2 y 3 de Gestión de procesos de negocio, la semana 2 de Gestión de servicios de TI y la semana 1 de Lenguaje de ciencia de datos 2 cuentan con un JSON de temas y guía de aplicación junto a cada transcripción, dentro de `cursos`. Son apuntes permanentes, distintos de los JSON auxiliares del transcriptor; consérvalos al cerrar la sesión.
- Para desarrollar actividades, consulta primero esas guías, la consigna, la rúbrica y las retroalimentaciones pertinentes. Evita releer la transcripción completa por defecto. Vuelve al TXT cuando haya discrepancias, falten detalles o el usuario pregunte qué se dijo en clase.
- Distingue las explicaciones del docente y de los videos de apoyo de los complementos añadidos. Los casos narrados en clase no sustituyen fuentes verificadas cuando se usen datos empresariales o instrucciones técnicas en una entrega. Las guías disponibles no reemplazan el material de semanas posteriores ni convierten una práctica pendiente en una actividad ya realizada.
