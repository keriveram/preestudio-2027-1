# K3 · Kit justo a tiempo: integral de línea y gradiente

**Tiempo estimado:** 45 min · **Prerrequisitos:** el campo eléctrico de la [U01](u01-coulomb-campo.ipynb) y el
trabajo de Mecánica ([mini-repaso](../modulo0/repasos/newton-energia.ipynb)).
**Al terminar podrás:** calcular el trabajo de un campo a lo largo de un camino, reconocer cuándo no depende
del camino, y pasar de un campo a su potencial y de vuelta con $\mathbf E=-\nabla V$.

Esta página es un **resumen para usar ya** en la [U03](u03-potencial.ipynb). La versión completa está en la
[U06](../vectorial/u06-campos-integrales-linea.ipynb) (integrales de línea y campos conservativos) y la
[U02](../vectorial/u02-gradiente-cadena.ipynb) (gradiente) de Cálculo Vectorial.

## La idea · 🟢 NÚCLEO

En Mecánica, el trabajo de una fuerza constante en un desplazamiento recto es $W=\mathbf F\cdot\Delta\mathbf r$. Si la
fuerza cambia de punto a punto y el camino es curvo, se parte el camino en pasitos $d\mathbf l$ y se suma
$\mathbf F\cdot d\mathbf l$: eso es una **integral de línea**.

La fuerza gravitacional tiene una propiedad especial: el trabajo para ir de $A$ a $B$ **no depende del camino**,
y por eso existe la energía potencial. La fuerza electrostática también la tiene. Eso permite definir el
**potencial eléctrico** $V$ (energía por unidad de carga) y hablar de "el voltaje entre dos puntos". Y como $V$
es un escalar, muchas veces es más fácil calcular $V$ y derivar ($\mathbf E=-\nabla V$) que sumar vectores.

## 1. La integral de línea · 🟢 NÚCLEO

Si el camino $C$ se describe con $\mathbf r(t)$, $a\le t\le b$, entonces $d\mathbf l=\mathbf r'(t)\,dt$ y

