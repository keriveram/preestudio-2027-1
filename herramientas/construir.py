#!/usr/bin/env python3
"""Construye los cuadernos del sitio a partir de las fuentes en Markdown.

Uso:
    python herramientas/construir.py                      # todas las fuentes
    python herramientas/construir.py fuentes/integral/u1a-primitivas-riemann.md [...]
    python herramientas/construir.py --sin-ejecutar ...   # solo convierte (más rápido)
    python herramientas/construir.py --solo-indice        # solo regenera book/_toc.yml

Cada fuente `fuentes/<ruta>.md` produce `book/<ruta>.ipynb`:
  * agrega los botones "▶ Abrir interactivo aquí" (JupyterLite del sitio, en lite/) y
    "Abrir en Colab" debajo del título;
  * agrega una celda de configuración oculta (librerías y motor de quices);
  * convierte los bloques {quiz} y {diagnostico} en celdas autocalificadas;
  * ejecuta el cuaderno de principio a fin y guarda las salidas;
  * borra la salida de las celdas con la etiqueta `interactivo` (los deslizadores
    solo tienen sentido con un kernel vivo: JupyterLite, Colab o Jupyter).
Al final regenera `book/_toc.yml` con las páginas que existan.

Formato de las fuentes
----------------------
* Markdown normal (MyST/CommonMark). Una línea `+++` corta la celda de Markdown;
  cada título `## ` también empieza celda nueva.
* Celda de código:
      ```{code-cell}
      :tags: [hide-input]
      código...
      ```
* Quiz (el texto admite $LaTeX$, **negrilla** y `código`):
      ```{quiz} Título del quiz
      ? Enunciado de la pregunta
      - [x] opción correcta :: retroalimentación opcional
      - [ ] opción incorrecta :: retroalimentación opcional
      > Explicación que se muestra al acertar.

      ? Pregunta numérica (se evalúa con tolerancia; por defecto 1 % relativo)
      = 1/3 ~ 2%
      > Explicación.
      ```
  `= valor ~ 0.01` es tolerancia absoluta; `= valor | texto` cambia cómo se muestra la respuesta.
  Varias opciones [x] => pregunta de selección múltiple.
* Diagnóstico (calificación global por tema, con enlaces a repasos):
      ```{diagnostico} Título
      @tema clave | Nombre del tema | ruta/relativa/a/la/raiz.html | Materias que lo usan
      @nivel 0.8 | Mensaje si la fracción de aciertos es ≥ 0.8 (opcional; el de mayor umbral que se cumpla)
      ? [clave] Enunciado...
      - [x] ...
      ```
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "fuentes"
LIBRO = RAIZ / "book"
REPO = "keriveram/preestudio-2027-1"
RAMA = "main"

# ---------------------------------------------------------------------------
# Índice del sitio (orden de la barra lateral). Solo se incluyen las páginas que existen.
# ---------------------------------------------------------------------------
INDICE = [
    ("Módulo 0 · Común (empieza aquí)", [
        "modulo0/diagnostico-general",
        "modulo0/python-minimo",
        ("modulo0/repasos/index", [
            "modulo0/repasos/limites",
            "modulo0/repasos/derivadas",
            "modulo0/repasos/trigonometria",
            "modulo0/repasos/algebra",
            "modulo0/repasos/vectores",
            "modulo0/repasos/complejos",
            "modulo0/repasos/newton-energia",
            "modulo0/repasos/sistemas-valores-propios",
            "modulo0/repasos/funciones-elementales",
            "modulo0/repasos/geometria-analitica",
            "modulo0/repasos/aproximaciones",
            "modulo0/repasos/kit-integrales",
            "modulo0/repasos/conjuntos-conteo",
            "modulo0/repasos/unidades-si",
        ]),
    ]),
    ("Cálculo Integral", [
        "integral/index",
        "integral/diagnostico",
        "integral/nivelacion",
        "integral/u1a-primitivas-riemann",
        "integral/u1b-tfc-numerica",
        "integral/u2a-sustitucion-partes",
        "integral/u2b-trigonometricas",
        "integral/u2c-fracciones-impropias",
        "integral/u3a-areas-volumenes",
        "integral/u3b-arco-masa-trabajo-edo",
        "integral/u4-polares",
        "integral/u4b-parametricas",
        "integral/u5a-sucesiones-series",
        "integral/u5b-potencias-taylor",
        "integral/formulario",
        "integral/evaluacion-final",
        "integral/referencias",
    ]),
    ("Cálculo Vectorial", [
        "vectorial/index",
        "vectorial/diagnostico",
        "vectorial/nivelacion",
        "vectorial/u01-derivadas-parciales",
        "vectorial/u02-gradiente-cadena",
        "vectorial/u03-maximos-lagrange",
        "vectorial/u04-integrales-dobles",
        "vectorial/u05-triples-cambio-variables",
        "vectorial/u06-campos-integrales-linea",
        "vectorial/u07-green",
        "vectorial/u08-divergencia-rotacional",
        "vectorial/u09-integrales-superficie",
        "vectorial/u10-stokes-gauss",
        "vectorial/formulario",
        "vectorial/evaluacion-final",
        "vectorial/referencias",
    ]),
    ("Electricidad y Magnetismo", [
        "em/index",
        "em/diagnostico",
        "em/nivelacion",
        "em/u01-coulomb-campo",
        "em/kit1-flujo",
        "em/kit2-divergencia",
        "em/u02-gauss",
        "em/kit3-integral-linea",
        "em/u03-potencial",
        "em/u04-conductores-capacitancia",
        "em/u05-dielectricos",
        "em/u06-corriente-circuitos-dc",
        "em/u07-campo-magnetico-lorentz",
        "em/kit4-rotacional",
        "em/u08-biot-savart-ampere",
        "em/u09-induccion",
        "em/u10-circuitos-rl-lc-rlc",
        "em/u11-materiales-magneticos",
        "em/u12-maxwell",
        "em/laboratorio",
        "em/formulario",
        "em/evaluacion-final",
        "em/referencias",
    ]),
    ("Oscilaciones y Ondas", [
        "oscilaciones/index",
        "oscilaciones/diagnostico",
        "oscilaciones/nivelacion",
        "oscilaciones/p1-complejos-fasores",
        "oscilaciones/p2-edo-segundo-orden",
        "oscilaciones/u01-osciladores-libres",
        "oscilaciones/u02-forzado-resonancia",
        "oscilaciones/u03-acoplados-modos",
        "oscilaciones/u04-acoplados-forzados",
        "oscilaciones/u05-n-osciladores",
        "oscilaciones/u06-redes-forzadas",
        "oscilaciones/u07-limite-continuo",
        "oscilaciones/u08a-series-fourier",
        "oscilaciones/u08b-paquetes-incertidumbre",
        "oscilaciones/u09-sonido",
        "oscilaciones/u10-ondas-em",
        "oscilaciones/formulario",
        "oscilaciones/evaluacion-final",
        "oscilaciones/referencias",
    ]),
    ("Probabilidad y Estadística", [
        "probabilidad/index",
        "probabilidad/diagnostico",
        "probabilidad/nivelacion",
        "probabilidad/u01-conceptos-variables",
        "probabilidad/u02-descriptiva-una-variable",
        "probabilidad/u03-dos-variables-correlacion",
        "probabilidad/u04-probabilidad-bayes",
        "probabilidad/u05-variables-aleatorias",
        "probabilidad/u06a-modelos-discretos",
        "probabilidad/u06b-modelos-continuos",
        "probabilidad/u07-muestreo-tcl",
        "probabilidad/u08-estimacion-intervalos",
        "probabilidad/u09-pruebas-hipotesis",
        "probabilidad/u10-regresion",
        "probabilidad/formulario",
        "probabilidad/evaluacion-final",
        "probabilidad/referencias",
    ]),
    ("Extra · Mecánica Analítica I (5.º semestre)", [
        "analitica/index",
        "analitica/diagnostico",
        "analitica/nivelacion",
        "analitica/u01-configuracion-ligaduras",
        "analitica/u02-trabajo-virtual",
        "analitica/u03-euler-lagrange",
        "analitica/u04-multiplicadores-disipacion",
        "analitica/u05-lagrangiano-em",
        "analitica/u06-simetrias-noether",
        "analitica/u07-calculo-variacional",
        "analitica/u08-problemas-variacionales",
        "analitica/u09-hamilton-legendre",
        "analitica/u10-ecuaciones-hamilton",
        "analitica/u11-fuerza-central",
        "analitica/u12-kepler",
        "analitica/u13-dispersion",
        "analitica/u14-sistemas-rotantes",
        "analitica/u15-cuerpo-rigido",
        "analitica/u16-trompo",
        "analitica/formulario",
        "analitica/parcial-1",
        "analitica/parcial-2",
        "analitica/parcial-3",
        "analitica/referencias",
    ]),
]


def existe(pagina: str) -> bool:
    return any((LIBRO / f"{pagina}{ext}").exists() for ext in (".ipynb", ".md"))


def escribir_indice() -> None:
    lineas = [
        "# Archivo generado por herramientas/construir.py: edita INDICE allí, no aquí.",
        "format: jb-book",
        "root: intro",
        "parts:",
    ]
    for titulo, entradas in INDICE:
        capitulos = []
        for e in entradas:
            if isinstance(e, tuple):
                padre, hijos = e
                if not existe(padre):
                    continue
                capitulos.append(f"      - file: {padre}")
                hs = [h for h in hijos if existe(h)]
                if hs:
                    capitulos.append("        sections:")
                    capitulos += [f"          - file: {h}" for h in hs]
            elif existe(e):
                capitulos.append(f"      - file: {e}")
        if capitulos:
            lineas += [f'  - caption: "{titulo}"', "    chapters:"] + capitulos
    (LIBRO / "_toc.yml").write_text("\n".join(lineas) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Texto de quiz -> HTML
# ---------------------------------------------------------------------------
_MATH = re.compile(r"(\$\$.+?\$\$|\$.+?\$)", re.S)


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def a_html(s: str) -> str:
    partes = _MATH.split(s.strip())
    out = []
    for p in partes:
        if not p:
            continue
        if p.startswith("$$"):
            out.append("\\[" + _esc(p[2:-2]) + "\\]")
        elif p.startswith("$") and len(p) > 1:
            out.append("\\(" + _esc(p[1:-1]) + "\\)")
        else:
            t = _esc(p)
            t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
            t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
            t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
            out.append(t)
    return "".join(out)


_NS = {k: getattr(math, k) for k in ("pi", "e", "sqrt", "exp", "log", "sin", "cos", "tan", "atan")}
_NS["ln"] = math.log


def parsear_quiz(lineas: list[str], modo: str, titulo: str, origen: str) -> dict:
    preguntas: list[dict] = []
    temas: dict = {}
    niveles: list = []
    actual = None
    ultimo = None  # 'texto' | 'opcion' | 'explicacion'

    def error(msg):
        raise SystemExit(f"[{origen}] quiz «{titulo}»: {msg}")

    for l in lineas:
        s = l.rstrip()
        if not s.strip():
            continue
        if s.startswith("@nivel "):
            umbral, _, msg = s[7:].partition("|")
            niveles.append({"min": float(umbral), "msg": a_html(msg.strip())})
            continue
        if s.startswith("@tema "):
            partes = [p.strip() for p in s[6:].split("|")] + ["", "", ""]
            temas[partes[0]] = {"nombre": partes[1], "url": partes[2], "materias": partes[3]}
            continue
        if s.startswith("? "):
            actual = {"texto": s[2:].strip(), "opciones": [], "explicacion": []}
            m = re.match(r"\[([\w-]+)\]\s*(.*)", actual["texto"])
            if m:
                actual["tema"], actual["texto"] = m.group(1), m.group(2)
            preguntas.append(actual)
            ultimo = "texto"
            continue
        if actual is None:
            error(f"línea fuera de una pregunta: {s!r}")
        m = re.match(r"^- \[( |x|X)\]\s+(.*)$", s)
        if m:
            texto, _, fb = m.group(2).partition(" :: ")
            actual["opciones"].append({"t": texto.strip(), "ok": m.group(1) != " ", "fb": fb.strip()})
            ultimo = "opcion"
            continue
        if s.startswith("= "):
            expr, _, mostrar = s[2:].partition(" | ")
            expr, _, tol = expr.partition(" ~ ")
            try:
                actual["valor"] = float(eval(expr.strip(), {"__builtins__": {}}, _NS))
            except Exception as exc:  # noqa: BLE001
                error(f"no pude evaluar {expr!r}: {exc}")
            expr = expr.strip()
            actual["mostrar"] = mostrar.strip() or expr.replace("*", "·")
            tol = tol.strip()
            if tol.endswith("%"):
                actual["tolRel"] = float(tol[:-1]) / 100
            elif tol:
                actual["tol"] = float(tol)
            ultimo = "numero"
            continue
        if s.startswith(">"):
            actual["explicacion"].append(s[1:].strip())
            ultimo = "explicacion"
            continue
        if s.startswith("!fb "):
            actual["fb"] = s[4:].strip()
            continue
        # continuación de la línea anterior
        if ultimo == "texto":
            actual["texto"] += " " + s.strip()
        elif ultimo == "opcion":
            actual["opciones"][-1]["t"] += " " + s.strip()
        elif ultimo == "explicacion":
            actual["explicacion"].append(s.strip())
        else:
            error(f"no sé dónde va la línea {s!r}")

    salida = []
    for i, p in enumerate(preguntas, 1):
        q = {"texto": a_html(p["texto"]), "explicacion": a_html(" ".join(p["explicacion"]))}
        if "tema" in p:
            q["tema"] = p["tema"]
            if p["tema"] not in temas:
                error(f"pregunta {i}: tema desconocido {p['tema']!r}")
        if "valor" in p:
            if p["opciones"]:
                error(f"pregunta {i}: tiene opciones y valor numérico")
            q.update(tipo="numero", valor=p["valor"], mostrar=a_html(p["mostrar"]))
            for k in ("tol", "tolRel"):
                if k in p:
                    q[k] = p[k]
            if "fb" in p:
                q["fb"] = a_html(p["fb"])
        else:
            n_ok = sum(o["ok"] for o in p["opciones"])
            if len(p["opciones"]) < 2 or n_ok == 0:
                error(f"pregunta {i}: necesita al menos 2 opciones y una correcta")
            q["tipo"] = "multiple" if n_ok > 1 else "opcion"
            q["opciones"] = [
                {"t": a_html(o["t"]), "ok": o["ok"], **({"fb": a_html(o["fb"])} if o["fb"] else {})}
                for o in p["opciones"]
            ]
        if modo == "diagnostico" and "tema" not in q:
            error(f"pregunta {i}: en un diagnóstico cada pregunta necesita [tema]")
        salida.append(q)
    if not salida:
        error("no tiene preguntas")
    datos = {"modo": modo, "titulo": titulo or ("Diagnóstico" if modo == "diagnostico" else "Quiz"),
             "preguntas": salida}
    if temas:
        datos["temas"] = temas
    if niveles:
        datos["niveles"] = sorted(niveles, key=lambda n: -n["min"])
    return datos


# ---------------------------------------------------------------------------
# Fuente -> celdas
# ---------------------------------------------------------------------------
_APERTURA = re.compile(r"^(`{3,})\{(code-cell|quiz|diagnostico)\}\s*(.*)$")


def parsear_fuente(texto: str, origen: str) -> list[dict]:
    lineas = texto.split("\n")
    celdas: list[dict] = []
    buf: list[str] = []
    cerca_md = None  # cerca de un bloque de código de Markdown (```python etc.)

    def volcar():
        contenido = "\n".join(buf).strip("\n")
        if contenido.strip():
            celdas.append({"tipo": "md", "texto": contenido})
        buf.clear()

    i = 0
    while i < len(lineas):
        l = lineas[i]
        m = _APERTURA.match(l) if cerca_md is None else None
        if m:
            volcar()
            cerca, tipo, arg = m.group(1), m.group(2), m.group(3).strip()
            cuerpo = []
            i += 1
            while i < len(lineas) and lineas[i].strip() != cerca:
                cuerpo.append(lineas[i])
                i += 1
            if i >= len(lineas):
                raise SystemExit(f"[{origen}] bloque {{{tipo}}} sin cerrar")
            if tipo == "code-cell":
                etiquetas: list[str] = []
                while cuerpo and re.match(r"^:(\w+):", cuerpo[0]):
                    clave, valor = re.match(r"^:(\w+):\s*(.*)$", cuerpo[0]).groups()
                    if clave == "tags":
                        etiquetas = [t.strip() for t in valor.strip("[] ").split(",") if t.strip()]
                    cuerpo.pop(0)
                celdas.append({"tipo": "code", "texto": "\n".join(cuerpo).strip("\n"), "tags": etiquetas})
            else:
                datos = parsear_quiz(cuerpo, "diagnostico" if tipo == "diagnostico" else "quiz", arg, origen)
                celdas.append({"tipo": "quiz", "datos": datos})
            i += 1
            continue
        if cerca_md is None and l.strip() == "+++":
            volcar()
            i += 1
            continue
        mc = re.match(r"^(\s*)(`{3,}|~{3,})", l)
        if mc:
            if cerca_md is None:
                cerca_md = mc.group(2)
            elif l.strip() == cerca_md:
                cerca_md = None
        if cerca_md is None and l.startswith("## ") and any(x.strip() for x in buf):
            volcar()
        buf.append(l)
        i += 1
    volcar()
    return celdas


# ---------------------------------------------------------------------------
# Celda de configuración
# ---------------------------------------------------------------------------
CONFIG = '''#@title ⚙️ Configuración: ejecuta esta celda primero (no necesitas leerla)
# Carga numpy, matplotlib e ipywidgets y define el motor de los quices.
# Sirve en el modo interactivo del sitio (JupyterLite/Pyodide), en Colab y en Jupyter.
import sys
_EN_NAVEGADOR = "pyodide" in sys.modules or sys.platform == "emscripten"  # JupyterLite (Pyodide)
if _EN_NAVEGADOR:  # en el navegador no hay pip: piplite/micropip (el await impide la carga automática)
    try:
        import piplite as _instalador
    except ImportError:
        import micropip as _instalador
    await _instalador.install(["numpy", "matplotlib", "ipywidgets"])
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import HTML, display
try:
    import ipywidgets as widgets
except ImportError:  # entornos sin ipywidgets
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "ipywidgets"])
    import ipywidgets as widgets
from ipywidgets import interact, FloatSlider, IntSlider, Dropdown, Checkbox, fixed
%matplotlib inline
plt.rcParams.update({
    "figure.figsize": (7, 4), "figure.dpi": 100, "axes.grid": True, "grid.alpha": 0.3,
    "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "figure.autolayout": True,
})
np.set_printoptions(precision=4, suppress=True)
_RAIZ = "__RAIZ__"
_MOTOR_QUIZ = r"""__MOTOR__"""

def mostrar_quiz(datos):
    """Muestra un quiz autocalificado (los datos vienen en base64)."""
    import hashlib
    uid = "pq" + hashlib.md5(datos.encode()).hexdigest()[:10]
    display(HTML('<div id="%s" class="pq-caja mathjax_process"></div><script>%s\\n'
                 'PQuiz.montar("%s", "%s", "%s");</script>' % (uid, _MOTOR_QUIZ, uid, datos, _RAIZ)))
'''


AVISO_INTERACTIVO = ("# ▶ Deslizadores: pulsa «▶ Abrir interactivo aquí» (arriba de la página) y ejecuta "
                     "las celdas en orden.\n# Alternativa: Colab o Jupyter. En la página estática no aparecen.\n")


def celda_config(pagina: str) -> nbformat.NotebookNode:
    profundidad = pagina.count("/")
    raiz = "../" * profundidad
    motor = (RAIZ / "herramientas" / "motor_quiz.js").read_text(encoding="utf-8")
    if '"""' in motor:
        raise SystemExit('motor_quiz.js no puede contener """')
    codigo = CONFIG.replace("__RAIZ__", raiz).replace("__MOTOR__", motor)
    c = new_code_cell(codigo)
    c.metadata = {"tags": ["remove-cell"], "cellView": "form", "jupyter": {"source_hidden": True}}
    return c


