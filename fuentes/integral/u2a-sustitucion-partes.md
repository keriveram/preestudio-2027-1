# U2A · Sustitución e integración por partes

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U1B](u1b-tfc-numerica.ipynb),
[regla de la cadena y del producto](../modulo0/repasos/derivadas.ipynb).
**Al terminar podrás:** reconocer cuándo una integral sale por sustitución o por partes,
cambiar los límites en integrales definidas, resolver integrales "cíclicas" y comprobar
cualquier primitiva derivándola.

## La idea · Esencial

Derivar es mecánico: hay reglas para todo. Integrar **no**: es reconocer patrones, y hay
funciones sencillas cuya primitiva no se puede escribir con funciones elementales
($e^{-x^2}$, $\frac{\sin x}{x}$). Cada regla de derivación, leída al revés, da una técnica:

| Regla de derivación | Técnica de integración |
|---|---|
| Regla de la cadena: $\big(F(g(x))\big)'=F'(g(x))\,g'(x)$ | **Sustitución** |
| Regla del producto: $(uv)'=u'v+uv'$ | **Por partes** |

La sustitución es un **cambio de variable**: en física lo haces todo el tiempo cuando cambias de
unidades o mides el tiempo desde otro instante. La integración por partes **pasa la derivada de
un factor al otro**; es la herramienta para productos como $x\,e^{x}$ o $t\,e^{-t/\tau}$, y
reaparece en Oscilaciones (series de Fourier) y en Probabilidad (esperanzas).

## 1. Sustitución · Esencial

$$
\int f\big(g(x)\big)\,g'(x)\,dx=\int f(u)\,du\qquad\text{con }u=g(x),\ du=g'(x)\,dx .
$$

**Receta:**

1. Busca una función "de adentro" $u=g(x)$ **cuya derivada aparezca** (salvo una constante)
   multiplicando.
2. Escribe $du=g'(x)\,dx$ y reemplaza **todo**, incluido el $dx$. Si sobra alguna $x$, la
   sustitución no sirve (o hay que despejar $x$ en términos de $u$).
3. Integra en $u$ y vuelve a $x$.

En una **integral definida** se cambian también los límites:
$\int_a^bf(g(x))g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du$, y ya no hace falta volver a $x$.

### Ejemplo 1

$\displaystyle\int2x\cos(x^2)\,dx$. Con $u=x^2$, $du=2x\,dx$: $\int\cos u\,du=\sin u+C=\sin(x^2)+C$.

### Ejemplo 2 (ajustar la constante)

$\displaystyle\int x^3(x^4+1)^5\,dx$. Con $u=x^4+1$, $du=4x^3\,dx$, es decir $x^3dx=\frac14du$:

$$
\frac14\int u^5\,du=\frac{u^6}{24}+C=\frac{(x^4+1)^6}{24}+C .
$$

### Ejemplo 3

$\displaystyle\int\tan x\,dx=\int\frac{\sin x}{\cos x}\,dx$. Con $u=\cos x$, $du=-\sin x\,dx$:
$-\int\frac{du}{u}=-\ln|\cos x|+C=\ln|\sec x|+C$.

