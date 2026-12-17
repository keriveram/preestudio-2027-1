# Antes de empezar · Probabilidad y Estadística

**Tiempo estimado:** 2-3 h según el [mini-diagnóstico](diagnostico.ipynb). **Para qué sirve esta página:** llegar a la [U01](u01-conceptos-variables.ipynb) con lo
que el curso da por sabido de colegio, Diferencial y los laboratorios (conteo, porcentajes, sumatorias, exponenciales, un poco de integrales y el
promedio con su desviación), y con el vocabulario y la notación de las primeras clases.

## 1. Qué vas a ver y por qué · 🟢 NÚCLEO

Mide diez veces el período de un péndulo y vas a obtener diez números distintos. No es que midas mal: el cronómetro, tu reacción y el aire
cambian un poco cada vez. La estadística es la matemática de esa variación. Sirve para tres cosas, que son las tres partes del curso:

1. **Describir** lo que mediste (U01-U03): tablas, histogramas, la media, la desviación estándar, la correlación entre dos variables.
2. **Modelar** el azar (U04-U06B): la probabilidad, las variables aleatorias y unas pocas distribuciones que aparecen en todas partes, como la
   binomial, la de Poisson (los conteos de un detector de radiación) y la normal (los errores de medición).
3. **Concluir** a pesar del ruido (U07-U10): cuánto confiar en un promedio, si dos resultados de verdad son distintos, qué recta pasa mejor por
   unos puntos y con qué incertidumbre.

Un físico la usa en cada laboratorio (el "$\bar x\pm\sigma$" de tus informes), en física estadística (la temperatura es un promedio), en
mecánica cuántica (los resultados de una medición son aleatorios) y en cualquier análisis de datos.

## 2. Lo que necesitas saber · 🟢 NÚCLEO

<a id="nivel-conteo"></a>

### 2.1 Conjuntos y conteo

Un **evento** es un conjunto: "salió par" es $\{2,4,6\}$. Las operaciones son las de conjuntos: unión $A\cup B$ ("A o B"), intersección $A\cap B$ ("A y B")
y complemento $A^c$ ("no A"). Para contar una unión sin contar dos veces lo que está en las dos:

$$
|A\cup B|=|A|+|B|-|A\cap B|.
$$

Para contar maneras de hacer algo:

- **Principio multiplicativo:** si una tarea tiene $m$ opciones y otra $n$, juntas tienen $m\cdot n$.
- **Ordenar** $n$ objetos distintos: $n!=n(n-1)\cdots1$. **Escoger y ordenar** $k$ de $n$: $\frac{n!}{(n-k)!}$.
- **Escoger** $k$ de $n$ sin que importe el orden: $\binom nk=\frac{n!}{k!\,(n-k)!}$ ("$n$ en $k$", combinaciones).

**Ejemplo.** Cinco péndulos se miden uno tras otro: hay $5!=120$ órdenes posibles. Si solo se escogen dos para medir dos veces, sin importar
cuál va primero: $\binom52=10$ maneras.

**Ejercicio N1 ★.** ¿Cuántas manos de $5$ cartas se pueden sacar de una baraja de $52$?

<details>
<summary>Pista 1</summary>

En una mano no importa el orden en que llegan las cartas.

</details>

<details>
<summary>Solución completa</summary>

$\binom{52}5=\frac{52\cdot51\cdot50\cdot49\cdot48}{5!}=2\,598\,960$.

</details>

**Ejercicio N2 ★★.** Un comité de $4$ personas se escoge entre $6$ físicos y $5$ matemáticos. (a) ¿De cuántas maneras puede tener exactamente
$2$ de cada carrera? (b) ¿Y al menos un matemático?

<details>
<summary>Pista 1</summary>

(a) Escoge los físicos y los matemáticos por separado y multiplica.

</details>

<details>
<summary>Pista 2</summary>

(b) "Al menos uno" es todo menos "ninguno": cuenta todos los comités posibles y resta los que solo tienen físicos.

</details>

<details>
<summary>Solución completa</summary>

(a) $\binom62\binom52=15\cdot10=150$. (b) $\binom{11}4-\binom64=330-15=315$. El truco del complemento de (b) se usa todo el tiempo en la U04.

</details>

