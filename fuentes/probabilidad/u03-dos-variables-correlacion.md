# U03 · Datos de dos variables: dispersión, correlación y tablas de contingencia

**Tiempo estimado:** 2 h · **Prerrequisitos:** [U02](u02-descriptiva-una-variable.ipynb) (media, desviación estándar, cambios de unidades).
**Al terminar podrás:** hacer e interpretar un diagrama de dispersión, calcular a mano y con Python la covarianza y el coeficiente de correlación de
Pearson, decir qué mide $r$ y qué no mide, explicar con ejemplos por qué una correlación no prueba una causa, y leer una tabla de contingencia con sus
frecuencias marginales y condicionales.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · 🟢 NÚCLEO

En la U02 cada dato era un número. Ahora cada dato es una **pareja**: la longitud y el período de un péndulo, la corriente y el voltaje de una
resistencia, las horas de estudio y la nota de un estudiante. La pregunta nueva es si las dos variables **van juntas**: cuando una es grande, ¿la otra
tiende a ser grande, pequeña o le da igual?

Hay dos casos, según el tipo de variables (U01):

- **Dos variables cuantitativas:** se grafican como puntos en un plano (diagrama de dispersión) y la asociación lineal se mide con un número, el
  coeficiente de correlación $r$.
- **Dos variables cualitativas:** se cuentan las combinaciones en una tabla de contingencia y se comparan proporciones.

Y una advertencia que atraviesa la unidad: **que dos variables vayan juntas no dice que una cause la otra.** La sección 4 explica por qué.

## 1. El diagrama de dispersión · 🟢 NÚCLEO

Cada pareja $(x_i,y_i)$ es un punto. Por convención, en el eje horizontal va la variable que se controla o que se piensa como explicativa (la longitud
del péndulo), y en el vertical la que responde (el período). Al mirar la nube se describen cuatro cosas:

1. **Dirección:** si sube hacia la derecha (asociación **positiva**), si baja (**negativa**) o si no tiene dirección.
2. **Forma:** si los puntos siguen una recta, una curva, o forman grupos.
3. **Fuerza:** qué tan pegados están los puntos a esa forma.
4. **Atípicos:** puntos que se salen del patrón.

Como en la U02, **se grafica antes de calcular**: el número $r$ de la sección 3 solo describe bien la nube cuando la forma es una recta.

## 2. Covarianza · 🟢 NÚCLEO

Se traza una cruz en el punto de medias $(\bar x,\bar y)$. Un punto arriba a la derecha o abajo a la izquierda tiene $(x_i-\bar x)(y_i-\bar y)>0$; un punto
en los otros dos cuadrantes, $<0$. Si la nube sube, dominan los productos positivos. La **covarianza** los promedia:

$$s_{xy}=\frac{1}{n-1}\sum_{i=1}^n(x_i-\bar x)(y_i-\bar y)=\frac{\sum x_iy_i-n\,\bar x\,\bar y}{n-1}.$$

- $s_{xy}>0$: asociación positiva; $s_{xy}<0$: negativa; $s_{xy}\approx0$: sin asociación **lineal**.
- La covarianza de una variable consigo misma es su varianza: $s_{xx}=s_x^2$.
- **Problema:** tiene las unidades de $x$ por las de $y$, así que su tamaño no dice nada. Medir $x$ en milímetros en lugar de metros multiplica $s_{xy}$
  por $1000$ sin que la nube cambie. Por eso se estandariza.

## 3. El coeficiente de correlación de Pearson · 🟢 NÚCLEO

$$r=\frac{s_{xy}}{s_x\,s_y}=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2}\,\sqrt{\sum(y_i-\bar y)^2}}.$$

(Los $n-1$ se cancelan, por eso la segunda forma no los tiene.) Sus propiedades:

- $-1\le r\le1$ siempre (ejercicio 9).
- $r=\pm1$ solo si **todos** los puntos están sobre una recta, con pendiente positiva o negativa.
- **No tiene unidades** y no cambia si se cambian las unidades de $x$ o de $y$: si $u=a+bx$ con $b>0$, la correlación es la misma; con $b<0$, cambia de
  signo.
