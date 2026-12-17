# U01 · Conceptos básicos: población, muestra, variables y escalas

**Tiempo estimado:** 1.5 h · **Prerrequisitos:** ninguno más allá de la página [Antes de empezar](nivelacion.ipynb) (sección 2.7, el promedio).
**Al terminar podrás:** distinguir población de muestra y parámetro de estadístico en un problema de física o de encuesta, clasificar cualquier
variable (cualitativa o cuantitativa, discreta o continua), decir en qué escala está medida y qué cuentas tienen sentido con ella, reconocer un
muestreo con sesgo y explicar por qué una variable continua medida con un instrumento de resolución finita se ve discreta.

## La idea · 🟢 NÚCLEO

Antes de calcular cualquier cosa hay que saber **de qué** se habla. Si mides $20$ resistencias de un lote de $10\,000$, ¿tu promedio habla de esas $20$
o del lote? Si anotas el color de las bandas y también el valor en ohmios, ¿puedes promediar los dos? Si un día hace $30\ °$C y otro $15\ °$C, ¿hizo
el doble de calor? Esta unidad es corta y casi sin fórmulas, pero responde esas preguntas, y de esas respuestas depende qué gráfico hacer en la U02,
qué modelo usar en la U06 y qué se puede concluir en la U08.

Dos ideas organizan todo:

1. **Lo que miras no es lo que quieres saber.** Quieres saber algo de una **población** (el lote, todos los estudiantes, todas las mediciones que
   podrías hacer) y solo ves una **muestra**. La estadística es el puente entre las dos.
2. **No todos los datos son números de verdad.** Un código de colores, un estrato o una temperatura en Celsius se escriben con números, pero no
   todas las operaciones tienen sentido con ellos. La **escala** de la variable dice cuáles sí.

## 1. Población, muestra, parámetro y estadístico · 🟢 NÚCLEO

- La **población** es el conjunto completo de individuos (personas, objetos, mediciones) sobre el que se quiere concluir.
- La **muestra** es la parte de la población que de verdad se observa.
- Un **parámetro** es un número que describe la población: la resistencia media del lote, la fracción de estudiantes que trabaja. Se escribe con
  letras griegas: $\mu$ (media), $\sigma$ (desviación estándar), $p$ (proporción). Casi nunca se conoce.
- Un **estadístico** es un número calculado con la muestra: el promedio de tus $20$ resistencias, la fracción de encuestados que trabaja. Se
  escribe con letras latinas o con "gorro": $\bar x$, $s$, $\hat p$. Siempre se conoce, pero **cambia de muestra en muestra**.

El trabajo de la U07 a la U10 es usar el estadístico para decir algo del parámetro, con una incertidumbre honesta.

**En física, la población suele ser hipotética.** Cuando mides cinco veces el período de un péndulo, no hay un "lote" de períodos guardado en
alguna parte. La población es **el conjunto de todas las mediciones que podrías hacer** con ese montaje y ese procedimiento, y su media $\mu$ es
el valor al que se acercaría el promedio si midieras infinitas veces. Tus cinco mediciones son una muestra de esa población imaginaria. Por eso
en el laboratorio se reporta $\bar x\pm\frac{s}{\sqrt n}$: es una afirmación sobre $\mu$, no sobre tus cinco números.

**Ejemplo (la encuesta).** La Facultad de Ciencias tiene unos $2000$ estudiantes de pregrado. Se encuesta a $120$ escogidos al azar y $42$ dicen
que trabajan.

| | En el ejemplo |
|---|---|
| Población | los ~$2000$ estudiantes de pregrado de la Facultad |
| Muestra | los $120$ encuestados |
| Variable | "¿trabaja?" (sí o no) |
| Parámetro | la fracción $p$ de **todos** los estudiantes que trabaja (desconocida) |
| Estadístico | $\hat p=\frac{42}{120}=0.35$ |

Si se repitiera la encuesta con otros $120$, $\hat p$ saldría distinto, por ejemplo $0.31$ o $0.38$; $p$ seguiría siendo el mismo.

