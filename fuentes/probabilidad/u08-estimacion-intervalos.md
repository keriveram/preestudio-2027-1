# U08 · Estimación puntual e intervalos de confianza

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U07](u07-muestreo-tcl.ipynb) (error estándar, TCL, $\chi^2$ y $t$) y [U06B](u06b-modelos-continuos.ipynb)
(tabla de la normal, $z_{0.975}=1.96$).
**Al terminar podrás:** decir qué es un estimador insesgado y demostrar que $s^2$ lo es, construir e interpretar intervalos de confianza para una media
(con $\sigma$ conocida y desconocida), una proporción y una varianza, calcular el tamaño de muestra que pide una precisión, reportar un resultado de
laboratorio como $\bar x\pm$ incertidumbre con las cifras correctas, y combinar mediciones con incertidumbres distintas con una media ponderada.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · 🟢 NÚCLEO

En el laboratorio nunca reportas solo un número: reportas $g=(9.79\pm0.03)\ \text{m/s}^2$. El número central es una **estimación puntual** del parámetro, y
el $\pm$ dice qué tanto confiar en ella. Esta unidad le da contenido preciso a ese $\pm$.

La U07 dijo cómo se comporta $\bar X$ cuando se conoce $\mu$: cae a menos de $1.96\frac{\sigma}{\sqrt n}$ de $\mu$ el $95\,\%$ de las veces. Aquí se le da la
vuelta: si $\bar x$ suele caer cerca de $\mu$, entonces $\mu$ suele estar cerca de $\bar x$. Esa inversión es un **intervalo de confianza**.

## 1. Estimadores e insesgamiento · 🟢 NÚCLEO

Un **estimador** es una regla para calcular, con los datos, un número que aproxime un parámetro: $\bar X$ para $\mu$, $\hat p$ para $p$, $s^2$ para
$\sigma^2$. Como depende de la muestra, es una variable aleatoria, y se le pueden pedir dos cosas:

- **Que no tenga sesgo:** un estimador $\hat\theta$ es **insesgado** si $E[\hat\theta]=\theta$. En promedio, sobre muchas muestras, acierta. La U07 mostró que
  $E[\bar X]=\mu$ y $E[\hat p]=p$.
- **Que varíe poco:** entre dos insesgados se prefiere el de menor varianza. Su desviación estándar es el **error estándar** del estimador.

Las dos cosas se combinan en el **error cuadrático medio**, $E[(\hat\theta-\theta)^2]=\mathrm{Var}(\hat\theta)+\text{sesgo}^2$. A veces un estimador con un poco
de sesgo y mucha menos varianza es mejor, pero en este curso se usan los insesgados.

**La deuda de la U02: por qué $n-1$.** Con $X_1,\dots,X_n$ independientes, media $\mu$ y varianza $\sigma^2$, se cumple
$\sum(X_i-\bar X)^2=\sum X_i^2-n\bar X^2$. Además, $E[X_i^2]=\sigma^2+\mu^2$ y, por la U07, $E[\bar X^2]=\mathrm{Var}(\bar X)+\mu^2=\frac{\sigma^2}n+\mu^2$. Entonces

$$E\Big[\sum(X_i-\bar X)^2\Big]=n(\sigma^2+\mu^2)-n\left(\frac{\sigma^2}n+\mu^2\right)=(n-1)\,\sigma^2 .$$

Al dividir por $n-1$ queda $E[s^2]=\sigma^2$: **$s^2$ es insesgado**. Si se dividiera por $n$, el promedio sería $\frac{n-1}{n}\sigma^2$, siempre un poco
menos. El término que hace la diferencia es $E[\bar X^2]$: medir las desviaciones desde $\bar X$ y no desde $\mu$ las hace, en promedio, más pequeñas.
(Curiosamente, $s$ sí tiene un pequeño sesgo hacia abajo como estimador de $\sigma$, porque la raíz no es lineal; con $n\ge10$ es despreciable.)

## 2. Intervalo para la media con $\sigma$ conocida · 🟢 NÚCLEO

Si los datos son normales, o $n$ es grande y vale el TCL, $P\left(-1.96\le\frac{\bar X-\mu}{\sigma/\sqrt n}\le1.96\right)=0.95$. Despejando $\mu$ de adentro:

$$P\left(\bar X-1.96\frac{\sigma}{\sqrt n}\ \le\ \mu\ \le\ \bar X+1.96\frac{\sigma}{\sqrt n}\right)=0.95 .$$