Más ejemplos y el triángulo de Pascal en el [mini-repaso de conjuntos y conteo](../modulo0/repasos/conjuntos-conteo.ipynb).

<a id="nivel-porcentajes"></a>

### 2.2 Fracciones, porcentajes y error porcentual

Una probabilidad es una fracción entre $0$ y $1$, y se escribe igual como fracción ($\frac14$), decimal ($0.25$) o porcentaje ($25\,\%$). Tres cosas que
confunden:

- **Un porcentaje de un porcentaje se multiplica.** El $40\,\%$ del $30\,\%$ es $0.4\cdot0.3=0.12$, el $12\,\%$ del total.
- **Los cambios sucesivos se multiplican.** Subir un $20\,\%$ y después bajar un $20\,\%$ da $1.2\cdot0.8=0.96$: queda un $4\,\%$ por debajo, no igual.
- **El error porcentual** de los laboratorios compara con un valor de referencia: $\frac{|x_{\text{medido}}-x_{\text{ref}}|}{|x_{\text{ref}}|}\times100\,\%$.

**Ejercicio N3 ★.** De un lote de $200$ resistencias, el $5\,\%$ está fuera de tolerancia, y de esas, la cuarta parte está abierta (no conduce).
(a) ¿Cuántas están abiertas? (b) ¿Qué porcentaje del lote es eso? (c) Una resistencia de $1000\ \Omega$ nominal mide $1047\ \Omega$; ¿cuál es su
error porcentual?

<details>
<summary>Solución completa</summary>

(a) $200\cdot0.05=10$ fuera de tolerancia, y $10/4=2.5$: en promedio, entre $2$ y $3$ abiertas. (b) $0.05\cdot0.25=1.25\,\%$. (c) $\frac{47}{1000}=4.7\,\%$.
Que (a) no dé un entero es normal: los porcentajes describen proporciones, y el número exacto en un lote concreto varía (eso lo estudia la U06A).

</details>

<a id="nivel-sumas"></a>

### 2.3 Sumatorias y la serie geométrica

$\sum_{i=1}^nx_i$ se lee "la suma de $x_i$ para $i$ de $1$ a $n$". Las reglas que se usan en todo el curso:

$$
\sum_{i=1}^n(ax_i+b)=a\sum_{i=1}^nx_i+nb,\qquad\sum_{i=1}^n(x_i-\bar x)=0\quad\text{con }\bar x=\frac1n\sum_{i=1}^nx_i .
$$

La segunda dice que las desviaciones respecto al promedio siempre se cancelan, y por eso la varianza usa sus **cuadrados**. La **serie geométrica**
aparece en la U05 y en la U06A:

$$
\sum_{k=0}^{n-1}r^k=\frac{1-r^n}{1-r},\qquad\sum_{k=0}^{\infty}r^k=\frac1{1-r}\quad(|r|<1).
$$

**Ejercicio N4 ★★.** (a) Demuestra que $\sum_{i=1}^n(x_i-\bar x)=0$. (b) Una moneda se lanza hasta que sale cara. La probabilidad de que la
primera cara salga en el lanzamiento $k$ es $\left(\frac12\right)^k$. Comprueba que esas probabilidades suman $1$.

<details>
<summary>Pista 1</summary>

(a) Separa la suma en $\sum x_i-\sum\bar x$; el segundo término es $n\bar x$ porque $\bar x$ no depende de $i$.

</details>

<details>
<summary>Pista 2</summary>

(b) La suma empieza en $k=1$: saca un factor $\frac12$ para que empiece en $0$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\sum x_i-n\bar x=n\bar x-n\bar x=0$. (b) $\sum_{k=1}^\infty\left(\frac12\right)^k=\frac12\sum_{k=0}^\infty\left(\frac12\right)^k=\frac12\cdot2=1$. Es la distribución geométrica de la
U06A: tarde o temprano sale cara, con probabilidad $1$.

</details>

<a id="nivel-explog"></a>

### 2.4 Exponencial y logaritmo

