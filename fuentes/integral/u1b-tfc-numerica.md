# U1B · Integral definida, teorema fundamental e integración numérica

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U1A](u1a-primitivas-riemann.ipynb).
**Al terminar podrás:** calcular integrales definidas con el teorema fundamental, derivar
funciones definidas por integrales, distinguir desplazamiento de distancia, calcular valores
promedio y aproximar integrales con las reglas del trapecio y de Simpson (con cota del error).

## La idea · 🟢 NÚCLEO

Un tanque se llena con un caudal $f(t)$ (litros por minuto) que cambia con el tiempo. Llama
$A(x)$ al volumen que entró entre $t=a$ y $t=x$: es el área bajo $f$ hasta $x$. ¿Qué tan rápido
crece $A$? En un instante pequeño $h$ entra aproximadamente $f(x)\,h$ litros, así que

$$
\frac{A(x+h)-A(x)}{h}\approx f(x)\quad\Longrightarrow\quad A'(x)=f(x).
$$

**La función de área es una primitiva del integrando.** Esa observación, el *teorema
fundamental del cálculo*, junta las dos ideas de la U1A: el área (un límite de sumas difícil de
calcular) se obtiene con una primitiva (que se encuentra derivando al revés). Es probablemente
la idea más útil de todo el cálculo.

Y cuando no hay primitiva con fórmula (como la de $e^{-x^2}$), se usan **métodos numéricos**:
trapecios o parábolas en lugar de rectángulos.

## 1. La integral definida y sus propiedades · 🟢 NÚCLEO

Para $f$ integrable en $[a,b]$,

$$
\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{k=1}^{n}f(x_k^*)\,\Delta x .
$$

Es un **número** (no una función) y representa el **área con signo**: lo que está bajo el eje
$x$ cuenta negativo. La variable $x$ es muda: $\int_a^bf(x)\,dx=\int_a^bf(t)\,dt$.

Propiedades (todas salen de las sumas de Riemann):

1. $\int_a^b[\alpha f+\beta g]=\alpha\int_a^bf+\beta\int_a^bg$ (linealidad).
2. $\int_a^af=0$ y $\int_b^af=-\int_a^bf$ (orientación).
3. $\int_a^bf+\int_b^cf=\int_a^cf$ (aditividad, para cualquier orden de $a,b,c$).
4. Si $f\le g$ en $[a,b]$, entonces $\int_a^bf\le\int_a^bg$. En particular, si
   $m\le f\le M$, entonces $m(b-a)\le\int_a^bf\le M(b-a)$.
5. Si $f$ es impar, $\int_{-a}^{a}f=0$; si es par, $\int_{-a}^{a}f=2\int_0^af$.

### Ejemplo 1 (con geometría)

$\int_{-1}^{2}x\,dx$: un triángulo bajo el eje (área $\frac12$) y otro encima (área $2$). El
resultado es $2-\frac12=\frac32$.
$\int_0^3\sqrt{9-x^2}\,dx$: es un cuarto del círculo de radio 3, así que vale $\frac{9\pi}{4}$.

## 2. Valor promedio y teorema del valor medio · 🟢 NÚCLEO

El **valor promedio** de $f$ en $[a,b]$ es

$$
f_{\text{prom}}=\frac{1}{b-a}\int_a^bf(x)\,dx ,
$$

la altura del rectángulo con la misma área que la región. **Teorema del valor medio para
integrales:** si $f$ es continua, existe $c\in[a,b]$ con $f(c)=f_{\text{prom}}$.

### Ejemplo 2

El promedio de $\sin x$ en $[0,\pi]$ es $\frac1\pi\int_0^\pi\sin x\,dx=\frac{2}{\pi}\approx0.64$.
En física: la velocidad promedio $\frac{1}{t_2-t_1}\int_{t_1}^{t_2}v\,dt=\frac{\Delta x}{\Delta t}$
coincide con la definición de Mecánica.