Para un **nivel de confianza** $1-\alpha$ cualquiera, se cambia $1.96$ por $z_{1-\alpha/2}$ ($1.645$ para el $90\,\%$, $2.576$ para el $99\,\%$):

$$\boxed{\ \bar x\pm z_{1-\alpha/2}\,\frac{\sigma}{\sqrt n}\ }$$

La mitad del ancho, $E=z\frac{\sigma}{\sqrt n}$, es el **margen de error**.

**Ejemplo.** Un aparato mide $g$ con $\sigma=0.05\ \text{m/s}^2$ conocida por su fabricante. Con $16$ mediciones, $\bar x=9.790$. El intervalo del $95\,\%$ es
$9.790\pm1.96\cdot\frac{0.05}{4}=9.790\pm0.025$, es decir $[9.765,\ 9.815]\ \text{m/s}^2$. El valor de referencia para Bogotá, cerca de $9.77$, está adentro.

**Qué quiere decir "$95\,\%$ de confianza".** El parámetro $\mu$ es fijo; lo aleatorio es el intervalo, porque depende de $\bar x$. La frase correcta es:
**el procedimiento produce intervalos que contienen a $\mu$ en el $95\,\%$ de las muestras.** Una vez calculado, $[9.765,\ 9.815]$ contiene o no contiene a
$\mu$; no hay un $95\,\%$ de probabilidad "dentro" de ese intervalo particular. La simulación lo muestra: de $50$ intervalos, unos $2$ o $3$ fallan, y no
sabes cuáles son los tuyos.

## Simulación: ¿cuántos intervalos atrapan a $\mu$?

Se toman $50$ muestras de tamaño $n$ de una población $N(10,\ 2^2)$, y para cada una se dibuja su intervalo de confianza. Los que no contienen a $\mu=10$
(la línea vertical) salen en rojo. Con "σ conocida" se usa $z$ y $\sigma=2$; sin marcarla, se usa $t$ con $s$, y los intervalos cambian de ancho de una
muestra a otra. Prueba $n=3$ sin σ conocida y nivel $95\,\%$: con $t$ fallan unos $2$ o $3$; si se usara $z$ con $s$, fallarían muchos más (ejercicio 6).

```{code-cell}
:tags: [hide-input]
def intervalos(n=10, nivel=0.95, sigma_conocida=True):
    g = np.random.default_rng(11)
    mu, sigma, m = 10.0, 2.0, 50
    datos = g.normal(mu, sigma, (m, n))
    xb = datos.mean(axis=1)
    if sigma_conocida:
        semi = stats.norm.ppf(0.5 + nivel / 2) * sigma / np.sqrt(n) * np.ones(m)
        etiqueta = f"z = {stats.norm.ppf(0.5 + nivel / 2):.3f}"
    else:
        s = datos.std(axis=1, ddof=1) if n > 1 else np.zeros(m)
        tq = stats.t(n - 1).ppf(0.5 + nivel / 2)
        semi = tq * s / np.sqrt(n)
        etiqueta = f"t con {n - 1} g. l. = {tq:.3f}"
    falla = np.abs(xb - mu) > semi
    fig, ax = plt.subplots(figsize=(9, 5))
    for i in range(m):
        c = "C3" if falla[i] else "C0"
        ax.plot([xb[i] - semi[i], xb[i] + semi[i]], [i, i], color=c, lw=2)
        ax.plot(xb[i], i, "o", color=c, ms=3)
    ax.axvline(mu, color="k", lw=1.5)
    ax.set_xlim(mu - 9, mu + 9); ax.set_ylim(-1, m)
    ax.set_xlabel("valor del intervalo  (línea negra: μ = 10)"); ax.set_ylabel("muestra n.º")
    ax.set_title(f"n = {n}, nivel {100*nivel:.0f} %, {etiqueta}:  {falla.sum()} de {m} intervalos no contienen a μ "
                 f"(se esperan unos {m*(1-nivel):.1f})", fontsize=10)
    ax.grid(alpha=0.3); plt.tight_layout(); plt.show()

intervalos()
```

```{code-cell}
:tags: [interactivo]
interact(intervalos,
         n=IntSlider(min=2, max=100, step=1, value=10, description="n"),
         nivel=Dropdown(options=[("90 %", 0.90), ("95 %", 0.95), ("99 %", 0.99)], value=0.95, description="nivel"),
         sigma_conocida=Checkbox(value=True, description="σ conocida"));
```

Con más datos los intervalos se encogen como $\frac1{\sqrt n}$; con más confianza se alargan. Lo que no cambia es la fracción que falla: es la que fijaste.

## 3. Intervalo para la media con $\sigma$ desconocida · 🟢 NÚCLEO

