# U07 · Teorema de Green

**Tiempo estimado:** 2 h · **Prerrequisitos:** [U06](u06-campos-integrales-linea.ipynb) y las
integrales dobles de la [U04](u04-integrales-dobles.ipynb).
**Al terminar podrás:** calcular la circulación y el flujo de un campo a través de una curva
cerrada del plano, usar el teorema de Green para cambiar una integral de línea por una doble (o
al revés), calcular áreas con integrales de línea y tratar regiones con huecos.

## La idea · Esencial

Pon una ruedita con aspas en un río. Si el agua de un lado va más rápido que la del otro, la
ruedita gira: el campo tiene **rotación local**. Para un campo $\mathbf F=(P,Q)$ esa rotación por
unidad de área es

$$
\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}
$$

(lo verás en la simulación). Ahora toma una región $D$ y llénala de rueditas, o mejor, de
cuadritos. La circulación alrededor de cada cuadrito es (rotación local)·(área). Al sumar las
circulaciones de **todos** los cuadritos, los lados interiores se recorren dos veces en sentidos
opuestos y **se cancelan**. Solo sobrevive el borde exterior:

$$
\oint_{\partial D}P\,dx+Q\,dy=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dA .
$$

Ese es el teorema de Green: **la circulación por el borde es la suma de la rotación de adentro.**
Es la versión plana del teorema de Stokes, y con una idea idéntica (sumar "fuentes" en vez de
"giros") sale la versión plana del teorema de la divergencia. Los dos son el corazón de las
ecuaciones de Maxwell.

## 1. Circulación y flujo en el plano · Esencial

Para una curva cerrada $C$ recorrida en sentido antihorario:

- **Circulación** (cuánto empuja el campo a lo largo de la curva): $\oint_C\mathbf F\cdot\mathbf T\,ds=\oint_CP\,dx+Q\,dy$.
- **Flujo hacia afuera** (cuánto campo atraviesa la curva): $\oint_C\mathbf F\cdot\mathbf n\,ds=\oint_CP\,dy-Q\,dx$,

donde $\mathbf n$ es la normal **exterior** ($\mathbf n\,ds=(dy,-dx)$ para el sentido antihorario).
Si $\mathbf F$ es la velocidad de un fluido, el flujo es el área de fluido que sale por unidad de
tiempo.

### Ejemplo 1

Por la circunferencia unitaria: $\mathbf F=(-y,x)$ tiene circulación $2\pi$ y flujo $0$ (gira sin
salir); $\mathbf F=(x,y)$ tiene circulación $0$ y flujo $2\pi$ (sale sin girar).

## 2. El teorema de Green · Esencial

> **Teorema de Green.** Sea $D$ una región acotada cuyo borde $C$ es una curva cerrada simple, suave
> a trozos, recorrida en **sentido positivo** (antihorario: la región queda a la izquierda). Si $P$
> y $Q$ tienen derivadas parciales continuas en una región que contiene a $D$:
> $$\oint_CP\,dx+Q\,dy=\iint_D\left(Q_x-P_y\right)dA,\qquad\oint_C\mathbf F\cdot\mathbf n\,ds=\iint_D\left(P_x+Q_y\right)dA .$$

La primera es la **forma tangencial** (circulación ↔ rotación); la segunda, la **forma normal**
(flujo ↔ divergencia, con $P_x+Q_y$ la "fuente" por unidad de área).

### Ejemplo 2 (comprobación)

$\mathbf F=(-y,x)$ en el disco unitario: $Q_x-P_y=1-(-1)=2$, y $\iint_D2\,dA=2\pi$, igual a la
circulación del ejemplo 1.

### Ejemplo 3 (una integral de línea imposible que se vuelve fácil)

$$
\oint_C\left(2y+e^{x^2}\right)dx+\left(5x+\cos y^3\right)dy
$$

sobre la circunferencia de radio 2, antihoraria. Parametrizar sería terrible, pero
$Q_x-P_y=5-2=3$, así que la integral es $3\cdot(\text{área})=3\cdot4\pi=12\pi$. Las partes feas
($e^{x^2}$ y $\cos y^3$) no aportan nada porque $e^{x^2}$ no depende de $y$ y $\cos y^3$ no depende de $x$.

