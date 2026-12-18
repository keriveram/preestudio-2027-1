# U10 · Teoremas de Stokes y de Gauss

**Tiempo estimado:** 3.5 h · **Prerrequisitos:** el teorema de Green de la [U07](u07-green.ipynb),
divergencia y rotacional de la [U08](u08-divergencia-rotacional.ipynb) y el flujo de la
[U09](u09-integrales-superficie.ipynb).
**Al terminar podrás:** enunciar y usar el teorema de Stokes y el de la divergencia, escoger cuál
convierte un cálculo difícil en uno fácil, manejar campos con singularidades (Coulomb) y pasar las
leyes de Maxwell de su forma integral a la diferencial, incluida la ecuación de continuidad.

## La idea · Esencial

El teorema de Green dijo dos cosas sobre una región plana:

- la **circulación** alrededor del borde es la suma de los "giros microscópicos" (el rotacional) de
  adentro;
- el **flujo** que sale por el borde es la suma de las "fuentes microscópicas" (la divergencia) de
  adentro.

La razón es la misma en los dos casos: se parte la región en celdas diminutas; en cada celda la
afirmación es casi la definición de rotacional o de divergencia; y al sumar, lo que pasa por las
paredes **interiores** se cancela, porque cada pared la comparten dos celdas vecinas que la cruzan en
sentidos opuestos. Solo sobrevive el borde exterior.

En el espacio, esas dos frases se convierten en dos teoremas:

| | relaciona | con |
|---|---|---|
| **Stokes** | la circulación de $\mathbf F$ por una curva cerrada $C$ | el flujo de $\nabla\times\mathbf F$ por una superficie $S$ cuyo borde es $C$ |
| **Gauss (divergencia)** | el flujo de $\mathbf F$ hacia afuera de una superficie cerrada | la integral de $\nabla\cdot\mathbf F$ en el sólido que encierra |

Son los que traducen las leyes del electromagnetismo, que se miden en forma **integral** (cuánto
flujo, cuánta circulación), a ecuaciones **locales**, punto por punto.

## 1. El teorema de Stokes · Esencial

Sea $S$ una superficie orientada, suave a trozos, cuyo borde es una curva cerrada $C$ recorrida en
el **sentido compatible** con la orientación de $S$, y sea $\mathbf F$ un campo con derivadas
continuas en una región que contiene a $S$. Entonces

$$
\boxed{\ \oint_C\mathbf F\cdot d\mathbf r=\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S\ }
$$

**Sentido compatible (regla de la mano derecha):** con los dedos de la mano derecha siguiendo el
recorrido de $C$, el pulgar apunta en la dirección de $\mathbf n$. Equivalente: si caminas por $C$ con la
cabeza hacia $\mathbf n$, la superficie te queda a la **izquierda**. Si $S$ está en el plano $xy$ con
$\mathbf n=\mathbf k$, es exactamente el teorema de Green (forma tangencial).

**Lo que dice el rotacional.** Aplicado a un disquito $D_\varepsilon$ de radio $\varepsilon$ centrado en
$P$ y perpendicular a un vector unitario $\mathbf n$:

$$
(\nabla\times\mathbf F)(P)\cdot\mathbf n=\lim_{\varepsilon\to0}\frac{1}{\pi\varepsilon^2}\oint_{\partial D_\varepsilon}\mathbf F\cdot d\mathbf r .
$$

La componente del rotacional en la dirección $\mathbf n$ es la **circulación por unidad de área** de una
espira chiquita perpendicular a $\mathbf n$. Para la ruedita con aspas de la U08: gira más rápido cuando
su eje apunta en la dirección de $\nabla\times\mathbf F$.

### Ejemplo 1 (comprobación)

$\mathbf F=(z,\ x,\ y)$ sobre el hemisferio superior $x^2+y^2+z^2=1$, $z\ge0$, con normal hacia afuera.
El borde es la circunferencia unitaria del plano $xy$ recorrida en sentido antihorario visto desde
arriba (regla de la mano derecha con $\mathbf n$ hacia arriba en el polo).

- **Línea:** $\mathbf r(t)=(\cos t,\sin t,0)$, $\mathbf F=(0,\cos t,\sin t)$, $d\mathbf r=(-\sin t,\cos t,0)\,dt$:
  $\oint\mathbf F\cdot d\mathbf r=\int_0^{2\pi}\cos^2t\,dt=\pi$.
- **Superficie:** $\nabla\times\mathbf F=(1,1,1)$ y en la esfera $\mathbf n=(x,y,z)$:
  $\iint_S(x+y+z)\,dS=\iint_S z\,dS=\pi$ (los términos en $x$ y $y$ se cancelan por simetría; el
  $\iint z\,dS=\pi$ es el Ejemplo 6 de la U09). ✓

### Ejemplo 2 (una integral de línea difícil, hecha fácil)

Calcula $\oint_C\mathbf F\cdot d\mathbf r$ con $\mathbf F=(y^2,\ x,\ z)$, donde $C$ es la elipse en que el plano
$z=1+x$ corta al cilindro $x^2+y^2=4$, recorrida en sentido antihorario visto desde arriba.

En lugar de parametrizar la elipse, se usa la parte $S$ del plano que queda dentro del cilindro, con
normal hacia arriba (compatible con el recorrido). $\nabla\times\mathbf F=(0-0,\ 0-0,\ 1-2y)=(0,0,1-2y)$. Con
la fórmula de la gráfica $z=f(x,y)=1+x$ de la U09, solo la componente $z$ del rotacional cuenta:

