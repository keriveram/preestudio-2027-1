# Evaluación final · Probabilidad y Estadística

Simulacro en dos partes, con problemas de varios pasos como los de un parcial. Hazlo **con reloj** (calculadora sí, Python no),
con el [formulario](formulario.md) y su tabla de valores críticos a la mano, y sin mirar las soluciones hasta terminar cada parte.
Las soluciones están plegadas debajo de cada problema. Todos los datos son inventados para el ejercicio, salvo donde se dice. Cada parte trae un cronómetro opcional; puedes cambiar su duración para saber si vas justo, sobrado o corto.

- **Parte A** (U01-U06B: datos, probabilidad, variables aleatorias y modelos): 60 minutos, 50 puntos.
- **Parte B** (U07-U10: muestreo, intervalos, pruebas y regresión): 60 minutos, 50 puntos.

**Cómo leer el resultado.** Con 35 o más en una parte, esa parte está lista. Entre 25 y 35, repasa las unidades de los
problemas que fallaste (cada solución dice cuál). Con menos de 25, vuelve a esas unidades y repite sus ejercicios ★★. Si
vas corto de tiempo, prioriza A2, A4, B1 y B4.

---

## Parte A · Datos y probabilidad (50 puntos)

<div class="cronometro" data-minutos="60" data-titulo="Parte A" data-id="probabilidad-A"></div>


**A1 (10 pts).** Diez mediciones del tiempo de caída de una esfera, en segundos:
$0.452,\ 0.447,\ 0.461,\ 0.455,\ 0.449,\ 0.458,\ 0.503,\ 0.451,\ 0.456,\ 0.453$.
(a) Calcula la media, la mediana y la desviación estándar. (b) Un dato parece atípico. ¿Cuál, y cuántas desviaciones estándar de los otros nueve
lo separan de su media? (c) Recalcula la media y $s$ sin él. ¿Qué medida de centro cambió menos, y por qué? (d) ¿Qué tendrías que saber antes de
descartarlo en un informe?

<details>
<summary>Solución</summary>

(a) $\bar x=0.4585$ s, mediana $0.454$ s (promedio del quinto y el sexto ordenados, $0.453$ y $0.455$), $s=0.0162$ s.
(b) El $0.503$. Sin él, $\bar x=0.4536$ y $s=0.0044$: está a $\frac{0.503-0.4536}{0.0044}\approx11$ desviaciones.
(c) $\bar x=0.4536$ s y $s=0.0044$ s: la desviación bajó casi a la cuarta parte. La mediana pasó de $0.454$ a $0.453$, casi nada, porque solo depende
del orden; la media se movió $5$ ms.
(d) Una razón física: un error de anotación, un disparo tardío del cronómetro. Si lo quitas, lo dices en el informe; si no hay razón, se queda y conviene
reportar también la mediana.

*Unidades:* [U02](u02-descriptiva-una-variable.ipynb).

</details>

**A2 (10 pts).** En un experimento, el $2\,\%$ de los eventos registrados son de señal y el resto de fondo. Un filtro marca como "señal" el $95\,\%$ de
los eventos de señal y, por error, el $3\,\%$ de los de fondo. (a) ¿Qué fracción de todos los eventos marca el filtro? (b) Si un evento fue marcado,
¿con qué probabilidad es de señal? (c) Se pasa el evento marcado por un segundo filtro, independiente del primero y con las mismas tasas, y también lo
marca. ¿Cuál es ahora la probabilidad de que sea señal? (d) Explica en una frase por qué (b) da tan bajo a pesar de que el filtro acierta el $95\,\%$.

<details>
<summary>Solución</summary>

(a) Probabilidad total: $0.02\cdot0.95+0.98\cdot0.03=0.0484$.
(b) Bayes: $\frac{0.019}{0.0484}\approx0.39$.
(c) La a posteriori de (b) es la a priori del segundo paso, o directamente $\frac{0.02\cdot0.95^2}{0.02\cdot0.95^2+0.98\cdot0.03^2}\approx0.95$.
(d) Hay $49$ eventos de fondo por cada uno de señal, así que el $3\,\%$ de falsos positivos del fondo pesa más que el $95\,\%$ de aciertos de la señal.

*Unidad:* [U04](u04-probabilidad-bayes.ipynb).

</details>

