# U09 · Pruebas de hipótesis y valor $p$

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U07](u07-muestreo-tcl.ipynb) (error estándar, $t$ y $\chi^2$) y [U08](u08-estimacion-intervalos.ipynb)
(intervalos de confianza).
**Al terminar podrás:** plantear una hipótesis nula y una alterna, calcular un estadístico de prueba y su valor $p$, interpretar ese valor sin caer en las
lecturas equivocadas más comunes, distinguir los errores tipo I y II y calcular la potencia de una prueba, y hacer pruebas para una media, una proporción,
una varianza y la comparación de dos poblaciones, con datos independientes o pareados.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · Esencial

El fabricante dice que el período de tu péndulo debería ser $2.000$ s, y tus cinco mediciones dan $\bar x=2.009$ s. ¿La diferencia es real o es ruido? La
U08 respondería con un intervalo. Una **prueba de hipótesis** hace la pregunta al revés: **si el valor de referencia fuera cierto, ¿qué tan raro sería ver
datos como los tuyos?** Si sería muy raro, dudas de la referencia; si no, los datos no alcanzan para contradecirla.

Es un razonamiento por contradicción con ruido: se supone algo, se calcula qué deberías ver, y se compara con lo que viste.

## 1. Las dos hipótesis y el estadístico · Esencial

- La **hipótesis nula** $H_0$ es la afirmación de referencia, la que se pone a prueba: "no hay efecto", "el valor es el nominal". Siempre lleva un igual:
  $H_0:\ \mu=2.000$ s.
- La **hipótesis alterna** $H_1$ es lo que se concluiría si los datos contradicen a $H_0$. Puede ser **bilateral**, $H_1:\ \mu\ne2.000$, o **unilateral**,
  $H_1:\ \mu>2.000$ o $\mu<2.000$, según qué te interese detectar. Se escoge **antes** de ver los datos.
- El **estadístico de prueba** mide qué tan lejos están los datos de $H_0$, en unidades de error estándar. Para una media,
  $$t=\frac{\bar x-\mu_0}{s/\sqrt n},$$
  que, **si $H_0$ es cierta** y los datos son normales, sigue una $t_{n-1}$ (U07). Con $\sigma$ conocida se usa $z=\frac{\bar x-\mu_0}{\sigma/\sqrt n}$ y la
  $N(0,1)$.

## 2. El valor $p$ · Esencial

El **valor $p$** es la probabilidad, calculada suponiendo que $H_0$ es cierta, de obtener un estadístico **al menos tan extremo** como el observado, en la
dirección de $H_1$. Un valor $p$ pequeño dice: "si $H_0$ fuera cierta, esto sería raro".

**Ejemplo.** Los cinco períodos de la U08, $2.012$, $1.998$, $2.005$, $2.021$ y $2.009$ s, con $\bar x=2.0090$ s y $\frac{s}{\sqrt5}=0.0038$ s. Contra
$H_0:\ \mu=2.000$ s, bilateral:

$$t=\frac{2.0090-2.000}{0.0038}=2.36,\qquad p=P(|t_4|\ge2.36)=0.077 .$$

Si el período real fuera $2.000$ s, en un $7.7\,\%$ de los experimentos de cinco mediciones verías una diferencia tan grande o más. No es tan raro. En
Python: `stats.ttest_1samp(x, 2.0)`.

**Decidir.** Se fija antes un **nivel de significancia** $\alpha$, casi siempre $0.05$, y se **rechaza $H_0$ si $p\le\alpha$**. Aquí $p=0.077>0.05$: no se
rechaza. Ojo con la frase: **no rechazar no es aceptar**. Con cinco datos, la prueba no tiene fuerza para distinguir $2.000$ de $2.009$; no demuestra que
sean iguales.

