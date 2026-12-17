# U06B · Modelos continuos: uniforme, exponencial y normal

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U05](u05-variables-aleatorias.ipynb) (densidad, acumulada, esperanza, estandarización) y
[U06A](u06a-modelos-discretos.ipynb) (Poisson). Integrales impropias e integración por partes de Cálculo Integral.
**Al terminar podrás:** reconocer cuándo una variable continua es uniforme, exponencial o normal, calcular probabilidades y percentiles con sus fórmulas,
con la tabla de la normal y con `scipy.stats`, explicar por qué el tiempo entre conteos de una Poisson es exponencial, estandarizar cualquier normal y usar
la normal para aproximar una binomial o una Poisson.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · 🟢 NÚCLEO

La U06A hizo con las variables discretas lo que esta unidad hace con las continuas: unas pocas densidades aparecen una y otra vez, y cada una responde a
una situación reconocible.

| Situación | Modelo | Parámetros | Media | Varianza |
|---|---|---|---|---|
| cualquier valor de un intervalo, sin preferencia | uniforme | $a,\ b$ | $\frac{a+b}2$ | $\frac{(b-a)^2}{12}$ |
| tiempo de espera hasta un evento que llega al azar | exponencial | $\lambda$ | $\frac1\lambda$ | $\frac1{\lambda^2}$ |
| suma de muchos efectos pequeños e independientes | normal | $\mu,\ \sigma$ | $\mu$ | $\sigma^2$ |

La normal es la protagonista de todo lo que sigue: los errores de medición, las medias muestrales de la U07 y los intervalos de la U08 viven en ella.

```{code-cell}
:tags: [hide-input]
fig, axs = plt.subplots(1, 3, figsize=(11, 3.2))
x = np.linspace(-0.5, 2.5, 600)
f = np.where((x >= 0) & (x <= 2), 0.5, 0)
axs[0].plot(x, f, color="C0", lw=2); axs[0].fill_between(x, f, color="C0", alpha=0.2)
axs[0].set_title("uniforme en [0, 2]", fontsize=10); axs[0].set_ylim(0, 0.8)
x = np.linspace(0, 6, 600)
axs[1].plot(x, np.exp(-x), color="C1", lw=2); axs[1].fill_between(x, np.exp(-x), color="C1", alpha=0.2)
axs[1].set_title("exponencial, λ = 1", fontsize=10)
x = np.linspace(-4, 4, 600)
axs[2].plot(x, stats.norm.pdf(x), color="C2", lw=2); axs[2].fill_between(x, stats.norm.pdf(x), color="C2", alpha=0.2)
axs[2].set_title("normal, μ = 0, σ = 1", fontsize=10)
for ax, m in zip(axs, [1, 1, 0]):
    ax.axvline(m, color="k", ls="--", lw=1); ax.set_xlabel("x"); ax.grid(alpha=0.3)
axs[0].set_ylabel("densidad f(x)")
plt.tight_layout(); plt.show()
```

La línea punteada marca la media. En la exponencial la media ($1$) queda a la derecha del pico, porque la cola larga la arrastra; en la uniforme y la
normal coincide con el centro.

## 1. Uniforme · 🟢 NÚCLEO

$X\sim U(a,b)$ si su densidad es constante en el intervalo:

$$f(x)=\frac{1}{b-a}\ \ (a\le x\le b),\qquad F(x)=\frac{x-a}{b-a},\qquad E[X]=\frac{a+b}{2},\qquad\mathrm{Var}(X)=\frac{(b-a)^2}{12}.$$

La probabilidad de un subintervalo es su longitud dividida por $b-a$. La varianza sale de $E[X^2]=\frac{1}{b-a}\int_a^bx^2dx=\frac{a^2+ab+b^2}{3}$ y
restar $\left(\frac{a+b}2\right)^2$.

**El error de redondeo de un instrumento.** Un multímetro que muestra dos decimales redondea la lectura al $0.01$ más cercano. Si no sabes nada más, el
error de redondeo es uniforme entre $-0.005$ y $0.005$, y su desviación estándar es

$$\sigma=\frac{\Delta}{\sqrt{12}}=0.29\,\Delta,$$

con $\Delta=0.01$ la resolución. Por eso muchas guías de laboratorio toman $\frac{\Delta}{\sqrt{12}}$ (o $\frac\Delta{2\sqrt3}$, que es lo mismo) como la
incertidumbre por resolución, y no $\frac\Delta2$: la mitad de la resolución es el error **máximo**, no el típico.

## 2. Exponencial: el tiempo de espera · 🟢 NÚCLEO

$T\sim\mathrm{Exp}(\lambda)$, con $\lambda>0$, si

$$f(t)=\lambda e^{-\lambda t}\ \ (t\ge0),\qquad F(t)=1-e^{-\lambda t},\qquad P(T>t)=e^{-\lambda t},\qquad E[T]=\frac1\lambda,\qquad\mathrm{Var}(T)=\frac1{\lambda^2}.$$

En física es más común escribirla con la **vida media** $\tau=\frac1\lambda$: $f(t)=\frac1\tau e^{-t/\tau}$ y $P(T>t)=e^{-t/\tau}$. La mediana, el tiempo que
la mitad de los núcleos tarda en decaer, es el **semiperíodo** $t_{1/2}=\tau\ln2=0.693\,\tau$, menor que la media.