**A3 (10 pts).** Un contador Geiger registra el fondo a razón de $0.8$ cuentas por segundo, como un proceso de Poisson. (a) ¿Cuál es la probabilidad
de contar exactamente $8$ en $10$ s? ¿Y $12$ o más? (b) ¿Cuál es la probabilidad de esperar más de $2$ s desde una cuenta hasta la siguiente? (c) Con una
fuente puesta se cuentan $400$ en $100$ s, y sin ella $80$ en otros $100$ s. Da la tasa neta de la fuente con su incertidumbre.

<details>
<summary>Pista</summary>

En (c), cada conteo tiene incertidumbre $\sqrt N$, y en una resta las varianzas se suman.

</details>

<details>
<summary>Solución</summary>

(a) $\lambda=8$: $P(X=8)=\frac{e^{-8}8^8}{8!}\approx0.140$, y $P(X\ge12)=1-P(X\le11)\approx0.112$.
(b) El tiempo entre cuentas es exponencial con tasa $0.8$/s: $e^{-0.8\cdot2}=e^{-1.6}\approx0.20$.
(c) $\frac{400-80}{100}=3.2$ cuentas/s, con $\frac{\sqrt{400+80}}{100}\approx0.22$: $(3.2\pm0.2)$ cuentas/s.

*Unidades:* [U06A](u06a-modelos-discretos.ipynb) y [U06B](u06b-modelos-continuos.ipynb).

</details>

**A4 (12 pts).** Las resistencias de un lote son normales con media $100\ \Omega$ y desviación $2\ \Omega$. (a) ¿Qué fracción cae entre $97$ y $103\ \Omega$?
(b) ¿Por debajo de qué valor queda el $95\,\%$ del lote? (c) Se ponen cuatro en serie, escogidas al azar e independientes. ¿Qué media y qué desviación
tiene la resistencia total, y con qué probabilidad pasa de $408\ \Omega$? (d) De una caja de $50$, ¿cuántas esperas fuera del rango de (a)? ¿Con qué
probabilidad hay a lo sumo una fuera?

<details>
<summary>Solución</summary>

(a) $z=\pm1.5$: $\Phi(1.5)-\Phi(-1.5)=2\cdot0.9332-1\approx0.866$.
(b) $100+1.645\cdot2\approx103.3\ \Omega$.
(c) Media $400\ \Omega$; varianza $4\cdot2^2=16$, desviación $4\ \Omega$ (en cuadratura, no $8$). $P(T>408)=P(Z>2)\approx0.023$.
(d) Cada una está fuera con $q=0.134$: binomial con $n=50$, media $50q\approx6.7$. $P(X\le1)=(1-q)^{50}+50q(1-q)^{49}\approx0.007$.

*Unidades:* [U05](u05-variables-aleatorias.ipynb), [U06A](u06a-modelos-discretos.ipynb) y [U06B](u06b-modelos-continuos.ipynb).

</details>

**A5 (8 pts).** Una variable continua tiene densidad $f(x)=c\,x^2$ en $[0,2]$ y cero fuera. (a) Halla $c$ y la acumulada $F(x)$. (b) Calcula la mediana.
(c) Calcula $E[X]$ y $\mathrm{Var}(X)$. (d) ¿Cuánto vale $P(X>1.5)$?

<details>
<summary>Solución</summary>

(a) $\int_0^2cx^2\,dx=\frac{8c}3=1$, así que $c=\frac38$ y $F(x)=\frac{x^3}8$ en $[0,2]$ ($0$ antes y $1$ después).
(b) $\frac{x^3}8=\frac12$: $x=\sqrt[3]4\approx1.587$.
(c) $E[X]=\frac38\int_0^2x^3\,dx=\frac38\cdot4=1.5$; $E[X^2]=\frac38\cdot\frac{32}5=2.4$, así que $\mathrm{Var}(X)=2.4-2.25=0.15$.
(d) $1-F(1.5)=1-\frac{3.375}8\approx0.578$.

*Unidad:* [U05](u05-variables-aleatorias.ipynb).

</details>

---

## Parte B · Inferencia (50 puntos)

<div class="cronometro" data-minutos="60" data-titulo="Parte B" data-id="probabilidad-B"></div>


