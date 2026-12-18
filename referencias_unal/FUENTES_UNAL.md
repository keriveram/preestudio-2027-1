# Material real de cursos de la UNAL: qué enseña y cómo ajustar el sitio

Resumen que escribió Claude de material de cursos que circula entre estudiantes: clases, bancos de ejercicios y complementos de parcial de cursos de la UNAL Bogotá de años anteriores. No hay texto copiado, solo una descripción del contenido, el orden y el estilo. **Lo que diga este archivo manda sobre los temarios genéricos de TEMARIO.md** cuando se trate del orden, del énfasis o del estilo de los ejercicios.

Regla para todo el sitio: los ejercicios "tipo parcial" deben imitar el **estilo** descrito aquí (problemas largos de varios pasos, hallar parámetros, justificar), nunca copiar enunciados.

---

## Oscilaciones y Ondas: el curso real (UNAL Bogotá, 2020; el profesor era del Grupo de Óptica Aplicada)

Unas 27 clases. Desde la clase 12 la numeración de los archivos está corrida en uno, porque hubo un parcial. **Orden real del curso:**

1. Oscilaciones libres: péndulo y resorte. Energía potencial U(θ) = mgL(1 − cos θ) y su aproximación de ángulos pequeños con la serie de Taylor de cos θ. "Región de pequeñas oscilaciones" en la gráfica de U.
2. Energía del oscilador armónico y del oscilador amortiguado: energía promedio en un periodo y decaimiento.
3. Oscilador amortiguado y forzado: solución estacionaria, amplitud y fase contra ω, energía promedio, aproximación de amortiguamiento débil. Usaba simulaciones en MATLAB para la amplitud y la fase.
4. Osciladores acoplados, dos clases. La segunda es explícitamente el **método matricial** (valores y vectores propios): conexión directa con Álgebra Lineal.
5. Sistemas de N osciladores y paso a la cuerda (clases en .ppsx que no se pudieron leer; se supone el temario estándar).
6. **Primer parcial** (hacia la clase 12).
7. Cuerda pulsada con extremos fijos: modos normales y **cálculo de los coeficientes de los modos a partir de la condición inicial**. Aquí aparece Fourier por primera vez, motivado físicamente. Ejemplos: la cuerda de saltar lazo y la guitarra (frecuencias de las 6 cuerdas). Tarea típica: determinar la tensión de las cuerdas de una guitarra a partir de su densidad y su longitud.
8. Cuerdas con extremos libre-fijo y libre-libre.
9. Barra en voladizo (cantiléver) y diapasón: modos con funciones hiperbólicas.
10. Columnas de aire: tubos cerrado-abierto y abierto-abierto.
11. Membranas rectangulares y circulares, con **funciones de Bessel** y tabla de ceros.
12. Análisis de Fourier: tren de pulsos rectangulares, serie trigonométrica.
13. Análisis espectral: serie de Fourier exponencial y representación espectral.
14. Ondas progresivas f(x ± vt), ondas estacionarias como suma de progresivas, **dispersión** (prisma; cadena de N osciladores), paquetes de onda. Usaba simulaciones de PhET.
15. **Segundo parcial.**
16. Reflexión y transmisión de pulsos (onda "virtual" para la frontera) y de señales armónicas, en dos clases, la segunda con **impedancia**.
17. Ondas en 2D y 3D: ondas planas y esféricas, con ejercicios numéricos.
18. Ondas acústicas: deducción de la ecuación de onda en un fluido (presión y densidad), velocidad del sonido en distintos medios, reflexión y refracción de ondas acústicas planas.
19. Polarización de ondas transversales (lineal, circular).
20. Interferencia: experimento de Young, N rendijas, luz láser frente a luz solar.

