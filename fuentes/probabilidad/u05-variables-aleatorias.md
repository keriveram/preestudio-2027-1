# U05 · Variables aleatorias: probabilidad, densidad, acumulada, esperanza y varianza

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U04](u04-probabilidad-bayes.ipynb) (axiomas y eventos), la media y la desviación estándar de la
[U02](u02-descriptiva-una-variable.ipynb), e integrales definidas con el teorema fundamental del cálculo ([Integral U1B](../integral/u1b-tfc-numerica.ipynb)).
**Al terminar podrás:** distinguir una variable aleatoria discreta de una continua, trabajar con su función de probabilidad o su densidad y con su
función de distribución acumulada, pasar de una a otra, calcular la esperanza, la varianza, la mediana y cualquier percentil, y usar la linealidad de la
esperanza para variables transformadas o sumadas.

## La idea · 🟢 NÚCLEO

En la U04 los resultados de un experimento eran eventos: "sale par", "la resistencia es defectuosa". Pero en física casi siempre el resultado **es un
número**: cuántas cuentas marca el Geiger, cuánto dura un núcleo antes de desintegrarse, cuánto vale el error de una medición. Una **variable aleatoria**
es exactamente eso, un número que depende del azar.

Esta unidad es el puente entre la U02 y la U04:

| Datos (U02) | Modelo (U05) |
|---|---|
| frecuencia relativa $h_i$ | probabilidad $p(x)$ |
| histograma de densidad | función de densidad $f(x)$ |
| frecuencia relativa acumulada $H_i$ | función de distribución acumulada $F(x)$ |
| media $\bar x$ | esperanza $\mu=E[X]$ |
| varianza $s^2$ | varianza $\sigma^2=\mathrm{Var}(X)$ |
| percentil de los datos | percentil del modelo |

La columna de la izquierda describe lo que mediste; la de la derecha, lo que **esperarías** medir si repitieras el experimento muchas veces. Con muchos
datos, la izquierda se parece a la derecha. Medir qué tanto se parecen con pocos datos es el trabajo de la U07 en adelante.

## 1. Qué es una variable aleatoria · 🟢 NÚCLEO

Formalmente, una variable aleatoria $X$ es una **función** que le asigna un número real a cada resultado del espacio muestral: $X:\Omega\to\mathbb R$.
Al lanzar dos dados, $\Omega$ tiene $36$ parejas, y $X=$ "la suma" le asigna a $(3,5)$ el número $8$. Se usa una mayúscula para la variable y una
minúscula para un valor concreto: $P(X=8)$ es "la probabilidad de que la suma valga $8$".

- **Discreta:** toma valores que se pueden listar, finitos o infinitos: $0,1,2,\dots$ (cuentas, número de defectos, número de intentos).
- **Continua:** toma cualquier valor de un intervalo (tiempos, longitudes, voltajes). Como en la U01, el instrumento redondea, pero el modelo es continuo.

## 2. Variables discretas: la función de probabilidad · 🟢 NÚCLEO

La **función de probabilidad** (o de masa) de una discreta es $p(x)=P(X=x)$. Cumple

$$p(x)\ge0\qquad\text{y}\qquad\sum_x p(x)=1.$$

**Ejemplo (la suma de dos dados).** Contando parejas, como en el ejercicio 1 de la U04:

| $x$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $36\,p(x)$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $5$ | $4$ | $3$ | $2$ | $1$ |

La probabilidad de un evento es la suma de $p(x)$ sobre los valores que lo forman: $P(X\ge10)=\frac{3+2+1}{36}=\frac16$.

## 3. Variables continuas: la función de densidad · 🟢 NÚCLEO

Para una continua, la probabilidad de **un valor exacto** es cero: la probabilidad de que un núcleo dure exactamente $2.000000\ldots$ μs es nula. Lo que
tiene probabilidad son los **intervalos**, y se calcula con una **función de densidad** $f$:

$$P(a\le X\le b)=\int_a^bf(x)\,dx,\qquad f(x)\ge0,\qquad\int_{-\infty}^{\infty}f(x)\,dx=1.$$

- Es el límite del histograma de densidad de la U02: con muchísimos datos y clases muy angostas, las barras se vuelven la curva $f$. La simulación de la
  sección 6 lo muestra.
- $f(x)$ **no es una probabilidad**. Tiene unidades de $1/[x]$ y puede valer más que $1$: la densidad uniforme en $[0,0.5]$ vale $2$ (ejercicio 9). Lo que
  es probabilidad es el área: para un intervalo angosto, $P(x\le X\le x+dx)\approx f(x)\,dx$.
