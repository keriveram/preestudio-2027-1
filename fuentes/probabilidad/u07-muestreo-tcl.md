# U07 · Muestreo, error estándar y teorema central del límite

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U05](u05-variables-aleatorias.ipynb) (esperanza y varianza de sumas) y [U06B](u06b-modelos-continuos.ipynb)
(normal, estandarización, tabla de $\Phi$).
**Al terminar podrás:** explicar por qué $\bar x$ es una variable aleatoria, demostrar que su media es $\mu$ y su desviación estándar $\frac{\sigma}{\sqrt n}$,
calcular el error estándar de una media y de una proporción, enunciar la ley de los grandes números y el teorema central del límite y usarlos para
calcular probabilidades sobre promedios y sumas, y reconocer las distribuciones $\chi^2$ y $t$ y para qué sirven.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · Esencial

Mides el período de un péndulo $10$ veces y sacas el promedio $\bar x$. Si mañana repites las $10$ mediciones, el promedio será otro. **El promedio también
es una variable aleatoria**: tiene su propia distribución, la **distribución muestral** de $\bar x$, que ya viste en la simulación de la
[U01](u01-conceptos-variables.ipynb). Esta unidad responde tres preguntas sobre ella:

1. ¿Alrededor de qué valor cae $\bar x$, y con cuánta dispersión? Alrededor de $\mu$, con desviación estándar $\frac{\sigma}{\sqrt n}$ (secciones 1 y 2).
2. ¿Qué forma tiene? Casi normal si $n$ es grande, **sea cual sea** la forma de los datos (sección 3).
3. ¿Qué pasa si no conoces $\sigma$ y la reemplazas por $s$? Aparecen la $t$ de Student y la $\chi^2$ (secciones 5 y 6).

Con esas tres respuestas, la U08 construye los intervalos de confianza y la U09 las pruebas de hipótesis.

## 1. Media y varianza de $\bar x$ · Esencial

Una **muestra aleatoria** de tamaño $n$ son $n$ variables $X_1,\dots,X_n$ **independientes** y con la misma distribución, de media $\mu$ y varianza
$\sigma^2$. Su promedio es $\bar X=\frac1n\sum X_i$. Con las reglas de la [U05](u05-variables-aleatorias.ipynb):

$$E[\bar X]=\frac1n\sum E[X_i]=\frac1n\cdot n\mu=\mu,\qquad
\mathrm{Var}(\bar X)=\frac1{n^2}\sum\mathrm{Var}(X_i)=\frac{1}{n^2}\cdot n\sigma^2=\frac{\sigma^2}n.$$

La primera igualdad solo usa la linealidad; la segunda usa la **independencia**, porque sin ella aparecen covarianzas (ejercicio 10). La desviación
estándar de $\bar X$ tiene nombre propio:

$$\text{error estándar}=\sigma_{\bar X}=\frac{\sigma}{\sqrt n}.$$

Esta es la demostración que prometió la U01: con $\sigma=20\ \Omega$, $\frac{20}{\sqrt{10}}=6.3\ \Omega$ para $n=10$ y $\frac{20}{\sqrt{100}}=2\ \Omega$ para $n=100$.

Dos cosas que conviene no confundir. **$\sigma$ (o $s$) describe los datos**: cuánto se aleja una medición típica del centro, y no baja al medir más.
**$\frac{\sigma}{\sqrt n}$ describe el promedio**: cuánto se aleja $\bar x$ de $\mu$, y sí baja, pero como $\frac1{\sqrt n}$. Para reducirlo a la mitad hay que
medir cuatro veces más. En la práctica $\sigma$ se desconoce y se usa $\frac{s}{\sqrt n}$, el **error estándar estimado**. Es el número que va después del
$\pm$ en el $\bar x\pm\frac{s}{\sqrt n}$ de la [nivelación](nivelacion.ipynb).

**Ejemplo.** Los $60$ períodos del péndulo de la U02 tienen $s\approx0.012$ s. El error estándar de su media es $\frac{0.012}{\sqrt{60}}=0.0015$ s: el
promedio se conoce ocho veces mejor que una medición suelta. Para bajar a $0.001$ s harían falta $n=\left(\frac{0.012}{0.001}\right)^2=144$ mediciones.

