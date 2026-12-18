# Referencias · Electricidad y Magnetismo

Libros de uso común en estos cursos, más dos lecturas estándar que conviene conocer de nombre. Las secciones se nombran por su
tema (los números cambian entre ediciones y traducciones).

## Cómo usar cada libro

- **Alonso-Finn, *Física*, vol. II (campos y ondas).** El texto principal de esta lista para este curso: cubre
  todo el temario, de la interacción eléctrica a las ondas electromagnéticas, con el nivel de un primer curso para
  físicos. Úsalo como **libro de lectura** de cada unidad.
- **Marsden-Tromba, *Cálculo vectorial*** y **Stewart, *Cálculo de varias variables*.** Para la matemática del kit
  K1-K4 y de Maxwell: flujo, divergencia, rotacional, teoremas de Gauss y Stokes. Los dos traen la ley de Gauss, la
  de Ampère y la de Faraday como aplicaciones.
- **Apostol, *Calculus*, vol. 2.** Para las demostraciones de los teoremas integrales, si quieres saber por qué valen
  y con qué hipótesis.
- **Kleppner-Kolenkow** y **French** (*Newtonian Mechanics*). La mecánica de fondo: trabajo, energía potencial y
  fuerzas conservativas (base del potencial eléctrico), movimiento circular (ciclotrón) y oscilador armónico (LC).
- **Otras lecturas estándar:** Purcell (*Electricidad y magnetismo*, Berkeley vol. 2) y Griffiths
  (*Introducción a la electrodinámica*, capítulos 1-7). Son los dos libros que más se usan en el mundo para este
  curso; si los consigues en la biblioteca de la U, Purcell es el de la intuición y Griffiths el de los ejercicios.

## Por unidad

| Unidad | Alonso-Finn, vol. II | Matemáticas | Otros |
|---|---|---|---|
| [U01](u01-coulomb-campo.ipynb) Coulomb y campo | Interacción eléctrica: carga, ley de Coulomb, campo eléctrico, dipolo | Stewart (una variable): sustitución trigonométrica | — |
| [K1](kit1-flujo.ipynb), [K2](kit2-divergencia.ipynb) Flujo y divergencia | — | Marsden-Tromba: integrales de superficie, divergencia; Stewart: integrales de superficie, teorema de la divergencia | — |
| [U02](u02-gauss.ipynb) Gauss | Interacción eléctrica: flujo eléctrico y ley de Gauss | Stewart: teorema de la divergencia (aplicación a la ley de Gauss) | — |
| [K3](kit3-integral-linea.ipynb) Integral de línea | — | Marsden-Tromba: integrales de línea, campos gradientes | K&K: trabajo y energía potencial |
| [U03](u03-potencial.ipynb) Potencial | Interacción eléctrica: potencial eléctrico; energía de un sistema de cargas | Marsden-Tromba: campos conservativos | K&K: fuerzas conservativas |
| [U04](u04-conductores-capacitancia.ipynb) Conductores | Campos eléctricos estáticos: conductores, capacitancia, energía del campo | Apostol 2: aplicaciones de la divergencia | — |
| [U05](u05-dielectricos.ipynb) Dieléctricos | Campos eléctricos estáticos: polarización, desplazamiento eléctrico, susceptibilidad | — | — |
| [U06](u06-corriente-circuitos-dc.ipynb) Corriente y DC | Corriente eléctrica: ley de Ohm, potencia, circuitos, reglas de Kirchhoff | Stewart (una variable): ecuaciones lineales de primer orden | — |
| [U07](u07-campo-magnetico-lorentz.ipynb) Lorentz | Interacción magnética: fuerza sobre cargas y corrientes, movimiento en campos, efecto Hall | — | K&K: movimiento circular |
| [K4](kit4-rotacional.ipynb) Rotacional | — | Marsden-Tromba: rotacional, teorema de Stokes; Stewart: rotacional y divergencia | — |
| [U08](u08-biot-savart-ampere.ipynb) Biot-Savart y Ampère | Campos magnéticos estáticos: campo de corrientes, ley de Ampère, fuerza entre corrientes | Stewart: teorema de Stokes (aplicación a Ampère) | — |
| [U09](u09-induccion.ipynb) Inducción | Campos dependientes del tiempo: ley de Faraday-Henry, autoinducción, inducción mutua | Marsden-Tromba: teorema de Stokes (ley de Faraday) | — |
| [U10](u10-circuitos-rl-lc-rlc.ipynb) RL, LC, RLC | Campos dependientes del tiempo: circuitos oscilantes, circuito RLC con fuente alterna | — | French y K&K: oscilador armónico, amortiguado y forzado |
| [U11](u11-materiales-magneticos.ipynb) Materiales magnéticos | Campos magnéticos estáticos: magnetización, campo H, ferromagnetismo | — | — |
| [U12](u12-maxwell.ipynb) Maxwell | Campos dependientes del tiempo: ecuaciones de Maxwell; Ondas electromagnéticas | Marsden-Tromba: aplicaciones de Stokes y Gauss a la física | — |

## Si quieres más ejercicios de un tema

- **Gauss y potencial (U02-U03).** Son los temas del primer parcial y los que más se repiten. En Alonso-Finn, haz
  todos los problemas de esferas y cilindros con densidad no uniforme; son el "tipo parcial" por excelencia.
- **Circuitos (U06, U10).** Practica escribiendo **siempre** las ecuaciones de Kirchhoff, aunque el circuito se pueda
  reducir con serie y paralelo: en el parcial suelen poner uno que no se puede reducir.
- **Inducción (U09).** El error más frecuente es el sentido de la corriente. Para cada problema, dibuja el campo
  original, di si el flujo sube o baja y dibuja el campo inducido antes de usar la mano derecha.

## Sobre los ejercicios

Los ejercicios marcados *tipo parcial* imitan el estilo de los bancos de ejercicios y parciales
que circulan en los cursos de la UNAL (qué se pregunta y con qué dificultad), con enunciados
escritos para estos cuadernos. No son copias de exámenes reales.
