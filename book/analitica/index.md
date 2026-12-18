# Mecánica Analítica I

**Código 2016679 · 3 créditos.** Curso del Departamento de Física (en el plan de estudios de Física de la UNAL
Bogotá aparece hacia el 5.º semestre). Se estudia mejor después de Cálculo Vectorial y con Oscilaciones a la mano, por eso
no hace parte del plan sugerido de la portada. El temario sigue, resumido por temas, el programa-calendario oficial del curso en la UNAL Bogotá (semestre
2019-2): Capítulo 1, formulación lagrangiana; Capítulo 2, método variacional; Capítulos 3 y 4, fuerza central y cuerpo rígido.

**De qué se trata.** En Mecánica Newtoniana se escriben fuerzas: cada cuerda, cada riel y cada pared entra con su fuerza de
reacción, que casi nunca se conoce. La mecánica analítica cambia de pregunta. En vez de fuerzas usa **energías**: con
$T$ y $V$ escritos en las coordenadas que convengan (ángulos, distancias sobre un riel), se arma el **lagrangiano**
$L=T-V$ y de él salen las ecuaciones de movimiento, sin fuerzas de ligadura. Detrás hay una idea más profunda: la
trayectoria real es la que hace estacionaria una integral, la **acción**. De ahí salen las leyes de conservación (teorema de
Noether), la formulación de Hamilton (la puerta a la mecánica cuántica y a la estadística) y una manera sistemática de
tratar órbitas, choques y trompos.

**Cómo se evalúa el curso real.** Tres parciales (75 %), uno por bloque: Capítulo 1, Capítulo 2 y Capítulos 3-4, más
entregas de ejercicios (25 %). Por eso esta sección trae **tres** evaluaciones tipo parcial en vez de una final.

**Herramienta propia: SymPy.** En la [U03](u03-euler-lagrange.ipynb) se arma un flujo de trabajo que se reutiliza en todo el
curso: escribir $L$ con SymPy, obtener las ecuaciones de Euler-Lagrange simbólicamente y resolverlas con `solve_ivp`
("del lagrangiano a la animación"). SymPy está en Colab sin instalar nada.

## Unidades

| Unidad | Tema | Tiempo | Cuándo |
|---|---|---|---|
| [Diagnóstico](diagnostico.ipynb) | 11 preguntas de los prerrequisitos, con veredicto | 15 min | — |
| [Antes de empezar](nivelacion.ipynb) | Nivelación: Newtoniana, derivadas parciales, mini-kit de EDO, glosario y notación | 3 h | Antes |
| **Capítulo 1** | **Formulación lagrangiana** (primer parcial) | | |
| [U01](u01-configuracion-ligaduras.ipynb) | Espacio de configuración, grados de libertad y ligaduras | 2 h | Antes |
| [U02](u02-trabajo-virtual.ipynb) | Trabajo virtual y principio de D'Alembert | 2 h | Antes |
| [U03](u03-euler-lagrange.ipynb) | Ecuaciones de Euler-Lagrange (flujo SymPy → animación) | 3 h | Antes |
| [U04](u04-multiplicadores-disipacion.ipynb) | Multiplicadores de Lagrange, fuerzas no conservativas y ligaduras no holónomas | 2.5 h | Antes |
| [U05](u05-lagrangiano-em.ipynb) | Lagrangiano electromagnético y fuerzas impulsivas | 2 h | Más adelante |
| [U06](u06-simetrias-noether.ipynb) | Simetrías, coordenadas cíclicas, Noether y gauge | 2.5 h | Más adelante |
| **Capítulo 2** | **Método variacional** (segundo parcial) | | |
| [U07](u07-calculo-variacional.ipynb) | Cálculo variacional y ecuación de Euler | 2.5 h | Más adelante |
| [U08](u08-problemas-variacionales.ipynb) | Braquistócrona, catenaria, superficie mínima, Dido y geodésicas | 3 h | Más adelante |
| [U09](u09-hamilton-legendre.ipynb) | Principio de Hamilton, momentos canónicos, Legendre y hamiltoniano | 2.5 h | Más adelante |
| [U10](u10-ecuaciones-hamilton.ipynb) | Ecuaciones de Hamilton y espacio de fases | 2.5 h | Más adelante |
| **Capítulos 3 y 4** | **Fuerza central y cuerpo rígido** (tercer parcial) | | |
| [U11](u11-fuerza-central.ipynb) | Dos cuerpos, fuerza central y potencial efectivo | 2.5 h | Más adelante |
| [U12](u12-kepler.ipynb) | Movimiento planetario: Kepler, Bertrand y virial | 2.5 h | Más adelante |
| [U13](u13-dispersion.ipynb) | Dispersión, sección eficaz y Rutherford | 2 h | Más adelante |
| [U14](u14-sistemas-rotantes.ipynb) | Sistemas rotantes y fuerzas ficticias | 2.5 h | Más adelante |
| [U15](u15-cuerpo-rigido.ipynb) | Tensor de inercia y ecuaciones de Euler | 3 h | Más adelante |
| [U16](u16-trompo.ipynb) | Ángulos de Euler, trompo simétrico y giroscopio | 3 h | Más adelante |
| [Formulario](formulario.md) | Una página imprimible | — | — |
| [Parcial 1](parcial-1.md) | Capítulo 1, con soluciones ocultas | 110 min | — |
| [Parcial 2](parcial-2.md) | Capítulo 2, con soluciones ocultas | 110 min | — |
| [Parcial 3](parcial-3.md) | Capítulos 3 y 4, con soluciones ocultas | 110 min | — |
| [Referencias](referencias.md) | Dónde leer cada tema | — | — |