$$
\oint_C\mathbf F\cdot d\mathbf r=\iint_{x^2+y^2\le4}(1-2y)\,dA=4\pi-0=4\pi ,
$$

porque $y$ es impar sobre el disco. (Hacer la integral de línea directamente también da $4\pi$; la
celda de abajo lo comprueba.)

### Ejemplo 3 (no importa qué superficie)

Si $S_1$ y $S_2$ tienen el **mismo borde** $C$ (con orientaciones compatibles), Stokes dice que

$$
\iint_{S_1}(\nabla\times\mathbf F)\cdot d\mathbf S=\oint_C\mathbf F\cdot d\mathbf r=\iint_{S_2}(\nabla\times\mathbf F)\cdot d\mathbf S .
$$

El flujo de un rotacional solo depende del borde. En la simulación de la U09, el campo uniforme
$(0,0,1)$ daba $\pi$ por el disco, el hemisferio y el paraboloide: ahora se entiende, porque
$(0,0,1)=\nabla\times\tfrac12(-y,\ x,\ 0)$, y la circulación de $\tfrac12(-y,x,0)$ por una circunferencia de
radio 1 es el área encerrada, $\pi$.

```{code-cell}
# Comprobación numérica del Ejemplo 2: la integral de línea y la de superficie
from scipy.integrate import quad, dblquad

def integrando_linea(t):
    x, y, z = 2*np.cos(t), 2*np.sin(t), 1 + 2*np.cos(t)          # la elipse
    dx, dy, dz = -2*np.sin(t), 2*np.cos(t), -2*np.sin(t)          # r'(t)
    return y**2*dx + x*dy + z*dz                                  # F·r'(t)

linea = quad(integrando_linea, 0, 2*np.pi)[0]
superficie = dblquad(lambda r, t: (1 - 2*r*np.sin(t))*r, 0, 2*np.pi, 0, 2)[0]   # (∇×F)·k en polares
print(f"línea = {linea:.6f}   superficie = {superficie:.6f}   4π = {4*np.pi:.6f}")
```

## 2. El teorema de la divergencia (Gauss) · Esencial

Sea $E$ un sólido cuyo borde $\partial E$ es una superficie cerrada, suave a trozos, orientada **hacia
afuera**, y sea $\mathbf F$ un campo con derivadas continuas en una región que contiene a $E$. Entonces

$$
\boxed{\ \iint_{\partial E}\mathbf F\cdot d\mathbf S=\iiint_E\nabla\cdot\mathbf F\,dV\ }
$$

Lo que sale por el borde es lo que se produce adentro. Y al revés, encogiendo una bolita $B_\varepsilon$
alrededor de $P$:

$$
\nabla\cdot\mathbf F(P)=\lim_{\varepsilon\to0}\frac{1}{\operatorname{vol}(B_\varepsilon)}\iint_{\partial B_\varepsilon}\mathbf F\cdot d\mathbf S ,
$$

que es la definición de divergencia como "flujo por unidad de volumen" que la U08 sacó con una
cajita, ahora sin coordenadas.

### Ejemplo 4 (comprobación)

$\mathbf F=(x,y,z)$, $\nabla\cdot\mathbf F=3$. Esfera de radio $a$: el flujo calculado en la U09 fue $4\pi a^3$,
y $3\cdot\frac43\pi a^3=4\pi a^3$ ✓. Cilindro cerrado de radio $a$ y altura $h$: la U09 dio $3\pi a^2h$, y
$3\cdot\pi a^2h$ ✓.

### Ejemplo 5 (cerrar la superficie)

En la U09 calculamos, parametrizando, el flujo de $\mathbf F=(y,\ x,\ z)$ hacia arriba por el paraboloide
$z=1-x^2-y^2$, $z\ge0$: dio $\frac\pi2$. Con el teorema: el paraboloide **no es cerrado**, pero se cierra
con el disco $D$ del plano $xy$ (normal hacia abajo, $-\mathbf k$). El sólido $E$ que encierran tiene
$\nabla\cdot\mathbf F=0+0+1=1$, así que

$$
\iint_{\text{parab.}}\mathbf F\cdot d\mathbf S+\iint_D\mathbf F\cdot d\mathbf S=\iiint_E1\,dV=\int_0^{2\pi}\!\int_0^1(1-r^2)\,r\,dr\,d\theta=\frac\pi2 .
$$

En el disco $\mathbf F\cdot(-\mathbf k)=-z=0$. Por lo tanto, el flujo por el paraboloide es $\frac\pi2$, sin
parametrizarlo. **Truco general:** para una superficie abierta difícil, ciérrala con una tapa fácil,
usa el teorema y resta lo que pasa por la tapa.

### Ejemplo 6 (el campo de Coulomb y la singularidad)

$\mathbf F=\dfrac{\mathbf r}{r^3}$ tiene $\nabla\cdot\mathbf F=0$ fuera del origen (U08), pero su flujo por una esfera
centrada en el origen es $4\pi$ (U09). ¿Contradicción? No: $\mathbf F$ no está definido en el origen, así
que el teorema no se aplica a la bola. Lo que sí se puede hacer:

- **$S$ cerrada que no rodea el origen:** $\mathbf F$ es suave en todo el sólido y el flujo es $\iiint0\,dV=0$.
- **$S$ cerrada que rodea el origen:** se saca una bolita de radio $\varepsilon$ alrededor del origen. En el
  sólido que queda entre $S$ y la esferita, $\mathbf F$ es suave y su divergencia es cero, así que (con la
  esferita orientada hacia adentro de ese sólido, es decir, hacia el origen)
  $\iint_S\mathbf F\cdot d\mathbf S-4\pi=0$. El flujo por $S$ es $4\pi$, **cualquiera que sea su forma**.

Toda la "fuente" está concentrada en el origen. Los físicos lo escriben
$\nabla\cdot\dfrac{\hat{\mathbf r}}{r^2}=4\pi\,\delta^3(\mathbf r)$, con la delta de Dirac (para profundizar; la verás en E&M).

## Simulación: el teorema de la divergencia en una caja

Una caja cúbica de lado $L$ centrada en $(x_0,0,0)$. A la izquierda, la caja con cada cara coloreada
según el flujo que sale por ella (rojo: sale; azul: entra) y el campo en gris. A la derecha, el flujo
por cada una de las seis caras, su suma, y la integral de $\nabla\cdot\mathbf F$ en el volumen, todo calculado
numéricamente. El teorema dice que las dos últimas coinciden. Abajo, el mismo cálculo para el campo de
Coulomb con la carga **dentro** de la caja.

```{code-cell}
:tags: [hide-input]
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib import colormaps
from matplotlib.colors import Normalize

def _r3c(x, y, z):
    return (x**2 + y**2 + z**2) ** 1.5

CAMPOS_GAUSS = {   # campo F y su divergencia
    "radial (x, y, z)": (lambda x, y, z: (x, y, z), lambda x, y, z: 3 + 0 * x),
    "(x², y², z²)": (lambda x, y, z: (x**2, y**2, z**2), lambda x, y, z: 2 * (x + y + z)),
    "giro (−y, x, 0)": (lambda x, y, z: (-y, x, 0 * x), lambda x, y, z: 0 * x),
    "Coulomb r/|r|³": (lambda x, y, z: (x / _r3c(x, y, z), y / _r3c(x, y, z), z / _r3c(x, y, z)),
                       lambda x, y, z: 0 * x),
}

def _caras(x0, L):
    """Para cada cara: nombre, eje, signo de la normal y sus 4 vértices."""
    h = L / 2
    esquinas = [(-h, -h), (h, -h), (h, h), (-h, h)]
    caras = []
    for i, eje in enumerate("xyz"):
        otros = [j for j in range(3) if j != i]
        for s in (+1, -1):
            vert = []
            for a, b in esquinas:
                p = [0.0, 0.0, 0.0]
                p[i], p[otros[0]], p[otros[1]] = s * h, a, b
                p[0] += x0
                vert.append(p)
            caras.append((f"{eje}{'+' if s > 0 else '−'}", i, s, vert))
    return caras

def _flujo_cara(F, x0, L, i, s, n=300):
    h = L / 2
    t = -h + (np.arange(n) + 0.5) * L / n            # regla del punto medio
    A, B = np.meshgrid(t, t, indexing="ij")
    p = [None, None, None]
    otros = [j for j in range(3) if j != i]
    p[i], p[otros[0]], p[otros[1]] = np.full_like(A, s * h), A, B
    p[0] = p[0] + x0
    return s * np.sum(F(*p)[i]) * (L / n) ** 2

def dibujar_gauss(campo="(x², y², z²)", x0=0.75, L=1.2):
    F, div = CAMPOS_GAUSS[campo]
    caras = _caras(x0, L)
    flujos = [_flujo_cara(F, x0, L, i, s) for _, i, s, _ in caras]
    total = sum(flujos)
    m = 60
    t = -L / 2 + (np.arange(m) + 0.5) * L / m
    X, Y, Z = np.meshgrid(t + x0, t, t, indexing="ij")
    volumen = np.sum(div(X, Y, Z)) * (L / m) ** 3
    origen_dentro = abs(x0) < L / 2

    fig = plt.figure(figsize=(12, 4.8))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    lim = max(max(abs(f) for f in flujos) / L**2, 1e-6)
    norma = Normalize(-lim, lim)
    for (nombre, i, s, vert), f in zip(caras, flujos):
        color = colormaps["RdBu_r"](norma(f / L**2))
        ax.add_collection3d(Poly3DCollection([vert], facecolor=color, edgecolor="k", alpha=0.45))
    g = np.linspace(-2.4, 2.4, 5)
    gy = np.linspace(-1.2, 1.2, 3)
    Xq, Yq, Zq = np.meshgrid(g, gy, gy, indexing="ij")
    U, V, W = (np.broadcast_to(c, Xq.shape) for c in F(Xq, Yq, Zq + 1e-9))
    rapidez = np.sqrt(U**2 + V**2 + W**2) + 1e-12
    ax.quiver(Xq, Yq, Zq, U / rapidez, V / rapidez, W / rapidez, length=0.35, color="0.45", linewidth=0.8)
    ax.scatter([0], [0], [0], color="k", s=25, label="origen")
    ax.legend(loc="upper left", fontsize=8)
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-1.5, 1.5); ax.set_zlim(-1.5, 1.5)
    ax.set_box_aspect((5.6, 3, 3))
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_title(f"campo {campo}\ncaja de lado {L:.1f} centrada en ({x0:.2f}, 0, 0)", fontsize=10)
    plt.colorbar(plt.cm.ScalarMappable(norm=norma, cmap="RdBu_r"), ax=ax, fraction=0.03, pad=0.1,
                 label="flujo por unidad de área")

    ax2 = fig.add_subplot(1, 2, 2)
    nombres = [c[0] for c in caras] + ["suma\ncaras", "∭ ∇·F dV"]
    valores = flujos + [total, volumen]
    colores = ["C3" if v > 0 else "C0" for v in flujos] + ["k", "C2"]
    barras = ax2.bar(nombres, valores, color=colores)
    for b, v in zip(barras, valores):
        ax2.text(b.get_x() + b.get_width() / 2, v, f"{v:.3f}", ha="center",
                 va="bottom" if v >= 0 else "top", fontsize=8)
    ax2.axhline(0, color="k", lw=0.8)
    ax2.set_xlabel("cara de la caja (eje y sentido de la normal exterior)")
    ax2.set_ylabel("flujo")
    titulo = f"suma de los flujos = {total:.4f}    ∭ ∇·F dV = {volumen:.4f}"
    if campo.startswith("Coulomb") and origen_dentro:
        titulo += f"\nel origen está dentro: la diferencia es {total - volumen:.4f} ≈ 4π = {4 * np.pi:.4f}"
    ax2.set_title(titulo, fontsize=10)
    ymin, ymax = ax2.get_ylim(); ax2.set_ylim(ymin - 0.08 * (ymax - ymin), ymax + 0.08 * (ymax - ymin))
    plt.tight_layout(); plt.show()

dibujar_gauss()
dibujar_gauss("Coulomb r/|r|³", x0=0.25, L=1.2)
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_gauss, campo=Dropdown(options=list(CAMPOS_GAUSS)),
         x0=FloatSlider(min=-1.5, max=1.5, step=0.25, value=0.75, description="x₀"),
         L=FloatSlider(min=0.6, max=2.4, step=0.6, value=1.2, description="L"));
```

