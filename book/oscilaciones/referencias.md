# Referencias · Oscilaciones y Ondas

Libros de uso común en estos cursos, más las lecturas estándar del curso que conviene conocer de nombre. Las secciones se nombran
por su tema (los números cambian entre ediciones y traducciones).

## La base del temario

- **Alicia Guerrero de Mesa, *Oscilaciones y Ondas*** (notas de clase, Departamento de Física, UNAL Bogotá, 2005).
  El orden de las unidades sigue estas notas: un oscilador, dos, N, el límite continuo, Fourier, sonido y luz. Si
  consigues una copia en la U, léela en paralelo; es lo más cercano a lo que te van a preguntar.

## Cómo usar cada libro

- **Alonso-Finn, *Física*, vol. I y II.** El texto principal de esta lista. El vol. I cubre las unidades P2-U05
  en el capítulo de **movimiento oscilatorio** (MAS, péndulos, amortiguamiento, forzamiento, osciladores acoplados,
  análisis de Fourier del movimiento periódico). El vol. II cubre U06-U10 en los capítulos de **movimiento
  ondulatorio**, **ondas electromagnéticas**, **interferencia** y **difracción**. Úsalo como **libro de lectura**.
- **Kleppner-Kolenkow** y **French** (*Newtonian Mechanics*). El capítulo del **oscilador armónico** de K&K es la
  mejor lectura de esta lista para U01-U02 (amortiguado, forzado, $Q$) y trae los acoplados de U03. French, en
  **movimiento armónico simple**, da la energía del MAS y el péndulo.
- **Apostol, *Calculus*, vol. 1 y 2.** El vol. 1 para los números complejos (P1) y las ecuaciones lineales de segundo
  orden (P2). El vol. 2 para **valores y vectores propios**, **operadores simétricos** y **sistemas de ecuaciones
  diferenciales**: es la matemática de los modos normales (U03-U05).
- **Stewart** y **Marsden-Tromba.** Stewart para los complejos del apéndice, las EDO de segundo orden, las series de
  Taylor y de potencias, las integrales trigonométricas (Fourier), los logaritmos (decibeles) y la gaussiana.
  Marsden-Tromba para la **hessiana** del criterio de la segunda derivada (la matriz $K$ de U03) y las derivadas
  parciales de la ecuación de onda.
- **Documentación de NumPy y SciPy** (`numpy.fft`, `scipy.special`, `scipy.optimize`). Para entender las
  simulaciones de U08B y U09 y reusarlas en tus propios cálculos.
- **Otras lecturas estándar:** Crawford (*Ondas*, Berkeley vol. 3) y French (*Vibraciones y ondas*) son los
  dos libros clásicos de este curso, y las notas de la profesora Guerrero siguen su estilo. Para U10, Hecht
  (*Óptica*) en polarización, interferencia y coherencia, y Griffiths (*Introducción a la electrodinámica*) en ondas
  electromagnéticas, conductores y guías. Si los consigues en la biblioteca de la U, Crawford es el que más se parece
  al curso.

## Por unidad

