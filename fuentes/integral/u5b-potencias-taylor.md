# U5B · Series alternantes, series de potencias y Taylor

**Tiempo estimado:** 3.5 h · **Prerrequisitos:** [U5A](u5a-sucesiones-series.ipynb) y el
[repaso de derivadas](../modulo0/repasos/derivadas.ipynb).
**Al terminar podrás:** decidir si una serie alternante converge y acotar su error, distinguir
convergencia absoluta y condicional, hallar el radio e intervalo de convergencia de una serie de
potencias, escribir las series de Taylor de las funciones básicas y usarlas para aproximar,
calcular límites e integrales, y para justificar aproximaciones físicas como $\sin\theta\approx\theta$.

## La idea · Esencial

Cerca de un punto, casi cualquier función suave se parece a un polinomio, y mientras más
términos le pongas, mejor se parece. Por ejemplo, cerca de $x=0$:

$$
\sin x=x-\frac{x^3}{6}+\frac{x^5}{120}-\cdots,\qquad
\cos x=1-\frac{x^2}{2}+\frac{x^4}{24}-\cdots,\qquad
e^x=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\cdots
$$

Esto es lo que hay detrás de casi todas las aproximaciones de la física:

- $\sin\theta\approx\theta$ convierte la ecuación del péndulo en la de un oscilador armónico;
- $\frac{1}{\sqrt{1-v^2/c^2}}\approx1+\frac{v^2}{2c^2}$ hace que la energía relativista contenga a
  $\frac12mv^2$;
- $\frac{GMm}{R+h}\approx\frac{GMm}{R}-mgh$ explica por qué cerca del suelo la energía potencial
  es $mgh$.

Un "polinomio infinito" es una **serie de potencias**, y como toda serie puede converger o no.
Por eso esta unidad empieza con dos herramientas que faltaban: las series alternantes y la
convergencia absoluta.

## 1. Series alternantes · Esencial

Una serie alternante cambia de signo en cada término: $b_1-b_2+b_3-b_4+\cdots$ con $b_n>0$.

> **Criterio de Leibniz.** Si $b_n$ es **decreciente** y $b_n\to0$, entonces
> $\sum(-1)^{n-1}b_n$ converge. Además, el error al cortar en $N$ términos está acotado por el
> primer término que se omite:
> $$|S-S_N|\le b_{N+1}.$$

*Por qué:* las sumas parciales saltan alternadamente hacia arriba y hacia abajo, y cada salto es
más corto que el anterior. Las pares crecen, las impares decrecen y quedan atrapadas una contra
otra; el límite siempre queda entre dos sumas parciales consecutivas.

### Ejemplo 1

$$
1-\frac12+\frac13-\frac14+\cdots=\ln2\approx0.6931 .
$$

Converge por Leibniz (en la sección 4 veremos por qué suma $\ln2$), aunque la armónica sin signos
diverge. ¿Cuántos términos hacen falta para un error menor que $0.001$? Con $b_{N+1}=\frac1{N+1}<0.001$:
unos 1000 términos. Converge, pero lentamente.

## 2. Convergencia absoluta y condicional · Esencial

- $\sum a_n$ es **absolutamente convergente** si $\sum|a_n|$ converge. Entonces $\sum a_n$
  también converge.
- Es **condicionalmente convergente** si converge, pero $\sum|a_n|$ no.

$\sum\frac{(-1)^{n}}{n^2}$ es absolutamente convergente; $\sum\frac{(-1)^{n-1}}n$ es condicional.
Los criterios de la razón y la raíz, cuando dan $L<1$, prueban convergencia **absoluta**.

**Por qué importa la diferencia (para profundizar).** Una serie absolutamente convergente se puede reordenar
como quieras y siempre suma lo mismo. Una condicionalmente convergente **no**: reordenando los
términos de $1-\frac12+\frac13-\cdots$ se puede obtener cualquier número (teorema de Riemann).
Si en un cálculo físico aparece una serie condicional (pasa al sumar la energía de una red
infinita de cargas de signos alternos), el orden de la suma tiene significado físico.

## 3. Series de potencias · Esencial

$$
\sum_{n=0}^\infty c_n(x-a)^n=c_0+c_1(x-a)+c_2(x-a)^2+\cdots
$$

