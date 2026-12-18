# Referencias · Probabilidad y Estadística

Libros de uso común en estos cursos, más las lecturas estándar del curso que conviene conocer de nombre. Las secciones se nombran
por su tema (los números cambian entre ediciones y traducciones).

## Cómo usar cada libro

- **Ross, *A First Course in Probability*.** Es un libro de probabilidad: conteo, probabilidad condicional, variables
  aleatorias, modelos y teoremas límite. Es el mejor de esta lista para U04-U07, con ejercicios que van de fáciles a muy
  difíciles. No trae estadística descriptiva ni inferencia, así que no sirve para U01-U03 ni para U08-U10.
- **DeGroot, *Probability and Statistics*.** Cubre la probabilidad de U04-U07 con menos ejercicios que Ross, y además
  la inferencia: distribuciones muestrales, estimación, intervalos, pruebas y regresión. Es la referencia principal
  de U07-U10, y tiene **manual de soluciones**, útil para practicar con respuestas.
- **Informes de un laboratorio de Mediciones Electromagnéticas.** Las prácticas 5, 7 y 9 aparecen en U08, U09 y U10 como
  ejemplos de media ponderada, $\chi^2$ reducido, regresión ponderada y errores sistemáticos. Si tienes informes de
  laboratorio propios, releerlos después de esas unidades es buen repaso.
- **Documentación de NumPy y SciPy** (`numpy.random`, `scipy.stats`, `numpy.polyfit`, `scipy.optimize.curve_fit`).
  Cada distribución de `scipy.stats` tiene `.pmf` o `.pdf`, `.cdf`, `.sf`, `.ppf`, `.mean` y `.var`: con eso compruebas
  cualquier tabla.
- **Para reportar incertidumbres:** la *Guía para la expresión de la incertidumbre de medida* (GUM) del BIPM, gratuita
  en su sitio. Define las incertidumbres tipo A y tipo B (U08) y la ley de propagación (U10).
- **Otras lecturas estándar:** Walpole, Myers y Myers, y Devore (los dos se llaman *Probabilidad y estadística
  para ingeniería y ciencias*). Son los textos típicos de un primer curso como este y cubren las diez unidades, con
  la estadística descriptiva que no traen Ross ni DeGroot. Suelen estar en la biblioteca de la U.

## Por unidad

| Unidad | Ross | DeGroot | Otros |
|---|---|---|---|
| [U01](u01-conceptos-variables.ipynb) Conceptos y variables | — | Introducción a la inferencia: parámetro y estadístico | Walpole o Devore: primer capítulo |
| [U02](u02-descriptiva-una-variable.ipynb) Datos de una variable | — | — | Walpole o Devore: medidas de posición y variabilidad; NumPy: `numpy.percentile` |
| [U03](u03-dos-variables-correlacion.ipynb) Dos variables | Propiedades de la esperanza: covarianza y correlación | Esperanza: covarianza, correlación, Cauchy-Schwarz | Walpole o Devore: correlación |
| [U04](u04-probabilidad-bayes.ipynb) Probabilidad y Bayes | Análisis combinatorio; axiomas; probabilidad condicional e independencia | Introducción a la probabilidad; probabilidad condicional | Diapositivas 2015178: conteo |
| [U05](u05-variables-aleatorias.ipynb) Variables aleatorias | Variables aleatorias; variables continuas; propiedades de la esperanza | Variables aleatorias y distribuciones; esperanza | SciPy: `scipy.integrate.quad` |
| [U06A](u06a-modelos-discretos.ipynb) Modelos discretos | Variables discretas: binomial, Poisson, geométrica, hipergeométrica | Distribuciones especiales | SciPy: `binom`, `poisson`, `hypergeom`, `geom` |
| [U06B](u06b-modelos-continuos.ipynb) Modelos continuos | Variables continuas: uniforme, normal, exponencial; variables conjuntas | Distribuciones especiales: normal, exponencial, gamma | SciPy: `norm`, `expon` |
| [U07](u07-muestreo-tcl.ipynb) Muestreo y TCL | Teoremas límite: Chebyshev, ley de los grandes números, TCL | Grandes muestras; distribuciones muestrales ($\chi^2$, $t$) | SciPy: `chi2`, `t` |
| [U08](u08-estimacion-intervalos.ipynb) Estimación e intervalos | — | Estimación; intervalos de confianza | GUM: tipo A y tipo B; práctica 7 |
| [U09](u09-pruebas-hipotesis.ipynb) Pruebas de hipótesis | — | Pruebas de hipótesis: errores, potencia, prueba $t$ | SciPy: `ttest_1samp`, `ttest_ind`, `ttest_rel`; práctica 9 |
| [U10](u10-regresion.ipynb) Regresión | — | Mínimos cuadrados; regresión lineal | GUM: propagación; SciPy: `linregress`, `curve_fit`; prácticas 5 y 9 |

## Si quieres más ejercicios de un tema

- **Conteo y Bayes (U04).** Es donde más se equivoca la gente. En Ross, antes de calcular, pregúntate siempre si importa
  el orden y si hay reemplazo. Para Bayes, dibuja el árbol o una tabla con $1000$ casos imaginarios.
- **Modelos (U06A-U06B).** Ross trae muchos problemas de "¿qué distribución es?". Antes de usar una fórmula, di en voz
  alta qué se cuenta o qué se mide y bajo qué supuestos (intentos independientes, tasa constante).
- **Intervalos y pruebas (U08-U09).** En DeGroot, con su manual, practica escoger entre $z$ y $t$ y entre una y dos
  muestras. Luego repite los ejercicios con `scipy.stats` y compara: la tabla y el programa deben dar lo mismo.
- **Regresión y propagación (U10).** Toma los datos de cualquiera de tus informes de laboratorio, ajusta la recta con
  `linregress`, mira los residuos y propaga la incertidumbre de la pendiente a la constante que buscabas. Es el
  ejercicio que más se parece a lo que harás en los laboratorios siguientes.

## Sobre los ejercicios

Los ejercicios marcados *tipo parcial* imitan el estilo de los bancos de ejercicios y parciales
que circulan en los cursos de la UNAL (qué se pregunta y con qué dificultad), con enunciados
escritos para estos cuadernos. No son copias de exámenes reales.