## 2. La ley de los grandes números · Esencial

Como $\mathrm{Var}(\bar X)=\frac{\sigma^2}n\to0$, el promedio se concentra cada vez más cerca de $\mu$. La herramienta que lo hace preciso es la
**desigualdad de Chebyshev**: para cualquier variable con media $\mu$ y varianza $\sigma^2$, y cualquier $k>0$,

$$P\big(|X-\mu|\ge k\sigma\big)\le\frac1{k^2}.$$

(La idea: $\sigma^2=E[(X-\mu)^2]$ es al menos lo que aportan los valores lejanos, que son mayores que $k^2\sigma^2$, por su probabilidad.) Aplicada a
$\bar X$, con $k\sigma_{\bar X}=\varepsilon$:

$$P\big(|\bar X-\mu|\ge\varepsilon\big)\le\frac{\sigma^2}{n\varepsilon^2}\ \xrightarrow{\ n\to\infty\ }\ 0.$$

Es la **ley (débil) de los grandes números**: con suficientes datos, el promedio queda tan cerca de $\mu$ como quieras, con probabilidad tan cercana a $1$
como quieras. La frecuencia relativa de seises de la [U04](u04-probabilidad-bayes.ipynb) es el promedio de variables Bernoulli, y por eso se estabiliza en
$\frac16$.

Chebyshev vale para **cualquier** distribución, y por eso es muy conservadora: para $k=2$ garantiza a lo sumo $25\,\%$ fuera de $\mu\pm2\sigma$, cuando la
normal tiene $4.6\,\%$. Para cuentas concretas se usa el teorema central del límite.

## 3. El teorema central del límite · Esencial

> **Teorema central del límite (TCL).** Si $X_1,\dots,X_n$ son independientes, con la misma distribución, media $\mu$ y varianza $\sigma^2$ finita, entonces
> para $n$ grande
> $$\bar X\approx N\!\left(\mu,\ \frac{\sigma^2}{n}\right),\qquad\text{es decir}\qquad\frac{\bar X-\mu}{\sigma/\sqrt n}\approx N(0,1),$$
> y lo mismo para la suma: $\sum X_i\approx N(n\mu,\ n\sigma^2)$.

Lo asombroso es lo que **no** pide: la distribución de cada $X_i$ puede ser uniforme, exponencial, discreta, lo que sea. Las secciones 1 y 2 daban la media
y la dispersión de $\bar X$; el TCL da además su **forma**. Por eso la normal está en todas partes: un error de medición es la suma de muchos efectos
pequeños, y una media muestral es una suma dividida por $n$.

¿Qué tan grande es "$n$ grande"? Depende de qué tan asimétricos sean los datos. Si ya son normales, $\bar X$ es exactamente normal para todo $n$. Si son
simétricos (uniforme, dado), $n=5$ a $10$ ya da una campana. Si son muy asimétricos (exponencial, Bernoulli con $p$ pequeña), hace falta más; la regla de
$n\ge30$ que traen muchos libros es solo una guía. La simulación deja verlo.

**Ejemplo.** La vida del muón es exponencial con $\tau=2.2\ \mu$s, así que $\mu=\sigma=2.2\ \mu$s. Para el promedio de $50$ vidas medidas,
$\sigma_{\bar X}=\frac{2.2}{\sqrt{50}}=0.311\ \mu$s, y

$$P(\bar X>2.6)\approx1-\Phi\!\left(\frac{2.6-2.2}{0.311}\right)=1-\Phi(1.29)=0.099.$$

Una sola vida mayor que $2.6\ \mu$s pasa con probabilidad $e^{-2.6/2.2}=0.31$; un promedio de $50$ tan alto, solo el $10\,\%$ de las veces.

## Simulación: el teorema central del límite en acción

Escoge una población y un tamaño de muestra $n$. A la izquierda, la distribución de **una** medición. A la derecha, el histograma de $4000$ medias
muestrales, cada una de $n$ datos, con la normal $N\!\left(\mu,\frac{\sigma^2}{n}\right)$ que predice el TCL. Con la exponencial y $n=2$ el histograma
todavía está sesgado; con $n=30$ ya casi no se distingue de la campana. Con Bernoulli de $p=0.1$, $n=10$ todavía se ven barras sueltas.

