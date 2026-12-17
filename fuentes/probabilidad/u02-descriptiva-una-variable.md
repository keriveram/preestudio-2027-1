# U02 · Datos de una variable: tablas, gráficos y medidas de resumen

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U01](u01-conceptos-variables.ipynb) (tipos de variables y escalas) y la página
[Antes de empezar](nivelacion.ipynb) (sumatorias y promedio).
**Al terminar podrás:** organizar datos en una tabla de frecuencias, hacer e interpretar un histograma y un diagrama de caja, calcular a mano y con
Python la media, la mediana, la moda, los cuartiles, los percentiles, la varianza, la desviación estándar y el rango intercuartílico, decir cuál
medida conviene según la forma de los datos y detectar un dato atípico con la regla de $1.5$ RIC.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · 🟢 NÚCLEO

Mides $60$ veces el período de un péndulo y tienes $60$ números. Nadie puede mirar $60$ números y entender algo. Esta unidad da las herramientas para
convertir una lista larga en **un dibujo** (histograma, caja) y en **pocos números** (centro y dispersión) sin perder lo importante.

Toda la unidad responde tres preguntas sobre los datos:

1. **¿Dónde están?** El centro: media, mediana, moda.
2. **¿Qué tan regados están?** La dispersión: desviación estándar, rango intercuartílico.
3. **¿Qué forma tienen?** Simétricos o sesgados, con un pico o con dos, con datos sueltos lejos del resto.

La tercera pregunta decide cómo responder las dos primeras. Con datos simétricos y sin atípicos, la media y la desviación estándar funcionan bien.
Con datos sesgados o con un atípico, la mediana y el rango intercuartílico describen mejor el grueso de los datos. Por eso **siempre se grafica antes
de resumir**.

Todo lo de esta unidad describe la **muestra**. Decir algo de la población con estos números es el trabajo de la U07 en adelante.

## 1. Tablas de frecuencia · 🟢 NÚCLEO

Para una variable discreta, o cualitativa, se cuenta cuántas veces aparece cada valor.

- **Frecuencia absoluta** $f_i$: cuántos datos valen $x_i$. Las $f_i$ suman $n$.
- **Frecuencia relativa** $h_i=\frac{f_i}{n}$: la fracción. Las $h_i$ suman $1$.
- **Frecuencia acumulada** $F_i$: cuántos datos valen $x_i$ **o menos**. La relativa acumulada $H_i=\frac{F_i}{n}$ llega a $1$ en el último valor.

**Ejemplo (datos simulados).** Un contador Geiger cerca de una fuente débil registra el número de cuentas en $40$ intervalos de $10$ s:

| Cuentas $x_i$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| $f_i$ | $2$ | $5$ | $5$ | $8$ | $10$ | $7$ | $3$ |
| $h_i$ | $0.050$ | $0.125$ | $0.125$ | $0.200$ | $0.250$ | $0.175$ | $0.075$ |
| $F_i$ | $2$ | $7$ | $12$ | $20$ | $30$ | $37$ | $40$ |

Se lee, por ejemplo: en $20$ de los $40$ intervalos hubo $3$ cuentas o menos ($H=0.5$), y en $10$ intervalos hubo exactamente $4$, el valor más frecuente.

Para una variable **continua** casi ningún valor se repite, así que se agrupan los datos en **clases** (intervalos) del mismo ancho y se cuenta cuántos
caen en cada una. La convención usual es que cada clase incluye su borde izquierdo y no el derecho, $[a,b)$. ¿Cuántas clases? No hay una regla exacta.
Dos recetas comunes son $k\approx\sqrt n$ y la **regla de Sturges**, $k\approx1+\log_2n$; para $n=60$ dan $8$ y $7$. Lo que importa es el resultado: que
se vea la forma sin que cada barra tenga uno o dos datos.

## 2. Histogramas · 🟢 NÚCLEO

Un **histograma** es el dibujo de la tabla de clases: una barra por clase, pegadas entre sí porque la variable es continua (en un diagrama de barras de
una variable cualitativa, las barras van separadas). Hay dos versiones:

- **De frecuencia:** la altura es $f_i$, el número de datos en la clase.
- **De densidad:** la altura es $\frac{h_i}{\text{ancho}}$, de modo que el **área** de cada barra es la fracción de datos en la clase y el área total es $1$.
  Tiene unidades: si la variable está en segundos, la densidad está en $1/\text{s}$.

La versión de densidad es la que se compara con una curva de densidad (la normal de la U06B), y es la única correcta si las clases tienen anchos
distintos (ejercicio 11). Se ve en la simulación de la sección 6.

**Qué mirar en un histograma:** dónde está el pico, si hay uno o dos (**unimodal** o **bimodal**), si es simétrico o tiene una cola más larga a un lado,
y si hay barras sueltas lejos del resto. Un histograma bimodal casi siempre avisa que se mezclaron dos poblaciones: dos instrumentos, dos operadores,
dos días distintos.