## Simulación: el parámetro está quieto, el estadístico se mueve

Un lote **simulado** de $10\,000$ resistencias de $1000\ \Omega$ nominales, con una dispersión típica de $20\ \Omega$ (no son datos reales). Como es una
simulación, aquí sí conocemos el parámetro $\mu$, que en la vida real no veríamos. **Izquierda:** el lote entero (gris), tu muestra (rayas naranjas)
y las líneas de $\mu$ y $\bar x$. **Derecha:** los promedios de $300$ muestras distintas del mismo tamaño $n$; el punto rojo es la tuya. Cambia el número
de muestra: $\bar x$ se mueve y $\mu$ no. Sube $n$: los promedios se juntan alrededor de $\mu$.

```{code-cell}
:tags: [hide-input]
lote = np.random.default_rng(2027).normal(1000, 20, size=10_000)
mu_lote = lote.mean()

def dibujar_muestra(n=10, muestra=2):
    x = np.random.default_rng(muestra).choice(lote, size=n, replace=False)
    rng_rep = np.random.default_rng(12345)
    medias = np.array([rng_rep.choice(lote, size=n, replace=False).mean() for _ in range(300)])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.8))
    a1.hist(lote, bins=60, range=(920, 1080), density=True, color="0.75", label="lote (población)")
    a1.plot(x, np.full(n, 0.0005), "|", color="C1", ms=18, mew=1.5, label=f"tu muestra (n = {n})")
    a1.axvline(mu_lote, color="k", lw=2, label=f"μ = {mu_lote:.1f} Ω (parámetro)")
    a1.axvline(x.mean(), color="C3", lw=2, ls="--", label=f"x̄ = {x.mean():.1f} Ω (estadístico)")
    a1.set_xlim(920, 1080); a1.set_xlabel("resistencia (Ω)"); a1.set_ylabel("densidad (1/Ω)")
    a1.legend(fontsize=8, loc="upper left")
    a2.hist(medias, bins=30, range=(960, 1040), color="C0", alpha=0.7, edgecolor="white")
    a2.axvline(mu_lote, color="k", lw=2)
    a2.plot([x.mean()], [1], "o", color="C3", ms=9)
    a2.set_xlim(960, 1040); a2.set_xlabel("promedio x̄ de una muestra (Ω)"); a2.set_ylabel("número de muestras")
    a2.set_title(f"300 muestras de tamaño {n}: los x̄ se dispersan unos {medias.std():.1f} Ω", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_muestra()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_muestra, n=IntSlider(min=2, max=200, step=1, value=10, description="n"),
         muestra=IntSlider(min=1, max=50, step=1, value=2, description="muestra n.º"));
```

Lo que muestra el panel derecho tiene nombre: es la **distribución muestral** de $\bar x$, el tema de la [U07](u07-muestreo-tcl.ipynb). Allí se demuestra
que su dispersión es $\frac{\sigma}{\sqrt n}$: con $\sigma=20\ \Omega$, unos $6.3\ \Omega$ para $n=10$ y $2\ \Omega$ para $n=100$. Compruébalo con los deslizadores.

## 2. Tipos de variables · 🟢 NÚCLEO

Una **variable** es una característica que se observa en cada individuo. Hay dos grandes tipos, cada uno con dos subtipos:

- **Cualitativa (o categórica):** el valor es una categoría.
  - **Nominal:** las categorías no tienen orden. Color de un cable, carrera, tipo de partícula detectada.
  - **Ordinal:** las categorías tienen un orden natural, pero la "distancia" entre ellas no está definida. Estrato socioeconómico, nivel de
    satisfacción (malo, regular, bueno), clasificación de un sismo por daños.
- **Cuantitativa (o numérica):** el valor es una cantidad, normalmente con unidades.
  - **Discreta:** toma valores separados que se pueden contar, casi siempre enteros. Número de cuentas de un detector en un minuto, número de
    estudiantes que llegan tarde.
  - **Continua:** puede tomar cualquier valor en un intervalo. Longitud, tiempo, voltaje, temperatura.

