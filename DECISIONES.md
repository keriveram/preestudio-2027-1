# Decisiones

Registro de las decisiones tomadas sin consultar, con su razón. Lo más reciente va al final de
cada sección. Si algo no te convence, cámbialo y anota aquí la nueva decisión.

## Proceso

1. **No existía `CLAUDE.md`** en el repositorio cuando empezó el trabajo (solo había un README
   de una línea). Tomé como guía las instrucciones del mensaje inicial y creé `CLAUDE.md` con
   un resumen del flujo de trabajo, para que una sesión futura que reciba "sigue" sepa qué hacer.
2. **Rama de trabajo**: todo se desarrolla y se sube a `claude/relaxed-einstein-2shn7s`. El
   sitio se publica desde `main` (ver "Despliegue"), así que para verlo en línea hay que fusionar
   esa rama en `main`.

## Herramientas

3. **Jupyter Book 1.x (basado en Sphinx), no Jupyter Book 2.** JB1 trae el botón "Abrir en
   Colab" (`launch_buttons.colab_url`), la barra lateral con secciones y es estable con
   cuadernos que ya traen sus salidas. JB2 (MyST-MD, Node.js) no ofrece el botón de Colab de la
   misma manera.
4. **Fuente en Markdown, cuadernos generados.** Cada unidad se escribe en `fuentes/<materia>/<página>.md`
   (Markdown con bloques ```` ```{code-cell} ```` y bloques ```` ```{quiz} ````). El script
   `herramientas/construir.py` convierte cada fuente en `book/<materia>/<página>.ipynb`, agrega
   la celda de configuración y el botón de Colab, **ejecuta el cuaderno de principio a fin** y
   guarda las salidas. Así el diff de cada unidad es legible y la ejecución queda verificada.
   No edites los `.ipynb` a mano: se sobrescriben.
5. **El sitio no ejecuta cuadernos al compilar** (`execute_notebooks: "off"`): usa las salidas
   guardadas. Razón: compilación rápida en GitHub Actions y en el computador, y el resultado
   visto en el sitio es exactamente el que se verificó localmente.
6. **Quices con un motor propio en JavaScript** (en vez de `jupyterquiz`). Razones: (a) en
   Colab no hay que instalar nada; (b) el diagnóstico necesita un puntaje global por tema con
   enlaces a los mini-repasos, cosa que `jupyterquiz` no hace; (c) acepta respuestas numéricas
   con coma decimal y fracciones (`0,5`, `1/3`, `2*pi`). Las preguntas y respuestas van
   codificadas en base64 dentro de la celda y de la salida, de modo que no se ven a simple
   vista ni en Colab ni en el sitio. En los archivos fuente (`fuentes/`) sí están en claro:
   son el material del autor, no el de estudio.
7. **Simulaciones**: cada simulación tiene dos celdas. La primera define la función de dibujo y
   la llama con valores por defecto (esa figura se ve en el sitio estático). La segunda llama a
   `interact(...)` con deslizadores; su salida se borra al construir (en el sitio no hay kernel),
   y en Colab o Jupyter aparecen los deslizadores al ejecutarla.
8. **Recuadros de conexión** como citas de Markdown que empiezan por "🔗 **Conexión**". Se ven
   como recuadro en el sitio (con estilo propio), en Jupyter y en Colab, cosa que no pasa con
   las "admonitions" de MyST.
9. **NÚCLEO / PROFUNDIZACIÓN** se marcan en los títulos de sección con 🟢 NÚCLEO y
   🔵 PROFUNDIZACIÓN. Los ejercicios llevan ★ (fácil), ★★ (medio), ★★★ (difícil) y ⏭️ cuando
   repiten técnica y se pueden saltar.
10. **Enlaces entre páginas relativos** (`../vectorial/u08-....ipynb`): funcionan en el sitio y
    en Jupyter local, y Sphinx avisa si alguno se rompe. En Colab no funcionan (Colab abre un
    cuaderno aislado); para eso está el sitio. Los enlaces del diagnóstico a los mini-repasos
    se generan en JavaScript y apuntan al sitio publicado cuando la página no se ve desde él.
11. **Notación**: punto decimal en todo el sitio (coincide con lo que imprime Python); los
    quices aceptan punto o coma. Unidades SI. Vectores en negrilla ($\mathbf E$) en el texto.
12. **Mapa de conexiones** con Mermaid (`sphinxcontrib-mermaid`), que se dibuja en el navegador
    y se edita como texto.

## Despliegue

13. **GitHub Actions**: el workflow compila el libro en cada push (sirve de verificación en
    cualquier rama) y **solo publica en GitHub Pages desde `main`**. Para activarlo: en
    *Settings → Pages* elegir *Source: GitHub Actions* y fusionar la rama de trabajo en `main`.
14. URL prevista del sitio: `https://keriveram.github.io/preestudio-2027-1/`. Los botones de
    Colab apuntan a `book/...ipynb` en la rama `main`.

## Contenido y temarios

15. **División en páginas**: las unidades largas del temario se partieron en dos o tres páginas
    para que ninguna sea gigante (p. ej. Integral U2 → U2A, U2B, U2C; Integral U5 → U5A, U5B;
    Probabilidad U6 → U6A discretos, U6B continuos; Oscilaciones U8 → U8A Fourier, U8B paquetes).
    El detalle está en `TEMARIO.md`.
16. **Cálculo Vectorial (supuesto)**: el catálogo del SIA solo lista los grandes temas. Lo
    completé con el orden estándar de Stewart (Cálculo multivariable) y Marsden-Tromba:
    funciones de varias variables → parciales → gradiente y cadena → extremos y Lagrange →
    integrales dobles → triples y cambio de variables → campos e integrales de línea → Green →
    divergencia y rotacional → integrales de superficie → Stokes y Gauss. Supuse que las curvas
    parametrizadas se ven al comienzo de integrales de línea (como en Stewart), no al inicio del
    curso, porque ya se ven vectores en Álgebra Lineal y Mecánica.
17. **Electricidad y Magnetismo (supuesto)**: no hay programa oficial publicado. Usé el orden
    del enunciado, al nivel de Purcell / Griffiths caps. 1-7, en SI. Supuse que el curso usa
    las formas integral y diferencial desde temprano (de ahí el kit justo a tiempo). El kit son
    cuatro páginas cortas: K1 flujo y K2 divergencia (antes de Gauss), K3 integral de línea y
    gradiente (antes de potencial), K4 rotacional y circulación (antes de Biot-Savart/Ampère).
    Circuitos RL/LC/RLC van en una unidad propia después de inducción.
18. **Oscilaciones**: se agregaron dos páginas previas (P1 complejos y fasores, P2 EDO de 2.º
    orden) porque Ecuaciones Diferenciales es de 5.º semestre. Las series de Fourier se
    construyen desde cero en U8A. La U10 está marcada "después de ver Maxwell en E&M".