Las reglas: $e^{a+b}=e^ae^b$, $\ln(ab)=\ln a+\ln b$, $\ln e^x=x$, $e^{\ln x}=x$. La exponencial decreciente $e^{-\lambda t}$ describe el decaimiento radiactivo y la
descarga de un condensador: el **tiempo de vida media** es $t_{1/2}=\frac{\ln2}{\lambda}$, el que hace $e^{-\lambda t}=\frac12$. En la U06A, la probabilidad de que un
detector cuente $k$ desintegraciones es $\frac{e^{-\mu}\mu^k}{k!}$ (Poisson), y en la U06B la de que una partícula viva más de $t$ es $e^{-\lambda t}$. Las gráficas y
las propiedades están en el [mini-repaso de funciones elementales](../modulo0/repasos/funciones-elementales.ipynb).

**Ejercicio N5 ★★.** La probabilidad de que un detector no registre ninguna partícula en $t$ segundos es $e^{-\lambda t}$. Si en $10$ s esa probabilidad es
$0.2$, halla $\lambda$ y la probabilidad de no registrar nada en $5$ s.

<details>
<summary>Pista 1</summary>

Toma logaritmo natural a los dos lados de $e^{-10\lambda}=0.2$.

</details>

<details>
<summary>Solución completa</summary>

$-10\lambda=\ln0.2$, así que $\lambda=\frac{\ln5}{10}\approx0.161\ \text{s}^{-1}$. En $5$ s: $e^{-0.805}\approx0.447$, que es $\sqrt{0.2}$, porque la mitad del tiempo es la raíz de
la probabilidad.

</details>

<a id="nivel-integrales"></a>

### 2.5 Integrales de densidades

Para una variable continua (un tiempo, una longitud), la probabilidad no se da punto a punto sino con una **densidad** $f(x)\ge0$: la probabilidad de
caer entre $a$ y $b$ es el **área** bajo $f$,

$$
P(a\le X\le b)=\int_a^bf(x)\,dx,\qquad\int_{-\infty}^{\infty}f(x)\,dx=1 .
$$

Las integrales que vas a necesitar al principio son pocas: polinomios en un intervalo, $\int_0^\infty\lambda e^{-\lambda x}dx=1$ y, para la esperanza,
$\int_0^\infty x\,\lambda e^{-\lambda x}dx=\frac1\lambda$ (por partes, la [U2A de Integral](../integral/u2a-sustitucion-partes.ipynb)). La normal usa
$\int_{-\infty}^\infty e^{-x^2}dx=\sqrt\pi$, que se calcula en la [U04 de Vectorial](../vectorial/u04-integrales-dobles.ipynb); aquí basta saber que existe. El
repaso de la integral como "suma de pedacitos" está en el [kit mínimo de integrales](../modulo0/repasos/kit-integrales.ipynb).

**Ejercicio N6 ★★.** La función $f(x)=cx^2$ en $[0,3]$ (y cero fuera) es una densidad. (a) Halla $c$. (b) Calcula $P(X\le1)$. (c) Calcula
$\int_0^3x\,f(x)\,dx$, que es el valor esperado de $X$.

<details>
<summary>Pista 1</summary>

(a) Impón que el área total sea $1$: $c\int_0^3x^2dx=1$.

</details>

<details>
<summary>Solución completa</summary>

(a) $c\cdot\frac{27}3=1$, $c=\frac19$. (b) $\frac19\cdot\frac13=\frac1{27}\approx0.037$. (c) $\frac19\int_0^3x^3dx=\frac19\cdot\frac{81}4=\frac94=2.25$. La densidad crece hacia
$x=3$, así que el promedio queda a la derecha del centro del intervalo ($1.5$).

</details>

<a id="nivel-graficas"></a>

### 2.6 Leer histogramas y gráficas

Un **histograma** divide el eje de los datos en clases y levanta sobre cada una una barra. El eje vertical puede ser de tres tipos, y hay que
leer cuál es antes de sacar conclusiones:

- **Frecuencia absoluta:** cuántos datos cayeron en la clase.
- **Frecuencia relativa:** la fracción de los datos (suma $1$).
- **Densidad:** la frecuencia relativa dividida entre el ancho de la clase. Con esta escala, el **área** total de las barras vale $1$ y el histograma se
  puede comparar con una densidad de probabilidad (U05). Es la única escala correcta cuando las clases tienen anchos distintos.

