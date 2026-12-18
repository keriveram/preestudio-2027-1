# U1A · Primitivas, sumatorias y sumas de Riemann

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [derivadas](../modulo0/repasos/derivadas.ipynb),
[límites al infinito](../modulo0/repasos/limites.ipynb).
**Al terminar podrás:** encontrar primitivas de funciones básicas, resolver problemas de valor
inicial (posición a partir de la aceleración), manejar la notación $\sum$ y calcular un área
como límite de sumas de rectángulos.

## La idea · Esencial

Vas en un bus y no ves la carretera, solo el velocímetro. ¿Cuánto avanzaste en una hora? Si la
velocidad fuera constante, $d = v\,t$: el **área del rectángulo** bajo la gráfica de $v(t)$. Si
la velocidad cambia, partes la hora en pedacitos donde $v$ es casi constante, sumas
$v_k\,\Delta t$ en cada uno y, al hacer los pedacitos cada vez más pequeños, obtienes la
distancia exacta: **el área bajo la curva $v(t)$**.

Hay otra forma de llegar a lo mismo: la posición $x(t)$ es una función cuya derivada es $v(t)$.
Así que "deshacer la derivada" también da la distancia.

Esta unidad presenta esas dos ideas por separado:

1. **Primitivas** (deshacer derivadas): dado $f$, encontrar $F$ con $F'=f$.
2. **Sumas de Riemann** (sumar rectángulos): el área como un límite.

En la [U1B](u1b-tfc-numerica.ipynb), el **teorema fundamental del cálculo** muestra que las dos
dan lo mismo.

> **Conexión con Mecánica Newtoniana** (materia previa). En cinemática pasaste de $a(t)$ a
> $v(t)$ y de $v(t)$ a $x(t)$ con fórmulas como $x=x_0+v_0t+\frac12at^2$. Eso era integrar con
> aceleración constante. Aquí lo hacemos para cualquier $a(t)$.

## 1. Primitivas · Esencial

Una **primitiva** (o antiderivada) de $f$ en un intervalo es una función $F$ con $F'(x)=f(x)$.
Si $F$ es una primitiva, también lo es $F+C$ para cualquier constante $C$, y **no hay otras**:
dos funciones con la misma derivada en un intervalo difieren en una constante (consecuencia del
teorema del valor medio). Por eso se escribe

$$
\int f(x)\,dx = F(x) + C \qquad\text{("integral indefinida")}.
$$

Cada fórmula de derivación, leída al revés, da una primitiva:

| $f(x)$ | $\int f(x)\,dx$ | $f(x)$ | $\int f(x)\,dx$ |
|---|---|---|---|
| $x^n$ ($n\neq-1$) | $\dfrac{x^{n+1}}{n+1}+C$ | $\dfrac1x$ | $\ln\lvert x\rvert+C$ |
| $e^{x}$ | $e^{x}+C$ | $e^{kx}$ | $\dfrac{e^{kx}}{k}+C$ |
| $\cos x$ | $\sin x+C$ | $\sin x$ | $-\cos x+C$ |
| $\sec^2x$ | $\tan x+C$ | $\sec x\tan x$ | $\sec x+C$ |
| $\dfrac{1}{1+x^2}$ | $\arctan x+C$ | $\dfrac{1}{\sqrt{1-x^2}}$ | $\arcsin x+C$ |

Y la integral es **lineal**: $\int[af(x)+bg(x)]\,dx = a\int f\,dx+b\int g\,dx$.
**No** hay regla simple para productos ni cocientes: para eso están las técnicas de la U2.

**La regla de oro:** toda primitiva se comprueba derivando.

### Ejemplo 1

$$
\int\left(3x^2-\frac4x+e^{x}\right)dx = x^3-4\ln|x|+e^{x}+C .
$$

Comprobación: $\frac{d}{dx}\left(x^3-4\ln|x|+e^x\right)=3x^2-\frac4x+e^x$ ✓.

### Ejemplo 2 (primero reescribir)