19. **Probabilidad**: los "datos de física" son **simulados** con semillas fijas (péndulos,
    tiempos de caída, conteos radiactivos, resistencias); no son mediciones reales y así se
    indica en cada caso. Se usan `numpy` y `scipy.stats`.
20. **Referencias**: solo a los libros que tienes (Stewart, Apostol 1 y 2, Spivak,
    Marsden-Tromba, Ross, DeGroot, French, Kleppner-Kolenkow, Alonso-Finn), nombrando la sección
    por su tema, sin números de página ni de capítulo. Cuando un tema no está en ninguno de
    ellos (p. ej. E&M avanzado, Fourier), se mencionan Purcell, Griffiths o Crawford como
    lecturas estándar que no tienes, sin precisar secciones.
21. **Calendario supuesto**: el semestre 2027-1 empieza hacia la primera mitad de febrero de 2027,
    así que hay unas **8 semanas** desde mediados de diciembre. El plan de la portada está en 8
    semanas de ~15 h y trae una versión comprimida (solo NÚCLEO) por si hay menos tiempo.
22. **Ejecución de cuadernos por IPC**: `herramientas/construir.py` lanza cada núcleo con
    transporte IPC (sockets locales en una carpeta temporal) en vez de TCP, con 60 s por celda y
    hasta 3 intentos. Con TCP el cliente se quedaba a veces esperando mensajes que nunca llegaban.
23. **Notación de coordenadas esféricas**: en Cálculo Vectorial se usa la de Stewart y
    Marsden-Tromba, $(\rho,\theta,\phi)$ con $\theta$ el ángulo azimutal y $\phi$ el polar, porque es
    la del curso. En E&M y Oscilaciones se usa la de física, $(r,\theta,\phi)$ con $\theta$ polar y
    $\phi$ azimutal (Purcell, Griffiths). La U05 de Vectorial trae una tabla que compara las dos.
    Para no chocar con $\rho$, la densidad de masa en esféricas se llama $\delta$.

## Sesión del 17 dic (tarde): fin de E&M y nivelación

24. **Simulaciones de E&M con métodos numéricos estándar**: la ecuación de Laplace se resuelve por
    relajación (U03) o con un sistema disperso de `scipy.sparse` (U04, capacitancia con efectos de
    borde); el movimiento en campos E y B con el integrador de Boris (U07); Biot-Savart sumando
    segmentos de espira (U08); la onda de la U12 con el método de Yee en 1D. Todas corren en pocos
    segundos para que el cuaderno se ejecute completo al construir.
25. **E&M U10 enlaza a P1 y P2 de Oscilaciones** como lectura previa recomendada (no obligatoria):
    la unidad es autocontenida, pero los fasores y la EDO de 2.º orden se explican mejor allá.
26. **El encargo de nivelación (`NIVELACION.md`) llegó a mitad de la sesión** (lo agregó otra sesión
    en la misma rama, mientras esta terminaba E&M). Se siguió el orden de `PROGRESO.md`: primero el
    Paso 3.3b (nivelación de Módulo 0, Integral, Vectorial y E&M) y después Oscilaciones. Las
    unidades de Oscilaciones y Probabilidad se escriben ya con su `nivelacion` y con los ajustes de
    `referencias_unal/FUENTES_UNAL.md`, en vez de dejarlos para el Paso 4.