### Ejemplo 4 (campo conservativo)

Si $\mathbf F=\nabla f$, entonces $Q_x-P_y=f_{yx}-f_{xy}=0$ y la circulación por cualquier curva
cerrada es 0: Green contiene lo que ya sabíamos de la U06.

## Simulación: rotación local y circulación por el borde

El fondo de color es la rotación local $Q_x-P_y$ (o la divergencia $P_x+Q_y$, según la cantidad
elegida). El círculo es la curva $C$, que puedes mover y agrandar. El título compara la integral de
línea por el borde con la integral doble de adentro: siempre coinciden. Mira la **cizalla**
$(y,0)$: sus líneas de corriente son rectas, pero tiene rotación (una ruedita gira porque el agua
de arriba va más rápido que la de abajo).

```{code-cell}
:tags: [hide-input]
CAMPOS_GREEN = {
    "giro (−y, x)": (lambda x, y: (-y, x), lambda x, y: 2 + 0 * x, lambda x, y: 0 * x),
    "fuente (x, y)": (lambda x, y: (x, y), lambda x, y: 0 * x, lambda x, y: 2 + 0 * x),
    "cizalla (y, 0)": (lambda x, y: (y, 0 * x), lambda x, y: -1 + 0 * x, lambda x, y: 0 * x),
    "(−y³, x³)": (lambda x, y: (-y**3, x**3), lambda x, y: 3 * x**2 + 3 * y**2, lambda x, y: 0 * x),
    "(x², xy)": (lambda x, y: (x**2, x * y), lambda x, y: y, lambda x, y: 3 * x),
}

def dibujar_green(campo="(x², xy)", cantidad="circulación", a=0.5, b=0.5, R=0.8):
    F, rot, div = CAMPOS_GREEN[campo]
    densidad = rot if cantidad == "circulación" else div
    g = np.linspace(-2, 2, 201)
    X, Y = np.meshgrid(g, g)
    D = densidad(X, Y)
    t = np.linspace(0, 2 * np.pi, 2001)
    x, y = a + R * np.cos(t), b + R * np.sin(t)
    dx, dy = -R * np.sin(t), R * np.cos(t)
    P, Q = F(x, y)
    integrando = P * dx + Q * dy if cantidad == "circulación" else P * dy - Q * dx
    borde = np.sum((integrando[1:] + integrando[:-1]) / 2 * np.diff(t))
    nr, nt = 300, 400   # regla del punto medio en polares (con el factor r)
    rr = (np.arange(nr) + 0.5) * R / nr; tt = (np.arange(nt) + 0.5) * 2 * np.pi / nt
    RR, TT = np.meshgrid(rr, tt)
    valores = densidad(a + RR * np.cos(TT), b + RR * np.sin(TT)) * RR
    adentro = np.sum(valores) * (R / nr) * (2 * np.pi / nt)
    fig, eje = plt.subplots(figsize=(7, 6))
    lim = max(1e-9, np.max(np.abs(D)))
    im = eje.imshow(D, extent=[-2, 2, -2, 2], origin="lower", cmap="RdBu_r", vmin=-lim, vmax=lim, alpha=0.6)
    plt.colorbar(im, ax=eje, label="Q_x − P_y" if cantidad == "circulación" else "P_x + Q_y")
    gq = np.linspace(-1.8, 1.8, 13)
    XQ, YQ = np.meshgrid(gq, gq)
    U, V = F(XQ, YQ)
    eje.quiver(XQ, YQ, U, V, color="k", alpha=0.6, angles="xy")
    eje.plot(x, y, color="C2", lw=2.5)
    for k in range(0, 2000, 400):
        eje.annotate("", xy=(x[k + 30], y[k + 30]), xytext=(x[k], y[k]),
                     arrowprops=dict(arrowstyle="-|>", color="C2", lw=2))
    eje.set_xlim(-2, 2); eje.set_ylim(-2, 2); eje.set_aspect("equal")
    eje.set_xlabel("x"); eje.set_ylabel("y")
    eje.set_title(f"{cantidad}: por el borde = {borde:.4f}   adentro = {adentro:.4f}", fontsize=10)
    plt.show()

dibujar_green()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_green, campo=Dropdown(options=list(CAMPOS_GREEN)),
         cantidad=Dropdown(options=["circulación", "flujo"]),
         a=FloatSlider(value=0.5, min=-1, max=1, step=0.05),
         b=FloatSlider(value=0.5, min=-1, max=1, step=0.05),
         R=FloatSlider(value=0.8, min=0.1, max=1, step=0.05));
```