> 🔗 **Conexión con Cálculo Integral.** Que $\int_0^\infty\lambda e^{-\lambda t}dt=1$ es el ejemplo 6 de la
> [U2C de Integral](../integral/u2c-fracciones-impropias.ipynb), una integral impropia. La media $\int_0^\infty t\,\frac1\tau e^{-t/\tau}dt=\tau$ es el
> ejercicio 10 de la [U2A](../integral/u2a-sustitucion-partes.ipynb), por partes con $u=t$ y $dv=\frac1\tau e^{-t/\tau}dt$. Y $E[T^2]=2\tau^2$ sale de
> integrar por partes dos veces, de donde $\mathrm{Var}(T)=2\tau^2-\tau^2=\tau^2$.

**Por qué aparece.** Si los eventos llegan como una Poisson con tasa $r$, "el primer evento llega después de $t$" quiere decir "no hubo ningún evento en
$[0,t]$". Con la Poisson de la U06A, $\lambda_{\text{Poisson}}=rt$:

$$P(T>t)=P(\text{0 eventos en }t)=e^{-rt}.$$

Es la cola de una exponencial con $\lambda=r$. **Conteos de Poisson y tiempos exponenciales son dos caras del mismo proceso**: el número de cuentas en un
intervalo es Poisson, y el tiempo entre una cuenta y la siguiente es exponencial con media $\frac1r$. La figura lo comprueba con una simulación: se
generan $1000$ cuentas a $2$ por segundo y se hace el histograma de los tiempos entre ellas.

```{code-cell}
:tags: [hide-input]
_g = np.random.default_rng(6)
r = 2.0
llegadas = np.sort(_g.uniform(0, 500, 1000))          # 1000 eventos al azar en 500 s: tasa 2 por segundo
gaps = np.diff(llegadas)
fig, ax = plt.subplots(figsize=(8, 3.4))
ax.hist(gaps, bins=np.arange(0, 3.01, 0.1), density=True, color="C0", alpha=0.6, edgecolor="white",
        label=f"tiempos entre cuentas simulados (media {gaps.mean():.3f} s)")
t = np.linspace(0, 3, 300)
ax.plot(t, r * np.exp(-r * t), color="C1", lw=2, label="exponencial con λ = 2 por segundo (media 0.5 s)")
ax.set_xlabel("tiempo entre cuentas consecutivas (s)"); ax.set_ylabel("densidad"); ax.grid(alpha=0.3)
ax.legend(fontsize=9); plt.tight_layout(); plt.show()
```

Los tiempos cortos son los más probables: las cuentas tienden a "amontonarse" aunque llegan completamente al azar. Un detector con tiempo muerto pierde
justo esas cuentas seguidas.

**Sin memoria.** $P(T>s+t\mid T>s)=\frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}=P(T>t)$. Un núcleo que ya sobrevivió una hora no está "más cerca"
de decaer: su futuro es el de uno recién formado. Es la versión continua de la geométrica de la U06A, y es la única densidad continua con esta propiedad.
Por eso la exponencial **no** sirve para la vida de cosas que se desgastan, como un rodamiento o una batería.

**Ejemplo.** El muón en reposo tiene $\tau=2.2\ \mu$s. La fracción que sobrevive más de $5\ \mu$s es $e^{-5/2.2}=0.103$, y la mitad decae antes de
$t_{1/2}=2.2\ln2=1.52\ \mu$s.

## 3. Normal · 🟢 NÚCLEO

$X\sim N(\mu,\sigma^2)$ si

$$f(x)=\frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{(x-\mu)^2}{2\sigma^2}},\qquad -\infty<x<\infty,\qquad E[X]=\mu,\qquad\mathrm{Var}(X)=\sigma^2.$$

Es simétrica alrededor de $\mu$, tiene su único máximo en $\mu$ y sus puntos de inflexión en $\mu\pm\sigma$: $\sigma$ es literalmente el ancho de la campana.
Sus colas caen muy rápido, y de ahí la **regla 68-95-99.7**:

$$P(|X-\mu|<\sigma)=0.683,\qquad P(|X-\mu|<2\sigma)=0.954,\qquad P(|X-\mu|<3\sigma)=0.997.$$

Un dato a más de $3\sigma$ de la media sale en $3$ de cada $1000$ mediciones; si lo ves seguido, algo no es normal en tus datos.

¿Por qué es tan común? Un error de medición suele ser la **suma** de muchos efectos pequeños e independientes (vibraciones, ruido eléctrico, cambios de
temperatura, el pulso de quien mide). El teorema central del límite de la [U07](u07-muestreo-tcl.ipynb) dice que una suma así es casi normal, sea cual sea
la distribución de cada efecto.