27. **Veredicto por puntaje en los diagnósticos**: el motor de quices acepta líneas
    `@nivel umbral | mensaje` dentro de un bloque `{diagnostico}`; al calificar muestra el mensaje
    del mayor umbral alcanzado ("Listo para empezar", "Repasa estos temas (≈ 1 h)", "Haz la
    nivelación completa"). Los cuadernos viejos no cambian: el motor nuevo es compatible.
28. **Anclas para enlazar secciones de `nivelacion`**: se usan etiquetas HTML `<a id="nivel-...">`
    antes de cada subsección, porque funcionan igual en el sitio, en Jupyter y en Colab (los
    identificadores automáticos de Sphinx dependen del título y cambian si se edita).
29. **Diagnóstico general de 36 preguntas** (24 + 2 por cada uno de los seis temas nuevos), con
    35-40 minutos estimados. Supera las 20-25 del brief original, pero el encargo de nivelación
    pidió explícitamente cubrir los temas nuevos.

## Sesión del 17 dic (noche): Oscilaciones

30. **P2 deja una receta numérica reutilizable** (`aceleracion` → `derivadas` → `solve_ivp`), como 🔵 PROFUNDIZACIÓN,
    y las unidades siguientes la reutilizan para los casos no lineales (péndulo de amplitud grande). Euler explícito se
    muestra solo para explicar por qué no sirve con osciladores.
31. **Simulación del Lab 11 en U02 con $R_{\text{total}}/R$ relativa.** `LAB_MEDICIONES_EM.md` advierte que los valores de
    $L$, $C$ y $R$ del informe no son coherentes con $82.5$ kHz, así que la simulación usa solo $f_0=82.5$ kHz y $Q=7.07$
    (teórico con la $R$ nominal) y un deslizador de resistencia en serie. Con $R_{\text{total}}/R=1.49$ sale el $Q=4.75$ medido.
32. **Enlaces a secciones de `nivelacion` desde otras unidades**: se nombra la sección ("secciones 2.1 y 2.2 de Antes de
    empezar") en vez de enlazar al ancla, porque Sphinx no ve las anclas HTML y deja una advertencia por cada enlace
    (los enlaces sí funcionaban en el sitio).

## Sesión del 17 dic (noche, continuación en Claude Duet)

33. **Claude Code se quedó sin uso con la U06 hecha pero sin subir.** Se rehízo la U06 desde cero a partir de TEMARIO.md,
    FUENTES_UNAL.md y el estilo de la U05 (no había nada de ella en la rama). Desde aquí las unidades las sube otra sesión.
34. **U06: la respuesta forzada se calcula resolviendo el sistema lineal de amplitudes complejas** (`np.linalg.solve` con un
    amortiguamiento pequeño), en vez de integrar en el tiempo: es exacta, instantánea y muestra las resonancias con altura finita.
    La función `respuesta_cadena` sirve para la cadena simple y para los péndulos acoplados (resorte a tierra).
35. **U06 incluye los péndulos acoplados (pasa-banda) y la ionosfera como NÚCLEO**, porque son el puente a Klein-Gordon y a las
    ondas evanescentes de la U07, y la impedancia de la cadena como PROFUNDIZACIÓN, porque la impedancia de cuerdas es NÚCLEO en la U09.
36. **U07: modos de la cuerda con las tres fronteras (fijo-fijo, fijo-libre, libre-libre) como NÚCLEO**, siguiendo FUENTES_UNAL.md
    (el curso real ve cuerdas con distintas condiciones de frontera). La cuerda pulsada como problema de coeficientes se deja para el
    comienzo de la U08A, como pide ese archivo; en la U07 solo se muestra su movimiento con d'Alembert.
37. **Recuadros de conexión del otro lado.** La U06 enlaza a E&M U10 (escalera LC) sin agregar el recuadro recíproco en E&M U10, para
    no reconstruir una unidad ya cerrada en medio de Oscilaciones; queda para la revisión de cierre. La U07 sí responde a los recuadros
    que ya existían en Vectorial U01 y E&M U12 (el de E&M U12 se responde con el enlace a la U10 de Oscilaciones, que tratará las ondas EM).
38. **U08A arranca con la cuerda pulsada y sus coeficientes** (como pide FUENTES_UNAL.md) y después generaliza a la serie de Fourier.
    Incluye como NÚCLEO el tren de pulsos rectangulares y la forma exponencial con el espectro, porque son las clases 12 y 13 del curso
    real; Parseval queda como PROFUNDIZACIÓN. El recuadro de laboratorio usa la onda cuadrada del generador del Lab 10 pasando por el RC.
39. **U08B: la FFT es NÚCLEO y su ejemplo va con el código a la vista** (sin `hide-input`), para que se pueda copiar y lo use con sus
    propias grabaciones; el ejemplo sintetiza la cuerda de la U08A pulsada en L/4 y la FFT muestra el armónico que falta. El aliasing
    entra como NÚCLEO dentro de la sección de la FFT, porque sin él la FFT se lee mal. La incertidumbre cuántica es PROFUNDIZACIÓN, como
    dice TEMARIO.md. El recuadro de laboratorio usa el Lab 11 (Q y ancho de banda) para mostrar que Δω·τ = 1.
40. **U09 pone reflexión, transmisión e impedancia como NÚCLEO y como primera sección** (clase 16 del curso real), con la impedancia
    de la cuerda $Z=\sqrt{T\mu}$ que ya anunciaban la P1 y la U06, y la impedancia acústica $\rho v$ en la sección de sonido. Las membranas
    circulares con Bessel son NÚCLEO (clase 11), con una simulación hecha con `scipy.special.jn_zeros`. La barra en voladizo y el
    diapasón con funciones hiperbólicas (clase 9) quedan como PROFUNDIZACIÓN, como anunciaba la P2. Ejemplos con objetos reales
    (flauta, tubo de órgano, diapasón de 500 Hz, tambor). La U09 no lleva recuadro de laboratorio, porque ninguna práctica de
    Mediciones EM midió sonido.
41. **U10 sigue el final del curso real (clases 17, 19 y 20) y no el TEMARIO original.** NÚCLEO: ondas planas y esféricas (con la
    impedancia del vacío y la reflexión normal $r=\frac{n_1-n_2}{n_1+n_2}$ como puente con la U09), polarización lineal, circular y
    elíptica (Malus y Brewster), Young, N rendijas con simulación, y coherencia (láser frente a luz solar, con una figura de Young con
    luz blanca). PROFUNDIZACIÓN: línea de transmisión (responde al enlace de la U06), medios conductores y guías de onda, que el
    TEMARIO tenía como NÚCLEO o P y FUENTES_UNAL pide pasar a P. El recuadro 🧪 usa la resistencia interna de 50 Ω del Lab 10 como
    acople con los coaxiales de 50 Ω. El sentido de giro de la polarización circular se describe en el dibujo, sin los nombres
    derecha e izquierda, porque las convenciones de los libros chocan.
42. **U07: se completaron las pistas plegadas** de los ejercicios que solo tenían solución (de 2 a 15 pistas, al menos una por
    ejercicio y dos en los ★★ y ★★★ largos), para que quede al nivel de las demás unidades.
43. **Cierre de Oscilaciones.** El formulario sigue el formato del de E&M (una página imprimible, por bloques de unidades). La
    evaluación final tiene dos partes de 100 minutos y 50 puntos: A = U01-U05 (el primer parcial del curso real) y B = U06-U10,
    con problemas de varios pasos al estilo de FUENTES_UNAL y uno (A3) con los datos del Lab 11, que no reconstruye L ni C.
    En la presentación, U09 y U10 pasan de 3 h a 3.5 h, porque quedaron más largas. En "Para leer más" de U10 se quitó un
    libro poco accesible.
44. **Arranque de Probabilidad.** La presentación, el diagnóstico (11 preguntas, 7 temas de NIVELACION.md) y la nivelación siguen
    el formato de Oscilaciones. Libros propios: Ross, *A First Course in Probability* (solo probabilidad), y DeGroot,
    *Probability and Statistics* (probabilidad e inferencia); títulos anotados en FUENTES_UNAL.md. Como ninguno de los dos trata
    la estadística descriptiva con detalle, en U01-U03 se citan como lecturas estándar que no tiene Walpole-Myers-Myers y Devore.
    Los datos de ejemplo que no son simulaciones con semilla se marcan como "datos inventados". En la U01, el muestreo (sesgo,
    estratificado, observacional frente a experimento) y la resolución del instrumento ($\Delta/\sqrt{12}$) van como
    PROFUNDIZACIÓN, porque el temario solo pide población, muestra, tipos de variables y escalas. Desde la tanda 5 se trabaja
    en tandas de 4 casillas (por pedido).
45. **Probabilidad U02: convención de cuartiles.** A mano, los cuartiles son las medianas de las dos mitades (sin la mediana si
    $n$ es impar), la regla de Tukey; el texto avisa que `np.percentile` interpola y puede dar valores un poco distintos con
    pocos datos, y pide decir qué regla se usó. La asimetría ($g$) y los cambios de unidades van como PROFUNDIZACIÓN; el temario
    pide la forma solo de modo cualitativo. El recuadro 🧪 usa el Lab 8 (lecturas del magnetómetro con perturbaciones de la casa)
    como ejemplo de atípicos, sin afirmar que allí se hicieran histogramas.
46. **Probabilidad U03-U05.** U03 lleva la paradoja de Simpson y Spearman como PROFUNDIZACIÓN y presenta $r$ también como coseno
    del ángulo entre vectores de desviaciones (Cauchy-Schwarz). U04 enlaza el mini-repaso de conjuntos y conteo del Módulo 0 en los
    prerrequisitos (ese repaso ya apuntaba a la U04) y deja Bayes en cadena como PROFUNDIZACIÓN. U05 incluye la varianza de una
    suma de independientes y la estandarización, que el temario no nombra pero la U07 necesita, y la transformada inversa como
    PROFUNDIZACIÓN. Su recuadro 🔗 responde al de Integral U1B (función de área y valor promedio).
47. **Probabilidad U06A-U08.** U06A agrega la geométrica (temario no la nombra) como PROFUNDIZACIÓN, por la falta de memoria y la
    conexión con la serie geométrica de Integral U5A. U06B agrega la aproximación normal con corrección por continuidad y la densidad
    conjunta (el blanco, en polares) como PROFUNDIZACIÓN, para responder los recuadros de Integral U2A y U2C, Vectorial U04 y
    Oscilaciones U08B; trae la tabla de Φ completa dentro de un desplegable. U07 incluye Chebyshev y la ley de los grandes números
    (prometida desde la U04) y la proporción muestral. U08 trae la demostración de E[s²]=σ² (prometida en la U02), el reporte con
    incertidumbres tipo A y tipo B, y la media ponderada con incertidumbre interna y externa como PROFUNDIZACIÓN. El recuadro del
    Lab 7 usa solo los resultados resumidos en LAB_MEDICIONES_EM.md; los cinco ensayos del ejercicio 11 son números de ejemplo,
    marcados así en el enunciado, porque los ensayos individuales no están resumidos y no hizo falta abrir los informes originales.
48. **Probabilidad U09-U10, formulario y evaluación (17 dic 2026).** U09 usa el Lab 9 (μ₀) como ejemplo de una prueba que
    rechaza por un error sistemático. U10 junta regresión y propagación de incertidumbres en una sola unidad, como en el temario,
    con conexiones recíprocas a Vectorial U01 (propagación) y U03 (mínimos cuadrados); la regresión ponderada va como
    PROFUNDIZACIÓN con el Lab 5, y el ejercicio del μ₀ del Lab 9 dice "si el resto viniera del diámetro" porque el resumen no
    desglosa esa incertidumbre. La simulación de descarga del ejercicio 11 usa datos sintéticos. La evaluación final tiene dos
    partes de 60 min (A: U01-U06B; B: U07-U10) para cuadrar con las 2 h del índice, y el formulario trae una tabla de t.
49. **Paso 4, casilla de Probabilidad (17 dic 2026).** No hubo que cambiar nada: por la decisión 26, la materia se escribió
    ya con los ejemplos reales del laboratorio. U08 tiene el recuadro 🧪 del Lab 7 (media ponderada, χ² reducido, incertidumbre
    externa) y U10 el del Lab 5 (regresión ponderada) y el ejercicio del μ₀ del Lab 9; U09 suma el Lab 9 como error sistemático.
    Se revisó contra FUENTES_UNAL.md y LAB_MEDICIONES_EM.md y se marca la casilla sin reconstruir cuadernos.
50. **Paso 4, casilla de Oscilaciones (17 dic 2026).** Tampoco hubo cambios: la materia se escribió con los ajustes de
    FUENTES_UNAL.md (decisión 26). Revisado punto por punto: energía en U01 (sección 3) y U02 (sección 2); método matricial
    en U03 con conexión con Álgebra Lineal; U08A arranca con la cuerda pulsada; U09 trae impedancia, tubos y membranas con
    Bessel como NÚCLEO y los ejercicios del tubo de órgano y del diapasón de 500 Hz; U10 tiene polarización, Young y N rendijas
    como NÚCLEO, con línea, conductores y guías como PROFUNDIZACIÓN (decisión 41); U02 tiene el recuadro 🧪 del
    Lab 11 sin copiar los valores incoherentes de L, C y R.
51. **Paso 4, casilla de Cálculo Vectorial (17 dic 2026).** Taylor de segundo orden en varias variables entra como sección 2
    (NÚCLEO) de la U03, antes del criterio de la segunda derivada, que lo usa; las secciones siguientes se renumeraron (nadie
    enlazaba a sus números). Trae dos ejemplos, una figura de error de orden 1 contra orden 2 y los ejercicios 13 y 14 (el 14 es
    Earnshaw con la traza de la hessiana); los ejercicios 1-12 conservan su número porque Probabilidad U10 cita el 10. El
    recuadro 🔗 con E&M responde a los enlaces que ya iban de E&M U03 (silla y Earnshaw) y E&M U08 (Helmholtz) hacia
    Vectorial. Revisión de conexiones: los demás pares Vectorial↔E&M ya eran recíprocos; faltaba la vuelta de E&M U06 a
    Vectorial U10 (Kirchhoff, ejercicio 7), que se agregó en la sección de continuidad. La U03 pasa de 2.5 h a 3 h.
52. **Paso 4, casilla de Cálculo Integral (17 dic 2026).** Nueva página `integral/u4b-parametricas` (U4B, 2 h, 🟡) después de
    polares; la U4 conserva su nombre para no romper enlaces. Contenido: eliminar el parámetro, cicloide deducida de la rueda,
    tangentes y concavidad, área $\int y\,x'\,dt$ con la regla del signo, longitud (circunferencia y arco de cicloide $8a$),
    superficies (🔵), simulación de la rueda con punto a distancia $d$ del eje, 11 ejercicios (tres tipo banco) y quiz de 6.
    Conexiones recíprocas nuevas con Vectorial U06 (y Green en U07) y con Oscilaciones U10 (polarización). Se agregó al índice,
    formulario y referencias de Integral. Ejercicios tipo banco donde faltaban: U1B 9-10 (hallar $a$, cálculo por áreas, TFC
    con función definida por una integral), U2A 11-12 (función por propiedades $f(3x)=5f(x)$, simetría $f(a-x)$), U3A 11-13
    (hallar $m$, recta $y=c$ que divide en áreas iguales, giro alrededor de $x=2$), U5A 13 (verdadero o falso con
    contraejemplos) y U5B 14 (Taylor en $\pi$ y en $\pi/3$ con cota del error). El volumen alrededor de recta desplazada y la
    pelota que rebota ya estaban (U3A ejemplo con $y=-1$ y toro; U5A 10). Evaluación final: A2 pasa a función por
    propiedades y "halle $k$" (la integral de A2 anterior repetía el ejercicio 6 de U2A), B1 empieza con "halle $m$" y gira
    alrededor de $x=3$, B4 suma un verdadero o falso, y entra B7 de paramétricas (lazo de $x=t^2$, $y=t^3-3t$). Puntajes de
    la parte B rebalanceados para seguir sumando 50.
53. **Paso 4, casilla de E&M: recuadros 🧪 y problemas tipo complemento (17 dic 2026).** Recuadros 🧪 con los números de los
    informes en U01 (Labs 1 y 2), U03 (Lab 3), U04 (Lab 3 blindaje y Lab 12), U05 (Lab 12 dieléctricos), U06 (Labs 4, 5-7 y
    10), U07 (Lab 8), U08 (Lab 9, con la gráfica de $B$ fuera del centro: 2.8 cm explican el +20 % de $\mu_0$) y U10 (Lab 11, solo
    $f_0$ y $Q$ medidos; se advierte que los $L$, $C$, $R$ del informe no son coherentes con 82.5 kHz). Del Lab 12 no se afirma el
    signo del error de $\varepsilon_0$. Problemas tipo complemento: cavidad cilíndrica (campo uniforme en U02 12 y potencial en
    U03 12), carga con resorte en $\mathbf B$ (nueva sección 6 🔵 de U07 con simulación de la roseta, y U07 9) y Helmholtz
    (U08 7 reescrito en cadena con $b$ general y el coeficiente de Taylor; conserva el número 7 porque Vectorial U03 lo
    cita). El condensador aislado ya estaba (U04 7). Ejercicios con números del laboratorio: U03 11, U05 9, U06 10-12, U08 10,
    U10 9. En U06 11 (paralelo del Lab 6) se dice que el informe no lo explica y se da la explicación más probable.
54. **Paso 4, página de cierre `em/laboratorio` (17 dic 2026).** Se escribió como fuente (`fuentes/em/laboratorio.md` →
    cuaderno), no como `.md` suelto en `book/`, porque lleva simulación. Va en el índice después de U12 y antes del
    formulario. Recorre las 12 prácticas en cuatro bloques (electrostática, circuitos DC, magnetismo, circuitos en el tiempo),
    cada una con idea física, montaje, resultado y lección de medición, y enlace a su unidad. La simulación es la curva de
    potencia y el desfase del RLC con $f_0=82.5$ kHz y $Q=7.07R/R_{\text{tot}}$, con deslizador de $R_{\text{tot}}/R$ (1.49 reproduce la
    $Q\approx4.75$ medida); no usa los $L$, $C$, $R$ del informe. Termina con los hilos entre prácticas, un quiz de 4 preguntas y 4
    tarjetas. El ejercicio 9 de U10 ahora enlaza a la página.
55. **Paso 4, evaluación final de E&M en formato de complemento (17 dic 2026).** Se conservan las Partes A y B (tipo parcial,
    con reloj) y se agrega una Parte C de 50 puntos en el formato de los complementos: C1 (60 %) protón en el plano de un anillo
    cargado con $\mathbf B$ perpendicular (Taylor del campo en el eje, $\nabla\cdot\mathbf E=0$ para el campo en el plano, Earnshaw y la
    ecuación en $\alpha=x+iy$; cruza con Oscilaciones, complejos y Taylor) y C2 (40 %) barra sobre rieles que carga un condensador
    a través de $R$ (energía disipada independiente de $R$). No repite los problemas de cavidad, resorte ni Helmholtz que ya están
    en U02, U03, U07 y U08. Todos los números se verificaron en Python.

## Revisión del trabajo de Duet (17 dic 2026, noche)

56. **Qué se revisó.** Los 39 commits de Duet desde las 13:30 (U06-U10, formulario, evaluación y referencias de Oscilaciones;
    Probabilidad completa; las siete casillas del Paso 4). Cada casilla marcada tiene su fuente y su cuaderno; los cuadernos
    son JSON válido, se ejecutaron sin errores y su botón de Colab apunta a su ruta; las 109 páginas están en `_toc.yml`;
    `jupyter-book build --all book` termina sin advertencias; los quices de ocho páginas (Oscilaciones U06, U09, U10,
    Probabilidad diagnóstico, U05, U10, Integral U4B y `em/laboratorio`) se calificaron en el navegador. Se miraron todas las
    figuras nuevas (ejes con números y etiquetas) y se comprobaron cuentas sueltas (cadena finita de U06, $r$ y $t$ de U09,
    A3 de la evaluación de Oscilaciones, binomial frente a Poisson y normal de Probabilidad). Lab 11: ninguna página presenta
    como correctos los $L$, $C$, $R$ del informe. FUENTES_UNAL: U08A arranca con la cuerda pulsada, U09 trae membranas con
    Bessel e impedancia como NÚCLEO, U10 termina en polarización e interferencia, e Integral tiene la U4B de paramétricas.
    Las decisiones 33-55 no contradicen CLAUDE.md; el único cambio de temario (U10) es el que pide FUENTES_UNAL.
57. **Qué se corrigió.** Faltaban tres recuadros 🔗 de vuelta: E&M U10 → Oscilaciones U06 (escalera LC), Oscilaciones U10 →
    E&M U12 (la ecuación de onda sale de Maxwell) y E&M U08 → Vectorial U03 (Helmholtz y el Taylor de 2.º orden). En la
    decisión 50, "decisión de la línea 174" pasó a "decisión 41". La U06 que Claude Code tenía sin subir se descartó: la de
    Duet ya estaba en la rama y es más completa (cadena finita con fórmulas cerradas y resonancias).
58. **Qué quedó pendiente.** (a) Para el Cierre: algunos recuadros 🔗 nombran una segunda página que no enlaza de vuelta
    (Oscilaciones U07 → Integral U5B y Vectorial U02; U08A → Integral U5A; U08B → Vectorial U04; U09 → Vectorial U08; y otros
    más viejos de los kits de E&M hacia Vectorial U10). Son menciones secundarias; se deciden en la revisión final.
    (b) Libros: el sitio toma "French" como *Newtonian Mechanics* (propio) y cita *Vibraciones y ondas* como lectura
    estándar que no tienes. Si se quiere citar *Vibraciones y ondas*, basta cambiar esa línea en los "Para leer más" de
    Oscilaciones.

## Paso 5: Mecánica Analítica I

59. **Arranque de la sección `analitica/`.** Va al final del índice como "Extra · Mecánica Analítica I (5.º semestre)", con
    una línea en la portada y en el README que aclara que no hace parte del plan de vacaciones. Las unidades se marcan 🟢
    (Capítulo 1, primer parcial) o 🟡 (el resto), como en las demás materias. Libros: Goldstein (3.ª ed., en inglés) se cita
    por tema y sin números de sección; de los libros ya citados en las otras materias sirven Kleppner-Kolenkow y Alonso-Finn (fuerza central, cuerpo rígido, sistemas rotantes), French (*Newtonian
    Mechanics*) y Apostol o Marsden-Tromba para la parte matemática. Marion, Hand-Finch, Chow y Lanczos, que trae la
    bibliografía del programa, se nombran como lecturas que no tiene. SymPy se agregó a `requirements.txt`.

60. **U03: el flujo SymPy y la simulación del soporte móvil.** El flujo "del lagrangiano a la simulación" son tres funciones
    visibles (`ecuaciones_de_lagrange`, `a_numpy`, `sistema_de_primer_orden`) con `dynamicsymbols` e
    `init_vprinting(use_latex="mathjax")`, para que las ecuaciones salgan como LaTeX y no como imágenes. La animación es un
    deslizador de tiempo sobre la solución (con una nota sobre `FuncAnimation` para Colab), porque una animación incrustada
    pesaría varios MB en el cuaderno. Para el "péndulo con soporte móvil" del temario la simulación es el péndulo de Kapitza
    (soporte que vibra en vertical), que muestra algo que no se puede adivinar; su explicación por promedios va en 🔵.
61. **U04: la normal como multiplicador.** La simulación es la partícula que resbala por una esfera con $v_0$ y fricción de
    Coulomb, porque ahí el multiplicador entra en la propia ecuación (la fricción vale $\mu\lambda$). La palabra "pológenas" del
    programa se trata como las fuerzas **poligénicas** de Lanczos (las que no salen de un potencial). El 🔵 muestra la deriva
    de la ligadura al integrar con multiplicadores, para justificar que se integre en coordenadas que cumplen las ligaduras.
62. **U05-U08: convenciones y enlaces.** En la U05 los modos de la carga con resorte en un campo magnético usan los $\omega_\pm$
    con signo de la U07 de E&M ($\omega_+>0$ lento, $\omega_-<0$ rápido), para que las dos páginas digan lo mismo. La nivelación y
    la portada de Analítica decían que los potenciales $\phi$ y $\mathbf A$ estaban en la U12 de E&M, pero allí no aparecen: ahora
    enlazan la U03 (potencial eléctrico) y la sección 5 de la U08 (potencial vectorial) de E&M, y el término $-\partial\mathbf A/\partial t$
    se deduce en la U05 desde la ley de Faraday. En la carrera de la U08 la parábola es $x=Xy^2$ (sale en vertical, como la
    cicloide, para que la comparación sea justa), y todas las curvas se parametrizan con $u^2$ para que el integrando
    $ds/\sqrt{2gy}$ no sea singular en la salida; con un parámetro lineal la parábola le ganaba por error a la cicloide.
63. **U10-U14: nombres de archivo y verificación.** Las fuentes son `u10-ecuaciones-hamilton`, `u11-fuerza-central`, `u12-kepler`,
    `u13-dispersion` y `u14-sistemas-rotantes` (los tres primeros ya estaban enlazados desde U01-U09). U14 enlaza a
    `u15-cuerpo-rigido`: la U15 debe usar ese nombre (o actualizar los enlaces de U14). Cada derivación y resultado final se
    comprobó con SymPy/mpmath antes del commit (ecuaciones de Hamilton, separatriz, Liouville, Hamilton-Jacobi, $T=dA/dE$,
    Binet, cuadraturas, Kepler, Laplace-Runge-Lenz, virial, precesión, Rutherford, ángulos lab/CM, fuerzas ficticias,
    lagrangiano rotante, Foucault, Larmor, puntos de Lagrange); no apareció ningún error de fondo. Se corrigieron al escribir:
    el signo de la corrección $\varepsilon/r^2$ en la precesión (con $V=-k/r-\varepsilon/r^2$ el perihelio avanza), el cociente
    $v_p/v_a$ de la Tierra ($1.034$) y varios números de ejemplo. En U12 y U14 los ángulos de los pericentros y del plano de
    Foucault se miden con el ángulo desenrollado sobre la trayectoria densa (con `arctan2` solo se perdía el giro completo).
    `construir.py` regenera `_toc.yml`: no se debe editar a mano (duplicó las entradas de U10 y U11).
64. **U15: convenciones y verificación.** Archivo `u15-cuerpo-rigido` (el enlace viejo `u15-tensor-inercia` en `construir.py` y en
    `analitica/index.md` se cambió a este nombre). Convenciones declaradas en una tabla al inicio: ejes del espacio $S$ (inercial) y
    del cuerpo $S'$ (constantes $I_{ij}$); $\boldsymbol\omega$ = del cuerpo respecto al espacio con componentes en el cuerpo; $I_1<I_2<I_3$
    (eje 2 intermedio); ecuaciones de Euler $I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1$ (cíclicas) desde $\mathbf N=\dot{\mathbf L}_{\rm cuerpo}+\boldsymbol\omega\times\mathbf L$.
    SymPy/SciPy verificaron: momentos de inercia por integración (caja, esfera, cilindro, disco, barra, cubo desde el vértice), Steiner,
    $\mathbf L$ y torque de la mancuerna (el torque $\boldsymbol\omega\times\mathbf L$ es el opuesto al centrífugo), diagonalización del
    ejemplo $(3,5,6)$, Euler desde $\dot{\mathbf L}+\boldsymbol\omega\times\mathbf L$, conservación de $T$ y $L^2$, solución del simétrico, las tres
    frecuencias/tasas de linealización (medidas numéricamente: $\lambda=4.472$, $8.366$, $4.677$) y la solución exacta de la separatriz
    ($\tanh$/sech, con $L^2=2TI_2$). Un error propio corregido antes del commit: el ángulo entre $\mathbf L$ y $\boldsymbol\omega$ en el ejercicio 4 es $13.8^\circ$, no $43^\circ$.
    La simulación fija $I_1=1$, $I_3=2.4$ y deja $I_2\in[1.4,2.2]$ para cumplir la desigualdad triangular. La solución con funciones elípticas de Jacobi se menciona pero no se desarrolla.
65. **U16: convenciones y verificación.** Convención $z\!-\!x\!-\!z$ (Goldstein/Landau/Marion), con $R=R_Z(\phi)R_X(\theta)R_Z(\psi)$ de cuerpo a espacio
    (matrices activas antihorarias; equivale a $\phi$ en $Z$, $\theta$ en la línea de nodos, $\psi$ en $e_3$), $\hat Z$ hacia arriba, $\theta$ desde la vertical,
    $V=Mg\ell\cos\theta$ e $I_1$ respecto al punto fijo; todo declarado en una tabla al inicio. SymPy verificó: ortogonalidad de $R$, $\hat e_3$ y línea de nodos,
    $\boldsymbol\omega$ en cuerpo y espacio desde $R^T\dot R$ y $\dot RR^T$ (las componentes de Landau), el determinante $-\sin\theta$, $T$ del simétrico,
    $p_\phi=L_Z$ y $p_\psi=L_3$, $\ddot\theta$, $E'=\frac12 I_1\dot\theta^2+U_{\rm ef}$, la precesión estacionaria, la factorización $f(u)=(1-u)^2[\beta(1+u)-b_\psi^2]$
    del trompo dormido y el trompo libre en ángulos de Euler ($\dot\phi=L/I_1$, $\dot\psi=-\Omega_b$, coherente con U15). Comprobaciones numéricas: las raíces de la cúbica
    coinciden con el rango de $\theta$ integrado, $E'$ se conserva a $10^{-11}$, las ecuaciones de Euler de la U15 con el torque del peso reproducen las de Lagrange ($10^{-8}$),
    el umbral del trompo dormido ($\omega_c=4$ en las unidades de la simulación) y la precesión de los equinoccios ($50.6''$/año). Dos errores propios corregidos al
    revisar: la frontera ondulado/lazos con $\dot\phi_0>0$ (hay un segundo caso de cúspides en $\dot\phi_0=0.2$) y el umbral de la simulación (el deslizador de $\omega_3$ baja hasta $3$ para poder verlo).
    El tipo de camino (cúspides/lazos/ondulado) se calcula desde $u^*=b_\phi/b_\psi$ y los puntos de retorno de la cúbica.

## Cierre de Mecánica Analítica I y revisión final del sitio

66. **Formulario, parciales y referencias de `analitica/` (18 dic 2026).** Se escribieron como páginas Markdown en `book/analitica/`
    (`formulario`, `parcial-1`, `parcial-2`, `parcial-3`, `referencias`), igual que el formulario, la evaluación final y las referencias de las
    otras cinco materias (que no están en `fuentes/`: `construir.py` solo convierte cuadernos) y como ya las enlazaba `analitica/index.md`
    con extensión `.md`. El formulario va en el contenedor `formulario` (dos columnas, imprimible), organizado por capítulo con las fórmulas de las
    tarjetas de repaso de U01-U16. Cada parcial son 110 min y 100 puntos (nota UNAL = puntos/20): P1 (5 problemas: péndulo elástico, Atwood doble
    con multiplicadores, partícula en un cono, cuenta cargada en un anillo con $B(t)$, cadena de dos barras con trabajo virtual e impulso), P2 (4:
    funcional con peso y frontera natural, geodésicas del cono, alambre parabólico que gira, lagrangiano $e^{\gamma t}$ de Caldirola-Kanai),
    P3 (5: Yukawa, dispersión $\alpha/r^2$, disco en plataforma rotante, placa sobre una diagonal, trompo). Ninguno repite un ejercicio de las unidades.
    Referencias: se respeta la decisión 59 (Goldstein, Kleppner-Kolenkow, French, Alonso-Finn y los de cálculo como propios; Marion, Hand-Finch,
    Lanczos, Landau y otros solo nombrados como "no tienes").
67. **Verificación de los parciales.** Cada resultado se comprobó con SymPy/SciPy antes de subirlo: ecuaciones de Lagrange del péndulo elástico y sus
    frecuencias (también integrando: $4.964$ y $10.000$ rad/s), aceleraciones y tensiones de la Atwood doble (con dos formulaciones, multiplicadores y
    coordenadas independientes), $\omega_\rho=\sqrt3\,\Omega_0\sin\alpha$ y el avance de $294^\circ$ entre pericentros en el cono, $p_\varphi$, $h$, $dh/dt$ y
    la energía de $B(t)$ en el anillo, equilibrio por trabajo virtual y matriz de masa de las dos barras ($\dot\theta_1=-\tfrac67\hat J/m\ell$,
    $\dot\theta_2=\tfrac{30}7\hat J/m\ell$); extremal y $J=180/7$ del funcional con peso y su frontera natural ($J=7/5$), Beltrami y longitud del cono
    (también por integración numérica), $H$, $E-H$ y $\omega_c=\sqrt{2ga}$ del alambre parabólico, divergencia nula y determinantes del oscilador de
    Caldirola-Kanai; $\beta^2=(1+x-x^2)/(1+x)$ y $394.4^\circ$ del Yukawa, $\Theta(b)$ y $\sigma(\Theta)$ de $\alpha/r^2$ (integral numérica y derivada
    numérica), $r(t)=r_0\sqrt{1+\omega^2t^2}$ y $\varphi=-91.5^\circ$ del disco, tensor, torque ($21$ N m), tasa $5.29$ s$^{-1}$ de la placa, y umbral
    ($97.0$ rad/s), raíces de la precesión y nutación ($62.72$ rad/s, integrada) del trompo. Dos correcciones de redacción al revisar: la hipótesis
    "ecuación libre con $\ell'$" de la dispersión $1/r^2$ solo vale para la parte radial, y se retiró una frase sin respaldo sobre $\alpha\to90^\circ$ en el cono.
68. **Revisión final (18 dic 2026).** `jupyter-book build book` completo, sin errores ni advertencias (solo las líneas de configuración de myst).
    1192 enlaces relativos revisados en `book/`: ninguno roto. Conexiones: los tres pares pedidos están en ambos sentidos (Vectorial U03 ↔ Analítica U04,
    Integral U3B ↔ Analítica U08, E&M U07/U08 ↔ Analítica U05). Había 24 recuadros 🔗 que nombraban una página sin recuadro de vuelta (los pendientes de la
    decisión 58 y los de Analítica U10-U16); se agregaron recuadros recíprocos en Oscilaciones U01, U03 y U08A, Vectorial U02-U08 y U10, E&M U01-U03, U07,
    U08, U10 y K4, Integral U2C, U3B, U5A y U5B, Probabilidad U06A y Analítica U15, y se reconstruyeron esos cuadernos. Queda sin recíproco solo
    Integral U5B → repaso de complejos del Módulo 0 (el Módulo 0 es común, no una materia) y los enlaces de una misma materia, que son referencias internas.
    Casillas de PROGRESO.md: todas marcadas y los archivos existen. Se anotó que `book/_toc.yml` no incluía las cinco páginas nuevas hasta regenerarlo con
    `construir.py --solo-indice`.
69. **Cronómetro opcional para todas las evaluaciones (18 dic 2026).** Un único componente reutilizable en `book/_static/cronometro.js` y
    `cronometro.css`, registrado en `book/_config.yml` (`html_js_files` / `html_css_files`). Se usa con una línea de HTML en cualquier página:
    `<div class="cronometro" data-minutos="110" data-titulo="Parte A" data-id="em-A"></div>`; al cambiarlo se actualizan todas las evaluaciones.
    Diseño **minimalista y plano** (tras una primera versión muy vistosa): panel oscuro, hora en blanco, esquinas apenas redondeadas
    (4 px), sin sombras ni degradados ni bordes; la hora solo se pone **roja en los últimos 5 min** (y al pasarse). La hora usa la fuente de siete segmentos **DSEG7 Classic Bold** (SIL OFL 1.1, de npm `dseg`; archivo en `book/_static/fonts/` con su licencia). Mientras corre o está en pausa se
    queda **fijo en una esquina de la pantalla** (se puede desactivar con «esquina: no») y se puede pausar en cualquier momento.
    Es **opcional**: la duración por defecto sale de la propia evaluación (Analítica 110 por parcial; E&M 110 por parte, la Parte C no lleva; Integral 90;
    Oscilaciones 100; Vectorial 100; Probabilidad 60) y se puede cambiar (−/+ de 5 min o escribiendo el número). Sin ruido salvo dos avisos: a 5 min del final
    y al llegar a cero (se puede silenciar con «avisos»). Pasado el cero sigue contando «tiempo de más»; «Terminé» dice si fuiste sobrado (≤85 % del
    tiempo), justo (≤100 %) o corto (te pasaste). Guarda el estado en `localStorage` (sobrevive a recargar) y no se imprime. El sonido necesita un toque previo
    (por eso solo suena después de «Iniciar») y en iPhone no suena con el interruptor de silencio. Se corrigió la redacción de las introducciones: el reloj es
    una sugerencia, no una obligación.
70. **Modo interactivo dentro del sitio con JupyterLite (18 dic 2026).** Cada página trae ahora el botón principal «▶ Abrir interactivo aquí»
    (`construir.py`, función `botones`) que abre su cuaderno en `lite/notebooks/index.html?path=<materia>/<página>.ipynb`, con ruta relativa
    (`../` según la profundidad), así que sirve igual en `keriveram.github.io/preestudio-2027-1/` y en local; Colab queda al lado como alternativa.
    `herramientas/construir_lite.py` (lo llama `deploy.yml` después de `jupyter-book build`) copia todos los `.ipynb` de `book/` conservando carpetas y
    corre `jupyter lite build` (jupyterlite-core y jupyterlite-pyodide-kernel 0.9.0, fijados porque con esas versiones se probó; Pyodide 314.0.8 se
    carga desde jsdelivr, como trae el kernel por defecto). Se incluyen las interfaces `notebooks` (Notebook 7, más sencilla que JupyterLab) y `lab`.
    ipywidgets no viene en Pyodide: sus ruedas (ipywidgets, comm, jupyterlab_widgets, mismas versiones que el entorno de compilación) se publican
    en el índice de piplite del sitio (`lite/pypi/`), para no depender de PyPI. La celda ⚙️ detecta Pyodide (`"pyodide" in sys.modules` o
    `sys.platform == "emscripten"`) y entonces hace `await piplite.install(["numpy", "matplotlib", "ipywidgets"])` (o micropip); hay que pedir numpy
    y matplotlib explícitamente porque con un `await` en la celda el cargador automático de Pyodide no detecta los `import`. En Colab y Jupyter la celda
    sigue igual (el `await` está en una rama que no se ejecuta). Los cuadernos existentes se actualizaron con un script (celda ⚙️, botones, aviso de
    las celdas `interactivo`) sin re-ejecutarlos; solo se reconstruyeron Python mínimo, Integral U2A y Analítica U03, cuyo texto mencionaba Colab.
    Prueba: Chromium headless con Pyodide servido localmente, «Run All Cells» en los 106 cuadernos del sitio: todos corren de principio a fin sin errores (253 deslizadores y 290 figuras dibujados, quices montados; numpy, scipy, sympy, matplotlib e ipywidgets cargan).
    **Se descartó** incrustar los deslizadores en la página con jupyterlite-sphinx (Voici/NotebookLite): cada página cargaría Pyodide en un iframe
    (decenas de MB por página), exige construir JupyterLite dentro de Sphinx y su compatibilidad con Jupyter Book 1.x no está garantizada; el botón
    da lo mismo con un solo sitio lite compartido. El quiz funciona en JupyterLite porque las salidas recién ejecutadas son de confianza; los enlaces
    del diagnóstico a los repasos usan rutas del libro y desde JupyterLite no resuelven (detalle menor: se usan desde la página del libro).
71. **Enlaces dentro de JupyterLite y formularios en el celular (18 dic 2026).** Al probar el sitio publicado se vio que, dentro de
    JupyterLite, las rutas relativas del Markdown se resuelven contra `lite/files/`: el botón «▶ Abrir interactivo aquí» de cada cuaderno
    llevaba a `lite/files/lite/notebooks/…` (ruta rota) y los enlaces a prerrequisitos abrían el `.ipynb` crudo. Se arregla solo en la copia
    que va a lite (`construir_lite.py`, función `adaptar_para_lite`; los `.ipynb` de `book/` y el libro estático no cambian): se quita el botón
    (ya estás en el modo interactivo; queda Colab) y los enlaces a cuadernos pasan a `/preestudio-2027-1/lite/notebooks/index.html?path=…`
    (y a páginas `.md`, a su `.html` del libro). Se usan rutas absolutas del sitio porque JupyterLite no toca las que empiezan por «/»
    (`URLExt.isLocal`); la raíz sale de `REPO` en `construir.py`, así que si el sitio cambia de dominio o de nombre hay que revisarla.
    Formularios: un celular en «vista de escritorio» dice tener ~980 px, así que la regla `max-width: 800px` no entraba y quedaban dos
    columnas apretadas con fórmulas cortadas. Ahora las columnas dependen del ancho real del contenido (`columns: 22rem 2`) y párrafos y
    fórmulas largas hacen scroll horizontal en vez de cortarse; al imprimir siguen las dos columnas y sin scroll.
72. **Botón del menú lateral (18 dic 2026).** El botón ☰ («Toggle primary sidebar») de la cabecera del artículo no hacía nada, ni en
    computador ni en el celular. Con sphinx-book-theme 1.3 y pydata-sphinx-theme 0.17 los dos temas conectan su manejador solo al primer
    `.primary-toggle` de la página, que es el de la barra superior de pydata (oculta aquí); el visible quedaba sin manejador. Lo mismo pasaba
    con el botón del índice de la página (`.secondary-toggle`). `_static/barra-lateral.js` reenvía el clic de los botones visibles al primero,
    así se usa la lógica de los temas sin copiarla: en pantallas de 992 px o más oculta o muestra el menú; en las angostas lo abre como panel.
    Si se actualizan los temas, revisar si ya no hace falta.
73. **Mapa de materias de la portada hecho a mano (18 dic 2026).** El mapa estaba en Mermaid: el acomodo automático cruzaba líneas,
    encimaba las etiquetas y en el celular salía diminuto dentro de un recuadro de 560 px. Ahora es un SVG escrito a mano en `intro.md`,
    por niveles de arriba abajo, con líneas en ángulo recto que no se cruzan y texto legible en celular y computador. Los colores salen de
    las variables del tema (sirve en modo claro y oscuro) y los estilos están en `estilos.css`. Las coordenadas salen de
    `herramientas/mapa_portada.py`; para cambiar el mapa, editar ese script y pegar su salida en la portada.
74. **Recurso abierto para la comunidad (18 dic 2026).** El sitio deja de presentarse como un plan personal y pasa a ser un
    cuaderno de estudio abierto que puede crecer con más materias. Cambios: (1) la portada describe los cuadernos en general,
    el plan de 8 semanas se conserva como «Plan sugerido antes del semestre» con sus fechas, y la tabla de materias admite una
    fila por materia nueva (Mecánica Analítica I es una fila normal); el mapa ya no marca materias «aprobadas», sino las
    previas que se suponen vistas. (2) Tono sobrio: sin emojis; NÚCLEO → «Esencial», PROFUNDIZACIÓN → «Para profundizar»,
    ⏭️ → «opcional», 🟢/🟡 de los índices → columna «Cuándo» (Antes / Más adelante); quices y diagnóstico sin emojis. Se
    conservan ★ y ✓. (3) Botones «Abrir interactivo aquí» y «Abrir en Colab» como botones neutros con los colores del tema
    (antes verde y la insignia amarilla de Colab); la clase `boton-lite` se mantiene porque `construir_lite.py` la usa para
    quitar el botón dentro de JupyterLite. (4) Los resultados de laboratorio quedan como datos de ejemplo de «un grupo», en
    impersonal y sin crédito. (5) «Tipo banco» y «tipo complemento» → «Tipo parcial»; cada página de referencias aclara que
    imitan el estilo de bancos y parciales de la UNAL con enunciados propios. (6) Licencias: MIT para el código
    (`LICENSE`) y CC BY-SA 4.0 para el contenido (`LICENSE-CONTENIDO.md`), a nombre de «los autores del proyecto». (7)
    `CONTRIBUIR.md` explica cómo agregar una materia. El nombre del proyecto y del repositorio no cambia por ahora.