## 3. Medidas de centro · 🟢 NÚCLEO

**Media** (promedio). Es el **punto de equilibrio** de los datos: si cada dato fuera una masa igual sobre una regla, la regla se equilibraría en $\bar x$.

$$\bar x=\frac1n\sum_{i=1}^n x_i .$$

Con una tabla de frecuencias, cada valor pesa según cuántas veces aparece: $\bar x=\frac1n\sum_i f_ix_i=\sum_i h_ix_i$. Esta forma, "valor por
fracción, sumado", es la misma de la esperanza de la [U05](u05-variables-aleatorias.ipynb), con probabilidades en lugar de fracciones.

**Mediana** $\tilde x$. Es el valor del medio cuando se ordenan los datos. Con $n$ impar, es el dato en la posición $\frac{n+1}2$; con $n$ par, el
promedio de los dos del medio. La mitad de los datos queda a cada lado.

**Moda.** El valor más frecuente (o la clase más alta del histograma). Es la única medida de centro que sirve para datos nominales.

**Ejemplo (datos inventados).** Diez tiempos de caída de una esfera desde la misma altura, en segundos, medidos con cronómetro de mano:

$$1.32,\ 1.28,\ 1.35,\ 1.30,\ 1.29,\ 1.33,\ 1.31,\ 1.62,\ 1.30,\ 1.34$$

Ordenados: $1.28,\ 1.29,\ 1.30,\ 1.30,\ 1.31,\ 1.32,\ 1.33,\ 1.34,\ 1.35,\ 1.62$. La suma es $13.44$, así que $\bar x=1.344$ s. Como $n=10$ es par, la
mediana es el promedio de los datos 5.º y 6.º: $\tilde x=\frac{1.31+1.32}2=1.315$ s. La moda es $1.30$ s (aparece dos veces).

El $1.62$ parece un error: alguien detuvo tarde el cronómetro. Sin él, la media baja a $1.313$ s y la mediana a $1.31$ s. **La media se movió $0.031$ s
por un solo dato; la mediana, $0.005$ s.** Se dice que la mediana es **robusta** (resistente a atípicos) y la media no.

**Ejemplo (el contador).** En la tabla de la sección 1, $\bar x=\frac{0\cdot2+1\cdot5+2\cdot5+3\cdot8+4\cdot10+5\cdot7+6\cdot3}{40}=\frac{132}{40}=3.3$
cuentas. La mediana está entre los datos 20.º y 21.º: por la columna $F_i$, el 20.º vale $3$ y el 21.º vale $4$, así que $\tilde x=3.5$. La moda es $4$.

## 4. Medidas de posición: cuartiles y percentiles · 🟢 NÚCLEO

El **percentil** $p$ es un valor que deja por debajo, aproximadamente, el $p\,\%$ de los datos. Los **cuartiles** son los percentiles $25$, $50$ y $75$:
$Q_1$, $Q_2=\tilde x$ y $Q_3$. Entre $Q_1$ y $Q_3$ está la mitad central de los datos.

**Cómo calcularlos a mano** (la regla de este cuaderno): se ordenan los datos y se parten en dos mitades por la mediana. Si $n$ es impar, la mediana no
entra en ninguna mitad. $Q_1$ es la mediana de la mitad de abajo y $Q_3$ la de la mitad de arriba.

En los tiempos de caída, la mitad de abajo es $1.28,\ 1.29,\ \mathbf{1.30},\ 1.30,\ 1.31$, así que $Q_1=1.30$ s, y la de arriba es
$1.32,\ 1.33,\ \mathbf{1.34},\ 1.35,\ 1.62$, así que $Q_3=1.34$ s.

**Ojo: no hay una sola definición.** Libros y programas usan reglas distintas para los percentiles, y con pocos datos dan números un poco diferentes.
`np.percentile(x, 75)` interpola linealmente entre datos y da $1.3375$ s en este ejemplo, no $1.34$. Las dos respuestas son correctas para su regla; con
muchos datos la diferencia desaparece. En un parcial, usa la regla que dé tu profesor, y si no da ninguna, di cuál usaste.

## 5. Medidas de dispersión · 🟢 NÚCLEO

**Rango:** $\max-\min$. Es fácil, pero depende solo de los dos datos más extremos, así que un atípico lo cambia por completo.

**Varianza y desviación estándar.** Miden qué tan lejos de la media están los datos, en promedio cuadrático:

$$s^2=\frac{1}{n-1}\sum_{i=1}^n(x_i-\bar x)^2,\qquad s=\sqrt{s^2}.$$

- Se elevan al cuadrado las desviaciones porque, sin el cuadrado, $\sum(x_i-\bar x)=0$ siempre (ejercicio 10).
- $s$ tiene las mismas unidades que los datos; $s^2$, las unidades al cuadrado. Por eso se reporta $s$.
- Se divide por $n-1$ y no por $n$ porque las desviaciones se miden desde $\bar x$, que se calculó con los mismos datos y queda "demasiado cerca"
  de ellos. Con $n-1$, $s^2$ estima sin sesgo la varianza $\sigma^2$ de la población; la prueba está en la U08. En NumPy, `x.std(ddof=1)`.