> 🔗 **Conexión con Cálculo Integral y Vectorial.** $\int_{-\infty}^\infty e^{-x^2}dx$ no tiene primitiva elemental; el ejemplo 8 de la
> [U2C de Integral](../integral/u2c-fracciones-impropias.ipynb) muestra que converge, y el ejemplo 5 de la
> [U04 de Vectorial](../vectorial/u04-integrales-dobles.ipynb) la calcula elevándola al cuadrado y pasando a polares: vale $\sqrt\pi$. Con el cambio
> de variable $u=\frac{x-\mu}{\sigma\sqrt2}$, $\int e^{-(x-\mu)^2/2\sigma^2}dx=\sigma\sqrt2\cdot\sqrt\pi$, y de ahí el factor $\frac{1}{\sigma\sqrt{2\pi}}$ que
> hace que el área total sea $1$ (ejercicio 10).

> 🔗 **Conexión con Oscilaciones y Ondas.** La misma campana, sin normalizar, es el pulso gaussiano de la
> [U08B de Oscilaciones](../oscilaciones/u08b-paquetes-incertidumbre.ipynb). Su transformada de Fourier es otra gaussiana de ancho $\frac1{\sigma_t}$, y el
> producto $\sigma_t\sigma_\omega=1$ es la relación de incertidumbre de esa unidad. Allí $\sigma_t$ es la duración del pulso; aquí, la desviación estándar.

## 4. Estandarización y la tabla de la normal · 🟢 NÚCLEO

Si $X\sim N(\mu,\sigma^2)$, entonces

$$Z=\frac{X-\mu}{\sigma}\sim N(0,1),$$

la **normal estándar** (es la estandarización de la U05, y lo nuevo es que el resultado sigue siendo normal). Su acumulada se llama $\Phi(z)=P(Z\le z)$
y no tiene fórmula cerrada: se lee en una tabla o se calcula con `stats.norm.cdf(z)`. Toda pregunta sobre cualquier normal se reduce a $\Phi$:

$$P(a<X<b)=\Phi\!\left(\frac{b-\mu}{\sigma}\right)-\Phi\!\left(\frac{a-\mu}{\sigma}\right).$$

Como la campana es simétrica, $\Phi(-z)=1-\Phi(z)$, y la tabla solo necesita $z\ge0$.

**Ejemplo.** Las resistencias de un lote siguen $N(100\ \Omega,\ (2\ \Omega)^2)$.

- $P(R>103)$: $z=\frac{103-100}{2}=1.5$, y $1-\Phi(1.5)=1-0.9332=0.0668$. Un $6.7\,\%$.
- $P(97<R<103)=\Phi(1.5)-\Phi(-1.5)=2(0.9332)-1=0.866$.
- **Al revés, un percentil:** ¿bajo qué valor queda el $95\,\%$ del lote? Se busca en el **interior** de la tabla $\Phi(z)=0.95$, que da $z=1.645$, y se
  deshace la estandarización: $R=100+1.645\cdot2=103.3\ \Omega$.

Tres valores de $z$ se usan tanto que vale la pena saberlos de memoria: $z_{0.95}=1.645$, $z_{0.975}=1.960$ y $z_{0.995}=2.576$. El segundo dice que el
$95\,\%$ central de una normal está en $\mu\pm1.96\sigma$, y es el número detrás de los intervalos de la U08.

<details>
<summary>📋 Tabla de la normal estándar, Φ(z) = P(Z ≤ z)</summary>

La fila da $z$ hasta el primer decimal y la columna el segundo. Por ejemplo, $\Phi(1.96)$ está en la fila $1.9$, columna $.06$: $0.9750$. Para $z$ negativo,
$\Phi(-z)=1-\Phi(z)$.