Es el caso de casi todo laboratorio: $\sigma$ se estima con los mismos datos. Por la U07, $\frac{\bar X-\mu}{s/\sqrt n}\sim t_{n-1}$ para datos normales, y el
mismo despeje da

$$\boxed{\ \bar x\pm t_{1-\alpha/2,\ n-1}\,\frac{s}{\sqrt n}\ }$$

**Ejemplo.** Cinco períodos de un péndulo: $2.012$, $1.998$, $2.005$, $2.021$ y $2.009$ s. Entonces $\bar x=2.0090$ s, $s=0.0085$ s y
$\frac{s}{\sqrt5}=0.0038$ s. Con $4$ grados de libertad, $t_{0.975}=2.776$, y el intervalo del $95\,\%$ es

$$2.0090\pm2.776\cdot0.0038=2.009\pm0.011\ \text{s}.$$

Con $1.96$ habría salido $\pm0.007$: un intervalo que se cree más preciso de lo que es. Con $n\ge30$ la diferencia entre $t$ y $z$ ya es pequeña, y por eso
muchos libros usan $z$ con $s$ para muestras grandes. Si los datos no son normales y $n$ es pequeño, ni $t$ ni $z$ están garantizados.

## 4. Intervalo para una proporción · 🟢 NÚCLEO

Con $\hat p\approx N\!\left(p,\frac{p(1-p)}n\right)$ (U07) y $p$ desconocida, se reemplaza $p$ por $\hat p$ en el error estándar:

$$\boxed{\ \hat p\pm z_{1-\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}\ }\qquad\text{si }n\hat p\text{ y }n(1-\hat p)\text{ pasan de }10.$$

**Ejemplo.** En una encuesta a $400$ estudiantes, $132$ trabajan: $\hat p=0.33$, error estándar $\sqrt{\frac{0.33\cdot0.67}{400}}=0.0235$, e intervalo del
$95\,\%$ $0.33\pm0.046$, es decir entre el $28\,\%$ y el $38\,\%$.

## 5. Intervalo para la varianza · 🟢 NÚCLEO

Para datos normales, $\frac{(n-1)s^2}{\sigma^2}\sim\chi^2_{n-1}$ (U07). Si $a$ y $b$ dejan $\frac\alpha2$ en cada cola de la $\chi^2_{n-1}$,
$P\left(a\le\frac{(n-1)s^2}{\sigma^2}\le b\right)=1-\alpha$, y al despejar $\sigma^2$ (que está en el denominador, así que las desigualdades se voltean):

$$\boxed{\ \frac{(n-1)s^2}{b}\ \le\ \sigma^2\ \le\ \frac{(n-1)s^2}{a}\ }$$

Para $\sigma$ se saca la raíz a los dos extremos. El intervalo **no** es simétrico alrededor de $s^2$, porque la $\chi^2$ no lo es.

**Ejemplo.** Con los cinco períodos, $s^2=7.25\times10^{-5}\ \text{s}^2$. Para $4$ grados de libertad, $a=0.484$ y $b=11.14$. El intervalo del $95\,\%$ para
$\sigma$ va de $\sqrt{\frac{4\cdot7.25\times10^{-5}}{11.14}}=0.0051$ s a $\sqrt{\frac{4\cdot7.25\times10^{-5}}{0.484}}=0.024$ s. Con cinco datos, $\sigma$
queda determinada apenas dentro de un factor de $5$: estimar dispersiones pide muchos más datos que estimar medias. Además, este intervalo depende
mucho de que los datos sean normales.

## 6. Tamaño de muestra · 🟢 NÚCLEO

Si quieres un margen de error $E$ con confianza $1-\alpha$, despeja $n$ de $E=z\frac{\sigma}{\sqrt n}$:

$$n=\left(\frac{z_{1-\alpha/2}\,\sigma}{E}\right)^2,\qquad\qquad n=\frac{z_{1-\alpha/2}^2\,p(1-p)}{E^2}\ \text{ para una proporción},$$

y redondea **hacia arriba**. Hace falta una idea previa de $\sigma$ (una medición piloto, la hoja del fabricante). Para una proporción, si no tienes idea de
$p$, usa $p=0.5$, que es el peor caso: $p(1-p)$ es máximo ahí.

**Ejemplo.** Para estimar el porcentaje de estudiantes que trabaja con un margen de $3$ puntos al $95\,\%$, sin idea previa:
$n=\frac{1.96^2\cdot0.25}{0.03^2}=1067.1$, así que $1068$ encuestas. Con margen de $2$ puntos harían falta $2401$: la precisión cuesta caro.

