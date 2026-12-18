# Antes de empezar · Cálculo Integral

**Tiempo estimado:** 2-4 h según el [mini-diagnóstico](diagnostico.ipynb). **Para qué sirve esta página:** entrar a la U1A sin que
nada suene a chino. Aquí están los prerrequisitos (con repasos cortos o enlaces al Módulo 0), el vocabulario y la notación de
las primeras clases, y un quiz de salida para saber si ya puedes empezar.

## 1. Qué vas a ver y por qué · Esencial

Cálculo Diferencial respondía *¿qué tan rápido cambia algo?* Cálculo Integral responde la pregunta inversa: *si sé qué tan rápido
cambia, ¿cuánto se acumuló?* Si conoces la velocidad de un carro en cada instante, la integral te da la distancia recorrida; si
conoces la densidad de una barra en cada punto, te da su masa; si conoces una densidad de probabilidad, te da la probabilidad de
un intervalo.

La idea tiene dos caras que el curso une con el **teorema fundamental del cálculo**: (1) la integral como **suma de muchos pedacitos**
(área bajo una curva, sumas de Riemann) y (2) la integral como **derivar al revés** (primitivas). La primera dice qué significa; la
segunda permite calcularla. Por eso la mitad del curso es aprender a reconocer derivadas al revés (técnicas de integración), y
para eso hay que tener **muy frescas las derivadas**. Un físico usa integrales en todo: trabajo, energía, centros de masa, flujo,
carga, probabilidad.

## 2. Lo que necesitas saber · Esencial

<a id="nivel-derivadas"></a>

### 2.1 Derivadas que hay que reconocer al revés

Integrar es encontrar una función cuya derivada sea la que te dan. Esta tabla debe salir de memoria **en los dos sentidos**:

| $F(x)$ | $F'(x)$ | | $F(x)$ | $F'(x)$ |
|---|---|---|---|---|
| $x^n$ | $nx^{n-1}$ | | $\tan x$ | $\sec^2x$ |
| $e^{ax}$ | $ae^{ax}$ | | $\sec x$ | $\sec x\tan x$ |
| $\ln\lvert x\rvert$ | $\frac1x$ | | $\arcsin x$ | $\frac1{\sqrt{1-x^2}}$ |
| $a^x$ | $a^x\ln a$ | | $\arctan x$ | $\frac1{1+x^2}$ |
| $\sin x$ | $\cos x$ | | $\sinh x$ | $\cosh x$ |
| $\cos x$ | $-\sin x$ | | $\cosh x$ | $\sinh x$ |

Y la **regla de la cadena**: $\frac{d}{dx}f(g(x))=f'(g(x))\,g'(x)$. Al revés, es la sustitución: si ves "una función de $g(x)$ multiplicada por
$g'(x)$", la primitiva es fácil.

