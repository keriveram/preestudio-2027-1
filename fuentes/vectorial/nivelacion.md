# Antes de empezar · Cálculo Vectorial

**Tiempo estimado:** 2-4 h según el [mini-diagnóstico](diagnostico.ipynb). **Para qué sirve esta página:** entrar a la U01 con los
prerrequisitos frescos, el vocabulario de las primeras clases y la notación a la mano. Varios temas ya tienen un mini-repaso en el
Módulo 0; aquí se enlazan y se agrega lo que falta.

## 1. Qué vas a ver y por qué · 🟢 NÚCLEO

En Cálculo de una variable todo era $y=f(x)$: una entrada, una salida, una gráfica en el plano. En la física casi nada es así: la
temperatura de un cuarto depende de tres coordenadas, $T(x,y,z)$; el campo eléctrico asigna un **vector** a cada punto del espacio. Cálculo
Vectorial extiende derivadas e integrales a esas funciones.

La primera mitad del curso deriva: **derivadas parciales** (cuánto cambia $T$ si me muevo solo en $x$), el **gradiente** (hacia dónde crece
más rápido) y los máximos y mínimos con restricciones. La segunda mitad integra: sobre regiones del plano y del espacio, a lo largo de
curvas y sobre superficies. Termina con los teoremas de **Green, Stokes y Gauss**, que son el idioma de las ecuaciones de Maxwell: lo
que vas a usar en E&M en paralelo.

## 2. Lo que necesitas saber · 🟢 NÚCLEO

<a id="nivel-vectores"></a>

### 2.1 Vectores, producto punto, producto cruz y proyecciones

Lo esencial: $\mathbf u\cdot\mathbf v=|\mathbf u||\mathbf v|\cos\theta$ (un número: mide cuánto apuntan en la misma dirección; cero si son perpendiculares) y
$\mathbf u\times\mathbf v$ (un vector perpendicular a los dos, de magnitud igual al área del paralelogramo que forman, sentido por la mano
derecha). La **proyección** de $\mathbf u$ sobre $\mathbf v$ es $\operatorname{proy}_{\mathbf v}\mathbf u=\frac{\mathbf u\cdot\mathbf v}{|\mathbf v|^2}\mathbf v$; su longitud con signo, $\frac{\mathbf u\cdot\mathbf v}{|\mathbf v|}$, es "la componente de $\mathbf u$
en la dirección de $\mathbf v$". En Vectorial se usa sin parar: la derivada direccional es la componente del gradiente en una dirección y el
flujo es la componente de un campo perpendicular a una superficie.

**Ejercicio N1 ★.** Con $\mathbf u=(2,1,-1)$ y $\mathbf v=(1,0,1)$: halla $\mathbf u\cdot\mathbf v$, la componente de $\mathbf u$ en la dirección de $\mathbf v$ y $\mathbf u\times\mathbf v$.

<details>
<summary>Solución completa</summary>

$\mathbf u\cdot\mathbf v=1$. Componente: $\frac{1}{\sqrt2}\approx0.71$. $\mathbf u\times\mathbf v=(1\cdot1-(-1)\cdot0,\ (-1)\cdot1-2\cdot1,\ 2\cdot0-1\cdot1)=(1,-3,-1)$ (comprueba que es
perpendicular a los dos).

</details>

Repaso completo: [mini-repaso de vectores](../modulo0/repasos/vectores.ipynb). Determinantes $2\times2$ y $3\times3$ (el producto cruz y el
jacobiano son determinantes): [mini-repaso de sistemas lineales](../modulo0/repasos/sistemas-valores-propios.ipynb).

<a id="nivel-geometria"></a>

### 2.2 Rectas, planos y cuádricas

Hay que **ver** las superficies para poder plantear integrales: el plano $ax+by+cz=d$ (normal $(a,b,c)$), la esfera, el cilindro
$x^2+y^2=R^2$, el paraboloide $z=x^2+y^2$, el cono $z=\sqrt{x^2+y^2}$. Regla de oro: en 3D, **la variable que no aparece queda libre**. Todo
esto, con una visualización 3D, está en el [mini-repaso de geometría analítica](../modulo0/repasos/geometria-analitica.ipynb).

**Ejercicio N2 ★★.** ¿Dónde se cortan el paraboloide $z=x^2+y^2$ y el cono $z=\sqrt{x^2+y^2}$? Describe la región entre ellos.