**La trampa de los números que son etiquetas.** Que algo se escriba con dígitos no lo hace cuantitativo. El número de cédula, el código de una
materia (2016682), el número de una práctica de laboratorio o el código de colores de una resistencia son **nominales**: promediarlos no
significa nada. La prueba es preguntarse si tiene sentido decir "el doble" o "la diferencia".

**Ejemplo.** En un informe de laboratorio se anotan, para cada resistencia: su código de colores (nominal), si quedó "dentro", "en el límite" o
"fuera" de tolerancia (ordinal), cuántos ensayos se hicieron (cuantitativa discreta) y su valor medido en ohmios (cuantitativa continua).

## 3. Escalas de medición · 🟢 NÚCLEO

Las variables también se clasifican por la **escala** en que se miden, que dice qué operaciones tienen sentido. Son cuatro, de menos a más
información:

| Escala | Qué se puede decir | Ejemplo | Medidas que tienen sentido |
|---|---|---|---|
| **Nominal** | igual o distinto | color, carrera, tipo de partícula | moda, frecuencias |
| **Ordinal** | además, mayor o menor | estrato, "bueno/regular/malo" | además, mediana y cuartiles |
| **De intervalo** | además, diferencias | temperatura en °C, fecha (año) | además, media y desviación estándar |
| **De razón** | además, cocientes ("el doble") | longitud, masa, tiempo, temperatura en K | todo, incluido el coeficiente de variación $s/\bar x$ |

La diferencia entre **intervalo** y **razón** es el **cero**. En una escala de razón el cero significa "nada de la cantidad": $0$ m es ninguna
longitud, $0$ K es ninguna energía térmica. En una de intervalo el cero es una convención: $0\ °$C es el punto de fusión del agua, no "nada de
temperatura", y el año $0$ no es el comienzo del tiempo. Por eso:

- **Diferencias, sí.** Pasar de $15\ °$C a $30\ °$C es subir $15$ grados, igual que pasar de $0\ °$C a $15\ °$C.
- **Cocientes, no.** $30\ °$C no es "el doble de calor" que $15\ °$C. En kelvin son $303.15$ K y $288.15$ K: un $5\,\%$ más de temperatura absoluta.

**Ejemplo (por qué importa).** El estrato de diez estudiantes es $1,2,2,2,3,3,3,3,4,6$. La moda ($3$) y la mediana ($3$) tienen sentido. La media,
$2.9$, se puede calcular pero es dudosa: supone que la distancia entre el estrato $1$ y el $2$ es igual a la que hay entre el $5$ y el $6$, y nada
lo garantiza. En el parcial, la respuesta esperada es "con datos ordinales se reporta la mediana".

## 4. Cómo se obtienen los datos: muestreo y diseño · 🔵 PROFUNDIZACIÓN

Un estadístico solo dice algo de la población si la muestra la **representa**. La forma más sencilla de lograrlo es el **muestreo aleatorio
simple**: cada subconjunto de tamaño $n$ tiene la misma probabilidad de salir, como sacar papelitos de una bolsa o usar
`rng.choice(poblacion, n, replace=False)`. Hay otras formas:

- **Sistemático:** uno de cada $k$ en una lista (cada décima resistencia de la línea). Sirve si la lista no tiene un patrón que se repita cada
  $k$.
- **Estratificado:** se divide la población en grupos (estratos) y se muestrea en cada uno en proporción a su tamaño. Si un lote sale de tres
  máquinas, se toman resistencias de las tres.
- **Por conveniencia:** los que estén a mano. Es el más común y el más peligroso.

Una muestra tiene **sesgo** cuando la forma de escogerla favorece a una parte de la población. Ejemplos: encuestar sobre transporte solo a la salida
de una estación de TransMilenio; medir solo las primeras resistencias de la mañana, cuando la máquina está fría; preguntar por internet sobre el
acceso a internet. Un sesgo **no se arregla con más datos**: una muestra de $10\,000$ sesgada sigue sesgada.

