# Referencias · Mecánica Analítica I

Primero los libros más usados, después las lecturas estándar del curso que conviene conocer de nombre. Las secciones se
nombran por su tema (los números de capítulo cambian entre ediciones y traducciones). La bibliografía oficial del programa
es Goldstein, Chow, Lanczos, Marion y Hand-Finch.

## Cómo usar cada libro

- **Goldstein, *Classical Mechanics* (3.ª ed., en inglés).** Es el texto del curso y el que más se cita en
  los parciales. Cubre las 16 unidades: ligaduras y Lagrange, el principio variacional, Hamilton, fuerzas centrales, sistemas
  rotantes y cuerpo rígido. Es denso y asume práctica con los problemas: úsalo después de la unidad, con las secciones que
  se nombran abajo, y no como primera lectura. Sus ángulos de Euler usan la misma convención $z\!-\!x\!-\!z$ que este sitio
  ([U16](u16-trompo.ipynb)); otros libros usan $z\!-\!y\!-\!z$, así que revisa la convención antes de comparar fórmulas.
- **Kleppner-Kolenkow.** El que más te sirve para las **partes newtonianas** del curso: masa reducida y fuerzas centrales,
  colisiones y centro de masa, sistemas no inerciales, cuerpo rígido y giróscopo. Es la mejor lectura para entender
  *por qué* antes de la formulación analítica. No trae Lagrange ni Hamilton.
- **French, *Newtonian Mechanics*.** Complemento de los mismos temas: sistemas en rotación (péndulo de Foucault), tensor
  de inercia y ejes principales, giróscopo y precesión. Tiene muchos ejemplos numéricos.
- **Alonso-Finn, *Física*, vol. I.** Cuerpo rígido, movimiento bajo fuerzas centrales, colisiones y movimiento de cargas en
  campos magnéticos. Úsalo para repasar lo que ya viste (nivelación) y para los casos concretos del ciclotrón y el magnetrón (U05).
- **Apostol, *Calculus*, vol. 1 y 2; Marsden-Tromba; Stewart.** La parte matemática: derivadas parciales y regla de la cadena
  (U01, U03), **multiplicadores de Lagrange** y extremos con restricciones (U04, U07), rotacional y campos gradiente (U01, U05),
  longitud de arco, cicloide y áreas de revolución (U08), y valores y vectores propios de una matriz simétrica (U15).
- **Documentación de SymPy y SciPy.** `sympy.physics.mechanics` automatiza el flujo de la [U03](u03-euler-lagrange.ipynb)
  para sistemas grandes (`LagrangesMethod`); `scipy.integrate.solve_ivp` e `scipy.optimize` para integrar y para resolver las
  ecuaciones trascendentes (U08). Cada resultado numérico de los parciales se puede reproducir con ellos.
- **Otras lecturas estándar:**
  - *Marion y Thornton, Dinámica clásica de partículas y sistemas*, y *Hand y Finch, Analytical Mechanics*: los otros dos
    textos del programa. Marion tiene muchos ejemplos resueltos de Lagrange, fuerza central y cuerpo rígido; Hand-Finch es
    más moderno y trata con cuidado el momento canónico de una carga, las simetrías y el trompo.
  - *Lanczos, The Variational Principles of Mechanics*: trabajos virtuales, D'Alembert, ligaduras no holónomas y el cálculo
    de variaciones. Es el mejor libro conceptual sobre el origen variacional de toda la materia.
  - *Landau y Lifshitz, Mecánica*: muy corto y elegante, con Noether (leyes de conservación), el movimiento en un campo
    que oscila rápidamente (Kapitza) y la dispersión. Es de lectura lenta.
  - *Gelfand y Fomin, Calculus of Variations*: condiciones de Legendre y Jacobi (U07). *Feynman, Lectures on Physics*, vol. II,
    la lección sobre el principio de mínima acción; *Courant y Robbins, ¿Qué son las matemáticas?*, el capítulo de máximos y
    mínimos (películas de jabón, isoperimétrico).