Para cada $x$ es una serie numérica. El resultado clave es que el conjunto de $x$ donde converge
es siempre un **intervalo centrado en $a$**: existe un **radio de convergencia** $R$ (que puede
ser $0$ o $\infty$) tal que

- la serie converge absolutamente si $|x-a|<R$;
- diverge si $|x-a|>R$;
- en los dos **extremos** $x=a\pm R$ puede pasar cualquier cosa: **hay que revisarlos uno por uno**.

$R$ se calcula casi siempre con el criterio de la razón aplicado a $|c_n(x-a)^n|$.

### Ejemplo 2

$\sum_{n=1}^\infty\frac{x^n}{n}$: $\left|\frac{a_{n+1}}{a_n}\right|=\frac{n}{n+1}|x|\to|x|$, así que
$R=1$. Extremos: en $x=1$ queda la armónica (diverge); en $x=-1$ la armónica alternante
(converge). Intervalo: $[-1,1)$.

### Ejemplo 3

- $\sum\frac{x^n}{n!}$: $\left|\frac{a_{n+1}}{a_n}\right|=\frac{|x|}{n+1}\to0<1$ para todo $x$: $R=\infty$.
- $\sum n!\,x^n$: $\left|\frac{a_{n+1}}{a_n}\right|=(n+1)|x|\to\infty$ salvo en $x=0$: $R=0$.

## 4. Derivar e integrar término a término · Esencial

Dentro de su intervalo de convergencia, una serie de potencias se comporta como un polinomio:
**se puede derivar e integrar término a término**, y el radio no cambia (los extremos sí pueden
cambiar). Eso permite fabricar series nuevas a partir de la geométrica

$$
\frac1{1-x}=\sum_{n=0}^\infty x^n,\qquad|x|<1 .
$$

### Ejemplo 4 (tres series de una)

- Cambiando $x$ por $-x$ e integrando de $0$ a $x$:
  $$\ln(1+x)=x-\frac{x^2}2+\frac{x^3}3-\cdots=\sum_{n=1}^\infty\frac{(-1)^{n-1}x^n}{n},$$
  y en $x=1$ (donde todavía converge, por Leibniz) da $\ln2=1-\frac12+\frac13-\cdots$.
- Cambiando $x$ por $-x^2$ e integrando:
  $$\arctan x=x-\frac{x^3}3+\frac{x^5}5-\cdots,$$
  y en $x=1$: $\frac\pi4=1-\frac13+\frac15-\frac17+\cdots$ (serie de Leibniz para $\pi$).
- Derivando: $\frac1{(1-x)^2}=\sum_{n=1}^\infty nx^{n-1}$, que es la cuenta que da la media de la
  distribución geométrica en probabilidad.

## 5. Series de Taylor y Maclaurin · Esencial

Si $f$ es igual a una serie de potencias cerca de $a$, derivando $n$ veces y evaluando en $a$ se
ve que los coeficientes están obligados a ser

$$
c_n=\frac{f^{(n)}(a)}{n!},\qquad f(x)=\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(x-a)^n .
$$

Con $a=0$ se llama serie de **Maclaurin**. Las cinco que hay que saber de memoria:

| Función | Serie | Converge en |
|---|---|---|
| $e^x$ | $\displaystyle\sum_{n\ge0}\frac{x^n}{n!}=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$ | todo $\mathbb R$ |
| $\sin x$ | $\displaystyle\sum_{n\ge0}\frac{(-1)^nx^{2n+1}}{(2n+1)!}=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots$ | todo $\mathbb R$ |
| $\cos x$ | $\displaystyle\sum_{n\ge0}\frac{(-1)^nx^{2n}}{(2n)!}=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots$ | todo $\mathbb R$ |
| $\ln(1+x)$ | $\displaystyle\sum_{n\ge1}\frac{(-1)^{n-1}x^n}{n}=x-\frac{x^2}2+\frac{x^3}3-\cdots$ | $(-1,1]$ |
| $(1+x)^k$ | $\displaystyle\sum_{n\ge0}\binom kn x^n=1+kx+\frac{k(k-1)}{2!}x^2+\cdots$ | $\lvert x\rvert<1$ |

En la binomial, $\binom kn=\frac{k(k-1)\cdots(k-n+1)}{n!}$ para cualquier $k$ real (si $k$ es un
entero positivo la serie se corta y es el binomio de Newton).

### Polinomio de Taylor y residuo