def celda_quiz(datos: dict) -> nbformat.NotebookNode:
    b64 = base64.b64encode(json.dumps(datos, ensure_ascii=False).encode("utf-8")).decode("ascii")
    titulo = "🩺 Diagnóstico" if datos["modo"] == "diagnostico" else "📝 Quiz"
    c = new_code_cell(f'#@title {titulo}: ejecuta esta celda para responder\nmostrar_quiz("{b64}")')
    c.metadata = {"tags": ["remove-input"], "cellView": "form", "jupyter": {"source_hidden": True}}
    return c


def url_lite(pagina: str) -> str:
    """Ruta relativa (desde la página HTML del libro) al cuaderno en el JupyterLite del sitio."""
    return "../" * pagina.count("/") + f"lite/notebooks/index.html?path={pagina}.ipynb"


def boton_colab(pagina: str) -> str:
    url = f"https://colab.research.google.com/github/{REPO}/blob/{RAMA}/book/{pagina}.ipynb"
    return f"[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)]({url})"


def botones(pagina: str) -> str:
    """Botón principal (JupyterLite en el propio sitio) y Colab como alternativa."""
    return (f'<a class="boton-lite" href="{url_lite(pagina)}" target="_blank" rel="noopener">'
            f"▶ Abrir interactivo aquí</a> {boton_colab(pagina)}")