**Ejercicio N7 ★★.** Se midieron $100$ tiempos de caída. Las clases son $[0.40,0.45)$, $[0.45,0.50)$ y $[0.50,0.60)$ segundos, con $20$, $50$ y $30$
datos. (a) Calcula la altura de cada barra en escala de densidad. (b) ¿Por qué la última barra se ve más baja que la primera aunque tenga más datos?

<details>
<summary>Pista 1</summary>

Densidad $=\frac{\text{frecuencia relativa}}{\text{ancho}}$. Los anchos son $0.05$, $0.05$ y $0.10$ s.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{0.20}{0.05}=4$, $\frac{0.50}{0.05}=10$ y $\frac{0.30}{0.10}=3$ (en $\text{s}^{-1}$). Comprobación: $4\cdot0.05+10\cdot0.05+3\cdot0.10=1$ ✓. (b) Sus datos se reparten en el
doble de ancho: por cada centésima de segundo hay menos datos. Con frecuencia absoluta, la última barra ($30$) se vería más alta que la primera
($20$) y daría una impresión falsa.

</details>

<a id="nivel-promedio"></a>

### 2.7 Promedio, desviación estándar e incertidumbre del laboratorio

Con $n$ mediciones $x_1,\dots,x_n$:

$$
\bar x=\frac1n\sum_{i=1}^nx_i,\qquad s=\sqrt{\frac{1}{n-1}\sum_{i=1}^n(x_i-\bar x)^2},\qquad u(\bar x)=\frac{s}{\sqrt n}.
$$

$s$ dice cuánto se dispersa **una** medición; $\frac{s}{\sqrt n}$, cuánto se movería el **promedio** si repitieras todo (es más pequeña: promediar ayuda). Se
reporta $\bar x\pm\frac{s}{\sqrt n}$. Por qué se divide entre $n-1$ y por qué aparece $\sqrt n$ son temas de la U02 y la U07; por ahora, úsalos.

**Ejemplo.** Cinco períodos: $2.01$, $1.99$, $2.02$, $1.98$, $2.00$ s. $\bar x=2.000$ s, $s=\sqrt{0.001/4}=0.0158$ s y $u=\frac{0.0158}{\sqrt5}=0.0071$ s. Se reporta
$T=(2.000\pm0.007)$ s.

> 🧪 **Esto lo mediste en el Lab 7 (puente de Wheatstone).** Hicieron cinco ensayos por resistencia y reportaron cada una como un valor con su
> incertidumbre, por ejemplo $R_A\approx(6530\pm100)\ \Omega$. Los cinco ensayos se dispersaron más de lo que decía la incertidumbre de cada uno.
> Por qué pasa eso, y qué incertidumbre reportar entonces (la "interna" o la "externa"), es justo lo que explica la U08.

**Ejercicio N8 ★.** Cuatro mediciones de una resistencia (datos inventados para el ejercicio) dan $1002$, $998$, $1005$ y $995\ \Omega$. Reporta el resultado
como $\bar x\pm\frac{s}{\sqrt n}$.

<details>
<summary>Pista 1</summary>

$\bar x=1000\ \Omega$; las desviaciones son $2$, $-2$, $5$ y $-5$.

</details>

<details>
<summary>Solución completa</summary>

$\sum(x_i-\bar x)^2=4+4+25+25=58$, $s=\sqrt{58/3}=4.40\ \Omega$, $u=\frac{4.40}{2}=2.2\ \Omega$. Resultado: $R=(1000.0\pm2.2)\ \Omega$.

</details>

## Visualización: muchas mediciones de un período

Una simulación (no son datos reales): mediciones de un período con valor verdadero $2.000$ s y una dispersión típica de $0.015$ s. La línea sólida es
$\bar x$ y las punteadas, $\bar x\pm s$. Sube $n$: el histograma se parece cada vez más a una campana, $s$ casi no cambia y $\frac s{\sqrt n}$ se encoge.