Para calcular a mano conviene la **fórmula de cálculo**, que sale de desarrollar el cuadrado:

$$s^2=\frac{\sum x_i^2-n\bar x^2}{n-1}.$$

En los tiempos de caída, $\sum x_i^2=18.1524$ y $n\bar x^2=10\cdot1.344^2=18.0634$, así que $s^2=\frac{0.0890}{9}=0.00989$ y $s=0.099$ s. Sin el $1.62$,
$s=0.023$ s: **un solo dato cuadruplicó la desviación estándar.** Con muchas cifras parecidas, la fórmula de cálculo pierde precisión por la resta
(cancelación), así que en el computador se usa la definición; a mano, con pocos datos, va bien.

**Rango intercuartílico:** $\text{RIC}=Q_3-Q_1$, el ancho de la mitad central. En los tiempos de caída, $\text{RIC}=1.34-1.30=0.04$ s, con o sin el $1.62$.
Es la medida de dispersión robusta, la pareja de la mediana.

**Coeficiente de variación:** $CV=\frac{s}{\bar x}$, la dispersión relativa, sin unidades. Sirve para comparar la variabilidad de cosas de distinto tamaño
(una resistencia de $100\ \Omega$ y una de $10\ \text{k}\Omega$). Solo tiene sentido en escala de razón (U01).

| Si los datos son... | Centro | Dispersión |
|---|---|---|
| simétricos, sin atípicos | media $\bar x$ | desviación estándar $s$ |
| sesgados o con atípicos | mediana $\tilde x$ | rango intercuartílico RIC |

## 6. Diagrama de caja y datos atípicos · 🟢 NÚCLEO

El **diagrama de caja** (*boxplot*) dibuja el **resumen de cinco números**, $\min,\ Q_1,\ \tilde x,\ Q_3,\ \max$, de este modo:

- una caja de $Q_1$ a $Q_3$, con una línea en la mediana;
- unos **bigotes** que salen de la caja hasta el dato más lejano que no sea atípico;
- los **atípicos** como puntos sueltos.

**Regla de $1.5$ RIC (de Tukey).** Un dato es atípico si está por debajo de $Q_1-1.5\,\text{RIC}$ o por encima de $Q_3+1.5\,\text{RIC}$. Esos dos límites
se llaman **cercas**. En los tiempos de caída, las cercas son $1.30-0.06=1.24$ s y $1.34+0.06=1.40$ s: el $1.62$ queda por fuera y es atípico. El bigote
de arriba llega hasta $1.35$, el mayor dato dentro de las cercas.

**Un atípico no se borra porque sí.** Se borra cuando hay una razón física: el cronómetro se detuvo tarde, el cable estaba suelto, el dato se copió mal.
Si no hay razón, se reporta y se analiza con y sin él. A veces el atípico es lo más interesante de la medición.

**Simulación (datos simulados).** $60$ mediciones del período de un péndulo, con media cercana a $2.006$ s y dispersión de $0.012$ s, más un dato
atípico que puedes mover o quitar. Arriba, el histograma de densidad; abajo, el diagrama de caja en la misma escala. Cambia el número de clases y
mira cómo cambia el dibujo, aunque los datos sean los mismos. Mueve el atípico y mira qué números cambian mucho y cuáles casi nada.

```{code-cell}
:tags: [hide-input]
periodos = np.random.default_rng(21).normal(2.006, 0.012, size=60)

def dibujar_datos(clases=8, atipico=2.10, incluir=True):
    x = np.append(periodos, atipico) if incluir else periodos
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    ric = q3 - q1
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 5), sharex=True,
                                 gridspec_kw={"height_ratios": [3, 1]})
    a1.hist(x, bins=clases, density=True, color="C0", alpha=0.7, edgecolor="white")
    a1.axvline(x.mean(), color="C3", lw=2, label=f"media = {x.mean():.4f} s")
    a1.axvline(med, color="k", lw=2, ls="--", label=f"mediana = {med:.4f} s")
    a1.set_ylabel("densidad (1/s)")
    a1.set_title(f"n = {len(x)}   ·   s = {x.std(ddof=1):.4f} s   ·   RIC = {ric:.4f} s", fontsize=10)
    a1.legend(fontsize=9, loc="upper right")
    a2.boxplot(x, orientation="horizontal", whis=1.5, widths=0.6,
               flierprops=dict(marker="o", markerfacecolor="C3", markeredgecolor="C3"))
    a2.set_yticks([])
    a2.set_xlabel("período (s)")
    a2.set_xlim(1.96, 2.21)
    plt.tight_layout(); plt.show()

dibujar_datos()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_datos,
         clases=IntSlider(min=3, max=40, step=1, value=8, description="clases"),
         atipico=FloatSlider(min=1.98, max=2.20, step=0.005, value=2.10, readout_format=".3f", description="atípico (s)"),
         incluir=Checkbox(value=True, description="incluir el atípico"));
```