**Ajustes recomendados a la sección `oscilaciones/`:**
- En U01 y U02, dar más peso a la **energía** (promedio en un periodo, decaimiento, energía en estado estacionario). El curso la trata en cada tipo de oscilador.
- En U03 y U04, hacer explícito el **método matricial**, con un recuadro de conexión con Álgebra Lineal (ya está en el brief).
- Antes de Fourier abstracto, presentar la **cuerda pulsada**: coeficientes de los modos a partir de la forma inicial. Que U08A arranque con ese problema.
- Agregar o reforzar como NÚCLEO: cuerdas con distintas condiciones de frontera, **tubos** y **membranas con Bessel** (con simulación de modos de una membrana circular, usando `scipy.special.jn_zeros`).
- **Reflexión, transmisión e impedancia** debe ser NÚCLEO, no profundización.
- **La última parte del curso real es óptica ondulatoria (polarización e interferencia de Young y de N rendijas), no guías de onda ni líneas de transmisión.** Cambia U10: NÚCLEO = ondas planas y esféricas, polarización e interferencia (con simulación del patrón de N rendijas). Guías de onda y líneas de transmisión pasan a PROFUNDIZACIÓN. Anótalo en DECISIONES.md.
- Ejercicios "tipo tarea" con objetos reales: la guitarra, un tubo de órgano, un diapasón de 500 Hz.
- Conexión con el laboratorio: el RLC de la Práctica 11 (ver LAB_MEDICIONES_EM.md) es el oscilador forzado de U02.

---

## Electricidad y Magnetismo: estilo de los parciales (complementos de parcial de cursos anteriores)

Los "complementos" son problemas para la casa que acompañaban cada parcial: **dos problemas largos de varios incisos, con pesos (60 % / 40 %)**. A veces había un inciso opcional con gráficas hechas en software. Qué preguntaban:

- **Superposición con cavidades:** un cilindro infinito con carga volumétrica uniforme y un agujero cilíndrico descentrado. Se pide el campo dentro del agujero (resulta uniforme) y el potencial en su centro. Técnica: cilindro lleno más cilindro de carga opuesta.
- **Condensador desconectado al que se le separan las placas:** nueva capacitancia, nuevo voltaje, energía antes y después, densidad de energía. Se pide comparar energías e interpretar de dónde sale la diferencia (el trabajo de separar las placas).
- **Carga en un resorte dentro de un campo magnético uniforme:** ecuaciones de movimiento en x, y, z; frecuencia en z; frecuencias en el plano xy en términos de ω₀ = √(k/m) y de la frecuencia de ciclotrón qB/m; solución con la variable compleja α = x + iy; trayectorias. **Mezcla E&M, oscilaciones y números complejos.**
- **Bobinas de Helmholtz:** el campo sobre el eje de dos espiras coaxiales, la **expansión en serie de potencias hasta orden 2** alrededor del centro, y la condición de separación (b = R) que anula el término cuadrático y hace el campo casi uniforme. **Mezcla Biot-Savart con series de Taylor de Cálculo Integral.**

**Ajustes recomendados a la sección `em/`:**
- La evaluación final debe tener este formato: 2 o 3 problemas largos con incisos encadenados, al menos uno que cruce materias (complejos, oscilaciones o Taylor).
- U02 (Gauss) y U03 (Potencial): incluir un ejercicio de superposición con cavidad descentrada.
- U04 o U05: el condensador aislado al que se le cambia la separación, con el balance de energía.
- U07 u U08: una carga en un campo magnético combinada con un resorte (el movimiento ciclotrónico como caso límite), resuelta con α = x + iy, y una simulación de trayectorias con deslizadores de ω₀ y ω_c.
- U08: bobinas de Helmholtz con la expansión de Taylor, y una gráfica de B(x) para varias separaciones b/R. Conecta con la Práctica 9 (bobina plana) del laboratorio.
- En ese material hay notas de clase de dos profesores de E&M para físicos de la UNAL, que no se resumieron aquí. El nivel coincide con Purcell / Griffiths caps. 1-7, así que se mantiene el supuesto del temario.

