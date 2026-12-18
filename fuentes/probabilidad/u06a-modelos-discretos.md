# U06A · Modelos discretos: Bernoulli, binomial, hipergeométrica y Poisson

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U04](u04-probabilidad-bayes.ipynb) (combinaciones, independencia) y [U05](u05-variables-aleatorias.ipynb)
(función de probabilidad, esperanza, varianza, linealidad).
**Al terminar podrás:** reconocer en un enunciado cuándo una variable es Bernoulli, binomial, hipergeométrica, de Poisson o geométrica, calcular sus
probabilidades a mano y con `scipy.stats`, usar sus fórmulas de media y varianza, aproximar una binomial por una Poisson cuando corresponde, y explicar
por qué la incertidumbre de un conteo de $N$ eventos es $\sqrt N$.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · 🟢 NÚCLEO

En la U05, cada problema traía su propia $p(x)$. En la práctica, unas pocas situaciones se repiten todo el tiempo: **contar éxitos en intentos
independientes**, **sacar de una caja sin devolver**, **contar eventos que llegan al azar en el tiempo**. Cada una tiene su modelo, con su fórmula, su
media y su varianza ya calculadas. El trabajo de esta unidad es aprender a **reconocer** cuál modelo pide un problema; después, el cálculo es aplicar la
fórmula o llamar a `scipy.stats`.

| Situación | Modelo | Parámetros | Media | Varianza |
|---|---|---|---|---|
| un intento, éxito o fracaso | Bernoulli | $p$ | $p$ | $p(1-p)$ |
| éxitos en $n$ intentos independientes | binomial | $n,\ p$ | $np$ | $np(1-p)$ |
| éxitos al sacar $n$ de $N$ sin devolver, con $K$ éxitos en la caja | hipergeométrica | $N,\ K,\ n$ | $n\frac KN$ | $n\frac KN\left(1-\frac KN\right)\frac{N-n}{N-1}$ |
| eventos al azar con tasa constante, en un intervalo | Poisson | $\lambda$ | $\lambda$ | $\lambda$ |
| intentos hasta el primer éxito | geométrica | $p$ | $\frac1p$ | $\frac{1-p}{p^2}$ |

## 1. Bernoulli · 🟢 NÚCLEO

El experimento más simple: un intento con dos resultados, **éxito** ($X=1$) con probabilidad $p$ y **fracaso** ($X=0$) con probabilidad $1-p$. Una moneda,
una resistencia defectuosa o no, un fotón detectado o no. Con la U05:

$$E[X]=0\cdot(1-p)+1\cdot p=p,\qquad E[X^2]=p,\qquad\mathrm{Var}(X)=p-p^2=p(1-p).$$

La varianza es máxima con $p=\frac12$ (la incertidumbre más grande) y vale $0$ con $p=0$ o $p=1$ (no hay azar). "Éxito" es solo un nombre: puede ser
"la pieza sale defectuosa".

## 2. Binomial · 🟢 NÚCLEO

Se repite un intento de Bernoulli $n$ veces y $X$ cuenta los éxitos. Es binomial, $X\sim\mathrm{Bin}(n,p)$, si se cumplen cuatro condiciones:

1. cada intento tiene **dos** resultados;
2. los intentos son **independientes**;
3. el número de intentos $n$ está **fijo** de antemano;
4. la probabilidad de éxito $p$ es **la misma** en todos.

Una secuencia concreta con $k$ éxitos y $n-k$ fracasos tiene probabilidad $p^k(1-p)^{n-k}$, por la independencia, y hay $\binom nk$ secuencias así (escoger
en qué intentos caen los éxitos). Entonces

$$P(X=k)=\binom nk\,p^k(1-p)^{n-k},\qquad k=0,1,\dots,n.$$

**Media y varianza sin sumar nada.** $X=X_1+\cdots+X_n$, con cada $X_i$ una Bernoulli. Por la linealidad de la U05, $E[X]=np$, y como los intentos son
independientes, las varianzas se suman: $\mathrm{Var}(X)=np(1-p)$.

**Ejemplo.** El $5\,\%$ de las resistencias de un fabricante salen fuera de tolerancia, de forma independiente. En una bolsa de $20$:

- ninguna mala: $P(X=0)=0.95^{20}=0.358$;
- a lo sumo una: $P(X\le1)=0.95^{20}+20\cdot0.05\cdot0.95^{19}=0.736$;
- en promedio, $np=1$ mala por bolsa, con $\sigma=\sqrt{20\cdot0.05\cdot0.95}=0.97$.

En Python: `stats.binom(20, 0.05).pmf(0)`, `.cdf(1)`, `.mean()`, `.std()`. Para "al menos", `.sf(k)` da $P(X>k)$.

## 3. Hipergeométrica · 🟢 NÚCLEO

Una caja tiene $N$ objetos, $K$ de ellos "éxitos". Se sacan $n$ **sin devolver** y $X$ cuenta los éxitos. Ahora los intentos **no** son independientes:
después de sacar un defectuoso quedan menos. Contando como en la U04:

$$P(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}.$$

Es el cálculo de la caja de $10$ resistencias con $2$ defectuosas de la U04: $P(X=0)=\frac{\binom20\binom83}{\binom{10}3}=0.467$.

La media es la misma de la binomial con $p=\frac KN$, pero la varianza lleva el **factor de corrección** $\frac{N-n}{N-1}<1$: sin devolver se sabe un poco
más de la caja con cada pieza, y la dispersión baja. Si se saca toda la caja ($n=N$), el factor es $0$: no hay azar.

**Cuándo da igual.** Si la caja es grande frente a la muestra, $n\ll N$ (una regla práctica: $n<0.05N$), sacar sin devolver casi no cambia la caja y la
hipergeométrica es casi una binomial. Por eso una encuesta a $1000$ personas de una ciudad se trata como binomial aunque nadie sea encuestado dos veces.
En Python, `stats.hypergeom(N, K, n)` (en ese orden: total, éxitos, sacados).

## 4. Poisson: conteos al azar · 🟢 NÚCLEO

Un contador Geiger cuenta desintegraciones; un detector cuenta fotones; una central cuenta llamadas. Los eventos llegan **al azar**, de forma
**independiente** y con una **tasa constante** $r$ (eventos por segundo). El número de eventos en un intervalo de duración $t$ es de Poisson con
$\lambda=rt$:

$$P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!},\qquad k=0,1,2,\dots\qquad E[X]=\lambda,\qquad\mathrm{Var}(X)=\lambda.$$

**De dónde sale.** Se parte el intervalo en $n$ pedacitos tan cortos que en cada uno pasa un evento o ninguno, con probabilidad $p=\frac\lambda n$. El
número de eventos es $\mathrm{Bin}\left(n,\frac\lambda n\right)$, y cuando $n\to\infty$ esa binomial tiende a la Poisson (ejercicio 10). Por eso la Poisson es
también la **aproximación de la binomial** cuando $n$ es grande y $p$ pequeña, con $\lambda=np$: muchos núcleos, cada uno con una probabilidad mínima de
desintegrarse en el intervalo.

Que $\sum_k\frac{e^{-\lambda}\lambda^k}{k!}=1$ es la serie de Taylor de $e^\lambda$.

**La incertidumbre de un conteo.** Como la varianza es igual a la media, si cuentas $N$ eventos la mejor estimación de $\lambda$ es $N$ y su desviación
estándar es $\sqrt N$. **Un conteo de $N$ eventos se reporta como $N\pm\sqrt N$**, y su incertidumbre relativa es $\frac1{\sqrt N}$: con $100$ cuentas, $10\,\%$;
con $10\,000$, $1\,\%$. Para medir una tasa con el doble de precisión hay que contar cuatro veces más tiempo.

Además, la suma de Poisson independientes es Poisson, con los $\lambda$ sumados: la señal más el fondo, o dos intervalos seguidos.

**Ejemplo (el contador de la U02).** Los $40$ intervalos de $10$ s de la U02 tenían $\bar x=3.3$ y $s^2=2.68$: media y varianza parecidas, como pide Poisson.
Si se toma $\lambda=3.3$, el número de intervalos esperado con $k$ cuentas es $40\,P(X=k)$:

```{code-cell}
:tags: [hide-input]
k = np.arange(7)
obs = np.array([2, 5, 5, 8, 10, 7, 3])
esp = 40 * stats.poisson(3.3).pmf(k)
esp[-1] = 40 * stats.poisson(3.3).sf(5)        # la última barra es "6 o más"
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.bar(k - 0.2, obs, width=0.4, color="C0", label="observado (40 intervalos, U02)")
ax.bar(k + 0.2, esp, width=0.4, color="C1", label="esperado con Poisson, λ = 3.3")
ax.set_xticks(k, ["0", "1", "2", "3", "4", "5", "6 o más"])
ax.set_xlabel("cuentas en 10 s"); ax.set_ylabel("número de intervalos")
ax.legend(fontsize=9); plt.tight_layout(); plt.show()
```

Las barras no coinciden exactamente, y no deberían: con $40$ intervalos, cada barra observada fluctúa unas $\sqrt{\text{esperado}}$ unidades. Decidir si
las diferencias son "demasiado grandes" es una prueba $\chi^2$ de bondad de ajuste, en la U09.

## Simulación: binomial frente a Poisson

Escoge $n$ y $p$. Las barras azules son la binomial exacta y las naranjas la Poisson con $\lambda=np$. Con $n=10$ y $p=0.5$ se ven distintas; con $n=200$ y
$p=0.02$ casi no se distinguen. El título da la mayor diferencia entre las dos.

```{code-cell}
:tags: [hide-input]
def comparar(n=20, p=0.1):
    lam = n * p
    kmax = int(max(10, lam + 5 * np.sqrt(lam) + 2))
    k = np.arange(0, kmax + 1)
    pb = stats.binom(n, p).pmf(k)
    pp = stats.poisson(lam).pmf(k)
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.bar(k - 0.2, pb, width=0.4, color="C0", label=f"binomial n = {n}, p = {p:.3f}  (σ² = {n*p*(1-p):.2f})")
    ax.bar(k + 0.2, pp, width=0.4, color="C1", label=f"Poisson λ = {lam:.2f}  (σ² = {lam:.2f})")
    ax.set_xlim(-0.8, kmax + 0.8); ax.set_xlabel("k"); ax.set_ylabel("P(X = k)")
    ax.set_title(f"mayor diferencia |binomial − Poisson| = {np.max(np.abs(pb - pp)):.4f}", fontsize=10)
    ax.legend(fontsize=9); plt.tight_layout(); plt.show()

comparar()
```

```{code-cell}
:tags: [interactivo]
interact(comparar,
         n=IntSlider(min=2, max=300, step=1, value=20, description="n"),
         p=FloatSlider(min=0.005, max=0.6, step=0.005, value=0.1, readout_format=".3f", description="p"));
```

La varianza de la binomial, $np(1-p)$, siempre es un poco menor que la de la Poisson, $np$; con $p$ pequeña el factor $1-p$ casi vale $1$, y por eso coinciden.

## 5. Geométrica: esperar el primer éxito · 🔵 PROFUNDIZACIÓN

Se repiten intentos de Bernoulli independientes **hasta** el primer éxito, y $X$ es el número de intentos. Para que el primer éxito salga en el intento $k$
hacen falta $k-1$ fracasos y luego un éxito:

$$P(X=k)=(1-p)^{k-1}p,\qquad k=1,2,3,\dots\qquad E[X]=\frac1p,\qquad\mathrm{Var}(X)=\frac{1-p}{p^2}.$$

Las probabilidades forman una serie geométrica, y la media sale de derivarla:
$\sum_{k\ge1}k\,x^{k-1}=\frac{1}{(1-x)^2}$ con $x=1-p$ da $E[X]=p\cdot\frac1{p^2}=\frac1p$. Si un dado saca seis con probabilidad $\frac16$, en promedio hay que
lanzarlo $6$ veces.

> 🔗 **Conexión con Cálculo Integral.** Esta es la variable "con infinitos valores" de la [U5A de Integral](../integral/u5a-sucesiones-series.ipynb):
> que sus probabilidades sumen $1$ es la suma de una serie geométrica, y la media $\frac1p$ sale de derivar esa serie término a término, lo que es
> válido dentro del radio de convergencia ($|1-p|<1$). La Poisson usa otra serie de esa unidad, la de Taylor de $e^\lambda$.