Con el atípico en $2.20$ s, la media se corre unas $3$ milésimas y $s$ pasa de $0.012$ a $0.027$ s, más del doble, mientras la mediana y el RIC casi no se mueven. Con $3$ clases el
histograma esconde la forma; con $40$, la mayoría de las barras tienen uno o dos datos y se ve puro ruido.

> 🧪 **Esto lo mediste en el Lab 8 (campo magnético terrestre con el celular).** Tomaron unas $200$ lecturas por hora durante $24$ h y reportaron la
> norma como $(30.01\pm0.57)\ \mu$T. Las variaciones de hasta $5\ \mu$T venían del entorno de la casa, no del campo terrestre. Con
> miles de lecturas así, un histograma y un diagrama de caja muestran de inmediato si esas perturbaciones son unos pocos atípicos o una cola larga, y
> la mediana resume el campo sin que la arrastren.

## 7. La forma: simetría y sesgo · 🔵 PROFUNDIZACIÓN

Un histograma es **sesgado a la derecha** (asimetría positiva) cuando tiene la cola larga hacia los valores grandes, y **sesgado a la izquierda** cuando
la tiene hacia los pequeños. La media se va hacia la cola, porque los datos lejanos la jalan; la mediana no tanto. Por eso:

- simétrico: media $\approx$ mediana;
- sesgado a la derecha: media $>$ mediana (tiempos de espera, tiempos de vida, ingresos);
- sesgado a la izquierda: media $<$ mediana (notas de un examen fácil, con un techo en $5.0$).

Un número que mide el sesgo es el **coeficiente de asimetría**, el promedio de las desviaciones estandarizadas al cubo:

$$g=\frac1n\sum_{i=1}^n\left(\frac{x_i-\bar x}{s}\right)^3 .$$

El cubo conserva el signo, así que las desviaciones grandes hacia la derecha dan $g>0$. Igual que con los percentiles, los programas usan
variantes (con $n$ o $n-1$ en distintos lugares; `scipy.stats.skew` usa $n$ en todos); con muchos datos coinciden. Lo que se interpreta es el signo y
el orden de magnitud: $|g|<0.5$, casi simétrico; $|g|>1$, claramente sesgado.

```{code-cell}
:tags: [hide-input]
rng = np.random.default_rng(8)
formas = [("Simétrica: alturas (cm)", rng.normal(170, 7, 2000), (145, 195)),
          ("Sesgada a la derecha: tiempos de vida (μs)", rng.exponential(2.2, 2000), (0, 14)),
          ("Sesgada a la izquierda: notas de un examen fácil", 5 * rng.beta(6, 1.6, 2000), (1, 5))]
fig, ejes = plt.subplots(1, 3, figsize=(12, 3.4))
for ax, (titulo, x, lim) in zip(ejes, formas):
    ax.hist(x, bins=30, range=lim, density=True, color="0.7", edgecolor="white")
    ax.axvline(x.mean(), color="C3", lw=2, label=f"media {x.mean():.2f}")
    ax.axvline(np.median(x), color="k", lw=2, ls="--", label=f"mediana {np.median(x):.2f}")
    ax.set_xlim(*lim); ax.set_ylabel("densidad")
    ax.set_title(f"{titulo}\ng = {stats.skew(x):.2f}", fontsize=9)
    ax.legend(fontsize=8)
plt.tight_layout(); plt.show()
```

Los tres conjuntos son **simulados** (normal, exponencial y beta escalada); los modelos detrás son los de la [U06B](u06b-modelos-continuos.ipynb).

## 8. Cambios de unidades: transformaciones lineales · 🔵 PROFUNDIZACIÓN

Si cada dato se transforma como $y_i=a+bx_i$ (cambiar de unidades, restar un valor de referencia), los resúmenes cambian así:

$$\bar y=a+b\,\bar x,\qquad s_y=|b|\,s_x,\qquad s_y^2=b^2s_x^2,\qquad \text{RIC}_y=|b|\,\text{RIC}_x,\qquad \tilde y=a+b\,\tilde x\ \ (\text{si }b>0).$$

Sumar una constante mueve el centro y no cambia la dispersión: correr todos los datos no los junta ni los separa. Multiplicar estira las dos cosas. La
prueba es un renglón: $\bar y=\frac1n\sum(a+bx_i)=a+b\bar x$, y entonces $y_i-\bar y=b(x_i-\bar x)$.

**Ejemplo.** Temperaturas con $\bar x=14.2\ °$C y $s=2.6\ °$C. En Fahrenheit, $y=32+1.8x$: $\bar y=57.6\ °$F y $s_y=4.68\ °$F. El coeficiente de
variación **sí cambia** ($0.18$ frente a $0.08$), y por eso no tiene sentido en escalas de intervalo.