También importa cómo se generan los datos. En un **estudio observacional** se mira lo que ya pasa (¿los que estudian más horas sacan mejores
notas?). En un **experimento** se controla una variable y se mide el efecto (cambiar la longitud del péndulo y medir el período). Solo el
experimento, con asignación aleatoria cuando hay individuos de por medio, permite hablar de causa y efecto; la [U03](u03-dos-variables-correlacion.ipynb)
vuelve a esto con "correlación no es causalidad".

## 5. Variables continuas medidas con resolución finita · 🔵 PROFUNDIZACIÓN

El tiempo es continuo, pero un cronómetro de resolución $0.01$ s solo puede anotar $0.45$, $0.46$, $0.47$…: en los datos, una variable continua se
ve **discreta**. En la práctica esto no cambia su clasificación (sigue siendo continua), pero tiene dos consecuencias:

1. **Aparecen valores repetidos** y "huecos" entre ellos. Si la dispersión real de los datos es mucho mayor que la resolución, no importa; si es
   comparable, el histograma se vuelve un peine y hay que escoger las clases con cuidado (U02).
2. **Hay un error de lectura** que no desaparece al repetir: redondear a la resolución $\Delta$ equivale a sumar un error que está repartido de
   manera uniforme entre $-\frac\Delta2$ y $\frac\Delta2$. Su desviación estándar es $\frac{\Delta}{\sqrt{12}}\approx0.29\,\Delta$ (se calcula en la
   [U06B](u06b-modelos-continuos.ipynb)). Esa es una de las incertidumbres "de instrumento" que se usan en los laboratorios.

La figura simula $300$ tiempos de caída con valor medio $0.452$ s y dispersión $0.006$ s. **Izquierda:** los tiempos "verdaderos". **Derecha:** los
mismos tiempos anotados con un cronómetro de resolución $0.01$ s, en clases finas de $0.002$ s: solo quedan cuatro valores distintos.

```{code-cell}
:tags: [hide-input]
t_real = np.random.default_rng(3).normal(0.452, 0.006, size=300)
t_anotado = np.round(t_real, 2)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
clases = np.arange(0.425, 0.4801, 0.002)
a1.hist(t_real, bins=clases, color="C0", edgecolor="white")
a1.set_title("tiempos verdaderos (continuos)", fontsize=10)
a2.hist(t_anotado, bins=clases, color="C1", edgecolor="white")
a2.set_title(f"anotados a 0.01 s: {len(np.unique(t_anotado))} valores distintos", fontsize=10)
for a in (a1, a2):
    a.set_xlabel("tiempo de caída (s)"); a.set_xlim(0.425, 0.480)
a1.set_ylabel("número de mediciones")
plt.tight_layout(); plt.show()
```

## Ejercicios

**1 ★.** Clasifica cada variable como cualitativa (nominal u ordinal) o cuantitativa (discreta o continua), y di su escala: (a) número de cuentas
de un contador Geiger en un minuto; (b) color del cable de una punta de prueba; (c) temperatura del laboratorio en °C; (d) calificación de un
informe como "excelente", "bueno" o "insuficiente"; (e) longitud de un péndulo; (f) número de cédula; (g) año de ingreso a la universidad;
(h) estrato socioeconómico.

<details>
<summary>Pista 1</summary>

Para cada una pregunta: ¿es una categoría o una cantidad? Si es una cantidad, ¿se cuenta o se mide? Y para la escala: ¿tiene sentido "el
doble"? ¿El cero significa "nada"?

</details>

<details>
<summary>Pista 2</summary>

(f) y (g) se escriben con números. Para (f), ¿qué significaría el promedio de dos cédulas? Para (g), ¿qué significa el año $0$?

</details>

<details>
<summary>Solución completa</summary>