**Sin memoria.** $P(X>m+k\mid X>m)=P(X>k)$: si ya llevas $m$ fracasos, lo que falta se comporta como si empezaras de cero. La moneda no recuerda que lleva
diez sellos seguidos, y "ya le toca cara" es la **falacia del jugador**. La versión continua de esta propiedad es la de la exponencial en la
[U06B](u06b-modelos-continuos.ipynb).

> 🔗 **Conexión con Mecánica Analítica I.** Contar partículas dispersadas en un detector es un proceso de Poisson, con fluctuación $\sqrt N$ ([U13 de Analítica](../analitica/u13-dispersion.ipynb)).

## Ejercicios

**1 ★.** Un quiz tiene $10$ preguntas de selección múltiple con $4$ opciones. Si contestas todas al azar: (a) ¿qué modelo sigue el número de aciertos y
con qué parámetros? (b) ¿Probabilidad de no acertar ninguna? (c) ¿De acertar $5$ o más? (d) ¿Cuántas aciertas en promedio?

<details>
<summary>Pista 1</summary>

Revisa las cuatro condiciones de la binomial. La probabilidad de acertar una pregunta al azar es $\frac14$.

</details>

<details>
<summary>Pista 2</summary>

(c) "$5$ o más" es $1-P(X\le4)$; con Python, `stats.binom(10, 0.25).sf(4)`.

</details>

<details>
<summary>Solución completa</summary>

(a) $\mathrm{Bin}(10,\,0.25)$. (b) $0.75^{10}=0.056$. (c) $0.078$: menos del $8\,\%$. (d) $np=2.5$.

</details>

**2 ★.** Una fuente produce en promedio $2$ cuentas por segundo en un detector. (a) ¿Probabilidad de que en un segundo no haya ninguna cuenta? (b) ¿De
que haya $3$ o más? (c) ¿Cuál es el número esperado de cuentas en $5$ s, y su desviación estándar?

<details>
<summary>Pista 1</summary>

(a) y (b) con $\lambda=2$. Para (b), usa el complemento: $1-P(0)-P(1)-P(2)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $e^{-2}=0.135$. (b) $1-e^{-2}(1+2+2)=1-5e^{-2}=0.323$. (c) $\lambda=rt=10$, con $\sigma=\sqrt{10}=3.2$.

</details>

**3 ★ ⏭️** *(repite el ejercicio 1).* El $30\,\%$ de los estudiantes de un curso trabaja. Escoges $12$ al azar de un curso muy grande. ¿Probabilidad de que
exactamente $4$ trabajen? ¿De que trabajen a lo sumo $2$?

<details>
<summary>Solución completa</summary>

$X\sim\mathrm{Bin}(12,\,0.3)$: $P(X=4)=\binom{12}4\,0.3^4\,0.7^8=0.231$ y $P(X\le2)=0.253$.

</details>

**4 ★★.** Un lote de $50$ condensadores tiene $5$ defectuosos. Se prueban $5$ escogidos al azar, sin devolver. (a) ¿Probabilidad de no encontrar ninguno
defectuoso? (b) Compárala con la que darías si usaras la binomial con $p=0.1$. (c) Compara las dos varianzas y explica la diferencia.

<details>
<summary>Pista 1</summary>

(a) Hipergeométrica con $N=50$, $K=5$, $n=5$: $\frac{\binom50\binom{45}5}{\binom{50}5}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $0.577$. (b) $0.9^5=0.590$: cerca, pero la muestra es el $10\,\%$ del lote, por encima de la regla del $5\,\%$. (c) Binomial: $5\cdot0.1\cdot0.9=0.45$.
Hipergeométrica: $0.45\cdot\frac{45}{49}=0.413$. Sin devolver, cada pieza sacada informa sobre las que quedan, y la dispersión baja.

</details>

**5 ★★.** En $100$ s, un contador registra $400$ cuentas. (a) Reporta la tasa con su incertidumbre. (b) ¿Cuánto tiempo hay que contar para tener la tasa
con una incertidumbre relativa del $1\,\%$? (c) Sin la fuente, en $100$ s se cuentan $90$ cuentas de fondo. Reporta la tasa neta de la fuente con su
incertidumbre.

<details>
<summary>Pista 1</summary>