$$
\int\frac{x^2+1}{\sqrt x}\,dx=\int\left(x^{3/2}+x^{-1/2}\right)dx
=\frac{x^{5/2}}{5/2}+\frac{x^{1/2}}{1/2}+C=\frac25x^{5/2}+2\sqrt x+C .
$$

El truco: antes de integrar, **convertir todo en potencias** de $x$.

## 2. Problemas de valor inicial · Esencial

Un problema de valor inicial (PVI) da la derivada y un valor de la función: la condición fija
la constante $C$.

### Ejemplo 3 (lanzamiento vertical)

Una piedra se lanza hacia arriba desde $y_0=2$ m con $v_0=15$ m/s. Con $a(t)=-g$:

$$
v(t)=\int(-g)\,dt=-gt+C_1,\quad v(0)=15\Rightarrow C_1=15 ;
$$

$$
y(t)=\int(15-gt)\,dt=15t-\tfrac12gt^2+C_2,\quad y(0)=2\Rightarrow C_2=2 .
$$

Así $y(t)=2+15t-4.9t^2$: la fórmula de cinemática, deducida.

### Ejemplo 4 (dos condiciones)

Si $f''(x)=6x$, $f'(0)=2$ y $f(0)=1$: $f'(x)=3x^2+C_1$ con $C_1=2$; después
$f(x)=x^3+2x+C_2$ con $C_2=1$. Resultado: $f(x)=x^3+2x+1$.

## 3. Sumatorias · Esencial

$$
\sum_{k=1}^{n}a_k = a_1+a_2+\dots+a_n .
$$

El índice $k$ es "mudo" (da igual llamarlo $i$ o $j$). Propiedades:
$\sum(a_k+b_k)=\sum a_k+\sum b_k$, $\sum c\,a_k=c\sum a_k$ y $\sum_{k=1}^{n}c=nc$
(¡no $c$!). Las tres fórmulas que se usan con las sumas de Riemann:

$$
\sum_{k=1}^{n}k=\frac{n(n+1)}{2},\qquad
\sum_{k=1}^{n}k^2=\frac{n(n+1)(2n+1)}{6},\qquad
\sum_{k=1}^{n}k^3=\left[\frac{n(n+1)}{2}\right]^2 .
$$

La primera tiene una prueba bonita (atribuida a Gauss niño): escribir la suma al derecho y al
revés y sumar, $2S=(1+n)+(2+(n-1))+\dots=n(n+1)$.

### Ejemplo 5

$$
\sum_{k=1}^{n}(3k^2-2k)=3\cdot\frac{n(n+1)(2n+1)}{6}-2\cdot\frac{n(n+1)}2
=\frac{n(n+1)(2n+1)}{2}-n(n+1)=\frac{n(n+1)(2n-1)}{2}.
$$

Comprobación con $n=2$: $(3-2)+(12-4)=9$ y $\frac{2\cdot3\cdot3}{2}=9$ ✓.

## 4. Área y sumas de Riemann · Esencial

Para el área bajo $f\ge0$ en $[a,b]$:

1. Partir $[a,b]$ en $n$ pedazos de ancho $\Delta x=\dfrac{b-a}{n}$, con puntos
   $x_k=a+k\,\Delta x$ ($k=0,\dots,n$).
2. En cada pedazo elegir un punto de muestra $x_k^*$ (extremo izquierdo, derecho o punto medio).
3. Sumar los rectángulos: **suma de Riemann**

$$
S_n=\sum_{k=1}^{n}f(x_k^*)\,\Delta x .
$$

4. El área es $\displaystyle\lim_{n\to\infty}S_n$ (si el límite existe y no depende de cómo se
   eligen los $x_k^*$).

Con extremos derechos ($x_k^*=x_k$) la suma se llama $R_n$; con izquierdos ($x_k^*=x_{k-1}$),
$L_n$; con puntos medios, $M_n$. Si $f$ es **creciente**, $L_n\le\text{área}\le R_n$.

### Ejemplo 6 (el área bajo una parábola, como Arquímedes)

Área bajo $f(x)=x^2$ en $[0,1]$: $\Delta x=\frac1n$, $x_k=\frac kn$ y