## 3. Áreas con integrales de línea · Esencial

Si se escogen $P$ y $Q$ con $Q_x-P_y=1$, Green da el área de $D$ como una integral por el borde:

$$
A=\oint_Cx\,dy=-\oint_Cy\,dx=\frac12\oint_C\left(x\,dy-y\,dx\right).
$$

Sorprende, pero es útil: el **planímetro**, un instrumento mecánico para medir áreas en mapas,
calcula exactamente esta integral mientras se recorre el borde con un puntero.

### Ejemplo 5 (elipse)

Con $x=a\cos t$, $y=b\sin t$: $\frac12\oint(x\,dy-y\,dx)=\frac12\int_0^{2\pi}(ab\cos^2t+ab\sin^2t)\,dt=\pi ab$.

### Ejemplo 6 (polígonos)

Para un polígono con vértices $(x_1,y_1),\dots,(x_n,y_n)$ en orden antihorario, la integral sobre
cada lado recto da la **fórmula del cordón** (*shoelace*):

$$
A=\frac12\sum_{i=1}^n\left(x_iy_{i+1}-x_{i+1}y_i\right),\qquad(x_{n+1},y_{n+1})=(x_1,y_1).
$$

## 4. Regiones con huecos · Para profundizar

Green vale también para regiones con huecos si el borde se recorre con la región **siempre a la
izquierda**: el borde exterior en sentido antihorario y cada borde interior en sentido **horario**.
(La razón: corta la región con un par de segmentos para que no tenga huecos; los cortes se
recorren dos veces en sentidos opuestos y se cancelan.)

### Ejemplo 7

$\mathbf F=\frac{(-y,x)}{x^2+y^2}$ tiene $Q_x-P_y=0$ fuera del origen (U06). Sea $C$ cualquier curva
cerrada que rodee el origen una vez, en sentido antihorario, y $C_\varepsilon$ una circunferencia
pequeña de radio $\varepsilon$ dentro de ella. En el anillo entre las dos, Green da

$$
\oint_C\mathbf F\cdot d\mathbf r-\oint_{C_\varepsilon}\mathbf F\cdot d\mathbf r=\iint_{\text{anillo}}0\,dA=0,
$$

así que la circulación por $C$ es la misma que por la circunferencia: $2\pi$, sin importar la
forma de $C$. Es la razón por la que, en la ley de Ampère, la circulación de $\mathbf B$ alrededor de
un alambre no depende del camino elegido.

> **Conexión con otras materias.** El área $A=\oint x\,dy$ que da Green es la de la ley de las áreas de Kepler, $dA/dt=\ell/2\mu$ ([U11 de Analítica](../analitica/u11-fuerza-central.ipynb)); la versión plana del teorema de Stokes es el [kit K4 de E&M](../em/kit4-rotacional.ipynb); y la regla $\oint x\,dy=A$ para curvas paramétricas es el ejemplo 4 de la [U4B de Integral](../integral/u4b-parametricas.ipynb).

## Ejercicios

**1 ★.** Verifica el teorema de Green para $\mathbf F=(x,\ xy)$ en el cuadrado $[0,1]\times[0,1]$,
calculando las dos integrales.

<details>
<summary>Pista 1</summary>

Son cuatro lados. En el de arriba ($y=1$) $x$ va de 1 a 0.

</details>

<details>
<summary>Solución completa</summary>

