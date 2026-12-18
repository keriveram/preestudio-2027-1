# U3A · Área entre curvas y volúmenes

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U1B](u1b-tfc-numerica.ipynb), [U2A](u2a-sustitucion-partes.ipynb).
**Al terminar podrás:** calcular áreas entre curvas (integrando en $x$ o en $y$) y volúmenes
por secciones transversales, discos, arandelas y cascarones cilíndricos, eligiendo el método
que simplifica la cuenta.

## La idea · Esencial

Todas las aplicaciones de la integral siguen la misma receta, la de las sumas de Riemann:

1. **Rebanar** el objeto en pedazos delgados (de grosor $dx$).
2. **Aproximar** cada pedazo por algo cuya medida sepas calcular (un rectángulo, un disco,
   un cilindro hueco).
3. **Sumar** y pasar al **límite**: la suma se vuelve una integral.

Con esa receta se calcula el volumen de una copa, de una lente o de un tanque; en la U3B, la
masa, el centro de masa y el trabajo. Lo único que cambia es la forma del pedazo. Si aprendes a
pensar en el **pedazo típico** (y no a memorizar fórmulas), todas las aplicaciones son el mismo
problema.

## 1. Área entre curvas · Esencial

Si $f(x)\ge g(x)$ en $[a,b]$, el pedazo típico es un rectángulo vertical de altura $f(x)-g(x)$ y
ancho $dx$:

$$
A=\int_a^b\big[f(x)-g(x)\big]\,dx\qquad(\text{arriba menos abajo}).
$$

Si las curvas **se cruzan**, el área es $\int_a^b|f-g|\,dx$: hay que partir el intervalo en los
puntos de corte. Si la región se describe mejor de izquierda a derecha, se usan rectángulos
horizontales: $A=\int_c^d[x_{\text{der}}(y)-x_{\text{izq}}(y)]\,dy$.

### Ejemplo 1

Entre $y=x^2$ y $y=2x$: se cortan en $x^2=2x$, es decir $x=0$ y $x=2$, y en medio $2x\ge x^2$.

$$
A=\int_0^2(2x-x^2)\,dx=\left[x^2-\frac{x^3}3\right]_0^2=4-\frac83=\frac43 .
$$

### Ejemplo 2 (curvas que se cruzan)

Entre $\sin x$ y $\cos x$ en $[0,\frac\pi2]$: se cruzan en $\frac\pi4$.

$$
A=\int_0^{\pi/4}(\cos x-\sin x)\,dx+\int_{\pi/4}^{\pi/2}(\sin x-\cos x)\,dx=(\sqrt2-1)+(\sqrt2-1)=2\sqrt2-2 .
$$

### Ejemplo 3 (mejor en $y$)

Región entre la parábola $x=y^2$ y la recta $y=x-2$ (es decir $x=y+2$). Se cortan en
$y^2=y+2$: $y=-1$ y $y=2$. A la derecha está la recta:

$$
A=\int_{-1}^{2}\big[(y+2)-y^2\big]\,dy=\left[\frac{y^2}2+2y-\frac{y^3}3\right]_{-1}^{2}=\frac{10}{3}+\frac76=\frac92 .
$$

En $x$ habría que partir la región en dos, porque la curva de abajo cambia en $x=1$.

## 2. Volúmenes por secciones transversales · Esencial

Si al cortar un sólido perpendicularmente al eje $x$ la sección tiene área $A(x)$, el pedazo
típico es una lámina de volumen $A(x)\,dx$:

$$
V=\int_a^bA(x)\,dx .
$$

### Ejemplo 4 (pirámide)

Pirámide de base cuadrada de lado $L$ y altura $h$. A una altura $y$ la sección es un cuadrado
de lado $L\left(1-\frac yh\right)$:

$$
V=\int_0^hL^2\left(1-\frac yh\right)^2dy=L^2\cdot\frac h3=\frac{L^2h}{3} .
$$

El famoso "un tercio de base por altura", deducido.

### Ejemplo 5

Un sólido tiene como base el círculo $x^2+y^2\le r^2$ y sus secciones perpendiculares al eje
$x$ son cuadrados. El lado del cuadrado en $x$ es $2\sqrt{r^2-x^2}$:

$$
V=\int_{-r}^{r}4(r^2-x^2)\,dx=\frac{16r^3}{3} .
$$