| Unidad | Alonso-Finn | Matemáticas | Otros |
|---|---|---|---|
| [P1](p1-complejos-fasores.ipynb) Complejos y fasores | — | Stewart: apéndice de números complejos; Apostol 1: números complejos | French: MAS como proyección de un movimiento circular |
| [P2](p2-edo-segundo-orden.ipynb) EDO de segundo orden | Vol. I, movimiento oscilatorio: amortiguado y forzado | Stewart: ecuaciones de segundo orden; Apostol 1: ecuaciones lineales con coeficientes constantes | K&K: oscilador armónico |
| [U01](u01-osciladores-libres.ipynb) Osciladores libres | Vol. I, movimiento oscilatorio: péndulos, energía del MAS, amortiguamiento | Stewart y Apostol 1: polinomios de Taylor, integrales impropias | K&K: pequeñas oscilaciones, factor $Q$; French: MAS y péndulo |
| [U02](u02-forzado-resonancia.ipynb) Forzado y resonancia | Vol. I: oscilaciones forzadas e impedancia; vol. II: circuito RLC con fuente alterna | — | K&K: oscilador forzado amortiguado |
| [U03](u03-acoplados-modos.ipynb) Acoplados y modos | Vol. I: osciladores acoplados | Apostol 2: valores propios, teorema espectral, sistemas de EDO; Marsden-Tromba: hessiana | K&K: osciladores acoplados |
| [U04](u04-acoplados-forzados.ipynb) Acoplados forzados | Vol. I: osciladores acoplados | Apostol 2: regla de Cramer, diagonalización | K&K: forzado amortiguado, modo por modo |
| [U05](u05-n-osciladores.ipynb) N osciladores | Vol. I: osciladores acoplados; vol. II: movimiento ondulatorio | Apostol 2: matrices simétricas (la tridiagonal) | — |
| [U06](u06-redes-forzadas.ipynb) Redes forzadas | Vol. II: movimiento ondulatorio (impedancia); ondas EM (plasmas, ionosfera) | Apostol 2: ecuaciones en diferencias | — |
| [U07](u07-limite-continuo.ipynb) Límite continuo | Vol. II: ecuación de onda, cuerda, ondas estacionarias, velocidad de grupo | Apostol 2 y Marsden-Tromba: regla de la cadena (d'Alembert); Stewart: series de Taylor | — |
| [U08A](u08a-series-fourier.ipynb) Series de Fourier | Vol. I: análisis de Fourier del movimiento periódico; vol. II: ondas estacionarias | Stewart: integrales trigonométricas, series | — |
| [U08B](u08b-paquetes-incertidumbre.ipynb) Paquetes e incertidumbre | Vol. II: velocidad de grupo y paquetes; vol. III: principio de incertidumbre | Stewart: la gaussiana en polares | NumPy: `numpy.fft` |
| [U09](u09-sonido.ipynb) Sonido | Vol. II: ondas de presión, tubos, reflexión y transmisión, ondas en dos dimensiones | Stewart: logaritmos, coordenadas polares | SciPy: funciones de Bessel |
| [U10](u10-ondas-em.ipynb) Ondas EM y óptica | Vol. II: ondas electromagnéticas, interferencia, difracción | Apostol 2: proyecciones ortogonales; Stewart: serie geométrica finita | — |

## Si quieres más ejercicios de un tema

- **Amortiguado y forzado (U01-U02).** Son los temas del primer parcial. En K&K y en Alonso-Finn vol. I, haz los
  problemas de $Q$, ancho de resonancia y potencia absorbida, y verifica siempre las unidades de $\gamma$ y $Q$.
- **Modos normales (U03-U05).** La técnica es siempre la misma: escribe $M\ddot{\mathbf x}=-K\mathbf x$, saca
  $\det(K-\omega^2M)=0$ y los vectores propios. Apostol vol. 2 trae muchas matrices simétricas para practicar la
  diagonalización sin la física encima.
- **Ondas estacionarias y Fourier (U07-U08A).** Practica las condiciones de frontera (extremo fijo, libre, tubo
  abierto o cerrado) antes de calcular coeficientes; la mitad de los errores de parcial están ahí. Para las integrales
  de Fourier, la sección de integrales trigonométricas de Stewart sirve de entrenamiento.
- **Interferencia (U10).** En Alonso-Finn vol. II, los problemas de dos rendijas y de redes son "tipo parcial". Dibuja
  siempre la diferencia de camino antes de escribir la fase.

## Sobre los ejercicios

Los ejercicios marcados *tipo parcial* imitan el estilo de los bancos de ejercicios y parciales
que circulan en los cursos de la UNAL (qué se pregunta y con qué dificultad), con enunciados
escritos para estos cuadernos. No son copias de exámenes reales.