Patrón muy útil: $\displaystyle\int\frac{g'(x)}{g(x)}\,dx=\ln|g(x)|+C$.

### Ejemplo 4 (definida: se cambian los límites)

$\displaystyle\int_0^2x\,e^{-x^2}dx$. Con $u=-x^2$, $du=-2x\,dx$; si $x=0$, $u=0$, y si $x=2$,
$u=-4$:

$$
-\frac12\int_0^{-4}e^{u}\,du=\frac12\int_{-4}^{0}e^u\,du=\frac12\left(1-e^{-4}\right)\approx0.491 .
$$

## Simulación: la sustitución conserva el área

A la izquierda, el área bajo $2x\cos(x^2)$ entre $0$ y $b$. A la derecha, el área bajo $\cos u$
entre $0$ y $b^2$. La sustitución $u=x^2$ **deforma el eje horizontal**: estira y comprime, pero
el área (con signo) es la misma.

```{code-cell}
:tags: [hide-input]
def dibujar_sustitucion(b=1.5):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    x = np.linspace(0, 2.6, 600)
    f = 2*x*np.cos(x**2)
    ax1.plot(x, f, "k", lw=1.5)
    m = x <= b
    ax1.fill_between(x[m], f[m], where=f[m] >= 0, color="C2", alpha=0.4)
    ax1.fill_between(x[m], f[m], where=f[m] < 0, color="C3", alpha=0.4)
    ax1.set_xlabel("x"); ax1.set_ylabel("integrando")
    ax1.set_title(f"∫₀^{b:.2f} 2x cos(x²) dx = {np.sin(b**2):.4f}", fontsize=10)
    u = np.linspace(0, 6.8, 600)
    g = np.cos(u)
    ax2.plot(u, g, "k", lw=1.5)
    m = u <= b**2
    ax2.fill_between(u[m], g[m], where=g[m] >= 0, color="C2", alpha=0.4)
    ax2.fill_between(u[m], g[m], where=g[m] < 0, color="C3", alpha=0.4)
    ax2.set_xlabel("u = x²")
    ax2.set_title(f"∫₀^{b**2:.2f} cos u du = {np.sin(b**2):.4f}", fontsize=10)
    for ax in (ax1, ax2):
        ax.axhline(0, color="0.4", lw=0.8)
    plt.show()

dibujar_sustitucion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_sustitucion, b=FloatSlider(min=0.1, max=2.6, step=0.05, value=1.5));
```

## 2. Integración por partes · Esencial

Integrando la regla del producto, $(uv)'=u'v+uv'$:

$$
\int u\,dv=uv-\int v\,du,\qquad\int_a^bu\,dv=\Big[uv\Big]_a^b-\int_a^bv\,du .
$$

Se elige $u$ (lo que se **deriva**) y $dv$ (lo que se **integra**) para que $\int v\,du$ sea
más fácil que la original. Una heurística para elegir $u$ es **LIATE**: el primero que aparezca
en la lista **L**ogarítmicas, **I**nversas trigonométricas, **A**lgebraicas (potencias de $x$),
**T**rigonométricas, **E**xponenciales. No es una ley, pero casi siempre funciona.

### Ejemplo 5

$\displaystyle\int x\,e^{x}dx$: $u=x$, $dv=e^xdx$, así que $du=dx$, $v=e^x$:
$xe^x-\int e^xdx=e^x(x-1)+C$.

### Ejemplo 6 (el $dv=dx$ escondido)

$\displaystyle\int\ln x\,dx$: $u=\ln x$, $dv=dx$, $du=\frac{dx}{x}$, $v=x$:
$x\ln x-\int x\cdot\frac1x\,dx=x\ln x-x+C$.

### Ejemplo 7 (dos veces; método tabular)

$\displaystyle\int x^2\sin x\,dx$. Cuando $u$ es un polinomio, se deriva hasta llegar a 0
mientras se integra $dv$, y se multiplican en diagonal con signos alternados $+,-,+,\dots$:

| signo | derivadas de $x^2$ | integrales de $\sin x$ |
|---|---|---|
| $+$ | $x^2$ | $-\cos x$ |
| $-$ | $2x$ | $-\sin x$ |
| $+$ | $2$ | $\cos x$ |
| | $0$ | |

$$
\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C .
$$

### Ejemplo 8 (integral cíclica)

$I=\displaystyle\int e^x\sin x\,dx$. Por partes con $u=\sin x$: $I=e^x\sin x-\int e^x\cos x\,dx$.
Otra vez con $u=\cos x$: $\int e^x\cos x\,dx=e^x\cos x+I$. Juntando,
$I=e^x\sin x-e^x\cos x-I$, y **despejando**:

$$
\int e^x\sin x\,dx=\frac{e^x(\sin x-\cos x)}{2}+C .
$$

Esta integral (con $e^{-\gamma t}$) aparece al calcular la energía disipada por un oscilador
amortiguado.

### Ejemplo 9 (definida)

$$
\int_0^1\arctan x\,dx=\Big[x\arctan x\Big]_0^1-\int_0^1\frac{x}{1+x^2}dx
=\frac\pi4-\frac12\ln2\approx0.439 .
$$

(La segunda integral sale por sustitución con $u=1+x^2$.)

> **Conexión con Probabilidad.** El tiempo de vida de un núcleo radiactivo tiene densidad
> $f(t)=\frac1\tau e^{-t/\tau}$ y su vida media es $E[T]=\int_0^\infty t\,\frac1\tau e^{-t/\tau}dt$,
> una integral por partes (ejercicio 10). Es la distribución exponencial de la
> [U06B de Probabilidad](../probabilidad/u06b-modelos-continuos.ipynb).

## Herramienta: comprueba tu primitiva

Derivar tu respuesta es la mejor manera de verificarla. Esta función lo hace numéricamente:
dibuja $f$ y la derivada numérica de tu $F$; si las curvas coinciden, tu primitiva es correcta.
En el modo interactivo (o en Colab), cámbiala por tus propias respuestas de los ejercicios.

```{code-cell}
def comprobar(F, f, a=0.2, b=3.0, titulo=""):
    x = np.linspace(a, b, 400)
    h = 1e-5
    dF = (F(x + h) - F(x - h))/(2*h)       # derivada numérica (diferencia central)
    plt.plot(x, f(x), lw=3, alpha=0.5, label="f(x) (integrando)")
    plt.plot(x, dF, "k--", label="F'(x) (derivada de tu primitiva)")
    plt.xlabel("x"); plt.ylabel("y"); plt.title(titulo); plt.legend(); plt.show()
    print(f"diferencia máxima: {np.max(np.abs(dF - f(x))):.1e}")

comprobar(lambda x: -x**2*np.cos(x) + 2*x*np.sin(x) + 2*np.cos(x),
          lambda x: x**2*np.sin(x), titulo="Ejemplo 7: ∫ x² sin x dx")
```

## 3. Fórmulas de reducción · Para profundizar

Por partes se obtienen fórmulas que bajan un exponente cada vez. Por ejemplo, con $u=\sin^{n-1}x$
y $dv=\sin x\,dx$:

$$
\int\sin^nx\,dx=-\frac1n\sin^{n-1}x\cos x+\frac{n-1}{n}\int\sin^{n-2}x\,dx .
$$

En $[0,\pi/2]$ el primer término se anula y queda $I_n=\frac{n-1}{n}I_{n-2}$, con $I_0=\frac\pi2$ e
$I_1=1$. Así, por ejemplo, $\int_0^{\pi/2}\sin^4x\,dx=\frac34\cdot\frac12\cdot\frac\pi2=\frac{3\pi}{16}$.
De aquí sale el **producto de Wallis** para $\pi$. Otra útil:
$\int x^ne^x\,dx=x^ne^x-n\int x^{n-1}e^x\,dx$.

## Ejercicios

**1 ★.** $\displaystyle\int\frac{3x^2+1}{x^3+x+5}\,dx$

<details>
<summary>Pista 1</summary>

¿Qué es el numerador respecto al denominador?

</details>

<details>
<summary>Solución completa</summary>

El numerador es la derivada del denominador: $\ln|x^3+x+5|+C$.

</details>

**2 ★ · opcional** *(salta si hiciste el ejemplo 2).* $\displaystyle\int\sin x\cos^4x\,dx$

<details>
<summary>Solución completa</summary>

$u=\cos x$, $du=-\sin x\,dx$: $-\int u^4du=-\frac{\cos^5x}{5}+C$.

</details>

**3 ★★.** $\displaystyle\int_1^e\frac{(\ln x)^2}{x}\,dx$

<details>
<summary>Pista 1</summary>

$u=\ln x$. ¿Qué pasa con los límites?

</details>

<details>
<summary>Solución completa</summary>

$u=\ln x$, $du=\frac{dx}{x}$, límites $0$ y $1$: $\int_0^1u^2du=\frac13$.

</details>

**4 ★★.** $\displaystyle\int\frac{x}{\sqrt{x+1}}\,dx$

<details>
<summary>Pista 1</summary>

Con $u=x+1$ sobra una $x$ en el numerador: despéjala, $x=u-1$.

</details>

<details>
<summary>Pista 2</summary>

Queda $\int\frac{u-1}{\sqrt u}du=\int\left(u^{1/2}-u^{-1/2}\right)du$.

</details>

<details>
<summary>Solución completa</summary>

$\frac23(x+1)^{3/2}-2\sqrt{x+1}+C$.

</details>

**5 ★.** $\displaystyle\int x\cos3x\,dx$

<details>
<summary>Pista 1</summary>

LIATE: $u=x$, $dv=\cos3x\,dx$.

</details>

<details>
<summary>Solución completa</summary>

$v=\frac{\sin3x}{3}$: $\frac{x\sin3x}{3}-\int\frac{\sin3x}{3}dx=\frac{x\sin3x}{3}+\frac{\cos3x}{9}+C$.

</details>

**6 ★★.** $\displaystyle\int_0^1x^2e^{-x}\,dx$

<details>
<summary>Pista 1</summary>

Partes dos veces o método tabular con $u=x^2$, $dv=e^{-x}dx$.

</details>

<details>
<summary>Solución completa</summary>

Primitiva: $-e^{-x}(x^2+2x+2)$. Entre 0 y 1: $-5e^{-1}+2=2-\frac5e\approx0.161$.

</details>

**7 ★★ · opcional** *(salta si hiciste el ejemplo 6).* $\displaystyle\int x\ln x\,dx$

<details>
<summary>Solución completa</summary>

$u=\ln x$, $dv=x\,dx$: $\frac{x^2\ln x}{2}-\int\frac x2dx=\frac{x^2\ln x}{2}-\frac{x^2}{4}+C$.

</details>

**8 ★★★.** $\displaystyle\int e^{-t}\cos2t\,dt$ (aparece en el oscilador amortiguado).

<details>
<summary>Pista 1</summary>

Es cíclica como el ejemplo 8: partes dos veces y despeja la integral.

</details>

<details>
<summary>Pista 2</summary>

Con $u=\cos2t$, $dv=e^{-t}dt$: $I=-e^{-t}\cos2t-2\int e^{-t}\sin2t\,dt$. Repite con $u=\sin2t$.

</details>

<details>
<summary>Solución completa</summary>

Queda $I=-e^{-t}\cos2t+2e^{-t}\sin2t-4I$, así que
$I=\frac{e^{-t}(2\sin2t-\cos2t)}{5}+C$. Comprueba derivando (o con `comprobar`).

</details>

**9 ★★★.** $\displaystyle\int e^{\sqrt x}\,dx$

<details>
<summary>Pista 1</summary>

Primero sustitución: $w=\sqrt x$, así que $x=w^2$ y $dx=2w\,dw$.

</details>

<details>
<summary>Pista 2</summary>

Queda $\int2w\,e^w\,dw$: ahora por partes.

</details>

<details>
<summary>Solución completa</summary>

$2e^{w}(w-1)+C=2e^{\sqrt x}\left(\sqrt x-1\right)+C$.

</details>

**10 ★★★.** Calcula $\displaystyle\int_0^{T}\frac{t}{\tau}e^{-t/\tau}dt$ y su límite cuando
$T\to\infty$. Interprétalo: es la vida media de un núcleo radiactivo con constante de tiempo $\tau$.

<details>
<summary>Pista 1</summary>

$u=t$, $dv=\frac1\tau e^{-t/\tau}dt$, así que $v=-e^{-t/\tau}$.

</details>

<details>
<summary>Pista 2</summary>

Para el límite usa que $Te^{-T/\tau}\to0$ (la exponencial gana).

</details>

<details>
<summary>Solución completa</summary>

$\Big[-te^{-t/\tau}\Big]_0^T+\int_0^Te^{-t/\tau}dt=-Te^{-T/\tau}+\tau\left(1-e^{-T/\tau}\right)\xrightarrow[T\to\infty]{}\tau$.
La vida media es $\tau$ (y la semivida es $\tau\ln2$, que es menor).

</details>

**11 ★★.** *(Tipo parcial: función definida por propiedades.)* $f$ es continua, cumple
$f(3x)=5f(x)$ para todo $x$ y $\int_0^1f(x)\,dx=2$. Calcula $\int_0^3f(x)\,dx$ y
$\int_0^{1/3}f(x)\,dx$. No necesitas saber quién es $f$.

<details>
<summary>Pista 1</summary>

En $\int_0^3f(u)\,du$ haz $u=3x$: los límites pasan a $0$ y $1$ y aparece $f(3x)$.

</details>

<details>
<summary>Solución completa</summary>

Con $u=3x$, $du=3\,dx$: $\int_0^3f(u)\,du=3\int_0^1f(3x)\,dx=3\cdot5\int_0^1f(x)\,dx=30$.
Con la misma sustitución en $[0,1]$: $\int_0^1f(u)\,du=3\int_0^{1/3}f(3x)\,dx=15\int_0^{1/3}f(x)\,dx$,
así que $\int_0^{1/3}f=\frac2{15}$.
(Sí existe tal $f$: $f(x)=Cx^p$ con $3^p=5$, o sea $p=\log_35\approx1.465$, y $C=2(p+1)$.)

</details>

**12 ★★★.** (a) Demuestra que si $f$ es continua en $[0,a]$, entonces
$\int_0^af(x)\,dx=\int_0^af(a-x)\,dx$. (b) Úsalo para calcular
$\displaystyle I=\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}\,dx$ sin buscar una primitiva.