(a) Cuantitativa discreta, razón ($0$ cuentas es ninguna). (b) Cualitativa nominal. (c) Cuantitativa continua, de intervalo. (d) Cualitativa ordinal.
(e) Cuantitativa continua, de razón. (f) Cualitativa nominal: es una etiqueta. (g) Cuantitativa, de intervalo: la diferencia entre dos años sí tiene
sentido, pero el año $0$ es una convención; como se anota en años enteros, se trata como discreta. (h) Cualitativa ordinal.

</details>

**2 ★.** Para estudiar cuántas horas a la semana estudian los estudiantes de Física de la UNAL, se pregunta a $60$ de ellos, escogidos al azar
de la lista de matriculados, y el promedio sale $18.5$ h. Identifica la población, la muestra, la variable, el parámetro y el estadístico.

<details>
<summary>Pista 1</summary>

El parámetro es lo que de verdad se quiere saber y no se conoce; el estadístico es el número que salió de la encuesta.

</details>

<details>
<summary>Solución completa</summary>

Población: todos los estudiantes de Física matriculados. Muestra: los $60$ encuestados. Variable: horas de estudio por semana (cuantitativa
continua, razón). Parámetro: la media $\mu$ de horas de estudio de **todos** los estudiantes de Física. Estadístico: $\bar x=18.5$ h.

</details>

**3 ★ ⏭️** *(repite la sección 2).* Clasifica: (a) el número de la práctica de laboratorio (1 a 12); (b) el voltaje leído en un multímetro; (c) si
un circuito "funciona" o "no funciona"; (d) el número de resistencias defectuosas en una caja de $50$.

<details>
<summary>Solución completa</summary>

(a) Nominal: es una etiqueta, aunque tenga orden de calendario (si importa el orden en que se hicieron, se puede tratar como ordinal). (b)
Cuantitativa continua, de razón. (c) Cualitativa nominal, con dos categorías (variable **dicotómica**, la base de la binomial de la U06A). (d)
Cuantitativa discreta, de razón.

</details>

**4 ★★.** ¿Cuáles de estas frases tienen sentido? Explica con la escala de cada variable. (a) "Hoy, a $30\ °$C, hace el doble de calor que ayer, a
$15\ °$C". (b) "La mediana del estrato de los encuestados es $3$". (c) "El promedio de los números de cédula del curso es $1\,023\,456\,789$". (d) "La
resistencia $A$ es tres veces la $B$". (e) "Del 2020 al 2026 pasaron tantos años como del 2014 al 2020".

<details>
<summary>Pista 1</summary>

Un cociente ("el doble", "tres veces") solo tiene sentido en escala de razón; una diferencia, desde la de intervalo; una mediana, desde la ordinal.

</details>

<details>
<summary>Solución completa</summary>

(a) No: la temperatura en °C es de intervalo. En kelvin, $303.15/288.15=1.05$, un $5\,\%$ más. (b) Sí: el estrato es ordinal y la mediana solo usa el
orden. (c) No: la cédula es nominal; ese número no describe nada. (d) Sí: la resistencia es de razón. (e) Sí: los años están en escala de intervalo y
las diferencias tienen sentido ($6$ y $6$).

</details>

**5 ★★ (el coeficiente de variación).** El coeficiente de variación $CV=\frac{s}{\bar x}$ mide la dispersión relativa. Tres días el laboratorio está a $10$, $20$ y
$30\ °$C. (a) Calcula $\bar x$, $s$ y $CV$ en °C. (b) Repite en kelvin. (c) ¿Cuál tiene sentido y por qué?

<details>
<summary>Pista 1</summary>

Al pasar a kelvin se suma $273.15$ a cada dato: ¿qué le pasa a $\bar x$ y qué le pasa a $s$?

</details>

<details>
<summary>Solución completa</summary>

