# Materia extra: Mecánica Analítica I (2016679, 3 créditos)

**Para quién:** un amigo de Orizo que la ve en 2027-1. Orizo la ve más adelante (está en su plan para 5.º semestre), así que también le sirve. Va en el mismo sitio, en una sección propia al final, con el título "Extra: Mecánica Analítica I (5.º semestre)". En la portada, una línea aclara que no hace parte del plan de vacaciones de 2027-1 de Orizo.

**Fuente del temario:** el programa-calendario oficial del curso en la UNAL Bogotá, Departamento de Física, semestre 2019-2, que está en el Drive de Orizo. Abajo va el contenido programático **resumido por temas**, no copiado. **Este temario manda.** Evaluación de ese curso: 3 parciales (75 %), uno por bloque: Cap. 1, Cap. 2 y Caps. 3-4, más entregas de ejercicios (25 %). Bibliografía del programa: Goldstein (está en el Drive en inglés, 3.ª ed.), Chow, Lanczos, Marion y Hand-Finch.

## Prerrequisitos (para el diagnóstico y la nivelación, ver NIVELACION.md)
Mecánica Newtoniana completa (Newton, energía, momento angular, sistemas de partículas, fuerzas centrales a nivel básico, cuerpo rígido en un eje); Cálculo Vectorial (gradiente, coordenadas cilíndricas y esféricas, regla de la cadena en varias variables, derivadas parciales con la notación ∂L/∂q̇); Álgebra Lineal (matrices, matrices ortogonales y de rotación, valores y vectores propios: el tensor de inercia y los ejes principales); EDO de 2.º orden (cómo resolver o, al menos, reconocer las ecuaciones que salen); E&M básico para la Sec. 1.4 (fuerza de Lorentz, potenciales φ y **A**). El amigo puede estar viendo Ecuaciones Diferenciales al mismo tiempo, así que pon un mini-kit de EDO dentro de la `nivelacion`.

## Unidades (`analitica/`)
Capítulo 1. Formulación lagrangiana (primer parcial)
- **U01 Espacio de configuración y ligaduras:** coordenadas generalizadas, grados de libertad, clasificación de ligaduras (holónomas, no holónomas, reónomas, esclerónomas, isoperimétricas).
- **U02 Trabajo virtual y principio de D'Alembert:** fuerzas de ligadura frente a aplicadas, desplazamiento virtual, trabajo virtual, fuerza de inercia, principio de D'Alembert.
- **U03 Ecuaciones de Euler-Lagrange:** fuerza generalizada, lagrangiano L = T − V, ecuaciones de Euler-Lagrange en sistemas holónomos monógenos. Muchos ejemplos: péndulo, máquina de Atwood, cuenta en un aro que gira, péndulo con soporte móvil, péndulo doble.
- **U04 Multiplicadores de Lagrange y fuerzas no conservativas:** fuerzas de ligadura con multiplicadores, fuerzas pológenas o disipativas, sistemas no holónomos (el disco que rueda).
- **U05 Lagrangiano electromagnético y fuerzas impulsivas:** potenciales φ y **A**, L = ½mv² − qφ + q**v**·**A** y cómo reproduce la fuerza de Lorentz; fuerzas impulsivas y momento generalizado (canónico frente a cinético).
- **U06 Simetrías y leyes de conservación:** coordenadas cíclicas, teorema de Noether, invariancia gauge del lagrangiano.

Capítulo 2. Método variacional (segundo parcial)
- **U07 Cálculo variacional y ecuaciones de Euler:** funcionales, variación, valor estacionario, ecuación de Euler, segunda forma (identidad de Beltrami), ligaduras en el cálculo variacional.
- **U08 Problemas variacionales clásicos:** distancia mínima en el plano, **braquistócrona**, catenaria, superficie mínima de revolución, problema de Dido (isoperimétrico), geodésicas. Simulación obligatoria: carrera de bolitas por la recta, la parábola y la cicloide, con tiempos numéricos.
- **U09 Principio de Hamilton y hamiltoniano:** la acción, Euler-Lagrange desde el principio de Hamilton, momentos canónicos, transformada de Legendre, función hamiltoniana y su relación con la energía (cuándo H = E), coordenadas ignorables e integrales primeras.
- **U10 Ecuaciones de Hamilton:** deducción desde Euler-Lagrange, espacio de fases (retratos de fase con simulación: péndulo y separatriz), principio de mínima acción. Hamilton-Jacobi como PROFUNDIZACIÓN, igual que en el programa, donde es opcional.

Capítulos 3 y 4 (tercer parcial)
- **U11 Problema de dos cuerpos y fuerza central:** masa reducida, ecuaciones de movimiento, conservación del momento angular, **potencial efectivo** (simulación con deslizadores de energía y momento angular), ecuación de Binet, solución por cuadraturas.
- **U12 Movimiento planetario:** fuerza del inverso del cuadrado, órbitas cónicas, leyes de Kepler, teorema de Bertrand (órbitas cerradas) y del virial, estabilidad de órbitas circulares. Simulación: órbitas para potenciales 1/r y 1/r + ε/r², donde se ve la precesión.
- **U13 Dispersión:** sección eficaz, parámetro de impacto, dispersión de Rutherford (simulación de trayectorias hiperbólicas), sistema laboratorio frente a centro de masa, colisiones elásticas e inelásticas.
- **U14 Sistemas rotantes y fuerzas ficticias:** ejes fijos al cuerpo, sistemas no inerciales, fuerzas centrífuga, de Coriolis y de Euler. Ejemplo: el péndulo de Foucault (Orizo y sus compañeros propusieron un proyecto de Foucault en Newtoniana, así que es buen ejemplo motivador).
- **U15 Tensor de inercia y ecuaciones de Euler del cuerpo rígido:** D'Alembert en sistemas rotantes, tensor de inercia, ejes principales (diagonalización: conexión con Álgebra Lineal), elipsoide de inercia, momento angular, ecuaciones de Euler. Simulación: el teorema de la raqueta (inestabilidad del eje intermedio).
- **U16 Lagrangiano del cuerpo rígido:** ángulos de Euler, energía cinética del cuerpo rígido, precesión libre, trompo simétrico y giroscopio, nutación.

Además: `index`, `diagnostico` (10-12 preguntas), `nivelacion`, `formulario`, **tres** evaluaciones tipo parcial (`parcial-1` Cap. 1, `parcial-2` Cap. 2, `parcial-3` Caps. 3-4) con soluciones plegadas, y `referencias`.

## Herramienta propia de esta materia
Usa **SymPy** para que el estudiante vea cómo se obtienen las ecuaciones de Euler-Lagrange simbólicamente: definir L, aplicar `euler_equations` o derivar a mano con `diff`, y luego integrar numéricamente con `scipy.integrate.solve_ivp`. Presenta esto en U03 como un flujo de trabajo reutilizable ("del lagrangiano a la animación"). Agrega `sympy` a requirements.txt si no está.

## Conexiones
- Con Cálculo Vectorial (U03 de Vectorial: multiplicadores de Lagrange, que se usan en U04 de aquí) y con Cálculo Integral (U3B: longitud de arco, que es el funcional de la geodésica en U08).
- Con E&M (U05 de aquí: potenciales y fuerza de Lorentz).
- Con Oscilaciones (modos normales desde el lagrangiano; pequeñas oscilaciones). El programa de Analítica I no las incluye explícitamente, así que van como recuadro de conexión.
- Con Álgebra Lineal: tensor de inercia, rotaciones, ejes principales.