```{code-cell}
:tags: [hide-input]
def dibujar_mediciones(n=20, clases=10):
    rng = np.random.default_rng(7)
    x = rng.normal(2.000, 0.015, size=n)
    media, s = x.mean(), x.std(ddof=1)
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.hist(x, bins=clases, range=(1.94, 2.06), color="C0", alpha=0.7, edgecolor="white")
    ax.axvline(media, color="k", lw=2, label=f"x̄ = {media:.4f} s")
    for signo in (-1, 1):
        ax.axvline(media + signo * s, color="k", ls="--", lw=1.2)
    ax.plot([], [], "k--", label=f"x̄ ± s, s = {s:.4f} s")
    ax.set_xlim(1.94, 2.06); ax.set_xlabel("período medido (s)"); ax.set_ylabel("frecuencia (número de mediciones)")
    ax.set_title(f"n = {n}:  resultado  T = ({media:.4f} ± {s / np.sqrt(n):.4f}) s", fontsize=10)
    ax.legend(loc="upper right", fontsize=8)
    plt.show()

dibujar_mediciones()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_mediciones, n=IntSlider(min=3, max=1000, step=1, value=20, description="n"),
         clases=IntSlider(min=4, max=40, step=1, value=10, description="clases"));
```

## 3. Glosario de las primeras semanas · 🟢 NÚCLEO

| Término | Qué significa | Ejemplo |
|---|---|---|
| **población** | todo el conjunto de interés | todas las resistencias de un lote |
| **muestra** | la parte que de verdad se observa | las $20$ resistencias que mediste |
| **parámetro** | número que describe la población (casi nunca se conoce) | la resistencia media del lote, $\mu$ |
| **estadístico** | número calculado con la muestra | el promedio de tus $20$, $\bar x$ |
| **variable cualitativa** | describe una cualidad o categoría | color de la banda, carrera |
| **variable cuantitativa** | es un número con unidades | período en segundos |
| **discreta / continua** | toma valores contables / cualquier valor en un intervalo | número de cuentas / temperatura |
| **escala de medición** | nominal, ordinal, de intervalo o de razón | °C es de intervalo; K es de razón |
| **frecuencia absoluta / relativa** | cuántos datos / qué fracción en una clase | $12$ datos; $0.24$ |
| **histograma** | barras sobre clases de los datos | tiempos de caída |
| **media** | promedio aritmético | $\bar x$ |
| **mediana** | el dato del medio al ordenar | robusta a datos atípicos |
| **moda** | el valor más repetido | la clase más alta |
| **desviación estándar** | tamaño típico de las desviaciones a la media | $s=0.016$ s |
| **cuartiles, percentiles** | valores que dejan por debajo el $25\,\%$, $50\,\%$, $75\,\%$… | $Q_1$, $Q_3$ |
| **dato atípico** | dato muy lejos de los demás | un período de $3$ s entre unos de $2$ s |
| **experimento aleatorio** | resultado que no se puede predecir con certeza | lanzar un dado |
| **espacio muestral** | todos los resultados posibles | $\{1,\dots,6\}$ |
| **evento** | subconjunto del espacio muestral | "sale par" |
| **variable aleatoria** | número que depende del resultado del azar | cuentas de un detector en $1$ s |

## 4. Notación que vas a ver · 🟢 NÚCLEO

| Símbolo | Se lee | Significa |
|---|---|---|
| $n$, $N$ | "ene" | tamaño de la muestra, tamaño de la población |
| $x_i$ | "equis sub i" | el dato número $i$ |
| $\bar x$ | "equis barra" | promedio de la muestra |
| $\mu$ | "mu" | media de la población (o esperanza) |
| $s$, $s^2$ | "ese", "ese cuadrado" | desviación estándar y varianza de la **muestra** |
| $\sigma$, $\sigma^2$ | "sigma" | desviación estándar y varianza de la **población** |
| $\sum$ | "sumatoria" | suma |
| $n!$, $\binom nk$ | "ene factorial", "ene en ka" | ordenaciones, combinaciones |
| $A\cup B$, $A\cap B$, $A^c$ | "A unión B", "A intersección B", "A complemento" | o, y, no |
| $P(A)$ | "probabilidad de A" | número entre $0$ y $1$ |
| $P(A\mid B)$ | "probabilidad de A dado B" | probabilidad condicional (U04) |
| $X$, $x$ | "equis mayúscula", "minúscula" | la variable aleatoria, un valor que toma |
| $f(x)$, $F(x)$ | "efe" | densidad, distribución acumulada (U05) |
| $E[X]$, $\operatorname{Var}(X)$ | "esperanza de X", "varianza de X" | media y varianza de un modelo (U05) |
| $X\sim N(\mu,\sigma^2)$ | "X se distribuye normal" | $X$ sigue una normal (U06B) |