## 3. Sólidos de revolución: discos y arandelas · Esencial

Al girar la región bajo $y=f(x)$ alrededor del eje $x$, cada sección es un **disco** de radio
$f(x)$. Si entre la región y el eje hay un hueco, es una **arandela** de radio exterior $R(x)$ e
interior $r(x)$:

$$
V=\pi\int_a^bf(x)^2\,dx,\qquad V=\pi\int_a^b\big[R(x)^2-r(x)^2\big]\,dx .
$$

Los radios **siempre se miden desde el eje de giro**.

### Ejemplo 6 (la esfera)

Girar $y=\sqrt{R^2-x^2}$: $V=\pi\int_{-R}^{R}(R^2-x^2)\,dx=\pi\left(2R^3-\frac{2R^3}3\right)=\frac43\pi R^3$.

### Ejemplo 7 (arandelas y otro eje)

Región entre $y=x$ (arriba) y $y=x^2$ (abajo), $0\le x\le1$.
Alrededor del eje $x$: $V=\pi\int_0^1(x^2-x^4)\,dx=\pi\left(\frac13-\frac15\right)=\frac{2\pi}{15}$.
Alrededor de la recta $y=-1$: los radios se miden desde $y=-1$, así que $R=x+1$ y $r=x^2+1$:

$$
V=\pi\int_0^1\big[(x+1)^2-(x^2+1)^2\big]\,dx=\pi\int_0^1(2x-x^2-x^4)\,dx=\pi\left(1-\frac13-\frac15\right)=\frac{7\pi}{15}.
$$

## 4. Cascarones cilíndricos · Esencial

Al girar alrededor del eje $y$ la región bajo $y=f(x)$ (con $0\le a\le x\le b$), un rectángulo
vertical delgado barre un **cilindro hueco** de radio $x$, altura $f(x)$ y grosor $dx$. Si lo
"desenrollas" es casi una lámina de $2\pi x\times f(x)\times dx$:

$$
V=2\pi\int_a^b(\text{radio})(\text{altura})\,dx=2\pi\int_a^bx\,f(x)\,dx .
$$

### Ejemplo 8 (cuándo convienen los cascarones)

Girar alrededor del eje $y$ la región bajo $y=3x-x^2$, $0\le x\le3$. Con discos habría que
despejar $x$ en función de $y$ (dos ramas). Con cascarones es directo:

$$
V=2\pi\int_0^3x(3x-x^2)\,dx=2\pi\left[x^3-\frac{x^4}4\right]_0^3=2\pi\cdot\frac{27}{4}=\frac{27\pi}{2}.
$$

**Regla práctica:** si el rectángulo típico es **perpendicular** al eje de giro, discos o
arandelas; si es **paralelo**, cascarones.

## Simulación: sólidos de revolución

Izquierda: la región y un disco típico. Derecha: el sólido que se forma al girar la región
alrededor del eje $x$ (con el ángulo de giro que elijas, para ver el interior). El título da el
volumen calculado numéricamente con $\pi\int f^2\,dx$ y el valor exacto.

