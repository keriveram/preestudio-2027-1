# Probabilidad y Estadística Fundamental

**Código 1000013 · 3 créditos.** Asignatura del Departamento de Estadística. El temario de estas unidades es el de un primer curso de probabilidad y estadística: estadística descriptiva,
probabilidad, variables aleatorias y modelos, y la inferencia básica (intervalos, pruebas y regresión). Los ejemplos son de
física: mediciones de péndulos, tiempos de caída, conteos radiactivos, resistencias. Casi todos son **datos simulados** con
semilla fija, y así se dice en cada caso. Los que vienen de un laboratorio de Mediciones Electromagnéticas se marcan aparte.

**De qué se trata.** Una medición nunca da dos veces el mismo número. La estadística dice qué hacer con esa variación:
resumirla (la media, la desviación estándar, un histograma), modelarla (la probabilidad, las distribuciones binomial,
Poisson y normal) y sacar conclusiones a pesar de ella (cuánto confiar en un promedio, si dos resultados de verdad
difieren, qué recta pasa mejor por unos puntos). Es la matemática detrás de cada "$\bar x\pm\sigma$" de tus informes de
laboratorio.

**Antes de empezar.** La materia usa integrales desde la unidad de variables aleatorias (U05), cuando Cálculo Integral
apenas las está definiendo. El [kit mínimo de integrales](../modulo0/repasos/kit-integrales.ipynb) del Módulo 0 y la
página [Antes de empezar](nivelacion.ipynb) traen lo indispensable. El conteo (combinaciones) se repasa en el
[mini-repaso de conjuntos y conteo](../modulo0/repasos/conjuntos-conteo.ipynb).

## Unidades

| Unidad | Tema | Tiempo | Cuándo |
|---|---|---|---|
| [Mini-diagnóstico](diagnostico.ipynb) | 11 preguntas de lo específico de esta materia, con veredicto | 15 min | — |
| [Antes de empezar](nivelacion.ipynb) | Nivelación: prerrequisitos, glosario, notación, primeras semanas | 2-3 h | Antes |
| [U01](u01-conceptos-variables.ipynb) | Conceptos básicos: población, muestra, tipos de variables y escalas | 1.5 h | Antes |
| [U02](u02-descriptiva-una-variable.ipynb) | Datos de una variable: tablas, histogramas, media, desviación, cuartiles | 2.5 h | Antes |
| [U03](u03-dos-variables-correlacion.ipynb) | Datos de dos variables: dispersión, covarianza y correlación | 2 h | Antes |
| [U04](u04-probabilidad-bayes.ipynb) | Probabilidad: axiomas, conteo, condicional, Bayes | 3 h | Antes |
| [U05](u05-variables-aleatorias.ipynb) | Variables aleatorias: densidad, acumulada, esperanza y varianza | 2.5 h | Antes |
| [U06A](u06a-modelos-discretos.ipynb) | Modelos discretos: binomial, hipergeométrica, Poisson | 2.5 h | Antes |
| [U06B](u06b-modelos-continuos.ipynb) | Modelos continuos: uniforme, exponencial, normal | 2.5 h | Antes |
| [U07](u07-muestreo-tcl.ipynb) | Muestreo y teorema central del límite; $t$ y $\chi^2$ | 2.5 h | Más adelante |
| [U08](u08-estimacion-intervalos.ipynb) | Estimación e intervalos de confianza | 3 h | Más adelante |
| [U09](u09-pruebas-hipotesis.ipynb) | Pruebas de hipótesis y valor $p$ | 3 h | Más adelante |
| [U10](u10-regresion.ipynb) | Regresión lineal simple e incertidumbre de la pendiente | 3 h | Más adelante |
| [Formulario](formulario.md) | Una página imprimible | — | — |
| [Evaluación final](evaluacion-final.md) | Tipo parcial, con soluciones ocultas | 2 h | — |
| [Referencias](referencias.md) | Dónde leer cada tema | — | — |

**Antes:** antes de empezar el semestre · **Más adelante:** durante el semestre, una semana antes de verlo en clase.

## Cómo estudiar esta materia

- **Primero el gráfico, después la cuenta.** Antes de calcular una media o una correlación, mira el histograma o el
  diagrama de dispersión. Un dato atípico o una relación curva cambian qué número tiene sentido calcular.
- **Distingue muestra y población.** $\bar x$ y $s$ salen de tus datos; $\mu$ y $\sigma$ son de la población y casi nunca
  se conocen. Media materia (U07-U10) es aprender a pasar de unos a otros con una incertidumbre honesta.
- **Escribe el evento con palabras.** En probabilidad, la mitad de los errores es contar mal el evento. "Al menos uno",
  "exactamente uno" y "ninguno" son eventos distintos; escribe cuál es antes de buscar una fórmula.
- **Simula.** Lanzar mil monedas o medir mil péndulos cuesta una línea de `numpy`. Cuando una fórmula te parezca rara,
  compárala con una simulación: las de cada unidad están hechas para eso.
- **Lee la tabla y usa la computadora.** En el parcial puede que tengas que usar la tabla de la normal; en el laboratorio
  vas a usar `scipy.stats`. Las unidades enseñan las dos cosas.

## Conexiones con otras materias

- **Cálculo Integral:** una densidad de probabilidad es una función cuya integral vale 1. La esperanza y la varianza son
  integrales (U05); la exponencial y la normal piden integrales impropias (U06B ↔
  [U2C de Integral](../integral/u2c-fracciones-impropias.ipynb)).
- **Laboratorio de Mediciones Electromagnéticas:** la media ponderada, la incertidumbre interna y externa, la regresión
  ponderada y el $\chi^2$ reducido de los informes de laboratorio son la U08 y la U10, con resultados de un laboratorio real como ejemplos.
- **Oscilaciones y Ondas:** el pulso gaussiano de la
  [U08B de Oscilaciones](../oscilaciones/u08b-paquetes-incertidumbre.ipynb) tiene la forma de la distribución normal de la U06B, y su
  ancho $\sigma_t$ es una desviación estándar; de ahí sale la relación $\sigma_t\sigma_\omega=1$.
