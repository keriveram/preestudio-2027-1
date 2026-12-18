#!/usr/bin/env python3
"""Construye el sitio JupyterLite (Python en el navegador con Pyodide) dentro del libro.

Uso (después de `jupyter-book build book`):
    python herramientas/construir_lite.py            # salida en book/_build/html/lite

Copia todos los .ipynb de book/ (conservando carpetas, sin _build) y corre `jupyter lite build`.
Así el cuaderno book/<ruta>.ipynb queda en lite/notebooks/index.html?path=<ruta>.ipynb, que es
adonde apunta el botón «▶ Abrir interactivo aquí» que pone construir.py.
La configuración de JupyterLite está en lite/jupyter_lite_config.json.

Dentro de JupyterLite las rutas relativas del Markdown se resuelven contra lite/files/, así que la copia de
cada cuaderno se adapta (el .ipynb de book/ no se toca):
  * se quita el botón «▶ Abrir interactivo aquí» (ya estás en el modo interactivo; queda Colab);
  * los enlaces a otros cuadernos pasan a /<repo>/lite/notebooks/index.html?path=<ruta>.ipynb y los
    enlaces a páginas .md del libro, a /<repo>/<ruta>.html. JupyterLite deja intactas las rutas que
    empiezan por «/», por eso se usan rutas absolutas del sitio.

ipywidgets no viene con Pyodide: se descargan sus ruedas (ipywidgets, comm, jupyterlab_widgets,
mismas versiones que el entorno de compilación) y se publican en el índice de piplite del sitio,
para que la celda de configuración las instale sin depender de PyPI.
"""
from __future__ import annotations

import json
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LIBRO = RAIZ / "book"
SALIDA = LIBRO / "_build" / "html" / "lite"
RUEDAS = ["ipywidgets", "comm", "jupyterlab_widgets"]

sys.path.insert(0, str(RAIZ / "herramientas"))
from construir import REPO  # noqa: E402

# Raíz del sitio en GitHub Pages (sitio de proyecto: https://<usuario>.github.io/<repo>/).
BASE = "/" + REPO.split("/")[1] + "/"
BOTON_LITE = re.compile(r'<a class="boton-lite"[^>]*>[^<]*</a>[ \t]*')
ENLACE_MD = re.compile(r"(?<!!)(\[[^\]]*\]\()([^)\s]+)(\))")
ENLACE_HTML = re.compile(r'(<a\s[^>]*href=")([^"]+)(")')


def destino_lite(destino: str, rel: str) -> str:
    """Traduce un enlace relativo de un cuaderno a una ruta absoluta que sirva dentro de lite."""
    if re.match(r"^([a-z][a-z0-9+.-]*:|#|/)", destino, re.I):
        return destino
    ruta, _, ancla = destino.partition("#")
    ancla = f"#{ancla}" if ancla else ""
    ruta = posixpath.normpath(posixpath.join(posixpath.dirname(rel), ruta))
    if ruta.startswith(".."):
        return destino
    if ruta.endswith(".ipynb"):
        return f"{BASE}lite/notebooks/index.html?path={ruta}{ancla}"
    if ruta.endswith((".md", ".html")):
        return f"{BASE}{ruta.rsplit('.', 1)[0]}.html{ancla}"
    return destino


def adaptar_para_lite(origen: Path, destino: Path, rel: str) -> int:
    """Copia el cuaderno con los enlaces arreglados para JupyterLite; devuelve cuántos cambió."""
    nb = json.loads(origen.read_text(encoding="utf-8"))
    cambios = 0
    for celda in nb.get("cells", []):
        if celda.get("cell_type") != "markdown":
            continue
        fuente = celda["source"]
        texto = "".join(fuente) if isinstance(fuente, list) else fuente
        nuevo = BOTON_LITE.sub("", texto)
        nuevo = ENLACE_MD.sub(lambda m: m[1] + destino_lite(m[2], rel) + m[3], nuevo)
        nuevo = ENLACE_HTML.sub(lambda m: m[1] + destino_lite(m[2], rel) + m[3], nuevo)
        if nuevo != texto:
            cambios += 1
            celda["source"] = nuevo.splitlines(keepends=True)
    destino.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return cambios


def main() -> int:
    if not (LIBRO / "_build" / "html" / "index.html").exists():
        print("Primero compila el libro: jupyter-book build book", file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory(prefix="lite-") as tmp:
        contenido = Path(tmp) / "contenido"
        n = 0
        for nb in sorted(LIBRO.rglob("*.ipynb")):
            rel = nb.relative_to(LIBRO)
            if rel.parts[0].startswith(("_", ".")) or ".ipynb_checkpoints" in rel.parts:
                continue
            destino = contenido / rel
            destino.parent.mkdir(parents=True, exist_ok=True)
            adaptar_para_lite(nb, destino, rel.as_posix())
            n += 1
        print(f"{n} cuadernos para JupyterLite")
        ruedas = Path(tmp) / "ruedas"
        r = subprocess.run([sys.executable, "-m", "pip", "download", "-q", "--no-deps",
                            "--only-binary=:all:", "-d", str(ruedas),
                            *[f"{p}=={version(p)}" for p in RUEDAS]])
        if r.returncode:
            return r.returncode
        if SALIDA.exists():
            shutil.rmtree(SALIDA)
        orden = ["jupyter", "lite", "build", "--lite-dir", str(RAIZ / "lite"),
                 "--contents", str(contenido), "--output-dir", str(SALIDA),
                 *[f"--piplite-wheels={w}" for w in sorted(ruedas.glob("*.whl"))]]
        r = subprocess.run(orden, cwd=tmp)
    if r.returncode:
        return r.returncode
    print(f"Sitio JupyterLite en {SALIDA.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
