# Progreso

Lista de verificación de cada página del sitio. Una casilla se marca solo cuando la página:
(1) existe, (2) su cuaderno se ejecutó de principio a fin sin errores, (3) el libro compila con
ella y (4) se hizo commit y push.

Si la sesión se corta: leer este archivo y `DECISIONES.md`, y seguir desde la **primera casilla
sin marcar**.

## Paso 1 — Planeación
- [x] TEMARIO.md, PROGRESO.md, DECISIONES.md, CLAUDE.md

## Paso 2 — Esqueleto
- [x] Configuración del Jupyter Book (`book/_config.yml`, `book/_toc.yml`), estilos y herramientas de construcción
- [x] Workflow de despliegue (`.github/workflows/deploy.yml`), `requirements.txt`, README
- [x] Portada: cómo usar el sitio, mapa de conexiones, plan de vacaciones por semanas
- [x] Módulo 0 — Diagnóstico general (`modulo0/diagnostico-general`)
- [x] Módulo 0 — Python mínimo (`modulo0/python-minimo`)
- [x] Módulo 0 — Índice de mini-repasos (`modulo0/repasos/index`)
- [x] Mini-repaso: límites
- [x] Mini-repaso: derivadas
- [x] Mini-repaso: trigonometría
- [x] Mini-repaso: álgebra
- [x] Mini-repaso: vectores
- [x] Mini-repaso: números complejos
- [x] Mini-repaso: Newton y energía
- [x] Mini-repaso: sistemas lineales y valores propios

## Paso 3.1 — Cálculo Integral (`integral/`)
- [x] Presentación (`index`)
- [x] Mini-diagnóstico (`diagnostico`)
- [x] U1A Primitivas, sumatorias y sumas de Riemann
- [x] U1B Integral definida, TFC e integración numérica
- [x] U2A Sustitución e integración por partes
- [x] U2B Integrales trigonométricas y sustitución trigonométrica
- [x] U2C Fracciones parciales, sustituciones especiales e impropias
- [x] U3A Área entre curvas y volúmenes
- [x] U3B Longitud de arco, superficies, masa, trabajo e intro a EDO
- [x] U4 Coordenadas polares
- [x] U5A Sucesiones y series: criterios
- [x] U5B Series alternantes, de potencias y Taylor
- [x] Formulario
- [x] Evaluación final
- [x] Referencias

## Paso 3.2 — Cálculo Vectorial (`vectorial/`)
- [x] Presentación (`index`)
- [x] Mini-diagnóstico (`diagnostico`)
- [x] U01 Funciones de varias variables y derivadas parciales
- [x] U02 Gradiente, derivada direccional y regla de la cadena
- [x] U03 Máximos, mínimos y multiplicadores de Lagrange
- [x] U04 Integrales dobles
- [x] U05 Integrales triples y cambio de variables
- [x] U06 Campos vectoriales e integrales de línea
- [x] U07 Teorema de Green
- [x] U08 Divergencia y rotacional
- [x] U09 Superficies paramétricas e integrales de superficie
- [x] U10 Teoremas de Stokes y Gauss
- [x] Formulario
- [x] Evaluación final
- [x] Referencias

## Paso 3.3 — Electricidad y Magnetismo (`em/`)
- [x] Presentación (`index`)
- [x] Mini-diagnóstico (`diagnostico`)
- [x] U01 Ley de Coulomb y campo eléctrico
- [x] K1 Kit justo a tiempo: flujo
- [x] K2 Kit justo a tiempo: divergencia
- [x] U02 Ley de Gauss
- [x] K3 Kit justo a tiempo: integral de línea y gradiente
- [x] U03 Potencial eléctrico
- [x] U04 Conductores y capacitancia
- [x] U05 Dieléctricos
- [x] U06 Corriente, resistencia y circuitos DC
- [x] U07 Campo magnético y fuerza de Lorentz
- [x] K4 Kit justo a tiempo: rotacional y circulación
- [x] U08 Biot-Savart y ley de Ampère
- [x] U09 Inducción: Faraday, Lenz e inductancia
- [x] U10 Circuitos RL, LC y RLC
- [x] U11 Materiales magnéticos
- [x] U12 Ecuaciones de Maxwell
- [x] Formulario
- [x] Evaluación final
- [x] Referencias

## Paso 3.3b — Nivelación de entrada (ver `NIVELACION.md`)
Hacer justo después de terminar E&M y antes de Oscilaciones.
- [x] Módulo 0: repaso nuevo "Funciones elementales y sus gráficas"
- [x] Módulo 0: repaso nuevo "Geometría analítica 2D y 3D"
- [x] Módulo 0: repaso nuevo "Aproximaciones lineales y de orden 2"
- [x] Módulo 0: repaso nuevo "Kit mínimo de integrales para empezar"
- [x] Módulo 0: repaso nuevo "Conjuntos y conteo básico"
- [x] Módulo 0: repaso nuevo "Unidades SI, prefijos y órdenes de magnitud"
- [x] Módulo 0: diagnóstico general ampliado con los temas nuevos
- [x] Cálculo Integral: diagnóstico ampliado (10-12) + página `nivelacion`
- [x] Cálculo Vectorial: diagnóstico ampliado (10-12) + página `nivelacion`
- [x] E&M: diagnóstico ampliado (10-12) + página `nivelacion`