- Es **simétrico**: la correlación de $x$ con $y$ es la de $y$ con $x$.
- Mide **solo asociación lineal**. Una relación perfecta pero curva puede dar $r=0$ (ejercicio 5).

**Una lectura geométrica.** Si se forman los vectores de desviaciones $\vec u=(x_1-\bar x,\dots,x_n-\bar x)$ y $\vec v=(y_1-\bar y,\dots,y_n-\bar y)$,
entonces $r=\frac{\vec u\cdot\vec v}{|\vec u|\,|\vec v|}=\cos\theta$, el coseno del ángulo entre ellos en $\mathbb R^n$. Por eso $|r|\le1$ (desigualdad de
Cauchy-Schwarz del álgebra lineal), $r=1$ cuando los vectores son paralelos y $r=0$ cuando son perpendiculares.

**Ejemplo (datos inventados).** Cinco estudiantes: horas de estudio para un parcial, $x$, y nota, $y$ (sobre $5$).

| $x_i$ | $y_i$ | $x_i-\bar x$ | $y_i-\bar y$ | producto | $(x_i-\bar x)^2$ | $(y_i-\bar y)^2$ |
|---|---|---|---|---|---|---|
| $2$ | $2.8$ | $-3.2$ | $-0.8$ | $2.56$ | $10.24$ | $0.64$ |
| $4$ | $3.2$ | $-1.2$ | $-0.4$ | $0.48$ | $1.44$ | $0.16$ |
| $5$ | $3.9$ | $-0.2$ | $0.3$ | $-0.06$ | $0.04$ | $0.09$ |
| $7$ | $3.7$ | $1.8$ | $0.1$ | $0.18$ | $3.24$ | $0.01$ |
| $8$ | $4.4$ | $2.8$ | $0.8$ | $2.24$ | $7.84$ | $0.64$ |
| | | | **suma** | $5.40$ | $22.80$ | $1.54$ |

Con $\bar x=5.2$ h y $\bar y=3.6$: $s_{xy}=\frac{5.40}{4}=1.35$ h·punto y $r=\frac{5.40}{\sqrt{22.80\cdot1.54}}=\frac{5.40}{5.93}=0.91$.
Una asociación positiva y fuerte, con solo cinco datos, así que hay que tomarla con cuidado.

**¿Qué es un $r$ grande?** No hay una línea mágica. En el laboratorio, una relación lineal bien medida da $|r|>0.99$; en datos de personas, $0.5$
ya es mucho. Más útil que el valor de $r$ es $r^2$, que en la [U10](u10-regresion.ipynb) se interpreta como la fracción de la variación de $y$ que explica
una recta. Y con pocos datos, un $r$ alto puede salir por azar; cuándo un $r$ es "distinto de cero de verdad" es una prueba de hipótesis de la U09.

**Simulación (datos simulados).** Escoge la correlación de la población que genera los datos y el tamaño de la muestra; el título muestra el $r$
de la muestra. Con $n$ pequeño, $r$ salta mucho alrededor del valor que escogiste. Activa el atípico y mira cuánto puede cambiar $r$ un solo punto.

```{code-cell}
:tags: [hide-input]
_z = np.random.default_rng(33).normal(size=(2, 300))

def dibujar_nube(rho=0.6, n=30, atipico=False):
    x = _z[0, :n]
    y = rho * x + np.sqrt(1 - rho**2) * _z[1, :n]
    if atipico:
        x, y = np.append(x, 3.2), np.append(y, -3.2)
    r = np.corrcoef(x, y)[0, 1]
    fig, ax = plt.subplots(figsize=(6.2, 5))
    ax.plot(x, y, "o", color="C0", alpha=0.7)
    if atipico:
        ax.plot([3.2], [-3.2], "o", color="C3", ms=10)
    ax.axvline(x.mean(), color="0.6", lw=1); ax.axhline(y.mean(), color="0.6", lw=1)
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(-3.6, 3.6)
    ax.set_xlabel("x (unidades estándar)"); ax.set_ylabel("y (unidades estándar)")
    ax.set_title(f"correlación de la población ρ = {rho:.2f}   ·   en la muestra, r = {r:.2f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_nube()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_nube,
         rho=FloatSlider(min=-1, max=1, step=0.05, value=0.6, description="ρ"),
         n=IntSlider(min=5, max=300, step=5, value=30, description="n"),
         atipico=Checkbox(value=False, description="agregar un atípico"));
```