$$
\boxed{\ \int_C\mathbf E\cdot d\mathbf l=\int_a^b\mathbf E\big(\mathbf r(t)\big)\cdot\mathbf r'(t)\,dt\ }
$$

El trabajo que hace el campo sobre una carga $q$ es $W=q\int_C\mathbf E\cdot d\mathbf l$. Igual que con el flujo, en la
práctica casi siempre se aprovecha que en ciertos tramos $\mathbf E$ es **paralelo** al camino
($\mathbf E\cdot d\mathbf l=E\,dl$) o **perpendicular** ($\mathbf E\cdot d\mathbf l=0$).

### Ejemplo 1 (campo uniforme)

$\mathbf E=E_0\,\hat{\mathbf x}$ y cualquier camino de $A$ a $B$: $\int\mathbf E\cdot d\mathbf l=E_0\int dx=E_0(x_B-x_A)$. Solo importa el
desplazamiento en la dirección del campo.

### Ejemplo 2 (carga puntual, dos caminos)

Campo de una carga $q$ en el origen, $\mathbf E=\frac{kq}{r^2}\hat{\mathbf r}$. Del punto $A$ a distancia $r_A$ al punto $B$ a
distancia $r_B$:

- **Camino radial:** $d\mathbf l=dr\,\hat{\mathbf r}$ y $\int\mathbf E\cdot d\mathbf l=\int_{r_A}^{r_B}\frac{kq}{r^2}dr=kq\left(\frac{1}{r_A}-\frac{1}{r_B}\right)$.
- **Arco de circunferencia** (con $r$ constante): $\mathbf E\perp d\mathbf l$ y la integral es **cero**.

Cualquier camino se puede aproximar por escalones de tramos radiales y arcos; los arcos no aportan y los
tramos radiales suman lo mismo que el camino radial. Por eso el resultado **no depende del camino**.

## 2. Independencia del camino y potencial · 🟢 NÚCLEO

Un campo es **conservativo** si $\int_C\mathbf E\cdot d\mathbf l$ solo depende de los extremos de $C$. Tres maneras
equivalentes de decirlo:

1. la integral no depende del camino;
2. la integral por **todo camino cerrado** es cero: $\oint\mathbf E\cdot d\mathbf l=0$;
3. existe una función $V$ con $\mathbf E=-\nabla V$.

El campo electrostático (el de cargas en reposo) lo es, porque es una suma de campos de Coulomb. Entonces se
define la **diferencia de potencial**

$$
\boxed{\ V(B)-V(A)=-\int_A^B\mathbf E\cdot d\mathbf l\ }
$$

(el signo menos: el campo empuja a las cargas positivas hacia donde $V$ baja, como la gravedad empuja hacia
abajo). Para una carga puntual, con $V(\infty)=0$, el Ejemplo 2 da $V(r)=\frac{kq}{r}$.

**Cuidado:** no todos los campos eléctricos son conservativos. Un flujo magnético que cambia con el tiempo
produce un campo eléctrico que da vueltas (ley de Faraday, U09), con $\oint\mathbf E\cdot d\mathbf l\neq0$: esa circulación es
la fuerza electromotriz de un generador. Para ese campo no existe $V$. La simulación muestra la diferencia.
La prueba local es el rotacional: conservativo $\iff\nabla\times\mathbf E=\mathbf 0$ (en regiones sin agujeros; ver el
[kit K4](kit4-rotacional.ipynb)).

## 3. Del potencial al campo: el gradiente · 🟢 NÚCLEO

Si $V(B)-V(A)=-\int\mathbf E\cdot d\mathbf l$, para un paso pequeño $dV=-\mathbf E\cdot d\mathbf l$. Comparando con
$dV=\nabla V\cdot d\mathbf l$ (regla de la cadena):

$$
\boxed{\ \mathbf E=-\nabla V=-\left(\frac{\partial V}{\partial x},\ \frac{\partial V}{\partial y},\ \frac{\partial V}{\partial z}\right)\ }
$$

- El gradiente apunta hacia donde $V$ **crece** más rápido; $\mathbf E$ apunta hacia donde **baja** más rápido.
- $\mathbf E$ es **perpendicular a las superficies equipotenciales** ($V=$ constante): moverse por una
  equipotencial no cuesta trabajo.
- Donde las equipotenciales están juntas, el campo es intenso (como las curvas de nivel apretadas de un mapa
  son una pendiente fuerte).
- En una dimensión: $E_x=-\frac{dV}{dx}$. Unidades: V/m, que es lo mismo que N/C.

### Ejemplo 3

$V=\frac{kq}{r}$ con $r=\sqrt{x^2+y^2+z^2}$: $\frac{\partial V}{\partial x}=-\frac{kq\,x}{r^3}$, y lo mismo con $y,z$. Entonces
$\mathbf E=-\nabla V=\frac{kq}{r^3}(x,y,z)=\frac{kq}{r^2}\hat{\mathbf r}$ ✓.

> 🔗 **Conexión con Cálculo Vectorial.** Las integrales de línea, el teorema fundamental
> $\int_C\nabla f\cdot d\mathbf r=f(B)-f(A)$ y la prueba para saber si un campo es conservativo están en la
> [U06 de Vectorial](../vectorial/u06-campos-integrales-linea.ipynb), con el mismo campo tipo vórtice de la
> simulación de abajo; el gradiente, su dirección de máximo crecimiento y su perpendicularidad a las curvas de
> nivel, en la [U02](../vectorial/u02-gradiente-cadena.ipynb).

## Simulación: ¿depende del camino?

Tres caminos del punto $A=(-2,\ 0.5)$ al punto $B=(1,\ 0.5)$: la recta y dos curvas que se separan una altura $b$
(deslizador) hacia arriba y hacia abajo. A la izquierda, el campo y los caminos (con las equipotenciales, si
existen). A la derecha, la integral acumulada $\int\mathbf E\cdot d\mathbf l$ a lo largo de cada camino. Unidades con
$k=q=1$.

```{code-cell}
:tags: [hide-input]
def _coulomb(x, y, x0=0.0):
    r3 = np.maximum((x - x0)**2 + y**2, 1e-6) ** 1.5
    return (x - x0) / r3, y / r3

def _vortice(x, y):
    r2 = np.maximum(x**2 + y**2, 1e-6)
    return -y / r2, x / r2

CAMPOS_K3 = {   # campo y potencial (None si no existe)
    "carga puntual en el origen": (_coulomb, lambda x, y: 1 / np.maximum(np.hypot(x, y), 1e-3)),
    "dipolo (+1 en x = −0.4, −1 en x = 0.4)": (
        lambda x, y: tuple(a - b for a, b in zip(_coulomb(x, y, -0.4), _coulomb(x, y, 0.4))),
        lambda x, y: 1 / np.maximum(np.hypot(x + 0.4, y), 1e-3) - 1 / np.maximum(np.hypot(x - 0.4, y), 1e-3)),
    "campo inducido (vórtice, como el de un solenoide cuyo flujo cambia)": (_vortice, None),
}

def dibujar_caminos(campo="carga puntual en el origen", b=1.5):
    F, V = CAMPOS_K3[campo]
    s = np.linspace(0, 1, 4001)
    x = -2 + 3 * s
    caminos = {"recta": (x, 0.5 + 0 * s),
               f"arriba (b = {b:.1f})": (x, 0.5 + b * np.sin(np.pi * s)),
               f"abajo (b = {b:.1f})": (x, 0.5 - b * np.sin(np.pi * s))}
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    g = np.linspace(-3, 3, 241)
    X, Y = np.meshgrid(g, g)
    U, W = F(X, Y)
    ax.streamplot(g, g, U, W, color="0.6", density=1.2, linewidth=0.7, arrowsize=0.8)
    if V is not None:
        niveles = np.array([-2, -1, -0.5, -0.25, 0, 0.25, 0.5, 1, 2])
        cs = ax.contour(X, Y, V(X, Y), levels=niveles, colors="C4", linewidths=0.9, linestyles="solid")
        ax.clabel(cs, fontsize=7, fmt="%.2f")
    colores = ["k", "C3", "C0"]
    for (nombre, (cx, cy)), c in zip(caminos.items(), colores):
        ax.plot(cx, cy, color=c, lw=2.2, label=nombre)
        xm, ym = (cx[1:] + cx[:-1]) / 2, (cy[1:] + cy[:-1]) / 2
        Ex, Ey = F(xm, ym)
        acumulada = np.concatenate([[0], np.cumsum(Ex * np.diff(cx) + Ey * np.diff(cy))])
        ax2.plot(s, acumulada, color=c, lw=2.2, label=f"{nombre}: total {acumulada[-1]:+.3f}")
    ax.plot([-2, 1], [0.5, 0.5], "ko", ms=6)
    ax.text(-2.1, 0.75, "A", fontsize=12); ax.text(1.05, 0.75, "B", fontsize=12)
    ax.plot(0, 0, "o", color="C3" if "vórtice" not in campo else "k", ms=7, mec="k")
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="lower left", fontsize=8)
    ax.set_title(campo + ("\n(en violeta: equipotenciales)" if V is not None else "\n(no tiene potencial)"), fontsize=10)
    ax2.axhline(0, color="0.5", lw=0.8)
    ax2.set_xlabel("fracción recorrida del camino"); ax2.set_ylabel("∫ E · dl acumulada")
    titulo = "integral acumulada de A a B"
    if V is not None:
        titulo += f"\nV(A) − V(B) = {V(np.array(-2.0), np.array(0.5)) - V(np.array(1.0), np.array(0.5)):+.3f}"
    ax2.set_title(titulo, fontsize=10)
    ax2.legend(fontsize=9); ax2.grid(alpha=0.3)
    plt.tight_layout(); plt.show()

dibujar_caminos()
dibujar_caminos("campo inducido (vórtice, como el de un solenoide cuyo flujo cambia)", b=1.5)
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_caminos, campo=Dropdown(options=list(CAMPOS_K3)),
         b=FloatSlider(min=0.1, max=2.5, step=0.1, value=1.5, description="b"));
```

**Para explorar:**

1. Carga puntual y dipolo: las tres curvas terminan en el mismo valor, $V(A)-V(B)$, aunque a mitad de camino
   vayan muy distintas. Cambia $b$: el final no se mueve.
2. Vórtice: la recta y el camino de arriba coinciden, pero el de abajo, que pasa **por el otro lado del
   origen**, da $2\pi$ más. La diferencia es la circulación alrededor del origen: $\oint\mathbf E\cdot d\mathbf l=2\pi$.
3. Con el vórtice y $b<0.5$, los tres caminos pasan por encima del origen y dan lo mismo. Lo que importa
   no es la forma, sino **por qué lado del origen** pasan.

## Ejercicios

**1 ★.** En una región hay un campo uniforme $\mathbf E=200$ N/C $\hat{\mathbf x}$. (a) ¿Cuánto vale $V(0.5\text{ m})-V(0)$
sobre el eje $x$? (b) Un electrón parte del reposo en $x=0.5$ m. ¿Hacia dónde se mueve y con qué rapidez llega
a $x=0$?

<details>
<summary>Solución completa</summary>

(a) $-\int_0^{0.5}200\,dx=-100$ V. (b) El electrón (carga negativa) va hacia donde $V$ **sube**: hacia $x=0$. Gana
$eV=1.6\times10^{-17}$ J de energía cinética: $v=\sqrt{\frac{2\cdot1.6\times10^{-17}}{9.11\times10^{-31}}}=5.9\times10^6$ m/s.

</details>

**2 ★.** Si $V(x,y,z)=3x^2y-yz$ (en voltios, con $x,y,z$ en metros), halla $\mathbf E$ en $(1,\ 2,\ 0)$.

<details>
<summary>Solución completa</summary>

$\nabla V=(6xy,\ 3x^2-z,\ -y)=(12,\ 3,\ -2)$, así que $\mathbf E=(-12,\ -3,\ 2)$ V/m.

</details>

**3 ★★.** Calcula $\int\mathbf E\cdot d\mathbf l$ del campo de una carga puntual en el origen desde $(2,0,0)$ hasta
$(0,1,0)$ por el camino que quieras, y explica por qué puedes escoger.

<details>
<summary>Pista 1</summary>

Primero un arco de radio 2 (no aporta) hasta $(0,2,0)$; luego un tramo radial hasta $(0,1,0)$.

</details>

<details>
<summary>Solución completa</summary>

$kq\left(\frac{1}{r_A}-\frac{1}{r_B}\right)=kq\left(\frac12-1\right)=-\frac{kq}{2}$. Se puede escoger porque el campo electrostático es
conservativo: el resultado es $V(A)-V(B)$ y no depende del camino.

</details>

**4 ★★ ⏭️** *(salta si la simulación ya te lo mostró).* Para el campo del vórtice
$\mathbf E=\frac{(-y,\ x)}{x^2+y^2}$, calcula $\oint\mathbf E\cdot d\mathbf l$ sobre la circunferencia de radio $R$ centrada en el origen,
en sentido antihorario. ¿Existe un potencial $V$ con $\mathbf E=-\nabla V$ en el plano sin el origen?

<details>
<summary>Solución completa</summary>

En la circunferencia, $\mathbf E$ es tangente y vale $1/R$: $\oint=\frac1R\cdot2\pi R=2\pi$, para cualquier $R$. Como la
circulación por un camino cerrado no es cero, no puede existir $V$ (si existiera, la integral cerrada sería
$V(A)-V(A)=0$).

</details>

## Errores comunes

- **El signo de $V$.** $V(B)-V(A)=-\int_A^B\mathbf E\cdot d\mathbf l$: el campo apunta hacia donde el potencial **baja**.
  Las cargas positivas "caen" hacia potenciales bajos; las negativas, hacia potenciales altos.
- **Creer que todo campo eléctrico tiene potencial.** Solo el electrostático. Con flujos magnéticos
  variables (U09) $\oint\mathbf E\cdot d\mathbf l\neq0$ y el "voltaje entre dos puntos" depende del camino.

## Quiz

```{quiz} K3 · Integral de línea y gradiente
? El campo de una carga puntual hace un trabajo $W$ sobre una carga de prueba que va de $A$ a $B$ por una recta. Si va por un camino curvo con los mismos extremos, el trabajo es:
- [x] el mismo $W$
- [ ] mayor, porque el camino es más largo :: El campo es conservativo: solo importan los extremos.
- [ ] cero
> El campo electrostático es conservativo.

? Si $V=5x-2y$ (V, con $x,y$ en m), la componente $E_x$ del campo, en V/m, es:
= -5
> $E_x=-\partial V/\partial x=-5$.

? Las líneas de campo eléctrico y las superficies equipotenciales son:
- [x] perpendiculares
- [ ] paralelas :: Moverse por una equipotencial no cuesta trabajo, así que $\mathbf E\cdot d\mathbf l=0$ sobre ella.
- [ ] no tienen relación
> $\mathbf E=-\nabla V$ es perpendicular a las superficies de nivel de $V$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Integral de línea</summary>

$\int_C\mathbf E\cdot d\mathbf l=\int_a^b\mathbf E(\mathbf r(t))\cdot\mathbf r'(t)\,dt$. Trabajo: $W=q\int\mathbf E\cdot d\mathbf l$. Tramos paralelos: $E\,dl$;
perpendiculares: $0$.

</details>

<details>
<summary>🃏 Conservativo y potencial</summary>

No depende del camino $\iff\oint\mathbf E\cdot d\mathbf l=0\iff\mathbf E=-\nabla V$. $V(B)-V(A)=-\int_A^B\mathbf E\cdot d\mathbf l$; carga puntual:
$V=kq/r$.

</details>

<details>
<summary>🃏 Gradiente</summary>

$\mathbf E=-\nabla V$: apunta hacia donde $V$ baja más rápido, perpendicular a las equipotenciales. 1D: $E_x=-dV/dx$.

</details>

## Para leer más

- La versión completa: [U06](../vectorial/u06-campos-integrales-linea.ipynb) y
  [U02](../vectorial/u02-gradiente-cadena.ipynb) de Cálculo Vectorial.
- **Kleppner-Kolenkow**: en el capítulo de **energía**, el trabajo como integral de línea, las fuerzas
  conservativas y la fuerza como menos el gradiente de la energía potencial (con la gravedad como ejemplo).
- **Alonso-Finn**, vol. II (campos y ondas): en el capítulo de **interacción eléctrica**, el **potencial
  eléctrico** y la relación entre campo y potencial.
