# Electricidad y Magnetismo

**Código 2016657.** Primer curso de electromagnetismo para físicos. No hay programa oficial publicado;
estas unidades siguen el orden habitual de Purcell y de Griffiths (capítulos 1-7), en unidades SI
(supuesto anotado en las decisiones del proyecto).

**De qué se trata.** Mecánica estudió cómo se mueven los cuerpos bajo fuerzas dadas. Aquí se estudia
una fuerza en particular, la electromagnética, y la gran idea nueva es el **campo**: una carga no
empuja a otra a distancia, sino que llena el espacio de un campo $\mathbf E$ (y, si se mueve, de un
campo $\mathbf B$), y es el campo el que actúa sobre las demás cargas. El curso va de la ley de Coulomb
a las cuatro **ecuaciones de Maxwell**, que contienen toda la electricidad, el magnetismo y la luz.

**El reto de este semestre.** E&M usa **flujo, divergencia, integrales de línea y rotacional**
desde las primeras semanas, y Cálculo Vectorial los ve después (U06-U10). Para eso están las cuatro
páginas del **kit justo a tiempo** (K1-K4): cada una, corta, está justo antes de la unidad de E&M que
la necesita y enlaza a la unidad completa de Vectorial. Si ya hiciste esa unidad de Vectorial, el
kit es un repaso de 30 minutos.

## Unidades

| Unidad | Tema | Tiempo | Cuándo |
|---|---|---|---|
| [Mini-diagnóstico](diagnostico.ipynb) | 11 preguntas de lo específico de esta materia, con veredicto | 15 min | — |
| [Antes de empezar](nivelacion.ipynb) | Nivelación: prerrequisitos, glosario, notación, primeras semanas | 2-4 h | Antes |
| [U01](u01-coulomb-campo.ipynb) | Ley de Coulomb y campo eléctrico | 3 h | Antes |
| [K1](kit1-flujo.ipynb) | Kit justo a tiempo: flujo | 45 min | Antes |
| [K2](kit2-divergencia.ipynb) | Kit justo a tiempo: divergencia | 45 min | Antes |
| [U02](u02-gauss.ipynb) | Ley de Gauss | 3 h | Antes |
| [K3](kit3-integral-linea.ipynb) | Kit justo a tiempo: integral de línea y gradiente | 45 min | Antes |
| [U03](u03-potencial.ipynb) | Potencial eléctrico | 3 h | Antes |
| [U04](u04-conductores-capacitancia.ipynb) | Conductores y capacitancia | 2.5 h | Antes |
| [U05](u05-dielectricos.ipynb) | Dieléctricos | 2 h | Más adelante |
| [U06](u06-corriente-circuitos-dc.ipynb) | Corriente, resistencia y circuitos DC | 3 h | Antes |
| [U07](u07-campo-magnetico-lorentz.ipynb) | Campo magnético y fuerza de Lorentz | 2.5 h | Antes |
| [K4](kit4-rotacional.ipynb) | Kit justo a tiempo: rotacional y circulación | 45 min | Más adelante |
| [U08](u08-biot-savart-ampere.ipynb) | Biot-Savart y ley de Ampère | 3 h | Más adelante |
| [U09](u09-induccion.ipynb) | Inducción: Faraday, Lenz e inductancia | 3 h | Más adelante |
| [U10](u10-circuitos-rl-lc-rlc.ipynb) | Circuitos RL, LC y RLC | 2.5 h | Más adelante |
| [U11](u11-materiales-magneticos.ipynb) | Materiales magnéticos | 2 h | Más adelante |
| [U12](u12-maxwell.ipynb) | Ecuaciones de Maxwell | 3 h | Más adelante |
| [Prácticas de laboratorio](laboratorio.ipynb) | Doce prácticas típicas de Mediciones Electromagnéticas, explicadas | 1.5 h | — |
| [Formulario](formulario.md) | Una página imprimible | — | — |
| [Evaluación final](evaluacion-final.md) | Tipo parcial, con soluciones ocultas | 2 h | — |
| [Referencias](referencias.md) | Dónde leer cada tema | — | — |

**Antes:** antes de empezar el semestre (las primeras seis o siete semanas de clase) · **Más adelante:** durante el
semestre, una semana antes de verlo en clase.

## Cómo estudiar esta materia

- **Dibuja siempre.** Casi todos los problemas empiezan con un dibujo de la distribución de carga, del
  sistema de coordenadas y del vector que se quiere calcular. La mitad de los errores son de dirección,
  no de álgebra.
- **Usa la simetría antes de integrar.** Muchas componentes se cancelan por simetría; reconocerlo
  ahorra integrales enteras (y es la base de la ley de Gauss).
- **Revisa las unidades y los límites.** Lejos de cualquier distribución finita de carga, el campo
  tiene que parecerse al de una carga puntual. Si tu resultado no lo hace, hay un error.
- **Valores que conviene saber:** $k=\frac1{4\pi\varepsilon_0}\approx8.99\times10^9\ \mathrm{N\,m^2/C^2}$,
  $\varepsilon_0\approx8.854\times10^{-12}\ \mathrm{C^2/(N\,m^2)}$, $e\approx1.602\times10^{-19}\ \mathrm C$,
  $\mu_0\approx1.2566\times10^{-6}\ \mathrm{T\,m/A}$.

## Conexiones con otras materias

- **Cálculo Vectorial:** el kit K1-K4 resume, para usar ya, flujo (U09 de Vectorial), divergencia
  (U08), integral de línea y gradiente (U02, U06) y rotacional y Stokes (U08, U10). Los teoremas de
  Gauss y Stokes de la U10 de Vectorial son los que convierten las leyes de E&M de forma integral a
  diferencial (U12).
- **Cálculo Integral:** los campos de varillas, anillos y discos (U01) son integrales con
  sustitución trigonométrica; la carga y descarga del condensador (U06) es una EDO separable.
- **Oscilaciones y Ondas:** el circuito LC es un oscilador armónico y el RLC forzado es el
  oscilador amortiguado y forzado (U10); de las ecuaciones de Maxwell salen las ondas
  electromagnéticas (U12).