> 🔗 **Conexión con Probabilidad.** Si $X$ es una variable aleatoria con densidad $f$, la
> probabilidad de que caiga en $[a,b]$ es un área, $P(a\le X\le b)=\int_a^bf(x)\,dx$, y la media
> es un "promedio ponderado" $E[X]=\int x\,f(x)\,dx$. Lo verás en la
> [U05 de Probabilidad](../probabilidad/u05-variables-aleatorias.ipynb).

## 3. El teorema fundamental del cálculo · 🟢 NÚCLEO

Sea $f$ continua en $[a,b]$.

**Parte 1.** La función $A(x)=\displaystyle\int_a^xf(t)\,dt$ es derivable y $A'(x)=f(x)$.
Con la regla de la cadena:

$$
\frac{d}{dx}\int_a^{g(x)}f(t)\,dt=f\big(g(x)\big)\,g'(x).
$$

**Parte 2.** Si $F$ es **cualquier** primitiva de $f$,

$$
\int_a^bf(x)\,dx=F(b)-F(a)=\Big[F(x)\Big]_a^b .
$$

*Por qué la parte 2 sale de la 1:* $A$ y $F$ tienen la misma derivada, así que $A=F+C$. Como
$A(a)=0$, $C=-F(a)$ y $\int_a^bf=A(b)=F(b)-F(a)$.

**Teorema del cambio neto.** La integral de una tasa de cambio es el cambio total:
$\int_a^bF'(x)\,dx=F(b)-F(a)$. Integrar la velocidad da el **desplazamiento**; integrar la
**rapidez** $|v|$ da la **distancia recorrida**.

### Ejemplo 3

$$
\int_0^\pi\sin x\,dx=\Big[-\cos x\Big]_0^\pi=-(-1)-(-1)=2,\qquad
\int_1^e\frac{dx}{x}=\Big[\ln x\Big]_1^e=1 .
$$

### Ejemplo 4 (derivar una integral)

$$
\frac{d}{dx}\int_0^{x^2}\cos(t^2)\,dt=\cos\big((x^2)^2\big)\cdot2x=2x\cos(x^4).
$$

No hace falta (ni se puede, con funciones elementales) calcular la integral.

### Ejemplo 5 (desplazamiento contra distancia)

Una partícula tiene $v(t)=t^2-4t+3=(t-1)(t-3)$ m/s en $0\le t\le3$.
Desplazamiento: $\int_0^3v\,dt=\left[\frac{t^3}{3}-2t^2+3t\right]_0^3=9-18+9=0$ m: vuelve al
punto de partida. Distancia: $v>0$ en $(0,1)$ y $v<0$ en $(1,3)$, así que

$$
\int_0^3|v|\,dt=\int_0^1v\,dt-\int_1^3v\,dt=\frac43-\left(-\frac43\right)=\frac83\ \text{m}.
$$

## Simulación: la función de área $A(x)$

Arriba, el área sombreada bajo $f(t)=\sin t+0.5$ desde 0 hasta $x$ (verde si suma, roja si
resta). Abajo, $A(x)$ y su recta tangente: **la pendiente de la tangente es la altura de $f$ en
$x$**. Ese es el teorema fundamental.