**La relación con los intervalos.** El intervalo del $95\,\%$ de la U08 era $2.009\pm0.011$, es decir $[1.998,\ 2.020]$ s, y contiene a $2.000$. No es
coincidencia: **una prueba bilateral al nivel $\alpha$ rechaza $H_0:\ \mu=\mu_0$ exactamente cuando $\mu_0$ queda fuera del intervalo de confianza de
$1-\alpha$.** El intervalo dice además qué valores son compatibles con los datos, lo que lo hace más informativo que un sí o un no.

**Lo que el valor $p$ no es.**

- No es la probabilidad de que $H_0$ sea cierta. Esa pregunta necesita Bayes y una probabilidad previa (U04).
- No mide el tamaño del efecto. Con millones de datos, una diferencia diminuta y sin importancia da $p$ minúsculo.
- $p=0.051$ y $p=0.049$ son prácticamente la misma evidencia; el $0.05$ es una convención, no una frontera natural.

## 3. Errores tipo I y II · Esencial

Una decisión con datos ruidosos puede fallar de dos maneras:

| | $H_0$ es cierta | $H_0$ es falsa |
|---|---|---|
| **rechazas $H_0$** | **error tipo I** (falsa alarma), probabilidad $\alpha$ | acierto, probabilidad $1-\beta$ (**potencia**) |
| **no rechazas** | acierto, probabilidad $1-\alpha$ | **error tipo II** (efecto que se escapa), probabilidad $\beta$ |

El nivel $\alpha$ **es** la probabilidad de error tipo I: la fijas tú. La de tipo II, $\beta$, depende de qué tan grande sea el efecto real, de $\sigma$ y de
$n$. Con $n$ fijo, bajar $\alpha$ sube $\beta$: un detector menos sensible da menos falsas alarmas, pero se le escapan más señales, como el detector de la
[U04](u04-probabilidad-bayes.ipynb). La única forma de bajar los dos a la vez es medir más.

**Potencia.** Para la prueba $z$ bilateral de $H_0:\ \mu=\mu_0$, si la media real es $\mu_1=\mu_0+\delta$, el estadístico se corre a
$\frac{\delta}{\sigma/\sqrt n}$, y

$$\text{potencia}=1-\beta=\Phi\!\left(\frac{\delta\sqrt n}{\sigma}-z_{1-\alpha/2}\right)+\Phi\!\left(-\frac{\delta\sqrt n}{\sigma}-z_{1-\alpha/2}\right).$$

El segundo término casi siempre es despreciable. Para tener potencia $1-\beta$ con un efecto $\delta$ hace falta, aproximadamente,
$n=\left(\frac{(z_{1-\alpha/2}+z_{1-\beta})\,\sigma}{\delta}\right)^2$. Planear $n$ así antes de medir evita los experimentos que "no encontraron nada" porque
nunca podían encontrarlo.

## Simulación: $\alpha$, $\beta$ y la potencia

La curva azul es la distribución del estadístico $z$ si $H_0$ es cierta; la naranja, si la media real se corrió $\delta$ (en unidades de $\sigma$). Las
zonas grises fuera de $\pm z_{1-\alpha/2}$ son la región de rechazo. El área azul en ellas es $\alpha$; el área naranja **dentro** de ellas es $\beta$. Mueve
$n$: la curva naranja se aleja y la potencia sube, sin que cambie $\alpha$.

```{code-cell}
:tags: [hide-input]
def errores(delta=0.5, n=16, alfa=0.05):
    zc = stats.norm.ppf(1 - alfa / 2)
    c = delta * np.sqrt(n)
    beta = stats.norm.cdf(zc - c) - stats.norm.cdf(-zc - c)
    z = np.linspace(-4.5, max(4.5, c + 4), 800)
    f0, f1 = stats.norm.pdf(z), stats.norm.pdf(z - c)
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.axvspan(z[0], -zc, color="0.85"); ax.axvspan(zc, z[-1], color="0.85")
    ax.plot(z, f0, color="C0", lw=2, label="si H₀ es cierta")
    ax.plot(z, f1, color="C1", lw=2, label=f"si la media real es μ₀ + {delta:.2f}σ")
    fuera = np.abs(z) >= zc
    ax.fill_between(z, f0, where=fuera, color="C0", alpha=0.5, label=f"α = {alfa:.3f} (tipo I)")
    dentro = np.abs(z) < zc
    ax.fill_between(z, f1, where=dentro, color="C1", alpha=0.35, label=f"β = {beta:.3f} (tipo II)")
    ax.set_xlim(z[0], z[-1]); ax.set_ylim(0, 0.48)
    ax.set_xlabel(f"estadístico z  (región de rechazo: |z| ≥ {zc:.2f}, en gris)"); ax.set_ylabel("densidad")
    ax.set_title(f"n = {n}: potencia 1 − β = {1 - beta:.3f}", fontsize=10)
    ax.legend(fontsize=8, loc="upper left"); ax.grid(alpha=0.3); plt.tight_layout(); plt.show()

errores()
```