(a) $\bar x=20\ °$C y $s=\sqrt{\frac{100+0+100}{2}}=10\ °$C, $CV=0.5$. (b) $\bar x=293.15$ K y $s=10$ K (sumar una constante no cambia la dispersión), $CV=0.034$. (c) Solo el de
kelvin: el $CV$ es un cociente y necesita un cero verdadero. En °C, cambiar el cero de la escala cambia el $CV$ a voluntad. La dispersión real es de
un $3.4\,\%$, no de un $50\,\%$.

</details>

**6 ★★ (detecta el sesgo).** Para cada plan, di si la muestra tiene sesgo y en qué sentido. (a) Para saber cuánto tarda en promedio un estudiante en
llegar a la UNAL, se pregunta a los que están en la entrada de la calle 26 a las $7$ a.m. (b) Para estimar la resistencia media de un lote, se miden
las $30$ de la parte de arriba de la caja. (c) Para estimar el período de un péndulo, se descartan las mediciones "raras" antes de promediar.

<details>
<summary>Pista 1</summary>

Pregúntate quién o qué tiene más probabilidad de quedar en la muestra y si eso se relaciona con la variable que se mide.

</details>

<details>
<summary>Pista 2</summary>

En (c) no se escoge a quién medir, sino qué datos se quedan. ¿Quién decide qué es "raro", y antes o después de ver el valor?

</details>

<details>
<summary>Solución completa</summary>

(a) Sí: solo entran los que usan esa entrada y llegan a esa hora; quedan fuera los que llegan por otras porterías y los de clases de la tarde. Si
los de la 26 vienen de más lejos, el promedio sale alto. (b) Puede tenerlo: si las de arriba son las últimas fabricadas y la máquina se fue
desajustando, no representan el lote. Si la caja se llenó revuelta, no. (c) Sí, si el criterio de "raro" se decide mirando los datos: se tiende a
quitar los que no gustan y la dispersión sale menor de lo real. Un dato se descarta solo con una razón física anotada (se soltó mal, se tocó el
hilo), no por su valor.

</details>

**7 ★★ (muestreo estratificado).** Un lote de $2000$ resistencias viene de tres máquinas: la $A$ hizo el $50\,\%$, la $B$ el $30\,\%$ y la $C$ el $20\,\%$. Quieres
medir $40$. (a) ¿Cuántas tomas de cada máquina en un muestreo estratificado proporcional? (b) ¿Qué ventaja tiene sobre tomar $40$ al azar del lote
revuelto, si las máquinas tienen medias distintas?

<details>
<summary>Pista 1</summary>

Reparte las $40$ con los mismos porcentajes del lote.

</details>

<details>
<summary>Solución completa</summary>

(a) $20$, $12$ y $8$. (b) Con $40$ al azar, por mala suerte podrían salir, por ejemplo, $26$ de la $A$ y solo $4$ de la $C$, y el promedio se correría hacia la
media de la $A$. El estratificado fija la proporción correcta y quita esa fuente de variación: el promedio varía menos de muestra en muestra.

</details>

**8 ★★ (la resolución del cronómetro).** Mides tiempos de caída con un cronómetro de resolución $0.01$ s, y la dispersión de tus datos (sobre todo por
tu tiempo de reacción) es $s\approx0.05$ s. (a) Calcula la desviación del error de lectura, $\frac{\Delta}{\sqrt{12}}$. (b) ¿Cuál de las dos incertidumbres
domina? (c) ¿Ganarías algo con un cronómetro de $0.001$ s?

<details>
<summary>Pista 1</summary>

Compara los dos números: el error de lectura y la dispersión por reacción.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{0.01}{\sqrt{12}}=0.0029$ s. (b) La de reacción, unas $17$ veces mayor. Como las incertidumbres independientes se combinan en cuadratura (U10),
$\sqrt{0.05^2+0.0029^2}=0.0501$ s: la de lectura casi no aporta. (c) No: lo que hay que mejorar es el tiempo de reacción, por ejemplo con una
fotocompuerta.

</details>