Este resultado es la versión con datos de la linealidad de la esperanza, $E[a+bX]=a+bE[X]$, y de $\mathrm{Var}(a+bX)=b^2\mathrm{Var}(X)$, de la
[U05](u05-variables-aleatorias.ipynb).

## Ejercicios

**1 ★.** El número de defectos en $25$ placas de circuito (datos inventados) fue:
$0,1,0,2,1,0,0,3,1,0,1,2,0,0,1,4,0,1,0,2,1,0,0,1,0$. Haz la tabla con frecuencias absolutas, relativas y relativas acumuladas. ¿Qué fracción de las placas
tiene a lo sumo un defecto?

<details>
<summary>Pista 1</summary>

Los valores posibles son $0$ a $4$. Cuenta los ceros primero; conviene tachar cada dato a medida que lo cuentas.

</details>

<details>
<summary>Pista 2</summary>

"A lo sumo un defecto" es "$0$ o $1$": es la frecuencia relativa acumulada en $x=1$.

</details>

<details>
<summary>Solución completa</summary>

| $x_i$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|---|
| $f_i$ | $12$ | $8$ | $3$ | $1$ | $1$ |
| $h_i$ | $0.48$ | $0.32$ | $0.12$ | $0.04$ | $0.04$ |
| $H_i$ | $0.48$ | $0.80$ | $0.92$ | $0.96$ | $1.00$ |

A lo sumo un defecto: $H_1=0.80$, el $80\,\%$ de las placas.

</details>

**2 ★.** Siete mediciones de la longitud de una cuerda, en cm (datos inventados): $52.3,\ 51.8,\ 52.0,\ 52.6,\ 51.9,\ 52.0,\ 52.4$. Calcula la media, la
mediana y la moda.

<details>
<summary>Pista 1</summary>

Ordena primero. Con $n=7$, la mediana es el dato en la posición $\frac{7+1}2=4$.

</details>

<details>
<summary>Solución completa</summary>

Suma $365.0$, así que $\bar x=\frac{365.0}{7}=52.14$ cm. Ordenados: $51.8,\ 51.9,\ 52.0,\ 52.0,\ 52.3,\ 52.4,\ 52.6$; la mediana es el 4.º, $52.0$ cm. La moda
es $52.0$ cm.

</details>

**3 ★ ⏭️** *(repite el ejercicio 2, ahora con $n$ par).* Ocho voltajes, en V: $4.8,\ 5.1,\ 4.9,\ 5.3,\ 5.0,\ 4.7,\ 5.2,\ 5.0$. Media, mediana y moda.

<details>
<summary>Solución completa</summary>

$\bar x=\frac{40.0}{8}=5.00$ V. Ordenados: $4.7,\ 4.8,\ 4.9,\ 5.0,\ 5.0,\ 5.1,\ 5.2,\ 5.3$; la mediana es el promedio del 4.º y el 5.º, $5.00$ V. Moda: $5.0$ V.

</details>

**4 ★.** Para los datos $3,\ 5,\ 6,\ 8,\ 8$, calcula $s^2$ y $s$ de las dos maneras: con la definición y con la fórmula de cálculo. Comprueba que coinciden.

<details>
<summary>Pista 1</summary>

$\bar x=6$. Con la definición, haz una columna con $x_i-\bar x$ y otra con su cuadrado. Revisa que la primera columna sume $0$.

</details>

<details>
<summary>Pista 2</summary>

Para la fórmula de cálculo necesitas $\sum x_i^2=9+25+36+64+64$.

</details>

<details>
<summary>Solución completa</summary>

Definición: las desviaciones son $-3,\ -1,\ 0,\ 2,\ 2$ (suman $0$); sus cuadrados suman $9+1+0+4+4=18$; $s^2=\frac{18}4=4.5$ y $s=2.12$. Fórmula de
cálculo: $\sum x_i^2=198$ y $n\bar x^2=5\cdot36=180$; $s^2=\frac{198-180}{4}=4.5$. Coinciden.

</details>

**5 ★★.** Doce tiempos de reacción, en ms (datos inventados): $212,\ 198,\ 225,\ 240,\ 205,\ 231,\ 219,\ 410,\ 208,\ 226,\ 215,\ 223$. (a) Encuentra el resumen
de cinco números con la regla de las mitades. (b) Calcula el RIC y las cercas. ¿Hay atípicos? (c) Dibuja a mano el diagrama de caja. (d) Compara la
media con la mediana y explica la diferencia.

<details>
<summary>Pista 1</summary>

Ordenados: $198,\ 205,\ 208,\ 212,\ 215,\ 219,\ 223,\ 225,\ 226,\ 231,\ 240,\ 410$. Con $n=12$, cada mitad tiene $6$ datos.

</details>

<details>
<summary>Pista 2</summary>