- Como $P(X=a)=0$, da lo mismo $\le$ que $<$: $P(a\le X\le b)=P(a<X<b)$.

**Ejemplo (un modelo de juguete).** $f(x)=c\,x^2$ para $0\le x\le2$ y $0$ fuera. La normalización fija $c$:
$\int_0^2c\,x^2dx=\frac{8c}3=1$, así que $c=\frac38$. Entonces $P(X\le1)=\int_0^1\frac38x^2dx=\frac18$: aunque $1$ es la mitad del intervalo, solo hay un
$12.5\,\%$ de probabilidad a la izquierda, porque la densidad crece hacia el $2$.

## 4. La función de distribución acumulada · 🟢 NÚCLEO

Para cualquier variable, discreta o continua,

$$F(x)=P(X\le x).$$

- Crece (nunca baja), va de $0$ en $-\infty$ a $1$ en $+\infty$, y da las probabilidades de intervalos con una resta: $P(a<X\le b)=F(b)-F(a)$.
- **Discreta:** $F$ es una **escalera**, con un salto de altura $p(x)$ en cada valor posible y plana entre ellos. Es la frecuencia relativa acumulada $H_i$
  de la U02.
- **Continua:** $F(x)=\int_{-\infty}^xf(t)\,dt$ es una curva sin saltos, y por el teorema fundamental del cálculo

$$F'(x)=f(x).$$

En el modelo de juguete, para $0\le x\le2$: $F(x)=\int_0^x\frac38t^2dt=\frac{x^3}8$, con $F=0$ antes del $0$ y $F=1$ después del $2$. Comprueba que
$F(1)=\frac18$, como antes, y que $F'(x)=\frac38x^2=f(x)$.

> 🔗 **Conexión con Cálculo Integral.** La acumulada es la **función de área** de la
> [U1B de Integral](../integral/u1b-tfc-numerica.ipynb): $F(x)=\int_{-\infty}^xf(t)\,dt$, y el teorema fundamental dice que $F'=f$. Allí la integral
> acumulaba área bajo una curva; aquí acumula probabilidad. La esperanza $E[X]=\int x\,f(x)\,dx$ es además el **valor promedio ponderado** de la sección
> 2 de esa unidad, con $f$ como peso, y la varianza de la sección 5 de esta es otra integral del mismo tipo.

```{code-cell}
:tags: [hide-input]
x = np.arange(2, 13)
p = np.array([1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]) / 36
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.6))
a1.bar(x, p, width=0.6, color="C0")
a1.set_xticks(x); a1.set_xlabel("suma x"); a1.set_ylabel("p(x)")
a1.set_title("Función de probabilidad: suma de dos dados", fontsize=10)
F = np.cumsum(p)
a2.step(np.concatenate([[0], x, [14]]), np.concatenate([[0], F, [1]]), where="post", color="C0", lw=2)
a2.plot(x, F, "o", color="C0"); a2.plot(x, F - p, "o", mfc="white", color="C0")
a2.set_xlim(0, 14); a2.set_ylim(-0.03, 1.05); a2.set_xticks(range(0, 15, 2))
a2.set_xlabel("x"); a2.set_ylabel("F(x) = P(X ≤ x)")
a2.set_title("Acumulada: una escalera con saltos de altura p(x)", fontsize=10)
plt.tight_layout(); plt.show()
```

## 5. Esperanza y varianza · 🟢 NÚCLEO

La **esperanza** (media, valor esperado) es el promedio de los valores, cada uno pesado por su probabilidad:

$$\mu=E[X]=\sum_x x\,p(x)\qquad\text{o}\qquad\mu=E[X]=\int_{-\infty}^{\infty}x\,f(x)\,dx.$$

Es el $\bar x=\sum h_ix_i$ de la U02 con probabilidades en lugar de frecuencias, y, como allí, es el **punto de equilibrio**: si $f$ fuera la densidad de masa
de una varilla, $E[X]$ sería su centro de masa. No tiene que ser un valor posible: la esperanza de un dado es $3.5$.

Para una función de $X$ no hace falta encontrar primero la distribución de $g(X)$; basta pesar $g(x)$:

$$E[g(X)]=\sum_x g(x)\,p(x)\qquad\text{o}\qquad E[g(X)]=\int g(x)\,f(x)\,dx.$$