## 7. Reportar un resultado de laboratorio · 🟢 NÚCLEO

> 🔗 **Conexión con los laboratorios.** Esto es lo que haces en cada informe, ahora con su justificación:
>
> 1. **Valor central:** $\bar x$, el estimador insesgado de $\mu$.
> 2. **Incertidumbre estadística (tipo A):** $\frac{s}{\sqrt n}$, el error estándar estimado de la U07. Es la desviación estándar de $\bar x$, un intervalo
>    de "$68\,\%$". Si el curso pide $95\,\%$, se multiplica por $t_{0.975,\,n-1}$; dilo siempre en el informe.
> 3. **Otras incertidumbres (tipo B):** las que no salen de la dispersión, como la resolución del instrumento, $\frac{\Delta}{\sqrt{12}}$ de la U06B, o
>    la exactitud que da el fabricante.
> 4. **Combinarlas:** si son independientes, las varianzas se suman (U05): $u=\sqrt{u_A^2+u_B^2}$. La propagación a magnitudes calculadas es tema de la
>    [U10](u10-regresion.ipynb).
> 5. **Redondear:** la incertidumbre con una o dos cifras significativas, y el valor central hasta el mismo decimal.

**Ejemplo.** Los $60$ períodos de la U02 dan $\bar x=2.00614$ s y $s=0.0117$ s, medidos con un cronómetro de resolución $0.001$ s. Entonces
$u_A=\frac{0.0117}{\sqrt{60}}=0.00151$ s y $u_B=\frac{0.001}{\sqrt{12}}=0.00029$ s, y $u=\sqrt{0.00151^2+0.00029^2}=0.00154$ s. Se reporta

$$T=(2.0061\pm0.0015)\ \text{s}.$$

La resolución casi no aporta: al sumar en cuadratura, la incertidumbre mayor domina. Escribir $2.00614\pm0.00154$ o $2.0\pm0.0015$ estaría mal: lo primero
finge una precisión que no tienes en la incertidumbre, y lo segundo tira información del valor.

## 8. Media ponderada, incertidumbre interna y externa · 🔵 PROFUNDIZACIÓN

A veces tienes varias mediciones $x_i$ de la misma cantidad, **cada una con su propia incertidumbre** $\sigma_i$. No conviene el promedio simple, porque le da
el mismo peso a una medición mala que a una buena. El estimador de menor varianza es la **media ponderada** con pesos $w_i=\frac{1}{\sigma_i^2}$:

$$\bar x_w=\frac{\sum w_ix_i}{\sum w_i},\qquad\sigma_{\text{int}}=\frac{1}{\sqrt{\sum w_i}} .$$

$\sigma_{\text{int}}$, la **incertidumbre interna**, es la que se deduce de las $\sigma_i$ declaradas, como si fueran correctas. Con todas iguales, $\sigma_i=\sigma$,
se recupera $\bar x$ y $\frac\sigma{\sqrt n}$.

¿Y si las $\sigma_i$ están mal? Los datos mismos lo dicen. Se calcula

$$\chi^2=\sum w_i\,(x_i-\bar x_w)^2,\qquad\chi^2_{\text{red}}=\frac{\chi^2}{n-1}.$$

Si las incertidumbres son correctas, cada término es una desviación estandarizada al cuadrado y $\chi^2_{\text{red}}\approx1$ (U07). Si sale mucho mayor que
$1$, los datos se dispersan más de lo que dicen sus barras de error: las $\sigma_i$ se subestimaron, o hay un efecto que no se incluyó. La **incertidumbre
externa**, $\sigma_{\text{ext}}=\sigma_{\text{int}}\sqrt{\chi^2_{\text{red}}}$, se basa en la dispersión observada. La regla práctica es **reportar la mayor de
las dos** y, si $\chi^2_{\text{red}}$ es grande, buscar la causa.

> 🧪 **Esto lo mediste en el Lab 7 (puente de Wheatstone).** Midieron cuatro resistencias con un puente de hilo, cinco ensayos cada una, y obtuvieron
> $R_A\approx(6530\pm100)\ \Omega$, $R_B\approx(8150\pm70)\ \Omega$, $R_C\approx(1740\pm30)\ \Omega$ y $R_D\approx(142\pm3)\ \Omega$. Los cinco ensayos se
> dispersaban más de lo que decían sus incertidumbres: el $\chi^2$ reducido salió entre $3$ y $11$. La causa que encontraron es justo la que detecta esta
> prueba: la posición de equilibrio en el hilo se determinaba con $0.3$ a $1$ cm de incertidumbre real, no con los $0.05$ cm de la regla. Con
> $\chi^2_{\text{red}}$ así, la incertidumbre interna es demasiado optimista y la externa es la honesta. El ejercicio 10 muestra por qué el error del
> puente es mínimo con el equilibrio en el centro del hilo, y el 11 hace la cuenta completa con cinco ensayos.