El **polinomio de Taylor** de grado $n$, $T_n(x)$, es la serie cortada en el término $n$. El error
$R_n=f-T_n$ tiene la forma de Lagrange:

$$
R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}\quad\text{para algún }\xi\text{ entre }a\text{ y }x,
\qquad\text{así que}\qquad|R_n(x)|\le\frac{M}{(n+1)!}|x-a|^{n+1}
$$

si $|f^{(n+1)}|\le M$ entre $a$ y $x$. Es el teorema del valor medio con más derivadas. Para
$e^x$, $\sin x$ y $\cos x$ el $(n+1)!$ del denominador gana siempre, $R_n\to0$, y por eso las
series convergen a la función en todo $\mathbb R$.

### Ejemplo 5

¿Qué tan buena es $\sin(0.1)\approx0.1-\frac{0.1^3}{6}=0.0998333$? Es una serie alternante con
términos decrecientes, así que el error es menor que el siguiente término:
$\frac{0.1^5}{120}\approx8\times10^{-8}$. (El valor real es $0.0998334166$.)

### Ejemplo 6 (límites con Taylor)

$$
\lim_{x\to0}\frac{\sin x-x}{x^3}=\lim_{x\to0}\frac{-\frac{x^3}{6}+\frac{x^5}{120}-\cdots}{x^3}=-\frac16 .
$$

Sin las tres aplicaciones de L'Hôpital, y además se ve **cómo** se comporta la diferencia.

## Simulación: polinomios de Taylor y radio de convergencia

Elige la función y sube el grado. En $\sin x$ y $e^x$ el polinomio se pega a la función en un
intervalo cada vez más grande. En $\ln(1+x)$ y en $\frac1{1+x^2}$ el acuerdo solo mejora dentro de
la franja sombreada $|x|<1$; fuera, los polinomios se disparan por mucho que subas el grado.

Lo curioso es $\frac1{1+x^2}$: es suave en toda la recta real y aun así su radio es 1. La razón está
en los complejos: en $x=\pm i$ el denominador se anula, y el radio de una serie es la distancia
al "problema" más cercano **en el plano complejo**.

```{code-cell}
:tags: [hide-input]
from math import factorial

def dibujar_taylor(funcion="sin x", grado=3):
    x = np.linspace(-4, 4, 1601)
    n = np.arange(grado + 1)
    if funcion == "sin x":
        f = np.sin(x); R = np.inf; ylim = (-3, 3)
        c = [0 if k % 2 == 0 else (-1)**((k - 1) // 2) / factorial(k) for k in n]
    elif funcion == "e^x":
        f = np.exp(x); R = np.inf; ylim = (-2, 20)
        c = [1 / factorial(k) for k in n]
    elif funcion == "ln(1+x)":
        f = np.where(x > -1, np.log(np.clip(1 + x, 1e-12, None)), np.nan); R = 1; ylim = (-4, 3)
        c = [0] + [(-1)**(k - 1) / k for k in n[1:]]
    else:
        f = 1 / (1 + x**2); R = 1; ylim = (-1.5, 2.5)
        c = [(-1)**(k // 2) if k % 2 == 0 else 0 for k in n]
    T = np.polynomial.polynomial.polyval(x, c)
    plt.figure(figsize=(8, 4.2))
    if np.isfinite(R):
        plt.axvspan(-R, R, color="C2", alpha=0.12, label=f"|x| < R = {R}")
    plt.plot(x, f, "k", lw=2.5, label=funcion)
    plt.plot(x, T, "C3", lw=2, label=f"T_{grado}(x)")
    x0 = 0.5
    i0 = np.argmin(abs(x - x0))
    plt.ylim(*ylim); plt.xlim(-4, 4); plt.xlabel("x"); plt.ylabel("y")
    plt.title(f"grado {grado}: error en x = 0.5 → {abs(f[i0] - T[i0]):.2e}")
    plt.legend(loc="upper left", fontsize=9); plt.show()

dibujar_taylor()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_taylor, funcion=Dropdown(options=["sin x", "e^x", "ln(1+x)", "1/(1+x²)"]),
         grado=IntSlider(value=3, min=0, max=25));
```

## 6. Taylor en la física · Esencial

La receta es siempre la misma: identifica la cantidad pequeña (un ángulo, $v/c$, $h/R$,
$d/r$), escribe la expresión como $f(\text{pequeña})$ y quédate con los primeros términos.