## Por unidad

| Unidad | Goldstein (por tema) | Kleppner-Kolenkow / French / Alonso-Finn | Otros |
|---|---|---|---|
| [U01](u01-configuracion-ligaduras.ipynb) Ligaduras | Ligaduras y coordenadas generalizadas; el disco que rueda | K&K: cuerpo rígido (grados de libertad de la orientación) | Marsden-Tromba: campos gradiente y rotacional; Lanczos: ligaduras no holónomas |
| [U02](u02-trabajo-virtual.ipynb) Trabajo virtual | Principio de D'Alembert y ecuaciones de Lagrange | K&K, French: sistemas no inerciales (la fuerza de inercia) | Lanczos: trabajos virtuales |
| [U03](u03-euler-lagrange.ipynb) Euler-Lagrange | Deducción desde D'Alembert; aplicaciones simples del formalismo | K&K: sistemas no inerciales (gravedad efectiva) | SymPy: `physics.mechanics`; Landau: campo que oscila rápido (Kapitza) |
| [U04](u04-multiplicadores-disipacion.ipynb) Multiplicadores | Ligaduras y multiplicadores de Lagrange; función de disipación de Rayleigh | K&K, Alonso-Finn: partícula en una esfera, cilindro que rueda | Apostol 2 o Marsden-Tromba: multiplicadores; Lanczos: fuerzas poligénicas |
| [U05](u05-lagrangiano-em.ipynb) Lagrangiano EM | Potenciales dependientes de la velocidad; lagrangiano relativista | K&K: centro de percusión; Alonso-Finn: ciclotrón y magnetrón | Hand-Finch: momento canónico de una carga; [E&M U07](../em/u07-campo-magnetico-lorentz.ipynb) y [U08](../em/u08-biot-savart-ampere.ipynb) |
| [U06](u06-simetrias-noether.ipynb) Simetrías | Teoremas de conservación y propiedades de simetría; función energía | K&K: momento lineal y angular | Landau: leyes de conservación |
| [U07](u07-calculo-variacional.ipynb) Cálculo variacional | Técnicas del cálculo de variaciones; ligaduras en problemas variacionales | — | Apostol 2, Marsden-Tromba: extremos con restricciones; Gelfand-Fomin: Legendre y Jacobi |
| [U08](u08-problemas-variacionales.ipynb) Problemas clásicos | Superficie mínima de revolución; braquistócrona | — | Stewart, Apostol 1: longitud de arco, cicloide; Courant-Robbins: isoperimétrico |
| [U09](u09-hamilton-legendre.ipynb) Hamilton y Legendre | Principio de Hamilton; transformada de Legendre; coordenadas cíclicas y routhiano | K&K: relatividad (energía relativista) | Landau: principio de mínima acción; Feynman II: mínima acción |
| [U10](u10-ecuaciones-hamilton.ipynb) Ecuaciones de Hamilton | Ecuaciones canónicas; principio variacional modificado; corchetes de Poisson; Hamilton-Jacobi (para profundizar) | K&K: diagramas de energía en una dimensión | Hand-Finch: espacio de fases y Liouville |
| [U11](u11-fuerza-central.ipynb) Fuerza central | Reducción a un cuerpo equivalente; integrales primeras; potencial efectivo y órbitas; ecuación de Binet | K&K: masa reducida y movimiento central | Marion, Hand-Finch: energía y potencial efectivo |
| [U12](u12-kepler.ipynb) Kepler y Bertrand | Teorema del virial; órbitas cerradas (Bertrand); leyes de Kepler; ecuación de Kepler; vector de Laplace-Runge-Lenz | K&K: leyes de Kepler y cambio de órbita | Marion, Hand-Finch: estabilidad de órbitas circulares y precesión |
| [U13](u13-dispersion.ipynb) Dispersión | Dispersión en un campo central; sección eficaz de Rutherford; transformación al sistema de laboratorio | K&K: colisiones y centro de masa | Marion, Hand-Finch: colisiones elásticas e inelásticas |
| [U14](u14-sistemas-rotantes.ipynb) Sistemas rotantes | Ecuación de movimiento en un sistema rotante; Coriolis y efectos terrestres; péndulo de Foucault; teorema de Larmor | K&K: fuerza centrífuga y Coriolis; French: péndulo de Foucault | Marion, Hand-Finch: puntos de Lagrange (restringido de tres cuerpos) |
| [U15](u15-cuerpo-rigido.ipynb) Cuerpo rígido | Tensor de inercia y momento angular; ejes principales; ecuaciones de Euler; cuerpo libre de torques (Poinsot) | K&K: tensor de inercia y giro libre; French: ejes principales | Marion, Hand-Finch: estabilidad del cuerpo libre |
| [U16](u16-trompo.ipynb) Trompo | Ángulos de Euler; velocidad angular en función de ellos; trompo pesado simétrico; precesión; trompo dormido | K&K: giroscopio y precesión; French: giróscopo | Marion, Hand-Finch: trompo simétrico pesado |