<details>
<summary>Pista 1</summary>

(a) Sustitución $u=a-x$. (b) Con $a=\frac\pi2$, $\sin\left(\frac\pi2-x\right)=\cos x$. Escribe
$I$ de las dos maneras y súmalas.

</details>

<details>
<summary>Solución completa</summary>

(a) Con $u=a-x$, $du=-dx$ y los límites se intercambian: $\int_0^af(a-x)\,dx=\int_a^0f(u)(-du)=\int_0^af(u)\,du$.
(b) La propiedad da $I=\int_0^{\pi/2}\frac{\cos x}{\cos x+\sin x}\,dx$. Sumando las dos formas,
$2I=\int_0^{\pi/2}1\,dx=\frac\pi2$, así que $I=\frac\pi4$.

</details>

## Errores comunes

- **No cambiar el $dx$:** en $\int\cos(3x)\,dx$ con $u=3x$, $dx=\frac{du}{3}$, no $du$.
- **Mezclar límites:** en una definida, o cambias los límites a $u$ y no vuelves a $x$, o
  vuelves a $x$ y usas los límites originales. Nunca las dos cosas a medias.
- **Sustituir cuando la derivada no aparece:** $\int\cos(x^2)\,dx$ **no** sale con $u=x^2$
  (falta el $2x$; esa integral no tiene primitiva elemental).
