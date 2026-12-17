# K2 · Kit justo a tiempo: divergencia

**Tiempo estimado:** 45 min · **Prerrequisitos:** el flujo del [kit K1](kit1-flujo.ipynb) y las derivadas
parciales ([U01 de Vectorial](../vectorial/u01-derivadas-parciales.ipynb)).
**Al terminar podrás:** calcular la divergencia de un campo, interpretarla como "flujo que sale por unidad
de volumen", usar el teorema de la divergencia en su forma intuitiva y leer la ecuación
$\nabla\cdot\mathbf E=\rho/\varepsilon_0$.

Esta página es un **resumen para usar ya** en la [U02](u02-gauss.ipynb). La versión completa está en la
[U08](../vectorial/u08-divergencia-rotacional.ipynb) (divergencia y rotacional) y la
[U10](../vectorial/u10-stokes-gauss.ipynb) (teorema de la divergencia) de Cálculo Vectorial.

## La idea · 🟢 NÚCLEO

El flujo del K1 es una cantidad **global**: se mide en una superficie grande. La ley de Gauss dice que es
la carga encerrada sobre $\varepsilon_0$. ¿Y si encogemos la superficie hasta una cajita alrededor de un punto?
El flujo que sale de la cajita, **dividido por su volumen**, tiende a un número que solo depende del
punto: la **divergencia** del campo ahí.

$$
\nabla\cdot\mathbf E\,(P)=\lim_{\text{cajita}\to P}\frac{\text{flujo que sale de la cajita}}{\text{volumen de la cajita}} .
$$

- $\nabla\cdot\mathbf E>0$: el punto es una **fuente** (salen más líneas de las que entran);
- $\nabla\cdot\mathbf E<0$: es un **sumidero**;
- $\nabla\cdot\mathbf E=0$: lo que entra, sale.

Si el flujo por una superficie grande es la carga adentro, el flujo por unidad de volumen debe ser la
**carga por unidad de volumen**: $\nabla\cdot\mathbf E=\rho/\varepsilon_0$. Esa es la ley de Gauss "punto por punto".

## 1. Cómo se calcula · 🟢 NÚCLEO

Cajita de lados $dx,dy,dz$ con una esquina en $(x,y,z)$. Por la cara de la derecha sale
$E_x(x+dx,y,z)\,dy\,dz$; por la de la izquierda entra $E_x(x,y,z)\,dy\,dz$. La diferencia es
$\frac{\partial E_x}{\partial x}\,dx\,dy\,dz$. Sumando los tres pares de caras y dividiendo por $dV=dx\,dy\,dz$:

$$
\boxed{\ \nabla\cdot\mathbf E=\frac{\partial E_x}{\partial x}+\frac{\partial E_y}{\partial y}+\frac{\partial E_z}{\partial z}\ }
$$

Es un **escalar** (un número en cada punto). Lo que cuenta no es que el campo sea grande, sino que
**cambie** en su propia dirección: un campo uniforme, por intenso que sea, tiene divergencia cero.

**Para campos radiales** $\mathbf E=E_r(r)\,\hat{\mathbf r}$ (simetría esférica, lo más común en la U02), hay una
fórmula directa:

$$
\nabla\cdot\mathbf E=\frac{1}{r^2}\frac{d}{dr}\left(r^2E_r\right).
$$

### Ejemplo 1 (tres campos que vas a ver en la U02)

- **Dentro de una esfera con carga uniforme**, $\mathbf E=\frac{\rho}{3\varepsilon_0}\,\mathbf r=\frac{\rho}{3\varepsilon_0}(x,y,z)$:
  $\nabla\cdot\mathbf E=\frac{\rho}{3\varepsilon_0}(1+1+1)=\frac{\rho}{\varepsilon_0}$ ✓. Con la fórmula radial:
  $\frac1{r^2}\frac{d}{dr}\left(\frac{\rho r^3}{3\varepsilon_0}\right)=\frac{\rho}{\varepsilon_0}$.
- **Carga puntual**, $E_r=\frac{kq}{r^2}$: $r^2E_r=kq$ es constante, así que $\nabla\cdot\mathbf E=0$ **fuera del origen**. No
  hay carga ahí, y lo que entra a una cajita, sale. Toda la "fuente" está concentrada en el origen.
- **Campo uniforme** $\mathbf E=E_0\hat{\mathbf z}$: $\nabla\cdot\mathbf E=0$.

## 2. El teorema de la divergencia, sin demostración · 🟢 NÚCLEO