La mediana de una mitad de $6$ datos es el promedio de su 3.º y su 4.º dato. Las cercas son $Q_1-1.5\,\text{RIC}$ y $Q_3+1.5\,\text{RIC}$. El bigote de
arriba llega al mayor dato que esté **dentro** de la cerca, no a la cerca.

</details>

<details>
<summary>Solución completa</summary>

(a) $\min=198$, $Q_1=\frac{208+212}2=210$, $\tilde x=\frac{219+223}2=221$, $Q_3=\frac{226+231}2=228.5$, $\max=410$ ms.
(b) $\text{RIC}=18.5$ ms; cercas: $210-27.75=182.25$ y $228.5+27.75=256.25$ ms. El $410$ es atípico; ningún otro.
(c) Caja de $210$ a $228.5$ con línea en $221$; bigote de abajo hasta $198$, de arriba hasta $240$; un punto suelto en $410$.
(d) $\bar x=\frac{2812}{12}=234.3$ ms, más que la mediana, porque el $410$ la jala hacia arriba. Para describir el tiempo de reacción típico, la mediana
($221$ ms) es mejor. (`np.percentile` da $Q_1=211$ y $Q_3=227.25$, por su regla de interpolación; las conclusiones no cambian.)

</details>

**6 ★★.** Con la tabla del contador Geiger de la sección 1, calcula la desviación estándar de las cuentas.

<details>
<summary>Pista 1</summary>

Con frecuencias, cada término se repite $f_i$ veces: $s^2=\frac{1}{n-1}\sum_i f_i(x_i-\bar x)^2=\frac{\sum_if_ix_i^2-n\bar x^2}{n-1}$.

</details>

<details>
<summary>Pista 2</summary>

$\sum f_ix_i^2=0\cdot2+1\cdot5+4\cdot5+9\cdot8+16\cdot10+25\cdot7+36\cdot3$, y ya sabes que $\bar x=3.3$.

</details>

<details>
<summary>Solución completa</summary>

$\sum f_ix_i^2=0+5+20+72+160+175+108=540$; $n\bar x^2=40\cdot10.89=435.6$; $s^2=\frac{540-435.6}{39}=2.68$ y $s=1.64$ cuentas. (Curiosidad para la U06A:
en un proceso de Poisson la varianza es igual a la media, y aquí $2.68$ y $3.3$ son parecidas.)

</details>

**7 ★★.** La temperatura media de un mes en Bogotá fue $14.2\ °$C con $s=2.6\ °$C (datos inventados). (a) Da la media y la desviación estándar en °F,
con $F=32+1.8\,C$. (b) Da la media y la desviación estándar en kelvin. (c) ¿Por qué el coeficiente de variación sale distinto en las tres escalas, y en
cuál tendría sentido?

<details>
<summary>Pista 1</summary>

Usa la sección 8: la constante que se suma no afecta a $s$; el factor que multiplica sí.

</details>

<details>
<summary>Solución completa</summary>

(a) $57.6\ °$F y $4.68\ °$F. (b) $287.35$ K y $2.6$ K (solo se sumó una constante). (c) $CV=s/\bar x$ depende de dónde esté el cero: $0.18$ en °C, $0.08$ en
°F, $0.009$ en K. Solo tiene sentido en kelvin, la única escala de razón de las tres (U01).

</details>

**8 ★★.** Diez datos (inventados) tienen $\bar x=50.0$, $\tilde x=49.5$ y $s=2.16$: $47,\ 48,\ 48,\ 49,\ 49,\ 50,\ 51,\ 52,\ 53,\ 53$. Al pasarlos al computador,
el $52$ se copia como $520$. ¿Cuánto valen ahora la media, la mediana y, aproximadamente, la desviación estándar? ¿Qué gráfico delataría el error al
instante?

<details>
<summary>Pista 1</summary>

La suma aumenta en $520-52=468$. ¿El $52$ estaba por encima o por debajo de la mediana? ¿Sigue estándolo el $520$?

</details>

<details>
<summary>Pista 2</summary>

Para $s$, casi todo el $\sum(x_i-\bar x)^2$ lo pone el $520$: su desviación de la nueva media es cerca de $423$.

</details>

<details>
<summary>Solución completa</summary>

Media: $50.0+\frac{468}{10}=96.8$. Mediana: sigue siendo $49.5$, porque el dato cambiado estaba arriba de la mediana y sigue arriba, y el orden de los
demás no cambia. Desviación estándar: $\sum(x_i-\bar x)^2\approx423^2+9\cdot47^2\approx1.99\times10^5$, así que $s\approx\sqrt{1.99\times10^5/9}\approx149$
(el cálculo exacto da $148.7$). Un diagrama de caja, o un simple histograma, muestra el $520$ como un punto solitario.

</details>

**9 ★★.** Para cada conjunto, di si esperas un histograma simétrico, sesgado a la derecha o sesgado a la izquierda, y si la media sale mayor o menor
que la mediana: (a) el tiempo de espera de un bus en un paradero; (b) la estatura de los hombres adultos de un país; (c) la nota de un quiz muy fácil
(de $0$ a $5$); (d) la energía de los fotones de un foco incandescente; (e) el número de hijos por familia.