$$
R_n=\sum_{k=1}^{n}\left(\frac kn\right)^2\frac1n=\frac{1}{n^3}\sum_{k=1}^{n}k^2
=\frac{n(n+1)(2n+1)}{6n^3}\xrightarrow[n\to\infty]{}\frac{2}{6}=\frac13 .
$$

El área es exactamente $\frac13$. (Con el teorema fundamental, en la U1B, saldrá en una línea:
$\frac{x^3}{3}\big|_0^1$.)

### Ejemplo 7 (distancia a partir de datos)

Un sensor mide la velocidad de un carrito cada 2 s:

| $t$ (s) | 0 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| $v$ (m/s) | 1.0 | 1.8 | 2.4 | 2.8 | 3.0 |

Como $v$ crece: $L_4=2(1.0+1.8+2.4+2.8)=16.0$ m y $R_4=2(1.8+2.4+2.8+3.0)=20.0$ m. La distancia
real está entre 16 y 20 m; el promedio, 18 m, es la **regla del trapecio** (U1B).

## Simulación: sumas de Riemann

Elige la función, el tipo de suma y el número de rectángulos $n$. El título muestra la suma,
el valor exacto y el error.

```{code-cell}
:tags: [hide-input]
import math

FUNCIONES = {
    "x² en [0, 1]": (lambda x: x**2, 0.0, 1.0, 1/3),
    "sin x en [0, π]": (np.sin, 0.0, np.pi, 2.0),
    "exp(−x²) en [0, 2]": (lambda x: np.exp(-x**2), 0.0, 2.0, math.sqrt(math.pi)/2*math.erf(2)),
    "v(t) = 3 + 2t − 0.3t² en [0, 6]": (lambda t: 3 + 2*t - 0.3*t**2, 0.0, 6.0, 32.4),
}

def suma_riemann(f, a, b, n, metodo):
    dx = (b - a)/n
    izq = a + dx*np.arange(n)
    muestra = {"izquierda": izq, "derecha": izq + dx, "punto medio": izq + dx/2}[metodo]
    return izq, muestra, dx, np.sum(f(muestra))*dx

def dibujar_riemann(n=8, metodo="derecha", funcion="x² en [0, 1]"):
    f, a, b, exacto = FUNCIONES[funcion]
    izq, muestra, dx, S = suma_riemann(f, a, b, n, metodo)
    x = np.linspace(a, b, 400)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.bar(izq, f(muestra), width=dx, align="edge", alpha=0.35, edgecolor="C0", label="rectángulos")
    ax.plot(x, f(x), "k", lw=2, label="f(x)")
    ax.plot(muestra, f(muestra), "o", color="C3", ms=4, label="puntos de muestra")
    ax.set_xlabel("x"); ax.set_ylabel("f(x)")
    ax.set_title(f"n = {n}, {metodo}: suma = {S:.5f} | exacto = {exacto:.5f} | error = {S - exacto:+.1e}",
                 fontsize=10)
    ax.legend(loc="best", fontsize=9)
    plt.show()

dibujar_riemann()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_riemann, n=IntSlider(value=8, min=1, max=100),
         metodo=["izquierda", "derecha", "punto medio"], funcion=list(FUNCIONES));
```

**¿Qué tan rápido mejora?** Esta gráfica (en escala logarítmica en ambos ejes) muestra el
error contra $n$.
Las sumas por extremos mejoran como $1/n$ (pendiente $-1$): duplicar $n$ divide el error entre 2.
El punto medio mejora como $1/n^2$ (pendiente $-2$): duplicar $n$ lo divide entre 4.

```{code-cell}
:tags: [hide-input]
f, a, b, exacto = FUNCIONES["x² en [0, 1]"]
ns = np.array([2, 4, 8, 16, 32, 64, 128, 256])
for metodo, marca in [("izquierda", "o-"), ("derecha", "^-"), ("punto medio", "s-")]:
    errores = [abs(suma_riemann(f, a, b, n, metodo)[3] - exacto) for n in ns]
    plt.loglog(ns, errores, marca, label=metodo)
plt.loglog(ns, 0.5/ns, "k:", lw=1, label="referencia ∝ 1/n")
plt.loglog(ns, 0.08/ns**2, "k--", lw=1, label="referencia ∝ 1/n²")
plt.xlabel("número de rectángulos n"); plt.ylabel("|error|")
plt.title("Error de la suma de Riemann para el área bajo x² en [0, 1]")
plt.legend(fontsize=9); plt.show()
```