## Ejercicios

**1 ★.** Un aparato mide $g$ con $\sigma=0.05\ \text{m/s}^2$ conocida. Con $16$ mediciones, $\bar x=9.790\ \text{m/s}^2$. (a) Da el intervalo del $95\,\%$.
(b) Y el del $99\,\%$. (c) ¿Por qué el de $99\,\%$ es más ancho, si es "más seguro"?

<details>
<summary>Pista 1</summary>

$\bar x\pm z\frac{\sigma}{\sqrt n}$ con $z=1.96$ y $z=2.576$.

</details>

<details>
<summary>Solución completa</summary>

(a) $9.790\pm0.025$, o $[9.765,\ 9.815]$. (b) $9.790\pm0.032$, o $[9.758,\ 9.822]$. (c) Para atrapar a $\mu$ con más frecuencia, la red tiene que ser más
grande: más confianza cuesta precisión, con los mismos datos.

</details>

**2 ★.** Cinco mediciones de una longitud dan $\bar x=24.32$ cm y $s=0.15$ cm. Da el intervalo del $95\,\%$ para la longitud media.

<details>
<summary>Pista 1</summary>

$\sigma$ es desconocida: usa $t$ con $4$ grados de libertad.

</details>

<details>
<summary>Solución completa</summary>

$24.32\pm2.776\cdot\frac{0.15}{\sqrt5}=24.32\pm0.19$ cm, o $[24.13,\ 24.51]$ cm.

</details>

**3 ★ ⏭️** *(repite el ejercicio 2).* Diez mediciones de un voltaje dan $\bar x=5.012$ V y $s=0.020$ V. Intervalo del $95\,\%$.

<details>
<summary>Solución completa</summary>

$t_{0.975,9}=2.262$: $5.012\pm2.262\cdot\frac{0.020}{\sqrt{10}}=5.012\pm0.014$ V.

</details>

**4 ★.** En una encuesta a $250$ personas, $90$ usan la bici para ir a estudiar o trabajar. Da el intervalo del $95\,\%$ para la proporción. ¿Se puede
afirmar que menos del $40\,\%$ la usa?

<details>
<summary>Pista 1</summary>

$\hat p=\frac{90}{250}$; revisa que $n\hat p$ y $n(1-\hat p)$ pasen de $10$.

</details>

<details>
<summary>Solución completa</summary>

$\hat p=0.36$, error estándar $\sqrt{\frac{0.36\cdot0.64}{250}}=0.0304$, intervalo $0.36\pm0.060$, o $[0.30,\ 0.42]$. Como incluye valores por encima de $0.40$,
estos datos no bastan para afirmarlo. La U09 hace esta pregunta con una prueba de hipótesis.

</details>

**5 ★★.** (a) Tu cronómetro de mano tiene $\sigma\approx0.05$ s por la reacción. ¿Cuántas mediciones necesitas para un margen de $0.01$ s al $95\,\%$?
(b) ¿Cuántas encuestas para estimar una proporción con margen de $5$ puntos al $95\,\%$, sin idea previa de $p$? (c) ¿Y si un piloto sugiere $p\approx0.1$?

<details>
<summary>Pista 1</summary>

$n=\left(\frac{z\sigma}E\right)^2$ y $n=\frac{z^2p(1-p)}{E^2}$, redondeando hacia arriba.

</details>

<details>
<summary>Solución completa</summary>

(a) $\left(\frac{1.96\cdot0.05}{0.01}\right)^2=96.04$, así que $97$. (b) $\frac{1.96^2\cdot0.25}{0.05^2}=384.2$, así que $385$. (c) $\frac{1.96^2\cdot0.09}{0.0025}=138.3$,
así que $139$: saber que $p$ está lejos de $0.5$ ahorra casi dos tercios de las encuestas.

</details>

**6 ★★.** **Qué pasa si usas $z$ en vez de $t$.** Con $n=3$ y datos normales, ¿con qué frecuencia contiene a $\mu$ el intervalo $\bar x\pm1.96\frac{s}{\sqrt n}$?
Calcúlalo con la $t$ y compruébalo con la simulación o con tu propio código.

<details>
<summary>Pista 1</summary>