| $z$ | .00 | .01 | .02 | .03 | .04 | .05 | .06 | .07 | .08 | .09 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.5000 | 0.5040 | 0.5080 | 0.5120 | 0.5160 | 0.5199 | 0.5239 | 0.5279 | 0.5319 | 0.5359 |
| 0.1 | 0.5398 | 0.5438 | 0.5478 | 0.5517 | 0.5557 | 0.5596 | 0.5636 | 0.5675 | 0.5714 | 0.5753 |
| 0.2 | 0.5793 | 0.5832 | 0.5871 | 0.5910 | 0.5948 | 0.5987 | 0.6026 | 0.6064 | 0.6103 | 0.6141 |
| 0.3 | 0.6179 | 0.6217 | 0.6255 | 0.6293 | 0.6331 | 0.6368 | 0.6406 | 0.6443 | 0.6480 | 0.6517 |
| 0.4 | 0.6554 | 0.6591 | 0.6628 | 0.6664 | 0.6700 | 0.6736 | 0.6772 | 0.6808 | 0.6844 | 0.6879 |
| 0.5 | 0.6915 | 0.6950 | 0.6985 | 0.7019 | 0.7054 | 0.7088 | 0.7123 | 0.7157 | 0.7190 | 0.7224 |
| 0.6 | 0.7257 | 0.7291 | 0.7324 | 0.7357 | 0.7389 | 0.7422 | 0.7454 | 0.7486 | 0.7517 | 0.7549 |
| 0.7 | 0.7580 | 0.7611 | 0.7642 | 0.7673 | 0.7704 | 0.7734 | 0.7764 | 0.7794 | 0.7823 | 0.7852 |
| 0.8 | 0.7881 | 0.7910 | 0.7939 | 0.7967 | 0.7995 | 0.8023 | 0.8051 | 0.8078 | 0.8106 | 0.8133 |
| 0.9 | 0.8159 | 0.8186 | 0.8212 | 0.8238 | 0.8264 | 0.8289 | 0.8315 | 0.8340 | 0.8365 | 0.8389 |
| 1.0 | 0.8413 | 0.8438 | 0.8461 | 0.8485 | 0.8508 | 0.8531 | 0.8554 | 0.8577 | 0.8599 | 0.8621 |
| 1.1 | 0.8643 | 0.8665 | 0.8686 | 0.8708 | 0.8729 | 0.8749 | 0.8770 | 0.8790 | 0.8810 | 0.8830 |
| 1.2 | 0.8849 | 0.8869 | 0.8888 | 0.8907 | 0.8925 | 0.8944 | 0.8962 | 0.8980 | 0.8997 | 0.9015 |
| 1.3 | 0.9032 | 0.9049 | 0.9066 | 0.9082 | 0.9099 | 0.9115 | 0.9131 | 0.9147 | 0.9162 | 0.9177 |
| 1.4 | 0.9192 | 0.9207 | 0.9222 | 0.9236 | 0.9251 | 0.9265 | 0.9279 | 0.9292 | 0.9306 | 0.9319 |
| 1.5 | 0.9332 | 0.9345 | 0.9357 | 0.9370 | 0.9382 | 0.9394 | 0.9406 | 0.9418 | 0.9429 | 0.9441 |
| 1.6 | 0.9452 | 0.9463 | 0.9474 | 0.9484 | 0.9495 | 0.9505 | 0.9515 | 0.9525 | 0.9535 | 0.9545 |
| 1.7 | 0.9554 | 0.9564 | 0.9573 | 0.9582 | 0.9591 | 0.9599 | 0.9608 | 0.9616 | 0.9625 | 0.9633 |
| 1.8 | 0.9641 | 0.9649 | 0.9656 | 0.9664 | 0.9671 | 0.9678 | 0.9686 | 0.9693 | 0.9699 | 0.9706 |
| 1.9 | 0.9713 | 0.9719 | 0.9726 | 0.9732 | 0.9738 | 0.9744 | 0.9750 | 0.9756 | 0.9761 | 0.9767 |
| 2.0 | 0.9772 | 0.9778 | 0.9783 | 0.9788 | 0.9793 | 0.9798 | 0.9803 | 0.9808 | 0.9812 | 0.9817 |
| 2.1 | 0.9821 | 0.9826 | 0.9830 | 0.9834 | 0.9838 | 0.9842 | 0.9846 | 0.9850 | 0.9854 | 0.9857 |
| 2.2 | 0.9861 | 0.9864 | 0.9868 | 0.9871 | 0.9875 | 0.9878 | 0.9881 | 0.9884 | 0.9887 | 0.9890 |
| 2.3 | 0.9893 | 0.9896 | 0.9898 | 0.9901 | 0.9904 | 0.9906 | 0.9909 | 0.9911 | 0.9913 | 0.9916 |
| 2.4 | 0.9918 | 0.9920 | 0.9922 | 0.9925 | 0.9927 | 0.9929 | 0.9931 | 0.9932 | 0.9934 | 0.9936 |
| 2.5 | 0.9938 | 0.9940 | 0.9941 | 0.9943 | 0.9945 | 0.9946 | 0.9948 | 0.9949 | 0.9951 | 0.9952 |
| 2.6 | 0.9953 | 0.9955 | 0.9956 | 0.9957 | 0.9959 | 0.9960 | 0.9961 | 0.9962 | 0.9963 | 0.9964 |
| 2.7 | 0.9965 | 0.9966 | 0.9967 | 0.9968 | 0.9969 | 0.9970 | 0.9971 | 0.9972 | 0.9973 | 0.9974 |
| 2.8 | 0.9974 | 0.9975 | 0.9976 | 0.9977 | 0.9977 | 0.9978 | 0.9979 | 0.9979 | 0.9980 | 0.9981 |
| 2.9 | 0.9981 | 0.9982 | 0.9982 | 0.9983 | 0.9984 | 0.9984 | 0.9985 | 0.9985 | 0.9986 | 0.9986 |
| 3.0 | 0.9987 | 0.9987 | 0.9987 | 0.9988 | 0.9988 | 0.9989 | 0.9989 | 0.9989 | 0.9990 | 0.9990 |

</details>

En Python: `stats.norm(mu, sigma).cdf(x)` da $P(X\le x)$, `.sf(x)` da $P(X>x)$ y `.ppf(q)` da el percentil $q$ (la tabla leída al revés).

## Simulación: áreas bajo la normal

Escoge $\mu$, $\sigma$ y un intervalo $[a,b]$. El área sombreada es $P(a<X<b)$. El título muestra los valores estandarizados de $a$ y $b$ y las dos
lecturas de $\Phi$ que darían esa área con la tabla. Prueba $a=\mu-\sigma$, $b=\mu+\sigma$ con cualquier $\mu$ y $\sigma$: siempre sale $0.683$.