**Para explorar:**

1. Campo radial: la divergencia vale 3 en todas partes, así que el flujo total es $3L^3$, esté donde
   esté la caja. Las caras $x\pm$ cambian al mover $x_0$, pero la suma no.
2. $(x^2,y^2,z^2)$: la divergencia $2(x+y+z)$ cambia de signo. Con $x_0<0$ el flujo total es negativo
   (la caja está donde el campo "converge"); con $x_0=0$ es cero aunque por cada cara pase flujo. El
   valor exacto es $2x_0L^3$.
3. Giro: entra por una cara lo que sale por la opuesta; total cero, como su divergencia.
4. Coulomb: con el origen **fuera** de la caja, la suma da cero. Mueve $x_0$ para meter el origen: la
   suma salta a $4\pi\approx12.566$, aunque la integral de la divergencia sigue en cero. Ese salto es el
   Ejemplo 6 (y la ley de Gauss).

## 3. Cómo escoger el teorema · Esencial

| Te piden | Si es difícil directamente, prueba |
|---|---|
| $\oint_C\mathbf F\cdot d\mathbf r$ por una curva cerrada en el espacio | Stokes, con la superficie más simple que tenga ese borde (a menudo, un pedazo de plano) |
| $\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$ | Stokes al revés: la integral de línea por el borde, o **otra** superficie con el mismo borde |
| flujo por una superficie **cerrada** | divergencia, si $\nabla\cdot\mathbf F$ es sencilla |
| flujo por una superficie **abierta** | cerrarla con una tapa y restar (Ejemplo 5) |
| campo con una singularidad dentro | aislarla con una esferita (Ejemplo 6) |

Antes de usar cualquiera, revisa tres cosas: que la curva o superficie sea **cerrada** (Gauss) o sea
el **borde** de la superficie (Stokes); que las **orientaciones** sean compatibles; y que el campo sea
**suave** en toda la región.

## 4. Las leyes de Maxwell: de la forma integral a la diferencial · Esencial

Las leyes del electromagnetismo se descubrieron en forma integral: hablan de flujos por superficies y
de circulaciones por espiras, que es lo que se mide. Los dos teoremas las convierten en ecuaciones
locales.

**El argumento, con la ley de Gauss.** Para cualquier sólido $E$:

$$
\iint_{\partial E}\mathbf E\cdot d\mathbf a=\frac{Q_{\text{enc}}}{\varepsilon_0}=\frac1{\varepsilon_0}\iiint_E\rho\,dV
\quad\Longrightarrow\quad
\iiint_E\left(\nabla\cdot\mathbf E-\frac{\rho}{\varepsilon_0}\right)dV=0 .
$$

Si una función continua tiene integral cero en **todos** los sólidos, es cero en todas partes (si fuera
positiva en un punto, lo sería en una bolita alrededor, y la integral en esa bolita sería positiva).
Entonces $\nabla\cdot\mathbf E=\rho/\varepsilon_0$. Lo mismo, con Stokes y "todas las superficies", para las
leyes de circulación:

| Ley | Forma integral | Teorema | Forma diferencial |
|---|---|---|---|
| Gauss | $\displaystyle\iint_{\partial E}\mathbf E\cdot d\mathbf a=\frac{Q_{\text{enc}}}{\varepsilon_0}$ | divergencia | $\nabla\cdot\mathbf E=\dfrac{\rho}{\varepsilon_0}$ |
| Gauss para $\mathbf B$ | $\displaystyle\iint_{\partial E}\mathbf B\cdot d\mathbf a=0$ | divergencia | $\nabla\cdot\mathbf B=0$ |
| Faraday | $\displaystyle\oint_C\mathbf E\cdot d\mathbf l=-\frac{d}{dt}\iint_S\mathbf B\cdot d\mathbf a$ | Stokes | $\nabla\times\mathbf E=-\dfrac{\partial\mathbf B}{\partial t}$ |
| Ampère-Maxwell | $\displaystyle\oint_C\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}+\mu_0\varepsilon_0\frac{d}{dt}\iint_S\mathbf E\cdot d\mathbf a$ | Stokes | $\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\dfrac{\partial\mathbf E}{\partial t}$ |
| Conservación de la carga | $\displaystyle\frac{d}{dt}\iiint_E\rho\,dV=-\iint_{\partial E}\mathbf J\cdot d\mathbf a$ | divergencia | $\dfrac{\partial\rho}{\partial t}+\nabla\cdot\mathbf J=0$ |

En las de Stokes, $S$ es cualquier superficie con borde $C$, y $I_{\text{enc}}=\iint_S\mathbf J\cdot d\mathbf a$.

**La última fila es la ecuación de continuidad:** la carga que se pierde dentro de $E$ es la que sale
por su borde. Con $\rho$ cualquier densidad que se conserva (masa de un fluido, probabilidad en
cuántica, energía) vale la misma ecuación.

### Ejemplo 7 (por qué Maxwell tuvo que agregar un término)

Sin el término $\mu_0\varepsilon_0\,\partial_t\mathbf E$, la ley de Ampère sería $\nabla\times\mathbf B=\mu_0\mathbf J$.
Tomando divergencia y usando la identidad $\nabla\cdot(\nabla\times\mathbf B)=0$ de la U08:
$0=\mu_0\nabla\cdot\mathbf J$. Eso diría que $\nabla\cdot\mathbf J=0$ **siempre**, es decir (por la continuidad)
que la carga nunca se acumula en ningún lado. Pero en las placas de un condensador que se carga, se
acumula. Con el término de Maxwell:

$$
0=\nabla\cdot(\nabla\times\mathbf B)=\mu_0\nabla\cdot\mathbf J+\mu_0\varepsilon_0\frac{\partial}{\partial t}\nabla\cdot\mathbf E
=\mu_0\left(\nabla\cdot\mathbf J+\frac{\partial\rho}{\partial t}\right),
$$

que es cero justamente por la conservación de la carga. Las ecuaciones quedan coherentes, y ese
término nuevo es el que permite que existan las ondas electromagnéticas (ejercicio 11).

> **Conexión con Electricidad y Magnetismo.** En E&M cada ley aparece primero en forma integral
> ([U02: Gauss](../em/u02-gauss.ipynb), [U08: Ampère](../em/u08-biot-savart-ampere.ipynb),
> [U09: Faraday](../em/u09-induccion.ipynb)) y al final del curso se reúnen en forma diferencial en la
> [U12: ecuaciones de Maxwell](../em/u12-maxwell.ipynb). El paso de una forma a la otra es exactamente
> el argumento de esta sección: teorema de la divergencia para las leyes de flujo, teorema de Stokes
> para las de circulación.

## 5. Visión unificada · Para profundizar

Todos los teoremas del curso tienen la misma forma: **la integral de una "derivada" sobre una región es
la integral de la función sobre el borde de la región.**

| Teorema | Región | Borde | Enunciado |
|---|---|---|---|
| fundamental del cálculo | segmento $[a,b]$ | dos puntos | $\int_a^bf'(x)\,dx=f(b)-f(a)$ |
| fundamental de las integrales de línea (U06) | curva de $A$ a $B$ | dos puntos | $\int_C\nabla f\cdot d\mathbf r=f(B)-f(A)$ |
| Green (U07) | región plana | curva cerrada | $\iint_D(Q_x-P_y)\,dA=\oint_C P\,dx+Q\,dy$ |
| Stokes | superficie | curva cerrada | $\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S=\oint_C\mathbf F\cdot d\mathbf r$ |
| divergencia | sólido | superficie cerrada | $\iiint_E\nabla\cdot\mathbf F\,dV=\iint_{\partial E}\mathbf F\cdot d\mathbf S$ |

En el lenguaje de las **formas diferenciales** los cinco son uno solo, $\int_\Omega d\omega=\int_{\partial\Omega}\omega$
(el "teorema de Stokes generalizado"), y el gradiente, el rotacional y la divergencia son la misma
operación $d$ en dimensiones distintas.

**"El borde de un borde es vacío".** Una superficie cerrada no tiene borde; un sólido tiene borde (una
superficie cerrada), pero el borde de esa superficie es vacío. Esto es la versión geométrica de las
identidades de la U08. Por ejemplo, para una superficie cerrada $\partial E$:

$$
0\overset{\text{Stokes, sin borde}}{=}\iint_{\partial E}(\nabla\times\mathbf F)\cdot d\mathbf S\overset{\text{Gauss}}{=}\iiint_E\nabla\cdot(\nabla\times\mathbf F)\,dV
$$

para todo sólido $E$, y por eso $\nabla\cdot(\nabla\times\mathbf F)=0$.

