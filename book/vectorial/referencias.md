# Referencias · Cálculo Vectorial

Libros de uso común en estos cursos. Las secciones se nombran por su tema (los números cambian entre ediciones y
traducciones). Para cada unidad, lo más útil va primero.

## Cómo usar cada libro

- **Stewart, *Cálculo de varias variables*.** El libro de trabajo: el orden de estas unidades es el
  suyo, con explicaciones directas y muchísimos ejercicios graduados. Úsalo para **practicar**; los
  impares tienen respuesta al final.
- **Marsden-Tromba, *Cálculo vectorial*.** Más geométrico y más cercano a la física: interpreta cada
  operador (la ruedita con aspas, el flujo de un fluido) y trae aplicaciones a la mecánica, la
  electrostática y los fluidos. Úsalo para **entender** los teoremas integrales y como segunda fuente
  de ejercicios.
- **Apostol, *Calculus*, vol. 2.** La teoría con todas las demostraciones (diferenciabilidad, Fubini,
  cambio de variables, Green, Stokes). Úsalo cuando quieras saber **por qué** algo es cierto o en qué
  hipótesis falla.
- **Kleppner-Kolenkow** y **Alonso-Finn** (vol. II, campos y ondas). Para las aplicaciones físicas:
  fuerzas conservativas y potencial, momentos de inercia, flujo eléctrico y ecuaciones de Maxwell.

## Por unidad

| Unidad | Stewart | Marsden-Tromba | Apostol, vol. 2 | Física |
|---|---|---|---|---|
| [U01](u01-derivadas-parciales.ipynb) Derivadas parciales | Funciones de varias variables; Límites y continuidad; Derivadas parciales; Planos tangentes y aproximaciones lineales | Diferenciación: gráficas y conjuntos de nivel, límites y continuidad, derivadas parciales iteradas | Cálculo diferencial de campos escalares: derivadas direccionales y parciales, diferenciabilidad | — |
| [U02](u02-gradiente-cadena.ipynb) Gradiente y cadena | La regla de la cadena; Derivadas direccionales y el vector gradiente | Propiedades de la derivada (cadena matricial); Gradientes y derivadas direccionales | Regla de la cadena, gradiente, matriz jacobiana, funciones implícitas | K&K: fuerza y gradiente de la energía potencial |
| [U03](u03-maximos-lagrange.ipynb) Extremos y Lagrange | Valores máximos y mínimos; Multiplicadores de Lagrange | Derivadas de orden superior: Taylor, extremos y hessiana, extremos restringidos | Máximos, mínimos y puntos de ensilladura; extremos condicionados | K&K: estabilidad del equilibrio |
| [U04](u04-integrales-dobles.ipynb) Integrales dobles | Integrales dobles sobre rectángulos; Integrales iteradas; Regiones generales; Coordenadas polares; Aplicaciones | Integrales dobles y triples: rectángulos, regiones generales, cambio de orden | Integrales múltiples: Fubini, áreas, aplicaciones, polares | K&K: momentos de inercia |
| [U05](u05-triples-cambio-variables.ipynb) Triples y jacobiano | Integrales triples; Cilíndricas; Esféricas; Cambio de variables en integrales múltiples | Fórmula de cambio de variables; cilíndricas y esféricas; centros de masa | Fórmula de transformación de integrales con el jacobiano | K&K: inercia de cilindros y esferas |
| [U06](u06-campos-integrales-linea.ipynb) Campos e integrales de línea | Campos vectoriales; Integrales de línea; Teorema fundamental de las integrales de línea | Integrales de trayectoria; integrales de línea; campos conservativos | Integrales de línea: trabajo, independencia del camino, campos gradientes | K&K: trabajo y fuerzas conservativas |
| [U07](u07-green.ipynb) Green | Teorema de Green | Teoremas integrales: teorema de Green | Teorema de Green en el plano; regiones múltiplemente conexas; número de giros | — |
| [U08](u08-divergencia-rotacional.ipynb) Divergencia y rotacional | Rotacional y divergencia | Divergencia y rotacional; identidades | Rotacional y divergencia y sus propiedades | K&K: el rotacional y las fuerzas conservativas |
| [U09](u09-integrales-superficie.ipynb) Integrales de superficie | Superficies paramétricas y sus áreas; Integrales de superficie | Superficies parametrizadas; área; integrales escalares y vectoriales sobre superficies | Integrales de superficie: producto vectorial fundamental, área | Alonso-Finn: flujo eléctrico y ley de Gauss |
| [U10](u10-stokes-gauss.ipynb) Stokes y Gauss | Teorema de Stokes; Teorema de la divergencia; Resumen del capítulo | Teoremas de Stokes y Gauss; aplicaciones a la física; formas diferenciales | Teorema de Stokes; teorema de la divergencia | Alonso-Finn: ecuaciones de Maxwell |

## Si quieres más ejercicios de un tema

- **Integrales múltiples (U04-U05).** Lo que más cuesta en los parciales es **plantear los límites**.
  En cada sección de Stewart, haz primero los ejercicios de "dibuja la región e invierte el orden" y
  solo después los de calcular.
- **Teoremas integrales (U07-U10).** El **resumen** al final del capítulo de cálculo vectorial de
  Stewart trae ejercicios mezclados donde hay que decidir qué teorema usar: es la mejor práctica para
  el último parcial. Marsden-Tromba tiene buenos problemas de física en los mismos capítulos.
- **Para E&M en paralelo.** El flujo (U09) y los teoremas (U10) se usan en E&M antes de verse aquí; si
  vas atrasado, el [kit justo a tiempo de E&M](../em/kit1-flujo.ipynb) tiene lo indispensable.

## Sobre los ejercicios

Los ejercicios marcados *tipo parcial* imitan el estilo de los bancos de ejercicios y parciales
que circulan en los cursos de la UNAL (qué se pregunta y con qué dificultad), con enunciados
escritos para estos cuadernos. No son copias de exámenes reales.