La **varianza** es la esperanza del cuadrado de la desviación, y $\sigma=\sqrt{\mathrm{Var}(X)}$ es la **desviación estándar**, en las unidades de $X$:

$$\sigma^2=\mathrm{Var}(X)=E\big[(X-\mu)^2\big]=E[X^2]-\mu^2.$$

La segunda forma (ejercicio 11) es la que se usa para calcular, igual que la fórmula de cálculo de la U02. En la analogía mecánica, $\mathrm{Var}(X)$ es el
**momento de inercia** respecto al centro de masa, por unidad de masa.

**Ejemplo (dos dados).** Por simetría, $\mu=7$. $E[X^2]=\frac{1\cdot4+2\cdot9+3\cdot16+\cdots+1\cdot144}{36}=\frac{1974}{36}=54.83$, así que
$\sigma^2=54.83-49=\frac{35}6=5.83$ y $\sigma=2.42$.

**Ejemplo (el modelo de juguete).** $E[X]=\int_0^2x\cdot\frac38x^2dx=\frac38\cdot\frac{2^4}4=1.5$ y $E[X^2]=\int_0^2x^2\cdot\frac38x^2dx=\frac38\cdot\frac{2^5}5=2.4$,
así que $\mathrm{Var}(X)=2.4-2.25=0.15$ y $\sigma=0.39$.

**Una advertencia.** La esperanza puede no existir, si la suma o la integral divergen. El ejemplo clásico es la densidad de Cauchy (o de Lorentz),
$f(x)=\frac{1}{\pi(1+x^2)}$, que tiene la forma de la curva de resonancia de un oscilador y la de una línea espectral: $\int x\,f(x)\,dx$ no converge,
porque las colas son demasiado gordas. Es una integral impropia que diverge, como las de la Integral U2C.

## 6. Mediana y percentiles · 🟢 NÚCLEO

El **percentil** $p$ (o cuantil $q=p/100$) es el valor $x_q$ que deja probabilidad $q$ a su izquierda: $F(x_q)=q$. La **mediana** es $x_{0.5}$, y los
cuartiles son $x_{0.25}$ y $x_{0.75}$.

- **Continua:** se despeja $x$ en $F(x)=q$. En el modelo de juguete, $\frac{x^3}8=\frac12$ da la mediana $x=\sqrt[3]4=1.587$, mayor que la media $1.5$
  porque la densidad tiene la cola a la izquierda, como en la U02.
- **Discreta:** $F$ salta, así que puede no haber un $x$ con $F(x)=q$ exacto; se toma el menor $x$ con $F(x)\ge q$. Para los dos dados, $F(6)=\frac{15}{36}$ y
  $F(7)=\frac{21}{36}$, así que la mediana es $7$.

**Simulación: la densidad, la acumulada y los datos.** La familia $f(x)=(k+1)x^k$ en $[0,1]$ tiene acumulada $F(x)=x^{k+1}$; con $k=0$ es uniforme y
con $k$ grande se amontona cerca del $1$. **Izquierda:** la densidad, el área sombreada $P(a\le X\le b)$ y el histograma de $2000$ valores **simulados** del
modelo. **Derecha:** la acumulada; la misma probabilidad es el salto vertical $F(b)-F(a)$. Mueve $k$, $a$ y $b$, y mira cómo el histograma sigue a la curva.