Parte un sólido $V$ en muchas cajitas. Suma el flujo que sale de cada una. Por cada cara **interior**,
lo que sale de una cajita entra a su vecina: se cancela. Solo sobrevive lo que sale por las caras que
están en el **borde** del sólido. Y el flujo de cada cajita es (divergencia)·(volumen). Entonces:

$$
\boxed{\ \oint_{\partial V}\mathbf E\cdot d\mathbf a=\iiint_V\nabla\cdot\mathbf E\,dV\ }
$$

"El flujo que sale por el borde es la suma de las fuentes de adentro." Aplicado a la ley de Gauss,
$\oint\mathbf E\cdot d\mathbf a=\frac{1}{\varepsilon_0}\iiint\rho\,dV$, para **todo** volumen $V$:

$$
\iiint_V\left(\nabla\cdot\mathbf E-\frac{\rho}{\varepsilon_0}\right)dV=0\ \ \text{para todo }V\quad\Longrightarrow\quad\nabla\cdot\mathbf E=\frac{\rho}{\varepsilon_0}.
$$

Las dos formas de la ley de Gauss dicen lo mismo: la **integral** es útil para calcular campos con
simetría (U02); la **diferencial**, para relacionar el campo con la carga en cada punto.

> 🔗 **Conexión con Cálculo Vectorial.** La definición, la interpretación (fuentes y sumideros), la fórmula
> en esféricas y la identidad $\nabla\cdot(\nabla\times\mathbf F)=0$ están en la
> [U08 de Vectorial](../vectorial/u08-divergencia-rotacional.ipynb); el teorema de la divergencia, con sus
> hipótesis y el caso del campo de Coulomb (singular en el origen), en la
> [U10](../vectorial/u10-stokes-gauss.ipynb). Allí también se pasan las cuatro leyes de Maxwell a forma
> diferencial, como harás en la [U12 de E&M](u12-maxwell.ipynb).

## Simulación: la cajita que se encoge

Un campo en el plano y un cuadradito de lado $h$ centrado en $(x_0,y_0)$. A la izquierda, el campo sobre
el mapa de su divergencia (rojo: fuente; azul: sumidero). A la derecha, el flujo que sale del cuadrado
dividido por su área, para muchos tamaños $h$: cuando $h\to0$ tiende a la divergencia en el centro (línea
verde). El punto negro es el tamaño escogido.

El último campo es el de un **cilindro infinito con carga uniforme** (radio 1, cortado
perpendicularmente al eje, con $\rho/\varepsilon_0=1$): adentro $\mathbf E=\frac{\rho}{2\varepsilon_0}\mathbf s$, afuera
$\mathbf E=\frac{\rho a^2}{2\varepsilon_0}\frac{\mathbf s}{s^2}$, como verás en la U02.