## Paso 3.4 — Oscilaciones y Ondas (`oscilaciones/`)
- [x] Presentación (`index`)
- [x] Mini-diagnóstico ampliado (`diagnostico`, 10-12 preguntas, ver NIVELACION.md)
- [x] Nivelación de entrada (`nivelacion`, ver NIVELACION.md)
- [x] P1 Números complejos y fasores
- [x] P2 EDO lineales de 2.º orden
- [x] U01 Osciladores libres y amortiguados
- [x] U02 Oscilador forzado y resonancia
- [x] U03 Dos osciladores acoplados
- [x] U04 Dos osciladores amortiguados y forzados
- [x] U05 N osciladores acoplados
- [x] U06 Redes forzadas
- [x] U07 Límite continuo: ecuación de onda
- [x] U08A Series de Fourier desde cero
- [x] U08B Transformada de Fourier, paquetes e incertidumbre
- [x] U09 Ondas sonoras
- [x] U10 Ondas electromagnéticas
- [x] Formulario
- [x] Evaluación final
- [x] Referencias

## Paso 3.5 — Probabilidad y Estadística (`probabilidad/`)
- [x] Presentación (`index`)
- [x] Mini-diagnóstico ampliado (`diagnostico`, 10-12 preguntas, ver NIVELACION.md)
- [x] Nivelación de entrada (`nivelacion`, ver NIVELACION.md)
- [x] U01 Conceptos básicos, variables y escalas
- [x] U02 Datos de una variable
- [x] U03 Datos de dos variables y correlación
- [x] U04 Probabilidad
- [x] U05 Variables aleatorias
- [x] U06A Modelos discretos
- [x] U06B Modelos continuos
- [x] U07 Muestreo y teorema central del límite
- [x] U08 Estimación e intervalos de confianza
- [x] U09 Pruebas de hipótesis
- [x] U10 Regresión lineal simple
- [x] Formulario
- [x] Evaluación final
- [x] Referencias

## Paso 4 — Integración con el material real de la UNAL (`referencias_unal/`)
Hacer después de terminar las cinco materias. En cada casilla: aplicar los ajustes de
`FUENTES_UNAL.md` y los recuadros de `LAB_MEDICIONES_EM.md` que correspondan, reconstruir los
cuadernos tocados, compilar, anotar en DECISIONES.md qué cambió, commit y push.
- [x] Cálculo Integral: nueva página U4B Curvas paramétricas + ejercicios tipo banco UNAL en las unidades y en la evaluación final
- [x] Cálculo Vectorial: Taylor de 2.º orden en varias variables (NÚCLEO) y revisión de conexiones con E&M
- [x] E&M: recuadros 🧪 del laboratorio en U01-U10 (los que se escribieron sin el archivo) y problemas tipo complemento (cavidad, condensador aislado, carga + resorte en B, Helmholtz)
- [x] E&M: página de cierre `em/laboratorio` — "Lo que hicimos en el lab, explicado" (12 prácticas + hilos entre prácticas + simulación RLC con R interna)
- [x] E&M: evaluación final con formato de complemento (2-3 problemas largos, uno que cruce materias)
- [x] Oscilaciones: ajustes del curso real (energía, método matricial, cuerda pulsada antes de Fourier, Bessel, impedancia, U10 con polarización e interferencia como NÚCLEO) y recuadro 🧪 Lab 11 en U02
- [x] Probabilidad: ejemplos con resultados reales del laboratorio en U08 y U10

## Paso 5 — Materia extra: Mecánica Analítica I (`analitica/`, ver `referencias_unal/MECANICA_ANALITICA_I.md`)
Para un amigo de Orizo (la ve en 2027-1); va después del Paso 4. Sección propia al final del sitio.
- [x] Presentación (`index`)
- [x] Diagnóstico (`diagnostico`, 10-12 preguntas, ver NIVELACION.md)
- [x] Nivelación de entrada (`nivelacion`, incluye mini-kit de EDO)
- [x] U01 Espacio de configuración y ligaduras
- [x] U02 Trabajo virtual y principio de D'Alembert
- [x] U03 Ecuaciones de Euler-Lagrange (flujo SymPy → animación)
- [x] U04 Multiplicadores de Lagrange y fuerzas no conservativas
- [x] U05 Lagrangiano electromagnético y fuerzas impulsivas
- [x] U06 Simetrías, Noether y gauge
- [x] U07 Cálculo variacional y ecuaciones de Euler
- [x] U08 Problemas variacionales clásicos (braquistócrona, catenaria, geodésicas, Dido)
- [x] U09 Principio de Hamilton, Legendre y hamiltoniano
- [x] U10 Ecuaciones de Hamilton y espacio de fases
- [x] U11 Dos cuerpos, fuerza central y potencial efectivo
- [x] U12 Movimiento planetario, Kepler, Bertrand y virial
- [x] U13 Dispersión y sección eficaz (Rutherford)
- [x] U14 Sistemas rotantes y fuerzas ficticias
- [x] U15 Tensor de inercia y ecuaciones de Euler
- [x] U16 Ángulos de Euler, trompo y giroscopio
- [x] Formulario
- [x] Parcial 1 (Cap. 1)
- [x] Parcial 2 (Cap. 2)
- [x] Parcial 3 (Caps. 3-4)
- [ ] Referencias

## Cierre
- [ ] Revisión final: enlaces entre unidades, recuadros de conexión en ambos lados, compilación sin advertencias graves