<details>
<summary>Pista 1</summary>

Llama $r=\sqrt{x^2+y^2}$: las superficies son $z=r^2$ y $z=r$.

</details>

<details>
<summary>Solución completa</summary>

$r^2=r\Rightarrow r=0$ o $r=1$: se cortan en el origen y en la circunferencia $x^2+y^2=1$ a altura $z=1$. Para $0<r<1$, $r>r^2$: el cono está **encima**
del paraboloide. La región es un "cuenco" entre los dos, sobre el disco unitario. Su volumen es un ejercicio típico de la
[U05](u05-triples-cambio-variables.ipynb) ($\frac{\pi}{6}$).

</details>

<a id="nivel-nivel"></a>

### 2.3 Curvas de nivel

Una función $f(x,y)$ se puede dibujar como una superficie $z=f(x,y)$ o, más práctico, como un **mapa de curvas de nivel**: las curvas
$f(x,y)=c$ para varios valores de $c$, como las de un mapa topográfico. Donde las curvas están juntas, la función cambia rápido.
Ejemplos: $f=x^2+y^2$ tiene circunferencias; $f=x^2-y^2$, hipérbolas (una silla); $f=x+2y$, rectas paralelas (un plano inclinado). En
E&M, las equipotenciales son curvas de nivel del potencial.

**Ejercicio N3 ★.** Describe las curvas de nivel de $f(x,y)=\frac{y}{x^2}$ ($x\neq0$) y de $g(x,y)=e^{-(x^2+4y^2)}$.

<details>
<summary>Solución completa</summary>

$f=c$: parábolas $y=cx^2$ (sin el vértice). $g=c$ con $0<c\le1$: $x^2+4y^2=-\ln c$, elipses centradas en el origen, el doble de anchas que de
altas. ($g$ es una "montaña" alargada en $x$.)

</details>

<a id="nivel-polares"></a>

### 2.4 Coordenadas polares (lo mínimo)

En Cálculo Integral las polares llegan tarde (U4), pero en Vectorial se usan desde las integrales dobles. Lo mínimo:

$$
x=r\cos\theta,\quad y=r\sin\theta,\qquad r=\sqrt{x^2+y^2},\quad\tan\theta=\frac yx.
$$

Un disco de radio $R$ es simplemente $0\le r\le R$, $0\le\theta\le2\pi$; un anillo, $a\le r\le b$; el primer cuadrante, $0\le\theta\le\frac\pi2$. La circunferencia
$x^2+y^2=2x$ es $r=2\cos\theta$. Lo que hay que **aprender en Vectorial** (U04) es que el elemento de área es $dA=r\,dr\,d\theta$, no $dr\,d\theta$.

**Ejercicio N4 ★★.** Escribe en polares la región $\{(x,y): x^2+y^2\le4,\ y\ge0\}$ y la curva $x^2+y^2=4y$.

<details>
<summary>Solución completa</summary>

Semidisco superior: $0\le r\le2$, $0\le\theta\le\pi$. La curva: $r^2=4r\sin\theta\Rightarrow r=4\sin\theta$ (circunferencia de radio 2 centrada en $(0,2)$).

</details>

<a id="nivel-integrales"></a>

### 2.5 Derivadas de una variable e integrales mínimas

Una derivada parcial **es** una derivada de una variable con las demás congeladas: si las reglas de Diferencial están oxidadas, se
nota desde el primer día ([mini-repaso de derivadas](../modulo0/repasos/derivadas.ipynb)). Y las integrales dobles se calculan como dos
integrales de una variable, una adentro de la otra, mientras Cálculo Integral todavía va por la mitad: para eso está el
[kit mínimo de integrales](../modulo0/repasos/kit-integrales.ipynb).

**Ejercicio N5 ★.** Con $f(x,y)=x^3y^2+\sin(xy)$, deriva respecto a $x$ tratando $y$ como constante. Luego calcula $\int_0^1\left(\int_0^2xy^2\,dy\right)dx$.

<details>
<summary>Solución completa</summary>

$3x^2y^2+y\cos(xy)$. Adentro: $x\cdot\frac{y^3}{3}\Big\rvert_0^2=\frac{8x}{3}$; afuera: $\int_0^1\frac{8x}3dx=\frac43$.

</details>