## Si quieres más ejercicios de un tema

- **Lagrange y ligaduras (U01-U04).** En Goldstein, los problemas de los dos primeros capítulos son los más cercanos a los
  parciales: péndulos, cuentas en aros y alambres, bloques sobre cuñas móviles. Antes de escribir las ecuaciones, di cuántos
  grados de libertad hay y qué coordenadas los describen: esa decisión resuelve la mitad del problema.
- **Variacional (U07-U08).** Practica *reconocer* qué ecuación de Euler usar: si $f$ no tiene $y$, usa $f_{y'}=C$; si no
  tiene $x$, usa Beltrami. Con una ligadura integral, no olvides el multiplicador. Siempre verifica con un caso límite (recta,
  plano) y con la desigualdad entre el valor de la extremal y el de una recta de prueba.
- **Hamilton (U09-U10).** Escribe siempre el hamiltoniano en términos de $p$ (no de $\dot q$), dibuja el retrato de fases y
  decide si $H=E$ antes de afirmar que la energía se conserva.
- **Fuerza central y dispersión (U11-U13).** Con Kleppner-Kolenkow practica los diagramas de energía; con Goldstein, las
  cuadraturas. Para dispersión, siempre dibuja el parámetro de impacto y calcula $\sigma$ con $\frac b{\sin\Theta}\left|\frac{db}{d\Theta}\right|$.
- **Cuerpo rígido (U15-U16).** Dibuja los ejes del cuerpo y los del espacio, escribe $\boldsymbol\omega$ y $\mathbf L$ en los ejes
  del cuerpo y comprueba el caso límite $I_1=I_2=I_3$ (esférico), donde $\mathbf L\parallel\boldsymbol\omega$.
- **Después de cada parcial del sitio,** rehaz los problemas que fallaste sin mirar la solución, y luego verifica los números con
  SymPy o SciPy: el estilo de los parciales de la UNAL es "plantea, resuelve, comprueba con un caso límite".

## Material del sitio

- [Formulario](formulario.md) · [Parcial 1](parcial-1.md) · [Parcial 2](parcial-2.md) · [Parcial 3](parcial-3.md).
- Conexiones: [Cálculo Vectorial U03](../vectorial/u03-maximos-lagrange.ipynb) (multiplicadores), [Cálculo Integral U3B](../integral/u3b-arco-masa-trabajo-edo.ipynb)
  (longitud de arco), [E&M U07](../em/u07-campo-magnetico-lorentz.ipynb) (fuerza de Lorentz) y [Oscilaciones U03](../oscilaciones/u03-acoplados-modos.ipynb) (modos normales).

## Sobre los ejercicios

Los ejercicios marcados *tipo parcial* imitan el estilo de los bancos de ejercicios y parciales
que circulan en los cursos de la UNAL (qué se pregunta y con qué dificultad), con enunciados
escritos para estos cuadernos. No son copias de exámenes reales.