**El mismo $r$, nubes muy distintas.** Los cuatro conjuntos de abajo (simulados, a la manera del cuarteto de Anscombe) tienen $r$ cerca de $0.8$. Solo
el primero es una nube lineal para la que $r$ es un buen resumen.

```{code-cell}
:tags: [hide-input]
x1 = np.linspace(4, 14, 11)
y1 = 3 + 0.5 * x1 + np.random.default_rng(4).normal(0, 1.2, 11)
y2 = 9 - 0.12 * (x1 - 11)**2
y3 = 4 + 0.35 * x1; y3[8] += 4
x4 = np.full(11, 8.0); x4[-1] = 19
y4 = 5.5 + np.random.default_rng(3).normal(0, 0.9, 11); y4[-1] = 12.5
casos = [("lineal con ruido", x1, y1), ("curva sin ruido", x1, y2),
         ("recta con un atípico", x1, y3), ("todo lo decide un punto", x4, y4)]
fig, ejes = plt.subplots(1, 4, figsize=(13, 3.3), sharey=True)
for ax, (titulo, x, y) in zip(ejes, casos):
    ax.plot(x, y, "o", color="C0")
    ax.set_title(f"{titulo}\nr = {np.corrcoef(x, y)[0, 1]:.2f}", fontsize=9)
    ax.set_xlim(2, 20); ax.set_ylim(2, 14); ax.set_xlabel("x")
ejes[0].set_ylabel("y")
plt.tight_layout(); plt.show()
```

## 4. Correlación no es causalidad · 🟢 NÚCLEO

Que $x$ y $y$ estén correlacionadas puede pasar por cuatro razones, y solo una es "$x$ causa $y$":

1. **$x$ causa $y$.** Más horas de estudio producen más nota.
2. **$y$ causa $x$ (causalidad inversa).** Los estudiantes a los que les va bien en el curso disfrutan más estudiándolo y le dedican más horas.
3. **Una tercera variable causa las dos (variable confusora).** Durante el día, la temperatura del laboratorio sube. La resistencia de un alambre de cobre
   sube con la temperatura, y la frecuencia de un oscilador también se corre. Las dos lecturas quedan correlacionadas sin que una afecte a la otra.
4. **Azar.** Con pocos datos, o buscando entre muchas parejas de variables, siempre aparece alguna correlación alta que no significa nada.

Con datos observacionales (U01, sección 4) no se pueden separar estas causas solo mirando $r$. Para hablar de causa hace falta un **experimento**: cambiar
$x$ a propósito, dejando lo demás igual, y ver si $y$ responde. Es lo que haces en el laboratorio cuando varías la longitud del péndulo y mides el período.

## 5. Tablas de contingencia · 🟢 NÚCLEO

Para dos variables cualitativas se cuenta cuántos individuos caen en cada combinación. **Ejemplo (datos inventados):** $200$ estudiantes de un curso,
según si fueron a monitorías y si aprobaron.

| | Aprobó | No aprobó | Total |
|---|---|---|---|
| **Fue a monitorías** | $54$ | $16$ | $70$ |
| **No fue** | $72$ | $58$ | $130$ |
| **Total** | $126$ | $74$ | $200$ |

- **Frecuencias conjuntas:** las de adentro. $\frac{54}{200}=27\,\%$ de todos fue a monitorías **y** aprobó.
- **Frecuencias marginales:** los totales de los bordes. El $\frac{126}{200}=63\,\%$ aprobó; el $\frac{70}{200}=35\,\%$ fue a monitorías.
- **Frecuencias condicionales:** se divide por el total de una fila (o de una columna). De los que fueron, aprobó $\frac{54}{70}=77\,\%$; de los que no
  fueron, $\frac{72}{130}=55\,\%$.