- **Relatividad.** $E_c=mc^2\left[(1-\beta^2)^{-1/2}-1\right]$ con $\beta=\frac vc$. Con la binomial
  ($k=-\frac12$, $x=-\beta^2$):
  $$E_c=mc^2\left[\tfrac12\beta^2+\tfrac38\beta^4+\cdots\right]=\tfrac12mv^2+\tfrac38\frac{mv^4}{c^2}+\cdots$$
- **Gravedad cerca del suelo.** $-\frac{GMm}{R+h}=-\frac{GMm}{R}\left(1+\frac hR\right)^{-1}\approx-\frac{GMm}{R}+\frac{GMm}{R^2}h$,
  y $\frac{GM}{R^2}=g$: la energía potencial es $mgh$ más una constante.

### Ejemplo 7 (el periodo del péndulo, más allá de ángulos pequeños)

En la [U1B](u1b-tfc-numerica.ipynb) calculamos con Simpson

$$
\frac{T}{T_0}=\frac2\pi\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-k^2\sin^2\varphi}},\qquad k=\sin\frac{\theta_0}2 .
$$

Con la binomial, $(1-u)^{-1/2}=1+\frac12u+\frac38u^2+\cdots$ con $u=k^2\sin^2\varphi$, e
integrando término a término con $\int_0^{\pi/2}\sin^2\varphi\,d\varphi=\frac\pi4$ y
$\int_0^{\pi/2}\sin^4\varphi\,d\varphi=\frac{3\pi}{16}$ (de la [U2B](u2b-trigonometricas.ipynb)):

$$
\frac{T}{T_0}=1+\frac{k^2}{4}+\frac{9k^4}{64}+\cdots\approx1+\frac{\theta_0^2}{16}+\frac{11\,\theta_0^4}{3072}+\cdots
$$

(en el último paso, $k^2=\sin^2\frac{\theta_0}{2}\approx\frac{\theta_0^2}{4}-\frac{\theta_0^4}{48}$).
La corrección principal, $\frac{\theta_0^2}{16}$, dice que a 30° ($0.524$ rad) el periodo es un
$1.7\,\%$ más largo.

```{code-cell}
:tags: [hide-input]
from scipy.special import ellipk

th = np.linspace(0.001, np.radians(150), 400)
exacto = 2 / np.pi * ellipk(np.sin(th / 2)**2)
plt.plot(np.degrees(th), exacto, "k", lw=2.5, label="exacto (integral elíptica)")
plt.plot(np.degrees(th), np.ones_like(th), "C7", ls=":", label="ángulos pequeños: 1")
plt.plot(np.degrees(th), 1 + th**2 / 16, "C0", lw=2, label=r"$1+\theta_0^2/16$")
plt.plot(np.degrees(th), 1 + th**2 / 16 + 11 * th**4 / 3072, "C3", lw=2, ls="--",
         label=r"$1+\theta_0^2/16+11\theta_0^4/3072$")
plt.xlabel("amplitud θ₀ (grados)"); plt.ylabel("T / T₀"); plt.ylim(0.95, 2)
plt.title("Periodo del péndulo: exacto y aproximaciones de Taylor")
plt.legend(fontsize=9); plt.show()
```

