# U04 · Integrales dobles

**Tiempo estimado:** 3 h · **Prerrequisitos:** integral definida
([U1B de Integral](../integral/u1b-tfc-numerica.ipynb)), coordenadas polares
([U4 de Integral](../integral/u4-polares.ipynb)) y [U01](u01-derivadas-parciales.ipynb).
**Al terminar podrás:** calcular integrales dobles sobre rectángulos y regiones generales como
integrales iteradas, cambiar el orden de integración, pasar a coordenadas polares y usar todo
eso para calcular áreas, volúmenes, masas, centros de masa, momentos de inercia y
probabilidades.

## La idea · 🟢 NÚCLEO

La integral de una variable suma rectángulos delgados: $\int f\,dx\approx\sum f(x_i)\Delta x$. La
integral doble suma **columnas** delgadas: sobre cada pedacito de área $\Delta A$ de una región
$D$ del plano se levanta una columna de altura $f(x,y)$, y

$$
\iint_D f\,dA\approx\sum f(x_i,y_j)\,\Delta A .
$$

Si $f\ge0$ es el volumen bajo la superficie. Pero, como en una variable, $f$ puede ser cualquier
densidad: con $f=\sigma(x,y)$ (kg/m²) la integral es la **masa** de una lámina; con una densidad
de carga es la **carga** total; con una densidad de probabilidad conjunta es una
**probabilidad**.

¿Cómo se calcula? **Rebanando.** Corta el sólido con planos $x=\text{constante}$: cada rebanada
tiene área $A(x)=\int f(x,y)\,dy$, y el volumen es $\int A(x)\,dx$. Una integral doble se calcula
como **dos integrales de una variable, una dentro de otra**. Todo lo que aprendiste en Cálculo
Integral se usa sin cambios.

## 1. Rectángulos y el teorema de Fubini · 🟢 NÚCLEO

> **Teorema de Fubini.** Si $f$ es continua en $R=[a,b]\times[c,d]$:
> $$\iint_Rf\,dA=\int_a^b\left(\int_c^df(x,y)\,dy\right)dx=\int_c^d\left(\int_a^bf(x,y)\,dx\right)dy .$$

En la integral de adentro, la otra variable es **constante** (como en las derivadas parciales).

### Ejemplo 1

$$
\int_0^2\!\int_0^1\left(x^2+3xy\right)dy\,dx=\int_0^2\left[x^2y+\tfrac32xy^2\right]_{y=0}^{y=1}dx=\int_0^2\left(x^2+\tfrac32x\right)dx=\frac83+3=\frac{17}{3}.
$$

**Atajo:** si $f(x,y)=g(x)h(y)$ y la región es un rectángulo, la integral se separa:
$\iint_Rg(x)h(y)\,dA=\left(\int_a^bg\right)\left(\int_c^dh\right)$.

## Simulación: columnas que llenan un volumen

Las columnas tienen base $\Delta x\,\Delta y$ y altura $f$ en el centro de cada cuadrito (regla
del punto medio). Al aumentar $n$, la suma se acerca a $\frac{17}{3}\approx5.6667$.

```{code-cell}
:tags: [hide-input]
def dibujar_columnas(n=4):
    f = lambda x, y: x**2 + 3 * x * y
    dx, dy = 2 / n, 1 / n
    xc = (np.arange(n) + 0.5) * dx
    yc = (np.arange(n) + 0.5) * dy
    XC, YC = np.meshgrid(xc, yc)
    alturas = f(XC, YC)
    suma = alturas.sum() * dx * dy
    fig = plt.figure(figsize=(8, 5.5))
    eje = fig.add_subplot(projection="3d")
    eje.bar3d((XC - dx / 2).ravel(), (YC - dy / 2).ravel(), np.zeros(n * n), dx, dy,
              alturas.ravel(), color="C1", alpha=0.55, edgecolor="k", linewidth=0.3)
    g = np.linspace(0, 2, 40); h = np.linspace(0, 1, 20)
    G, H = np.meshgrid(g, h)
    eje.plot_wireframe(G, H, f(G, H), color="C0", linewidth=0.6)
    eje.set_xlabel("x"); eje.set_ylabel("y"); eje.set_zlabel("z")
    eje.set_title(f"{n}×{n} columnas: suma = {suma:.4f}   (exacto 17/3 = {17/3:.4f})")
    eje.view_init(elev=25, azim=-60); plt.show()

dibujar_columnas()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_columnas, n=IntSlider(value=4, min=1, max=25));
```