La pregunta "¿van juntas las dos variables?" se responde **comparando las condicionales**. Si aprobar no tuviera nada que ver con ir a monitorías, el
porcentaje de aprobación sería parecido en las dos filas, y parecido al $63\,\%$ general. Aquí difiere por $22$ puntos. Que eso no sea casualidad se
prueba en la U09 (prueba $\chi^2$ de independencia); la idea de independencia, con probabilidades, es de la [U04](u04-probabilidad-bayes.ipynb).

Y la advertencia de la sección 4 vale igual: quizás los que van a monitorías ya eran los más constantes. Esta tabla es observacional.

## 6. La paradoja de Simpson · 🔵 PROFUNDIZACIÓN

Al juntar grupos en una sola tabla, una asociación puede **invertirse**. **Ejemplo (datos inventados).** Dos detectores, $A$ y $B$, se prueban con
fotones de baja y de alta energía; se cuenta cuántos detecta cada uno.

| | Baja energía | Alta energía | Total |
|---|---|---|---|
| **Detector $A$** | $90$ de $100$ ($90\,\%$) | $120$ de $200$ ($60\,\%$) | $210$ de $300$ ($70\,\%$) |
| **Detector $B$** | $170$ de $200$ ($85\,\%$) | $50$ de $100$ ($50\,\%$) | $220$ de $300$ ($73\,\%$) |

$A$ es mejor **en cada energía**, pero en el total parece peor. La razón: a $A$ le tocaron más fotones de alta energía, que son los difíciles de
detectar para cualquiera. La energía es una variable confusora. La lección es la misma de la sección 4: antes de comparar totales, pregunta si los
grupos son comparables, y si no, compara dentro de cada grupo.

## 7. Correlación de rangos de Spearman · 🔵 PROFUNDIZACIÓN

Si la relación es **monótona** (siempre sube o siempre baja) pero no recta, o hay atípicos, se puede reemplazar cada dato por su **rango** (su posición
al ordenar: $1$ para el menor, $2$ para el siguiente...) y calcular Pearson con los rangos. Eso es el coeficiente de **Spearman**, $r_s$. Vale $1$ para
cualquier relación que siempre sube, aunque sea curva, y un atípico pesa como un rango más, no por su distancia. En Python: `stats.spearmanr(x, y)`.

Es a $r$ lo que la mediana es a la media (U02): menos sensible, pero solo mira el orden.

## Ejercicios

**1 ★.** Cuatro mediciones (datos inventados): $x=1,\ 2,\ 3,\ 4$ y $y=3,\ 5,\ 4,\ 8$. Calcula $\bar x$, $\bar y$, $s_{xy}$ y $r$ con una tabla como la de la
sección 3.

<details>
<summary>Pista 1</summary>

$\bar x=2.5$ y $\bar y=5$. Haz las columnas $x_i-\bar x$, $y_i-\bar y$, su producto y los dos cuadrados.

</details>

<details>
<summary>Pista 2</summary>

Debe salirte $\sum(x_i-\bar x)(y_i-\bar y)=7$, $\sum(x_i-\bar x)^2=5$ y $\sum(y_i-\bar y)^2=14$.

</details>

<details>
<summary>Solución completa</summary>

Desviaciones de $x$: $-1.5,\ -0.5,\ 0.5,\ 1.5$; de $y$: $-2,\ 0,\ -1,\ 3$. Productos: $3,\ 0,\ -0.5,\ 4.5$, que suman $7$. $s_{xy}=\frac73=2.33$ y
$r=\frac{7}{\sqrt{5\cdot14}}=\frac{7}{8.37}=0.84$.

</details>

**2 ★.** Para cada pareja, di si esperas una correlación positiva, negativa o cercana a cero, y si la relación es aproximadamente lineal: (a) la
corriente y el voltaje en una resistencia óhmica; (b) la distancia a una fuente puntual y la intensidad de la luz; (c) el mes del año y la temperatura
media en Bogotá; (d) la masa colgada de un resorte y su alargamiento; (e) el número de cédula y la estatura.

<details>
<summary>Pista 1</summary>

Para (b), recuerda cómo decae la intensidad de una fuente puntual con la distancia. Para (c), Bogotá está cerca del ecuador.

</details>