```{code-cell}
:tags: [hide-input]
POBLACIONES = {
    "uniforme en [0, 1]": (lambda g, size: g.uniform(0, 1, size), 0.5, 1 / np.sqrt(12)),
    "exponencial, τ = 1": (lambda g, size: g.exponential(1.0, size), 1.0, 1.0),
    "dado": (lambda g, size: g.integers(1, 7, size), 3.5, np.sqrt(35 / 12)),
    "Bernoulli, p = 0.1": (lambda g, size: (g.uniform(0, 1, size) < 0.1).astype(float), 0.1, 0.3),
}

def tcl(poblacion="exponencial, τ = 1", n=5):
    muestrear, mu, sigma = POBLACIONES[poblacion]
    g = np.random.default_rng(7)
    medias = muestrear(g, (4000, n)).mean(axis=1)
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6))
    una = muestrear(np.random.default_rng(8), 20000)
    if poblacion in ("dado", "Bernoulli, p = 0.1"):
        vals, cuentas = np.unique(una, return_counts=True)
        axs[0].bar(vals, cuentas / len(una), width=0.4 if poblacion == "dado" else 0.1, color="C0")
        axs[0].set_ylabel("probabilidad")
        paso = 1 / n
        bins = np.arange(medias.min() - paso / 2, medias.max() + paso, paso)
    else:
        axs[0].hist(una, bins=50, density=True, color="C0", alpha=0.7)
        axs[0].set_ylabel("densidad")
        bins = 40
    axs[0].set_title(f"una medición: μ = {mu:.3f}, σ = {sigma:.3f}", fontsize=10)
    axs[0].set_xlabel("x"); axs[0].grid(alpha=0.3)
    se = sigma / np.sqrt(n)
    axs[1].hist(medias, bins=bins, density=True, color="C1", alpha=0.6, edgecolor="white", label="4000 medias simuladas")
    x = np.linspace(mu - 4.5 * se, mu + 4.5 * se, 400)
    axs[1].plot(x, stats.norm(mu, se).pdf(x), color="k", lw=2, label=f"N(μ, σ²/n), σ/√n = {se:.3f}")
    axs[1].set_title(f"media de n = {n}: desv. est. simulada {medias.std():.3f}", fontsize=10)
    axs[1].set_xlabel("x̄"); axs[1].set_ylabel("densidad"); axs[1].grid(alpha=0.3)
    axs[1].legend(fontsize=8)
    plt.tight_layout(); plt.show()

tcl()
```

```{code-cell}
:tags: [interactivo]
interact(tcl, poblacion=Dropdown(options=list(POBLACIONES), value="exponencial, τ = 1", description="población"),
         n=IntSlider(min=1, max=100, step=1, value=5, description="n"));
```

Con $n=1$ el panel derecho repite el izquierdo, porque la "media" de un dato es el dato. Fíjate en que la desviación estándar simulada del título siempre
coincide con $\frac{\sigma}{\sqrt n}$ de la leyenda, sea cual sea la población: eso no necesita el TCL, sale de la sección 1.

## 4. La proporción muestral · Esencial

Si $X\sim\mathrm{Bin}(n,p)$ cuenta los éxitos en $n$ intentos, la **proporción muestral** $\hat p=\frac Xn$ es el promedio de $n$ variables Bernoulli. Todo lo
anterior se aplica con $\mu=p$ y $\sigma^2=p(1-p)$:

$$E[\hat p]=p,\qquad\sigma_{\hat p}=\sqrt{\frac{p(1-p)}{n}},\qquad\hat p\approx N\!\left(p,\ \frac{p(1-p)}n\right)\ \text{si }np\text{ y }n(1-p)\text{ pasan de }10.$$