El intervalo acierta cuando $\left|\frac{\bar X-\mu}{s/\sqrt n}\right|\le1.96$, y ese cociente es una $t_2$. Calcula `2 * stats.t(2).cdf(1.96) - 1`.

</details>

<details>
<summary>Solución completa</summary>

$2F_{t_2}(1.96)-1=0.811$: el intervalo que dice ser del $95\,\%$ en realidad es del $81\,\%$. Falla casi cuatro veces más de lo anunciado. Con $t_{0.975,2}=4.303$
sí se recupera el $95\,\%$.

</details>

**7 ★★.** Con los cinco períodos del péndulo de la sección 3 ($s=0.0085$ s), da el intervalo del $90\,\%$ para $\sigma$. Compáralo con el del $95\,\%$ de la
sección 5.

<details>
<summary>Pista 1</summary>

Para el $90\,\%$, $a$ y $b$ dejan $5\,\%$ en cada cola: `stats.chi2(4).ppf([0.05, 0.95])`.

</details>

<details>
<summary>Solución completa</summary>

$a=0.711$ y $b=9.488$. El intervalo para $\sigma$ va de $\sqrt{\frac{4\cdot7.25\times10^{-5}}{9.488}}=0.0055$ s a $\sqrt{\frac{4\cdot7.25\times10^{-5}}{0.711}}=0.020$ s,
algo más corto que el del $95\,\%$ ($0.0051$ a $0.024$ s), y todavía de casi un factor $4$.

</details>

**8 ★★.** **Un informe.** Mides una masa $8$ veces con una balanza de resolución $0.1$ g y obtienes $\bar x=47.3625$ g y $s=0.212$ g. (a) Calcula $u_A$,
$u_B$ y la incertidumbre combinada. (b) Escribe el resultado redondeado correctamente. (c) Si el informe pide un intervalo del $95\,\%$, ¿qué factor usas?

<details>
<summary>Pista 1</summary>

$u_A=\frac{s}{\sqrt n}$, $u_B=\frac{\Delta}{\sqrt{12}}$, y se combinan en cuadratura.

</details>

<details>
<summary>Solución completa</summary>

(a) $u_A=\frac{0.212}{\sqrt8}=0.075$ g, $u_B=\frac{0.1}{\sqrt{12}}=0.029$ g, $u=\sqrt{0.075^2+0.029^2}=0.080$ g. (b) $(47.36\pm0.08)$ g. (c) Con $7$ grados de
libertad, $t_{0.975}=2.365$: $47.36\pm0.19$ g. (Con una incertidumbre combinada, el número de grados de libertad efectivo es otro asunto; aquí domina
$u_A$, y usar $7$ es razonable.)

</details>

**9 ★★★.** **Insesgamiento.** (a) Repite la demostración de $E[s^2]=\sigma^2$ de la sección 1, justificando $\sum(X_i-\bar X)^2=\sum X_i^2-n\bar X^2$.
(b) Demuestra que el estimador $\hat\sigma^2=\frac1n\sum(X_i-\bar X)^2$ tiene sesgo $-\frac{\sigma^2}n$. (c) Comprueba (a) y (b) con una simulación: $100\,000$
muestras de tamaño $4$ de una $N(0,1)$, promediando los dos estimadores.

<details>
<summary>Pista 1</summary>

(a) Expande $(X_i-\bar X)^2=X_i^2-2X_i\bar X+\bar X^2$ y usa $\sum X_i=n\bar X$.

</details>

<details>
<summary>Pista 2</summary>

(c) `d = np.random.default_rng(1).normal(0, 1, (100000, 4))`, y luego `d.var(axis=1, ddof=1).mean()` y `d.var(axis=1, ddof=0).mean()`.

</details>

<details>
<summary>Solución completa</summary>

(a) $\sum X_i^2-2\bar X\cdot n\bar X+n\bar X^2=\sum X_i^2-n\bar X^2$, y el resto es la cuenta de la sección 1. (b) $E[\hat\sigma^2]=\frac{n-1}n\sigma^2$, así que
el sesgo es $\frac{n-1}n\sigma^2-\sigma^2=-\frac{\sigma^2}n$. (c) Salen cerca de $1.00$ y de $0.75=\frac34$.

</details>