**Antes:** antes de empezar el semestre (es el material del primer parcial) · **Más adelante:** durante el semestre, una semana antes de
verlo en clase.

## Cómo estudiar esta materia

- **Escoge bien las coordenadas.** La mitad de cada problema es decidir cuántos grados de libertad hay y qué coordenadas
  generalizadas los describen. Con buenas coordenadas, las ligaduras desaparecen solas.
- **Escribe $T$ con cuidado.** Casi todos los errores están en la energía cinética: escribe la posición en cartesianas
  en función de las coordenadas generalizadas, deriva y eleva al cuadrado. No adivines $v^2$.
- **Revisa con casos límite.** Si una masa se hace cero, si un ángulo se congela o si la rotación se apaga, la ecuación
  debe volverse una que ya conoces.
- **Busca lo que se conserva.** Una coordenada que no aparece en $L$ regala una constante de movimiento; si $L$ no depende
  del tiempo, también se conserva la energía (o algo parecido). Con eso, muchos problemas se resuelven sin integrar.
- **Simula.** Cada unidad trae una simulación con deslizadores; las ecuaciones que no tienen solución cerrada (péndulo
  doble, trompo, órbitas con precesión) se entienden mirándolas.

## Conexiones con otras materias

- **Oscilaciones y Ondas:** los modos normales salen del lagrangiano cerca del equilibrio (la matriz de masas y la
  hessiana de $V$); recuadros en U03 y U06 y la [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb).
- **Cálculo Vectorial:** los multiplicadores de Lagrange de la [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb)
  son los de la U04 y la U07; las coordenadas cilíndricas y esféricas se usan en todas las unidades.
- **Cálculo Integral:** la longitud de arco de la [U3B](../integral/u3b-arco-masa-trabajo-edo.ipynb) es el funcional de
  la geodésica (U08), y las [curvas paramétricas](../integral/u4b-parametricas.ipynb) dan la cicloide de la braquistócrona.
- **Electricidad y Magnetismo:** la fuerza de Lorentz y los potenciales $\phi$ y $\mathbf A$ (U05) vienen de la
  [U07](../em/u07-campo-magnetico-lorentz.ipynb) y la [U08](../em/u08-biot-savart-ampere.ipynb) de E&M.
- **Álgebra Lineal (materia previa):** rotaciones como matrices ortogonales, el tensor de inercia y sus ejes principales
  (diagonalizar una matriz simétrica, U15).