Curiosidad: si cambias la función por $\sin x$ en $[0,\pi]$, las sumas izquierda y derecha
también mejoran como $1/n^2$. Como $\sin 0=\sin\pi=0$, en ese caso coinciden con la regla del
trapecio, que es de segundo orden (U1B).

## 5. Sumas superiores e inferiores · Para profundizar

¿Y si $f$ no es monótona? En cada pedazo se toma el **ínfimo** $m_k$ y el **supremo** $M_k$ de
$f$, y se forman la suma inferior $s_n=\sum m_k\Delta x$ y la superior $S_n=\sum M_k\Delta x$.
Cualquier suma de Riemann queda entre ellas. Se dice que $f$ es **integrable** si
$\sup s = \inf S$ (sobre todas las particiones). Toda función continua en $[a,b]$ es
integrable, y también las que tienen un número finito de saltos. Una función que *no* lo es: la
de Dirichlet, $f=1$ en los racionales y $0$ en los irracionales (cada $s_n=0$ y cada $S_n=b-a$).

Así define la integral Spivak, y Apostol lo hace con funciones escalonadas. En el curso
probablemente solo se mencione; lo importante es la idea: **la integral es el número que queda
atrapado entre aproximaciones por abajo y por arriba**.

## Ejercicios

**1 ★.** Calcula $\displaystyle\int\left(4x^3-2\sqrt x+\frac{1}{x^2}\right)dx$.

<details>
<summary>Pista 1</summary>

Escribe $\sqrt x=x^{1/2}$ y $\frac{1}{x^2}=x^{-2}$.

</details>

<details>
<summary>Solución completa</summary>

$x^4-\frac43x^{3/2}-\frac1x+C$. Derivando: $4x^3-2x^{1/2}+x^{-2}$ ✓.

</details>

**2 ★ · opcional** *(salta si hiciste el 1: misma técnica).* Calcula
$\displaystyle\int\left(2\cos t-3\sin t+\sec^2t\right)dt$.

<details>
<summary>Solución completa</summary>

$2\sin t+3\cos t+\tan t+C$.

</details>

**3 ★★.** Una partícula tiene aceleración $a(t)=6t-4$ (m/s²), $v(0)=3$ m/s y $x(0)=0$.
¿Dónde está en $t=2$ s?

<details>
<summary>Pista 1</summary>

Integra dos veces: primero $v(t)$ con la condición $v(0)=3$, después $x(t)$.

</details>

<details>
<summary>Pista 2</summary>

$v(t)=3t^2-4t+3$.

</details>

<details>
<summary>Solución completa</summary>

$x(t)=t^3-2t^2+3t$ (la constante es 0 porque $x(0)=0$), así que $x(2)=8-8+6=6$ m.

</details>

**4 ★★.** Encuentra una fórmula para $\displaystyle\sum_{k=1}^{n}k(k+2)$ y úsala para $n=20$.

<details>
<summary>Pista 1</summary>

$k(k+2)=k^2+2k$: usa las fórmulas de $\sum k^2$ y $\sum k$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{n(n+1)(2n+1)}{6}+n(n+1)=\frac{n(n+1)(2n+7)}{6}$. Con $n=20$: $\frac{20\cdot21\cdot47}{6}=3290$.

</details>

**5 ★★.** Calcula el área bajo $f(x)=2x+1$ en $[0,2]$ como límite de $R_n$. Comprueba con
geometría (es un trapecio).

<details>
<summary>Pista 1</summary>

$\Delta x=\frac2n$ y $x_k=\frac{2k}{n}$, así que $f(x_k)=\frac{4k}{n}+1$.

</details>