```{code-cell}
:tags: [interactivo]
interact(errores,
         delta=FloatSlider(min=0, max=1.5, step=0.05, value=0.5, description="δ / σ"),
         n=IntSlider(min=1, max=100, step=1, value=16, description="n"),
         alfa=Dropdown(options=[0.10, 0.05, 0.01, 0.001], value=0.05, description="α"));
```

Con $\delta=0$ las dos curvas coinciden y la "potencia" es $\alpha$: si no hay efecto, solo se rechaza por falsa alarma.

## 4. Pruebas para una proporción y una varianza · Esencial

**Proporción.** Para $H_0:\ p=p_0$, con $n$ grande:

$$z=\frac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}}\ \approx\ N(0,1).$$

El error estándar se calcula con $p_0$, no con $\hat p$, porque se supone $H_0$ cierta. **Ejemplo.** Un estudio viejo decía que el $30\,\%$ de los
estudiantes trabaja; en la encuesta de la U08, $132$ de $400$ ($\hat p=0.33$). $z=\frac{0.03}{\sqrt{0.21/400}}=1.31$ y $p=0.19$: no hay evidencia de cambio.

**Varianza.** Para $H_0:\ \sigma^2=\sigma_0^2$, con datos normales:

$$\chi^2=\frac{(n-1)s^2}{\sigma_0^2}\ \sim\ \chi^2_{n-1}.$$

**Ejemplo.** Un proveedor asegura que sus resistencias tienen $\sigma\le2\ \Omega$. Mides $15$ y obtienes $s=2.8\ \Omega$. Contra $H_1:\ \sigma>2$,
$\chi^2=\frac{14\cdot2.8^2}{2^2}=27.4$, y $p=P(\chi^2_{14}\ge27.4)=0.017$. Al $5\,\%$ se rechaza: el lote es más disperso de lo prometido. Como en la U08, esta
prueba depende mucho de que los datos sean normales.

## 5. Dos poblaciones · Esencial

**Dos medias, muestras independientes.** Para $H_0:\ \mu_1=\mu_2$, el estadístico compara la diferencia con su error estándar, que suma las varianzas
(U05):

$$t=\frac{\bar x_1-\bar x_2}{\sqrt{\dfrac{s_1^2}{n_1}+\dfrac{s_2^2}{n_2}}}.$$

Con la **corrección de Welch**, se compara con una $t$ cuyos grados de libertad calcula el programa:
`stats.ttest_ind(a, b, equal_var=False)`. (La versión clásica supone $\sigma_1=\sigma_2$ y junta las dos varianzas; Welch funciona bien en los dos casos,
y por eso es la que conviene usar.)

**Ejemplo.** Dos óhmetros miden la misma resistencia: el $A$, $8$ veces, con $\bar x_A=100.42\ \Omega$ y $s_A=0.30\ \Omega$; el $B$, $10$ veces, con
$\bar x_B=100.11\ \Omega$ y $s_B=0.25\ \Omega$. El error estándar de la diferencia es $\sqrt{\frac{0.09}{8}+\frac{0.0625}{10}}=0.132\ \Omega$, $t=2.34$ con
unos $13.7$ grados de libertad, y $p=0.035$. Los óhmetros no coinciden: uno de los dos (o los dos) está descalibrado en unas décimas de ohmio.