> **Conexión con Electricidad y Magnetismo.** Los teoremas de esta unidad son los que usan los kits de E&M: la divergencia y Gauss ([K1](../em/kit1-flujo.ipynb), [K2](../em/kit2-divergencia.ipynb)), Stokes ([K4](../em/kit4-rotacional.ipynb)), y la carga ligada $\rho_b=-\nabla\cdot\mathbf P$ de los [dieléctricos](../em/u05-dielectricos.ipynb), cuya carga total en un trozo neutro es cero por el teorema de la divergencia.

## Ejercicios

**1 ★.** Comprueba el teorema de la divergencia para $\mathbf F=(x,0,0)$ en el cubo $[0,1]^3$.

<details>
<summary>Solución completa</summary>

Solo las caras $x=0$ y $x=1$ tienen $\mathbf F\cdot\mathbf n\neq0$ posible. En $x=1$: $\mathbf F\cdot\mathbf i=1$, aporta $1$.
En $x=0$: $\mathbf F\cdot(-\mathbf i)=-x=0$. Total: $1$. Volumen: $\iiint1\,dV=1$ ✓.

</details>

**2 ★.** Calcula el flujo de $\mathbf F=(3x,\ xy,\ 2xz)$ hacia afuera del cubo $[0,1]^3$.

<details>
<summary>Pista 1</summary>

Seis integrales de superficie, o una de volumen.

</details>

<details>
<summary>Solución completa</summary>

$\nabla\cdot\mathbf F=3+x+2x=3+3x$. $\iiint_{[0,1]^3}(3+3x)\,dV=3+\frac32=\frac92$.

</details>

**3 ★★.** Flujo de $\mathbf F=(x^3,\ y^3,\ z^3)$ hacia afuera de la esfera de radio $a$.

<details>
<summary>Pista 1</summary>

$\nabla\cdot\mathbf F=3(x^2+y^2+z^2)=3\rho^2$. Esféricas.

</details>

<details>
<summary>Solución completa</summary>

$\iiint3\rho^2\,\rho^2\sin\phi\,d\rho\,d\phi\,d\theta=3\cdot\frac{a^5}{5}\cdot2\cdot2\pi=\frac{12\pi a^5}{5}$.

</details>

**4 ★★.** Calcula $\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$ con $\mathbf F=(-y+z\,e^{x},\ x,\ \sin(xyz))$ y $S$ el
hemisferio $x^2+y^2+z^2=4$, $z\ge0$, con normal hacia afuera.

<details>
<summary>Pista 1</summary>

No calcules el rotacional. Stokes: solo importa el borde, y en el borde $z=0$.

</details>

<details>
<summary>Solución completa</summary>

El borde es la circunferencia $x^2+y^2=4$, $z=0$, en sentido antihorario visto desde arriba. Ahí
$\mathbf F=(-y,\ x,\ 0)$, y $\oint(-y\,dx+x\,dy)=2\cdot(\text{área})=2\cdot4\pi=8\pi$ (U07).

</details>

**5 ★★.** El campo magnético de un hilo recto infinito con corriente $I$ sobre el eje $z$ es
$\mathbf B=\dfrac{\mu_0I}{2\pi}\dfrac{(-y,\ x,\ 0)}{x^2+y^2}$. (a) Calcula su circulación por la circunferencia de
radio $a$ alrededor del hilo. (b) Su rotacional es cero fuera del eje (es el vórtice de la U08). ¿Por qué
Stokes no da circulación cero?

<details>
<summary>Solución completa</summary>

(a) En la circunferencia $\mathbf B$ es tangente y vale $\frac{\mu_0I}{2\pi a}$: circulación
$\frac{\mu_0I}{2\pi a}\cdot2\pi a=\mu_0I$, la ley de Ampère. (b) Cualquier superficie con ese borde es
atravesada por el hilo, donde $\mathbf B$ no está definido (y donde, en un hilo real, $\nabla\times\mathbf B=\mu_0\mathbf J\neq0$):
la hipótesis "campo suave en toda $S$" falla. Toda la circulación viene de la corriente que cruza $S$.

</details>

**6 ★★.** La ley de Gauss de la gravitación dice $\iint_{\partial E}\mathbf g\cdot d\mathbf a=-4\pi G\,M_{\text{enc}}$.
(a) Deduce la forma diferencial. (b) Para un planeta de densidad uniforme $\rho$, usa la simetría y una
esfera de radio $r$ menor que el del planeta para hallar $\mathbf g$ adentro.

<details>
<summary>Solución completa</summary>

(a) $\nabla\cdot\mathbf g=-4\pi G\rho$, con el mismo argumento de la sección 4.
(b) Por simetría $\mathbf g=g(r)\,\hat{\mathbf r}$, y por una esfera de radio $r$:
$4\pi r^2g(r)=-4\pi G\rho\,\frac43\pi r^3$, es decir $\mathbf g=-\frac43\pi G\rho\,r\,\hat{\mathbf r}$: crece **linealmente**
con $r$. Una fuerza proporcional a la distancia al centro: en un túnel que atravesara el planeta, un
objeto haría un movimiento armónico simple.

</details>

**7 ★★ · opcional** *(salta si la sección 4 te quedó clara).* En una corriente **estacionaria** la densidad de
carga no cambia con el tiempo. Muestra que entonces la corriente total que sale de cualquier superficie
cerrada es cero. ¿Qué regla de circuitos es esa?

<details>
<summary>Solución completa</summary>