(a) $N\pm\sqrt N$ cuentas, y luego divide por el tiempo (que se conoce sin error). (b) La incertidumbre relativa es $\frac1{\sqrt N}$.

</details>

<details>
<summary>Pista 2</summary>

(c) La tasa neta es una resta de dos conteos independientes: las varianzas **se suman** (U05).

</details>

<details>
<summary>Solución completa</summary>

(a) $400\pm20$ cuentas, $r=(4.0\pm0.2)\ \text{s}^{-1}$, un $5\,\%$. (b) $\frac1{\sqrt N}=0.01$ pide $N=10\,000$ cuentas: a $4$ por segundo, $2500$ s, unos $42$ minutos.
(c) Neta: $\frac{400-90}{100}=3.1\ \text{s}^{-1}$, con $\sigma=\frac{\sqrt{400+90}}{100}=0.22\ \text{s}^{-1}$: $(3.1\pm0.2)\ \text{s}^{-1}$. Restar el fondo aumenta la
incertidumbre relativa, de $5\,\%$ a $7\,\%$.

</details>

**6 ★★.** Una muestra tiene $1000$ núcleos inestables y cada uno se desintegra en el próximo minuto con probabilidad $0.002$, de forma independiente.
(a) Calcula con la binomial la probabilidad de $0$, $1$, $2$ y $3$ desintegraciones. (b) Repite con la Poisson. (c) ¿Por qué coinciden tan bien?

<details>
<summary>Pista 1</summary>

$\lambda=np=2$. Usa `stats.binom(1000, 0.002).pmf([0, 1, 2, 3])` y `stats.poisson(2).pmf([0, 1, 2, 3])`.

</details>

<details>
<summary>Solución completa</summary>

(a) $0.1351$, $0.2707$, $0.2709$, $0.1806$. (b) $0.1353$, $0.2707$, $0.2707$, $0.1804$. (c) $n$ grande y $p$ muy pequeña: es exactamente el límite de la sección 4.
En física nuclear casi nunca se usa la binomial: $n$ es del orden de $10^{20}$ y nadie lo conoce, pero $\lambda$ sí se mide.

</details>

**7 ★★.** (a) Con un dado, ¿probabilidad de que el primer seis salga en el cuarto lanzamiento? (b) ¿Cuántos lanzamientos se necesitan en promedio? (c)
Llevas $10$ lanzamientos sin seis. ¿Cuál es la probabilidad de que el próximo sea seis? ¿Cuántos más esperas, en promedio?

<details>
<summary>Pista 1</summary>

(a) Tres fracasos seguidos y un éxito. (c) Usa la propiedad de no tener memoria.

</details>

<details>
<summary>Solución completa</summary>

(a) $\left(\frac56\right)^3\frac16=0.096$. (b) $\frac1p=6$. (c) $\frac16$, igual que siempre; y en promedio $6$ más, no menos. Los lanzamientos son independientes:
el dado no "debe" un seis.

</details>

**8 ★★.** Deduce $E[X]=np$ y $\mathrm{Var}(X)=np(1-p)$ para la binomial escribiéndola como suma de Bernoulli. ¿En qué paso usas la independencia? ¿Cuál
de los dos resultados sigue valiendo para la hipergeométrica, y por qué?

<details>
<summary>Pista 1</summary>

$X=X_1+\cdots+X_n$ con $X_i=1$ si el intento $i$ es éxito. La media de una suma es la suma de medias siempre (U05); la varianza de una suma, solo con
independencia.

</details>

<details>
<summary>Solución completa</summary>

$E[X]=\sum E[X_i]=np$ y, por independencia, $\mathrm{Var}(X)=\sum\mathrm{Var}(X_i)=np(1-p)$. La independencia solo se usa en la varianza. En la hipergeométrica
cada $X_i$ sigue siendo una Bernoulli con $p=\frac KN$ (por simetría, cualquier sacada tiene la misma probabilidad de ser éxito), así que la media sigue
siendo $n\frac KN$; pero las $X_i$ dependen entre sí (con covarianza negativa), y por eso aparece el factor de corrección.

</details>

**9 ★★.** El banco de un parque recibe, en promedio, $6$ ciclistas por hora que se detienen a descansar (llegadas al azar). (a) ¿Probabilidad de que en
$20$ minutos no llegue ninguno? (b) ¿De que en una hora lleguen más de $10$? (c) ¿Por qué el número de ciclistas en un día entero probablemente **no** es de
Poisson con $\lambda=6\cdot24$?