<details>
<summary>Solución completa</summary>

(a) Positiva y lineal ($V=IR$), $r$ casi $1$. (b) Negativa y no lineal ($I\propto1/d^2$); $r$ negativo, pero no describe bien la curva. (c) Cercana a cero:
en Bogotá la temperatura media casi no cambia en el año. (d) Positiva y lineal mientras no se pase el límite elástico (ley de Hooke). (e) Cero: la cédula
es una etiqueta (U01).

</details>

**3 ★ ⏭️** *(repite el ejercicio 1).* Calcula $r$ para $x=2,\ 4,\ 6$ y $y=10,\ 7,\ 1$.

<details>
<summary>Solución completa</summary>

$\bar x=4$, $\bar y=6$. Desviaciones: $-2,\ 0,\ 2$ y $4,\ 1,\ -5$. $\sum$productos $=-8+0-10=-18$; $\sum(x_i-\bar x)^2=8$; $\sum(y_i-\bar y)^2=16+1+25=42$.
$r=\frac{-18}{\sqrt{8\cdot42}}=\frac{-18}{18.33}=-0.98$.

</details>

**4 ★★.** En el ejemplo de la sección 3 ($s_{xy}=1.35$, $r=0.91$), se pasan las horas a minutos y la nota a una escala de $0$ a $100$ (multiplicando por
$20$). ¿Cuánto valen la nueva covarianza y la nueva correlación? ¿Y si la nota se pasa a "puntos que le faltan para $5$", $y'=5-y$?

<details>
<summary>Pista 1</summary>

Si $u=a+bx$ y $v=c+dy$, entonces $u_i-\bar u=b(x_i-\bar x)$ y $v_i-\bar v=d(y_i-\bar y)$ (U02, sección 8). Reemplaza en la definición de $s_{uv}$.

</details>

<details>
<summary>Solución completa</summary>

$s_{uv}=bd\,s_{xy}$ y $r_{uv}=\frac{bd}{|b|\,|d|}\,r_{xy}$. Con $b=60$ y $d=20$: $s_{uv}=1200\cdot1.35=1620$ (minutos por punto en la escala de $100$) y
$r=0.91$, igual. Con $y'=5-y$, $d=-1$: $s=-1.35$ y $r=-0.91$. La nube se refleja, pero es igual de estrecha.

</details>

**5 ★★.** Los datos son $x=-2,\ -1,\ 0,\ 1,\ 2$ y $y=x^2$. (a) Calcula $r$. (b) ¿Hay relación entre $x$ y $y$? (c) ¿Qué enseña esto sobre $r=0$?

<details>
<summary>Pista 1</summary>

$\bar x=0$ y $\bar y=2$. Calcula los productos $(x_i-0)(y_i-2)$: ¿qué pasa con los términos de $x$ negativos frente a los positivos?

</details>

<details>
<summary>Solución completa</summary>

(a) Los productos son $-2\cdot2,\ -1\cdot(-1),\ 0,\ 1\cdot(-1),\ 2\cdot2$, es decir $-4,\ 1,\ 0,\ -1,\ 4$, que suman $0$: $r=0$. (b) Sí, y perfecta: $y$ queda
determinada por $x$. (c) $r=0$ significa "sin asociación **lineal**", no "sin relación". Siempre hay que mirar la nube.

</details>

**6 ★★.** Con la tabla de monitorías de la sección 5: (a) ¿qué porcentaje de los que aprobaron había ido a monitorías? (b) ¿Es lo mismo que el
porcentaje de los que fueron a monitorías que aprobaron? (c) Si ir a monitorías no tuviera relación con aprobar, ¿cuántos estudiantes esperarías en la
casilla "fue y aprobó"?

<details>
<summary>Pista 1</summary>

(a) divide por el total de la **columna** "aprobó"; (b) por el total de la **fila** "fue". Son condicionales distintas.

</details>

<details>
<summary>Pista 2</summary>