<details>
<summary>Pista 2</summary>

$R_n=\frac{8}{n^2}\sum k+\frac2n\sum 1$.

</details>

<details>
<summary>Solución completa</summary>

$R_n=\frac{8}{n^2}\cdot\frac{n(n+1)}{2}+2=\frac{4(n+1)}{n}+2\to6$. Trapecio con lados paralelos
$f(0)=1$ y $f(2)=5$, ancho 2: $\frac{1+5}{2}\cdot2=6$ ✓.

</details>

**6 ★★ · opcional** *(salta si hiciste el 5 y el ejemplo 6).* Muestra que el área bajo $x^3$ en
$[0,1]$ es $\frac14$.

<details>
<summary>Solución completa</summary>

$R_n=\frac{1}{n^4}\sum k^3=\frac{1}{n^4}\cdot\frac{n^2(n+1)^2}{4}\to\frac14$.

</details>

**7 ★★★.** ¿Qué área representa $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n}\frac1n\sqrt{1+\frac kn}$?
(Indica la función y el intervalo.)

<details>
<summary>Pista 1</summary>

Compara con $\sum f(x_k)\Delta x$: ¿qué juega el papel de $\Delta x$?

</details>

<details>
<summary>Pista 2</summary>

Con $\Delta x=\frac1n$, los puntos $x_k=1+\frac kn$ recorren el intervalo $[1,2]$.

</details>

<details>
<summary>Solución completa</summary>

Es el área bajo $f(x)=\sqrt x$ en $[1,2]$ (o, igual de válido, bajo $\sqrt{1+x}$ en $[0,1]$).
Con el teorema fundamental (U1B) vale $\frac23\left(2^{3/2}-1\right)\approx1.219$.

</details>

**8 ★★★.** Un ciclista acelera desde el reposo; su velocidad cada 10 s es:

| $t$ (s) | 0 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|
| $v$ (m/s) | 0 | 4.1 | 7.0 | 8.9 | 10.2 | 11.0 | 11.4 |

(a) Acota la distancia recorrida en el minuto con $L_6$ y $R_6$. (b) Estímala con la suma de
punto medio usando 3 intervalos de 20 s. (c) ¿Qué estimación crees más confiable y por qué?

<details>
<summary>Pista 1</summary>

$L_6$ usa las seis primeras velocidades; $R_6$, las seis últimas. Cada rectángulo mide 10 s de
ancho.

</details>

<details>
<summary>Pista 2</summary>

Para el punto medio con 3 intervalos de 20 s, los centros son $t=10, 30, 50$ s.

</details>

<details>
<summary>Solución completa</summary>

(a) $L_6=10(0+4.1+7.0+8.9+10.2+11.0)=412$ m; $R_6=10(4.1+7.0+8.9+10.2+11.0+11.4)=526$ m. Como
$v$ es creciente, $412\le d\le526$ m.
(b) $M_3=20(4.1+8.9+11.0)=480$ m.
(c) El punto medio (o el promedio de $L_6$ y $R_6$, que da 469 m) es mucho más confiable que
cualquiera de los extremos: sus errores son de orden $1/n^2$ y no $1/n$. La diferencia entre 469
y 480 m da una idea de la incertidumbre.

</details>

## Errores comunes

- **Olvidar la constante $+C$** en la integral indefinida. En un PVI, sin $C$ no hay cómo
  cumplir la condición inicial.
- **Usar $\frac{x^{n+1}}{n+1}$ con $n=-1$.** Daría división por cero: $\int x^{-1}dx=\ln|x|+C$.
- **Integrar productos factor por factor:** $\int x\cos x\,dx\neq\frac{x^2}{2}\sin x$. Deriva
  para ver que no funciona (se necesita integración por partes, U2A).
- **En las sumas de Riemann, olvidar el $a$:** si el intervalo es $[2,5]$, $x_k=2+k\Delta x$,
  no $k\Delta x$. Y $\sum_{k=1}^n 1=n$, no 1.

## Quiz