Doble: $Q_x-P_y=y$, $\iint y\,dA=\frac12$. Línea: abajo $\int_0^1x\,dx=\frac12$; derecha ($x=1$):
$\int_0^1y\,dy=\frac12$; arriba: $\int_1^0x\,dx=-\frac12$; izquierda ($x=0$): $Q=0$, aporta 0.
Total $\frac12$ ✓.

</details>

**2 ★★.** $\oint_Cy^2\,dx+3xy\,dy$, donde $C$ es el borde del semidisco superior $x^2+y^2\le1$,
$y\ge0$, en sentido antihorario.

<details>
<summary>Solución completa</summary>

$Q_x-P_y=3y-2y=y$. En polares: $\int_0^\pi\int_0^1r\sin\theta\cdot r\,dr\,d\theta=\frac13\cdot2=\frac23$.

</details>

**3 ★★.** Calcula $\oint_C\left(x^3-y^3\right)dx+\left(x^3+y^3\right)dy$, con $C$ la circunferencia de
radio 2, antihoraria.

<details>
<summary>Solución completa</summary>

$Q_x-P_y=3x^2+3y^2=3r^2$: $\int_0^{2\pi}\int_0^23r^2\,r\,dr\,d\theta=2\pi\cdot\frac{3\cdot16}{4}=24\pi$.

</details>

**4 ★ · opcional** *(salta si el ejemplo 5 te quedó claro).* Usa $A=\oint x\,dy$ para el área del círculo
de radio $R$.

<details>
<summary>Solución completa</summary>

$\int_0^{2\pi}R\cos t\cdot R\cos t\,dt=\pi R^2$.

</details>

**5 ★★.** Área bajo un arco de la cicloide $x=t-\sin t$, $y=1-\cos t$, $0\le t\le2\pi$.

<details>
<summary>Pista 1</summary>

Usa $A=-\oint y\,dx$. El borde es el eje $x$ de $0$ a $2\pi$ (donde $y=0$) y luego la cicloide de
regreso (de $t=2\pi$ a $t=0$).

</details>

<details>
<summary>Solución completa</summary>

$A=-\int_{2\pi}^{0}(1-\cos t)(1-\cos t)\,dt=\int_0^{2\pi}(1-2\cos t+\cos^2t)\,dt=2\pi+\pi=3\pi$: tres
veces el área del círculo que rueda.

</details>

**6 ★★.** Flujo hacia afuera de $\mathbf F=(x^2,y^2)$ a través del borde del cuadrado $[0,1]\times[0,1]$.

<details>
<summary>Solución completa</summary>

Forma normal: $\iint(2x+2y)\,dA=1+1=2$.

</details>

**7 ★★★.** Deduce la fórmula del cordón para un **triángulo** de vértices $(x_1,y_1)$,
$(x_2,y_2)$, $(x_3,y_3)$ calculando $\frac12\oint(x\,dy-y\,dx)$ lado por lado, y úsala para el
área del cuadrilátero $(0,0)$, $(4,0)$, $(4,3)$, $(1,5)$.

<details>
<summary>Pista 1</summary>

En el segmento de $(x_i,y_i)$ a $(x_{i+1},y_{i+1})$, parametrizado linealmente, $x\,dy-y\,dx$
integra a $x_iy_{i+1}-x_{i+1}y_i$.

</details>

<details>
<summary>Solución completa</summary>

Con $x=x_i+t\Delta x$, $y=y_i+t\Delta y$: $x\,dy-y\,dx=(x_i\Delta y-y_i\Delta x)\,dt=(x_iy_{i+1}-x_{i+1}y_i)\,dt$.
Sumando los lados sale la fórmula. Cuadrilátero: $\frac12(0+12+17+0)=14.5$.

</details>

**8 ★★.** Una fuerza $\mathbf F=(-y+x^2,\ x+y^2)$ actúa sobre una partícula que recorre una vez la
circunferencia de radio $R$ en sentido antihorario. ¿Cuánto trabajo hace? ¿Es conservativa?

<details>
<summary>Solución completa</summary>

$Q_x-P_y=1-(-1)=2$: $W=2\pi R^2$. No es conservativa (en un ciclo cerrado hace trabajo neto); la
parte $(x^2,y^2)$ sí lo es y no aporta.