```{code-cell}
:tags: [hide-input]
_u = np.random.default_rng(55).uniform(size=2000)

def dibujar_densidad(k=2.0, a=0.3, b=0.8):
    a, b = min(a, b), max(a, b)
    xs = np.linspace(0, 1, 400)
    f = (k + 1) * xs**k
    F = xs**(k + 1)
    datos = _u**(1 / (k + 1))          # transformada inversa (sección 8)
    media, mediana = (k + 1) / (k + 2), 0.5**(1 / (k + 1))
    prob = b**(k + 1) - a**(k + 1)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    a1.hist(datos, bins=25, range=(0, 1), density=True, color="0.8", edgecolor="white", label="2000 datos simulados")
    a1.plot(xs, f, color="C0", lw=2, label="densidad f(x)")
    m = (xs >= a) & (xs <= b)
    a1.fill_between(xs[m], f[m], color="C1", alpha=0.5, label=f"P({a:.2f} ≤ X ≤ {b:.2f}) = {prob:.3f}")
    a1.axvline(media, color="C3", lw=1.5, label=f"E[X] = {media:.3f}")
    a1.axvline(mediana, color="k", lw=1.5, ls="--", label=f"mediana = {mediana:.3f}")
    a1.set_xlim(0, 1); a1.set_ylim(0, max(2.2, 1.15 * (k + 1)))
    a1.set_xlabel("x"); a1.set_ylabel("densidad"); a1.legend(fontsize=8, loc="upper left")
    a2.plot(xs, F, color="C0", lw=2)
    for v, c in [(a, "C1"), (b, "C1")]:
        a2.plot([v, v], [0, v**(k + 1)], color=c, ls=":"); a2.plot([0, v], [v**(k + 1)] * 2, color=c, ls=":")
    a2.annotate("", xy=(0.03, b**(k + 1)), xytext=(0.03, a**(k + 1)),
                arrowprops=dict(arrowstyle="<->", color="C1", lw=2))
    a2.set_xlim(0, 1); a2.set_ylim(0, 1.02)
    a2.set_xlabel("x"); a2.set_ylabel("F(x)")
    a2.set_title(f"F(b) − F(a) = {prob:.3f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_densidad()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_densidad,
         k=FloatSlider(min=0, max=6, step=0.25, value=2, description="k"),
         a=FloatSlider(min=0, max=1, step=0.01, value=0.3, description="a"),
         b=FloatSlider(min=0, max=1, step=0.01, value=0.8, description="b"));
```

## 7. Linealidad y cambios de variable · 🟢 NÚCLEO

Las mismas reglas de la U02, sección 8, ahora para el modelo:

$$E[aX+b]=a\,E[X]+b,\qquad\mathrm{Var}(aX+b)=a^2\,\mathrm{Var}(X),\qquad\sigma_{aX+b}=|a|\,\sigma_X.$$

Salen en un renglón de la linealidad de la suma y de la integral (ejercicio 11). Dos consecuencias que se usan todo el tiempo:

- **Estandarizar.** $Z=\frac{X-\mu}\sigma$ tiene $E[Z]=0$ y $\mathrm{Var}(Z)=1$. Mide "cuántas desviaciones estándar se aleja $X$ de su media", y es lo que
  permite usar una sola tabla de la normal en la U06B.
- **Sumas.** Para dos variables cualesquiera, $E[X+Y]=E[X]+E[Y]$, **siempre**, aunque dependan una de la otra. Para la varianza hace falta más: si $X$ y $Y$
  son **independientes**, $\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)$ (en general aparece un término $2\,\mathrm{Cov}(X,Y)$, la versión con
  probabilidades de la covarianza de la U03). Por eso los errores independientes se suman **en cuadratura**: las varianzas se suman, las desviaciones no.

**Ejemplo.** Cuatro resistencias en serie, independientes, cada una con media $100\ \Omega$ y $\sigma=2\ \Omega$. La total tiene media $400\ \Omega$ y
$\sigma=\sqrt{4\cdot2^2}=4\ \Omega$, no $8\ \Omega$. Con $n$ resistencias, la media crece como $n$ y la desviación como $\sqrt n$: la dispersión
**relativa** baja como $\frac1{\sqrt n}$. Es la semilla del $\frac{\sigma}{\sqrt n}$ de la U07.

## 8. Simular cualquier variable con la acumulada · 🔵 PROFUNDIZACIÓN

Si $U$ es uniforme en $[0,1]$ y $F$ es una acumulada continua y creciente, entonces $X=F^{-1}(U)$ tiene acumulada $F$. La prueba es un renglón:
$P(X\le x)=P\big(F^{-1}(U)\le x\big)=P\big(U\le F(x)\big)=F(x)$, porque para la uniforme $P(U\le u)=u$.

Así se generaron los datos de la simulación de la sección 6: $F(x)=x^{k+1}$ se invierte como $x=u^{1/(k+1)}$. Es el **método de la transformada inversa**, y
con él un computador que solo sabe producir números uniformes simula tiempos de vida, energías o cualquier otra cosa (ejercicio 5d).

## Ejercicios

**1 ★.** Se lanza una moneda tres veces y $X$ es el número de caras. (a) Escribe $p(x)$. (b) Dibuja $F(x)$. (c) Calcula $E[X]$ y $\mathrm{Var}(X)$.

<details>
<summary>Pista 1</summary>

$\Omega$ tiene $2^3=8$ resultados igual de probables. ¿En cuántos sale exactamente una cara?

</details>

<details>
<summary>Pista 2</summary>

