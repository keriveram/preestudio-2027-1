# Mini-repaso: geometría analítica en 2D y 3D

**Por qué importa este semestre.** En Cálculo Vectorial hay que reconocer de inmediato qué superficie es
$z=x^2+y^2$ o $x^2+y^2=1$ (¡en 3D es un cilindro!) para poder plantear una integral; en E&M las superficies gaussianas
son esferas, cilindros y planos; y en Integral las regiones entre curvas son, casi siempre, rectas y cónicas. Este repaso
toma unos 35 minutos.

## Ideas clave

**En el plano.**

- **Recta:** $y-y_0=m(x-x_0)$ (punto-pendiente), o $ax+by=c$. Dos rectas son perpendiculares si $m_1m_2=-1$.
- **Cónicas** (forma estándar, centradas en $(h,k)$):

| Cónica | Ecuación | Rasgo |
|---|---|---|
| circunferencia | $(x-h)^2+(y-k)^2=r^2$ | radio $r$ |
| elipse | $\frac{(x-h)^2}{a^2}+\frac{(y-k)^2}{b^2}=1$ | semiejes $a$, $b$ |
| parábola | $y-k=a(x-h)^2$ | vértice $(h,k)$ |
| hipérbola | $\frac{(x-h)^2}{a^2}-\frac{(y-k)^2}{b^2}=1$ | asíntotas $y-k=\pm\frac ba(x-h)$ |

- Para reconocer una cónica escrita "desordenada", se **completa el cuadrado**: $x^2+y^2-4x+6y=3$ es $(x-2)^2+(y+3)^2=16$, una
  circunferencia de centro $(2,-3)$ y radio $4$.

**En el espacio.**

- **Recta** por $P_0$ con dirección $\mathbf v$: $\mathbf r(t)=P_0+t\mathbf v$.
- **Plano** por $P_0$ con normal $\mathbf n=(a,b,c)$: $a(x-x_0)+b(y-y_0)+c(z-z_0)=0$. Los coeficientes de $x,y,z$ **son** la normal.
- **Cuádricas** que vas a ver todo el semestre:

| Ecuación | Superficie | Dónde aparece |
|---|---|---|
| $x^2+y^2+z^2=R^2$ | esfera | Gauss, coordenadas esféricas |
| $x^2+y^2=R^2$ (sin $z$) | **cilindro** circular a lo largo de $z$ | Gauss con hilos, cilíndricas |
| $z=x^2+y^2$ | paraboloide (un "tazón") | volúmenes, Lagrange |
| $z^2=x^2+y^2$ | cono doble | volúmenes en esféricas |
| $z=x^2-y^2$ | silla de montar | puntos de silla |

Regla para leer una ecuación en 3D: **la variable que no aparece queda libre**. $x^2+y^2=1$ es una circunferencia en el plano
$xy$ repetida a toda altura $z$: un tubo infinito.

## Ejemplos

**Ejemplo 1.** El plano que pasa por $(1,0,2)$ y es perpendicular a $\mathbf n=(2,-1,3)$: $2(x-1)-y+3(z-2)=0$, es decir $2x-y+3z=8$.

**Ejemplo 2.** ¿Dónde corta la recta $\mathbf r(t)=(1+t,\ 2t,\ 3-t)$ al plano $x+y+z=6$? $(1+t)+2t+(3-t)=6\Rightarrow t=1$: en $(2,2,2)$.

**Ejemplo 3.** La intersección del paraboloide $z=x^2+y^2$ con el plano $z=4$ es la circunferencia $x^2+y^2=4$ a altura 4. Es el
borde del "tazón" que se usa para calcular volúmenes en Vectorial.

## Visualización: las cuádricas

Escoge una superficie para verla en 3D, con su corte por el plano $z=$ constante en rojo.