> **Conexión con Oscilaciones y Ondas.** La
> [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb) empieza linealizando:
> $\sin\theta\approx\theta$ (Taylor de grado 1) y, en general, cualquier potencial cerca de un
> mínimo se parece a una parábola, $U(x)\approx U(x_0)+\frac12U''(x_0)(x-x_0)^2$ (Taylor de grado 2
> con $U'(x_0)=0$). Por eso **todo** sistema cerca del equilibrio estable oscila armónicamente,
> con $\omega=\sqrt{U''(x_0)/m}$. La figura de arriba dice hasta dónde se puede confiar en eso.

## 7. La fórmula de Euler · Para profundizar

Si se acepta la serie de $e^x$ con $x=i\theta$ y se usa $i^2=-1$, $i^3=-i$, $i^4=1$:

$$
e^{i\theta}=1+i\theta-\frac{\theta^2}{2!}-i\frac{\theta^3}{3!}+\frac{\theta^4}{4!}+\cdots
=\underbrace{\left(1-\frac{\theta^2}{2!}+\frac{\theta^4}{4!}-\cdots\right)}_{\cos\theta}
+i\underbrace{\left(\theta-\frac{\theta^3}{3!}+\cdots\right)}_{\sin\theta}.
$$

Así $e^{i\theta}=\cos\theta+i\sin\theta$, y con $\theta=\pi$, $e^{i\pi}=-1$. Reordenar los
términos es legítimo porque la serie converge absolutamente.

> **Conexión con Oscilaciones y Ondas.** La fórmula de Euler es la base de los fasores: una
> oscilación $A\cos(\omega t+\phi)$ es la parte real de $Ae^{i\phi}e^{i\omega t}$, y derivar se
> vuelve multiplicar por $i\omega$. Se desarrolla en el
> [módulo P1 de Oscilaciones](../oscilaciones/p1-complejos-fasores.ipynb); si los complejos están
> oxidados, empieza por el [repaso de complejos](../modulo0/repasos/complejos.ipynb).

> **Conexión con otras materias.** El $\sin\theta\approx\theta$ de las pequeñas oscilaciones (la brújula de la [U07 de E&M](../em/u07-campo-magnetico-lorentz.ipynb)) y la expansión de segundo orden que da la ecuación de onda en la [U07 de Oscilaciones](../oscilaciones/u07-limite-continuo.ipynb) son series de Taylor de esta unidad.

## Ejercicios

**1 ★.** ¿Converge $\sum_{n=1}^\infty\frac{(-1)^n}{\sqrt n}$? ¿Absoluta o condicionalmente?

<details>
<summary>Solución completa</summary>

$\frac1{\sqrt n}$ decrece a 0: converge por Leibniz. $\sum\frac1{\sqrt n}$ es una serie $p$ con
$p=\frac12$: diverge. Convergencia **condicional**.

</details>

**2 ★★.** $\sum_{n=0}^\infty\frac{(-1)^n}{n!}=\frac1e$. ¿Hasta qué $n$ hay que sumar para un error
menor que $10^{-4}$?

<details>
<summary>Pista 1</summary>

Si sumas hasta $n=N$, el error es menor que el siguiente término, $\frac1{(N+1)!}$.

</details>

<details>
<summary>Solución completa</summary>

$\frac1{(N+1)!}<10^{-4}\iff(N+1)!>10^4$. Como $7!=5040$ y $8!=40320$, basta $N+1=8$: sumar de
$n=0$ a $n=7$ (ocho términos).

</details>

**3 ★★.** Clasifica (absolutamente convergente, condicionalmente convergente o divergente):
(a) $\sum\frac{(-1)^nn}{n^2+1}$; (b) $\sum\frac{(-1)^n}{n^2}$; (c) $\sum\frac{(-1)^nn}{n+1}$;
(d) $\sum\frac{\sin n}{n^3}$.

<details>
<summary>Pista 1</summary>

(c): ¿a qué tiende el término? (d) no es alternante, pero $\left|\frac{\sin n}{n^3}\right|\le\frac1{n^3}$.

</details>

<details>
<summary>Solución completa</summary>

(a) Condicional (Leibniz sí; en valor absoluto se parece a $\frac1n$). (b) Absoluta.
(c) Diverge: el término no tiende a 0. (d) Absoluta.

</details>

**4 ★★.** Radio e intervalo de convergencia: (a) $\sum_{n\ge1}\frac{(x-2)^n}{3^nn}$;
(b) $\sum_{n\ge1}\frac{nx^n}{2^n}$.

<details>
<summary>Pista 1</summary>

(a) Con la razón: $\frac{|x-2|}{3}\cdot\frac{n}{n+1}\to\frac{|x-2|}3$. Revisa $x=5$ y $x=-1$.

</details>

<details>
<summary>Solución completa</summary>

(a) $R=3$. En $x=5$: $\sum\frac1n$, diverge. En $x=-1$: $\sum\frac{(-1)^n}{n}$, converge.
Intervalo $[-1,5)$.
(b) $R=2$. En $x=\pm2$ el término es $n(\pm1)^n$, que no tiende a 0: intervalo $(-2,2)$.

</details>

**5 ★ · opcional** *(salta si el 4 te salió bien).* Intervalo de convergencia de $\sum_{n\ge1}\frac{x^n}{n^2}$.

<details>
<summary>Solución completa</summary>

$R=1$; en $x=\pm1$ la serie de valores absolutos es $\sum\frac1{n^2}$, que converge: $[-1,1]$.

</details>

**6 ★★.** Escribe $\frac{x}{1+4x^2}$ como serie de potencias y da su radio.

<details>
<summary>Pista 1</summary>

$\frac1{1+4x^2}=\frac1{1-(-4x^2)}$: geométrica con razón $-4x^2$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{x}{1+4x^2}=\sum_{n\ge0}(-1)^n4^nx^{2n+1}$, válida si $4x^2<1$: $R=\frac12$.

</details>

**7 ★★.** Calcula $\int_0^1e^{-x^2}\,dx$ con 3 decimales correctos. (Esta integral, sin primitiva
elemental, es la que aparece con la distribución normal.)

<details>
<summary>Pista 1</summary>

$e^{-x^2}=\sum\frac{(-1)^nx^{2n}}{n!}$. Integra término a término.

</details>

<details>
<summary>Pista 2</summary>

Queda $\sum_{n\ge0}\frac{(-1)^n}{n!(2n+1)}=1-\frac13+\frac1{10}-\frac1{42}+\frac1{216}-\frac1{1320}+\cdots$,
alternante: para el error basta mirar el primer término omitido.

</details>

<details>
<summary>Solución completa</summary>

Hasta $-\frac1{1320}$ la suma es $0.746729$, y el siguiente término es
$\frac1{9360}\approx0.00011$. Así $\int_0^1e^{-x^2}dx=0.7467\pm0.0001$; el valor real es $0.746824$.

</details>

**8 ★★.** Polinomio de Taylor de grado 2 de $\sqrt x$ alrededor de $a=4$. Úsalo para estimar
$\sqrt{4.1}$ y acota el error con la forma de Lagrange.

<details>
<summary>Pista 1</summary>

$f(4)=2$, $f'(4)=\frac14$, $f''(4)=-\frac1{32}$, $f'''(x)=\frac38x^{-5/2}$.

</details>

<details>
<summary>Solución completa</summary>

$T_2=2+\frac{x-4}4-\frac{(x-4)^2}{64}$, $T_2(4.1)=2.02484375$. Error:
$|R_2|\le\frac{\max f'''}{3!}(0.1)^3=\frac{3/8\cdot4^{-5/2}}{6}10^{-3}\approx2\times10^{-6}$. Real:
$\sqrt{4.1}=2.0248457$, error $1.9\times10^{-6}$ ✓.

</details>

**9 ★★.** Con Taylor: (a) $\lim_{x\to0}\frac{1-\cos x}{x^2}$; (b) $\lim_{x\to0}\frac{e^x-1-x}{x^2}$;
(c) $\lim_{x\to0}\frac{\ln(1+x)-x}{x^2}$.

<details>
<summary>Solución completa</summary>

(a) $\frac{x^2/2-x^4/24+\cdots}{x^2}\to\frac12$. (b) $\frac{x^2/2+\cdots}{x^2}\to\frac12$.
(c) $\frac{-x^2/2+\cdots}{x^2}\to-\frac12$.

</details>

**10 ★★.** Un electrón va a $v=0.1c$. ¿En qué porcentaje difiere su energía cinética relativista
de $\frac12mv^2$? ¿Y a $0.5c$?

<details>
<summary>Pista 1</summary>

$\frac{E_c}{\frac12mv^2}=1+\frac34\beta^2+\cdots$.

</details>

<details>
<summary>Solución completa</summary>

A $0.1c$: $\frac34(0.01)=0.75\,\%$. A $0.5c$ la serie da $1+0.1875+\dots$ (con más términos, el
valor exacto es $\frac{(1-0.25)^{-1/2}-1}{0.125}=1.24$, un $24\,\%$): ahí ya hay que usar la
fórmula completa.

</details>

**11 ★★★.** **Dipolo.** Dos cargas $+q$ en $z=\frac d2$ y $-q$ en $z=-\frac d2$. En un punto del
eje a distancia $z\gg d$, el potencial es $V=kq\left(\frac{1}{z-d/2}-\frac{1}{z+d/2}\right)$.
Desarrolla en potencias de $\frac dz$ y quédate con el primer término no nulo.

<details>
<summary>Pista 1</summary>

$\frac1{z\mp d/2}=\frac1z\cdot\frac{1}{1\mp\frac{d}{2z}}$ y usa la geométrica.

</details>

<details>
<summary>Solución completa</summary>

$V=\frac{kq}{z}\left[\left(1+\frac d{2z}+\frac{d^2}{4z^2}+\cdots\right)-\left(1-\frac d{2z}+\frac{d^2}{4z^2}-\cdots\right)\right]=\frac{kq\,d}{z^2}+O\!\left(\frac{d^3}{z^4}\right)$.
El potencial de un dipolo cae como $\frac1{z^2}$, no como $\frac1z$: lo verás en la
[U03 de E&M](../em/u03-potencial.ipynb).

</details>

**12 ★★★ · para profundizar.** Usa la serie del ejemplo 7 para estimar $T/T_0$ a 60°. Compara con el valor
exacto $1.0732$. ¿Por qué la aproximación de dos términos es peor a 90°?

<details>
<summary>Solución completa</summary>

$\theta_0=\frac\pi3=1.047$: $1+\frac{1.097}{16}+\frac{11\cdot1.203}{3072}=1+0.0685+0.0043=1.0728$,
a $0.03\,\%$ del exacto. A 90° ($\theta_0=1.571$) los términos que se omiten, de orden
$\theta_0^6$, ya no son pequeños: la serie converge más despacio y truncarla cuesta más.

</details>

**13 ★★ · para profundizar.** A partir de $e^{i(a+b)}=e^{ia}e^{ib}$ deduce las fórmulas de $\cos(a+b)$ y $\sin(a+b)$.

<details>
<summary>Solución completa</summary>

$\cos(a+b)+i\sin(a+b)=(\cos a+i\sin a)(\cos b+i\sin b)=(\cos a\cos b-\sin a\sin b)+i(\sin a\cos b+\cos a\sin b)$.
Igualando partes reales e imaginarias salen las dos identidades.

</details>

**14 ★★.** *(Tipo parcial: Taylor con centro distinto de 0.)* (a) Polinomio de Taylor de grado 2 de
$\cos x$ alrededor de $a=\pi$; úsalo para estimar $\cos3$. (b) Polinomio de grado 2 de $\sin x$
alrededor de $a=\frac\pi3$; úsalo para estimar $\sin1$. Acota el error de cada estimación.

<details>
<summary>Pista 1</summary>

Evalúa la función y sus dos primeras derivadas en el centro: $\cos\pi=-1$, $-\sin\pi=0$,
$-\cos\pi=1$. Las potencias son de $(x-\pi)$, no de $x$.

</details>

<details>
<summary>Pista 2</summary>

Para el error usa el término siguiente: todas las derivadas de seno y coseno están acotadas por
1, así que $|R_n|\le\frac{|x-a|^{n+1}}{(n+1)!}$. En (a) el término cúbico vale cero, así que el
polinomio de grado 2 también es el de grado 3.

</details>

<details>
<summary>Solución completa</summary>

(a) $\cos x\approx-1+\frac{(x-\pi)^2}{2}$. Con $x-\pi=-0.14159$: $\cos3\approx-0.989976$ (el valor
real es $-0.989992$). Como el término cúbico es cero, el error es como mucho
$\frac{0.1416^4}{24}\approx1.7\times10^{-5}$.
(b) $\sin x\approx\frac{\sqrt3}2+\frac12\left(x-\frac\pi3\right)-\frac{\sqrt3}4\left(x-\frac\pi3\right)^2$.
Con $x-\frac\pi3=-0.04720$: $\sin1\approx0.841462$ (real $0.841471$), con error a lo más
$\frac{0.0472^3}{6}\approx1.8\times10^{-5}$.
Centrar cerca del punto que te interesa da muy buena precisión con pocos términos.

</details>

## Errores comunes

- **Olvidar revisar los extremos** del intervalo de convergencia. El criterio de la razón no dice
  nada en $|x-a|=R$.
- **Usar Leibniz sin comprobar que $b_n$ decrece** (o que tiende a 0). Además, la cota
  $|S-S_N|\le b_{N+1}$ solo vale para series alternantes.
- **Olvidar el factorial** en Taylor: el coeficiente es $\frac{f^{(n)}(a)}{n!}$, no $f^{(n)}(a)$.
- **Usar una serie fuera de su radio.** $\ln(1+x)=x-\frac{x^2}2+\cdots$ no sirve para $\ln3$
  con $x=2$; hay que reescribir (por ejemplo $\ln3=\ln2+\ln\frac32$, o usar otra serie).

## Quiz

```{quiz} U5B · Alternantes, potencias y Taylor
? ¿A qué número converge $1-\frac12+\frac13-\frac14+\cdots$?
= ln(2) ~ 1% | ln 2 ≈ 0.6931
> Es la serie de $\ln(1+x)$ evaluada en $x=1$.

? La serie $\sum\frac{(-1)^n}{n}$ es:
- [x] condicionalmente convergente
- [ ] absolutamente convergente :: $\sum\frac1n$ (sin signos) diverge.
- [ ] divergente :: Leibniz: $\frac1n$ decrece a 0.
> Converge por Leibniz, pero no absolutamente.

? Radio de convergencia de $\sum_{n\ge0}\frac{x^n}{3^n}$:
= 3
> Es geométrica de razón $\frac x3$: converge si $\left|\frac x3\right|<1$.

? Coeficiente de $x^3$ en la serie de Maclaurin de $\sin x$:
= -1/6 | −1/6
> $\sin x=x-\frac{x^3}{3!}+\cdots$.

? El polinomio de Taylor de grado 2 de $\cos x$ en $a=0$ es:
- [x] $1-\frac{x^2}{2}$
- [ ] $1-x^2$ :: Falta dividir entre $2!$.
- [ ] $1+\frac{x^2}{2}$ :: $\cos''(0)=-1$.
> $f(0)=1$, $f'(0)=0$, $f''(0)=-1$: $1+0\cdot x-\frac{x^2}{2}$.

? Cota del error al aproximar $\sin(0.2)\approx0.2$ (usa el primer término omitido):
= 0.008/6 ~ 2% | 0.2³/6 ≈ 0.00133
> La serie es alternante y decreciente: el error es menor que $\frac{0.2^3}{3!}$.
```

## Tarjetas de repaso

<details>
<summary>Leibniz</summary>

$b_n$ decreciente, $b_n\to0$ ⇒ $\sum(-1)^{n-1}b_n$ converge y $|S-S_N|\le b_{N+1}$.

</details>

<details>
<summary>Absoluta y condicional</summary>

$\sum|a_n|$ converge ⇒ $\sum a_n$ converge (absoluta). Si solo converge $\sum a_n$: condicional
(no se puede reordenar).

</details>

<details>
<summary>Radio de convergencia</summary>

Razón sobre $|c_n(x-a)^n|$ ⇒ $R$. Converge en $|x-a|<R$, diverge fuera, **extremos aparte**.
Derivar e integrar término a término no cambia $R$.

</details>

<details>
<summary>Las cinco series</summary>

$e^x=\sum\frac{x^n}{n!}$; $\sin x=\sum\frac{(-1)^nx^{2n+1}}{(2n+1)!}$; $\cos x=\sum\frac{(-1)^nx^{2n}}{(2n)!}$;
$\ln(1+x)=\sum\frac{(-1)^{n-1}x^n}{n}$; $(1+x)^k=\sum\binom knx^n$.

</details>

<details>
<summary>Taylor y su error</summary>

$c_n=\frac{f^{(n)}(a)}{n!}$; $|R_n|\le\frac{M}{(n+1)!}|x-a|^{n+1}$. En física: identifica lo pequeño
y quédate con el primer término que no se anula.

</details>

## Para leer más

- **Stewart**: en el capítulo de **sucesiones y series infinitas**, las secciones **"Series
  alternantes"**, **"Convergencia absoluta"**, **"Series de potencias"**, **"Representación de
  funciones como series de potencias"**, **"Series de Taylor y de Maclaurin"** (incluida la serie
  binomial) y **"Aplicaciones de los polinomios de Taylor"** (que trae la relatividad y la óptica
  como ejemplos).
- **Apostol**, vol. 1: el capítulo de **aproximación polinomial de funciones** (fórmula de Taylor
  con residuo) y el de **convergencia de sucesiones y series de funciones** (series de potencias,
  derivación e integración término a término).
- **Spivak**: los capítulos sobre **aproximación por funciones polinómicas** y **convergencia
  uniforme y series de potencias**, y los de **números complejos** y **series de potencias
  complejas** para la fórmula de Euler.
- **Kleppner-Kolenkow**: en el primer capítulo, la nota sobre **métodos matemáticos de
  aproximación** (series de Taylor y diferenciales), que el libro usa después en el péndulo y en
  las pequeñas oscilaciones alrededor del equilibrio.
