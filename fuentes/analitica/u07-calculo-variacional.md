# U07 · Cálculo variacional y ecuaciones de Euler

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** integración por partes ([U2A de Cálculo Integral](../integral/u2a-sustitucion-partes.ipynb)), puntos críticos y multiplicadores
([U03 de Cálculo Vectorial](../vectorial/u03-maximos-lagrange.ipynb)) y la forma de las ecuaciones de Lagrange ([U03](u03-euler-lagrange.ipynb)).
**Al terminar podrás:** reconocer un funcional, calcular su primera variación, deducir la ecuación de Euler y sus dos primeras integrales (cuando $f$ no
depende de $y$ y la identidad de Beltrami cuando no depende de $x$), y resolver problemas con ligaduras integrales usando un multiplicador.

## La idea · 🟢 NÚCLEO

Una función toma un número y devuelve un número. Un **funcional** toma una **función entera** y devuelve un número: la longitud de una curva, el tiempo que
tarda una bolita en bajar por un riel de cierta forma, el área de una superficie de revolución. La pregunta del cálculo variacional es cuál de todas las
curvas hace ese número mínimo (o, más en general, **estacionario**).

La respuesta se parece a algo que ya sabes. En Cálculo Vectorial, $f(x_1,\dots,x_n)$ tiene un punto crítico donde $\nabla f=\mathbf 0$. Si se describe la curva
$y(x)$ por sus alturas en $N$ puntos, el funcional se vuelve una función de $N$ variables, y su gradiente debe anularse. Cuando $N\to\infty$, esas $N$
ecuaciones se juntan en una sola ecuación diferencial: la **ecuación de Euler**. Tiene exactamente la forma de las ecuaciones de Lagrange, y eso no es casualidad:
en la [U09](u09-hamilton-legendre.ipynb), la mecánica entera sale de pedir que un funcional, la acción, sea estacionario.

## 1. Funcionales · 🟢 NÚCLEO

El tipo de funcional de este curso es