```{code-cell}
:tags: [hide-input]
def dibujar_acumulacion(x=2.0):
    f = lambda t: np.sin(t) + 0.5
    A = lambda t: 1 - np.cos(t) + 0.5*t          # primitiva con A(0) = 0
    t = np.linspace(0, 7, 700)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.5, 6), sharex=True)
    ax1.plot(t, f(t), "k", lw=2, label="f(t) = sin t + 0.5")
    tt = t[t <= x]
    ax1.fill_between(tt, f(tt), where=f(tt) >= 0, color="C2", alpha=0.35)
    ax1.fill_between(tt, f(tt), where=f(tt) < 0, color="C3", alpha=0.35)
    ax1.axhline(0, color="0.4", lw=0.8); ax1.axvline(x, color="C0", ls="--")
    ax1.set_ylabel("f(t)"); ax1.legend(loc="upper right")
    ax2.plot(t, A(t), "C0", lw=2, label="A(x) = área acumulada")
    ax2.plot(t, A(x) + f(x)*(t - x), "C1--", label=f"tangente: pendiente = f(x) = {f(x):.2f}")
    ax2.plot(x, A(x), "o", color="C0")
    ax2.set_ylim(-0.5, 6); ax2.set_xlabel("x"); ax2.set_ylabel("A(x)")
    ax2.legend(loc="upper left", fontsize=9)
    ax1.set_title(f"A({x:.2f}) = {A(x):.3f}")
    plt.show()

dibujar_acumulacion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_acumulacion, x=FloatSlider(min=0.05, max=7.0, step=0.05, value=2.0));
```

Fíjate en que $A$ **decrece** cuando $x$ pasa por la zona donde $f<0$ (entre $\frac{7\pi}{6}$ y
$\frac{11\pi}{6}$): el área con signo resta.

## 4. Integración numérica: trapecio y Simpson · 🟢 NÚCLEO

Muchas integrales no tienen primitiva elemental ($e^{-x^2}$, $\frac{\sin x}{x}$,
$\sqrt{1+x^4}$…) y en el laboratorio la función es una tabla de datos. Con $n$ subintervalos de
ancho $h=\frac{b-a}{n}$ y $f_k=f(a+kh)$:

**Regla del trapecio** (unir los puntos con rectas):

$$
T_n=\frac h2\Big[f_0+2f_1+2f_2+\dots+2f_{n-1}+f_n\Big],\qquad
|E_T|\le\frac{K_2(b-a)^3}{12\,n^2},\quad K_2=\max|f''| .
$$

**Regla de Simpson** ($n$ **par**; unir los puntos de tres en tres con parábolas):

$$
S_n=\frac h3\Big[f_0+4f_1+2f_2+4f_3+\dots+2f_{n-2}+4f_{n-1}+f_n\Big],\qquad
|E_S|\le\frac{K_4(b-a)^5}{180\,n^4},\quad K_4=\max|f^{(4)}| .
$$

Duplicar $n$ divide el error del trapecio entre 4 y el de Simpson entre 16. Simpson es exacta
para polinomios de grado $\le3$ (porque $f^{(4)}=0$).

### Ejemplo 6

$\int_0^1e^{-x^2}dx$ con $n=4$ ($h=0.25$). Los valores son $f_0=1$, $f_1=0.939413$,
$f_2=0.778801$, $f_3=0.569783$, $f_4=0.367879$.

$$
T_4=0.125\,[1+2(0.939413+0.778801+0.569783)+0.367879]=0.742984,
$$

$$
S_4=\tfrac{0.25}{3}\,[1+4(0.939413)+2(0.778801)+4(0.569783)+0.367879]=0.746855 .
$$

El valor exacto es $0.746824\ldots$: el trapecio se equivoca en la tercera cifra y Simpson en
la quinta, con el mismo número de evaluaciones.

## Simulación: trapecios contra parábolas