**Ejemplo.** En una universidad grande, el $30\,\%$ de los estudiantes trabaja. En una encuesta de $400$, $\sigma_{\hat p}=\sqrt{\frac{0.3\cdot0.7}{400}}=0.023$,
y la probabilidad de que la encuesta dé más del $35\,\%$ es $1-\Phi\!\left(\frac{0.05}{0.023}\right)=1-\Phi(2.18)=0.015$. Las encuestas de opinión con
$n\approx1000$ reportan un "margen de error" de unos $3$ puntos: es $1.96\sqrt{\frac{0.5\cdot0.5}{1000}}=0.031$, el caso más desfavorable, $p=0.5$.

## 5. La distribución $\chi^2$ · Esencial (presentación)

Si $Z_1,\dots,Z_k$ son normales estándar independientes, la suma de sus cuadrados

$$\chi^2_k=Z_1^2+Z_2^2+\cdots+Z_k^2$$

tiene la distribución **ji cuadrado con $k$ grados de libertad**. Solo toma valores positivos, su media es $k$ y su varianza es $2k$; con $k$ pequeño es muy
asimétrica, y con $k$ grande se parece a una normal (es una suma, y el TCL aplica). Aparece en dos lugares que vas a usar:

- **La varianza muestral.** Si los datos son normales, $\frac{(n-1)s^2}{\sigma^2}$ sigue una $\chi^2_{n-1}$. Se pierde un grado de libertad porque las
  desviaciones se miden desde $\bar x$, que se calculó con los mismos datos: es el mismo $n-1$ de la U02. La U08 lo usa para dar un intervalo para
  $\sigma^2$.
- **La bondad de un ajuste.** Si comparas $n$ mediciones $x_i$, cada una con su incertidumbre $\sigma_i$, con lo que predice un modelo,
  $\chi^2=\sum\left(\frac{x_i-\text{modelo}_i}{\sigma_i}\right)^2$ es una suma de cuadrados de desviaciones estandarizadas. Si el modelo y las incertidumbres
  son correctos, $\chi^2$ dividido por los grados de libertad (el **$\chi^2$ reducido**) debería salir cerca de $1$. En la U08 lo calculas con tus datos del
  práctica 7, y en la U10 con una recta.

## 6. La $t$ de Student · Esencial (presentación)

El TCL dice que $\frac{\bar X-\mu}{\sigma/\sqrt n}\approx N(0,1)$. Pero casi nunca conoces $\sigma$, y si la reemplazas por $s$, el cociente tiene más
variación, porque $s$ también cambia de muestra en muestra. Para datos normales,

$$T=\frac{\bar X-\mu}{s/\sqrt n}\ \sim\ t_{n-1},$$

la **distribución $t$ de Student con $n-1$ grados de libertad**. Es simétrica y con forma de campana como la $N(0,1)$, pero con las colas más pesadas;
cuando $n$ crece, $s$ se acerca a $\sigma$ y la $t$ se vuelve la normal. La publicó en 1908 W. S. Gosset, químico de la cervecería Guinness, que trabajaba
con muestras pequeñas y firmaba "Student".

Lo que cambia en la práctica es el número que reemplaza al $1.96$. Para dejar el $95\,\%$ central:

| grados de libertad $\nu=n-1$ | $2$ | $4$ | $9$ | $19$ | $29$ | $\infty$ (normal) |
|---|---|---|---|---|---|---|
| $t_{0.975,\,\nu}$ | $4.303$ | $2.776$ | $2.262$ | $2.093$ | $2.045$ | $1.960$ |

Con $5$ mediciones el factor es $2.776$, un $42\,\%$ más que $1.96$: con pocos datos, la incertidumbre honesta es bastante mayor de lo que sugiere la
normal. En Python, `stats.t(nu).ppf(0.975)`.