$$
J[y]=\int_{x_1}^{x_2}f\big(y(x),\,y'(x),\,x\big)\,dx ,
$$

sobre curvas con extremos fijos, $y(x_1)=y_1$ y $y(x_2)=y_2$. Algunos ejemplos, que se resuelven en la [U08](u08-problemas-variacionales.ipynb):

| Problema | $f(y,y',x)$ |
|---|---|
| longitud de la curva | $\sqrt{1+y'^2}$ |
| tiempo de bajada por un riel desde el reposo ($y$ hacia abajo) | $\sqrt{\frac{1+y'^2}{2gy}}$ |
| área de la superficie que barre $y(x)$ al girar alrededor del eje $x$ | $2\pi y\sqrt{1+y'^2}$ |
| tiempo de la luz en un medio de índice $n(x,y)$ | $\frac1c\,n(x,y)\sqrt{1+y'^2}$ |

## 2. La variación y la ecuación de Euler · 🟢 NÚCLEO

Supón que $y(x)$ hace $J$ estacionario y compárala con curvas vecinas que tienen los mismos extremos:

$$
\tilde y(x)=y(x)+\varepsilon\,\eta(x),\qquad\eta(x_1)=\eta(x_2)=0 .
$$

Para cada $\eta$ fija, $J[y+\varepsilon\eta]$ es una función de un solo número, $\varepsilon$, y debe tener un punto crítico en $\varepsilon=0$. Derivando dentro de la integral,

$$
\delta J\equiv\frac{d}{d\varepsilon}J[y+\varepsilon\eta]\Big|_{\varepsilon=0}=\int_{x_1}^{x_2}\left(\frac{\partial f}{\partial y}\,\eta+\frac{\partial f}{\partial y'}\,\eta'\right)dx .
$$

El segundo término se integra **por partes**: $\int\frac{\partial f}{\partial y'}\eta'\,dx=\left[\frac{\partial f}{\partial y'}\eta\right]_{x_1}^{x_2}-\int\frac{d}{dx}\frac{\partial f}{\partial y'}\,\eta\,dx$, y el término de borde se anula porque $\eta$ vale cero
en los extremos. Queda

$$
\delta J=\int_{x_1}^{x_2}\left(\frac{\partial f}{\partial y}-\frac{d}{dx}\frac{\partial f}{\partial y'}\right)\eta(x)\,dx=0\qquad\text{para toda }\eta .
$$

Si el paréntesis fuera distinto de cero en algún punto, una $\eta$ que solo viva cerca de ese punto (un "chichón" con el mismo signo) haría la integral distinta de cero.
Ese es el **lema fundamental del cálculo variacional**, y da la

$$
\boxed{\ \text{ecuación de Euler:}\qquad\frac{\partial f}{\partial y}-\frac{d}{dx}\frac{\partial f}{\partial y'}=0\ }
$$

Con $x\to t$, $y\to q$ y $f\to L$ es la ecuación de Euler-Lagrange. Ojo: $\frac{d}{dx}$ es una derivada **total**, que deriva también la dependencia en $x$ a través de $y(x)$
y $y'(x)$; la ecuación es, en general, de segundo orden.

Las soluciones se llaman **extremales**. Estacionario no quiere decir mínimo: igual que un punto crítico de una función puede ser un punto de silla
(simulación y sección 7).

> 🔗 **Conexión con Cálculo Vectorial.** Discretiza $y(x)$ en $N$ alturas $y_1,\dots,y_N$ separadas $\Delta x$ y aproxima $J\approx\sum_kf\left(y_k,\frac{y_{k+1}-y_k}{\Delta x},x_k\right)\Delta x$. El
> punto crítico de esta función de $N$ variables, $\frac{\partial J}{\partial y_k}=0$, es la versión discreta de la ecuación de Euler: $\frac{\partial f}{\partial y}$ sale del término $k$, y la diferencia
> de los dos términos que contienen $y_k$ en la derivada da $-\frac{d}{dx}\frac{\partial f}{\partial y'}$. La ecuación de Euler es $\nabla J=\mathbf 0$ en un espacio de infinitas dimensiones, el de la
> [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb) llevado al límite.

### Ejemplo 1 (una ecuación lineal)

$J=\int_0^1\left(y'^2+y^2\right)dx$ con $y(0)=0$ y $y(1)=1$. Con $\frac{\partial f}{\partial y}=2y$ y $\frac{\partial f}{\partial y'}=2y'$, Euler da $2y-2y''=0$: $y''=y$. La solución con esos extremos es

$$
y(x)=\frac{\sinh x}{\sinh1},\qquad J=\coth1\approx1.313 .
$$

Una recta ($y=x$) da $J=1+\frac13\approx1.333$: un poco más, como debe ser. La simulación muestra cómo cambia $J$ alrededor de la extremal.

## 3. Dos primeras integrales · 🟢 NÚCLEO

La ecuación de Euler es de segundo orden, pero en dos casos frecuentes se integra una vez sin esfuerzo.

**Si $f$ no depende de $y$.** Euler dice $\frac{d}{dx}\frac{\partial f}{\partial y'}=0$, así que $\frac{\partial f}{\partial y'}=C$. Es la coordenada cíclica de la [U06](u06-simetrias-noether.ipynb).

**Si $f$ no depende de $x$.** Entonces se conserva la **identidad de Beltrami** (o "segunda forma" de la ecuación de Euler):

$$
\boxed{\ f-y'\,\frac{\partial f}{\partial y'}=C\ }
$$

Prueba: $\frac{d}{dx}\left(f-y'\frac{\partial f}{\partial y'}\right)=\frac{\partial f}{\partial x}+\frac{\partial f}{\partial y}y'+\frac{\partial f}{\partial y'}y''-y''\frac{\partial f}{\partial y'}-y'\frac{d}{dx}\frac{\partial f}{\partial y'}=\frac{\partial f}{\partial x}+y'\left(\frac{\partial f}{\partial y}-\frac{d}{dx}\frac{\partial f}{\partial y'}\right)$. Sobre una extremal el
paréntesis es cero, así que lo que queda es $\frac{\partial f}{\partial x}$, que vale cero por hipótesis. Es la función energía $h$ de la U06 (con el signo cambiado): independencia de $x$ ↔ conservación.

### Ejemplo 2 (ley de Snell)

La luz va de un punto a otro en el **menor tiempo** (principio de Fermat). En un medio en capas, con índice $n(x)$ que solo depende de $x$, el tiempo es $\frac1c\int n(x)\sqrt{1+y'^2}\,dx$.
$f$ no depende de $y$:

$$
\frac{\partial f}{\partial y'}=\frac{n(x)\,y'}{\sqrt{1+y'^2}}=C .
$$

Si $\alpha$ es el ángulo del rayo con el eje $x$ (la normal a las capas), $y'=\tan\alpha$ y $\frac{y'}{\sqrt{1+y'^2}}=\sin\alpha$: $n(x)\sin\alpha=C$, la **ley de Snell** en cada capa.

### Ejemplo 3 (Beltrami: arcos de círculo)

En un medio con índice $n=\frac1y$ (la luz va más lenta cerca del eje $x$, donde $n$ crece), $f=\frac{\sqrt{1+y'^2}}y$ no depende de $x$. Beltrami:

$$
\frac{\sqrt{1+y'^2}}y-\frac{y'^2}{y\sqrt{1+y'^2}}=\frac1{y\sqrt{1+y'^2}}=C\qquad\Longrightarrow\qquad y\sqrt{1+y'^2}=R ,
$$

con $R=1/C$. Despejando, $y'^2=\frac{R^2-y^2}{y^2}$, cuya solución es $(x-a)^2+y^2=R^2$: **semicírculos centrados en el eje $x$**. (Son las "rectas" del plano hiperbólico de
Poincaré, donde la distancia se mide justamente con este $f$.)

## 4. Varias funciones y curvas paramétricas · 🟢 NÚCLEO

Si el funcional depende de varias funciones, $J=\int f(y_1,\dots,y_n,y_1',\dots,y_n',x)\,dx$, cada una se varía por separado y hay una ecuación de Euler para cada una. Es el caso de
la mecánica con $n$ grados de libertad. Un uso importante: describir la curva en forma **paramétrica**, $(x(t),y(t))$, cuando no es una gráfica $y(x)$ (porque se
devuelve o tiene tramos verticales). La longitud es $\int\sqrt{\dot x^2+\dot y^2}\,dt$, con dos ecuaciones de Euler (ejercicio 8). La braquistócrona de la U08 se describe así.

## 5. Ligaduras en el cálculo variacional · 🟢 NÚCLEO

**Ligaduras integrales (problemas isoperimétricos).** Hacer $J[y]=\int f\,dx$ estacionario entre las curvas con $K[y]=\int g\,dx=\ell$ fijo. Como en la
[U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb), se introduce un multiplicador **constante** $\lambda$ y se aplica Euler a

$$
f-\lambda g ,
$$

y después se fija $\lambda$ con la condición $K=\ell$. Así se resuelven la catenaria (energía potencial mínima con longitud fija) y el problema de Dido (área máxima con
perímetro fijo) en la [U08](u08-problemas-variacionales.ipynb).

**Ligaduras puntuales.** Si se pide $g(y_1,y_2,x)=0$ en cada $x$ (por ejemplo, la curva debe estar sobre una superficie), el multiplicador es una **función** $\lambda(x)$, como en la
[U04](u04-multiplicadores-disipacion.ipynb), donde $\lambda(t)$ era la fuerza de ligadura. Así se tratan las geodésicas sobre una superficie.

### Ejemplo 4 (una ligadura integral)

Minimizar $\int_0^1y'^2\,dx$ con $y(0)=y(1)=0$ y área fija bajo la curva, $\int_0^1y\,dx=A$. Con $f-\lambda g=y'^2-\lambda y$, Euler da $-\lambda-2y''=0$: $y''=-\frac\lambda2$, una parábola. Con los extremos,
$y=\frac\lambda4x(1-x)$, y el área es $\frac\lambda{24}=A$, así que $\lambda=24A$ e $y=6A\,x(1-x)$. Una cuerda tensa con carga uniforme toma esta forma.

## 6. Simulación: estacionario no siempre es mínimo · 🟢 NÚCLEO

Para tres funcionales, la extremal exacta (en negro) y una curva vecina $y+\varepsilon\eta$ con $\eta=\sin\frac{k\pi x}{x_2}$, que se anula en los extremos. A la derecha, $J[y+\varepsilon\eta]$ como función de $\varepsilon$:
siempre tiene pendiente cero en $\varepsilon=0$ (eso es $\delta J=0$), pero puede ser un mínimo o un máximo según la dirección $\eta$.

```{code-cell}
:tags: [hide-input]
CASOS = {
    "∫(y'² + y²) dx en [0, 1]": (1.0, lambda x: np.sinh(x) / np.sinh(1), lambda y, yp: yp**2 + y**2),
    "longitud ∫√(1 + y'²) dx en [0, 1]": (1.0, lambda x: x, lambda y, yp: np.sqrt(1 + yp**2)),
    "∫(y'² − y²) dx en [0, 4]": (4.0, lambda x: np.sin(x) / np.sin(4), lambda y, yp: yp**2 - y**2),
}

def J_de(caso, eps, k):
    x2, y0, f = CASOS[caso]
    x = np.linspace(0, x2, 2001)
    y = y0(x) + eps * np.sin(k * np.pi * x / x2)
    yp = np.gradient(y, x)
    integrar = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
    return x, y, integrar(f(y, yp), x)

def dibujar_variacion(caso="∫(y'² + y²) dx en [0, 1]", k=1, eps=0.3):
    x2, y0, f = CASOS[caso]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.4))
    x, y, J = J_de(caso, eps, k)
    a1.plot(x, y0(x), "k", lw=2.2, label="extremal (ecuación de Euler)")
    a1.plot(x, y, "C0", lw=1.8, label=f"y + εη con k = {k}, ε = {eps:.2f}")
    a1.plot([0, x2], [y0(0), y0(x2)], "o", color="C3", ms=7, label="extremos fijos")
    a1.set_xlabel("x"); a1.set_ylabel("y"); a1.legend(fontsize=8, loc="best"); a1.set_title(caso, fontsize=10)
    es = np.linspace(-0.6, 0.6, 121)
    Js = np.array([J_de(caso, e, k)[2] for e in es])
    J0 = J_de(caso, 0.0, k)[2]
    a2.plot(es, Js, "C0", lw=2)
    a2.plot(eps, J, "o", color="C0", ms=8)
    a2.plot(0, J0, "s", color="k", ms=7, label=f"extremal: J = {J0:.3f}")
    a2.axvline(0, color="0.6", lw=1, ls=":")
    tipo = "mínimo" if Js[0] > J0 and Js[-1] > J0 else "máximo"
    a2.set_xlabel("ε"); a2.set_ylabel("J[y + εη]"); a2.legend(fontsize=8, loc="best")
    a2.set_title(f"en la dirección k = {k}, ε = 0 es un {tipo}   (J actual = {J:.3f})", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_variacion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_variacion, caso=Dropdown(options=list(CASOS), value="∫(y'² + y²) dx en [0, 1]", description="funcional"),
         k=IntSlider(min=1, max=4, value=1, description="k"),
         eps=FloatSlider(min=-0.6, max=0.6, step=0.02, value=0.3, description="ε"));
```

**Para explorar:**

1. En los dos primeros funcionales, cualquier $k$ da una parábola con mínimo en $\varepsilon=0$: la extremal es un mínimo de verdad. La longitud mínima es $\sqrt2\approx1.414$.
2. En el tercero, con $k=1$ la curva $J(\varepsilon)$ tiene un **máximo** en $\varepsilon=0$, y con $k=2$ un mínimo: la extremal $y=\frac{\sin x}{\sin4}$ es un **punto de silla** del funcional.
3. Fíjate en que, en todos los casos, la pendiente en $\varepsilon=0$ es cero: la ecuación de Euler solo garantiza eso.

## 7. ¿Mínimo o punto de silla? · 🔵 PROFUNDIZACIÓN

La segunda derivada en $\varepsilon$ es la **segunda variación**: $\delta^2J=\int\left(f_{yy}\eta^2+2f_{yy'}\eta\eta'+f_{y'y'}\eta'^2\right)dx$. Dos criterios clásicos:

- **Condición de Legendre** (necesaria para un mínimo): $\frac{\partial^2f}{\partial y'^2}\geq0$ a lo largo de la extremal. Las $\eta$ que oscilan rápido tienen $\eta'$ enorme y dominan el término con
  $f_{y'y'}$. Por eso en la simulación, con $k$ grande, siempre aparece un mínimo.
- **Condición de Jacobi**: aunque se cumpla Legendre, si el intervalo es demasiado largo la extremal deja de ser mínimo. Para $f=y'^2-y^2$, con $\eta=\sin\frac{\pi x}{L}$,
  $\delta^2J\propto\frac{\pi^2}{L^2}-1$, que es negativo si $L>\pi$. El punto $x=\pi$ es el **punto conjugado** de $x=0$: las extremales que salen de $(0,0)$ ($y=c\sin x$) se vuelven a juntar allí.

En mecánica esto dice que la acción de la [U09](u09-hamilton-legendre.ipynb) es mínima solo para tiempos cortos; en general es solo estacionaria. Por eso el nombre correcto es
"principio de acción **estacionaria**".

## Ejercicios

**1 ★.** Halla la extremal de $J=\int_0^1\left(y'^2+2xy\right)dx$ con $y(0)=0$, $y(1)=1$.

<details>
<summary>Solución completa</summary>

$\frac{\partial f}{\partial y}=2x$, $\frac{\partial f}{\partial y'}=2y'$: $2x-2y''=0$, $y''=x$, $y=\frac{x^3}6+ax+b$. Con los extremos, $b=0$ y $a=\frac56$: $y=\frac{x^3}6+\frac{5x}6$.

</details>

**2 ★.** Halla la extremal de $J=\int_1^e x\,y'^2\,dx$ con $y(1)=0$, $y(e)=1$.

<details>
<summary>Solución completa</summary>

$f$ no depende de $y$: $2xy'=C$, así que $y=\frac C2\ln x+D$. Con los extremos, $D=0$ y $\frac C2=1$: $y=\ln x$.

</details>

**3 ★★.** Un rayo de luz entra con ángulo $30°$ (respecto a la normal) desde un medio con $n=1$ a una región donde $n(x)$ crece hasta $1.5$. ¿Con qué ángulo sale en la región de
$n=1.5$? ¿Y si $n$ bajara hasta $0.4$?

<details>
<summary>Solución completa</summary>

$n\sin\alpha=1\cdot\sin30°=0.5$. Con $n=1.5$: $\sin\alpha=\frac13$, $\alpha\approx19.5°$. Con $n=0.4$ haría falta $\sin\alpha=1.25$: imposible. El rayo se curva hasta volverse paralelo a las capas
(donde $n=0.5$) y regresa: **reflexión total**, la misma razón por la que se ven espejismos en una carretera caliente.

</details>

**4 ★★.** Comprueba la identidad de Beltrami en el ejemplo 1, que **no** depende de $x$: con $f=y'^2+y^2$, calcula $f-y'f_{y'}$ sobre $y=\frac{\sinh x}{\sinh1}$.

<details>
<summary>Solución completa</summary>

$f-y'f_{y'}=y^2-y'^2=\frac{\sinh^2x-\cosh^2x}{\sinh^21}=-\frac1{\sinh^21}$: constante ✓.

</details>

**5 ★★.** Para $f=y'^2-y^2$ en $[0,L]$ con $y(0)=0$ e $y(L)=1$, halla la extremal. ¿Qué pasa si $L=\pi$?

<details>
<summary>Solución completa</summary>

$y''+y=0$, $y=a\sin x+b\cos x$; $b=0$ y $a=\frac1{\sin L}$. Si $L=\pi$, $\sin L=0$ y no hay extremal con esos extremos: todas las curvas $c\sin x$ salen de $(0,0)$ y vuelven a
$(\pi,0)$, nunca a $(\pi,1)$. Es el punto conjugado de la sección 7.

</details>

**6 ★★.** Con dos funciones: $f=\frac12\left(y_1'^2+y_2'^2\right)+y_1y_2$. Escribe las dos ecuaciones de Euler y desacóplalas.

<details>
<summary>Solución completa</summary>

$y_2-y_1''=0$ y $y_1-y_2''=0$. Con $u=y_1+y_2$ y $v=y_1-y_2$: $u''=u$ y $v''=-v$. Son los "modos normales" del funcional, como en la U03 de Oscilaciones.

</details>

**7 ★★.** Con el método del multiplicador, minimiza $\int_0^1y'^2\,dx$ con $y(0)=0$, $y(1)=0$ y $\int_0^1y\,dx=\frac12$. ¿Cuánto vale el mínimo?

<details>
<summary>Solución completa</summary>

Del ejemplo 4 con $A=\frac12$: $y=3x(1-x)$, $y'=3-6x$, y $\int_0^1(3-6x)^2dx=9-18+12=3$.

</details>

**8 ★★ ⏭️** *(la recta, en paramétricas).* Con $J=\int_0^1\sqrt{\dot x^2+\dot y^2}\,dt$ y dos funciones $x(t)$, $y(t)$, muestra que las ecuaciones de Euler dicen que el vector tangente unitario es
constante.

<details>
<summary>Solución completa</summary>

$f$ no depende ni de $x$ ni de $y$: $\frac{\dot x}{\sqrt{\dot x^2+\dot y^2}}=C_1$ y $\frac{\dot y}{\sqrt{\dot x^2+\dot y^2}}=C_2$. Ese es el vector tangente unitario, constante: la curva es una recta. (La parametrización
queda libre: cualquier $t$ sirve, porque $J$ no cambia al reparametrizar.)

</details>

**9 ★★★.** **Las parábolas de los proyectiles.** El principio de Maupertuis dice que la trayectoria de una partícula con energía $E$ hace estacionario $\int\sqrt{E-V}\,ds$. Con $V=-mgy$ ($y$
hacia abajo) y $E=0$ (eligiendo el cero de altura), $f=\sqrt{y\,(1+y'^2)}$. Con Beltrami, muestra que las extremales son parábolas.

<details>
<summary>Pista 1</summary>

$f-y'f_{y'}=\frac{\sqrt y}{\sqrt{1+y'^2}}=C$. Despeja $y'$ y separa variables.

</details>

<details>
<summary>Solución completa</summary>

$1+y'^2=\frac y{C^2}$, así que $y'=\frac{\sqrt{y-C^2}}C$. Separando, $\frac{C\,dy}{\sqrt{y-C^2}}=dx$, es decir $2C\sqrt{y-C^2}=x-a$, o $y=C^2+\frac{(x-a)^2}{4C^2}$: una parábola que abre hacia
abajo (porque $y$ crece hacia abajo), con vértice a la altura donde la energía cinética es mínima.

</details>

**10 ★★★.** **Un problema de valores propios.** Minimiza $\int_0^1y'^2\,dx$ entre las funciones con $y(0)=y(1)=0$ y $\int_0^1y^2\,dx=1$.

<details>
<summary>Pista 1</summary>

Con $f-\lambda g=y'^2-\lambda y^2$, Euler da $y''+\lambda y=0$. ¿Para qué $\lambda$ hay soluciones no nulas que se anulen en $0$ y en $1$?

</details>

<details>
<summary>Solución completa</summary>

Solo para $\lambda_n=n^2\pi^2$, con $y_n=\sqrt2\sin n\pi x$ (normalizadas). Para ellas, integrando por partes, $\int y'^2=\lambda\int y^2=\lambda_n$. El mínimo es $\pi^2$, con $n=1$. Es la ecuación de los modos de
una cuerda (las formas de la [U07 de Oscilaciones](../oscilaciones/u07-limite-continuo.ipynb)) y la de una partícula cuántica en una caja: el estado de menor energía es el que menos se curva.

</details>

## Errores comunes

- **Olvidar que $\frac{d}{dx}$ es total.** En $\frac{d}{dx}\frac{\partial f}{\partial y'}$ hay que derivar también lo que depende de $x$ a través de $y$ e $y'$: sale $y''$.
- **Usar Beltrami cuando $f$ depende de $x$.** La identidad solo vale si $\frac{\partial f}{\partial x}=0$.
- **Creer que la extremal es un mínimo.** Euler solo garantiza que la primera variación es cero; puede ser un máximo o un punto de silla.
- **Tratar el multiplicador de una ligadura integral como función.** Con $\int g\,dx=\ell$, $\lambda$ es una constante; con una ligadura en cada punto, $\lambda(x)$ es una función.
- **Dejar términos de borde.** Si los extremos no están fijos, el término $\left[\frac{\partial f}{\partial y'}\eta\right]$ no se anula y aparecen condiciones de frontera naturales.

## Quiz

```{quiz} U07 · Cálculo variacional
? La ecuación de Euler para $J=\int f(y,y',x)\,dx$ es
- [x] $\frac{\partial f}{\partial y}-\frac{d}{dx}\frac{\partial f}{\partial y'}=0$
- [ ] $\frac{\partial f}{\partial y}+\frac{\partial f}{\partial y'}=0$ :: Falta la derivada total en $x$ que sale de integrar por partes.
- [ ] $\frac{d}{dx}\frac{\partial f}{\partial y}=\frac{\partial f}{\partial y'}$ :: Las derivadas están cambiadas de lugar.
> Sale de $\delta J=\int\left(f_y-\frac d{dx}f_{y'}\right)\eta\,dx=0$ para toda $\eta$.

? ¿Por qué el término de borde $\left[f_{y'}\eta\right]_{x_1}^{x_2}$ se anula?
- [x] Porque las curvas comparadas tienen los mismos extremos, así que $\eta(x_1)=\eta(x_2)=0$
- [ ] Porque $f_{y'}$ vale cero en los extremos :: No tiene por qué.
- [ ] Porque $\eta$ es pequeña :: Es pequeña en todas partes; en los extremos es exactamente cero.
> Con extremos libres aparecen condiciones de frontera naturales.

? Si $f$ no depende de $x$, se conserva
- [x] $f-y'f_{y'}$
- [ ] $f_{y'}$ :: Esa se conserva si $f$ no depende de $y$.
- [ ] $f$ :: No; lo que se conserva es la combinación de Beltrami.
> Es la identidad de Beltrami, análoga a la función energía.

? Para $J=\int_0^1(y'^2+y^2)\,dx$ con $y(0)=0$ e $y(1)=1$, ¿cuánto vale $J$ en la extremal (con 3 decimales)?
= 1.313 ~ 0.002 | $\coth1\approx1.313$
> $J=\coth1$.

? Un rayo pasa de $n=1$ (con ángulo $\sin\alpha=0.6$) a una zona con $n=1.2$. ¿Cuánto vale $\sin\alpha$ allá?
= 0.5 ~ 0.005
> $n\sin\alpha=0.6$, así que $\sin\alpha=0.5$.

? En un problema isoperimétrico (con $\int g\,dx$ fijo), el multiplicador $\lambda$ es
- [x] una constante
- [ ] una función de $x$ :: Eso pasa con ligaduras en cada punto, como una curva sobre una superficie.
- [ ] siempre cero :: Si fuera cero, la ligadura no importaría.
> Se aplica Euler a $f-\lambda g$ y $\lambda$ se fija con la condición integral.
```

## Tarjetas de repaso

<details>
<summary>🃏 Funcional y variación</summary>

$J[y]=\int f(y,y',x)\,dx$ con extremos fijos; $y+\varepsilon\eta$, $\eta(x_1)=\eta(x_2)=0$; $\delta J=\frac{d}{d\varepsilon}J\big|_0=\int\left(f_y-\frac d{dx}f_{y'}\right)\eta\,dx$.

</details>

<details>
<summary>🃏 Ecuación de Euler</summary>

$\frac{\partial f}{\partial y}-\frac{d}{dx}\frac{\partial f}{\partial y'}=0$ (lema fundamental). Es Euler-Lagrange con $x\to t$, $f\to L$. Discretizada: $\nabla J=\mathbf 0$.

</details>

<details>
<summary>🃏 Primeras integrales</summary>

Sin $y$: $f_{y'}=C$ (Snell: $n\sin\alpha=C$). Sin $x$: $f-y'f_{y'}=C$ (Beltrami; con $f=\sqrt{1+y'^2}/y$ da semicírculos).

</details>

<details>
<summary>🃏 Ligaduras</summary>

Integral ($\int g=\ell$): Euler para $f-\lambda g$, $\lambda$ constante. Puntual ($g(y_1,y_2,x)=0$): $\lambda(x)$ función. Ejemplo: $\min\int y'^2$ con $\int y=A$ da $y=6Ax(1-x)$.

</details>

<details>
<summary>🃏 Estacionario ≠ mínimo</summary>

Legendre: $f_{y'y'}\geq0$. Jacobi: no pasar un punto conjugado. $f=y'^2-y^2$ en $[0,L]$ es punto de silla si $L>\pi$.

</details>

## Para leer más

- **Goldstein** (en el Drive): el segundo capítulo, en las secciones de **técnicas del cálculo de variaciones** y de **ligaduras en problemas variacionales**.
- **Apostol 2** y **Marsden-Tromba**: las secciones de extremos con restricciones, para el paso de $\nabla f=\lambda\nabla g$ a $f-\lambda g$.
- Lecturas estándar que no tienes: Lanczos, *The Variational Principles of Mechanics*, los capítulos del cálculo de variaciones (la mejor explicación de por qué
  importa que sea estacionario y no mínimo); Gelfand y Fomin, *Calculus of Variations*, para las condiciones de Legendre y Jacobi.