**Datos pareados.** Si cada dato de un grupo tiene su pareja en el otro (la misma resistencia medida con los dos aparatos, el mismo estudiante antes y
después), no se comparan dos grupos: se calculan las **diferencias** $d_i$ y se hace una prueba de una media para $H_0:\ \mu_d=0$. Parear quita la
variación entre individuos, que suele ser la mayor, y da pruebas mucho más potentes (ejercicio 8).

**Dos proporciones.** Para $H_0:\ p_1=p_2$, con $\hat p$ la proporción de los dos grupos juntos,
$z=\frac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)\left(\frac1{n_1}+\frac1{n_2}\right)}}$.

> **En el laboratorio, práctica 9 (campo de una bobina plana).** De la pendiente de $B$ contra $NI$ obtuvieron $\mu_0=(1.51\pm0.07)\times10^{-6}$ T·m/A,
> frente a $4\pi\times10^{-7}=1.257\times10^{-6}$ T·m/A. Como prueba de hipótesis: $z=\frac{1.51-1.257}{0.07}=3.6$, y $p=0.0003$. Si la única diferencia
> fuera el ruido aleatorio, un resultado así saldría en $3$ de cada $10\,000$ experimentos. Por eso concluyeron que hay un **error sistemático**, y lo
> buscaron: un sensor corrido unos $2.8$ cm del centro explica el $20\,\%$. Así se usa una prueba en el laboratorio: un $p$ pequeño no dice qué falló,
> dice que vale la pena buscarlo. La U10 recalcula ese $\mu_0$ desde la pendiente.

## Ejercicios

**1 ★.** Escribe $H_0$ y $H_1$, y di si la prueba es uni o bilateral: (a) un fabricante dice que sus pilas duran $20$ h y sospechas que duran menos;
(b) quieres saber si una moneda está cargada; (c) un nuevo método de enseñanza promete subir la nota promedio, que era $3.4$.

<details>
<summary>Solución completa</summary>

(a) $H_0:\ \mu=20$, $H_1:\ \mu<20$, unilateral. (b) $H_0:\ p=0.5$, $H_1:\ p\ne0.5$, bilateral. (c) $H_0:\ \mu=3.4$, $H_1:\ \mu>3.4$, unilateral. En los tres, $H_0$ es
la afirmación "sin cambio" y lleva el igual.

</details>

**2 ★.** Una máquina llena bolsas de $500$ g con $\sigma=5$ g conocida. Pesas $25$ bolsas y obtienes $\bar x=497.8$ g. Al $5\,\%$, ¿la máquina está
desajustada?

<details>
<summary>Pista 1</summary>

$z=\frac{\bar x-\mu_0}{\sigma/\sqrt n}$, y "desajustada" puede ser por arriba o por abajo.

</details>

<details>
<summary>Solución completa</summary>

$z=\frac{-2.2}{1}=-2.2$, $p=2\Phi(-2.2)=0.028<0.05$: se rechaza $H_0$. Hay evidencia de que llena de menos, unos $2$ g.

</details>

**3 ★ · opcional** *(repite el ejercicio 2).* Con $\sigma=8$ conocida, $36$ datos dan $\bar x=1003.1$ contra $H_0:\ \mu=1000$. Da $z$ y el valor $p$ bilateral y el
unilateral ($H_1:\ \mu>1000$).

<details>
<summary>Solución completa</summary>

$z=\frac{3.1}{8/6}=2.33$. Bilateral: $p=0.020$; unilateral: $p=0.010$, la mitad.

</details>

**4 ★★.** Cinco mediciones de una longitud dan $\bar x=24.32$ cm y $s=0.15$ cm (el ejercicio 2 de la U08). El plano dice $24.50$ cm. (a) Haz la prueba
bilateral al $5\,\%$. (b) Compara con el intervalo del $95\,\%$ que calculaste en la U08.

<details>
<summary>Pista 1</summary>