```{code-cell}
:tags: [hide-input]
def trapecio(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a)/n
    return h*(y[0]/2 + y[1:-1].sum() + y[-1]/2)

def simpson(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a)/n
    return h/3*(y[0] + 4*y[1:-1:2].sum() + 2*y[2:-1:2].sum() + y[-1])

CASOS = {
    "exp(−x²) en [0, 1]": (lambda x: np.exp(-x**2), 0.0, 1.0, 0.7468241328124271),
    "1/x en [1, 2]": (lambda x: 1/x, 1.0, 2.0, np.log(2)),
    "sin(x)/x en [0.001, 3π]": (lambda x: np.sin(x)/x, 1e-3, 3*np.pi, 1.6737617990355178),
}

def dibujar_numerica(n=2, caso="exp(−x²) en [0, 1]"):
    f, a, b, exacto = CASOS[caso]
    xf = np.linspace(a, b, 500)
    x = np.linspace(a, b, n + 1)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    for ax, titulo in [(ax1, "Trapecio"), (ax2, "Simpson")]:
        ax.plot(xf, f(xf), "k", lw=2)
        ax.plot(x, f(x), "o", color="C3")
        ax.set_xlabel("x")
    ax1.fill_between(x, f(x), alpha=0.3, color="C0")
    for k in range(0, n, 2):
        xs = x[k:k + 3]
        c = np.polyfit(xs, f(xs), 2)
        xx = np.linspace(xs[0], xs[-1], 60)
        ax2.fill_between(xx, np.polyval(c, xx), alpha=0.3, color="C1")
    ax1.set_ylabel("f(x)")
    T, S = trapecio(f, a, b, n), simpson(f, a, b, n)
    ax1.set_title(f"T_{n} = {T:.6f} (error {T - exacto:+.1e})", fontsize=10)
    ax2.set_title(f"S_{n} = {S:.6f} (error {S - exacto:+.1e})", fontsize=10)
    plt.show()

dibujar_numerica()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_numerica, n=IntSlider(value=2, min=2, max=20, step=2), caso=list(CASOS));
```

Con solo $n=2$ la parábola de Simpson ya casi no se distingue de la curva. Tabla de errores al
duplicar $n$:

```{code-cell}
f, a, b, exacto = CASOS["exp(−x²) en [0, 1]"]
print("   n    error trapecio    error Simpson")
for n in [2, 4, 8, 16, 32]:
    print(f"{n:4d}   {trapecio(f, a, b, n) - exacto:+.3e}       {simpson(f, a, b, n) - exacto:+.3e}")
```

### Ejemplo 7 (el periodo del péndulo para ángulos grandes)

Para un péndulo que se suelta desde un ángulo $\theta_0$ (sin aproximar $\sin\theta\approx\theta$),
la conservación de la energía lleva a

$$
T=4\sqrt{\frac Lg}\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-k^2\sin^2\varphi}},\qquad k=\sin\frac{\theta_0}{2}.
$$

Esa integral no tiene primitiva elemental. Comparado con el periodo de oscilaciones pequeñas
$T_0=2\pi\sqrt{L/g}$:

```{code-cell}
def periodo_relativo(theta0_grados, n=20):
    k = np.sin(np.radians(theta0_grados)/2)
    integrando = lambda p: 1/np.sqrt(1 - k**2*np.sin(p)**2)
    return 4*simpson(integrando, 0, np.pi/2, n)/(2*np.pi)    # T / T0

for th in [5, 10, 30, 60, 90, 120, 170]:
    print(f"θ0 = {th:3d}°   T/T0 = {periodo_relativo(th):.4f}")
```

A 10° el error de la aproximación de ángulos pequeños es del 0.2 %; a 60°, del 7 %.

> 🔗 **Conexión con Oscilaciones y Ondas.** El péndulo es el primer oscilador de la
> [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb). Allí se usa
> $\sin\theta\approx\theta$; esta integral (calculada con Simpson) dice cuándo esa aproximación
> deja de servir. La integración numérica también resuelve ecuaciones de movimiento que no
> tienen solución con fórmula.

## 5. Por qué funciona el teorema fundamental · 🔵 PROFUNDIZACIÓN

Con $A(x)=\int_a^xf$, por aditividad $A(x+h)-A(x)=\int_x^{x+h}f$. Por el teorema del valor medio
para integrales, esa integral vale $f(c_h)\,h$ para algún $c_h$ entre $x$ y $x+h$. Entonces

$$
\frac{A(x+h)-A(x)}{h}=f(c_h)\xrightarrow[h\to0]{}f(x),
$$