## 2. Regiones generales · 🟢 NÚCLEO

Para regiones que no son rectángulos, los límites de la integral de adentro **dependen de la
variable de afuera**:

- **Tipo I** (entre dos gráficas $y=g_1(x)$ y $y=g_2(x)$): $\displaystyle\iint_Df\,dA=\int_a^b\int_{g_1(x)}^{g_2(x)}f\,dy\,dx$.
- **Tipo II** (entre $x=h_1(y)$ y $x=h_2(y)$): $\displaystyle\iint_Df\,dA=\int_c^d\int_{h_1(y)}^{h_2(y)}f\,dx\,dy$.

**El paso que no se puede saltar: dibujar la región.** Luego se traza una recta vertical (tipo I)
que la atraviese: donde entra es el límite inferior de $y$, donde sale el superior.

### Ejemplo 2

$D$ es la región entre $y=x^2$ y $y=2x$ (se cortan en $x=0$ y $x=2$):

$$
\iint_Dx\,dA=\int_0^2\int_{x^2}^{2x}x\,dy\,dx=\int_0^2x\left(2x-x^2\right)dx=\frac{16}3-4=\frac43 .
$$

Con $f=1$ se obtiene el **área** de $D$: $\iint_D1\,dA=\int_0^2(2x-x^2)\,dx=\frac43$ (es la misma
cuenta de la U3A de Integral).

### Ejemplo 3 (cambiar el orden)

$\displaystyle\int_0^1\int_y^1e^{x^2}\,dx\,dy$ no se puede hacer en ese orden: $e^{x^2}$ no tiene
primitiva elemental. La región es $0\le y\le x\le1$ (un triángulo). Leída como tipo I,
$0\le x\le1$ y $0\le y\le x$:

$$
\int_0^1\int_0^xe^{x^2}\,dy\,dx=\int_0^1x\,e^{x^2}\,dx=\frac{e-1}{2}.
$$

Cambiar el orden convirtió una integral imposible en una sustitución.

## 3. Integrales dobles en coordenadas polares · 🟢 NÚCLEO

Si la región es un disco, un anillo o un sector, o si $f$ depende de $x^2+y^2$, conviene usar
polares. El pedacito de área ya no es $dx\,dy$: un "rectángulo polar" de lados $dr$ (hacia
afuera) y $r\,d\theta$ (a lo largo del arco) tiene área

$$
dA=r\,dr\,d\theta,\qquad
\iint_Df\,dA=\int_\alpha^\beta\int_{r_1(\theta)}^{r_2(\theta)}f(r\cos\theta,r\sin\theta)\,r\,dr\,d\theta .
$$

**El factor $r$ no se puede olvidar.** Los pedazos lejos del origen son más grandes: con el mismo
$d\theta$, el arco mide $r\,d\theta$.