## Visualización: superficie y curvas de nivel

La misma función dibujada de las dos maneras. Mueve el nivel $c$: la curva roja del mapa es el corte de la superficie a altura $c$.

```{code-cell}
:tags: [hide-input]
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
FUNCS_2D = {"x² + y² (tazón)": lambda X, Y: X**2 + Y**2, "x² − y² (silla)": lambda X, Y: X**2 - Y**2,
            "e^(−(x² + 4y²)) (montaña)": lambda X, Y: np.exp(-(X**2 + 4 * Y**2)),
            "x + 2y (plano)": lambda X, Y: X + 2 * Y, "sen x · cos y (cartón de huevos)": lambda X, Y: np.sin(X) * np.cos(Y)}

def dibujar_niveles(funcion="x² − y² (silla)", c=0.5):
    f = FUNCS_2D[funcion]
    g = np.linspace(-2, 2, 121); X, Y = np.meshgrid(g, g); Z = f(X, Y)
    fig = plt.figure(figsize=(12, 4.8))
    a1 = fig.add_subplot(1, 2, 1, projection="3d")
    a1.plot_surface(X, Y, Z, cmap="viridis", alpha=0.8, linewidth=0)
    a1.contour(X, Y, Z, levels=[c], colors="C3", linewidths=3, offset=None)
    a1.set_xlabel("x"); a1.set_ylabel("y"); a1.set_zlabel("z"); a1.set_title(f"z = {funcion}", fontsize=10)
    a2 = fig.add_subplot(1, 2, 2)
    cs = a2.contour(X, Y, Z, levels=15, cmap="viridis")
    a2.clabel(cs, fontsize=7)
    a2.contour(X, Y, Z, levels=[c], colors="C3", linewidths=3)
    a2.set_aspect("equal"); a2.set_xlabel("x"); a2.set_ylabel("y")
    a2.set_title(f"mapa de curvas de nivel; en rojo f = {c:.2f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_niveles()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_niveles, funcion=Dropdown(options=list(FUNCS_2D)),
         c=FloatSlider(min=-3, max=6, step=0.1, value=0.5, description="nivel c"));
```

## 3. Glosario de las primeras semanas · 🟢 NÚCLEO

| Término | Qué significa | Ejemplo |
|---|---|---|
| **función de varias variables** | asigna un número a cada punto $(x,y)$ o $(x,y,z)$ | $T(x,y,z)$, temperatura |
| **campo escalar** | lo mismo, dicho en física | el potencial $V(x,y,z)$ |
| **campo vectorial** | asigna un vector a cada punto | el campo eléctrico $\mathbf E(x,y,z)$ |
| **dominio** | dónde está definida | $\ln(x+y)$: el semiplano $x+y>0$ |
| **curva / superficie de nivel** | puntos donde $f$ vale lo mismo | equipotenciales |
| **gráfica** | la superficie $z=f(x,y)$ | un paraboloide |
| **límite en varias variables** | debe dar lo mismo por **todos** los caminos | $\frac{xy}{x^2+y^2}$ no tiene límite en el origen |
| **derivada parcial** | derivar respecto a una variable con las otras fijas | $\partial_x(x^2y)=2xy$ |
| **plano tangente** | la mejor aproximación lineal de la superficie | $z\approx f+f_x\Delta x+f_y\Delta y$ |
| **diferencial total** | $df=f_xdx+f_ydy$ | propagación de errores en el laboratorio |
| **gradiente** | el vector de las parciales | $\nabla(x^2+y^2)=(2x,2y)$ |
| **derivada direccional** | ritmo de cambio en una dirección $\mathbf u$ | $D_{\mathbf u}f=\nabla f\cdot\mathbf u$ |
| **punto crítico** | donde $\nabla f=\mathbf 0$ | mínimo, máximo o silla |
| **punto de silla** | crítico que no es ni máximo ni mínimo | el origen en $x^2-y^2$ |
| **multiplicador de Lagrange** | método para extremos con restricción | caja de volumen máximo |
| **jacobiano** | factor de escala de un cambio de variables | $r$ en polares |
| **región tipo I / tipo II** | región entre dos curvas en $y$ (o en $x$) | para escribir los límites de una doble |

## 4. Notación que vas a ver · 🟢 NÚCLEO