<details>
<summary>Pista 1</summary>

Pregunta en cada caso: ¿hay una pared (un mínimo o un máximo que no se puede pasar) cerca de donde se amontonan los datos? La cola va hacia el
lado sin pared.

</details>

<details>
<summary>Solución completa</summary>

(a) Derecha: no se puede esperar menos de $0$, pero a veces se espera mucho; media $>$ mediana. (b) Casi simétrico; media $\approx$ mediana. (c) Izquierda:
la mayoría saca cerca de $5$ y no se puede pasar de $5$; media $<$ mediana. (d) Derecha: el espectro de cuerpo negro tiene una cola larga hacia energías
altas; media $>$ mediana. (e) Derecha: el mínimo es $0$, la mayoría tiene pocos y algunas familias muchos; media $>$ mediana.

</details>

**10 ★★★.** (a) Demuestra que $\sum_{i=1}^n(x_i-\bar x)=0$ para cualquier conjunto de datos. (b) Demuestra que, para cualquier número $c$,
$\sum(x_i-c)^2=\sum(x_i-\bar x)^2+n(\bar x-c)^2$. (c) Concluye que la media es el número que hace mínima la suma de cuadrados $\sum(x_i-c)^2$. (d) Sin
demostrarlo del todo, explica por qué la mediana hace mínima $\sum|x_i-c|$.

<details>
<summary>Pista 1</summary>

(a) Separa la suma: $\sum x_i-\sum\bar x$, y recuerda que $\bar x$ es una constante que se suma $n$ veces.

</details>

<details>
<summary>Pista 2</summary>

(b) Escribe $x_i-c=(x_i-\bar x)+(\bar x-c)$, eleva al cuadrado y usa (a) en el término cruzado. (d) Piensa en mover $c$ un poquito a la derecha: ¿cuántos
términos $|x_i-c|$ crecen y cuántos decrecen?

</details>

<details>
<summary>Solución completa</summary>

(a) $\sum(x_i-\bar x)=\sum x_i-n\bar x=n\bar x-n\bar x=0$.
(b) $\sum(x_i-c)^2=\sum(x_i-\bar x)^2+2(\bar x-c)\sum(x_i-\bar x)+n(\bar x-c)^2$, y el término del medio es $0$ por (a).
(c) El primer término no depende de $c$ y el segundo es $\ge0$, con igualdad solo si $c=\bar x$.
(d) Si $c$ se mueve una cantidad pequeña $\delta$ a la derecha, cada dato a la derecha de $c$ baja su $|x_i-c|$ en $\delta$ y cada dato a la izquierda lo
sube en $\delta$. Mientras haya más datos a la derecha que a la izquierda, conviene seguir moviendo $c$. Se para cuando hay tantos a un lado como al otro:
en la mediana. Por eso la mediana "no ve" qué tan lejos está un atípico, solo de qué lado está.

</details>

**11 ★★★.** Se agrupan $100$ tiempos de vida de unos componentes, en horas, en clases de anchos distintos: $[0,10)$ con $40$ datos, $[10,20)$ con $25$,
$[20,40)$ con $25$ y $[40,80)$ con $10$. (a) Dibuja el histograma de frecuencia y el de densidad. (b) ¿Cuál de los dos da la impresión correcta de dónde
se concentran los datos? (c) ¿Qué fracción de los componentes duró entre $20$ y $40$ h? Léela como un área en el de densidad.

<details>
<summary>Pista 1</summary>

La densidad de cada clase es $\frac{f_i/n}{\text{ancho}}$. La clase $[20,40)$ tiene tantos datos como la $[10,20)$, pero el doble de ancho.

</details>

<details>
<summary>Solución completa</summary>

(a) Frecuencias: $40,\ 25,\ 25,\ 10$. Densidades, en $1/\text{h}$: $\frac{0.40}{10}=0.040$, $\frac{0.25}{10}=0.025$, $\frac{0.25}{20}=0.0125$ y $\frac{0.10}{40}=0.0025$.
(b) El de densidad. El de frecuencia dibuja la clase $[20,40)$ tan alta como la $[10,20)$ y la $[40,80)$ con una barra grande y ancha, como si en
ese tramo hubiera muchos datos; en realidad los datos se ralean a medida que crece el tiempo. El de densidad muestra una caída continua, como la de una
exponencial.
(c) $0.0125\ \text{h}^{-1}\times20\ \text{h}=0.25$, el $25\,\%$.

</details>

## Errores comunes