- **Elegir mal $u$ en partes:** en $\int x e^x dx$, con $u=e^x$ y $dv=x\,dx$ la nueva integral
  $\int\frac{x^2}{2}e^x\,dx$ es peor. Si empeora, cambia la elección.

## Quiz

```{quiz} U2A · Sustitución y partes
? Para $\displaystyle\int\frac{e^{x}}{1+e^{x}}\,dx$, la mejor sustitución es:
- [x] $u=1+e^x$
- [ ] $u=e^{-x}$
- [ ] Ninguna: hay que hacer partes. :: El numerador es justo la derivada del denominador.
> Con $u=1+e^x$, $du=e^xdx$ y queda $\ln(1+e^x)+C$.

? Calcula $\displaystyle\int_0^{\pi/2}\cos x\,e^{\sin x}\,dx$.
= e - 1 | e − 1 ≈ 1.718
> $u=\sin x$ va de 0 a 1: $\int_0^1e^udu=e-1$.

? En $\displaystyle\int x^3\ln x\,dx$, según LIATE se toma:
- [x] $u=\ln x$, $dv=x^3dx$
- [ ] $u=x^3$, $dv=\ln x\,dx$ :: Integrar $\ln x$ es más difícil que derivarlo.
> Logarítmica antes que algebraica. Resultado: $\frac{x^4\ln x}{4}-\frac{x^4}{16}+C$.

? Calcula $\displaystyle\int_0^1x\,e^{x}\,dx$.
= 1
> Primitiva $e^x(x-1)$: $0-(-1)=1$.

? ¿Cuál es $\displaystyle\int\frac{\ln x}{x}\,dx$?
- [x] $\dfrac{(\ln x)^2}{2}+C$
- [ ] $\ln(\ln x)+C$ :: Deriva: sale $\frac{1}{x\ln x}$, no $\frac{\ln x}{x}$.
- [ ] $x\ln x-x+C$ :: Esa es $\int\ln x\,dx$.
> $u=\ln x$, $du=\frac{dx}{x}$: $\int u\,du$.
```