```{code-cell}
:tags: [hide-input]
SOLIDOS = {
    "√x en [0, 4]": (np.sqrt, 0.0, 4.0, 8*np.pi),
    "x² en [0, 1]": (lambda x: x**2, 0.0, 1.0, np.pi/5),
    "sin x en [0, π]": (np.sin, 0.0, np.pi, np.pi**2/2),
    "esfera: √(1 − x²) en [−1, 1]": (lambda x: np.sqrt(np.clip(1 - x**2, 0, None)), -1.0, 1.0, 4*np.pi/3),
}

def dibujar_revolucion(solido="√x en [0, 4]", angulo=270, x_disco=0.6):
    f, a, b, exacto = SOLIDOS[solido]
    xd = a + x_disco*(b - a)
    x = np.linspace(a, b, 400)
    vol = np.pi*np.sum((f(x[1:])**2 + f(x[:-1])**2)/2*np.diff(x))
    fig = plt.figure(figsize=(11, 4.2))
    ax1 = fig.add_subplot(1, 2, 1)
    ax1.plot(x, f(x), "k", lw=2)
    ax1.fill_between(x, f(x), alpha=0.3)
    ax1.plot([xd, xd], [0, f(xd)], "C3", lw=4, label=f"disco típico en x = {xd:.2f}, radio {f(xd):.2f}")
    ax1.set_xlabel("x"); ax1.set_ylabel("y = f(x)"); ax1.legend(fontsize=8, loc="upper left")
    ax1.set_aspect("equal", adjustable="datalim")
    ax2 = fig.add_subplot(1, 2, 2, projection="3d")
    th = np.linspace(0, np.radians(angulo), 60)
    X, TH = np.meshgrid(np.linspace(a, b, 60), th)
    R = f(X)
    ax2.plot_surface(X, R*np.cos(TH), R*np.sin(TH), cmap="viridis", alpha=0.75, linewidth=0)
    t = np.linspace(0, 2*np.pi, 80)
    ax2.plot(np.full_like(t, xd), f(xd)*np.cos(t), f(xd)*np.sin(t), "C3", lw=2.5)
    ax2.set_xlabel("x"); ax2.set_ylabel("y"); ax2.set_zlabel("z")
    ax2.set_title(f"V ≈ {vol:.4f}   (exacto {exacto:.4f})", fontsize=10)
    plt.show()

dibujar_revolucion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_revolucion, solido=list(SOLIDOS), angulo=IntSlider(value=270, min=30, max=360, step=15),
         x_disco=FloatSlider(min=0.02, max=0.98, step=0.02, value=0.6));
```

## 5. Elegir el método · Para profundizar

- **Principio de Cavalieri:** si dos sólidos tienen secciones de igual área a cada altura,
  tienen el mismo volumen (una pila de monedas recta o inclinada). Es la fórmula $V=\int A$.
- Un mismo volumen puede calcularse de dos maneras; hacerlo de las dos es la mejor
  comprobación. Por ejemplo, la región del ejemplo 7 girada alrededor del eje $y$ con
  cascarones da $2\pi\int_0^1x(x-x^2)\,dx=\frac\pi6$, y con arandelas (en $y$, radios $\sqrt y$
  y $y$) da $\pi\int_0^1(y-y^2)\,dy=\frac\pi6$ ✓.
- Para regiones que giran alrededor de una recta $x=c$, el radio del cascarón es $|x-c|$.

## Ejercicios

**1 ★.** Área entre $y=x^2$ y $y=4$.

<details>
<summary>Solución completa</summary>

Se cortan en $x=\pm2$: $\int_{-2}^{2}(4-x^2)\,dx=16-\frac{16}3=\frac{32}{3}$.

</details>

**2 ★ · opcional** *(salta si hiciste el 1 y el ejemplo 1).* Área entre $y=\sqrt x$ y $y=x$.

<details>
<summary>Solución completa</summary>

$\int_0^1(\sqrt x-x)\,dx=\frac23-\frac12=\frac16$.

</details>

**3 ★★.** Área total entre $y=x^3-x$ y el eje $x$, en $[-1,1]$.

<details>
<summary>Pista 1</summary>

La curva está arriba del eje en $(-1,0)$ y abajo en $(0,1)$; por simetría las dos áreas son iguales.

</details>

<details>
<summary>Solución completa</summary>

$\int_{-1}^0(x^3-x)\,dx=\frac14$, así que el área total es $\frac12$. (La integral de $-1$ a $1$
da 0: no es el área.)

</details>

**4 ★★.** Área entre $x=y^2-4$ y $x=2-y$.

<details>
<summary>Pista 1</summary>

Integra en $y$. Los cortes salen de $y^2-4=2-y$.

</details>

<details>
<summary>Solución completa</summary>

$y=-3$ y $y=2$; la recta está a la derecha. $\int_{-3}^{2}(6-y-y^2)\,dy=\frac{22}3+\frac{27}2=\frac{125}{6}$.

</details>

**5 ★★.** Deduce el volumen del cono de radio $r$ y altura $h$ con discos.

<details>
<summary>Pista 1</summary>

Gira la recta $y=\frac rhx$, $0\le x\le h$, alrededor del eje $x$.

</details>

<details>
<summary>Solución completa</summary>

$\pi\int_0^h\frac{r^2}{h^2}x^2\,dx=\frac{\pi r^2h}{3}$.

</details>

**6 ★★ · opcional** *(salta si hiciste el 5).* Volumen al girar $y=\sqrt x$, $0\le x\le4$, alrededor del
eje $x$.