(c) Sin relación, el $63\,\%$ de aprobación valdría también dentro de los $70$ que fueron.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{54}{126}=43\,\%$. (b) No: $\frac{54}{70}=77\,\%$; una pregunta es "de los que aprobaron, cuántos fueron" y la otra "de los que fueron, cuántos
aprobaron". Confundirlas es un error frecuente, y en la U04 tiene nombre (confundir $P(A\mid B)$ con $P(B\mid A)$). (c) $70\cdot0.63=44.1$. Se observaron
$54$; la prueba $\chi^2$ de la U09 compara esas dos cifras en todas las casillas.

</details>

**7 ★★.** Para cada afirmación, propone una explicación distinta de "$x$ causa $y$": (a) "En los municipios con más bibliotecas hay más
delitos". (b) "Los estudiantes que usan calculadora graficadora sacan mejores notas en Cálculo". (c) "En el Lab, la resistencia medida y el ruido del
multímetro suben juntos a lo largo de la tarde".

<details>
<summary>Pista 1</summary>

Busca en cada caso una tercera variable que haga crecer las dos. En (a), ¿qué tienen los municipios con muchas bibliotecas?

</details>

<details>
<summary>Solución completa</summary>

(a) La población: un municipio grande tiene más bibliotecas y más delitos. Comparar **por habitante** quita esa confusora. (b) Puede ser lo contrario o una
confusora: quien compra una calculadora graficadora quizás ya le dedica más al curso, o viene de un colegio con más recursos. (c) La temperatura del
laboratorio, o el calentamiento del propio equipo a lo largo del día.

</details>

**8 ★★.** Cuatro puntos (datos inventados): $(1,2)$, $(2,1)$, $(3,3)$, $(4,2)$. (a) Calcula $r$. (b) Se agrega el punto $(10,10)$. Sin calcular, ¿qué
esperas que pase con $r$? (c) Calcula el nuevo $r$ y comenta.

<details>
<summary>Pista 1</summary>

(a) $\bar x=2.5$ y $\bar y=2$. Dos de los cuatro puntos tienen $y_i=\bar y$, así que solo dos productos pueden ser distintos de cero.

</details>

<details>
<summary>Pista 2</summary>

(c) Con el punto nuevo, $\bar x=4$ y $\bar y=3.6$. El $(10,10)$ queda muy lejos de la cruz de medias en los dos ejes, en el cuadrante positivo.

</details>

<details>
<summary>Solución completa</summary>

(a) Desviaciones de $x$: $-1.5,\ -0.5,\ 0.5,\ 1.5$; de $y$: $0,\ -1,\ 1,\ 0$. Productos: $0,\ 0.5,\ 0.5,\ 0$, suma $1$; $\sum(x_i-\bar x)^2=5$, $\sum(y_i-\bar y)^2=2$;
$r=\frac{1}{\sqrt{10}}=0.32$. (b) Que sube mucho: el punto nuevo domina las sumas. (c) $r=0.95$. Un solo punto lejano convierte una asociación débil en una
"casi perfecta". Por eso se grafica, y por eso Spearman (sección 7) es útil cuando hay puntos así.

</details>

**9 ★★★.** Demuestra que $-1\le r\le1$. Usa los datos estandarizados $z_i=\frac{x_i-\bar x}{s_x}$ y $w_i=\frac{y_i-\bar y}{s_y}$, y el hecho de que
$\sum(z_i\pm w_i)^2\ge0$. ¿Cuándo vale $r=1$?

<details>
<summary>Pista 1</summary>

Comprueba primero que $\sum z_i^2=n-1$, $\sum w_i^2=n-1$ y $\sum z_iw_i=(n-1)\,r$.

</details>

<details>
<summary>Pista 2</summary>

Desarrolla $\sum(z_i+w_i)^2$ y $\sum(z_i-w_i)^2$ con esos tres resultados. Cada uno da una desigualdad para $r$.

</details>

<details>
<summary>Solución completa</summary>

