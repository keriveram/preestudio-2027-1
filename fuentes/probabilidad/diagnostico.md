# Mini-diagnóstico: Probabilidad y Estadística

Once preguntas sobre lo que **esta materia** usa desde la primera semana (unos 15 minutos). El resultado te dice qué
repasar y si conviene hacer la página [Antes de empezar](nivelacion.ipynb) completa antes de la [U01](u01-conceptos-variables.ipynb).

```{diagnostico} Mini-diagnóstico de Probabilidad y Estadística
@tema conteo | Conjuntos y conteo (combinaciones) | probabilidad/nivelacion.html#nivel-conteo | U04, U06A
@tema porcentajes | Fracciones, porcentajes y error porcentual | probabilidad/nivelacion.html#nivel-porcentajes | U02, U04 (todo el curso)
@tema sumas | Sumatorias y serie geométrica | probabilidad/nivelacion.html#nivel-sumas | U02, U05, U06A
@tema explog | Exponencial y logaritmo | probabilidad/nivelacion.html#nivel-explog | U06A (Poisson), U06B
@tema integrales | Integrales de densidades | probabilidad/nivelacion.html#nivel-integrales | U05, U06B
@tema graficas | Leer histogramas y gráficas | probabilidad/nivelacion.html#nivel-graficas | U02, U03
@tema promedio | Promedio y desviación estándar del laboratorio | probabilidad/nivelacion.html#nivel-promedio | U02, U07, U08
@nivel 0.85 | Listo para empezar: ve a la U01.
@nivel 0.6 | Repasa los temas marcados en la página Antes de empezar (≈ 1 h) y luego empieza la U01.
@nivel 0 | Haz la página Antes de empezar completa (≈ 3 h) antes de la U01, con los mini-repasos que enlaza.

? [conteo] ¿De cuántas maneras se pueden escoger $3$ resistencias de una caja con $8$ distintas, si no importa el orden?
= 56
> $\binom83=\frac{8\cdot7\cdot6}{3!}=56$.

? [conteo] En un grupo de $40$ estudiantes, $25$ ven Integral, $18$ ven E&M y $10$ ven las dos. ¿Cuántos no ven ninguna de las dos?
= 7
> $|I\cup E|=25+18-10=33$ (los $10$ de la intersección se contaron dos veces), así que $40-33=7$.

? [porcentajes] Mides un período de $2.08$ s y el valor teórico es $2.00$ s. ¿Cuál es el error porcentual?
= 4 ~ 1%
> $\frac{|2.08-2.00|}{2.00}\times100=4\,\%$.

? [porcentajes] El $30\,\%$ de un curso perdió el primer parcial, y de esos, el $40\,\%$ canceló la materia. ¿Qué porcentaje del curso canceló?
= 12 ~ 1%
> El $40\,\%$ del $30\,\%$: $0.4\cdot0.3=0.12$. Los porcentajes de porcentajes se multiplican, no se restan.

? [sumas] Con los datos $x_1,\dots,x_4=2,4,6,8$ y su promedio $\bar x=5$, ¿cuánto vale $\displaystyle\sum_{i=1}^{4}(x_i-\bar x)^2$?
= 20
> $9+1+1+9=20$. Es el numerador de la varianza (U02).

? [sumas] ¿Cuánto vale $\displaystyle\sum_{k=0}^{\infty}\frac{1}{3^k}$?
= 1.5 | 3/2
> Serie geométrica: $\frac{1}{1-1/3}=\frac32$.

? [explog] Una muestra radiactiva decae como $N(t)=N_0e^{-0.1t}$ ($t$ en minutos). ¿En cuántos minutos queda la mitad? (dos decimales)
= 6.93 ~ 1%
> $e^{-0.1t}=\frac12\Rightarrow t=\frac{\ln2}{0.1}\approx6.93$ min.

? [integrales] ¿Cuánto vale $\displaystyle\int_0^\infty 2e^{-2x}\,dx$?
= 1
> $\left[-e^{-2x}\right]_0^\infty=0-(-1)=1$. Por eso $2e^{-2x}$ puede ser una densidad de probabilidad (U06B).

? [integrales] ¿Cuánto vale $\displaystyle\int_0^1 x\cdot 2x\,dx$?
= 2/3 ~ 1%
> $\int_0^12x^2dx=\frac23$. Es la esperanza de una variable con densidad $2x$ en $[0,1]$ (U05).

? [graficas] Un histograma de $50$ tiempos de caída tiene clases de $0.05$ s desde $0.40$ s, con alturas $3,8,15,14,7,3$. ¿Qué fracción de las mediciones es menor que $0.50$ s?
= 0.22 ~ 1%
> Las dos primeras clases ($0.40$-$0.45$ y $0.45$-$0.50$): $\frac{3+8}{50}=0.22$.

? [promedio] Cinco mediciones de un período dan $2.01$, $1.99$, $2.02$, $1.98$ y $2.00$ s. ¿Cuál es su desviación estándar muestral $s$, en segundos? (tres cifras significativas)
= 0.0158 ~ 3%
> $\bar x=2.00$; las desviaciones al cuadrado suman $0.001$; $s=\sqrt{0.001/4}\approx0.0158$ s. Se divide entre $n-1=4$, no entre $5$.
```

El conteo y las integrales son los dos prerrequisitos que más pesan: si fallaste esas preguntas, haz la sección
correspondiente de [Antes de empezar](nivelacion.ipynb) **antes** de la U04 y la U05.