porque $c_h\to x$ y $f$ es continua. **La continuidad es esencial**: si $f$ tiene un salto en
$x$, $A$ tiene ahí una "esquina" y no es derivable.

**¿De dónde sale el $\frac{1}{180}$ de Simpson?** La parábola por tres puntos integra
exactamente polinomios de grado 2, y por simetría también los de grado 3. El primer término que
falla es el de cuarto grado, y su error, sumado sobre los $n/2$ pares de intervalos, da el
$h^4$ de la fórmula. Spivak y Apostol traen las demostraciones completas.

## Ejercicios

**1 ★.** Calcula $\displaystyle\int_1^4\left(2x+\frac{1}{\sqrt x}\right)dx$.

<details>
<summary>Pista 1</summary>

Una primitiva es $x^2+2\sqrt x$.

</details>

<details>
<summary>Solución completa</summary>

$\big[x^2+2\sqrt x\big]_1^4=(16+4)-(1+2)=17$.

</details>

**2 ★ ⏭️** *(salta si hiciste el 1).* Calcula $\displaystyle\int_0^{\pi/4}\sec^2x\,dx$.

<details>
<summary>Solución completa</summary>

$\big[\tan x\big]_0^{\pi/4}=1$.

</details>

**3 ★★.** Calcula $\displaystyle\frac{d}{dx}\int_x^{x^3}\frac{dt}{1+t^4}$.

<details>
<summary>Pista 1</summary>

Parte la integral en $\int_x^0+\int_0^{x^3}=-\int_0^x+\int_0^{x^3}$.

</details>

<details>
<summary>Pista 2</summary>

Aplica el TFC con la regla de la cadena a cada parte.

</details>

<details>
<summary>Solución completa</summary>

$\dfrac{3x^2}{1+x^{12}}-\dfrac{1}{1+x^4}$.

</details>

**4 ★★.** Calcula el valor promedio de $f(x)=x^2$ en $[0,3]$ y encuentra el $c$ del teorema
del valor medio.

<details>
<summary>Solución completa</summary>

$f_{\text{prom}}=\frac13\int_0^3x^2dx=\frac13\cdot9=3$. Entonces $c^2=3$, $c=\sqrt3\approx1.73$.

</details>

**5 ★★.** Con $v(t)=2t-4$ m/s en $0\le t\le5$ s, calcula el desplazamiento y la distancia
recorrida.

<details>
<summary>Pista 1</summary>

$v$ cambia de signo en $t=2$: allí la partícula da la vuelta.

</details>

<details>
<summary>Solución completa</summary>

Desplazamiento: $\big[t^2-4t\big]_0^5=5$ m. Distancia: $\int_0^2(4-2t)\,dt+\int_2^5(2t-4)\,dt=4+9=13$ m.

</details>

**6 ★★.** Aproxima $\ln 2=\int_1^2\frac{dx}{x}$ con $T_4$ y $S_4$, y compara con $\ln2=0.693147$.

<details>
<summary>Pista 1</summary>

$h=0.25$; los valores son $1, 0.8, 0.666667, 0.571429, 0.5$.

</details>

<details>
<summary>Solución completa</summary>

$T_4=0.125\,[1+2(0.8+0.666667+0.571429)+0.5]=0.697024$ (error $3.9\times10^{-3}$).
$S_4=\frac{0.25}{3}\,[1+3.2+1.333333+2.285714+0.5]=0.693254$ (error $1.1\times10^{-4}$).

</details>

**7 ★★★.** ¿Cuántos subintervalos garantizan un error menor que $10^{-4}$ para $\int_1^2\frac{dx}{x}$
con el trapecio? ¿Y con Simpson?

<details>
<summary>Pista 1</summary>

$f''=\frac{2}{x^3}$ y $f^{(4)}=\frac{24}{x^5}$; sus máximos en $[1,2]$ están en $x=1$.

</details>

<details>
<summary>Pista 2</summary>