<details>
<summary>Solución completa</summary>

$\pi\int_0^4x\,dx=8\pi$ (compara con la simulación).

</details>

**7 ★★.** Gira alrededor del eje $x$ la región entre $y=\sqrt x$ y $y=x$.

<details>
<summary>Pista 1</summary>

Arandelas: en $[0,1]$, $R=\sqrt x$ y $r=x$.

</details>

<details>
<summary>Solución completa</summary>

$\pi\int_0^1(x-x^2)\,dx=\frac{\pi}{6}$.

</details>

**8 ★★.** Gira alrededor del eje $y$ la región bajo $y=e^{-x^2}$, $0\le x\le1$.

<details>
<summary>Pista 1</summary>

Cascarones: $2\pi\int_0^1x\,e^{-x^2}dx$. Sale por sustitución.

</details>

<details>
<summary>Solución completa</summary>

$2\pi\cdot\frac12\left(1-e^{-1}\right)=\pi\left(1-\frac1e\right)\approx1.99$.

</details>

**9 ★★★.** El toro: gira el círculo $(x-R)^2+y^2\le a^2$ (con $R>a$) alrededor del eje $y$.
Muestra que $V=2\pi^2Ra^2$.

<details>
<summary>Pista 1</summary>

Cascarones: en cada $x$ la altura es $2\sqrt{a^2-(x-R)^2}$.

</details>

<details>
<summary>Pista 2</summary>

Con $u=x-R$: $2\pi\int_{-a}^{a}(u+R)\,2\sqrt{a^2-u^2}\,du$. La parte con $u$ es impar.

</details>

<details>
<summary>Solución completa</summary>

Queda $2\pi R\int_{-a}^{a}2\sqrt{a^2-u^2}\,du=2\pi R\cdot\pi a^2=2\pi^2Ra^2$ (el área del
círculo por la longitud de la circunferencia que recorre su centro: es el teorema de Pappus de
la U3B).

</details>

**10 ★★★.** Un tazón hemisférico de radio $R$ se llena de agua hasta una profundidad $h$.
Muestra que el volumen de agua es $V=\pi h^2\left(R-\frac h3\right)$. ¿Qué da con $h=R$?

<details>
<summary>Pista 1</summary>

Pon el fondo del tazón en $y=0$ y el centro de la esfera en $(0,R)$. ¿Cuál es el radio de la
superficie del agua a una altura $y$?

</details>

<details>
<summary>Pista 2</summary>

$r(y)^2=R^2-(R-y)^2=2Ry-y^2$.

</details>

<details>
<summary>Solución completa</summary>

$V=\pi\int_0^h(2Ry-y^2)\,dy=\pi\left(Rh^2-\frac{h^3}{3}\right)$. Con $h=R$: $\frac23\pi R^3$, media esfera ✓.

</details>

**11 ★★.** *(Tipo parcial: halla el parámetro.)* Halla $m>0$ tal que la región entre la parábola
$y=x^2$ y la recta $y=mx$ tenga área $36$.

<details>
<summary>Pista 1</summary>

Se cortan en $x=0$ y $x=m$. Calcula el área como función de $m$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^m\left(mx-x^2\right)dx=\frac{m^3}2-\frac{m^3}3=\frac{m^3}6=36$, así que $m^3=216$ y $m=6$.

</details>

**12 ★★★.** *(Tipo parcial.)* ¿Qué recta horizontal $y=c$ divide la región entre $y=x^2$ y $y=4$
en dos partes de igual área?

<details>
<summary>Pista 1</summary>

Integra en $y$: a la altura $y$ la región va de $x=-\sqrt y$ a $x=\sqrt y$.

</details>

<details>
<summary>Pista 2</summary>

El área total es $\frac{32}3$ (ejercicio 1). El área bajo $y=c$ es $\int_0^c2\sqrt y\,dy$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^c2\sqrt y\,dy=\frac43c^{3/2}=\frac{16}3$, así que $c^{3/2}=4$ y
$c=4^{2/3}=2\sqrt[3]2\approx2.52$. La recta queda más arriba que la mitad de la altura ($c=2$),
porque la región es más ancha arriba.

</details>