$E[X^2]=\sum x^2p(x)$, y luego $\mathrm{Var}=E[X^2]-\mu^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $p(0)=\frac18$, $p(1)=\frac38$, $p(2)=\frac38$, $p(3)=\frac18$. (b) Escalera con saltos en $0,1,2,3$ hasta $\frac18,\frac48,\frac78,1$. (c) $E[X]=\frac{0+3+6+3}8=1.5$;
$E[X^2]=\frac{0+3+12+9}8=3$; $\mathrm{Var}(X)=3-2.25=0.75$. Es una binomial (U06A), para la que $\mu=np$ y $\sigma^2=np(1-p)$.

</details>

**2 ★.** Sea $p(x)=c\,x$ para $x=1,2,3,4$. (a) Encuentra $c$. (b) Calcula $P(X\ge3)$. (c) Calcula $E[X]$ y $\mathrm{Var}(X)$.

<details>
<summary>Pista 1</summary>

Las probabilidades suman $1$: $c(1+2+3+4)=1$.

</details>

<details>
<summary>Solución completa</summary>

(a) $c=\frac1{10}$. (b) $\frac{3+4}{10}=0.7$. (c) $E[X]=\frac{1+4+9+16}{10}=3$; $E[X^2]=\frac{1+8+27+64}{10}=10$; $\mathrm{Var}(X)=10-9=1$.

</details>

**3 ★ ⏭️** *(repite el ejercicio 2).* Sea $p(x)=c\,x^2$ para $x=1,2,3$. Encuentra $c$ y $E[X]$.

<details>
<summary>Solución completa</summary>

$c(1+4+9)=1$, así que $c=\frac1{14}$. $E[X]=\frac{1+8+27}{14}=\frac{36}{14}=2.57$.

</details>

**4 ★.** Sea $f(x)=c\,(1-x^2)$ para $-1\le x\le1$, y $0$ fuera. (a) Encuentra $c$. (b) Calcula $P\left(|X|<\frac12\right)$. (c) Calcula $E[X]$ y
$\mathrm{Var}(X)$.

<details>
<summary>Pista 1</summary>

(a) $\int_{-1}^1(1-x^2)dx=\frac43$. (c) La densidad es par: ¿qué dice eso de $E[X]$ sin calcular?

</details>

<details>
<summary>Pista 2</summary>

(c) Con $\mu=0$, $\mathrm{Var}(X)=E[X^2]=c\int_{-1}^1(x^2-x^4)\,dx$.

</details>

<details>
<summary>Solución completa</summary>

(a) $c=\frac34$. (b) $\frac34\left[x-\frac{x^3}3\right]_{-1/2}^{1/2}=\frac34\cdot2\left(\frac12-\frac1{24}\right)=\frac{11}{16}=0.6875$. (c) $E[X]=0$ por simetría;
$\mathrm{Var}(X)=\frac34\left(\frac23-\frac25\right)=\frac34\cdot\frac4{15}=\frac15$, así que $\sigma=0.447$.

</details>

**5 ★★.** El tiempo de vida de un muón en reposo tiene densidad $f(t)=\frac1\tau e^{-t/\tau}$ para $t\ge0$, con $\tau=2.2$ μs. (a) Encuentra $F(t)$.
(b) ¿Qué probabilidad hay de que dure más de $5$ μs? (c) Encuentra la mediana y compárala con
$E[T]=\tau$. (d) Escribe una línea de Python que simule $1000$ tiempos de vida con la transformada inversa.

<details>
<summary>Pista 1</summary>

(a) $F(t)=\int_0^t\frac1\tau e^{-s/\tau}ds$. (b) $P(T>5)=1-F(5)$.

</details>

<details>
<summary>Pista 2</summary>

(c) Despeja $t$ en $1-e^{-t/\tau}=\frac12$. (d) Despeja $t$ en $u=1-e^{-t/\tau}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $F(t)=1-e^{-t/\tau}$. (b) $e^{-5/2.2}=e^{-2.27}=0.103$. (c) $t_{1/2}=\tau\ln2=1.52$ μs, menor que $\tau=2.2$ μs: la densidad tiene cola a la derecha. Es la
relación entre la vida media $\tau$ y el **período de semidesintegración** $t_{1/2}$ que se usa en física nuclear. $E[T]=\tau$ es una integral por partes
(Integral U2A, ejercicio 10). (d) `t = -2.2 * np.log(1 - np.random.default_rng(0).uniform(size=1000))`. Es la distribución exponencial de la
[U06B](u06b-modelos-continuos.ipynb).

</details>