$t=\frac{\bar x-\mu_0}{s/\sqrt n}$ con $4$ grados de libertad; el valor $p$ es `2 * stats.t(4).sf(abs(t))`.

</details>

<details>
<summary>Solución completa</summary>

(a) $t=\frac{-0.18}{0.067}=-2.68$, $p=0.055$: por poco, no se rechaza. (b) El intervalo era $[24.13,\ 24.51]$, que contiene a $24.50$ justo en el borde. Es la
misma conclusión, como debe ser.

</details>

**5 ★★.** Lanzas una moneda $100$ veces y salen $60$ caras. (a) Haz la prueba $z$ de $H_0:\ p=0.5$, bilateral. (b) Calcula el valor $p$ exacto con la
binomial, `2 * stats.binom(100, 0.5).sf(59)`. (c) ¿Por qué difieren, y cuál prefieres?

<details>
<summary>Solución completa</summary>

(a) $z=\frac{0.10}{0.05}=2.0$, $p=0.046$. (b) $0.057$. (c) La normal sin corrección por continuidad (U06B) subestima la cola; con la corrección,
$z=\frac{59.5-50}{5}=1.9$ y $p=0.057$. El exacto es el preferible: con $p=0.057$ ya no se rechaza al $5\,\%$, lo que muestra lo arbitrario de esa frontera.

</details>

**6 ★★.** El proveedor del ejemplo de la sección 4 cambió de proceso. En $20$ resistencias nuevas, $s=2.3\ \Omega$. ¿Hay evidencia, al $5\,\%$, de que
$\sigma>2\ \Omega$?

<details>
<summary>Pista 1</summary>

$\chi^2=\frac{(n-1)s^2}{\sigma_0^2}$ con $19$ grados de libertad, y $p$ es la cola de arriba: `stats.chi2(19).sf(...)`.

</details>

<details>
<summary>Solución completa</summary>

$\chi^2=\frac{19\cdot2.3^2}{4}=25.1$, $p=0.16$. No se rechaza: con estos datos, $s=2.3$ es compatible con $\sigma=2$.

</details>

**7 ★★.** Con los dos óhmetros de la sección 5, (a) repite la cuenta con `stats.ttest_ind_from_stats(100.42, 0.30, 8, 100.11, 0.25, 10, equal_var=False)`.
(b) Da también el intervalo del $95\,\%$ para $\mu_A-\mu_B$ con $t_{0.975}\approx2.15$. (c) ¿Qué es más útil para quien va a usar los aparatos, el valor $p$
o el intervalo?

<details>
<summary>Solución completa</summary>

(a) $t=2.34$, $p=0.035$. (b) $0.31\pm2.15\cdot0.132=0.31\pm0.28\ \Omega$, o $[0.03,\ 0.59]\ \Omega$. (c) El intervalo: dice que la diferencia está entre unas
centésimas y medio ohmio, y con eso decides si importa para tu medición. El valor $p$ solo dice que no es cero.

</details>

**8 ★★.** **Pareados.** Seis resistencias se miden con los dos óhmetros, y las diferencias $A-B$, en ohmios, son $0.12$, $0.20$, $-0.04$, $0.15$, $0.09$ y
$0.18$. (a) Haz la prueba pareada de $H_0:\ \mu_d=0$. (b) ¿Por qué estaría mal tratar las dos columnas como muestras independientes?

<details>
<summary>Pista 1</summary>

Calcula $\bar d$ y $s_d$ y haz una prueba $t$ de una media con $5$ grados de libertad.

</details>

<details>
<summary>Solución completa</summary>

(a) $\bar d=0.117\ \Omega$, $s_d=0.086\ \Omega$, $t=\frac{0.117}{0.086/\sqrt6}=3.31$, $p=0.021$: el óhmetro $A$ lee más alto. (b) Las seis resistencias son
distintas entre sí (pueden ir de $10\ \Omega$ a $10$ kΩ); comparadas como dos grupos, esa enorme variación taparía la diferencia de una décima entre
aparatos. Además, las dos lecturas de una misma resistencia no son independientes.

