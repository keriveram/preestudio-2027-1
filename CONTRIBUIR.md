# Cómo contribuir

Estos cuadernos están pensados para crecer: se pueden corregir errores, mejorar una unidad o
agregar una materia nueva. Todo el contenido queda bajo CC BY-SA 4.0 y el código bajo MIT (ver
[`README.md`](README.md#licencia)), así que lo que se aporte se publica con esas licencias.

## Corregir o mejorar una unidad

1. Edita la fuente en `fuentes/<materia>/<página>.md`. Los `.ipynb` de `book/` se generan; no
   se editan a mano.
2. Regenera ese cuaderno (lo ejecuta de principio a fin):

   ```bash
   python herramientas/construir.py fuentes/<materia>/<página>.md
   ```

3. Compila el sitio y revisa la página en `book/_build/html/`:

   ```bash
   jupyter-book build book
   ```

Las páginas sin código (`index.md`, `formulario.md`, `evaluacion-final.md`, `referencias.md`)
están directamente en `book/<materia>/` y se editan ahí.

## Agregar una materia

1. **Carpeta de fuentes:** `fuentes/<materia>/`, con un nombre corto en minúsculas y sin tildes
   (por ejemplo `fuentes/termodinamica/`). Lo usual es tener `diagnostico.md`, `nivelacion.md`
   y una fuente por unidad (`u01-....md`, `u02-....md`, …).
2. **Páginas sin código** en `book/<materia>/`: `index.md` (presentación, temario por unidades
   con la columna «Cuándo», conexiones con otras materias), `formulario.md`,
   `evaluacion-final.md` y `referencias.md`. Sirven de modelo las de cualquier materia existente.
3. **Índice del sitio:** agrega la materia a la lista `INDICE` de `herramientas/construir.py`.
   El archivo `book/_toc.yml` se genera desde ahí.
4. **Portada:** agrega una fila a la tabla «Materias» de `book/intro.md` y, si tiene conexiones
   fuertes con otras, súmala al mapa (`herramientas/mapa_portada.py`, cuya salida se pega en la
   portada).
5. **Construye todo** y revisa que compile sin advertencias nuevas:

   ```bash
   python herramientas/construir.py fuentes/<materia>/*.md
   jupyter-book build book
   ```

## Formato de las fuentes

El formato completo está en la cabecera de `herramientas/construir.py`. Lo principal:

- Markdown con matemáticas en `$...$` y `$$...$$`; una línea `+++` corta la celda.
- Celdas de código con ```` ```{code-cell} ````; la etiqueta `interactivo` marca las que usan
  deslizadores (su salida se borra en la página fija).
- Quices con ```` ```{quiz} ```` y diagnósticos con ```` ```{diagnostico} ````; se califican
  solos en el navegador.
- Pistas y soluciones plegadas con `<details><summary>Pista 1</summary> … </details>`.
- Secciones marcadas `· Esencial` o `· Para profundizar`; ejercicios con ★, ★★ o ★★★, y
  *opcional* cuando repiten técnica.
- Recuadros `> **Conexión con …**` donde una materia se toca con otra.
- Gráficas siempre con números en los ejes y etiquetas.

## Estilo

- Tono sobrio, de libro de texto, escrito para cualquier estudiante. Sin emojis.
- De la idea física a la formalización: primero la intuición, después la definición.
- Todo el texto y los ejercicios son originales. Los ejercicios que imitan el estilo de los
  parciales de la UNAL se marcan *(Tipo parcial: …)* y se escriben con enunciados propios; no se
  copian exámenes, libros ni apuntes de otras personas.
- En las referencias, cita los libros por su tema y nunca inventes números de página.

## Proponer cambios

Abre un *pull request* en el repositorio con los cambios en `fuentes/` y los cuadernos
regenerados en `book/`. El workflow de GitHub compila el sitio en cada rama para comprobar que
no se rompe nada; solo publica desde `main`.