**6 ★★.** (a) Un sensor de temperatura lee $X$ con $E[X]=20.0\ °$C y $\sigma=0.5\ °$C. ¿Media y desviación estándar en °F? (b) Se conectan en serie
$9$ resistencias independientes con media $47\ \Omega$ y $\sigma=1.5\ \Omega$ cada una. ¿Media y desviación estándar de la total? ¿Y de la dispersión
relativa, comparada con la de una sola?

<details>
<summary>Pista 1</summary>

(a) $Y=1.8X+32$. (b) Las medias se suman siempre; las varianzas, porque son independientes.

</details>

<details>
<summary>Solución completa</summary>

(a) $68.0\ °$F y $0.9\ °$F. (b) Media $9\cdot47=423\ \Omega$; $\sigma=\sqrt{9\cdot1.5^2}=4.5\ \Omega$. Dispersión relativa: $\frac{4.5}{423}=1.06\,\%$, frente a
$\frac{1.5}{47}=3.19\,\%$ de una sola, $3=\sqrt9$ veces menos.

</details>

**7 ★★.** Una variable discreta tiene $F(x)=0$ para $x<1$; $0.2$ para $1\le x<2$; $0.5$ para $2\le x<4$; $0.9$ para $4\le x<5$; y $1$ para $x\ge5$. (a)
¿Qué valores toma y con qué probabilidades? (b) Calcula $P(2\le X\le4)$ y $P(2<X<5)$. (c) ¿Cuál es la mediana?

<details>
<summary>Pista 1</summary>

Los valores posibles son donde $F$ salta, y $p(x)$ es la altura del salto.

</details>

<details>
<summary>Pista 2</summary>

(b) Con una discreta sí importa si el borde se incluye: suma $p(x)$ sobre los valores que caen dentro.

</details>

<details>
<summary>Solución completa</summary>

(a) $p(1)=0.2$, $p(2)=0.3$, $p(4)=0.4$, $p(5)=0.1$. (b) $P(2\le X\le4)=0.3+0.4=0.7$; $P(2<X<5)=p(4)=0.4$. (c) El menor $x$ con $F(x)\ge0.5$: $x=2$.

</details>

**8 ★★.** Con el modelo de juguete, $F(x)=\frac{x^3}8$ en $[0,2]$, encuentra los cuartiles $x_{0.25}$ y $x_{0.75}$, el rango intercuartílico y la
probabilidad de que $X$ caiga a menos de una desviación estándar de la media ($\sigma=0.39$).

<details>
<summary>Pista 1</summary>

$x_q=\sqrt[3]{8q}=2\sqrt[3]q$. Para la última parte, $P(\mu-\sigma\le X\le\mu+\sigma)=F(1.89)-F(1.11)$.

</details>

<details>
<summary>Solución completa</summary>

$x_{0.25}=2\cdot0.630=1.260$ y $x_{0.75}=2\cdot0.909=1.817$; $\text{RIC}=0.557$. $F(1.887)-F(1.113)=\frac{6.72-1.38}{8}=0.67$. (Para la normal sería $0.68$;
el número cambia con la forma de la distribución.)

</details>

**9 ★★.** (a) Escribe la densidad uniforme en $[0,0.5]$ y comprueba que vale $2$ en ese intervalo. ¿Contradice eso que las probabilidades no pasan de
$1$? (b) Si $X$ se mide en metros, ¿en qué unidades está $f$? ¿Y si se pasa a centímetros, $Y=100X$? ¿Cuánto vale la densidad de $Y$?

<details>
<summary>Pista 1</summary>

La densidad uniforme en $[a,b]$ es constante, y el área total debe ser $1$.

</details>

<details>
<summary>Pista 2</summary>

(b) $Y$ es uniforme en $[0,50]$ cm. ¿Qué altura necesita para que el área sea $1$?

</details>

<details>
<summary>Solución completa</summary>

(a) $f(x)=\frac1{0.5-0}=2$ en $[0,0.5]$. No contradice nada: la probabilidad es el área, $2\cdot0.5=1$, y la de cualquier subintervalo es $2\cdot\text{ancho}\le1$.
(b) En $1/\text{m}$. $Y$ tiene densidad $\frac1{50}=0.02\ \text{cm}^{-1}$: la densidad cambia de valor al cambiar de unidades, la probabilidad no.

</details>