**Ejemplo.** ¿De qué es derivada $\frac{2x}{1+x^4}$? Con $u=x^2$, es $\frac{u'}{1+u^2}$, la derivada de $\arctan(x^2)$.

**Ejercicio N1 ★.** ¿De qué función es derivada $3x^2e^{x^3}$? ¿Y $\frac{\cos x}{\sin x}$?

<details>
<summary>Solución completa</summary>

$e^{x^3}$ (cadena con $u=x^3$). $\ln\lvert\sin x\rvert$ (es $\frac{u'}{u}$ con $u=\sin x$).

</details>

**Ejercicio N2 ★★.** Deriva $F(x)=x\arctan x-\frac12\ln(1+x^2)$ y simplifica. ¿Qué te dice el resultado?

<details>
<summary>Pista 1</summary>

Regla del producto en el primer término y de la cadena en el segundo.

</details>

<details>
<summary>Solución completa</summary>

$F'=\arctan x+\frac{x}{1+x^2}-\frac{x}{1+x^2}=\arctan x$. Así que $\int\arctan x\,dx=F(x)+C$: lo vas a deducir con integración por partes en la
[U2A](u2a-sustitucion-partes.ipynb).

</details>

Si fallaste estas, haz el [mini-repaso de derivadas](../modulo0/repasos/derivadas.ipynb) y el de
[funciones elementales](../modulo0/repasos/funciones-elementales.ipynb) (trigonométricas inversas, exp y ln).

<a id="nivel-sumatorias"></a>

### 2.2 Áreas geométricas y sumatorias

Las primeras integrales se calculan **por geometría** (triángulos, rectángulos, trapecios, semicírculos) para entender qué
significa "área con signo". Después llegan las **sumatorias**: $\sum_{k=1}^nf(k)=f(1)+f(2)+\cdots+f(n)$, con tres fórmulas que se usan en
las sumas de Riemann:

$$
\sum_{k=1}^nk=\frac{n(n+1)}{2},\qquad\sum_{k=1}^nk^2=\frac{n(n+1)(2n+1)}{6},\qquad\sum_{k=1}^nc=nc.
$$

Propiedades: la sumatoria es **lineal**, $\sum(af_k+bg_k)=a\sum f_k+b\sum g_k$, y el índice es "mudo" ($\sum_k k^2=\sum_j j^2$).

**Ejemplo.** $\sum_{k=1}^{10}(2k+1)=2\cdot55+10=120$.

**Ejercicio N3 ★.** Calcula por geometría $\int_{-2}^{2}\sqrt{4-x^2}\,dx$ (¿qué curva es?) y $\int_0^3(1+x)\,dx$.

<details>
<summary>Solución completa</summary>

$y=\sqrt{4-x^2}$ es la semicircunferencia superior de radio 2: área $\frac12\pi\cdot4=2\pi$. La segunda es un trapecio de bases 1 y 4 y altura 3:
$\frac{(1+4)}{2}\cdot3=7.5$.

</details>

**Ejercicio N4 ★★.** Calcula $\displaystyle\lim_{n\to\infty}\frac{1}{n^3}\sum_{k=1}^nk^2$. (Es la primera suma de Riemann de la U1A, para $\int_0^1x^2dx$.)

<details>
<summary>Solución completa</summary>

$\frac{n(n+1)(2n+1)}{6n^3}\to\frac{2}{6}=\frac13$ (manda $\frac{2n^3}{6n^3}$). Para los límites al infinito, el
[mini-repaso de límites](../modulo0/repasos/limites.ipynb).

</details>

<a id="nivel-algebra"></a>

### 2.3 Álgebra para las técnicas de integración

Tres trucos algebraicos que la U2 usa sin explicar:

- **División de polinomios.** Si el grado de arriba es $\ge$ que el de abajo, se divide primero: $\frac{x^2+1}{x-1}=x+1+\frac{2}{x-1}$.
- **Completar el cuadrado.** $x^2+4x+13=(x+2)^2+9$. Prepara la sustitución trigonométrica y el $\arctan$: $\int\frac{dx}{(x+2)^2+9}=\frac13\arctan\frac{x+2}{3}$.
- **Separar fracciones.** $\frac{1}{x(x+1)}=\frac1x-\frac{1}{x+1}$ (comprueba sumando). Es la idea de las fracciones parciales.

**Ejercicio N5 ★★.** Divide $\frac{x^3}{x+1}$ y completa el cuadrado en $2x^2-8x+10$.

<details>
<summary>Pista 1</summary>

Para el segundo, saca primero el 2 como factor común.

</details>

<details>
<summary>Solución completa</summary>

$\frac{x^3}{x+1}=x^2-x+1-\frac{1}{x+1}$. $2x^2-8x+10=2(x^2-4x+5)=2\left[(x-2)^2+1\right]$.

</details>

Más en el [mini-repaso de álgebra](../modulo0/repasos/algebra.ipynb).

<a id="nivel-trig"></a>

### 2.4 Identidades trigonométricas y teorema del valor medio

Las integrales trigonométricas (U2B) se resuelven con cuatro identidades: $\sin^2x+\cos^2x=1$, $1+\tan^2x=\sec^2x$,
$\sin^2x=\frac{1-\cos2x}{2}$ y $\cos^2x=\frac{1+\cos2x}{2}$. Repaso completo en el [mini-repaso de trigonometría](../modulo0/repasos/trigonometria.ipynb).

El **teorema del valor medio** (de Diferencial): si $f$ es continua en $[a,b]$ y derivable adentro, hay un $c$ con $f'(c)=\frac{f(b)-f(a)}{b-a}$. Su
consecuencia clave para este curso: **si $F'=G'$ en un intervalo, entonces $F-G$ es constante**. Por eso todas las primitivas de
una función difieren en una constante, el famoso $+C$.

**Ejercicio N6 ★★.** Comprueba que $F(x)=\sin^2x$ y $G(x)=-\frac12\cos2x$ tienen la misma derivada. ¿Cuánto vale $F-G$?

<details>
<summary>Solución completa</summary>

$F'=2\sin x\cos x=\sin2x$ y $G'=\sin2x$. $F-G=\sin^2x+\frac12\cos2x=\sin^2x+\frac12(1-2\sin^2x)=\frac12$: constante, como dice el teorema.

</details>

## Visualización: acumular es integrar

La función $f$ (arriba) y el área acumulada $A(x)=\int_0^xf(t)\,dt$ (abajo). Mueve $x$: la **pendiente** de $A$ en cada punto es la **altura** de $f$
ahí. Esa es la idea del teorema fundamental, que se demuestra en la [U1B](u1b-tfc-numerica.ipynb).

```{code-cell}
:tags: [hide-input]
FUNC_ACUM = {"f(t) = cos t": np.cos, "f(t) = t − 1": lambda t: t - 1,
             "f(t) = e^(−t)": lambda t: np.exp(-t), "f(t) = sen(t²)": lambda t: np.sin(t**2)}

def dibujar_acumulada(funcion="f(t) = cos t", x=2.0):
    f = FUNC_ACUM[funcion]
    t = np.linspace(0, 5, 2001)
    A = np.concatenate([[0], np.cumsum((f(t[1:]) + f(t[:-1])) / 2 * np.diff(t))])
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 6), sharex=True)
    a1.plot(t, f(t), "k", lw=2)
    m = t <= x
    a1.fill_between(t[m], f(t[m]), 0, where=f(t[m]) >= 0, color="C0", alpha=0.3)
    a1.fill_between(t[m], f(t[m]), 0, where=f(t[m]) < 0, color="C3", alpha=0.3)
    a1.axhline(0, color="0.5", lw=0.8); a1.axvline(x, color="C2", ls="--")
    a1.set_ylabel("f(t)"); a1.set_title(f"{funcion}: azul suma, rojo resta", fontsize=10)
    i = np.searchsorted(t, x)
    a2.plot(t, A, "C0", lw=2.5); a2.plot(x, A[i], "o", color="C2", ms=8)
    tt = np.linspace(x - 0.6, x + 0.6, 10)
    a2.plot(tt, A[i] + f(x) * (tt - x), "C2", lw=1.5, label=f"pendiente = f({x:.1f}) = {f(x):.2f}")
    a2.axhline(0, color="0.5", lw=0.8)
    a2.set_xlabel("x"); a2.set_ylabel("A(x)"); a2.legend(fontsize=9)
    a2.set_title(f"A({x:.1f}) = ∫₀^x f(t) dt = {A[i]:.3f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_acumulada()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_acumulada, funcion=Dropdown(options=list(FUNC_ACUM)),
         x=FloatSlider(min=0.1, max=4.9, step=0.1, value=2.0, description="x"));
```

## 3. Glosario de las primeras semanas · Esencial

| Término | Qué significa | Ejemplo |
|---|---|---|
| **primitiva** (antiderivada) | una función $F$ con $F'=f$ | $F=x^3/3$ es primitiva de $x^2$ |
| **integral indefinida** | la familia de todas las primitivas | $\int x^2dx=\frac{x^3}3+C$ |
| **constante de integración** | el $+C$: las primitivas difieren en una constante | $\sin^2x$ y $-\frac12\cos2x$ |
| **problema de valor inicial** | hallar $F$ con $F'=f$ y un valor dado $F(a)$ | $v'=-9.8$, $v(0)=5$ |
| **integrando** | la función que se integra | en $\int_0^1x^2dx$, es $x^2$ |
| **límites de integración** | los extremos $a$ y $b$ de $\int_a^b$ | $0$ y $1$ |
| **partición** | división de $[a,b]$ en subintervalos | $0<0.25<0.5<0.75<1$ |
| **suma de Riemann** | $\sum f(x_k^*)\Delta x$: suma de rectángulos | aproximar un área con 4 barras |
| **punto muestra** $x_k^*$ | dónde se mide la altura de cada rectángulo | izquierda, derecha o punto medio |
| **integral definida** | el límite de las sumas de Riemann | $\int_0^1x^2dx=\frac13$ |
| **área con signo** | lo de abajo del eje cuenta negativo | $\int_0^{2\pi}\sin x\,dx=0$ |
| **integrable** | las sumas de Riemann tienen límite | toda función continua en $[a,b]$ |
| **valor promedio** | $\frac{1}{b-a}\int_a^bf$ | temperatura media de un día |
| **teorema fundamental** | derivar e integrar son inversas | $\frac{d}{dx}\int_a^xf=f(x)$ |
| **regla del trapecio / Simpson** | aproximar la integral con trapecios o parábolas | integrar datos de laboratorio |
| **cambio de variable** | sustitución $u=g(x)$ | $\int2xe^{x^2}dx=e^{x^2}+C$ |
| **integral impropia** | límite infinito o integrando que explota | $\int_1^\infty\frac{dx}{x^2}=1$ |

## 4. Notación que vas a ver · Esencial

| Símbolo | Se lee | Significa |
|---|---|---|
| $\sum_{k=1}^nk^2$ | "suma de $k$ al cuadrado, de $k$ igual a 1 hasta $n$" | $1^2+2^2+\cdots+n^2$ |
| $\Delta x$ | "delta equis" | ancho de cada subintervalo, $\frac{b-a}{n}$ |
| $\int f(x)\,dx$ | "integral de efe de equis de equis" | primitiva general |
| $\int_a^bf(x)\,dx$ | "integral de $a$ a $b$" | número: área con signo |
| $F(x)\Big\rvert_a^b$ o $[F]_a^b$ | "$F$ evaluada de $a$ a $b$" | $F(b)-F(a)$ |
| $dx$ | "diferencial de equis" | indica la variable; en física, "un pedacito de $x$" |
| $\int_a^\infty$ | "integral de $a$ a infinito" | $\lim_{t\to\infty}\int_a^t$ |
| $\ln x$ | "logaritmo natural" | base $e$ (en el curso, $\log$ a veces también es natural) |
| $\arctan x$, $\tan^{-1}x$ | "arco tangente" | inversa de $\tan$; **no** es $\frac1{\tan x}$ |

**Convenciones que confunden:** $\sin^2x=(\sin x)^2$, pero $\sin^{-1}x=\arcsin x$, no $\frac1{\sin x}$. La variable de integración es muda:
$\int_0^1t^2dt=\int_0^1x^2dx$. En $\int_0^xf(t)\,dt$ se usa $t$ adentro porque $x$ ya es el límite.

## 5. Cómo se ven las dos primeras semanas · Esencial

**Temas:** primitivas y la tabla de integrales básicas; problemas de valor inicial (de la aceleración a la posición); notación
sigma; área bajo una curva con rectángulos; sumas de Riemann y su límite; definición de integral definida y sus propiedades.
**Tipo de ejercicio:** mucho cálculo de primitivas "directas", sumas de Riemann con $n$ rectángulos hechas a mano o con fórmula, y
algún problema de "halle la función que cumple...".

**Ejercicio típico de primera semana, resuelto.** *Una partícula tiene aceleración $a(t)=6t-4$ (m/s²), velocidad inicial $v(0)=3$ m/s y
posición inicial $s(0)=0$. Halla $s(t)$.*

1. Primitiva de $a$: $v(t)=3t^2-4t+C_1$. Con $v(0)=3$: $C_1=3$.
2. Primitiva de $v$: $s(t)=t^3-2t^2+3t+C_2$. Con $s(0)=0$: $C_2=0$.
3. Comprobación: $s'=3t^2-4t+3=v$ ✓ y $v'=6t-4=a$ ✓. Respuesta: $s(t)=t^3-2t^2+3t$.

## 6. Quiz de salida: ¿ya puedo empezar la U1A?

```{quiz} Salida · ¿listo para Cálculo Integral?
? ¿Cuál es una primitiva de $\frac{1}{1+x^2}$?
- [x] $\arctan x$
- [ ] $\ln(1+x^2)$ :: Su derivada es $\frac{2x}{1+x^2}$.
- [ ] $\frac{1}{x+\frac{x^3}{3}}$ :: No se integra "arriba y abajo" por separado.
> Es una de las derivadas de la tabla.

? ¿Cuánto vale $\sum_{k=1}^{20}k$?
= 210
> $\frac{20\cdot21}{2}$.

? $x^2-6x+10$ escrito completando el cuadrado es:
- [x] $(x-3)^2+1$
- [ ] $(x-3)^2+10$ :: $(x-3)^2=x^2-6x+9$, así que falta restar 9.
- [ ] $(x-6)^2-26$ :: Se toma la mitad del coeficiente de $x$.
> $x^2-6x+9+1$.

? Si $F'(x)=G'(x)$ para todo $x$ en un intervalo, entonces:
- [x] $F-G$ es constante en ese intervalo
- [ ] $F=G$ :: Pueden diferir en una constante.
- [ ] $F$ y $G$ son lineales :: No hay razón para eso.
> Consecuencia del teorema del valor medio.

? Calcula por geometría $\int_0^4|x-2|\,dx$.
= 4
> Dos triángulos de base 2 y altura 2: $2+2$.
```

Si respondiste bien 4 o 5, empieza la [U1A](u1a-primitivas-riemann.ipynb). Si no, vuelve a la sección que falló.