</details>

**9 ★★.** **Potencia.** Con $\sigma=2$ conocida y $n=16$, pruebas $H_0:\ \mu=10$ bilateral al $5\,\%$. (a) Si la media real es $11$, ¿cuál es la potencia?
(b) ¿Qué $n$ daría potencia de $0.80$ para ese mismo efecto? Comprueba (a) con la simulación.

<details>
<summary>Pista 1</summary>

El efecto en unidades del error estándar es $\frac{\delta\sqrt n}{\sigma}=\frac{1\cdot4}{2}=2$. La potencia es casi $\Phi(2-1.96)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\Phi(0.04)+\Phi(-3.96)=0.516$: la mitad de las veces el efecto se escaparía. (b) $n=\left(\frac{(1.96+0.842)\cdot2}{1}\right)^2=31.4$, así que $32$. En la
simulación, $\delta=0.5$ y $n=16$ dan esa misma potencia.

</details>

**10 ★★.** **El $\mu_0$ de la práctica 9.** (a) Repite la cuenta del recuadro: $z$ y valor $p$. (b) ¿Qué incertidumbre habría hecho falta para que la diferencia
fuera de solo $2\sigma$? (c) ¿Por qué no sería correcto "arreglar" el resultado inflando la incertidumbre hasta ese valor?

<details>
<summary>Solución completa</summary>

(a) $z=\frac{1.51-1.257}{0.07}=3.6$, $p=0.0003$. (b) $\frac{0.253}{2}=0.13\times10^{-6}$ T·m/A, casi el doble. (c) La incertidumbre describe la dispersión
aleatoria, que ya se midió con el ajuste. Una diferencia de $3.6\sigma$ pide buscar la causa sistemática y corregirla o declararla aparte, no esconderla.

</details>

**11 ★★★.** **Muchas pruebas a la vez.** Pruebas $20$ hipótesis nulas que en realidad son todas ciertas, cada una al $5\,\%$, con datos independientes.
(a) ¿Probabilidad de rechazar al menos una? (b) ¿Qué $\alpha$ por prueba mantendría esa probabilidad cerca del $5\,\%$ (corrección de Bonferroni)?
(c) Simúlalo: genera $20$ grupos de $10$ datos normales con $\mu=0$, prueba cada uno contra $\mu_0=0$ y cuenta cuántos $p\le0.05$ salen; repite $1000$ veces.

<details>
<summary>Pista 1</summary>

(a) "Al menos una" es $1-P(\text{ninguna})$, como en la U04.

</details>

<details>
<summary>Solución completa</summary>

(a) $1-0.95^{20}=0.64$. (b) $\frac{0.05}{20}=0.0025$. (c) En cerca del $64\,\%$ de las repeticiones sale al menos un "descubrimiento", en promedio uno por
repetición. Por eso un resultado significativo entre muchas pruebas, sin corrección, es poca evidencia.

</details>

## Errores comunes

- **Leer $p$ como la probabilidad de que $H_0$ sea cierta.** Es la probabilidad de datos así **suponiendo** $H_0$.
- **"No rechazo, luego $H_0$ es cierta."** Puede ser falta de potencia.
- **Confundir significativo con importante.** Con $n$ enorme, efectos diminutos dan $p$ pequeño; mira el intervalo.
- **Escoger la hipótesis unilateral después de ver los datos**, para que $p$ salga a la mitad.
- **Usar $\hat p$ en vez de $p_0$** en el error estándar de la prueba de una proporción.
- **Tratar datos pareados como independientes**, o al revés.
- **Hacer muchas pruebas y reportar solo la significativa.**

## Quiz