**B1 (12 pts).** Ocho mediciones de la velocidad del sonido en el aire, en m/s:
$341.2,\ 344.8,\ 339.5,\ 343.1,\ 345.6,\ 340.9,\ 342.7,\ 344.0$.
(a) Calcula $\bar x$, $s$ y el error estándar. (b) Da el intervalo del $95\,\%$ para la media. (c) A la temperatura del laboratorio la teoría predice
$343.4$ m/s. Haz la prueba bilateral al $5\,\%$ y da el valor $p$ aproximado. (d) ¿Cuántas mediciones harían falta para un margen de $\pm0.5$ m/s al $95\,\%$,
tomando $s$ como $\sigma$?

<details>
<summary>Solución</summary>

(a) $\bar x=342.73$ m/s, $s=2.08$ m/s, $\mathrm{se}=\frac{2.08}{\sqrt8}=0.74$ m/s.
(b) $t_{0.975,7}=2.365$: $342.7\pm1.7$ m/s, es decir $[341.0,\ 344.5]$.
(c) $t=\frac{342.73-343.4}{0.74}\approx-0.92$, con $7$ grados de libertad. Como $|t|$ queda muy por debajo de $t_{0.975,7}=2.365$, no se rechaza; el valor exacto es $p\approx0.39$. Los datos son compatibles con
la teoría. Coincide con (b): $343.4$ está dentro del intervalo.
(d) $n=\left(\frac{1.96\cdot2.08}{0.5}\right)^2\approx66.7$, así que $67$.

*Unidades:* [U08](u08-estimacion-intervalos.ipynb) y [U09](u09-pruebas-hipotesis.ipynb).

</details>

**B2 (8 pts).** Un modelo dice que el $10\,\%$ de las partículas de un haz deberían caer en cierta región del detector. De $400$ registradas, $58$
cayeron ahí. (a) Da el intervalo del $95\,\%$ para la proporción. (b) Prueba $H_0:\ p=0.10$ contra $H_1:\ p\ne0.10$. (c) ¿Cuántas partículas harían falta
para estimar la proporción con un margen de $\pm2$ puntos al $95\,\%$, si fuera cercana al $10\,\%$?

<details>
<summary>Solución</summary>

(a) $\hat p=0.145$, error estándar $\sqrt{\frac{0.145\cdot0.855}{400}}=0.0176$: $0.145\pm0.035$, es decir $[0.110,\ 0.180]$.
(b) Con el valor de $H_0$ en el error estándar: $z=\frac{0.145-0.10}{\sqrt{0.09/400}}=\frac{0.045}{0.015}=3.0$, $p\approx0.003$. Se rechaza: el modelo no describe bien esa
región. Coincide con (a), que no contiene el $0.10$.
(c) $n=\frac{1.96^2\cdot0.1\cdot0.9}{0.02^2}\approx864.4$, así que $865$.

*Unidades:* [U08](u08-estimacion-intervalos.ipynb) y [U09](u09-pruebas-hipotesis.ipynb).

</details>

**B3 (10 pts).** Se comparan dos mecanismos para soltar la esfera del problema A1. Con el mecanismo A, $10$ caídas dan $\bar x_A=0.4512$ s y
$s_A=0.0042$ s; con el B, $12$ caídas dan $\bar x_B=0.4478$ s y $s_B=0.0035$ s. (a) Calcula el estadístico de Welch. (b) Con unos $17.6$ grados de libertad,
¿cuál es el valor $p$ bilateral aproximado? ¿Hay evidencia al $5\,\%$ de que los mecanismos difieren? (c) ¿Por qué aquí no sirve una prueba pareada? (d) El
resultado de (b) no permite afirmar que los mecanismos son iguales. Explica por qué y qué harías para decidir.

<details>
<summary>Solución</summary>

(a) $\mathrm{se}=\sqrt{\frac{0.0042^2}{10}+\frac{0.0035^2}{12}}=0.00167$ s y $t=\frac{0.0034}{0.00167}\approx2.04$.
(b) La fila de $19$ grados de libertad de la tabla, la más cercana, da $t_{0.975}=2.093$ y $t_{0.95}=1.729$: $p$ queda entre $0.05$ y $0.10$ (el valor exacto es $0.057$). Al $5\,\%$ no se
rechaza, aunque por poco.
(c) Las caídas de A y de B son distintas, no hay parejas naturales (no es la misma caída medida dos veces).
(d) No rechazar no es aceptar: una diferencia de $3$ ms puede ser real y la prueba no tener potencia para verla. Harían falta más caídas; con el
tamaño de la U09 se puede calcular cuántas para detectar $3$ ms con potencia del $80\,\%$.

