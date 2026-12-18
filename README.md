# Preestudio 2027-1 · Física UNAL Bogotá

Cuadernos de estudio abiertos (Jupyter Book) para materias de los primeros semestres de Física,
siguiendo los programas de la Universidad Nacional de Colombia, sede Bogotá. Hoy cubre Cálculo
Integral, Cálculo Vectorial, Electricidad y Magnetismo, Oscilaciones y Ondas, Probabilidad y
Estadística Fundamental y Mecánica Analítica I, y está pensado para crecer con más materias.
Tiene una portada con un plan sugerido y el mapa de conexiones, un Módulo 0 común (diagnóstico,
Python mínimo, mini-repasos) y una sección por materia; cada unidad es un cuaderno con
simulaciones que corren en el navegador, ejercicios con pistas plegadas y un quiz que se
califica solo.

- **Sitio publicado:** <https://keriveram.github.io/preestudio-2027-1/> (cuando esté activado
  GitHub Pages; ver abajo).
- **Qué cubre:** [`TEMARIO.md`](TEMARIO.md) · **Avance:** [`PROGRESO.md`](PROGRESO.md) ·
  **Decisiones tomadas:** [`DECISIONES.md`](DECISIONES.md) · **Cómo agregar una materia:**
  [`CONTRIBUIR.md`](CONTRIBUIR.md)

## Usarlo sin instalar nada

- Leer en el sitio web (funciona en el celular; los quices se califican en el navegador).
- Para mover los deslizadores: botón **Abrir interactivo aquí** de cada unidad (corre en el
  navegador) o **Abrir en Colab**; ejecutar primero la celda *Configuración* y después las demás
  en orden.

## Correrlo en tu computador

Necesitas **Python 3.10-3.12**. En una terminal, desde la carpeta del repositorio:

```bash
python -m venv .venv
```

```bash
source .venv/bin/activate
```

(En Windows: `.venv\Scripts\activate`.)

```bash
pip install -r requirements.txt
```

Para abrir y ejecutar los cuadernos con deslizadores:

```bash
jupyter lab book
```

Para compilar el sitio y verlo en el navegador (abre `book/_build/html/index.html`):

```bash
jupyter-book build book
```

`requirements.txt` instala: `jupyter-book` 1.x y `sphinxcontrib-mermaid` (el sitio y el mapa de
conexiones), `numpy`, `scipy`, `matplotlib` e `ipywidgets` (las simulaciones), y `jupyterlab`,
`ipykernel`, `nbclient`, `nbformat` (ejecutar cuadernos).

## Cómo está organizado

```
fuentes/<materia>/<página>.md   ← fuente de cada unidad (Markdown + celdas de código + quices)
book/<materia>/<página>.ipynb   ← cuaderno generado y ejecutado (no editar a mano)
book/<materia>/*.md             ← páginas sin código: presentación, formulario, evaluación, referencias
book/intro.md                   ← portada
herramientas/construir.py       ← convierte fuentes en cuadernos, los ejecuta y arma el índice
herramientas/motor_quiz.js      ← motor de los quices (JavaScript, sin kernel)
.github/workflows/deploy.yml    ← compila y publica en GitHub Pages
```

Después de editar una fuente, regenera su cuaderno (lo ejecuta de principio a fin) y compila:

```bash
python herramientas/construir.py fuentes/integral/u1a-primitivas-riemann.md
```

```bash
jupyter-book build book
```

## Publicación en GitHub Pages

El workflow `.github/workflows/deploy.yml` compila el libro en cada push (en cualquier rama sirve
de verificación) y **publica solo desde `main`**. Para activarlo una vez:

1. En GitHub: *Settings → Pages → Build and deployment → Source:* **GitHub Actions**.
2. Fusiona la rama de trabajo en `main` (o haz push a `main`).

Todo el contenido es original; no se incluyen PDFs ni material de otras personas.

## Licencia

Hay dos licencias, una para el código y otra para el contenido:

- **Código** (`herramientas/`, los scripts y estilos de `book/_static/`, el workflow): licencia
  MIT, en [`LICENSE`](LICENSE). Se puede usar, copiar y modificar para cualquier fin, siempre que
  se conserve el aviso de la licencia.
- **Contenido** (textos, cuadernos, ejercicios, quices y figuras de `fuentes/` y `book/`):
  licencia Creative Commons Atribución-CompartirIgual 4.0 (CC BY-SA 4.0), en
  [`LICENSE-CONTENIDO.md`](LICENSE-CONTENIDO.md). Se puede copiar, adaptar y compartir, también
  en otros cursos, siempre que se cite la fuente y lo que se derive se comparta con la misma
  licencia.