**Convenciones que confunden:**

- **$n$ o $n-1$.** La desviación de la muestra divide entre $n-1$. Las calculadoras traen las dos ($\sigma_n$ y $\sigma_{n-1}$, o $s$ y $\sigma$), y
  `np.std(x)` de NumPy divide entre $n$ por defecto: para $s$ se escribe `np.std(x, ddof=1)`.
- **$N(\mu,\sigma^2)$ o $N(\mu,\sigma)$.** Casi todos los libros ponen la **varianza** como segundo número; `scipy.stats.norm(loc, scale)` pide la
  **desviación**. Lee siempre cuál es.
- **Coma o punto decimal.** En Colombia se escribe $2{,}5$; este sitio, como Python, usa $2.5$.

## 5. Cómo se ven las dos primeras semanas · 🟢 NÚCLEO

**Temas** (orden habitual del curso): población y muestra, tipos de variables y escalas (U01); tablas de frecuencia, histogramas y diagramas de
caja; media, mediana, moda, varianza, desviación y cuartiles; asimetría y datos atípicos (U02). **Tipo de ejercicio:** clasificar variables,
construir una tabla de frecuencias y su histograma a partir de datos crudos, calcular las medidas a mano para pocos datos y con la computadora para
muchos, y comentar qué medida conviene reportar.

**Ejercicio típico de primera semana, resuelto.** *Ocho tiempos de reacción, en centésimas de segundo (datos inventados): $21$, $19$, $24$, $22$, $20$,
$45$, $23$, $22$. Calcula media, mediana, moda y desviación estándar. ¿Qué pasa si se quita el $45$?*

1. Ordenar: $19,20,21,22,22,23,24,45$.
2. Media: $\frac{196}8=24.5$. Mediana: el promedio de los dos del medio, $\frac{22+22}2=22$. Moda: $22$.
3. Desviaciones a la media: $-5.5,-4.5,-3.5,-2.5,-2.5,-1.5,-0.5,20.5$. Sus cuadrados suman $498$, así que $s=\sqrt{498/7}\approx8.4$.
4. Sin el $45$ (quizás se distrajo): media $\frac{151}7\approx21.6$, mediana $22$, $s\approx1.7$. El dato atípico movió la media tres centésimas y multiplicó la
   desviación por cinco, mientras la mediana no se movió. Por eso, con datos atípicos, la mediana describe mejor el "valor típico".

## 6. Quiz de salida: ¿ya puedo empezar la U01?

```{quiz} Salida · ¿listo para Probabilidad?
? ¿De cuántas maneras se escogen $2$ de $6$ estudiantes para presentar, si no importa el orden?
= 15
> $\binom62=\frac{6\cdot5}2=15$.

? Con densidad $f(x)=e^{-x}$ para $x\ge0$, ¿cuánto vale $P(X\le1)$? (tres decimales)
= 0.632 ~ 1%
> $\int_0^1e^{-x}dx=1-e^{-1}\approx0.632$.

? Para cualquier conjunto de datos, $\sum_{i=1}^n(x_i-\bar x)$ vale:
- [x] $0$
- [ ] $n\bar x$ :: Ese es $\sum x_i$.
- [ ] la varianza :: La varianza usa los cuadrados de las desviaciones.
- [ ] depende de los datos :: Las desviaciones positivas y negativas siempre se cancelan.
> $\sum x_i-n\bar x=0$.

? Para calcular la desviación estándar muestral $s$ de un arreglo `x` con NumPy se escribe:
- [x] `np.std(x, ddof=1)`
- [ ] `np.std(x)` :: Por defecto divide entre $n$, no entre $n-1$.
- [ ] `np.var(x)` :: Esa es una varianza (y además divide entre $n$).
> `ddof=1` hace que divida entre $n-1$.

? En un histograma con escala de densidad, el área total de las barras es:
= 1
> Densidad $=\frac{\text{frecuencia relativa}}{\text{ancho}}$, así que cada área es una frecuencia relativa y suman $1$.
```

Si respondiste bien 4 o 5, empieza la [U01](u01-conceptos-variables.ipynb). Si no, vuelve a la sección que falló.
