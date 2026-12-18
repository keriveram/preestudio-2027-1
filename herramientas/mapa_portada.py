# Genera el SVG del mapa de materias de la portada (book/intro.md), con coordenadas a mano por niveles.
# Uso: python3 herramientas/mapa_portada.py y pegar la salida en lugar del <svg> que hay en intro.md.
W, H = 380, 448
BW, BH = 100, 42
A, B, C = 75, 180, 320          # centros de columna
Y = [10, 95, 185, 275, 390]     # parte de arriba de cada nivel

nodos = {
 "CD": (A, 0, ["Cálculo", "Diferencial ✔"], "ya"),
 "CI": (A, 1, ["Cálculo", "Integral"], ""),
 "CV": (A, 2, ["Cálculo", "Vectorial"], ""),
 "MN": (B, 2, ["Mecánica", "Newtoniana ✔"], "ya"),
 "PE": (C, 2, ["Probabilidad y", "Estadística"], ""),
 "EM": (A, 3, ["Electricidad y", "Magnetismo"], ""),
 "LAB": (C, 3, ["Laboratorios"], "lab"),
 "OO": (B, 4, ["Oscilaciones", "y Ondas"], ""),
 "AL": (C + 10, 4, ["Álgebra", "Lineal ✔"], "ya"),
}
def caja(k):
    x, n, _, _ = nodos[k]
    w = 86 if k == "AL" else BW
    return x - w/2, Y[n], w, BH

out = []
o = out.append
o(f'<svg class="mapa-materias" viewBox="0 0 {W} {H}" role="img" aria-labelledby="mapa-titulo">')
o('<title id="mapa-titulo">Mapa de conexiones entre las materias</title>')
o('<defs><marker id="flecha" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>')

def linea(pts, fuerte=False):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    cls = "arista fuerte" if fuerte else "arista"
    o(f'<path class="{cls}" d="{d}" marker-end="url(#flecha)"/>')

def etiqueta(x, y, lineas, ancla="start"):
    t = f'<text class="etiqueta" x="{x}" y="{y}" text-anchor="{ancla}">'
    for i, l in enumerate(lineas):
        t += f'<tspan x="{x}" dy="{0 if i == 0 else 13}">{l}</tspan>'
    o(t + '</text>')

bot = lambda n: Y[n] + BH
mid = lambda n: Y[n] + BH/2
# Diferencial -> Integral
linea([(A, bot(0)), (A, Y[1])])
# Integral -> Vectorial
linea([(A, bot(1)), (A, Y[2])]); etiqueta(A + 7, 165, ["integrales múltiples"])
# Integral -> Probabilidad
linea([(A + BW/2, mid(1)), (C, mid(1)), (C, Y[2])]); etiqueta((A + BW/2 + C)/2 - 10, mid(1) - 7, ["densidades, impropias"], "middle")
# Vectorial -> E&M (fuerte)
linea([(A, bot(2)), (A, Y[3])], True); etiqueta(A + 7, 244, ["div, rot,", "Gauss, Stokes"])
# Mecánica -> Oscilaciones, con rama a E&M
linea([(B, bot(2)), (B, Y[4])])
linea([(B, mid(3)), (A + BW/2, mid(3))])
# E&M -> Oscilaciones (fuerte)
linea([(A, bot(3)), (A, 355), (B - 30, 355), (B - 30, Y[4])], True); etiqueta(A + 7, 333, ["LC, RLC,", "ondas EM"])
# Integral -> Oscilaciones (por el borde izquierdo)
linea([(A - BW/2, mid(1)), (12, mid(1)), (12, mid(4)), (B - BW/2, mid(4))]); etiqueta(18, mid(4) - 7, ["Fourier, Taylor"])
# Probabilidad -> Laboratorios
linea([(C, bot(2)), (C, Y[3])]); etiqueta(C - 7, 246, ["ajustes,", "errores"], "end")
# Álgebra Lineal -> Oscilaciones
ax, ay, aw, ah = caja("AL")
linea([(ax, mid(4)), (B + BW/2, mid(4))]); etiqueta((ax + B + BW/2)/2, mid(4) - 19, ["modos", "normales"], "middle")

for k, (x, n, txt, cls) in nodos.items():
    bx, by, w, h = caja(k)
    o(f'<g class="nodo {cls}"><rect x="{bx}" y="{by}" width="{w}" height="{h}" rx="7"/>')
    if len(txt) == 1:
        o(f'<text x="{x}" y="{by + h/2 + 4.5}" text-anchor="middle">{txt[0]}</text></g>')
    else:
        o(f'<text x="{x}" y="{by + 17}" text-anchor="middle"><tspan x="{x}">{txt[0]}</tspan><tspan x="{x}" dy="15">{txt[1]}</tspan></text></g>')
o('</svg>')
print("\n".join(out))