```{code-cell}
:tags: [hide-input]
from matplotlib.colors import Normalize, TwoSlopeNorm

def _cilindro(x, y):
    r2 = x**2 + y**2
    f = np.where(r2 < 1, 0.5, 0.5 / np.maximum(r2, 1e-12))
    return x * f, y * f

CAMPOS_DIV = {   # campo en el plano y su divergencia
    "nube (x, y)·e^(−r²)": (lambda x, y: (x * np.exp(-x**2 - y**2), y * np.exp(-x**2 - y**2)),
                            lambda x, y: (2 - 2 * (x**2 + y**2)) * np.exp(-x**2 - y**2)),
    "fuente uniforme (x, y)": (lambda x, y: (x, y), lambda x, y: 2 + 0 * x),
    "(x², 0)": (lambda x, y: (x**2, 0 * x), lambda x, y: 2 * x),
    "giro (−y, x)": (lambda x, y: (-y, x), lambda x, y: 0 * x),
    "cilindro cargado (radio 1)": (_cilindro, lambda x, y: np.where(x**2 + y**2 < 1, 1.0, 0.0)),
}

def flujo_cuadrado(F, x0, y0, h, n=400):
    t = -h / 2 + (np.arange(n) + 0.5) * h / n      # regla del punto medio en cada lado
    ds = h / n
    derecha = F(x0 + h / 2 + 0 * t, y0 + t)[0].sum() * ds
    izquierda = -F(x0 - h / 2 + 0 * t, y0 + t)[0].sum() * ds
    arriba = F(x0 + t, y0 + h / 2 + 0 * t)[1].sum() * ds
    abajo = -F(x0 + t, y0 - h / 2 + 0 * t)[1].sum() * ds
    return derecha + izquierda + arriba + abajo

def dibujar_cajita(campo="nube (x, y)·e^(−r²)", x0=0.0, y0=0.0, h=1.0):
    F, div = CAMPOS_DIV[campo]
    g = np.linspace(-2.5, 2.5, 251)
    X, Y = np.meshgrid(g, g)
    U, V = F(X, Y)
    D = div(X, Y)
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    if D.min() < -1e-9 and D.max() > 1e-9:   # escala de dos pendientes: se ven fuentes y sumideros débiles
        norma = TwoSlopeNorm(vmin=D.min(), vcenter=0, vmax=D.max())
    else:
        lim = max(np.max(np.abs(D)), 0.5)
        norma = Normalize(-lim, lim)
    im = ax.imshow(D, extent=[-2.5, 2.5, -2.5, 2.5], origin="lower", cmap="RdBu_r", norm=norma, alpha=0.6)
    ax.streamplot(g, g, U, V, color="k", density=1.2, linewidth=0.7, arrowsize=0.8)
    ax.add_patch(plt.Rectangle((x0 - h / 2, y0 - h / 2), h, h, fill=False, ec="C2", lw=2.5))
    barra = plt.colorbar(im, ax=ax, fraction=0.046, label="∇·E")
    if isinstance(norma, TwoSlopeNorm):
        barra.set_ticks([D.min(), D.min() / 2, 0, D.max() / 2, D.max()])
        barra.set_ticklabels([f"{v:.2f}" for v in (D.min(), D.min() / 2, 0, D.max() / 2, D.max())])
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-2.5, 2.5); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_title(f"{campo}", fontsize=10)

    hs = np.logspace(np.log10(0.02), np.log10(2), 60)
    cocientes = [flujo_cuadrado(F, x0, y0, hh) / hh**2 for hh in hs]
    actual = flujo_cuadrado(F, x0, y0, h) / h**2
    d0 = float(div(np.array(x0), np.array(y0)))
    ax2.semilogx(hs, cocientes, "k", lw=2, label="flujo saliente / área")
    ax2.axhline(d0, color="C2", lw=2, ls="--", label=f"∇·E en el centro = {d0:.3f}")
    ax2.plot(h, actual, "ko", ms=8)
    ax2.annotate(f"h = {h:.2f}: {actual:.3f}", (h, actual), textcoords="offset points", xytext=(8, 8), fontsize=9)
    ax2.set_xlabel("lado h del cuadrado"); ax2.set_ylabel("flujo saliente / área")
    ax2.set_title(f"cuadrado centrado en ({x0:.2f}, {y0:.2f})", fontsize=10)
    ax2.grid(True, which="both", alpha=0.3); ax2.legend(fontsize=9)
    ymin, ymax = min(min(cocientes), d0), max(max(cocientes), d0)
    margen = max(0.15 * (ymax - ymin), 0.1)
    ax2.set_ylim(ymin - margen, ymax + margen)
    plt.tight_layout(); plt.show()

dibujar_cajita()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_cajita, campo=Dropdown(options=list(CAMPOS_DIV)),
         x0=FloatSlider(min=-1.5, max=1.5, step=0.25, value=0, description="x₀"),
         y0=FloatSlider(min=-1.5, max=1.5, step=0.25, value=0, description="y₀"),
         h=FloatSlider(min=0.1, max=2, step=0.1, value=1, description="h"));
```

**Para explorar:**

1. "Nube": el centro es una fuente ($\nabla\cdot\mathbf E=2$) y el anillo $r>1$ es un sumidero, aunque el campo
   apunte hacia afuera en todas partes: más lejos es **más débil**, así que entra más de lo que sale.
2. Fuente uniforme y $(x^2,0)$: el cociente no depende de $h$ (la divergencia es constante o lineal).
3. Giro: el campo es intenso, pero el cociente es siempre cero: solo da vueltas.
4. Cilindro cargado: adentro el cociente es 1 ($=\rho/\varepsilon_0$); afuera, 0. Pon el centro en el borde
   ($x_0=1$, $y_0=0$): el cociente tiende a $0.5$, porque la mitad del cuadradito queda dentro de la carga.

## Ejercicios

**1 ★.** Calcula la divergencia de $\mathbf E=(3x,\ -y,\ 2z)$ y de $\mathbf F=(yz,\ xz,\ xy)$.

<details>
<summary>Solución completa</summary>

$\nabla\cdot\mathbf E=3-1+2=4$. $\nabla\cdot\mathbf F=0+0+0=0$.

</details>