**9 ★★★ (el estadístico se mueve).** En la simulación de la sección 1, la población tiene $\sigma=20\ \Omega$. (a) Para $n=5$, $n=20$ y $n=80$, lee en el
panel derecho cuánto se dispersan los promedios. (b) Compara con $\frac{\sigma}{\sqrt n}$. (c) ¿Cuántas resistencias habría que medir para que los
promedios se dispersen solo $1\ \Omega$?

<details>
<summary>Pista 1</summary>

El título del panel derecho da la dispersión de los $300$ promedios para el $n$ que escojas.

</details>

<details>
<summary>Pista 2</summary>

(c) Despeja $n$ de $\frac{\sigma}{\sqrt n}=1$.

</details>

<details>
<summary>Solución completa</summary>

(a) Salen alrededor de $9$, $4.5$ y $2.2\ \Omega$ (varía un poco con la simulación). (b) $\frac{20}{\sqrt5}=8.9$, $\frac{20}{\sqrt{20}}=4.5$ y $\frac{20}{\sqrt{80}}=2.2\ \Omega$:
coinciden. Cuadruplicar $n$ reduce la dispersión a la mitad. (c) $n=\left(\frac{20}{1}\right)^2=400$. Mejorar la precisión cuesta caro: diez veces mejor
pide cien veces más datos. La demostración está en la [U07](u07-muestreo-tcl.ipynb).

</details>

**10 ★★ (tipo parcial).** Un grupo de laboratorio reporta: "Se midieron $8$ resistencias de carbón compradas en la misma tienda. Para cada una se
anotó el código de colores, la tolerancia marcada (oro $5\,\%$ o plata $10\,\%$), el valor medido con el óhmetro y si quedó dentro de la tolerancia
(sí o no). El $25\,\%$ quedó fuera". (a) Clasifica las cuatro variables. (b) ¿Cuál es la población de interés y cuál la muestra? (c) ¿Es el
$25\,\%$ un parámetro o un estadístico? (d) ¿Se puede concluir que una de cada cuatro resistencias de esa tienda está fuera de tolerancia?

<details>
<summary>Pista 1</summary>

La tolerancia "oro" o "plata" es una categoría, aunque cada una lleve un porcentaje asociado.

</details>

<details>
<summary>Pista 2</summary>

(d) Piensa en el tamaño de la muestra y en cómo se escogió.

</details>

<details>
<summary>Solución completa</summary>

(a) Código de colores: nominal. Tolerancia: cualitativa; se puede ver como ordinal (la de plata es más laxa). Valor medido: cuantitativa continua,
razón. Dentro de tolerancia: nominal dicotómica. (b) Población: las resistencias de carbón que vende esa tienda (o las de ese fabricante). Muestra:
las $8$ medidas. (c) Estadístico: $\hat p=\frac28$. (d) No con seguridad: con $8$ datos, $\hat p$ varía mucho de muestra en muestra (en la U08 vas a
ver que el intervalo de confianza para la proporción, con $n=8$, va desde pocas unidades de porcentaje hasta más de la mitad), y si las $8$ salieron del mismo paquete pueden no representar a la
tienda.

</details>

## Errores comunes

- **Confundir el parámetro con el estadístico.** $\bar x$ es tu número; $\mu$ es el de la población. Decir "la media de la población es $18.5$ h" a
  partir de una encuesta es afirmar más de lo que se sabe.
- **Promediar etiquetas.** Cédulas, códigos de materia o números de práctica son nominales, aunque se escriban con dígitos.
- **Hacer cocientes con temperaturas en °C.** Para "el doble" o para un coeficiente de variación hay que pasar a kelvin.
- **Creer que más datos arreglan un sesgo.** Una muestra grande y sesgada da un resultado muy preciso y equivocado.
- **Llamar discreta a una variable continua** solo porque el instrumento redondea. Sigue siendo continua; lo que aparece es un error de lectura.

## Quiz