**10 ★★★.** **¿Dónde está el péndulo?** Un oscilador armónico se mueve como $x(t)=A\sin\omega t$. Se toma una foto en un instante al azar. (a) Argumenta
que la probabilidad de encontrarlo en $[x,x+dx]$ es proporcional al tiempo que pasa allí, $dt=\frac{dx}{|v|}$, y deduce que $f(x)=\frac{1}{\pi\sqrt{A^2-x^2}}$
para $|x|<A$. (b) Verifica que integra $1$. (c) Calcula $E[X]$ y $E[X^2]$. (d) ¿Dónde es más probable encontrarlo, y por qué tiene sentido físico?

<details>
<summary>Pista 1</summary>

(a) $|v|=A\omega|\cos\omega t|=\omega\sqrt{A^2-x^2}$. En medio período (de $-A$ a $A$), que dura $\frac\pi\omega$, pasa una vez por cada $x$; normaliza con ese
tiempo.

</details>

<details>
<summary>Pista 2</summary>

(b) $\int\frac{dx}{\sqrt{A^2-x^2}}=\arcsin\frac xA$. (c) Para $E[X^2]$ usa $x=A\sin\theta$: queda $\frac{A^2}\pi\int_{-\pi/2}^{\pi/2}\sin^2\theta\,d\theta$.

</details>

<details>
<summary>Solución completa</summary>

(a) $f(x)\,dx=\frac{dt}{\pi/\omega}=\frac{\omega}{\pi}\cdot\frac{dx}{\omega\sqrt{A^2-x^2}}$, que da la fórmula. (b) $\frac1\pi\left[\arcsin\frac xA\right]_{-A}^A=\frac1\pi\cdot\pi=1$
(es una integral impropia en los dos bordes, pero converge). (c) $E[X]=0$ por simetría; $E[X^2]=\frac{A^2}\pi\cdot\frac\pi2=\frac{A^2}2$, así que $\sigma=\frac A{\sqrt2}$:
es el valor eficaz (RMS) de una señal sinusoidal. (d) Cerca de los extremos $\pm A$, donde $f\to\infty$: allí el oscilador frena, se detiene y se devuelve,
y pasa más tiempo. En el centro va más rápido y es donde menos se lo encuentra.

</details>

**11 ★★★.** (a) Demuestra que $\mathrm{Var}(X)=E[X^2]-\mu^2$ usando la linealidad de la esperanza. (b) Demuestra que $E[aX+b]=aE[X]+b$ y
$\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$ para una continua. (c) Demuestra que $E[(X-c)^2]=\mathrm{Var}(X)+(\mu-c)^2$ y explica qué teorema de mecánica es.

<details>
<summary>Pista 1</summary>

(a) Desarrolla $(X-\mu)^2=X^2-2\mu X+\mu^2$ y toma esperanza término a término; $\mu$ es una constante.

</details>

<details>
<summary>Pista 2</summary>

(b) $E[aX+b]=\int(ax+b)f(x)\,dx$; separa la integral y usa $\int f=1$. (c) Escribe $X-c=(X-\mu)+(\mu-c)$, como en el ejercicio 10 de la U02.

</details>

<details>
<summary>Solución completa</summary>

(a) $E[(X-\mu)^2]=E[X^2]-2\mu E[X]+\mu^2=E[X^2]-2\mu^2+\mu^2=E[X^2]-\mu^2$. (b) $\int(ax+b)f\,dx=a\int xf\,dx+b\int f\,dx=a\mu+b$. Entonces
$(aX+b)-(a\mu+b)=a(X-\mu)$ y $\mathrm{Var}(aX+b)=E[a^2(X-\mu)^2]=a^2\mathrm{Var}(X)$. (c) $E[(X-c)^2]=E[(X-\mu)^2]+2(\mu-c)E[X-\mu]+(\mu-c)^2$, y
$E[X-\mu]=0$. Es el **teorema de los ejes paralelos** (Steiner): el momento de inercia respecto a un eje a distancia $d$ del centro de masa es el del
centro de masa más $Md^2$. Y dice que $c=\mu$ es el número que mejor "predice" $X$ en el sentido de los cuadrados.

</details>

## Errores comunes