*Unidad:* [U09](u09-pruebas-hipotesis.ipynb).

</details>

**B4 (14 pts).** Para medir una resistencia se toman seis puntos de voltaje contra corriente:

| $I$ (mA) | $10$ | $20$ | $30$ | $40$ | $50$ | $60$ |
|---|---|---|---|---|---|---|
| $V$ (V) | $1.03$ | $2.01$ | $3.05$ | $3.98$ | $5.04$ | $6.01$ |

(a) Ajusta la recta $V=a+bI$ por mínimos cuadrados y da $R$ en ohmios. (b) La suma de los residuos al cuadrado es $0.00311\ \text{V}^2$. Calcula $s_e$,
$\mathrm{se}(b)$ y el intervalo del $95\,\%$ para $R$. (c) El error estándar del intercepto es $0.026$ V. ¿Son los datos compatibles con la ley de Ohm
($a=0$)? (d) $R^2=0.9998$. ¿Basta eso para decir que la relación es lineal? ¿Qué mirarías? (e) Con esa resistencia circulan $I=(45.0\pm0.5)$ mA. Calcula
la potencia $P=I^2R$ y su incertidumbre. ¿Qué término domina?

<details>
<summary>Pista</summary>

$\bar I=35$ mA, $S_{xx}=1750\ \text{mA}^2$ y $\sum(I_i-\bar I)(V_i-\bar V)=174.6\ \text{V}\cdot\text{mA}$.

</details>

<details>
<summary>Solución</summary>

(a) $b=\frac{174.6}{1750}=0.09977$ V/mA $=99.77\ \Omega$; $\bar V=3.52$ V y $a=3.52-0.09977\cdot35=0.028$ V.
(b) $s_e=\sqrt{\frac{0.00311}4}=0.0279$ V, $\mathrm{se}(b)=\frac{0.0279}{\sqrt{1750}}=0.00067$ V/mA $=0.67\ \Omega$. Con $t_{0.975,4}=2.776$: $R=(99.8\pm1.9)\ \Omega$.
(c) $0.028\pm2.776\cdot0.026=0.028\pm0.072$ V contiene al $0$: sí, son compatibles.
(d) No: un $R^2$ alto también sale con una curva suave. Hay que mirar el gráfico de residuos; aquí son $+0.004$, $-0.013$, $+0.029$, $-0.039$, $+0.023$, $-0.004$ V,
sin forma clara.
(e) $P=0.045^2\cdot99.8\approx0.202$ W. Relativas: $2\cdot\frac{0.5}{45}=2.2\,\%$ y $\frac{0.67}{99.8}=0.7\,\%$, en cuadratura $2.3\,\%$: $P=(0.202\pm0.005)$ W. Domina la
corriente, por el exponente $2$.

*Unidad:* [U10](u10-regresion.ipynb).

</details>

**B5 (6 pts).** Tres grupos miden $g$ y reportan $(9.79\pm0.02)$, $(9.74\pm0.03)$ y $(9.83\pm0.02)\ \text{m/s}^2$. (a) Calcula la media ponderada y su
incertidumbre interna. (b) Calcula el $\chi^2$ reducido. ¿Qué dice? (c) ¿Qué incertidumbre reportarías?

<details>
<summary>Solución</summary>

(a) Pesos $2500$, $1111$ y $2500$: $\bar x_w=9.797$ y $\sigma_{\text{int}}=\frac1{\sqrt{6111}}=0.013\ \text{m/s}^2$.
(b) $\chi^2=\sum w_i(x_i-\bar x_w)^2\approx6.5$ con $2$ grados de libertad: $\chi^2_{\text{red}}\approx3.2$. Los tres valores se dispersan más de lo que dicen sus
incertidumbres: alguno las subestimó o tiene un sistemático.
(c) La externa: $0.013\sqrt{3.2}\approx0.023$, así que $g=(9.80\pm0.02)\ \text{m/s}^2$.

*Unidad:* [U08](u08-estimacion-intervalos.ipynb).

</details>