---

## Cálculo Integral: bancos de ejercicios de un profesor de la UNAL (2020-1)

Cuatro bancos: (1) concepto de la integral, (2) técnicas de integración, (3) aplicaciones de la integral, (4) polares, sucesiones y series. Los ejercicios marcados como "tipo examen" eran los de parcial. **Estilo:**

- **Hallar un parámetro** que cumpla una condición: la pendiente m tal que la región entre una recta y una parábola tenga cierta área; la recta y = c que divide una región en dos de igual área.
- **Funciones definidas por propiedades**: f continua con f(3x) = 5f(x), por ejemplo, y calcular una integral a partir de otra. Preguntas teóricas sobre el TFC con funciones definidas por integrales.
- Interpretación geométrica de integrales (calcular el valor por área sin primitivas); sumatorias desarrolladas.
- **Volúmenes de revolución alrededor de rectas que no son ejes** (un disco que gira alrededor de x = 3: un toro), regiones infinitas con volumen finito, sólidos con secciones transversales conocidas.
- Una curva definida por una condición de áreas iguales.
- Longitud de arco (demostrar la circunferencia de un círculo), trabajo, **ecuaciones paramétricas**.
- Polares: identificar puntos equivalentes, demostrar que r = a sen θ + b cos θ es un círculo, emparejar ecuaciones con gráficas sin calculadora, áreas de superficies de revolución.
- Series: **verdadero o falso con contraejemplo**, límites del tipo (1 + f)^{1/f} → e, problemas aplicados (una pelota que rebota: serie geométrica), Taylor alrededor de centros distintos de 0 (cos x en π, sen x en π/3).

**Ajustes recomendados a la sección `integral/`:**
- **Falta: ecuaciones paramétricas** (curvas paramétricas, tangentes, área y longitud de arco en paramétricas). El banco de aplicaciones las incluye y el TEMARIO no. Agrega una página `U4B Curvas paramétricas` junto a polares (o un bloque dentro de U4), y una conexión con Vectorial U06, que usa curvas parametrizadas.
- Revisa las unidades ya hechas y, donde no estén, agrega al menos un ejercicio de cada uno de estos tipos: hallar un parámetro, una función definida por propiedades, un volumen alrededor de una recta desplazada, un verdadero o falso con contraejemplo y Taylor con centro distinto de 0.
- La evaluación final debe tener este sabor: menos cálculo mecánico, más "halle c tal que" y "justifique".

---

## Cálculo Vectorial

Para esta materia solo había libros (Apostol vol. 2 y Marsden-Tromba), ningún material propio de la UNAL. **Se mantiene el TEMARIO.** Ajuste menor: como los parciales de E&M usan expansiones de Taylor de campos (Helmholtz), conviene que U02 o U03 incluya Taylor de primer y segundo orden en varias variables (el hessiano) como NÚCLEO, si no está.

## Probabilidad y Estadística

Hay diapositivas semanales de un curso de **Probabilidad (2015178)** del Depto. de Estadística (2020-II), que es otra asignatura, más formal que la 1000013, además de Ross y DeGroot con solucionario. **No cambies el temario por eso.** Úsalo como referencia de profundización en conteo, variables aleatorias y modelos. El aporte más útil para esta materia son los **resultados reales del laboratorio** (ver LAB_MEDICIONES_EM.md): regresión ponderada, χ² reducido, media ponderada e incertidumbre interna y externa. Úsalos como ejemplos en U08 y U10 en lugar de, o además de, los datos simulados.

Los dos libros de referencia (títulos revisados el 17 dic 2026): Ross, *A First Course in Probability* (1998), que es un libro de probabilidad (conteo, condicional, variables aleatorias, modelos, teoremas límite), y DeGroot, *Probability and Statistics* (1986), que cubre además la inferencia (estimación, intervalos, pruebas, regresión), con su solucionario. Se citan así en las referencias de Probabilidad.
