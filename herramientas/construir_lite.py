#!/usr/bin/env python3
"""Construye el sitio JupyterLite (Python en el navegador con Pyodide) dentro del libro.

Uso (después de `jupyter-book build book`):
    python herramientas/construir_lite.py            # salida en book/_build/html/lite

Copia todos los .ipynb de book/ (conservando carpetas, sin _build) y corre `jupyter lite build`.
Así el cuaderno book/<ruta>.ipynb queda en lite/notebooks/index.html?path=<ruta>.ipynb, que es
adonde apunta el botón «▶ Abrir interactivo aquí» que pone construir.py.
La configuración de JupyterLite está en lite/jupyter_lite_config.json.

ipywidgets no viene con Pyodide: se descargan sus ruedas (ipywidgets, comm, jupyterlab_widgets,
mismas versiones que el entorno de compilación) y se publican en el índice de piplite del sitio,
para que la celda de configuración las instale sin depender de PyPI.
"""
from __future__ import annotations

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
            shutil.copy2(nb, destino)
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