```{code-cell}
:tags: [hide-input]
fig, eje = plt.subplots(figsize=(5.5, 5.5))
for r in np.arange(0.5, 3.01, 0.5):
    t = np.linspace(0, np.pi / 2, 200)
    eje.plot(r * np.cos(t), r * np.sin(t), color="0.7", lw=0.8)
for th in np.radians(np.arange(0, 91, 10)):
    eje.plot([0, 3 * np.cos(th)], [0, 3 * np.sin(th)], color="0.7", lw=0.8)
r1, r2, t1, t2 = 2.0, 2.5, np.radians(30), np.radians(40)
t = np.linspace(t1, t2, 50)
celda_x = np.r_[r1 * np.cos(t), r2 * np.cos(t[::-1])]
celda_y = np.r_[r1 * np.sin(t), r2 * np.sin(t[::-1])]
eje.fill(celda_x, celda_y, color="C1", alpha=0.7)
eje.annotate("dr", xy=(2.25 * np.cos(t1), 2.25 * np.sin(t1)), xytext=(2.4, 0.75),
             arrowprops=dict(arrowstyle="->"), fontsize=12)
eje.annotate("r dθ", xy=(r2 * np.cos(0.6), r2 * np.sin(0.6)), xytext=(2.6, 1.9),
             arrowprops=dict(arrowstyle="->"), fontsize=12)
eje.set_aspect("equal"); eje.set_xlim(0, 3.2); eje.set_ylim(0, 3.2)
eje.set_xlabel("x"); eje.set_ylabel("y")
eje.set_title("Rectángulo polar: dA ≈ (dr)(r dθ)")
plt.show()
```

### Ejemplo 4 (volumen bajo un paraboloide)

Volumen bajo $z=4-x^2-y^2$ y sobre el plano $xy$. La sombra es el disco $r\le2$:

$$
V=\int_0^{2\pi}\int_0^2\left(4-r^2\right)r\,dr\,d\theta=2\pi\left[2r^2-\frac{r^4}4\right]_0^2=2\pi(8-4)=8\pi .
$$

### Ejemplo 5 (la integral de la gaussiana)

$I=\int_{-\infty}^{\infty}e^{-x^2}dx$ no tiene primitiva elemental, pero su cuadrado sí se puede
calcular. Como $I^2=\left(\int e^{-x^2}dx\right)\left(\int e^{-y^2}dy\right)$ es una integral doble
sobre todo el plano:

$$
I^2=\iint_{\mathbb R^2}e^{-(x^2+y^2)}\,dA=\int_0^{2\pi}\int_0^\infty e^{-r^2}\,r\,dr\,d\theta=2\pi\cdot\frac12=\pi,
\qquad I=\sqrt\pi .
$$

El factor $r$ del elemento de área es justo lo que hace posible la sustitución $u=r^2$.

> 🔗 **Conexión con Cálculo Integral.** El área en polares $\frac12\int r^2\,d\theta$ de la
> [U4 de Integral](../integral/u4-polares.ipynb) es esta integral doble con $f=1$:
> $\int_\alpha^\beta\int_0^{r(\theta)}r\,dr\,d\theta=\frac12\int_\alpha^\beta r(\theta)^2\,d\theta$. Y la
> gaussiana, que la [U2C](../integral/u2c-fracciones-impropias.ipynb) solo podía declarar
> convergente, aquí se calcula exactamente.

> 🔗 **Conexión con Probabilidad.** La densidad normal
> $\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$ lleva el factor $\frac1{\sqrt{2\pi}}$
> precisamente para que su integral sea 1, y eso sale del ejemplo 5 con un cambio de variable.
> Además, si $(X,Y)$ tiene densidad conjunta $f(x,y)$, entonces
> $P\big((X,Y)\in D\big)=\iint_Df\,dA$. Lo usarás en la
> [U06B de Probabilidad](../probabilidad/u06b-modelos-continuos.ipynb).

## 4. Aplicaciones físicas · 🟢 NÚCLEO

Para una lámina $D$ con densidad superficial $\sigma(x,y)$:

| Cantidad | Fórmula |
|---|---|
| Masa | $M=\iint_D\sigma\,dA$ |
| Centro de masa | $\bar x=\frac1M\iint_Dx\,\sigma\,dA$, $\quad\bar y=\frac1M\iint_Dy\,\sigma\,dA$ |
| Momento de inercia respecto a un eje | $I=\iint_D(\text{distancia al eje})^2\,\sigma\,dA$ |