```{code-cell}
:tags: [hide-input]
fig, axs = plt.subplots(1, 2, figsize=(11, 3.6))
x = np.linspace(0.01, 25, 600)
for k, c in zip([1, 3, 5, 10], ["C0", "C1", "C2", "C3"]):
    axs[0].plot(x, stats.chi2(k).pdf(x), color=c, lw=2, label=f"k = {k}  (media {k})")
axs[0].set_ylim(0, 0.5); axs[0].set_xlabel("x"); axs[0].set_ylabel("densidad")
axs[0].set_title("ji cuadrado con k grados de libertad", fontsize=10)
x = np.linspace(-5, 5, 600)
axs[1].plot(x, stats.norm.pdf(x), color="k", lw=2, label="N(0, 1)")
for nu, c in zip([1, 4, 19], ["C0", "C1", "C2"]):
    axs[1].plot(x, stats.t(nu).pdf(x), color=c, lw=1.6, ls="--", label=f"t con ν = {nu}")
axs[1].set_xlabel("x"); axs[1].set_ylabel("densidad")
axs[1].set_title("t de Student frente a la normal", fontsize=10)
for ax in axs:
    ax.grid(alpha=0.3); ax.legend(fontsize=9)
plt.tight_layout(); plt.show()
```

A la derecha, la $t$ con $\nu=1$ deja mucha más área en las colas que la normal; con $\nu=19$ ya casi coincide. Las dos distribuciones de esta
sección se usan en la U08 y la U09; aquí basta con saber de dónde salen y leer sus percentiles.

## Ejercicios

**1 ★.** Las mediciones de un voltaje tienen $\sigma=0.05$ V. (a) ¿Cuál es el error estándar del promedio de $25$ mediciones? (b) ¿Y de $100$? (c) ¿Cuántas
hacen falta para un error estándar de $0.002$ V?

<details>
<summary>Pista 1</summary>

$\sigma_{\bar X}=\frac\sigma{\sqrt n}$. Para (c), despeja $n=\left(\frac{\sigma}{\sigma_{\bar X}}\right)^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{0.05}{5}=0.010$ V. (b) $0.005$ V: cuatro veces más datos, la mitad de error. (c) $n=\left(\frac{0.05}{0.002}\right)^2=625$.

</details>

**2 ★ · opcional** *(repite el ejercicio 1).* Para los $60$ períodos del péndulo de la U02, con $s=0.012$ s, ¿cuál es el error estándar de la media? ¿Cuántas
mediciones darían $0.001$ s?

<details>
<summary>Solución completa</summary>

$\frac{0.012}{\sqrt{60}}=0.0015$ s, y $n=\left(\frac{0.012}{0.001}\right)^2=144$.

</details>

**3 ★.** Lanzas un dado $36$ veces y promedias las caras. (a) ¿Media y error estándar del promedio? (b) Con el TCL, ¿probabilidad de que el promedio pase de
$4$?

<details>
<summary>Pista 1</summary>

Para una cara, $\mu=3.5$ y $\sigma^2=\frac{35}{12}$ (U05).

</details>

<details>
<summary>Solución completa</summary>

(a) $3.5$ y $\frac{\sqrt{35/12}}{6}=\frac{1.708}{6}=0.285$. (b) $1-\Phi\!\left(\frac{0.5}{0.285}\right)=1-\Phi(1.76)=0.039$.

</details>

**4 ★★.** Un ascensor admite $900$ kg. Las masas de los usuarios tienen media $70$ kg y desviación estándar $12$ kg. Si suben $12$ personas al azar,
¿probabilidad de pasar el límite? ¿Qué supuesto hace falta, y por qué podría fallar?

<details>
<summary>Pista 1</summary>

Usa el TCL para la **suma**: $\sum X_i\approx N(n\mu,\ n\sigma^2)$.

</details>

<details>
<summary>Solución completa</summary>

La suma tiene media $840$ kg y desviación $\sqrt{12}\cdot12=41.6$ kg; $1-\Phi\!\left(\frac{60}{41.6}\right)=1-\Phi(1.44)=0.075$. Hace falta que las masas sean
independientes; un grupo que sube junto (un equipo deportivo, una familia) no es una muestra al azar.

</details>

**5 ★★.** Se miden las vidas de $50$ muones, exponenciales con $\tau=2.2\ \mu$s. (a) ¿Cuál es la distribución aproximada de su promedio? (b) ¿Probabilidad de
que el promedio salga menor que $1.8\ \mu$s? (c) ¿Por qué aquí no basta con usar la regla de "$n\ge30$" sin pensar?

<details>
<summary>Pista 1</summary>

En la exponencial, $\mu=\sigma=\tau$.