- **Resumir sin graficar.** Dos conjuntos con la misma media y la misma $s$ pueden tener formas muy distintas; la tercera pregunta (la forma) va primero.
- **Dividir por $n$ en lugar de $n-1$**, o no fijarse en qué hace el programa: `np.std(x)` divide por $n$; `np.std(x, ddof=1)` por $n-1$.
- **Olvidar ordenar** antes de buscar la mediana o los cuartiles.
- **Reportar $s$ con datos muy sesgados o con atípicos** como si describiera el dato típico; ahí van la mediana y el RIC.
- **Confundir los bigotes con las cercas.** El bigote llega al último dato dentro de la cerca, no a la cerca.
- **Comparar histogramas de frecuencia con clases de distinto ancho**, o con distinto $n$. Para comparar, densidad.
- **Borrar atípicos sin una razón física.**

## Quiz

```{quiz} U02 · Datos de una variable
? Los datos son $2,\ 4,\ 4,\ 5,\ 10$. ¿Cuánto vale la media?
= 5
> $\frac{25}{5}=5$.

? Con los mismos datos, $2,\ 4,\ 4,\ 5,\ 10$, ¿cuánto vale la mediana?
= 4
> Es el tercer dato de cinco, ya ordenados.

? Se cambia el $10$ por $100$. ¿Qué pasa?
- [x] la media sube mucho y la mediana no cambia
- [ ] las dos suben lo mismo :: La mediana solo depende del dato del medio, que sigue siendo $4$.
- [ ] la mediana sube y la media no :: Es al revés: la media usa el valor de todos los datos.
> La media no es robusta; la mediana sí.

? $Q_1=12$ y $Q_3=20$. ¿Desde qué valor, por arriba, un dato es atípico según la regla de $1.5$ RIC?
= 32
> $\text{RIC}=8$ y $20+1.5\cdot8=32$.

? Un histograma tiene una cola larga hacia la derecha. Lo más probable es que:
- [x] la media sea mayor que la mediana
- [ ] la media sea menor que la mediana :: Eso pasa con la cola a la izquierda.
- [ ] la media y la mediana sean iguales :: Eso pasa con datos simétricos.
> Los valores grandes de la cola jalan la media hacia ellos.

? Unos datos en metros tienen $s=0.020$ m. ¿Cuánto vale $s$ si se pasan a centímetros?
= 2 ~ 1%
> $y=100x$, así que $s_y=100\cdot0.020=2$ cm.
```

## Tarjetas de repaso

<details>
<summary>🃏 Tabla de frecuencias</summary>

$f_i$ (cuántos), $h_i=f_i/n$ (fracción, suman $1$), $F_i$ (acumulada: cuántos valen $x_i$ o menos). Datos continuos: clases $[a,b)$ del mismo ancho,
unas $\sqrt n$ o $1+\log_2n$.

</details>

<details>
<summary>🃏 Centro</summary>

Media $\bar x=\frac1n\sum x_i=\sum h_ix_i$: punto de equilibrio, sensible a atípicos. Mediana: el del medio ordenado (promedio de los dos del medio si $n$
es par), robusta. Moda: el más frecuente, sirve para nominales.

</details>

<details>
<summary>🃏 Dispersión</summary>

$s^2=\frac{1}{n-1}\sum(x_i-\bar x)^2=\frac{\sum x_i^2-n\bar x^2}{n-1}$; $s$ en las unidades de los datos. RIC $=Q_3-Q_1$, robusto. $CV=s/\bar x$, solo
en escala de razón.

</details>

<details>
<summary>🃏 Caja y atípicos</summary>

Caja de $Q_1$ a $Q_3$ con la mediana; cercas en $Q_1-1.5\,\text{RIC}$ y $Q_3+1.5\,\text{RIC}$; bigotes hasta el último dato dentro; atípicos como puntos.
Un atípico se quita solo con una razón física.

</details>

<details>
<summary>🃏 Forma y cambios de unidades</summary>

Cola a la derecha: media $>$ mediana, $g>0$. Cola a la izquierda: media $<$ mediana, $g<0$. Si $y=a+bx$: $\bar y=a+b\bar x$, $s_y=|b|s_x$; sumar no
cambia la dispersión.

</details>

## Para leer más

- **DeGroot** y **Ross** no tienen un capítulo de estadística descriptiva: Ross es solo probabilidad, y DeGroot usa la media y la varianza muestrales
  directamente en la parte de inferencia. Para esta unidad sirven las lecturas estándar de abajo.
- La documentación de NumPy, `numpy.percentile` (el argumento `method` lista las reglas de percentiles), y la de Matplotlib, `matplotlib.pyplot.boxplot`
  (el argumento `whis` es el $1.5$ de las cercas).
- Lecturas estándar que no tienes: Walpole, Myers y Myers, *Probabilidad y estadística para ingeniería y ciencias*, el capítulo 1 (medidas de
  posición y de variabilidad, y los gráficos de datos); Devore, *Probabilidad y estadística para ingeniería y ciencias*, el capítulo 1 (métodos
  gráficos y medidas de ubicación y variabilidad, con el diagrama de caja). Cualquiera de los dos suele estar en la biblioteca de la U.