Para el eje $z$ (perpendicular a la lámina por el origen), la distancia al cuadrado es
$x^2+y^2=r^2$.

### Ejemplo 6 (disco uniforme)

Disco de radio $R$ y densidad $\sigma$ constante, $M=\sigma\pi R^2$:

$$
I_z=\int_0^{2\pi}\int_0^Rr^2\,\sigma\,r\,dr\,d\theta=2\pi\sigma\frac{R^4}{4}=\frac12MR^2 .
$$

Es el $\frac12MR^2$ de las tablas de Mecánica: ahora sabes de dónde sale.

> 🔗 **Conexión con Oscilaciones y Probabilidad.** El truco de las coordenadas polares del ejemplo 5 da la constante $\sigma_t\sqrt{2\pi}$ del paquete gaussiano ([U08B de Oscilaciones](../oscilaciones/u08b-paquetes-incertidumbre.ipynb)), que es la misma que normaliza la distribución normal.

## Ejercicios

**1 ★.** $\displaystyle\iint_R(x+y)\,dA$ con $R=[0,1]\times[0,2]$.

<details>
<summary>Solución completa</summary>

$\int_0^1\int_0^2(x+y)\,dy\,dx=\int_0^1(2x+2)\,dx=3$.

</details>

**2 ★ ⏭️** *(salta si entendiste el atajo de funciones separables).*
$\displaystyle\iint_R\sin x\cos y\,dA$ con $R=\left[0,\frac\pi2\right]\times\left[0,\frac\pi2\right]$.

<details>
<summary>Solución completa</summary>

$\left(\int_0^{\pi/2}\sin x\,dx\right)\left(\int_0^{\pi/2}\cos y\,dy\right)=1\cdot1=1$.

</details>

**3 ★★.** $\displaystyle\iint_Dxy\,dA$, donde $D$ es la región entre $y=x^2$ y $y=x$.

<details>
<summary>Pista 1</summary>

Se cortan en $x=0$ y $x=1$; entre ellos $x\ge x^2$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^1\int_{x^2}^xxy\,dy\,dx=\int_0^1\frac x2\left(x^2-x^4\right)dx=\frac12\left(\frac14-\frac16\right)=\frac1{24}$.

</details>

**4 ★★.** Calcula $\displaystyle\int_0^1\int_{\sqrt y}^1\sqrt{x^3+1}\,dx\,dy$ cambiando el orden de integración.

<details>
<summary>Pista 1</summary>

La región es $\sqrt y\le x\le1$, $0\le y\le1$. Dibújala: también es $0\le y\le x^2$, $0\le x\le1$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^1\int_0^{x^2}\sqrt{x^3+1}\,dy\,dx=\int_0^1x^2\sqrt{x^3+1}\,dx=\frac29\left[(x^3+1)^{3/2}\right]_0^1=\frac29\left(2\sqrt2-1\right)\approx0.406$.

</details>

**5 ★★.** $\displaystyle\iint_D(x^2+y^2)\,dA$ sobre el anillo $1\le x^2+y^2\le4$.

<details>
<summary>Solución completa</summary>

$\int_0^{2\pi}\int_1^2r^2\cdot r\,dr\,d\theta=2\pi\cdot\frac{16-1}4=\frac{15\pi}2$.

</details>

**6 ★★.** Volumen de una esfera de radio $R$ con una integral doble en polares.

<details>
<summary>Pista 1</summary>

El hemisferio superior es $z=\sqrt{R^2-r^2}$ sobre el disco $r\le R$. Duplica.

</details>

<details>
<summary>Solución completa</summary>

$2\int_0^{2\pi}\int_0^R\sqrt{R^2-r^2}\,r\,dr\,d\theta=4\pi\left[-\frac13(R^2-r^2)^{3/2}\right]_0^R=\frac43\pi R^3$.

</details>

**7 ★★.** Momento de inercia de una placa rectangular uniforme de lados $a$ y $b$ y masa $M$
respecto al eje perpendicular que pasa por su centro.

