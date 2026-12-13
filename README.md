# cibertec_resumidor

Transcribe grabaciones de clase mediante Groq, conserva el TXT y una guía teórica en JSON cuando se solicite, y organiza las consignas, soluciones y retroalimentaciones por curso.

## Continuar desde un chat nuevo

Lee primero `AGENTS.md` y `ESTADO_PROYECTO.md`. Este último registra los materiales, avances y pendientes por curso; comprueba los archivos actuales antes de continuar.

Para desarrollar una actividad, usa principalmente los JSON `Semana NN - Temas y guía de aplicación.json` de su curso. Revísalos junto con la consigna, la rúbrica, los trabajos previos, las retroalimentaciones y el avance integrado más reciente, como T1 o T2. Así se continúa lo ya trabajado y se evitan decisiones contradictorias entre entregas.

Consulta la transcripción cuando falten detalles, haya discrepancias o se pregunte qué se dijo en clase. Los JSON son guías teóricas y no sustituyen la comprobación de plazos, avisos o aclaraciones al cierre de una sesión. Distingue siempre la explicación docente de los complementos añadidos.

El flujo se aplica por igual a Gestión de procesos de negocio, Gestión de servicios de TI y Lenguaje de ciencia de datos 2, y a los cursos que se incorporen después. No trasladar la empresa o las decisiones de un curso a otro. Actualiza el estado al avanzar y no marques una entrega como enviada por la sola existencia del archivo.

## Estructura

```text
audios/                                  Grabaciones nuevas y archivos de trabajo
└── Grabaciones y auxiliares de procesamiento
cursos/
├── Gestión de procesos de negocio/      Transcripciones TXT y guías teóricas JSON
├── Lenguaje de ciencia de datos 2/
└── Gestión de servicios de TI/
Tareas/
├── Tareas - Gestión de procesos de negocio/
│   ├── Actividad 1 - Semana 1/           Informe presentado en PDF
│   ├── Actividad 2 - Semana 2/           Consigna, solución y retroalimentación
│   ├── T1 - Avance del proyecto/         Consigna y avance integrado
│   └── Actividad 3/                     Consigna, documento integrado con fase B y diagramas
├── Tareas - Lenguaje de ciencia de datos 2/
└── Tareas - Gestión de servicios de TI/
    └── ET1 - Primera evaluación teórica/ Consigna original y ficha de actividad JSON
transcribir.py
AGENTS.md
README.md
ESTADO_PROYECTO.md                       Avances y pendientes para retomar el trabajo
```

Git conserva el código, las transcripciones archivadas en `cursos/`, sus guías teóricas y `ESTADO_PROYECTO.md`. Las transcripciones de consulta ajenas a los cursos se guardan en `transcripciones/`. El marcador `.gitkeep` conserva `audios/` para grabaciones nuevas.

`Tareas/` conserva las consignas, los PDF y Word, el código, los archivos de requisitos y los recursos de documentación. `ESTADO_PROYECTO.md` registra las entregas y pendientes. Los entornos virtuales, las dependencias instaladas y las cachés se excluyen a cualquier profundidad. En otra PC, recrea el entorno de cada actividad e instala las dependencias indicadas en su documentación o en `requirements.txt`, cuando exista.

Los datos locales CSV y Parquet de las tareas, los binarios, los manuales PDF de `cursos/`, las grabaciones, los temporales y `.env` se conservan localmente. Usa la fuente o el comando de descarga indicado en la actividad cuando esté disponible. También puedes copiar los datos necesarios desde la máquina principal.

## Requisitos

- Python 3.11 o posterior.
- FFmpeg y `ffprobe` disponibles en el `PATH`.
- Acceso a Internet y una clave de Groq en la variable `GROQ_API_KEY` o en un archivo `.env` en la raíz del proyecto.

El transcriptor usa la biblioteca estándar de Python. Para configurar la clave, copia `.env.example` a `.env` y completa `GROQ_API_KEY` con tu clave de Groq. Puedes revisar la configuración local con `python transcribir.py --verificar`.

## Grabaciones y transcripciones

Coloca la grabación de audio o video en `audios`. Si solo hay una grabación en la carpeta, puedes omitir la ruta.

```powershell
python transcribir.py --idioma es --primer-fragmento
python transcribir.py --idioma es
```

Revisa la muestra antes de continuar con el segundo comando. Si hay varias grabaciones o si el archivo está en otra carpeta, indica su ruta local como primer argumento.

El TXT se genera junto al original. Una vez verificada la transcripción completa, archívala en la carpeta del curso dentro de `cursos`. Nombra el TXT por semana y tema principal cuando se conozcan. El transcriptor busca en las carpetas de curso para reutilizar transcripciones de grabaciones idénticas.

Mantén el original, el SRT, el JSON auxiliar y el progreso en `audios`, sin subcarpetas por curso. Guarda el TXT completo y una guía teórica JSON en el curso correspondiente; distingue los complementos de lo explicado en clase. Tras verificar la transcripción, pregunta al usuario si desea limpiar el audio y sus auxiliares y espera su confirmación. Conserva las guías de temas y las retroalimentaciones como materiales permanentes.

## Tareas

Crea una subcarpeta por actividad dentro de `Tareas/Tareas - <curso>`. Identifícala por número y semana cuando estén confirmados. Guarda ahí la consigna original, los materiales necesarios y la solución. El formato habitual para desarrollar la tarea es **Word editable (`.docx`)**. Conserva también los PDF de las consignas, los informes previos y las versiones de entrega disponibles en la carpeta de la actividad correspondiente.