```{code-cell}
:tags: [hide-input]
def dibujar_normal(mu=100.0, sigma=2.0, a=97.0, b=103.0):
    if b < a:
        a, b = b, a
    x = np.linspace(mu - 4.5 * sigma, mu + 4.5 * sigma, 800)
    f = stats.norm(mu, sigma).pdf(x)
    za, zb = (a - mu) / sigma, (b - mu) / sigma
    area = stats.norm.cdf(zb) - stats.norm.cdf(za)
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.plot(x, f, color="C0", lw=2)
    m = (x >= a) & (x <= b)
    ax.fill_between(x[m], f[m], color="C1", alpha=0.5, label=f"P({a:.1f} < X < {b:.1f}) = {area:.4f}")
    for k in range(-3, 4):
        ax.axvline(mu + k * sigma, color="gray", lw=0.6, ls=":")
    ax.set_xlim(x[0], x[-1]); ax.set_ylim(0, 1.15 * f.max())
    ax.set_xlabel("x  (líneas grises: μ, μ ± σ, μ ± 2σ, μ ± 3σ)"); ax.set_ylabel("densidad f(x)")
    ax.set_title(f"z_a = {za:.2f},  z_b = {zb:.2f}:   Φ({zb:.2f}) − Φ({za:.2f}) = "
                 f"{stats.norm.cdf(zb):.4f} − {stats.norm.cdf(za):.4f}", fontsize=10)
    ax.legend(fontsize=9, loc="upper right"); plt.tight_layout(); plt.show()

dibujar_normal()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_normal,
         mu=FloatSlider(min=-10, max=110, step=0.5, value=100, description="μ"),
         sigma=FloatSlider(min=0.5, max=10, step=0.1, value=2, description="σ"),
         a=FloatSlider(min=-30, max=140, step=0.1, value=97, description="a"),
         b=FloatSlider(min=-30, max=140, step=0.1, value=103, description="b"));
```

## 5. La normal como aproximación · 🔵 PROFUNDIZACIÓN

Una binomial con $n$ grande, o una Poisson con $\lambda$ grande, tiene forma de campana. Si $np(1-p)\gtrsim10$, se puede aproximar
$\mathrm{Bin}(n,p)\approx N\big(np,\ np(1-p)\big)$, y si $\lambda\gtrsim20$, $\mathrm{Poisson}(\lambda)\approx N(\lambda,\lambda)$.

Hay un detalle: la variable discreta solo toma enteros, y $P(X\le45)$ incluye todo el palito del $45$, que la campana reparte entre $44.5$ y $45.5$. La
**corrección por continuidad** mueve el límite medio punto:

$$P(X\le k)\approx\Phi\!\left(\frac{k+0.5-\mu}{\sigma}\right).$$

**Ejemplo.** $X\sim\mathrm{Bin}(100,0.5)$, con $\mu=50$ y $\sigma=5$. Exacto, $P(X\le45)=0.1841$. Con la corrección, $\Phi\!\left(\frac{45.5-50}{5}\right)=\Phi(-0.9)=0.1841$;
sin ella, $\Phi(-1)=0.1587$, un $14\,\%$ menos. Con un computador ya no hace falta aproximar, pero esta idea es la puerta a la U07: **la suma de muchas
variables independientes es casi normal**. Una binomial es la suma de $n$ Bernoulli.

## 6. Dos variables continuas a la vez · 🔵 PROFUNDIZACIÓN

Con dos variables continuas $(X,Y)$ se usa una **densidad conjunta** $f(x,y)\ge0$ con $\iint f\,dA=1$ sobre todo el plano, y la probabilidad de una región
es un volumen:

$$P\big((X,Y)\in D\big)=\iint_Df(x,y)\,dA.$$

Si $X$ y $Y$ son independientes, la conjunta es el producto de las densidades: $f(x,y)=f_X(x)\,f_Y(y)$.

> 🔗 **Conexión con Cálculo Vectorial.** Esta es la "densidad de probabilidad conjunta" de la [U04 de Vectorial](../vectorial/u04-integrales-dobles.ipynb):
> todo lo que aprendiste allí sobre rebanar regiones y cambiar a polares sirve para calcular probabilidades. El ejercicio 10 de esa unidad,
> $P(X<Y)$ para dos tiempos de falla exponenciales, da $\frac13$.

**Ejemplo (el blanco).** Los impactos en un blanco tienen coordenadas $X$, $Y$ independientes, cada una $N(0,\sigma^2)$. La conjunta
$\frac{1}{2\pi\sigma^2}e^{-(x^2+y^2)/2\sigma^2}$ solo depende de $r^2=x^2+y^2$, y en polares:

$$P(R\le r)=\int_0^{2\pi}\!\!\int_0^r\frac{1}{2\pi\sigma^2}e^{-\rho^2/2\sigma^2}\rho\,d\rho\,d\theta=1-e^{-r^2/2\sigma^2}.$$

Dentro de un círculo de radio $\sigma$ cae solo el $39\,\%$ de los impactos, aunque en cada eje el $68\,\%$ está a menos de $\sigma$. En dos dimensiones es
más difícil estar cerca del centro en las dos direcciones a la vez.

## Ejercicios

**1 ★.** El bus pasa cada $10$ minutos y llegas a la parada a una hora al azar, así que tu espera es $U(0,10)$. (a) ¿Probabilidad de esperar más de
$7$ minutos? (b) ¿Espera media y desviación estándar? (c) ¿Por debajo de qué espera quedas el $90\,\%$ de las veces?