def construir_cuaderno(fuente: Path) -> tuple[nbformat.NotebookNode, str]:
    pagina = fuente.relative_to(FUENTES).with_suffix("").as_posix()
    celdas = parsear_fuente(fuente.read_text(encoding="utf-8"), str(fuente.relative_to(RAIZ)))
    if not celdas or celdas[0]["tipo"] != "md" or not celdas[0]["texto"].lstrip().startswith("# "):
        raise SystemExit(f"[{fuente}] la primera celda debe empezar con el título '# ...'")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
        "language_info": {"name": "python"},
        "colab": {"provenance": [], "toc_visible": True},
    }
    for k, c in enumerate(celdas):
        if c["tipo"] == "md":
            texto = c["texto"]
            if k == 0:
                titulo, _, resto = texto.lstrip().partition("\n")
                texto = f"{titulo}\n\n{botones(pagina)}\n{resto}"
            nb.cells.append(new_markdown_cell(texto))
            if k == 0:
                nb.cells.append(celda_config(pagina))
        elif c["tipo"] == "code":
            tags = list(c["tags"])
            texto = c["texto"]
            if "interactivo" in tags:
                texto = AVISO_INTERACTIVO + texto
            cc = new_code_cell(texto)
            if "interactivo" in tags and "remove-output" not in tags:
                tags.append("remove-output")
            if tags:
                cc.metadata["tags"] = tags
            nb.cells.append(cc)
        else:
            nb.cells.append(celda_quiz(c["datos"]))
    return nb, pagina


