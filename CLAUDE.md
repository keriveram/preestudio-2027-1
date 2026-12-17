# CLAUDE.md — Sitio de preestudio 2027-1

Este archivo es el brief del proyecto. Léelo completo al inicio de cada sesión, antes de hacer cualquier cosa. Después lee PROGRESO.md y DECISIONES.md (si existen) y continúa desde la primera unidad sin marcar.

## Material de apoyo de la UNAL

Si existe `fuentes/FUENTES_UNAL.md`, léelo antes de escribir o revisar cualquier unidad. Es un resumen del material real de cursos de la UNAL (clases, talleres, complementos de parciales) que tengo en mi Drive. Úsalo para dos cosas: ajustar el orden y el énfasis de los temas, y escribir ejercicios con el estilo y el nivel de los parciales de la U. Lo que diga ahí manda sobre los temarios genéricos de abajo. Si aparece en una sesión posterior, revisa las unidades ya hechas contra ese archivo y anota en DECISIONES.md qué cambiaste.

## Brief

Soy estudiante de Física en la Universidad Nacional de Colombia (sede Bogotá, plan del Acuerdo 016 de 2012). Acabo de aprobar Cálculo Diferencial, Álgebra Lineal y Mecánica Newtoniana. Quiero adelantar en vacaciones las materias que voy a ver juntas en 2027-1. El objetivo no es reemplazar las clases: es llegar el primer día sabiendo de qué se trata cada tema, con la intuición armada y los prerrequisitos frescos, para no ir detrás del ritmo como me pasó antes.

Vas a trabajar sin que yo esté mirando. No te detengas a pedirme aprobación: cuando tengas que decidir algo, toma la opción más razonable, anótala en DECISIONES.md y sigue.

MATERIAS
1. Cálculo Integral en una Variable (2015556, 4 créditos)
2. Cálculo Vectorial (2015162, 4 créditos)
3. Electricidad y Magnetismo (2016657, 3 créditos)
4. Oscilaciones y Ondas (2016682, 3 créditos)
5. Probabilidad y Estadística Fundamental (1000013, 3 créditos)

FORMATO: UN SOLO SITIO, VARIOS MÓDULOS
- Un repositorio (este) con un Jupyter Book publicado en GitHub Pages. Es un solo sitio con barra lateral: una portada y una sección por materia. Cada unidad es una página (un cuaderno .ipynb). No hagas una página gigante, porque sería lenta en el celular y Colab no la aguanta.
- Cada página tiene un botón "Abrir en Colab" para correr las simulaciones con deslizadores. En el sitio estático se ve la gráfica sin interacción.
- Los quices deben funcionar también en el sitio estático, sin kernel. Usa jupyterquiz u otra opción en JavaScript que se califique sola y no muestre las respuestas a simple vista.
- Las pistas y soluciones van en bloques <details> plegados (Pista 1, Pista 2 más fuerte, Solución completa), que funcionan en Jupyter, Colab y el sitio.
- Despliegue con GitHub Actions (workflow en .github/workflows). Incluye requirements.txt y dime en el README qué instalar para correrlo local.

PORTADA DEL SITIO
- Cómo usar el sitio, en pocas líneas.
- Mapa de conexiones entre materias (ver abajo), como diagrama.
- Plan sugerido de vacaciones por semanas. Respeta las cadenas de prerrequisitos (Integral → Vectorial → E&M) y prioriza lo que más pesa al inicio del semestre.

MÓDULO 0 (COMÚN, VA PRIMERO)
- Diagnóstico general único: 20-25 preguntas que cubran los prerrequisitos de las cinco materias (derivadas, límites, trigonometría, álgebra, vectores, números complejos, Newton/energía, sistemas lineales y valores propios). Que se califique solo y, según el resultado, diga qué repasar y enlace a un mini-repaso de cada tema. Cada materia trae además un mini-diagnóstico de 5 preguntas, solo con lo específico de ella.
- "Python mínimo para estos cuadernos": numpy, matplotlib e ipywidgets en 20 minutos, para que pueda leer y modificar las simulaciones.