<details>
<summary>Pista 1</summary>

En la uniforme, la probabilidad de un tramo es su longitud sobre la longitud total.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{3}{10}=0.3$. (b) $5$ min y $\frac{10}{\sqrt{12}}=2.89$ min. (c) $F(x)=\frac x{10}=0.9$ da $x=9$ min.

</details>

**2 ★.** Un bombillo dura en promedio $1000$ h y su vida es exponencial. (a) ¿Probabilidad de que dure más de $1500$ h? (b) ¿De que falle antes de
$500$ h? (c) ¿Cuál es la mediana de la vida?

<details>
<summary>Pista 1</summary>

$\tau=1000$ h y $P(T>t)=e^{-t/\tau}$. La mediana cumple $P(T>m)=\frac12$.

</details>

<details>
<summary>Solución completa</summary>

(a) $e^{-1.5}=0.223$. (b) $1-e^{-0.5}=0.393$. (c) $e^{-m/1000}=\frac12$ da $m=1000\ln2=693$ h: la mitad de los bombillos se funde antes de las $693$ h, aunque
la media sea $1000$.

</details>

**3 ★ ⏭️** *(repite el ejercicio 2).* Para el muón, $\tau=2.2\ \mu$s. ¿Qué fracción decae entre $1$ y $3\ \mu$s?

<details>
<summary>Solución completa</summary>

$P(1<T<3)=e^{-1/2.2}-e^{-3/2.2}=0.635-0.256=0.379$.

</details>

**4 ★.** Con $Z\sim N(0,1)$ y la tabla, calcula (a) $P(Z<1.2)$, (b) $P(-0.5<Z<1.5)$, (c) $P(|Z|>2)$, (d) el valor $z$ con $P(Z>z)=0.10$.

<details>
<summary>Pista 1</summary>

(b) $\Phi(1.5)-\Phi(-0.5)$ y $\Phi(-0.5)=1-\Phi(0.5)$. (d) busca $0.90$ en el interior de la tabla.

</details>

<details>
<summary>Solución completa</summary>

(a) $0.8849$. (b) $0.9332-(1-0.6915)=0.6247$. (c) $2(1-0.9772)=0.0455$. (d) $\Phi(z)=0.90$ entre $1.28$ ($0.8997$) y $1.29$ ($0.9015$): $z\approx1.28$
(con Python, $1.2816$).

</details>

**5 ★★.** Las resistencias de un lote siguen $N(100\ \Omega,\ (2\ \Omega)^2)$ y se marcan "$100\ \Omega\pm5\,\%$". (a) ¿Qué fracción queda fuera de la
tolerancia? (b) ¿Qué tolerancia, en ohmios, dejaría por fuera solo el $1\,\%$?

<details>
<summary>Pista 1</summary>

El $5\,\%$ de $100$ son $5\ \Omega$, es decir $2.5\sigma$.

</details>

<details>
<summary>Pista 2</summary>

(b) Con $1\,\%$ por fuera, queda $0.5\,\%$ en cada cola: busca $\Phi(z)=0.995$.

</details>

<details>
<summary>Solución completa</summary>

(a) $P(|Z|>2.5)=2(1-0.9938)=0.0124$: algo más del $1\,\%$. (b) $z=2.576$, así que $\pm2.576\cdot2=\pm5.15\ \Omega$.

</details>

**6 ★★.** Las notas de un parcial siguen aproximadamente $N(3.2,\ 0.8^2)$, en la escala de $0$ a $5$. (a) ¿Qué fracción aprueba (nota $\ge3.0$)?
(b) ¿Qué nota hace falta para quedar en el $10\,\%$ más alto? (c) ¿Por qué la normal no puede ser el modelo exacto?

<details>
<summary>Pista 1</summary>

(b) Es un percentil: $\Phi(z)=0.90$, como en el ejercicio 4(d), y luego $x=\mu+z\sigma$.

</details>

<details>
<summary>Solución completa</summary>

(a) $z=\frac{3.0-3.2}{0.8}=-0.25$, y $1-\Phi(-0.25)=\Phi(0.25)=0.599$. (b) $3.2+1.2816\cdot0.8=4.23$. (c) La normal da probabilidad (pequeña) a notas
negativas o mayores que $5$; aquí $P(X>5)=1-\Phi(2.25)=0.012$. Es una buena aproximación cerca del centro, no en los extremos.

</details>

**7 ★★.** Un detector registra en promedio $2$ cuentas por segundo (el ejercicio 2 de la U06A). (a) ¿Cuál es el tiempo medio entre una cuenta y la
siguiente? (b) ¿Probabilidad de que pase más de $1$ s sin cuentas? Compara con la probabilidad de $0$ cuentas en $1$ s que calculaste en la U06A.
(c) El detector tiene un tiempo muerto de $10$ ms tras cada cuenta. ¿Qué fracción de las cuentas que siguen a otra se pierde?

<details>
<summary>Pista 1</summary>