<details>
<summary>Solución completa</summary>

Con el centro en el origen y $\sigma=\frac M{ab}$:
$\int_{-a/2}^{a/2}\int_{-b/2}^{b/2}(x^2+y^2)\sigma\,dy\,dx=\sigma\left(\frac{a^3b}{12}+\frac{ab^3}{12}\right)=\frac{M(a^2+b^2)}{12}$.

</details>

**8 ★★★.** Un cuarto de disco ($0\le r\le R$, $0\le\theta\le\frac\pi2$) tiene densidad
$\sigma=kr$ (más denso hacia afuera). Halla $\bar x$ y compáralo con el caso uniforme,
$\bar x=\frac{4R}{3\pi}$.

<details>
<summary>Pista 1</summary>

$M=\int_0^{\pi/2}\int_0^Rkr\cdot r\,dr\,d\theta$ y $M\bar x=\int_0^{\pi/2}\int_0^R(r\cos\theta)\,kr\cdot r\,dr\,d\theta$.

</details>

<details>
<summary>Solución completa</summary>

$M=\frac{\pi kR^3}{6}$, $M\bar x=\frac{kR^4}4$: $\bar x=\frac{3R}{2\pi}\approx0.477R$, mayor que
$0.424R$ del caso uniforme, como debe ser si hay más masa lejos del centro.

</details>

**9 ★★★.** **Campo de un disco cargado.** Un disco de radio $R$ tiene carga uniforme $\sigma$. En
un punto del eje a altura $z$, por simetría solo queda la componente $z$ del campo, y cada
pedacito $dA$ aporta $dE_z=\frac{k\sigma\,dA\,z}{(r^2+z^2)^{3/2}}$. Calcula $E_z$ y su límite cuando
$R\to\infty$.

<details>
<summary>Pista 1</summary>

$E_z=\int_0^{2\pi}\int_0^R\frac{k\sigma z\,r}{(r^2+z^2)^{3/2}}\,dr\,d\theta$; sustituye $u=r^2+z^2$.

</details>

<details>
<summary>Solución completa</summary>

$E_z=2\pi k\sigma z\left[-\frac{1}{\sqrt{r^2+z^2}}\right]_0^R=2\pi k\sigma\left(1-\frac{z}{\sqrt{z^2+R^2}}\right)$.
Con $R\to\infty$: $E_z=2\pi k\sigma=\frac{\sigma}{2\varepsilon_0}$, el campo de un plano infinito,
que no depende de la distancia. Lo verás en la [U01 de E&M](../em/u01-coulomb-campo.ipynb) y
otra vez, mucho más rápido, con la ley de Gauss.

</details>

**10 ★★.** **Probabilidad.** Dos componentes fallan en tiempos independientes $X$ y $Y$ con
densidad conjunta $f(x,y)=2e^{-x}e^{-2y}$ para $x,y\ge0$. ¿Cuál es la probabilidad de que el
primero falle antes, $P(X<Y)$?

<details>
<summary>Pista 1</summary>

La región es $0\le x<y$. Integra primero en $y$ de $x$ a $\infty$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^\infty\int_x^\infty2e^{-x}e^{-2y}\,dy\,dx=\int_0^\infty e^{-x}e^{-2x}\,dx=\frac13$. (En general,
$\frac{\lambda_1}{\lambda_1+\lambda_2}$: falla antes, con más probabilidad, el que tiene la tasa mayor.)

</details>

## Errores comunes

- **Olvidar el $r$** en $dA=r\,dr\,d\theta$. Es el error más frecuente de toda la unidad.
- **Límites constantes en una región que no es un rectángulo.** Los límites de la integral de
  adentro pueden depender de la variable de afuera; los de afuera, nunca de la de adentro.
- **Cambiar el orden solo intercambiando los límites.** Hay que redibujar la región y leerla de
  nuevo con rectas en la otra dirección.
- **Usar la distancia en vez de su cuadrado** en el momento de inercia.