## Tarjetas de repaso

<details>
<summary>Sustitución: fórmula y cuándo usarla</summary>

$\int f(g(x))g'(x)\,dx=\int f(u)\,du$. Cuando aparece una función "de adentro" y su derivada
multiplicando.

</details>

<details>
<summary>Sustitución en integrales definidas</summary>

Se cambian los límites: $\int_a^b\to\int_{g(a)}^{g(b)}$, y no se vuelve a $x$.

</details>

<details>
<summary>Por partes y LIATE</summary>

$\int u\,dv=uv-\int v\,du$. $u$ = el primero de Logarítmicas, Inversas trig., Algebraicas,
Trigonométricas, Exponenciales.

</details>

<details>
<summary>$\int\frac{g'}{g}\,dx$ y $\int\tan x\,dx$</summary>

$\ln|g(x)|+C$; $\int\tan x\,dx=\ln|\sec x|+C$.

</details>

<details>
<summary>¿Qué hago con $\int e^{ax}\sin bx\,dx$?</summary>

Partes dos veces hasta que reaparezca la integral original, y se despeja (integral cíclica).

</details>

## Para leer más

- **Stewart**: en el capítulo de integrales, **"La regla de sustitución"**; en el de técnicas de
  integración, **"Integración por partes"** (incluye fórmulas de reducción).
- **Apostol**, vol. 1: en el capítulo de la relación entre integración y derivación, las
  secciones de **integración por sustitución** y **por partes**.
- **Spivak**: el capítulo de **integración en términos elementales** (técnicas y por qué algunas
  integrales no tienen primitiva elemental).