```{quiz} U01 · Conceptos básicos
? En una encuesta a $200$ bogotanos, el $48\,\%$ dice usar la bici al menos una vez por semana. Ese $48\,\%$ es:
- [x] un estadístico
- [ ] un parámetro :: El parámetro sería la proporción en **todos** los bogotanos, que no se conoce.
- [ ] la población :: La población son las personas, no un número.
> Se calculó con la muestra.

? El número de la cédula de un estudiante es una variable:
- [x] cualitativa nominal
- [ ] cuantitativa discreta :: Se escribe con dígitos, pero promediarla no significa nada.
- [ ] cuantitativa continua
- [ ] cualitativa ordinal :: Un número de cédula menor no es "menos" de nada.
> Es una etiqueta.

? ¿En qué escala está la temperatura medida en kelvin?
- [x] de razón
- [ ] de intervalo :: Esa es la de los grados Celsius; en kelvin el cero es absoluto.
- [ ] ordinal
> $0$ K significa ninguna energía térmica, así que "el doble" tiene sentido.

? Pasar de $20\ °$C a $40\ °$C multiplica la temperatura absoluta por: (tres decimales)
= 1.068 ~ 0.5%
> $\frac{313.15}{293.15}\approx1.068$: un $7\,\%$ más, no el doble.

? Con datos ordinales (por ejemplo, el estrato), la medida de centro más adecuada es:
- [x] la mediana
- [ ] la media :: Supone distancias iguales entre categorías, que nada garantiza.
- [ ] el coeficiente de variación :: Necesita escala de razón.
> La mediana solo usa el orden.

? Un cronómetro tiene resolución $\Delta=0.1$ s. ¿Cuánto vale la desviación estándar de su error de lectura, $\Delta/\sqrt{12}$, en segundos? (tres decimales)
= 0.029 ~ 3%
> $0.1/3.464\approx0.029$ s.
```

## Tarjetas de repaso

<details>
<summary>🃏 Población y muestra</summary>

Población: todo el conjunto de interés (en física, a menudo todas las mediciones posibles). Muestra: lo que se observa. Parámetro ($\mu$, $\sigma$, $p$):
de la población, desconocido, fijo. Estadístico ($\bar x$, $s$, $\hat p$): de la muestra, conocido, cambia de muestra en muestra.

</details>

<details>
<summary>🃏 Tipos de variables</summary>

Cualitativa: nominal (sin orden) u ordinal (con orden). Cuantitativa: discreta (se cuenta) o continua (se mide). Los números que son etiquetas
(cédula, código) son nominales.

</details>

<details>
<summary>🃏 Escalas</summary>

Nominal ($=$): moda. Ordinal ($<$): mediana. Intervalo ($-$): media, $s$. Razón ($\div$, cero verdadero): además, $CV=s/\bar x$. °C es de intervalo; K, m, s, kg son de razón.

</details>

<details>
<summary>🃏 Muestreo</summary>

Aleatorio simple, sistemático, estratificado, por conveniencia. Sesgo: la forma de escoger favorece a una parte; no se arregla con más datos.
Observacional frente a experimento: solo el experimento permite hablar de causa.

</details>

<details>
<summary>🃏 Resolución</summary>

Un instrumento de resolución $\Delta$ hace que una variable continua se vea discreta y añade un error de lectura uniforme con desviación $\Delta/\sqrt{12}\approx0.29\Delta$.

</details>

## Para leer más

- **DeGroot**, *Probability and Statistics*: la introducción a la inferencia estadística (qué es un parámetro, qué es un estadístico), al comienzo de la
  parte de estadística. **Ross**, *A First Course in Probability*, empieza directamente en el conteo (la U04) y no trata esta unidad.
- La documentación de NumPy, `numpy.random.Generator.choice` (muestreo con y sin reemplazo).
- Lecturas estándar que no tienes: Walpole, Myers y Myers, *Probabilidad y estadística para ingeniería y ciencias*, el primer capítulo (población, muestra,
  tipos de datos, muestreo); Devore, *Probabilidad y estadística para ingeniería y ciencias*, el primer capítulo. Cualquiera de los dos suele estar en la
  biblioteca de la U.