**13 ★★.** *(Tipo parcial: eje desplazado.)* Gira la región bajo $y=x^2$, $0\le x\le1$, alrededor de
la recta vertical $x=2$. Calcula el volumen.

<details>
<summary>Pista 1</summary>

Cascarones: el radio es la distancia a la recta, $2-x$, y la altura $x^2$.

</details>

<details>
<summary>Solución completa</summary>

$V=2\pi\int_0^1(2-x)x^2\,dx=2\pi\left(\frac23-\frac14\right)=\frac{5\pi}6\approx2.62$.
Si hubieras usado $x$ como radio (giro alrededor del eje $y$), habrías obtenido $\frac\pi2$.

</details>

## Errores comunes

- **Integrar $f-g$ cuando las curvas se cruzan:** las partes se cancelan y no da el área. Parte
  en los cortes.
- **Arandelas:** el integrando es $R^2-r^2$, **no** $(R-r)^2$.
- **Radios desde el eje equivocado:** si se gira alrededor de $y=-1$, los radios son
  $f(x)+1$, no $f(x)$.
- **Mezclar variables:** con discos alrededor del eje $y$ todo debe estar en $y$ (radios
  $x(y)$, límites en $y$).

## Quiz

```{quiz} U3A · Áreas y volúmenes
? ¿Cuál es el área entre $y=x$ y $y=x^3$ en $[0,1]$?
= 1/4
> $\int_0^1(x-x^3)\,dx=\frac12-\frac14$.

? Al girar la región entre $y=1$ y $y=x^2$ (con $0\le x\le1$) alrededor del eje $x$, el volumen es:
- [x] $\pi\int_0^1(1-x^4)\,dx$
- [ ] $\pi\int_0^1(1-x^2)^2\,dx$ :: Arandelas: $R^2-r^2$, no $(R-r)^2$.
- [ ] $2\pi\int_0^1x(1-x^2)\,dx$ :: Eso es girar alrededor del eje $y$.
> Arandela con $R=1$, $r=x^2$.

? Volumen al girar $y=x$, $0\le x\le2$, alrededor del eje $x$ (en unidades cúbicas, como número):
= 8*pi/3 | 8π/3
> Es un cono de radio 2 y altura 2: $\pi\int_0^2x^2dx=\frac{8\pi}{3}$.

? Para girar alrededor del eje $y$ la región bajo $y=\sin(x^2)$ en $[0,\sqrt\pi]$, conviene:
- [x] cascarones: $2\pi\int x\sin(x^2)\,dx$, que sale por sustitución.
- [ ] discos en $y$: hay que despejar $x=\sqrt{\arcsin y}$ y hay dos ramas.
> Rectángulos paralelos al eje de giro → cascarones. Resultado: $2\pi$.

? Volumen de la región bajo $y=1-x^2$ ($0\le x\le1$) girada alrededor del eje $y$:
= pi/2 | π/2
> Cascarones: $2\pi\int_0^1x(1-x^2)\,dx=2\pi\cdot\frac14$.
```

## Tarjetas de repaso

<details>
<summary>La receta de todas las aplicaciones</summary>

Rebanar, aproximar el pedazo típico, sumar, pasar al límite (integral).

</details>

<details>
<summary>Área entre curvas</summary>

$\int_a^b(\text{arriba}-\text{abajo})\,dx$ o $\int_c^d(\text{derecha}-\text{izquierda})\,dy$; partir donde se cruzan.

</details>

<details>
<summary>Discos y arandelas</summary>

$V=\pi\int(R^2-r^2)\,dx$, radios medidos desde el eje de giro.

</details>

<details>
<summary>Cascarones</summary>

$V=2\pi\int(\text{radio})(\text{altura})\,dx$; el rectángulo típico es paralelo al eje de giro.

</details>

<details>
<summary>Volumen por secciones</summary>

$V=\int_a^bA(x)\,dx$; ejemplo: pirámide $\frac{L^2h}{3}$.

</details>

## Para leer más

- **Stewart**: en el capítulo de aplicaciones de la integración, **"Áreas entre curvas"**,
  **"Volúmenes"** (secciones, discos y arandelas) y **"Volúmenes mediante cascarones
  cilíndricos"**.
- **Apostol**, vol. 1: en las aplicaciones de la integración, **el área de una región entre dos
  gráficas** y **los volúmenes de sólidos de revolución** (el método de las secciones).