ESTRUCTURA DE CADA UNIDAD
- Idea conceptual primero (por qué importa, intuición física), después la formalización.
- Marca qué es NÚCLEO (lo mínimo para llegar bien a clase) y qué es PROFUNDIZACIÓN (si me sobra tiempo).
- Ecuaciones en LaTeX.
- Ejemplos resueltos paso a paso.
- Ejercicios de más fácil a más difícil, marcando cuáles puedo saltarme porque repiten técnica.
- Pistas escalonadas ocultas (pista 1, pista 2 más fuerte, solución completa).
- Errores comunes: 2-4 trampas típicas del tema.
- Al menos una simulación o visualización en Python (matplotlib + ipywidgets, con deslizadores para cambiar parámetros). Todas las gráficas con números en los ejes.
- Quiz corto que se califique solo.
- Tarjetas de repaso: 5 ideas o fórmulas clave de la unidad, para repasar rápido días después.

POR MATERIA, ADEMÁS
- Formulario de una página, imprimible.
- Evaluación final tipo parcial, con soluciones ocultas.
- Referencias: estos libros los tengo: Stewart (Cálculo de una variable), Apostol vol. 1 y 2, Spivak, Marsden-Tromba, Ross, DeGroot, French (Newtonian Mechanics), Kleppner-Kolenkow y Alonso-Finn. Cuando remitas a uno, nombra la sección por su tema y no inventes números de página.

TEMARIOS

Cálculo Integral en una Variable
(Fuente: ficha de asignatura de Cálculo Integral, Facultad de Ingeniería UNAL Bogotá, 2008-2010. Es el curso de servicio del Depto. de Matemáticas y puede variar un poco con el profe.)
1. La integral: primitivas y problemas de valor inicial, sumatorias, área, sumas de Riemann, integral definida y propiedades, teoremas del valor medio y fundamental del cálculo, integración numérica (trapecio y Simpson).
2. Métodos de integración: sustitución, por partes, trigonométricas y sustitución trigonométrica, fracciones parciales, sustituciones especiales, integrales impropias.
3. Aplicaciones: área entre curvas, volúmenes (secciones, discos, arandelas, cascarones), longitud de arco, área de superficies de revolución, momentos y centros de masa, trabajo, introducción a EDO.
4. Coordenadas polares: gráficas, área y longitud de arco.
5. Sucesiones y series: convergencia, series geométricas y telescópicas, criterios (integral, comparación, razón, raíz), series alternantes, convergencia absoluta y condicional, series de potencias (incluye Taylor).

Cálculo Vectorial
(Fuente: descripción del catálogo del SIA, UNAL Bogotá. No trae temas detallados; complétalo con el temario estándar, p. ej. Stewart o Marsden-Tromba, y anota en DECISIONES.md qué supusiste.)
Derivadas de campos escalares y vectoriales (derivadas parciales, gradiente, regla de la cadena, máximos y mínimos, multiplicadores de Lagrange), integrales dobles y triples (cambio de variables; coordenadas polares, cilíndricas y esféricas), integrales de línea y de superficie, rotacional y divergencia, y los teoremas de Green, Gauss y Stokes con aplicaciones.

Electricidad y Magnetismo (para físicos)
(No hay programa oficial publicado. Usa el temario estándar de un primer curso de E&M para físicos, nivel Purcell / Griffiths caps. 1-7, y anota en DECISIONES.md qué supusiste.)
Ley de Coulomb y campo eléctrico; ley de Gauss; potencial eléctrico; conductores y capacitancia; dieléctricos; corriente, resistencia y circuitos DC (incluye RC); campo magnético y fuerza de Lorentz; Biot-Savart y ley de Ampère; inducción (Faraday, Lenz), inductancia y circuitos RL, LC y RLC; materiales magnéticos; ecuaciones de Maxwell en forma integral y diferencial.
Importante: veo Cálculo Vectorial al mismo tiempo, y en Vectorial Gauss y Stokes llegan al final del semestre, mientras que E&M los usa desde la semana 2. Por eso el módulo de E&M debe traer un "kit de cálculo vectorial justo a tiempo": flujo, integral de línea, divergencia y rotacional explicados de forma intuitiva justo antes de la unidad donde se usan, enlazando a la unidad completa de Vectorial.