**10 ★★.** **El puente de hilo (Lab 7).** En el equilibrio, $R_x=R_2\frac{L_3}{L_4}$, con $L_3+L_4=100$ cm. (a) Si la posición del equilibrio tiene
incertidumbre $\delta$, demuestra que la incertidumbre relativa del cociente es $\delta\left(\frac1{L_3}+\frac1{L_4}\right)=\frac{100\,\delta}{L_3L_4}$.
(b) Evalúala con el equilibrio en $50$, $20$ y $10$ cm, para $\delta=0.05$ cm y para $\delta=0.5$ cm. (c) ¿Dónde conviene que quede el equilibrio, y qué
dice esto de elegir $R_2\approx R_x$?

<details>
<summary>Pista 1</summary>

Mover el cursor $\delta$ cambia $L_3$ en $+\delta$ y $L_4$ en $-\delta$. Las incertidumbres relativas del numerador y del denominador se suman (no en
cuadratura, porque las dos vienen del mismo $\delta$).

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{\delta L_3}{L_3}+\frac{\delta}{L_4}=\delta\frac{L_3+L_4}{L_3L_4}$. (b) Con $\delta=0.05$ cm: $0.20\,\%$, $0.31\,\%$ y $0.56\,\%$. Con $\delta=0.5$ cm: $2.0\,\%$,
$3.1\,\%$ y $5.6\,\%$. (c) $L_3L_4$ es máximo cuando $L_3=L_4=50$ cm, así que el error es mínimo en el centro; eso pasa cuando $R_2\approx R_x$. Con una
incertidumbre real de medio centímetro en vez de $0.05$ cm, el error es diez veces mayor, que es lo que el $\chi^2$ reducido les mostró.

</details>

**11 ★★★.** **Media ponderada.** Cinco ensayos de una resistencia con el puente dan, en ohmios, $1712\pm10$, $1748\pm10$, $1735\pm15$, $1770\pm15$ y
$1729\pm10$. (Son números de ejemplo con el mismo comportamiento que tus ensayos del Lab 7, no los de tu bitácora.) (a) Calcula $\bar x_w$ y
$\sigma_{\text{int}}$. (b) Calcula $\chi^2$ y $\chi^2_{\text{red}}$. (c) Calcula $\sigma_{\text{ext}}$ y decide qué reportar. (d) Compara con el promedio simple
y $\frac{s}{\sqrt5}$.

<details>
<summary>Pista 1</summary>

Los pesos son $\frac1{100}$ para los tres de $\pm10$ y $\frac1{225}$ para los dos de $\pm15$. En Python: `w = 1 / sig**2`.

</details>

<details>
<summary>Pista 2</summary>

$\chi^2=\sum w_i(x_i-\bar x_w)^2$, con $n-1=4$ grados de libertad.

</details>

<details>
<summary>Solución completa</summary>

(a) $\bar x_w=1734.9\ \Omega$ y $\sigma_{\text{int}}=5.1\ \Omega$. (b) $\chi^2=12.8$ y $\chi^2_{\text{red}}=3.2$. (c) $\sigma_{\text{ext}}=5.1\sqrt{3.2}=9.1\ \Omega$; se
reporta $(1735\pm9)\ \Omega$, porque los ensayos se dispersan más de lo que sus barras permiten. (d) El promedio simple es $1738.8\ \Omega$ con
$\frac{s}{\sqrt5}=9.7\ \Omega$: parecido, porque las $\sigma_i$ no son muy distintas. La media ponderada importa más cuando unas mediciones son mucho mejores
que otras.

</details>

## Errores comunes

- **Decir "hay un $95\,\%$ de probabilidad de que $\mu$ esté en $[a,b]$"** para un intervalo ya calculado. El $95\,\%$ es del procedimiento.
- **Usar $z$ con $s$ y muestras pequeñas.** Con $n=3$, un "$95\,\%$" así es en realidad un $81\,\%$.
- **Reportar $\bar x\pm s$** como incertidumbre de la media, o no decir si el $\pm$ es una desviación estándar o un intervalo del $95\,\%$.
- **Redondear mal:** demasiadas cifras en la incertidumbre, o el valor central con más o menos decimales que ella.
- **Sumar incertidumbres independientes directamente** en lugar de en cuadratura.
- **Olvidar que el intervalo para $\sigma^2$ es asimétrico** y que depende mucho de que los datos sean normales.
- **Promediar sin pesos** mediciones con incertidumbres muy distintas, o ignorar un $\chi^2_{\text{red}}$ grande.

## Quiz