```{quiz} U1A · Primitivas y sumas de Riemann
? $\displaystyle\int\frac{dx}{x}$ es:
- [x] $\ln|x|+C$
- [ ] $-\dfrac{1}{x^2}+C$ :: Esa es la *derivada* de $1/x$.
- [ ] $\dfrac{x^0}{0}+C$ :: La regla de la potencia no vale para $n=-1$.
- [ ] $\dfrac{1}{2x^2}+C$
> $\frac{d}{dx}\ln|x|=\frac1x$ para $x\neq0$.

? Si $F'(x)=2x$ y $F(1)=5$, ¿cuánto vale $F(3)$?
= 13
> $F(x)=x^2+C$ y $F(1)=1+C=5$, así que $C=4$ y $F(3)=13$.

? ¿Cuánto vale $\displaystyle\sum_{k=1}^{100}k$?
= 5050
> $\frac{100\cdot101}{2}=5050$.

? Para una función **creciente**, la suma de Riemann con extremos izquierdos:
- [x] subestima el área.
- [ ] sobreestima el área. :: En cada pedazo, el extremo izquierdo es donde la función es más baja.
- [ ] da el área exacta para cualquier $n$.
> Cada rectángulo tiene la altura del punto más bajo de su pedazo.

? Calcula $R_4$ (extremos derechos) para $f(x)=x$ en $[0,4]$.
= 10
> $\Delta x=1$ y los puntos son 1, 2, 3, 4: $R_4=1+2+3+4=10$ (el área exacta es 8).

? ¿Cuáles de estas igualdades son siempre ciertas? Marca todas.
- [x] $\int[f(x)+g(x)]\,dx=\int f(x)\,dx+\int g(x)\,dx$
- [x] $\int 5f(x)\,dx=5\int f(x)\,dx$
- [ ] $\int f(x)g(x)\,dx=\left(\int f\,dx\right)\left(\int g\,dx\right)$ :: Prueba con $f=g=1$: $\int1\,dx=x$ pero $x\cdot x\neq x$.
- [ ] $\int\frac{f(x)}{g(x)}dx=\frac{\int f\,dx}{\int g\,dx}$
> La integral es lineal, pero no respeta productos ni cocientes.
```

## Tarjetas de repaso

<details>
<summary>¿Qué es una primitiva y por qué lleva $+C$?</summary>

$F$ con $F'=f$. Dos primitivas en un intervalo difieren en una constante, así que todas son
$F+C$.

</details>

<details>
<summary>$\int x^n\,dx$ y $\int\frac{dx}{x}$</summary>

$\frac{x^{n+1}}{n+1}+C$ si $n\neq-1$; $\ln|x|+C$ si $n=-1$.

</details>

<details>
<summary>Las tres sumas que hay que saber</summary>

$\sum k=\frac{n(n+1)}2$, $\sum k^2=\frac{n(n+1)(2n+1)}6$, $\sum k^3=\left[\frac{n(n+1)}2\right]^2$.

</details>

<details>
<summary>Suma de Riemann con extremos derechos</summary>

$R_n=\sum_{k=1}^n f(a+k\Delta x)\,\Delta x$ con $\Delta x=\frac{b-a}{n}$.

</details>

<details>
<summary>¿Qué suma de Riemann es mejor y por qué?</summary>

El punto medio: su error baja como $1/n^2$; el de los extremos, como $1/n$. Si $f$ crece,
$L_n\le$ área $\le R_n$.

</details>

## Para leer más

- **Stewart**, *Cálculo de una variable*: en el capítulo de aplicaciones de la derivada, la
  sección de **antiderivadas**; en el capítulo de integrales, las secciones **"Áreas y
  distancias"** y **"La integral definida"** (incluye las fórmulas de sumatorias).
- **Apostol**, vol. 1: la **introducción histórica** (el método de exhaución de Arquímedes para
  la parábola, igual que el ejemplo 6) y el capítulo de **los conceptos del cálculo integral**
  (funciones escalonadas, integrales superior e inferior).
- **Spivak**, *Calculus*: el capítulo de **integrales** (definición con sumas inferiores y
  superiores; muy riguroso, ideal para la sección para profundizar).