Oscilaciones y Ondas
(Fuente: notas de clase "Oscilaciones y Ondas" de Alicia Guerrero de Mesa, Depto. de Física UNAL Bogotá, 2005, pensadas para este curso. Es un temario tipo Crawford / French.)
1. Osciladores libres de un grado de libertad (péndulo, resorte, circuito LC) y amortiguados (energía, factor de calidad Q).
2. Oscilador amortiguado y forzado: transitorio y estacionario, resonancia, potencia absorbida, superposición.
3. Dos osciladores acoplados: modos normales, determinante secular, pulsaciones e intercambio de energía.
4. Dos osciladores amortiguados y forzados: absorción resonante, coordenadas normales.
5. N osciladores acoplados: condiciones de frontera, espectro de frecuencias, relaciones de dispersión.
6. Redes forzadas: rango dispersivo y reactivo.
7. Límite continuo: ecuación de onda, Klein-Gordon, ondas viajeras y evanescentes.
8. Análisis de Fourier, paquetes de onda, modulación, relaciones de incertidumbre.
9. Ondas sonoras: cuerdas, membranas, tubos, sonido musical.
10. Ondas electromagnéticas: líneas de transmisión, polarización, medios conductores, guías de onda.
Importante: todavía no he visto Ecuaciones Diferenciales (es de 5.º semestre). Incluye al inicio un mini-módulo de EDO lineales de 2.º orden con coeficientes constantes y de números complejos/fasores. Las series de Fourier se construyen desde cero en este módulo, porque no están en el temario de Integral. La unidad 10 márcala como "después de ver Maxwell en E&M".

Probabilidad y Estadística Fundamental
(Fuente: ficha de asignatura UNAL Bogotá, Depto. de Estadística, 2008.)
1. Conceptos básicos, tipos de variables y escalas de medida.
2. Datos de una variable: tablas, gráficos, centro, localización, dispersión, forma, atípicos.
3. Datos de dos variables y correlación.
4. Probabilidad: espacio muestral, conteo, probabilidad condicional, independencia, Bayes.
5. Variables aleatorias: función de probabilidad, distribución, densidad, esperanza, varianza, percentiles.
6. Modelos: Bernoulli, binomial, hipergeométrica, Poisson, uniforme, exponencial, normal.
7. Muestreo y distribuciones muestrales, teorema central del límite.
8. Estimación puntual e intervalos de confianza, tamaño de muestra.
9. Pruebas de hipótesis (media, proporción, varianza, dos poblaciones, valor p).
10. Regresión lineal simple.
Bibliografía de la ficha: Devore, Navidi. Haz los ejemplos con datos de física cuando se pueda (errores de medición, ajustes de laboratorio, péndulos).

CONEXIONES ENTRE MATERIAS (señálalas con un recuadro en ambas unidades que se tocan)
- Vectorial ↔ E&M: divergencia, rotacional, Gauss y Stokes (ver el kit justo a tiempo).
- E&M ↔ Oscilaciones: circuitos LC y RLC son el mismo oscilador amortiguado y forzado; ondas EM al final.
- Integral ↔ Oscilaciones: integrales de productos de senos y cosenos (base de la ortogonalidad de Fourier), integración numérica, series de Taylor para ángulos pequeños.
- Álgebra Lineal (ya aprobada) ↔ Oscilaciones: modos normales = valores y vectores propios; el determinante secular es el polinomio característico.
- Integral ↔ Probabilidad: densidades, esperanza y varianza como integrales; integrales impropias en la normal y la exponencial.
- Estadística ↔ laboratorios: ajustes por mínimos cuadrados, propagación de errores.

FLUJO DE TRABAJO (VAS A TRABAJAR SOLO)
1. Primero crea TEMARIO.md (el temario detallado que vas a cubrir por materia y unidad), PROGRESO.md (una lista de verificación con cada página del sitio) y DECISIONES.md. Haz commit y push. No esperes mi aprobación; lo reviso después.
2. Crea el esqueleto: Jupyter Book, workflow de despliegue, portada, plan semanal, mapa de conexiones y módulo 0. Verifica que el libro compile. Commit y push.
3. Construye las materias en este orden: Cálculo Integral, Cálculo Vectorial, Electricidad y Magnetismo, Oscilaciones y Ondas, Probabilidad y Estadística. Hazlo unidad por unidad. Después de cada unidad: ejecuta el cuaderno de principio a fin sin errores, compila el libro, marca la unidad en PROGRESO.md y haz commit y push. Así, si la sesión se corta, no se pierde nada.
4. Si la sesión se interrumpe y te digo "sigue", lee PROGRESO.md y DECISIONES.md y continúa desde la primera unidad sin marcar.
5. No subas al repositorio PDFs de libros ni material de otras personas. Todo el contenido debe ser original.
