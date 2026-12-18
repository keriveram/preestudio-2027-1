# Cálculo Vectorial

**Código 2015162 · 4 créditos.** Curso de servicio del Departamento de Matemáticas. El catálogo
solo lista los grandes temas; el orden de estas unidades es el estándar de Stewart (*Cálculo de
varias variables*) y Marsden-Tromba (supuesto anotado en las decisiones del proyecto).

**De qué se trata.** El cálculo de una variable estudia funciones $y=f(x)$. Aquí las cantidades
dependen de varias variables (la temperatura en cada punto de un cuarto, $T(x,y,z)$) o son
**campos vectoriales** (la velocidad del agua en cada punto de un río, el campo eléctrico en cada
punto del espacio). Se aprende a derivar esas funciones (gradiente, divergencia, rotacional) y a
integrarlas sobre regiones, curvas y superficies. El curso termina con los teoremas de Green,
Stokes y Gauss, que son exactamente el idioma de las ecuaciones de Maxwell.

**Qué pesa más al comienzo del semestre.** En Vectorial, el primer parcial suele ser derivadas
parciales, gradiente y extremos (U01-U03). Pero E&M usa **flujo, divergencia e integrales de
línea desde la tercera o cuarta semana**, antes de que Vectorial llegue a ellos. Por eso el plan
sugerido de la portada incluye también U04-U08 (al menos su núcleo), y E&M trae un "kit justo a tiempo"
con lo indispensable de cada idea.

## Unidades

| Unidad | Tema | Tiempo | Cuándo |
|---|---|---|---|
| [Mini-diagnóstico](diagnostico.ipynb) | 11 preguntas de lo específico de esta materia, con veredicto | 15 min | — |
| [Antes de empezar](nivelacion.ipynb) | Nivelación: prerrequisitos, glosario, notación, primeras semanas | 2-4 h | Antes |
| [U01](u01-derivadas-parciales.ipynb) | Funciones de varias variables y derivadas parciales | 2.5 h | Antes |
| [U02](u02-gradiente-cadena.ipynb) | Gradiente, derivada direccional y regla de la cadena | 2.5 h | Antes |
| [U03](u03-maximos-lagrange.ipynb) | Taylor de 2.º orden, máximos, mínimos y multiplicadores de Lagrange | 3 h | Antes |
| [U04](u04-integrales-dobles.ipynb) | Integrales dobles (cartesianas y polares) | 3 h | Antes |
| [U05](u05-triples-cambio-variables.ipynb) | Integrales triples, cilíndricas, esféricas y jacobiano | 3 h | Antes |
| [U06](u06-campos-integrales-linea.ipynb) | Campos vectoriales e integrales de línea | 3 h | Antes |
| [U07](u07-green.ipynb) | Teorema de Green | 2 h | Más adelante |
| [U08](u08-divergencia-rotacional.ipynb) | Divergencia y rotacional | 2.5 h | Antes |
| [U09](u09-integrales-superficie.ipynb) | Superficies paramétricas e integrales de superficie | 3 h | Más adelante |
| [U10](u10-stokes-gauss.ipynb) | Teoremas de Stokes y de Gauss | 3.5 h | Más adelante |
| [Formulario](formulario.md) | Una página imprimible | — | — |
| [Evaluación final](evaluacion-final.md) | Tipo parcial, con soluciones ocultas | 2 h | — |
| [Referencias](referencias.md) | Dónde leer cada tema en tus libros | — | — |

**Antes:** antes de empezar el semestre · **Más adelante:** si alcanza el tiempo (se ven en la segunda mitad del
semestre; E&M trae lo indispensable en sus kits).

## Conexiones con otras materias

- **Electricidad y Magnetismo:** $\mathbf E=-\nabla V$ (U02); densidades de carga en esferas y
  cilindros (U05); potencial y fem como integrales de línea (U06); $\nabla\cdot\mathbf E=\rho/\varepsilon_0$
  y $\nabla\times\mathbf B=\mu_0\mathbf J$ (U08); flujo eléctrico (U09); de las leyes integrales a las
  diferenciales (U10).
- **Cálculo Integral:** el área en polares $\frac12\int r^2\,d\theta$ es una integral doble en
  polares (U04).
- **Probabilidad:** la integral de la gaussiana se calcula con una integral doble en polares
  (U04) y las densidades conjuntas se integran sobre regiones del plano.