**2 ★★.** Comprueba en cartesianas que $\nabla\cdot\left(\frac{\mathbf r}{r^3}\right)=0$ para $r\neq0$.

<details>
<summary>Pista 1</summary>

$\frac{\partial}{\partial x}\left(\frac{x}{r^3}\right)=\frac{1}{r^3}-\frac{3x^2}{r^5}$, usando $\frac{\partial r}{\partial x}=\frac xr$.

</details>

<details>
<summary>Solución completa</summary>

Sumando las tres derivadas: $\frac{3}{r^3}-\frac{3(x^2+y^2+z^2)}{r^5}=\frac{3}{r^3}-\frac{3}{r^3}=0$.

</details>

**3 ★★.** En una región, el campo eléctrico es $\mathbf E=E_0\frac{x^2}{a^2}\,\hat{\mathbf x}$. ¿Cuál es la densidad de carga?
¿Dónde es positiva?

<details>
<summary>Solución completa</summary>

$\rho=\varepsilon_0\nabla\cdot\mathbf E=\frac{2\varepsilon_0E_0x}{a^2}$: positiva para $x>0$, negativa para $x<0$ (si $E_0>0$).

</details>

**4 ★★ ⏭️** *(salta si el Ejemplo 1 te quedó claro).* Usa la fórmula radial para hallar la densidad de
carga que produce el campo $E_r=Ar^2$ (con $A$ constante) dentro de una esfera.

<details>
<summary>Solución completa</summary>

$\nabla\cdot\mathbf E=\frac1{r^2}\frac{d}{dr}(Ar^4)=4Ar$, así que $\rho=4\varepsilon_0Ar$: la densidad crece linealmente desde el centro.
(Es el problema inverso del de la U02, donde se da $\rho$ y se pide $\mathbf E$.)

</details>

## Errores comunes

- **Confundir divergencia con magnitud.** Un campo intenso puede tener divergencia cero (uniforme, giro), y
  uno que apunta hacia afuera puede tener divergencia negativa (la "nube" lejos del centro).
- **Decir que el campo de una carga puntual "no tiene divergencia, luego no tiene fuentes".** La
  divergencia es cero en todas partes **menos** en el origen, donde está toda la fuente.

## Quiz

```{quiz} K2 · Divergencia
? La divergencia de $\mathbf E=(2x,\ 3y,\ -z)$ es:
= 4
> $2+3-1$.

? En una región sin carga, la divergencia del campo electrostático es:
- [x] cero
- [ ] cero solo si el campo es uniforme :: $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ vale para cualquier campo.
- [ ] positiva si el campo apunta hacia afuera :: Apuntar hacia afuera no basta: tiene que crecer en su dirección.
> $\nabla\cdot\mathbf E=\rho/\varepsilon_0=0$.

? El teorema de la divergencia relaciona:
- [x] el flujo por una superficie cerrada con la integral de la divergencia en el volumen que encierra
- [ ] el flujo por una superficie abierta con su borde :: Eso se parece más al teorema de Stokes (K4).
- [ ] la divergencia con el gradiente
> Las caras interiores de las cajitas se cancelan.
```

## Tarjetas de repaso

<details>
<summary>🃏 Definición</summary>

$\nabla\cdot\mathbf E=\partial_xE_x+\partial_yE_y+\partial_zE_z$ = flujo saliente por unidad de volumen. Radial:
$\frac1{r^2}\frac{d}{dr}(r^2E_r)$.

</details>

<details>
<summary>🃏 Teorema de la divergencia</summary>

$\oint_{\partial V}\mathbf E\cdot d\mathbf a=\iiint_V\nabla\cdot\mathbf E\,dV$: las caras interiores se cancelan.

</details>

<details>
<summary>🃏 Gauss diferencial</summary>

$\nabla\cdot\mathbf E=\rho/\varepsilon_0$. Carga puntual: divergencia cero fuera del origen. Esfera uniforme por dentro:
$\mathbf E=\frac{\rho}{3\varepsilon_0}\mathbf r$.

</details>

## Para leer más

- La versión completa: [U08](../vectorial/u08-divergencia-rotacional.ipynb) y [U10](../vectorial/u10-stokes-gauss.ipynb)
  de Cálculo Vectorial.
- **Marsden-Tromba**: en el capítulo de **funciones con valores vectoriales**, la sección de
  **divergencia y rotacional**, con la interpretación como expansión de un fluido.
- **Alonso-Finn**, vol. II (campos y ondas): la **ley de Gauss en forma diferencial**, en el capítulo
  de campos eléctricos estáticos.