Con $\partial_t\rho=0$, la continuidad da $\nabla\cdot\mathbf J=0$ y, por el teorema de la divergencia,
$\iint_{\partial E}\mathbf J\cdot d\mathbf a=0$. Aplicado a una superficie que rodea un nodo de un circuito: lo que
entra es igual a lo que sale, la **ley de los nodos de Kirchhoff** (la usarás en la
[U06 de E&M](../em/u06-corriente-circuitos-dc.ipynb)).

</details>

**8 ★★★.** Demuestra de dos maneras que $\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S=0$ para toda superficie cerrada $S$.

<details>
<summary>Pista 1</summary>

Una: corta $S$ en dos casquetes con el mismo borde. Otra: Gauss.

</details>

<details>
<summary>Solución completa</summary>

(1) Una curva $C$ parte a $S$ en $S_1$ y $S_2$. Con la normal exterior, $C$ queda recorrida en sentidos
**opuestos** como borde de cada uno, así que $\iint_{S_1}+\iint_{S_2}=\oint_C-\oint_C=0$.
(2) Gauss: $\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S=\iiint_E\nabla\cdot(\nabla\times\mathbf F)\,dV=\iiint_E0\,dV=0$.

</details>

**9 ★★★.** Justifica el valor que usó la U09: el flujo de $\mathbf r/r^3$ hacia afuera del cubo $[-1,1]^3$ es
$4\pi$, y por cada cara pasa $\frac{2\pi}{3}$.

<details>
<summary>Solución completa</summary>

Saca una bolita de radio $\varepsilon<1$ alrededor del origen. En el sólido entre el cubo y la esferita el
campo es suave con divergencia cero, así que el flujo hacia afuera del cubo es igual al flujo hacia
afuera de la esferita: $4\pi$ (Ejemplo 6). Las seis caras son equivalentes por simetría (rotaciones del
cubo), así que cada una aporta $\frac{4\pi}{6}=\frac{2\pi}{3}$.

</details>

**10 ★★★ · opcional.** (a) Muestra que el volumen de un sólido es $V=\frac13\iint_{\partial E}\mathbf r\cdot d\mathbf S$.
(b) Úsalo para la bola de radio $a$ y para un cono **cualquiera** (base plana de área $A$ y vértice a
altura $h$ sobre ella), poniendo el origen en el vértice.

<details>
<summary>Pista 1</summary>

(a) $\nabla\cdot\mathbf r=3$. (b) En la superficie lateral del cono, $\mathbf r$ va del vértice a un punto de la
superficie: es tangente a ella.

</details>

<details>
<summary>Solución completa</summary>

(a) Gauss con $\nabla\cdot\mathbf r=3$. (b) Bola: $\mathbf r\cdot\mathbf n=a$, así que $V=\frac13a\cdot4\pi a^2=\frac43\pi a^3$.
Cono: en la superficie lateral $\mathbf r\cdot\mathbf n=0$; en la base, $\mathbf r\cdot\mathbf n$ es la distancia del vértice al
plano de la base, $h$. Entonces $V=\frac13hA$, para conos de base de cualquier forma.

</details>

**11 ★★★ · opcional.** En el vacío ($\rho=0$, $\mathbf J=\mathbf 0$), toma el rotacional de la ley de Faraday y usa
$\nabla\times(\nabla\times\mathbf E)=\nabla(\nabla\cdot\mathbf E)-\nabla^2\mathbf E$ (U08) para obtener una ecuación de onda para
$\mathbf E$. Calcula su rapidez con $\mu_0=1.2566\times10^{-6}\ \mathrm{T\,m/A}$ y
$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\,m^2)}$.

<details>
<summary>Pista 1</summary>

$\nabla\times(\partial_t\mathbf B)=\partial_t(\nabla\times\mathbf B)$, y en el vacío $\nabla\times\mathbf B=\mu_0\varepsilon_0\partial_t\mathbf E$.

</details>

<details>
<summary>Solución completa</summary>

$\nabla\times(\nabla\times\mathbf E)=-\partial_t(\nabla\times\mathbf B)=-\mu_0\varepsilon_0\,\partial_t^2\mathbf E$, y el lado izquierdo es
$\nabla(\nabla\cdot\mathbf E)-\nabla^2\mathbf E=-\nabla^2\mathbf E$ porque $\nabla\cdot\mathbf E=0$. Queda
$\nabla^2\mathbf E=\mu_0\varepsilon_0\,\partial_t^2\mathbf E$: la ecuación de onda de la U01, con
$v=\frac{1}{\sqrt{\mu_0\varepsilon_0}}=\frac{1}{\sqrt{1.2566\times10^{-6}\cdot8.854\times10^{-12}}}\approx3.00\times10^8\ \mathrm{m/s}$: la
velocidad de la luz. Así concluyó Maxwell que la luz es una onda electromagnética; lo verás en la
[U12 de E&M](../em/u12-maxwell.ipynb) y en la [U10 de Oscilaciones](../oscilaciones/u10-ondas-em.ipynb).

</details>

## Errores comunes

- **Orientaciones incompatibles en Stokes.** El sentido de $C$ y la normal de $S$ van amarrados por la
  regla de la mano derecha; si no, el resultado sale con el signo cambiado.
- **Usar Gauss en una superficie abierta.** El teorema de la divergencia es para superficies
  **cerradas**; para una abierta hay que cerrarla y restar la tapa.
- **Ignorar una singularidad adentro.** Si el campo no está definido (o no es suave) en algún punto del
  sólido o de la superficie, el teorema no se aplica tal cual: el campo de Coulomb y el del hilo son los
  ejemplos clásicos.