$\sum z_i^2=\frac{\sum(x_i-\bar x)^2}{s_x^2}=\frac{(n-1)s_x^2}{s_x^2}=n-1$, igual para $w$, y $\sum z_iw_i=\frac{(n-1)s_{xy}}{s_xs_y}=(n-1)r$. Entonces
$0\le\sum(z_i-w_i)^2=2(n-1)(1-r)$, de donde $r\le1$, y $0\le\sum(z_i+w_i)^2=2(n-1)(1+r)$, de donde $r\ge-1$. $r=1$ exige $\sum(z_i-w_i)^2=0$, o sea $z_i=w_i$
para todo $i$: $y_i=\bar y+\frac{s_y}{s_x}(x_i-\bar x)$, todos los puntos sobre una recta de pendiente positiva. Es la desigualdad de Cauchy-Schwarz, escrita
con datos.

</details>

**10 ★★★.** En la tabla de detectores de la sección 6: (a) verifica los seis porcentajes. (b) Si cada detector hubiera recibido $150$ fotones de baja y
$150$ de alta energía, con las mismas eficiencias por energía, ¿qué porcentaje total tendría cada uno? (c) ¿Cuál es entonces el mejor detector, y por
qué la comparación de los totales originales engañaba?

<details>
<summary>Pista 1</summary>

(b) Para $A$: $0.90\cdot150+0.60\cdot150$ fotones detectados de $300$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{90}{100}$, $\frac{120}{200}$, $\frac{210}{300}$; $\frac{170}{200}$, $\frac{50}{100}$, $\frac{220}{300}$: $90$, $60$, $70$, $85$, $50$ y $73\,\%$. (b) $A$:
$\frac{135+90}{300}=75\,\%$; $B$: $\frac{127.5+75}{300}=67.5\,\%$. (c) $A$. El total original de $A$ salía bajo porque dos tercios de sus fotones eran de alta
energía, y el de $B$ alto porque dos tercios de los suyos eran de baja. El total mezclaba la calidad del detector con la mezcla de energías que le tocó.

</details>

**11 ★★.** Seis longitudes de un péndulo y sus períodos (calculados con $T=2\pi\sqrt{L/g}$, $g=9.78\ \text{m/s}^2$): $L=20,\ 40,\ 60,\ 80,\ 100,\ 120$ cm y
$T=0.90,\ 1.27,\ 1.56,\ 1.80,\ 2.01,\ 2.20$ s. Con Python se obtiene $r(L,T)=0.992$ y $r(L,T^2)=0.99999$. (a) ¿Por qué $r(L,T)$ no es $1$ si no hay ruido?
(b) ¿Por qué con $T^2$ sí? (c) ¿Qué le recomendarías graficar a alguien que quiere medir $g$?

<details>
<summary>Pista 1</summary>

$r=1$ exige puntos sobre una **recta**. ¿Es $T$ una función lineal de $L$? ¿Y $T^2$?

</details>

<details>
<summary>Solución completa</summary>

(a) $T\propto\sqrt L$ es una curva cóncava; aunque sube siempre, no es una recta, y $r<1$. (b) $T^2=\frac{4\pi^2}{g}L$ es lineal en $L$; el $r$ no llega a $1$
exacto solo por el redondeo de los $T$ a dos decimales. (c) $T^2$ contra $L$: la pendiente es $\frac{4\pi^2}{g}$, y de ahí sale $g$. Linealizar antes de
ajustar es el tema de la [U10](u10-regresion.ipynb).

</details>

## Errores comunes

- **Calcular $r$ sin mirar la nube.** Una curva, un atípico o dos grupos pueden dar un $r$ alto o bajo que no describe nada (los cuatro paneles de la
  sección 3).
- **Leer $r=0$ como "no hay relación".** Solo dice que no hay relación lineal.
- **Leer un $r$ alto como prueba de causa.** Puede ser causa inversa, una confusora o azar.
- **Interpretar la covarianza por su tamaño.** Depende de las unidades; para comparar, $r$.
- **Confundir las dos condicionales de una tabla:** "de los que fueron, cuántos aprobaron" no es "de los que aprobaron, cuántos fueron".
- **Comparar totales de grupos que no son comparables** (Simpson).

## Quiz