</details>

<details>
<summary>Solución completa</summary>

(a) $N\!\left(2.2,\ 0.311^2\right)$, en $\mu$s. (b) $\Phi\!\left(\frac{1.8-2.2}{0.311}\right)=\Phi(-1.29)=0.099$, el mismo número que la cola de arriba en el
ejemplo de la sección 3, porque la normal es simétrica. (c) La exponencial es muy asimétrica: el promedio de $50$ todavía tiene algo de sesgo a la derecha, así que la
aproximación es buena en el centro pero peor en las colas. Con Python, el valor exacto (el promedio de exponenciales sigue una gamma) es $0.093$, y el de la cola de arriba, $0.104$: la asimetría que queda se nota justo ahí.

</details>

**6 ★★.** El $30\,\%$ de los estudiantes de una universidad trabaja. (a) En una encuesta de $400$, ¿cuál es el error estándar de $\hat p$? (b) ¿Probabilidad
de que la encuesta dé entre $27\,\%$ y $33\,\%$? (c) ¿Cuántos encuestados harían falta para que $\sigma_{\hat p}$ fuera de $0.01$?

<details>
<summary>Pista 1</summary>

$\sigma_{\hat p}=\sqrt{\frac{p(1-p)}n}$ y $\hat p\approx N(p,\sigma_{\hat p}^2)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $0.0229$. (b) $z=\pm\frac{0.03}{0.0229}=\pm1.31$; $2\Phi(1.31)-1=0.81$. (c) $n=\frac{0.3\cdot0.7}{0.01^2}=2100$.

</details>

**7 ★★.** **Chebyshev frente al TCL.** Lanzas una moneda $n$ veces y quieres que la proporción de caras esté a menos de $0.05$ de $0.5$ con probabilidad
de al menos $95\,\%$. (a) ¿Qué $n$ garantiza Chebyshev? (b) ¿Qué $n$ da el TCL? (c) ¿Por qué tanta diferencia?

<details>
<summary>Pista 1</summary>

(a) Pide $\frac{\sigma^2}{n\varepsilon^2}\le0.05$ con $\sigma^2=0.25$ y $\varepsilon=0.05$. (b) Pide $1.96\,\sigma_{\hat p}\le0.05$.

</details>

<details>
<summary>Solución completa</summary>

(a) $n\ge\frac{0.25}{0.05\cdot0.05^2}=2000$. (b) $1.96\sqrt{\frac{0.25}{n}}\le0.05$ da $n\ge384.2$, o sea $385$. (c) Chebyshev vale para cualquier distribución
y por eso es una cota muy holgada; el TCL usa que $\hat p$ es casi normal, lo que da cinco veces menos lanzamientos.

</details>

**8 ★★.** (a) ¿Cuál es la media y la desviación estándar de una $\chi^2_{10}$? (b) Con `stats.chi2(10).ppf(0.95)`, ¿qué valor deja el $5\,\%$ por encima?
(c) Tomas $11$ mediciones de un proceso normal con $\sigma=2$. ¿Qué tan probable es que su varianza muestral pase de $7.32$?

<details>
<summary>Pista 1</summary>

(c) Usa $\frac{(n-1)s^2}{\sigma^2}\sim\chi^2_{n-1}$ y convierte la condición sobre $s^2$ en una sobre la $\chi^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) Media $10$ y desviación $\sqrt{20}=4.47$. (b) $18.31$. (c) $s^2>7.32$ equivale a $\chi^2_{10}>\frac{10\cdot7.32}{4}=18.3$, que tiene probabilidad
$0.05$. Una varianza muestral casi el doble de la real no es tan rara con $11$ datos.

</details>

**9 ★★.** Haces $5$ mediciones y quieres un intervalo que contenga el $95\,\%$ de la distribución de $\frac{\bar X-\mu}{s/\sqrt n}$. (a) ¿Qué factor usas en vez
de $1.96$? (b) ¿Cuánto más ancho queda? (c) ¿Desde qué $n$ la diferencia con $1.96$ baja del $5\,\%$?

<details>
<summary>Pista 1</summary>