| Símbolo | Se lee | Significa |
|---|---|---|
| $f_x$, $\frac{\partial f}{\partial x}$, $\partial_xf$ | "efe sub equis", "parcial de efe respecto a equis" | derivada parcial |
| $f_{xy}$ | "efe sub equis ye" | primero respecto a $x$, luego a $y$ (casi siempre $=f_{yx}$) |
| $\nabla f$ | "nabla efe", "gradiente de efe" | $(f_x,f_y,f_z)$ |
| $D_{\mathbf u}f$ | "derivada direccional" | $\nabla f\cdot\mathbf u$ |
| $\iint_Rf\,dA$ | "integral doble sobre $R$" | volumen con signo bajo $f$ |
| $dA$, $dV$ | "diferencial de área / volumen" | $dx\,dy$, o $r\,dr\,d\theta$ en polares |
| $\frac{\partial(x,y)}{\partial(u,v)}$ | "jacobiano de $x,y$ respecto a $u,v$" | determinante de las parciales |
| $\int_C\mathbf F\cdot d\mathbf r$ | "integral de línea de $\mathbf F$ sobre $C$" | trabajo |
| $\oint_C$ | "integral sobre la curva cerrada $C$" | circulación |
| $\nabla\cdot\mathbf F$, $\nabla\times\mathbf F$ | "divergencia", "rotacional" | fuentes y remolinos del campo |

**Convención que confunde:** en coordenadas **esféricas**, Stewart y Marsden-Tromba (los libros del curso) usan $(\rho,\theta,\phi)$ con $\theta$ el
ángulo **azimutal** y $\phi$ el **polar** (desde el eje $z$). En física (E&M, Purcell, Griffiths) es al revés: $(r,\theta,\phi)$ con $\theta$ polar. La
[U05](u05-triples-cambio-variables.ipynb) trae una tabla comparativa (decisión anotada en el registro del proyecto).

## 5. Cómo se ven las dos primeras semanas · 🟢 NÚCLEO

**Temas:** funciones de varias variables, dominios, gráficas y curvas de nivel; límites y continuidad (con el truco de los caminos);
derivadas parciales y de orden superior; plano tangente y aproximación lineal. **Tipo de ejercicio:** dibujar dominios y curvas de
nivel, mostrar que un límite no existe, calcular parciales (muchas) y hallar planos tangentes.

**Ejercicio típico de primera semana, resuelto.** *Halla el plano tangente a $z=x^2+3y^2$ en el punto $(1,1,4)$ y úsalo para estimar
$f(1.1,\,0.9)$.*

1. Parciales: $f_x=2x=2$ y $f_y=6y=6$ en $(1,1)$.
2. Plano: $z=4+2(x-1)+6(y-1)$.
3. Estimación: $z\approx4+2(0.1)+6(-0.1)=3.6$. Valor exacto: $1.21+2.43=3.64$. Error pequeño porque el punto está cerca.

## 6. Quiz de salida: ¿ya puedo empezar la U01?

```{quiz} Salida · ¿listo para Cálculo Vectorial?
? ¿Cuánto vale $(1,2,3)\cdot(2,0,-1)$?
= -1
> $2+0-3$.

? En 3D, $z=x^2+y^2$ es:
- [x] un paraboloide (un tazón)
- [ ] un cilindro :: El cilindro sería $x^2+y^2=$ constante, sin $z$.
- [ ] un cono :: El cono es $z=\sqrt{x^2+y^2}$.
> Sus cortes horizontales son circunferencias cada vez más grandes.

? Las curvas de nivel de $f(x,y)=x^2+y^2$ son:
- [x] circunferencias centradas en el origen
- [ ] rectas :: Eso pasa con funciones lineales como $x+2y$.
- [ ] hipérbolas :: Esas son las de $x^2-y^2$.
> $x^2+y^2=c$.

? En polares, la circunferencia $x^2+y^2=9$ es:
- [x] $r=3$
- [ ] $r=9$ :: $r^2=9$.
- [ ] $\theta=3$ :: Eso es una semirrecta.
> $r=\sqrt{x^2+y^2}$.

? ¿Cuánto vale el determinante de $\begin{pmatrix}1&2\\3&4\end{pmatrix}$?
= -2
> $4-6$.
```

Si respondiste bien 4 o 5, empieza la [U01](u01-derivadas-parciales.ipynb). Si no, vuelve a la sección que falló.