```{quiz} U09 · Pruebas de hipótesis
? Con $\sigma=10$ conocida, $n=25$ y $\bar x=104$, ¿cuánto vale el estadístico $z$ para $H_0:\ \mu=100$?
= 2
> $\frac{104-100}{10/5}$.

? Si $\alpha=0.01$, ¿cuál es la probabilidad de cometer un error tipo I cuando $H_0$ es cierta?
= 0.01
> El nivel de significancia es, por definición, esa probabilidad.

? Un intervalo del $95\,\%$ para $\mu$ es $[3.1,\ 3.9]$. ¿Se rechaza $H_0:\ \mu=4$ en la prueba bilateral al $5\,\%$?
- [x] sí, porque $4$ queda fuera del intervalo
- [ ] no, porque $4$ está cerca del intervalo :: Que esté cerca no importa: la dualidad es exacta.
- [ ] no se puede saber sin el valor $p$ :: El intervalo basta para la decisión al mismo nivel.
> Prueba bilateral al nivel $\alpha$ e intervalo de $1-\alpha$ dan la misma decisión.

? Una prueba da $p=0.30$. ¿Qué conclusión es correcta?
- [x] los datos no son evidencia contra $H_0$
- [ ] hay un $30\,\%$ de probabilidad de que $H_0$ sea cierta :: Esa no es la definición del valor $p$.
- [ ] $H_0$ queda demostrada :: No rechazar no es demostrar; puede faltar potencia.
> Datos así saldrían seguido si $H_0$ fuera cierta.

? Quieres comparar el tiempo de reacción de $12$ personas con la mano derecha y con la izquierda. ¿Qué prueba corresponde?
- [x] una prueba $t$ pareada con las $12$ diferencias
- [ ] una prueba de Welch con dos grupos de $12$ :: Cada persona aparece en los dos grupos: los datos están pareados.
- [ ] una prueba de una proporción :: La variable es un tiempo, no un sí o un no.
> Parear quita la variación entre personas.

? Una prueba tiene potencia $0.70$ para cierto efecto. ¿Cuánto vale $\beta$ para ese efecto?
= 0.30
> $\beta=1-\text{potencia}$.
```

## Tarjetas de repaso

<details>
<summary>El esquema</summary>

$H_0$ (con igual) contra $H_1$ (uni o bilateral, escogida antes). Estadístico $=\frac{\text{estimación}-\text{valor de }H_0}{\text{error estándar}}$. Rechazar si $p\le\alpha$.
No rechazar no es aceptar.

</details>

<details>
<summary>El valor p</summary>

Probabilidad, suponiendo $H_0$, de un resultado al menos tan extremo como el observado. No es $P(H_0)$ ni mide el tamaño del efecto. Bilateral al nivel $\alpha$
equivale a "$\mu_0$ fuera del intervalo de $1-\alpha$".

</details>

<details>
<summary>Errores y potencia</summary>

Tipo I: rechazar $H_0$ cierta, probabilidad $\alpha$. Tipo II: no rechazar $H_0$ falsa, probabilidad $\beta$. Potencia $1-\beta$; sube con $n$ y con el efecto.
$n\approx\left(\frac{(z_{1-\alpha/2}+z_{1-\beta})\sigma}{\delta}\right)^2$.

</details>

<details>
<summary>Una muestra</summary>

Media: $t=\frac{\bar x-\mu_0}{s/\sqrt n}$, $t_{n-1}$ (o $z$ con $\sigma$). Proporción: $z=\frac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}}$. Varianza: $\chi^2=\frac{(n-1)s^2}{\sigma_0^2}$,
$\chi^2_{n-1}$.

</details>

<details>
<summary>Dos muestras</summary>

Independientes: $t=\frac{\bar x_1-\bar x_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}$ (Welch). Pareadas: prueba de una media con las diferencias. Proporciones: $z$ con la proporción
conjunta.

</details>

## Para leer más

- **DeGroot**, *Probability and Statistics*: el capítulo de pruebas de hipótesis, con los errores tipo I y II, la potencia, la prueba $t$ de una y dos
  muestras y la comparación de varianzas. Su manual de soluciones tiene los ejercicios resueltos.
- La documentación de SciPy, `scipy.stats.ttest_1samp`, `scipy.stats.ttest_ind`, `scipy.stats.ttest_rel` (pareada) y `scipy.stats.binomtest` (proporción
  exacta).