<details>
<summary>Pista 1</summary>

(a) Ajusta la tasa al intervalo: $\lambda=rt$ con $t=\frac13$ h.

</details>

<details>
<summary>Solución completa</summary>

(a) $\lambda=2$: $e^{-2}=0.135$. (b) $\lambda=6$: `stats.poisson(6).sf(10)` $=0.043$. (c) La tasa no es constante: de noche casi nadie pasa y los domingos pasan
muchos. Poisson exige tasa constante; con una tasa que cambia, la varianza del total sale mayor que la media.

</details>

**10 ★★★.** Demuestra que si $n\to\infty$ con $np=\lambda$ fijo, $\binom nk p^k(1-p)^{n-k}\to\frac{e^{-\lambda}\lambda^k}{k!}$ para cada $k$ fijo.

<details>
<summary>Pista 1</summary>

Escribe $p=\frac\lambda n$ y separa: $\frac{n(n-1)\cdots(n-k+1)}{n^k}\cdot\frac{\lambda^k}{k!}\cdot\left(1-\frac\lambda n\right)^n\cdot\left(1-\frac\lambda n\right)^{-k}$.

</details>

<details>
<summary>Pista 2</summary>

El primer factor tiene $k$ términos (fijo) y cada uno tiende a $1$. El tercero es el límite que define $e^{-\lambda}$. El cuarto tiene exponente fijo.

</details>

<details>
<summary>Solución completa</summary>

$\frac{n(n-1)\cdots(n-k+1)}{n^k}=1\cdot\left(1-\frac1n\right)\cdots\left(1-\frac{k-1}n\right)\to1$; $\left(1-\frac\lambda n\right)^n\to e^{-\lambda}$; $\left(1-\frac\lambda n\right)^{-k}\to1$. El
producto tiende a $\frac{\lambda^k}{k!}e^{-\lambda}$.

</details>

**11 ★★★.** (a) Con $\lambda=3.3$, comprueba los valores esperados de la figura de la sección 4 para $k=3$ y $k=4$. (b) Calcula para la Poisson
$\sum_k k\,P(X=k)$ y deduce $E[X]=\lambda$. (c) Calcula $E[X(X-1)]$ y de ahí $\mathrm{Var}(X)=\lambda$.

<details>
<summary>Pista 1</summary>

(b) El término $k=0$ es cero; en los demás, $\frac{k}{k!}=\frac1{(k-1)!}$. Saca un $\lambda$ y cambia el índice a $j=k-1$.

</details>

<details>
<summary>Pista 2</summary>

(c) Igual, con $\frac{k(k-1)}{k!}=\frac1{(k-2)!}$ y $\lambda^2$ afuera. Luego $\mathrm{Var}=E[X(X-1)]+E[X]-E[X]^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $40\cdot\frac{e^{-3.3}3.3^3}{6}=8.84$ y $40\cdot\frac{e^{-3.3}3.3^4}{24}=7.29$. (b) $\sum_{k\ge1}\frac{e^{-\lambda}\lambda^k}{(k-1)!}=\lambda e^{-\lambda}\sum_{j\ge0}\frac{\lambda^j}{j!}=\lambda$.
(c) $E[X(X-1)]=\lambda^2e^{-\lambda}\sum_{j\ge0}\frac{\lambda^j}{j!}=\lambda^2$, así que $E[X^2]=\lambda^2+\lambda$ y $\mathrm{Var}(X)=\lambda$.

</details>

## Errores comunes

- **Usar la binomial sin independencia o con $p$ cambiante** (sacar sin devolver de una caja pequeña).
- **Olvidar el factor $\binom nk$**: $p^k(1-p)^{n-k}$ es la probabilidad de **una** secuencia, no de todas las que tienen $k$ éxitos.
- **No ajustar $\lambda$ al intervalo.** Si la tasa es $2$ por segundo, en $5$ s es $\lambda=10$.
- **Reportar un conteo sin $\pm\sqrt N$**, o restar un fondo sin sumar las varianzas.
- **Usar Poisson con tasa que cambia** (horas pico, una fuente que decae durante la medición).
- **Creer que un intento "debe" salir bien** después de muchos fracasos (falacia del jugador).
- **Confundir `.cdf(k)` con $P(X<k)$.** Es $P(X\le k)$; para "más de $k$", `.sf(k)`.