```{code-cell}
:tags: [hide-input]
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

def dibujar_cuadrica(superficie="paraboloide z = x² + y²", nivel=1.0):
    fig = plt.figure(figsize=(7, 5.5)); ax = fig.add_subplot(111, projection="3d")
    u = np.linspace(0, 2 * np.pi, 60)
    if superficie.startswith("esfera"):
        v = np.linspace(0, np.pi, 30); U, V = np.meshgrid(u, v)
        X, Y, Z = 2 * np.sin(V) * np.cos(U), 2 * np.sin(V) * np.sin(U), 2 * np.cos(V)
        r = np.sqrt(max(4 - nivel**2, 0))
    elif superficie.startswith("cilindro"):
        z = np.linspace(-2, 2, 20); U, Zg = np.meshgrid(u, z)
        X, Y, Z = np.cos(U), np.sin(U), Zg; r = 1.0
    elif superficie.startswith("paraboloide"):
        s = np.linspace(0, 1.5, 25); U, S = np.meshgrid(u, s)
        X, Y = S * np.cos(U), S * np.sin(U); Z = S**2; r = np.sqrt(max(nivel, 0))
    elif superficie.startswith("cono"):
        s = np.linspace(-2, 2, 30); U, S = np.meshgrid(u, s)
        X, Y, Z = S * np.cos(U), S * np.sin(U), S; r = abs(nivel)
    else:
        g = np.linspace(-1.5, 1.5, 31); X, Y = np.meshgrid(g, g); Z = X**2 - Y**2; r = None
    ax.plot_surface(X, Y, Z, cmap="viridis", alpha=0.75, linewidth=0)
    if r is not None and r > 0:
        ax.plot(r * np.cos(u), r * np.sin(u), nivel * np.ones_like(u), "C3", lw=3)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_title(f"{superficie};  corte en z = {nivel:.1f}", fontsize=10)
    plt.show()

dibujar_cuadrica()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_cuadrica, superficie=Dropdown(options=["esfera x² + y² + z² = 4", "cilindro x² + y² = 1",
         "paraboloide z = x² + y²", "cono z² = x² + y²", "silla z = x² − y²"]),
         nivel=FloatSlider(min=-1.9, max=1.9, step=0.1, value=1.0, description="z del corte"));
```

## Ejercicios

**1 ★.** Halla el centro y el radio de $x^2+y^2+6x-2y=6$.

<details>
<summary>Solución completa</summary>

$(x+3)^2+(y-1)^2=6+9+1=16$: centro $(-3,1)$, radio $4$.

</details>

**2 ★★.** Halla la ecuación del plano que pasa por $A=(1,0,0)$, $B=(0,2,0)$ y $C=(0,0,3)$.

<details>
<summary>Pista 1</summary>

Una normal es $\overrightarrow{AB}\times\overrightarrow{AC}$. (O, más rápido, prueba la forma $\frac xa+\frac yb+\frac zc=1$.)

</details>

<details>
<summary>Solución completa</summary>

$\overrightarrow{AB}=(-1,2,0)$, $\overrightarrow{AC}=(-1,0,3)$, producto cruz $(6,3,2)$. Plano: $6x+3y+2z=6$, es decir $\frac x1+\frac y2+\frac z3=1$.

</details>

**3 ★★.** Describe la superficie $y=x^2$ en 3D y la región $x^2+y^2\le z\le4$.

<details>
<summary>Solución completa</summary>

$y=x^2$ no tiene $z$: es la parábola del plano $xy$ repetida a toda altura, un "cilindro parabólico" (una lámina doblada). La
región es el interior del tazón $z=x^2+y^2$ por debajo de la tapa $z=4$: un sólido cuya sombra en el plano $xy$ es el disco de
radio 2.

</details>

## Quiz de control

```{quiz} Geometría analítica
? En 3D, la ecuación $x^2+z^2=9$ describe:
- [x] un cilindro de radio 3 a lo largo del eje $y$
- [ ] una circunferencia de radio 3 :: En 3D, la variable que falta ($y$) queda libre.
- [ ] una esfera de radio 3 :: Faltaría $y^2$.
> La circunferencia del plano $xz$ se repite para todo $y$.

? Un vector normal al plano $3x-y+2z=7$ es:
- [x] $(3,-1,2)$
- [ ] $(3,-1,7)$ :: El 7 solo desplaza el plano.
- [ ] $(1,3,0)$ :: Ese es perpendicular a la normal, es decir, paralelo al plano.
> Los coeficientes de $x$, $y$, $z$ forman la normal.

? ¿Cuál es el radio de la circunferencia $x^2-4x+y^2=0$?
= 2
> $(x-2)^2+y^2=4$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