## Quiz

```{quiz} U04 · Integrales dobles
? $\displaystyle\int_0^1\int_0^1xy\,dy\,dx$ vale:
= 1/4
> Se separa: $\left(\int_0^1x\,dx\right)\left(\int_0^1y\,dy\right)=\frac12\cdot\frac12$.

? En coordenadas polares, el elemento de área es:
- [x] $r\,dr\,d\theta$
- [ ] $dr\,d\theta$ :: Falta el factor $r$: el lado a lo largo del arco mide $r\,d\theta$.
- [ ] $r^2\,dr\,d\theta$
> Rectángulo polar de lados $dr$ y $r\,d\theta$.

? $\displaystyle\int_0^1\int_0^xf\,dy\,dx$ escrita en el otro orden es:
- [x] $\displaystyle\int_0^1\int_y^1f\,dx\,dy$
- [ ] $\displaystyle\int_0^1\int_0^yf\,dx\,dy$ :: Dibuja el triángulo $0\le y\le x\le1$: para $y$ fijo, $x$ va de $y$ a 1.
- [ ] $\displaystyle\int_0^x\int_0^1f\,dx\,dy$ :: Los límites de afuera deben ser constantes.
> La región es $0\le y\le x\le1$.

? ¿Cuánto vale $\displaystyle\int_{-\infty}^{\infty}e^{-x^2}\,dx$?
= sqrt(pi) ~ 1% | √π ≈ 1.7725
> Su cuadrado es una integral doble en polares que vale $\pi$.

? Volumen bajo $z=1$ sobre el disco $x^2+y^2\le9$:
= 9*pi ~ 1% | 9π ≈ 28.27
> Es el área del disco por la altura 1.
```

## Tarjetas de repaso

<details>
<summary>🃏 Fubini</summary>

En un rectángulo, $\iint f\,dA=\int\!\int f\,dy\,dx=\int\!\int f\,dx\,dy$. Adentro, la otra variable es constante.

</details>

<details>
<summary>🃏 Regiones generales</summary>

Dibuja. Tipo I: $\int_a^b\int_{g_1(x)}^{g_2(x)}f\,dy\,dx$. Para cambiar el orden, relee la región.

</details>

<details>
<summary>🃏 Polares</summary>

$dA=r\,dr\,d\theta$. Úsalas con discos, anillos, sectores o cuando aparece $x^2+y^2$.

</details>

<details>
<summary>🃏 Gaussiana</summary>

$\int_{-\infty}^\infty e^{-x^2}dx=\sqrt\pi$, porque su cuadrado es $\int_0^{2\pi}\int_0^\infty e^{-r^2}r\,dr\,d\theta=\pi$.

</details>

<details>
<summary>🃏 Masa, centro de masa, inercia</summary>

$M=\iint\sigma$, $\bar x=\frac1M\iint x\sigma$, $I=\iint d^2\sigma$. Disco: $I_z=\frac12MR^2$.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **integrales múltiples**, las
  secciones **"Integrales dobles sobre rectángulos"**, **"Integrales iteradas"**, **"Integrales
  dobles sobre regiones generales"**, **"Integrales dobles en coordenadas polares"** y
  **"Aplicaciones de las integrales dobles"** (densidad, masa, momentos de inercia y
  probabilidad).
- **Marsden-Tromba**: en el capítulo de **integrales dobles y triples**, la integral doble sobre
  un rectángulo, sobre regiones más generales y el **cambio en el orden de integración**; y en el
  capítulo siguiente, el cambio a **coordenadas polares** como caso del teorema de cambio de
  variables.
- **Apostol**, vol. 2: el capítulo de **integrales múltiples** (integrales dobles, Fubini, áreas y
  volúmenes, aplicaciones a la física y el cambio a coordenadas polares).
- **Kleppner-Kolenkow**: en el capítulo de **cuerpo rígido**, los **momentos de inercia** de
  cuerpos continuos.