Grados de libertad $\nu=n-1=4$; mira la tabla de la sección 6. Para (c), prueba valores con `stats.t(nu).ppf(0.975)`.

</details>

<details>
<summary>Solución completa</summary>

(a) $t_{0.975,4}=2.776$. (b) $\frac{2.776}{1.960}=1.42$: un $42\,\%$ más ancho. (c) Hace falta $t\le1.05\cdot1.96=2.058$; con $\nu=26$, $t=2.056$, así que
$n=27$.

</details>

**10 ★★★.** **Promediar mediciones correlacionadas.** Supón que cada par de mediciones tiene la misma covarianza $\mathrm{Cov}(X_i,X_j)=\rho\sigma^2$ para
$i\ne j$, por ejemplo por una deriva lenta del instrumento. (a) Demuestra que $\mathrm{Var}(\bar X)=\frac{\sigma^2}{n}\big(1+(n-1)\rho\big)$. (b) ¿A qué tiende
cuando $n\to\infty$? (c) ¿Qué enseña esto sobre tomar $10\,000$ lecturas seguidas con el mismo aparato?

<details>
<summary>Pista 1</summary>

$\mathrm{Var}\left(\sum X_i\right)=\sum_i\mathrm{Var}(X_i)+\sum_{i\ne j}\mathrm{Cov}(X_i,X_j)$. ¿Cuántos pares ordenados $i\ne j$ hay?

</details>

<details>
<summary>Solución completa</summary>

(a) Hay $n(n-1)$ pares, así que $\mathrm{Var}\left(\sum X_i\right)=n\sigma^2+n(n-1)\rho\sigma^2$; al dividir por $n^2$ sale la fórmula. (b) Tiende a $\rho\sigma^2$,
no a $0$. (c) Si las lecturas comparten un error (deriva, calibración), promediar más no lo elimina: el error estándar deja de bajar en
$\sigma\sqrt\rho$. Los errores sistemáticos no se promedian; hay que medirlos o cambiar de método.

</details>

**11 ★★★.** **¿Cuándo es "grande" $n$?** (a) Simula $10\,000$ medias de $n$ exponenciales con $\tau=1$, para $n=5$, $30$ y $100$, y calcula la asimetría de
las medias con `stats.skew`. (b) Compara con $\frac{2}{\sqrt n}$ (la asimetría de una exponencial es $2$, y la de un promedio baja como $\frac1{\sqrt n}$).
(c) ¿Qué $n$ haría falta para que la asimetría bajara de $0.1$?

<details>
<summary>Pista 1</summary>

`medias = np.random.default_rng(4).exponential(1, (10000, n)).mean(axis=1)`.

</details>

<details>
<summary>Solución completa</summary>

(a) Salen cerca de $0.92$, $0.35$ y $0.21$ (cambian un poco con la semilla). (b) $\frac2{\sqrt n}$ da $0.89$, $0.37$ y $0.20$: coinciden. (c) $\frac2{\sqrt n}<0.1$
pide $n>400$. Con $n=30$ la campana ya se ve, pero sus colas todavía no son las de la normal.

</details>

## Errores comunes

- **Confundir $s$ con $\frac{s}{\sqrt n}$.** La primera es la dispersión de los datos; la segunda, la incertidumbre del promedio. Reportar
  $\bar x\pm s$ como incertidumbre de la media la exagera $\sqrt n$ veces.
- **Creer que el TCL hace normales los datos.** Hace normal el **promedio**; los datos siguen como estaban.
- **Aplicar $\frac{\sigma}{\sqrt n}$ a datos no independientes** (lecturas seguidas con deriva, una encuesta a un solo salón).
- **Usar $1.96$ con muestras pequeñas** y $\sigma$ desconocida: hace falta la $t$.
- **Usar $\sqrt{\hat p(1-\hat p)/n}$ con $n\hat p$ muy pequeño**, donde la normal no aproxima bien.
- **Olvidar los grados de libertad:** $n-1$ para $s^2$ y para la $t$ de una media.

## Quiz