## Quiz

```{quiz} U06A · Modelos discretos
? $X\sim\mathrm{Bin}(4,\,0.5)$. ¿Cuánto vale $P(X=2)$?
= 0.375
> $\binom42\cdot0.5^4=\frac6{16}$.

? Con $X\sim\mathrm{Bin}(100,\,0.2)$, ¿cuánto vale $\mathrm{Var}(X)$?
= 16
> $np(1-p)=100\cdot0.2\cdot0.8$.

? Se cuentan $2500$ eventos. ¿Cuál es la incertidumbre relativa del conteo, en porcentaje?
= 2 ~ 1%
> $\frac{\sqrt{2500}}{2500}=\frac{50}{2500}=2\,\%$.

? Una tasa de $0.5$ eventos por minuto. ¿Cuánto vale $\lambda$ para un intervalo de $1$ hora?
= 30
> $\lambda=rt=0.5\cdot60$.

? Se sacan $4$ cartas de una baraja sin devolverlas y se cuentan los ases. El modelo exacto es:
- [x] hipergeométrico
- [ ] binomial :: Sin devolver, la probabilidad de as cambia con cada carta.
- [ ] de Poisson :: No hay una tasa en el tiempo; hay una caja finita.
> $N=52$, $K=4$, $n=4$.

? Para la Poisson, ¿qué relación hay entre la media y la varianza?
- [x] son iguales
- [ ] la varianza es la raíz de la media :: Eso es la desviación estándar.
- [ ] la varianza es menor :: Eso le pasa a la binomial frente a la Poisson.
> $E[X]=\mathrm{Var}(X)=\lambda$, y por eso $\sigma=\sqrt\lambda$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Bernoulli y binomial</summary>

Bernoulli: $1$ con $p$, $0$ con $1-p$; media $p$, varianza $p(1-p)$. Binomial: éxitos en $n$ intentos independientes con $p$ fijo;
$P(X=k)=\binom nkp^k(1-p)^{n-k}$; media $np$, varianza $np(1-p)$.

</details>

<details>
<summary>🃏 Hipergeométrica</summary>

$n$ de $N$ sin devolver, $K$ éxitos en la caja: $P(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}$. Media $n\frac KN$; varianza la binomial por $\frac{N-n}{N-1}$. Si
$n<5\,\%$ de $N$, casi binomial.

</details>

<details>
<summary>🃏 Poisson</summary>

Eventos al azar, independientes, tasa constante $r$; en un tiempo $t$, $\lambda=rt$. $P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!}$; media $=$ varianza $=\lambda$. Límite de la
binomial con $n$ grande, $p$ pequeña.

</details>

<details>
<summary>🃏 Conteos</summary>

$N$ cuentas: $N\pm\sqrt N$, incertidumbre relativa $\frac1{\sqrt N}$. Para mejorar el doble, contar cuatro veces más. Restar fondo: las varianzas se suman.

</details>

<details>
<summary>🃏 Geométrica</summary>

Intentos hasta el primer éxito: $P(X=k)=(1-p)^{k-1}p$, media $\frac1p$, varianza $\frac{1-p}{p^2}$. Sin memoria: lo que falta no depende de lo que ya pasó.

</details>

## Para leer más

- **Ross**, *A First Course in Probability*: el capítulo de variables aleatorias discretas trata la Bernoulli, la binomial, la Poisson (con la aproximación
  a la binomial y muchos ejemplos de conteos), la geométrica, la binomial negativa y la hipergeométrica. Es la mejor referencia para esta unidad.
- **DeGroot**, *Probability and Statistics*: el capítulo de distribuciones especiales, con las mismas distribuciones y sus funciones generadoras de
  momentos. Tienes su manual de soluciones.
- La documentación de SciPy, `scipy.stats.binom`, `scipy.stats.hypergeom`, `scipy.stats.poisson` y `scipy.stats.geom` (cada una con `.pmf`, `.cdf`, `.sf`,
  `.mean` y `.var`).