```{quiz} U03 · Dos variables y correlación
? Si en un diagrama de dispersión la nube baja hacia la derecha, la covarianza es:
- [x] negativa
- [ ] positiva :: Positiva sería si la nube subiera.
- [ ] cero :: Cero sería sin dirección lineal.
> La mayoría de puntos caen en los cuadrantes donde $(x_i-\bar x)(y_i-\bar y)<0$.

? $s_{xy}=6$, $s_x=2$ y $s_y=5$. ¿Cuánto vale $r$?
= 0.6
> $\frac{6}{2\cdot5}=0.6$.

? Se pasa $x$ de metros a centímetros. El coeficiente $r$:
- [x] no cambia
- [ ] se multiplica por $100$ :: Eso le pasa a la covarianza, no a $r$.
- [ ] cambia de signo :: Solo cambiaría de signo si se multiplicara por un número negativo.
> $r$ no tiene unidades.

? Para $x=-1,\ 0,\ 1$ y $y=x^2$, ¿cuánto vale $r$?
= 0 ~ 0.01
> Los productos de desviaciones son $-\frac13$, $0$ y $\frac13$, que suman $0$. Relación perfecta, pero no lineal.

? En $300$ ciudades, el número de iglesias y el número de bares tienen $r=0.9$. La explicación más probable es:
- [x] una variable confusora, el tamaño de la ciudad
- [ ] las iglesias atraen bares :: No hay razón para eso; busca una tercera variable.
- [ ] es puro azar :: Con $300$ ciudades y $r=0.9$, el azar es muy poco probable.
> Las ciudades grandes tienen más de todo.

? En una tabla, $40$ de $80$ hombres y $30$ de $120$ mujeres usan bici. ¿Qué porcentaje de las mujeres usa bici?
= 25 ~ 1%
> $\frac{30}{120}=25\,\%$, frente al $50\,\%$ de los hombres.
```

## Tarjetas de repaso

<details>
<summary>🃏 Diagrama de dispersión</summary>

Una pareja $(x_i,y_i)$ por punto; explicativa en $x$, respuesta en $y$. Se describe dirección, forma, fuerza y atípicos. Se grafica antes de calcular $r$.

</details>

<details>
<summary>🃏 Covarianza</summary>

$s_{xy}=\frac{1}{n-1}\sum(x_i-\bar x)(y_i-\bar y)=\frac{\sum x_iy_i-n\bar x\bar y}{n-1}$. El signo da la dirección; el tamaño depende de las unidades.
$s_{xx}=s_x^2$.

</details>

<details>
<summary>🃏 Correlación de Pearson</summary>

$r=\frac{s_{xy}}{s_xs_y}$, entre $-1$ y $1$, sin unidades, igual al cambiar unidades (cambia de signo si se invierte una escala). Mide solo asociación
lineal; $r=\pm1$ si todos los puntos están en una recta. Es el coseno del ángulo entre los vectores de desviaciones.

</details>

<details>
<summary>🃏 Causa</summary>

Una correlación puede venir de $x\to y$, de $y\to x$, de una confusora que mueve las dos o del azar. Solo un experimento (cambiar $x$ a propósito) separa
la causa.

</details>

<details>
<summary>🃏 Tablas de contingencia</summary>

Conjuntas (sobre el total), marginales (los bordes), condicionales (sobre una fila o columna). Asociación: comparar condicionales. Simpson: al juntar
grupos, la comparación se puede invertir.

</details>

## Para leer más

- **DeGroot**, *Probability and Statistics*: la covarianza y la correlación de variables aleatorias, en el capítulo de esperanza, con la prueba de $|\rho|\le1$
  por Cauchy-Schwarz. **Ross**, *A First Course in Probability*: lo mismo, en el capítulo de propiedades de la esperanza. Los dos tratan la versión con
  probabilidades, que verás en la U05; la versión con datos de esta unidad es la misma con fracciones en lugar de probabilidades.
- La documentación de NumPy, `numpy.corrcoef`, y la de SciPy, `scipy.stats.pearsonr` y `scipy.stats.spearmanr`.
- Lecturas estándar que no tienes: Devore, *Probabilidad y estadística para ingeniería y ciencias*, la sección de correlación del capítulo de regresión
  lineal simple; Walpole, Myers y Myers, *Probabilidad y estadística para ingeniería y ciencias*, la sección de correlación del capítulo de regresión
  lineal simple. Para la paradoja de Simpson y la causalidad, cualquiera de las dos.