```{quiz} U08 · Estimación e intervalos
? Con $\sigma=4$ conocida y $n=64$, ¿cuál es el margen de error del intervalo del $95\,\%$ para la media?
= 0.98 ~ 1%
> $1.96\cdot\frac{4}{\sqrt{64}}=1.96\cdot0.5$.

? Para reducir a la mitad el margen de error, con la misma confianza, ¿por cuánto se multiplica $n$?
= 4
> $E\propto\frac{1}{\sqrt n}$.

? Con $n=10$ datos y $\sigma$ desconocida, ¿cuántos grados de libertad tiene la $t$ del intervalo para la media?
= 9
> $n-1$.

? Para estimar una proporción con margen de $10$ puntos al $95\,\%$ y sin idea previa de $p$, ¿cuántas encuestas hacen falta como mínimo?
= 97
> $\frac{1.96^2\cdot0.25}{0.1^2}=96.04$, y se redondea hacia arriba.

? Calculaste un intervalo del $95\,\%$ para $\mu$: $[4.2,\ 5.0]$. ¿Qué afirmación es correcta?
- [x] El método usado atrapa a $\mu$ en el $95\,\%$ de las muestras
- [ ] $\mu$ está en $[4.2,\ 5.0]$ con probabilidad $0.95$ :: $\mu$ es fijo: está o no está; lo aleatorio era el intervalo.
- [ ] El $95\,\%$ de los datos está entre $4.2$ y $5.0$ :: El intervalo es para la media, no para los datos, y es mucho más angosto que ellos.
> Es la interpretación de "confianza".

? Una media ponderada da $\chi^2_{\text{red}}=9$. ¿Qué conviene reportar como incertidumbre?
- [x] la externa, $3\,\sigma_{\text{int}}$
- [ ] la interna, porque sale de las incertidumbres declaradas :: Los datos muestran que esas incertidumbres son demasiado pequeñas.
- [ ] cero, porque el $\chi^2$ grande invalida la medición :: La medición sirve; hay que ampliar la incertidumbre y buscar la causa.
> $\sigma_{\text{ext}}=\sigma_{\text{int}}\sqrt{9}$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Estimadores</summary>

Insesgado: $E[\hat\theta]=\theta$. $\bar X$, $\hat p$ y $s^2$ (con $n-1$) lo son. Error cuadrático medio $=$ varianza $+$ sesgo$^2$. Con $n$ en vez de $n-1$, el sesgo
es $-\frac{\sigma^2}n$.

</details>

<details>
<summary>🃏 Intervalos para la media</summary>

$\sigma$ conocida: $\bar x\pm z\frac\sigma{\sqrt n}$. $\sigma$ desconocida: $\bar x\pm t_{n-1}\frac{s}{\sqrt n}$. $z_{0.975}=1.96$; $t_{0.975,4}=2.776$. El $95\,\%$ es la
frecuencia con que el método acierta.

</details>

<details>
<summary>🃏 Proporción y varianza</summary>

$\hat p\pm z\sqrt{\frac{\hat p(1-\hat p)}n}$. Para $\sigma^2$: $\left[\frac{(n-1)s^2}{b},\ \frac{(n-1)s^2}{a}\right]$ con los percentiles de la $\chi^2_{n-1}$; asimétrico y sensible a la
normalidad.

</details>

<details>
<summary>🃏 Tamaño de muestra</summary>

$n=\left(\frac{z\sigma}E\right)^2$; para proporción $n=\frac{z^2p(1-p)}{E^2}$, con $p=0.5$ si no sabes nada. Redondear hacia arriba. Margen a la mitad, cuatro veces $n$.

</details>

<details>
<summary>🃏 Reportar y ponderar</summary>

$u=\sqrt{u_A^2+u_B^2}$ con $u_A=\frac s{\sqrt n}$ y $u_B=\frac\Delta{\sqrt{12}}$; incertidumbre con $1$-$2$ cifras. Media ponderada con $w_i=\frac1{\sigma_i^2}$; si
$\chi^2_{\text{red}}\gg1$, reportar $\sigma_{\text{ext}}=\sigma_{\text{int}}\sqrt{\chi^2_{\text{red}}}$.

</details>

## Para leer más

- **DeGroot**, *Probability and Statistics*: el capítulo de distribuciones muestrales de estimadores tiene los intervalos de confianza (con la $t$ y la
  $\chi^2$) y el de estimación tiene el insesgamiento y el error cuadrático medio. Tienes su manual de soluciones para los ejercicios.
- La documentación de SciPy, `scipy.stats.t.interval` y `scipy.stats.norm.interval`, que dan los extremos de un intervalo con una sola línea.
- Para reportar incertidumbres, la *Guía para la expresión de la incertidumbre de medida* (GUM) del BIPM, que define las incertidumbres tipo A y
  tipo B y la regla de sumarlas en cuadratura. Es gratuita en el sitio del BIPM.
