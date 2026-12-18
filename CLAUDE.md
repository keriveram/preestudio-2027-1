# CLAUDE.md — guía para trabajar en este repositorio

Sitio de preestudio (Jupyter Book 1.x publicado en GitHub Pages) para cinco materias de Física
UNAL Bogotá que se ven juntas en 2027-1: Cálculo Integral, Cálculo Vectorial, Electricidad y
Magnetismo, Oscilaciones y Ondas, Probabilidad y Estadística.

El objetivo es llegar a clase con la intuición armada y los prerrequisitos frescos, no
reemplazar el curso. Todo el contenido es original: no subir PDFs ni material de otras personas.

## Archivos de control (leer siempre primero)
- `TEMARIO.md`: qué se cubre en cada unidad (NÚCLEO / PROFUNDIZACIÓN; en el sitio se llaman «Esencial» y «Para profundizar»).
- `PROGRESO.md`: lista de verificación de cada página del sitio.
- `DECISIONES.md`: decisiones tomadas sin consultar y su razón. Anotar ahí cada nueva decisión.

## Material real de la UNAL (leer antes de escribir o revisar cualquier unidad)
- `referencias_unal/FUENTES_UNAL.md`: orden, énfasis y estilo de ejercicios de cursos reales de la
  UNAL (clases de Oscilaciones, complementos de parcial de E&M, bancos de Cálculo Integral). **Manda
  sobre TEMARIO.md** en orden, énfasis y estilo. Trae ajustes concretos por materia.
- `referencias_unal/LAB_MEDICIONES_EM.md`: las 12 prácticas del laboratorio de Mediciones
  Electromagnéticas de un grupo (usados como datos de ejemplo, sin nombres), con resultados y la unidad del sitio a la que corresponde cada una.
  Recuadros `> **En el laboratorio, práctica N ...**` (datos de un grupo, en impersonal y sin nombres) y página de cierre `em/laboratorio`.
- Las unidades escritas antes de que existieran estos archivos se revisan en el Paso 4 de `PROGRESO.md`.

## Nivelación de entrada
- `NIVELACION.md`: encargo de diagnóstico ampliado + página `nivelacion` ("Antes de empezar") por
  materia, y mini-repasos nuevos del Módulo 0. Las materias que aún no existen la llevan desde el
  inicio; las ya hechas se completan en el Paso 3.3b de `PROGRESO.md`.

## Flujo de trabajo (autónomo, sin pedir aprobación)
1. Si el usuario dice "sigue": leer `PROGRESO.md` y `DECISIONES.md` y continuar desde la primera
   casilla sin marcar.
2. Orden de construcción: el de `PROGRESO.md` (Módulo 0 → Integral → Vectorial → E&M → nivelación →
   Oscilaciones → Probabilidad → Paso 4 → Paso 5: Mecánica Analítica I, ver
   `referencias_unal/MECANICA_ANALITICA_I.md`). Unidad por unidad.
3. Después de cada unidad: construir y ejecutar su cuaderno sin errores, compilar el libro,
   marcar la casilla en `PROGRESO.md`, commit y push a la rama de trabajo.

## Cómo se construye
- Fuentes de las unidades: `fuentes/<materia>/<página>.md`. Generados: `book/<materia>/<página>.ipynb`
  (no editar a mano).
- Construir y ejecutar una o varias fuentes:
  `python herramientas/construir.py fuentes/integral/u1a-primitivas-riemann.md`
  (sin argumentos construye todas).
- Compilar el sitio: `jupyter-book build book` (salida en `book/_build/html`).
- Entorno local de esta sesión: `source /home/user/venv-libro/bin/activate` (si no existe:
  `pip install -r requirements.txt`).

## Formato de las fuentes
- Celdas de código: bloques ```` ```{code-cell} ```` (opcionalmente con `:tags: [hide-input]`,
  `[interactivo]`, etc.). La celda `interactivo` lleva el `interact(...)`; su salida se borra.
- Cortes de celda de Markdown: una línea con `+++`.
- Quices: bloques ```` ```{quiz} ```` (formato descrito en `herramientas/construir.py`).
- Pistas y soluciones: `<details><summary>Pista 1</summary>` … `</details>` con líneas en blanco
  alrededor del contenido.
- Conexiones entre materias: cita que empieza por `> **Conexión ...**`, en las dos unidades.
- Gráficas siempre con números en los ejes y etiquetas.
- Referencias: nombrar la sección por su tema; nunca inventar números de página.
- Tono: sobrio, de libro de texto. Sin emojis ni tono de chat; el material es para cualquier
  estudiante, así que nada de planes, materias o archivos personales. Se conservan ★ (dificultad)
  y ✓ (comprobaciones). Marcas en el texto: «Esencial», «Para profundizar», «opcional»; en las
  tablas de índice, la columna «Cuándo» con «Antes» / «Más adelante».
- Ejercicios al estilo de los parciales de la UNAL: marcarlos *(Tipo parcial: …)* y escribir
  enunciados propios, nunca copiados.