Trapecio: $\frac{2\cdot1^3}{12n^2}<10^{-4}$. Simpson: $\frac{24\cdot1^5}{180n^4}<10^{-4}$.

</details>

<details>
<summary>Solución completa</summary>

Trapecio: $n^2>1667$, así que $n\ge41$. Simpson: $n^4>1333$, es decir $n>6.04$, y como $n$
debe ser par, $n=8$. (Las cotas son pesimistas: el error real es menor.)

</details>

**8 ★★★.** Usa la función `periodo_relativo` de arriba (o Simpson a mano con $n=2$) para
estimar cuánto más largo es el periodo de un péndulo soltado desde 90° que el de oscilaciones
pequeñas.

<details>
<summary>Pista 1</summary>

$k=\sin45°=\frac{\sqrt2}{2}$, así que $k^2=\frac12$.

</details>

<details>
<summary>Solución completa</summary>

Con Simpson $n=2$ ($h=\pi/4$): el integrando vale $1$, $1/\sqrt{1-\frac12\cdot\frac12}=1.1547$
y $1/\sqrt{1/2}=1.4142$. $S_2=\frac{\pi/4}{3}(1+4\cdot1.1547+1.4142)=1.8410$ y
$T/T_0=\frac{4\cdot1.8410}{2\pi}=1.172$. Con $n=20$ sale $1.1803$: el periodo es **18 % más
largo**.

</details>

**9 ★★.** *(Tipo banco.)* (a) Halla todos los $a>0$ tales que $\int_0^a\left(x^2-2x\right)dx=0$, e
interpreta el resultado con áreas. (b) Sin buscar primitivas, calcula
$\displaystyle\int_{-2}^{2}\left(\sqrt{4-x^2}+x^3\cos x\right)dx$.

<details>
<summary>Pista 1</summary>

(a) Calcula la integral como función de $a$ e iguala a cero. (b) ¿Qué figura dibuja
$y=\sqrt{4-x^2}$? ¿Qué simetría tiene $x^3\cos x$?

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{a^3}3-a^2=a^2\left(\frac a3-1\right)=0$: $a=3$. Entre $0$ y $2$ la parábola está bajo el
eje (área $\frac43$ con signo negativo) y entre $2$ y $3$ está encima (área $\frac43$): se cancelan.
(b) La primera es medio círculo de radio 2: $\frac12\pi\cdot4=2\pi$. La segunda es impar en un
intervalo simétrico: $0$. Total $2\pi$.

</details>

**10 ★★★.** *(Tipo banco: TFC con una función definida por una integral.)* Halla una función
continua $f$ y una constante $c>0$ tales que, para todo $x>0$,

$$
6+\int_c^x\frac{f(t)}{t^2}\,dt=2\sqrt x .
$$

<details>
<summary>Pista 1</summary>

Deriva los dos lados respecto a $x$: el TFC te da $f$.

</details>

<details>
<summary>Pista 2</summary>

Para $c$, pon $x=c$: la integral de $c$ a $c$ vale cero.

</details>

<details>
<summary>Solución completa</summary>

Derivando: $\frac{f(x)}{x^2}=\frac{1}{\sqrt x}$, así que $f(x)=x^{3/2}$. Con $x=c$:
$6=2\sqrt c$, y $c=9$. Comprobación: $\int_9^x t^{-1/2}\,dt=2\sqrt x-6$ ✓.

</details>

## Errores comunes

- **Aplicar el TFC a funciones discontinuas.** $\int_{-1}^{1}\frac{dx}{x^2}\neq\big[-\frac1x\big]_{-1}^{1}=-2$
  (¡una integral de algo positivo no puede ser negativa!). El integrando no está acotado en 0:
  es una integral impropia (U2C) y diverge.
- **Olvidar la regla de la cadena** al derivar $\int_a^{g(x)}f(t)\,dt$: falta el factor $g'(x)$.
- **Confundir desplazamiento con distancia:** la distancia es $\int|v|\,dt$ y hay que partir el
  intervalo donde $v$ cambia de signo.