El tiempo entre cuentas es exponencial con $\lambda=r=2$ por segundo.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac1r=0.5$ s. (b) $e^{-2}=0.135$, el mismo número: es el mismo evento dicho de dos maneras. (c) Se pierden las que llegan antes de $0.010$ s:
$P(T<0.01)=1-e^{-0.02}=0.0198$, cerca del $2\,\%$.

</details>

**8 ★★.** (a) Demuestra la falta de memoria de la exponencial, $P(T>s+t\mid T>s)=P(T>t)$. (b) Demuestra que el semiperíodo es $t_{1/2}=\tau\ln2$.
(c) Un isótopo tiene $t_{1/2}=5730$ años. ¿Cuánto vale $\tau$, y qué fracción de una muestra queda después de $10\,000$ años?

<details>
<summary>Pista 1</summary>

(a) Usa la definición de condicional de la U04: $\{T>s+t\}$ está contenido en $\{T>s\}$, así que la intersección es $\{T>s+t\}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{P(T>s+t)}{P(T>s)}=\frac{e^{-(s+t)/\tau}}{e^{-s/\tau}}=e^{-t/\tau}$. (b) $e^{-t_{1/2}/\tau}=\frac12$, de donde $t_{1/2}=\tau\ln2$.
(c) $\tau=\frac{5730}{\ln2}=8267$ años, y queda $e^{-10000/8267}=0.298$, cerca del $30\,\%$.

</details>

**9 ★★.** En $100$ s de conteo se esperan $\lambda=100$ cuentas. (a) Aproxima $P(X\ge120)$ con la normal y la corrección por continuidad. (b) Calcula el
valor exacto con `stats.poisson(100).sf(119)` y compara. (c) ¿A cuántas desviaciones estándar de la media está un conteo de $120$?

<details>
<summary>Pista 1</summary>

$\mu=\sigma^2=100$, así que $\sigma=10$. "$X\ge120$" en enteros empieza en $119.5$ en la campana.

</details>

<details>
<summary>Solución completa</summary>

(a) $1-\Phi\!\left(\frac{119.5-100}{10}\right)=1-\Phi(1.95)=0.0256$. (b) $0.0282$; la aproximación se queda un poco corta porque la Poisson tiene la cola
derecha algo más pesada que la normal. (c) $2\sigma$, como pide la regla del $\sqrt N$ de la U06A: $\sqrt{100}=10$.

</details>

**10 ★★★.** **Normalización y varianza de la normal.** (a) Usando $\int_{-\infty}^\infty e^{-u^2}du=\sqrt\pi$, demuestra que la densidad normal integra
$1$. (b) Demuestra que $E[Z^2]=1$ para la normal estándar, integrando por partes. (c) Deduce que $\mathrm{Var}(X)=\sigma^2$ si $X=\mu+\sigma Z$.

<details>
<summary>Pista 1</summary>

(a) Haz $u=\frac{x-\mu}{\sigma\sqrt2}$, con $dx=\sigma\sqrt2\,du$.

</details>

<details>
<summary>Pista 2</summary>

(b) Escribe $z^2e^{-z^2/2}=z\cdot\left(z\,e^{-z^2/2}\right)$ y toma $u=z$, $dv=z\,e^{-z^2/2}dz$, con $v=-e^{-z^2/2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\int\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}dx=\frac{\sigma\sqrt2}{\sigma\sqrt{2\pi}}\int e^{-u^2}du=\frac{1}{\sqrt\pi}\sqrt\pi=1$.
(b) $E[Z^2]=\frac{1}{\sqrt{2\pi}}\left(\Big[-z\,e^{-z^2/2}\Big]_{-\infty}^{\infty}+\int e^{-z^2/2}dz\right)=\frac{1}{\sqrt{2\pi}}\left(0+\sqrt{2\pi}\right)=1$.
(c) $E[Z]=0$ por simetría, así que $\mathrm{Var}(Z)=1$ y, por la U05, $\mathrm{Var}(\mu+\sigma Z)=\sigma^2\,\mathrm{Var}(Z)=\sigma^2$.

</details>

**11 ★★★.** **El blanco** (sección 6). Las coordenadas de un impacto son independientes y $N(0,\sigma^2)$. (a) Deduce $P(R\le r)=1-e^{-r^2/2\sigma^2}$.
(b) ¿Qué radio contiene el $50\,\%$ de los impactos? (c) ¿Qué fracción cae dentro de $2\sigma$? Compara con el $95\,\%$ de una sola coordenada.

<details>
<summary>Pista 1</summary>