def ejecutar(nb: nbformat.NotebookNode, carpeta: Path, nombre: str) -> bool:
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError

    import shutil
    import tempfile
    from jupyter_client import KernelManager

    original = nbformat.from_dict(json.loads(json.dumps(nb)))
    for intento in range(3):
        # Transporte IPC (sockets locales): con TCP el cliente a veces se quedaba esperando
        # mensajes que nunca llegaban. Los sockets van a una carpeta temporal que se borra.
        tmp = tempfile.mkdtemp(prefix="nucleo-")
        km = KernelManager(kernel_name="python3", transport="ipc")
        km.ip = str(Path(tmp) / "k")
        cliente = NotebookClient(nb, km=km, timeout=60, startup_timeout=60, kernel_name="python3",
                                 record_timing=False, resources={"metadata": {"path": str(carpeta)}})
        try:
            cliente.execute()
            break
        except CellExecutionError as exc:
            print(f"  ✗ ERROR al ejecutar {nombre}:\n{exc}", file=sys.stderr)
            return False
        except Exception as exc:  # noqa: BLE001  (núcleo colgado o muerto: reintentar)
            print(f"  ⟳ reintento {intento + 1} en {nombre}: {type(exc).__name__}: {exc}", file=sys.stderr)
            nb.cells = original.cells
            original = nbformat.from_dict(json.loads(json.dumps(nb)))
        finally:
            if km.has_kernel:  # nbclient no apaga un núcleo que no creó él
                km.shutdown_kernel(now=True)
            shutil.rmtree(tmp, ignore_errors=True)
    else:
        return False
    avisos = 0
    for c in nb.cells:
        if c.cell_type != "code":
            continue
        for o in c.get("outputs", []):
            if o.get("output_type") == "stream" and o.get("name") == "stderr":
                avisos += 1
                print(f"  ⚠ stderr en {nombre}: {o.get('text', '')[:300]}", file=sys.stderr)
        if "interactivo" in c.metadata.get("tags", []):
            c.outputs = []
            c.execution_count = None
    nb.metadata.pop("widgets", None)
    return True


def main(args: list[str]) -> int:
    sin_ejecutar = "--sin-ejecutar" in args
    if "--solo-indice" in args:
        escribir_indice()
        print("Índice regenerado.")
        return 0
    rutas = [Path(a).resolve() for a in args if not a.startswith("--")]
    if not rutas:
        rutas = sorted(FUENTES.rglob("*.md"))
    fallos = 0
    for fuente in rutas:
        nb, pagina = construir_cuaderno(fuente)
        destino = LIBRO / f"{pagina}.ipynb"
        destino.parent.mkdir(parents=True, exist_ok=True)
        print(f"→ {pagina}")
        if not sin_ejecutar and not ejecutar(nb, destino.parent, pagina):
            fallos += 1
            continue
        nbformat.validate(nb)
        nbformat.write(nb, destino)
    escribir_indice()
    print("Listo." if not fallos else f"{fallos} cuaderno(s) con errores.")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