- **Leer $f(x)$ como una probabilidad.** Es una densidad; la probabilidad es un área.
- **Olvidar normalizar** una densidad o una función de probabilidad antes de usarla.
- **Calcular $\mathrm{Var}(X)$ como $E[X]^2$** o como $E[X^2]$ solo: es la diferencia, $E[X^2]-E[X]^2$.
- **Sumar desviaciones estándar** de variables independientes. Se suman las varianzas.
- **Escribir $\mathrm{Var}(aX+b)=a\,\mathrm{Var}(X)+b$.** La constante no cambia la dispersión, y el factor sale al cuadrado.
- **Tratar igual $<$ y $\le$ con una discreta.** Con una continua da lo mismo; con una discreta no.
- **Confundir la mediana con la esperanza** cuando la distribución es sesgada (la vida media del muón frente a su semidesintegración).

## Quiz

```{quiz} U05 · Variables aleatorias
? $X$ toma los valores $0$, $1$ y $2$ con probabilidades $0.2$, $0.5$ y $0.3$. ¿Cuánto vale $E[X]$?
= 1.1
> $0\cdot0.2+1\cdot0.5+2\cdot0.3=1.1$.

? Con la misma $X$, ¿cuánto vale $\mathrm{Var}(X)$?
= 0.49 ~ 1%
> $E[X^2]=0.5+4\cdot0.3=1.7$ y $1.7-1.1^2=0.49$.

? Si $f(x)=c\,x$ en $[0,2]$, ¿cuánto vale $c$?
= 0.5
> $\int_0^2c\,x\,dx=2c=1$.

? Para una variable continua, $P(X=3)$ vale:
- [x] $0$
- [ ] $f(3)$ :: $f(3)$ es una densidad, no una probabilidad.
- [ ] $F(3)$ :: Esa es $P(X\le3)$.
> Un punto tiene área cero bajo cualquier densidad.

? $\mathrm{Var}(X)=4$. ¿Cuánto vale la desviación estándar de $Y=3-2X$?
= 4
> $\mathrm{Var}(Y)=(-2)^2\cdot4=16$ y $\sigma_Y=4$.

? $X$ y $Y$ son independientes con $\sigma_X=3$ y $\sigma_Y=4$. ¿Cuánto vale $\sigma_{X+Y}$?
= 5
> $\sqrt{9+16}=5$, no $7$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Discreta frente a continua</summary>

Discreta: $p(x)=P(X=x)\ge0$, $\sum p(x)=1$. Continua: densidad $f\ge0$, $\int f=1$, $P(a\le X\le b)=\int_a^bf$, $P(X=a)=0$; $f$ tiene unidades $1/[x]$ y
puede pasar de $1$.

</details>

<details>
<summary>🃏 Acumulada</summary>

$F(x)=P(X\le x)$, crece de $0$ a $1$; $P(a<X\le b)=F(b)-F(a)$. Discreta: escalera con saltos $p(x)$. Continua: $F(x)=\int_{-\infty}^xf$ y $F'=f$.

</details>

<details>
<summary>🃏 Esperanza</summary>

$E[X]=\sum xp(x)=\int xf(x)\,dx$, el centro de masa. $E[g(X)]=\sum g(x)p(x)=\int g(x)f(x)\,dx$. Puede no existir (Cauchy).

</details>

<details>
<summary>🃏 Varianza</summary>

$\mathrm{Var}(X)=E[(X-\mu)^2]=E[X^2]-\mu^2$, el momento de inercia. $\sigma=\sqrt{\mathrm{Var}}$. Independientes: $\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)$,
suma en cuadratura.

</details>

<details>
<summary>🃏 Linealidad y percentiles</summary>

$E[aX+b]=aE[X]+b$, $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$; $Z=\frac{X-\mu}\sigma$ tiene media $0$ y varianza $1$. Percentil: $F(x_q)=q$ (discreta: el menor $x$
con $F(x)\ge q$). Transformada inversa: $X=F^{-1}(U)$.

</details>

## Para leer más

- **Ross**, *A First Course in Probability*: el capítulo de variables aleatorias (discretas, esperanza, varianza, con la función de distribución
  acumulada) y el de variables aleatorias continuas (densidad, esperanza de una continua y la distribución de una función de $X$). La propiedad
  $E[X+Y]=E[X]+E[Y]$ y la varianza de una suma están en el de propiedades de la esperanza.
- **DeGroot**, *Probability and Statistics*: el capítulo de variables aleatorias y distribuciones y el de esperanza (con la varianza, los momentos y la
  mediana como el valor que minimiza el error absoluto). Tienes su manual de soluciones.
- La documentación de SciPy, `scipy.stats.rv_continuous` (cada distribución tiene `.pdf`, `.cdf`, `.ppf` para percentiles, `.mean` y `.var`), y de
  `scipy.integrate.quad`, para comprobar integrales de densidades.