- **Confundir los dos teoremas.** Stokes: curva ↔ superficie, con el **rotacional**. Gauss:
  superficie cerrada ↔ sólido, con la **divergencia**.

## Quiz

```{quiz} U10 · Stokes y Gauss
? Un campo tiene $\nabla\cdot\mathbf F=3$ en todas partes. ¿Cuál es su flujo hacia afuera de la esfera de radio 1?
= 4*pi ~ 1% | 4π ≈ 12.57
> $3\cdot\frac43\pi\cdot1^3=4\pi$.

? El teorema de Stokes relaciona la circulación de $\mathbf F$ por una curva cerrada $C$ con:
- [x] el flujo de $\nabla\times\mathbf F$ por cualquier superficie cuyo borde sea $C$
- [ ] la integral de $\nabla\cdot\mathbf F$ en el volumen encerrado :: Ese es el teorema de la divergencia, y una curva no encierra un volumen.
- [ ] el flujo de $\mathbf F$ por una superficie con borde $C$ :: Es el flujo del rotacional, no del campo.
> Y no importa cuál superficie, mientras tenga ese borde y la orientación compatible.

? El flujo de $\nabla\times\mathbf F$ por una superficie cerrada (con $\mathbf F$ suave) es:
- [x] cero
- [ ] el volumen encerrado :: Eso sería con $\nabla\cdot\mathbf G=1$.
- [ ] depende de $\mathbf F$
> Una superficie cerrada no tiene borde; o bien $\nabla\cdot(\nabla\times\mathbf F)=0$.

? El flujo de $\mathbf r/r^3$ hacia afuera de un cubo que **no** contiene al origen es:
- [x] cero
- [ ] $4\pi$ :: Solo si el cubo rodea al origen.
- [ ] no se puede saber sin calcular las seis caras
> El campo es suave en el cubo y su divergencia es cero.

? La ecuación $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ se obtiene de la ley de Gauss usando:
- [x] el teorema de la divergencia y que la igualdad vale para todo sólido
- [ ] el teorema de Stokes :: Stokes se usa para las leyes de circulación (Faraday, Ampère).
- [ ] la ley de Coulomb y el gradiente :: Así se calcula $\mathbf E$, pero no se pasa de la forma integral a la diferencial.
> Integral cero en todo sólido ⇒ integrando cero.

? Si la curva $C$ (borde de $S$) se recorre en sentido antihorario visto desde arriba, la normal compatible de $S$ apunta:
- [x] hacia arriba
- [ ] hacia abajo :: Regla de la mano derecha: dedos en el sentido de $C$, pulgar hacia la normal.
- [ ] da igual :: Si se cambia la normal, cambia el signo.
> Regla de la mano derecha.
```

## Tarjetas de repaso

<details>
<summary>Stokes</summary>

$\oint_C\mathbf F\cdot d\mathbf r=\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$, con $C=\partial S$ y orientación por la regla de la mano
derecha. $(\nabla\times\mathbf F)\cdot\mathbf n$ = circulación por unidad de área. Solo depende del borde.

</details>

<details>
<summary>Divergencia (Gauss)</summary>

$\iint_{\partial E}\mathbf F\cdot d\mathbf S=\iiint_E\nabla\cdot\mathbf F\,dV$, normal hacia afuera. $\nabla\cdot\mathbf F$ = flujo por unidad de
volumen. Superficie abierta: cerrar con una tapa y restar.

</details>

<details>
<summary>Singularidades</summary>

$\mathbf r/r^3$: flujo $4\pi$ por toda superficie cerrada que rodee el origen, $0$ si no lo rodea. Se
demuestra aislando el origen con una esferita.

</details>

<details>
<summary>Maxwell diferencial</summary>

Flujo → divergencia: $\nabla\cdot\mathbf E=\rho/\varepsilon_0$, $\nabla\cdot\mathbf B=0$. Circulación → Stokes:
$\nabla\times\mathbf E=-\partial_t\mathbf B$, $\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\partial_t\mathbf E$. Clave: "integral cero en toda región ⇒
integrando cero".

</details>

<details>
<summary>Continuidad y visión unificada</summary>

$\partial_t\rho+\nabla\cdot\mathbf J=0$ (la carga se conserva); el término de Maxwell la hace compatible con
Ampère. Todos los teoremas: $\int_\Omega(\text{derivada})=\int_{\partial\Omega}(\text{función})$.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **cálculo vectorial**, las secciones
  **"Teorema de Stokes"** y **"Teorema de la divergencia"** (con la interpretación del rotacional
  como circulación, los campos con singularidades y la ley de Gauss), y el **resumen** final del
  capítulo, que pone todos los teoremas en una tabla como la de la sección 5.
- **Marsden-Tromba**: en el capítulo de **teoremas integrales del análisis vectorial**, los
  teoremas de Stokes y de Gauss, sus **aplicaciones a la física** (ecuaciones de Maxwell, ecuación
  de continuidad, conducción del calor) y la sección de **formas diferenciales**.
- **Apostol**, vol. 2: en el capítulo de **integrales de superficie**, el **teorema de Stokes**, el
  **teorema de la divergencia** y sus aplicaciones al rotacional y la divergencia.
- **Alonso-Finn**, vol. II (campos y ondas): en el capítulo del **campo electromagnético**, las
  **ecuaciones de Maxwell** y la ley de conservación de la carga.