- **Usar Simpson con $n$ impar** o con los coeficientes mal (el patrón es $1,4,2,4,\dots,2,4,1$).

## Quiz

```{quiz} U1B · Integral definida y teorema fundamental
? Calcula $\displaystyle\int_0^2(3x^2-2x)\,dx$.
= 4
> $\big[x^3-x^2\big]_0^2=8-4=4$.

? Si $G(x)=\displaystyle\int_1^{x}\sqrt{1+t^3}\,dt$, ¿cuánto vale $G'(2)$?
= 3
> Por el TFC parte 1, $G'(x)=\sqrt{1+x^3}$, así que $G'(2)=\sqrt9=3$.

? ¿Cuánto vale $\displaystyle\int_{-2}^{2}x^3\cos x\,dx$?
= 0 ~ 0.001
> El integrando es impar (impar por par) y el intervalo es simétrico.

? Una partícula se mueve con $v(t)=\cos t$ en $[0,\pi]$. Su distancia recorrida es:
- [x] $2$
- [ ] $0$ :: Ese es el desplazamiento; la distancia usa $|v|$.
- [ ] $1$
> $\int_0^{\pi/2}\cos t\,dt+\int_{\pi/2}^{\pi}(-\cos t)\,dt=1+1=2$.

? Si se duplica el número de subintervalos, el error de la regla de Simpson se divide aproximadamente entre:
- [x] 16
- [ ] 4 :: Eso pasa con el trapecio (error $\propto 1/n^2$).
- [ ] 2
> El error de Simpson es proporcional a $1/n^4$.

? ¿Cuál es el valor promedio de $f(x)=6x$ en $[0,2]$?
= 6
> $\frac12\int_0^26x\,dx=\frac12\cdot12=6$.
```

## Tarjetas de repaso

<details>
<summary>🃏 TFC, parte 1</summary>

$\frac{d}{dx}\int_a^{x}f(t)\,dt=f(x)$, y con cadena $\frac{d}{dx}\int_a^{g(x)}f=f(g(x))\,g'(x)$.

</details>

<details>
<summary>🃏 TFC, parte 2</summary>

$\int_a^bf(x)\,dx=F(b)-F(a)$ para cualquier primitiva $F$ ($f$ continua en $[a,b]$).

</details>

<details>
<summary>🃏 Valor promedio</summary>

$f_{\text{prom}}=\frac{1}{b-a}\int_a^bf$, y si $f$ es continua existe $c$ con $f(c)=f_{\text{prom}}$.

</details>

<details>
<summary>🃏 Desplazamiento y distancia</summary>

Desplazamiento $=\int v\,dt$; distancia $=\int|v|\,dt$.

</details>

<details>
<summary>🃏 Trapecio y Simpson</summary>

$T_n=\frac h2[f_0+2f_1+\dots+2f_{n-1}+f_n]$, error $\propto h^2$.
$S_n=\frac h3[f_0+4f_1+2f_2+\dots+4f_{n-1}+f_n]$ ($n$ par), error $\propto h^4$.

</details>

## Para leer más

- **Stewart**: en el capítulo de integrales, **"El teorema fundamental del cálculo"** e
  **"Integrales indefinidas y el teorema del cambio neto"**; en técnicas de integración,
  **"Integración aproximada"** (trapecio, punto medio, Simpson y sus cotas de error); en
  aplicaciones de la integral, **"Valor promedio de una función"**.
- **Apostol**, vol. 1: el capítulo sobre la **relación entre integración y derivación** (primer
  y segundo teoremas fundamentales) y el **teorema del valor medio para integrales**.
- **Spivak**: el capítulo del **teorema fundamental del cálculo** (con las hipótesis precisas).
- Para el péndulo: **Kleppner-Kolenkow**, en el capítulo de oscilaciones (el péndulo y la
  aproximación de ángulos pequeños).