(a) En polares, $dA=\rho\,d\rho\,d\theta$, y la integral en $\rho$ sale con la sustitución $w=\frac{\rho^2}{2\sigma^2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\int_0^{2\pi}d\theta=2\pi$ cancela el $2\pi$ del denominador, y $\int_0^r\frac{\rho}{\sigma^2}e^{-\rho^2/2\sigma^2}d\rho=1-e^{-r^2/2\sigma^2}$.
(b) $e^{-r^2/2\sigma^2}=\frac12$ da $r=\sigma\sqrt{2\ln2}=1.18\,\sigma$. (c) $1-e^{-2}=0.865$, menos que el $95\,\%$: en dos dimensiones, el "círculo de
$2\sigma$" deja fuera el $13.5\,\%$.

</details>

## Errores comunes

- **Pensar que $f(x)$ es una probabilidad.** En una normal angosta la densidad pasa de $1$; la probabilidad es un área.
- **Usar la exponencial para algo que envejece.** Solo sirve cuando el riesgo de falla no cambia con el tiempo.
- **Confundir $\lambda$ y $\tau$.** La media de la exponencial es $\frac1\lambda=\tau$; en `scipy`, `stats.expon(scale=tau)`, con la media y no la tasa.
- **Estandarizar con la varianza** en lugar de la desviación estándar: $z=\frac{x-\mu}{\sigma}$, no $\frac{x-\mu}{\sigma^2}$.
- **Leer la tabla al revés.** Para una probabilidad se entra con $z$; para un percentil se busca la probabilidad en el interior.
- **Olvidar la simetría:** $\Phi(-z)=1-\Phi(z)$, no $-\Phi(z)$.
- **Dar por normal cualquier cosa.** Tiempos, conteos pequeños y cantidades que no pueden ser negativas suelen ser asimétricos.

## Quiz

```{quiz} U06B · Modelos continuos
? $X\sim U(0,6)$. ¿Cuánto vale $\mathrm{Var}(X)$?
= 3
> $\frac{(6-0)^2}{12}=3$.

? Un proceso de Poisson tiene tasa $0.5$ eventos por minuto. ¿Cuál es el tiempo medio, en minutos, entre dos eventos?
= 2
> El tiempo entre eventos es exponencial con media $\frac1\lambda=\frac1{0.5}$.

? $X\sim N(10,\ 2^2)$. ¿Cuál es el valor estandarizado de $x=13$?
= 1.5
> $z=\frac{13-10}{2}$.

? Con la regla 68-95-99.7, ¿qué porcentaje de una normal queda **por encima** de $\mu+2\sigma$?
= 2.5 ~ 0.3
> Fuera de $\mu\pm2\sigma$ queda cerca del $5\,\%$, la mitad en cada cola (con más decimales, $2.28\,\%$).

? ¿Qué valor de $z$ deja el $95\,\%$ central de la normal estándar entre $-z$ y $z$?
= 1.96 ~ 1%
> Queda $2.5\,\%$ en cada cola, así que $\Phi(z)=0.975$.

? Un núcleo radiactivo ya lleva una vida media $\tau$ sin decaer. ¿Cuál es la probabilidad de que dure otra $\tau$ más?
- [x] $e^{-1}$, la misma que para un núcleo recién formado
- [ ] mayor que $e^{-1}$, porque ha demostrado ser estable :: La exponencial no tiene memoria: el pasado no cambia el futuro.
- [ ] menor que $e^{-1}$, porque "ya le toca" :: Es la falacia del jugador en versión continua.
> $P(T>2\tau\mid T>\tau)=P(T>\tau)=e^{-1}=0.37$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Uniforme</summary>

$f=\frac1{b-a}$ en $[a,b]$; media $\frac{a+b}2$, varianza $\frac{(b-a)^2}{12}$. El error de redondeo con resolución $\Delta$ tiene $\sigma=\frac\Delta{\sqrt{12}}$.

</details>

<details>
<summary>🃏 Exponencial</summary>

$f=\lambda e^{-\lambda t}$, $P(T>t)=e^{-\lambda t}$; media $\frac1\lambda=\tau$, varianza $\tau^2$, mediana $\tau\ln2$. Tiempo entre eventos de una Poisson con tasa
$\lambda$. Sin memoria.

</details>

<details>
<summary>🃏 Normal</summary>

$f=\frac1{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$, simétrica, inflexiones en $\mu\pm\sigma$. Regla 68-95-99.7. Aparece cuando muchos efectos pequeños e
independientes se suman.

</details>

<details>
<summary>🃏 Estandarizar</summary>

$Z=\frac{X-\mu}\sigma\sim N(0,1)$; $P(a<X<b)=\Phi(z_b)-\Phi(z_a)$; $\Phi(-z)=1-\Phi(z)$. Percentil: $x=\mu+z\sigma$. De memoria: $1.645$, $1.960$, $2.576$.

</details>

<details>
<summary>🃏 Aproximación normal</summary>

$\mathrm{Bin}(n,p)\approx N(np,\ np(1-p))$ si $np(1-p)\gtrsim10$; $\mathrm{Poisson}(\lambda)\approx N(\lambda,\lambda)$ si $\lambda\gtrsim20$. Corrección por continuidad:
mover el límite medio punto.

</details>

## Para leer más

- **Ross**, *A First Course in Probability*: el capítulo de variables aleatorias continuas trata la uniforme, la normal (con la aproximación normal a la
  binomial y la corrección por continuidad) y la exponencial con su falta de memoria. El capítulo de variables conjuntas tiene la densidad conjunta y
  ejemplos como el del blanco.
- **DeGroot**, *Probability and Statistics*: el capítulo de distribuciones especiales, con la normal, la exponencial y la gamma (la suma de exponenciales),
  y muchos ejercicios resueltos en su manual de soluciones.
- La documentación de SciPy, `scipy.stats.uniform`, `scipy.stats.expon` y `scipy.stats.norm`, con `.pdf`, `.cdf`, `.sf` y `.ppf`.