</details>

**9 ★★★ · para profundizar.** Calcula $\oint_C\frac{-y\,dx+x\,dy}{x^2+y^2}$ sobre la elipse $\frac{x^2}{4}+y^2=1$
(antihoraria), sin parametrizar la elipse. ¿Y sobre la circunferencia $(x-3)^2+y^2=1$?

<details>
<summary>Solución completa</summary>

La elipse rodea el origen: por el ejemplo 7, vale $2\pi$. La circunferencia centrada en $(3,0)$ no
lo rodea: Green se aplica directamente en su interior (donde el campo es suave) y da 0.

</details>

## Errores comunes

- **Orientación al revés.** Green pide sentido antihorario (región a la izquierda); en sentido
  horario el resultado cambia de signo.
- **Restar al revés:** es $Q_x-P_y$, no $P_y-Q_x$ ni $P_x-Q_y$.
- **Aplicar Green si el campo no es suave dentro de $D$** (por ejemplo, si hay un punto donde se
  hace infinito). Hay que aislar ese punto con un hueco.
- **Usar Green en curvas no cerradas.** Si la curva no es cerrada, ciérrala con un segmento y
  resta su contribución.

## Quiz

```{quiz} U07 · Teorema de Green
? El teorema de Green (forma tangencial) dice que $\oint_CP\,dx+Q\,dy$ es igual a:
- [x] $\iint_D(Q_x-P_y)\,dA$
- [ ] $\iint_D(P_x+Q_y)\,dA$ :: Esa es la forma normal, la del flujo.
- [ ] $\iint_D(P_y-Q_x)\,dA$ :: El signo está al revés.
> Circulación por el borde = rotación total de adentro.

? En el teorema de Green, el borde se recorre:
- [x] en sentido antihorario, con la región a la izquierda
- [ ] en sentido horario
- [ ] en cualquier sentido :: Invertir el sentido cambia el signo de la integral de línea.
> Es la orientación positiva.

? $\oint_Cx\,dy$ sobre la circunferencia unitaria antihoraria vale:
= pi ~ 1% | π ≈ 3.1416
> Es el área del disco unitario.

? En una región de área 2, $Q_x-P_y=3$ en todos los puntos. La circulación por el borde es:
= 6
> $\iint3\,dA=3\cdot2$.

? Flujo hacia afuera de $\mathbf F=(x,y)$ a través de la circunferencia unitaria:
= 2*pi ~ 1% | 2π ≈ 6.283
> Forma normal: $P_x+Q_y=2$, por el área $\pi$.
```

## Tarjetas de repaso

<details>
<summary>Green, forma tangencial</summary>

$\oint_CP\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dA$. Circulación por el borde = rotación de adentro.

</details>

<details>
<summary>Green, forma normal</summary>

$\oint_C\mathbf F\cdot\mathbf n\,ds=\oint P\,dy-Q\,dx=\iint_D(P_x+Q_y)\,dA$. Flujo por el borde = fuentes de adentro.

</details>

<details>
<summary>Orientación</summary>

Antihorario, región a la izquierda. Con huecos: exterior antihorario, interiores horario.

</details>

<details>
<summary>Área</summary>

$A=\oint x\,dy=-\oint y\,dx=\frac12\oint(x\,dy-y\,dx)$. Polígonos: fórmula del cordón.

</details>

<details>
<summary>Por qué funciona</summary>

Cuadritos: la circulación de cada uno es (rotación)·(área); los lados interiores se cancelan y
queda el borde.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **cálculo vectorial**, la
  sección **"Teorema de Green"** (con regiones con huecos y el cálculo de áreas), y en la sección
  de rotacional y divergencia, las **formas vectoriales del teorema de Green**.
- **Marsden-Tromba**: en el capítulo de **teoremas integrales del análisis vectorial**, el
  **teorema de Green** (con el área de una región y la forma de divergencia en el plano).
- **Apostol**, vol. 2: en el capítulo de **integrales múltiples**, el **teorema de Green en el
  plano**, su aplicación a regiones múltiplemente conexas y el **número de giros** de una curva
  alrededor de un punto.