```{quiz} U07 · Muestreo y teorema central del límite
? Las mediciones tienen $\sigma=6$. ¿Cuál es el error estándar del promedio de $9$ mediciones?
= 2
> $\frac{6}{\sqrt9}$.

? Para reducir el error estándar de una media a la tercera parte, ¿por cuánto hay que multiplicar el número de datos?
= 9
> $\sigma/\sqrt n$ baja como $\frac1{\sqrt n}$: tres veces menos error pide nueve veces más datos.

? En una encuesta de $n=100$ con $p=0.5$, ¿cuánto vale $\sigma_{\hat p}$?
= 0.05
> $\sqrt{\frac{0.5\cdot0.5}{100}}=\frac{0.5}{10}$.

? ¿Cuál es la media de una distribución $\chi^2$ con $7$ grados de libertad?
= 7
> La media de $\chi^2_k$ es $k$, porque cada $Z_i^2$ tiene media $1$.

? Los datos de una población son muy asimétricos. Con $n=200$, el promedio muestral:
- [x] es aproximadamente normal
- [ ] es tan asimétrico como los datos :: El TCL dice lo contrario: la asimetría de $\bar X$ baja como $\frac1{\sqrt n}$.
- [ ] no se puede describir sin conocer la población :: Basta conocer $\mu$ y $\sigma$: $\bar X\approx N(\mu,\sigma^2/n)$.
> Es el teorema central del límite.

? Comparada con la normal estándar, la $t$ con pocos grados de libertad:
- [x] tiene las colas más pesadas
- [ ] tiene las colas más livianas :: Es al revés: usar $s$ en lugar de $\sigma$ agrega variación.
- [ ] no es simétrica :: Es simétrica alrededor de $0$, como la normal.
> Por eso su percentil $0.975$ es mayor que $1.96$.
```

## Tarjetas de repaso

<details>
<summary>La media muestral</summary>

$E[\bar X]=\mu$ y $\mathrm{Var}(\bar X)=\frac{\sigma^2}{n}$ (con independencia). Error estándar $\frac\sigma{\sqrt n}$, estimado con $\frac{s}{\sqrt n}$. Cuatro veces más datos,
la mitad del error.

</details>

<details>
<summary>Ley de los grandes números</summary>

Chebyshev: $P(|X-\mu|\ge k\sigma)\le\frac1{k^2}$ para cualquier distribución. Con ella, $P(|\bar X-\mu|\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}\to0$: el
promedio converge a $\mu$.

</details>

<details>
<summary>Teorema central del límite</summary>

Para $n$ grande, $\bar X\approx N(\mu,\sigma^2/n)$ y $\sum X_i\approx N(n\mu,n\sigma^2)$, sea cual sea la distribución de los datos. Datos más asimétricos piden
$n$ mayor.

</details>

<details>
<summary>Proporción muestral</summary>

$\hat p=\frac Xn$: media $p$, error estándar $\sqrt{\frac{p(1-p)}n}$, casi normal si $np$ y $n(1-p)$ pasan de $10$. Margen de una encuesta de $1000$: unos $3$ puntos.

</details>

<details>
<summary>χ² y t</summary>

$\chi^2_k=\sum_{i=1}^kZ_i^2$: media $k$, varianza $2k$; $\frac{(n-1)s^2}{\sigma^2}\sim\chi^2_{n-1}$. $t_{n-1}=\frac{\bar X-\mu}{s/\sqrt n}$: campana con colas pesadas, tiende a
$N(0,1)$. $t_{0.975}$ con $\nu=4$: $2.776$.

</details>

## Para leer más

- **DeGroot**, *Probability and Statistics*: el capítulo de grandes muestras (ley de los grandes números, desigualdad de Chebyshev y teorema central del
  límite) y el capítulo de distribuciones muestrales de estimadores, que presenta la $\chi^2$, la $t$ y la distribución conjunta de $\bar X$ y $s^2$ para
  datos normales. Es la referencia principal de esta unidad y de la siguiente.
- **Ross**, *A First Course in Probability*: el capítulo de teoremas límite, con Chebyshev, la ley de los grandes números y el TCL, demostrado con
  funciones generadoras de momentos.
- La documentación de SciPy, `scipy.stats.chi2` y `scipy.stats.t`, con `.ppf` para los percentiles de las tablas.
