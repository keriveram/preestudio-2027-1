# Temario detallado del preestudio 2027-1

Este archivo fija **qué** se cubre en el sitio, materia por materia y unidad por unidad.
Cada unidad es **una página** del Jupyter Book (un cuaderno `.ipynb`), salvo las páginas de
apoyo (formulario, evaluación final, referencias), que son Markdown.

Convenciones:

- **[N]** = NÚCLEO: lo mínimo para llegar bien a clase.
- **[P]** = PROFUNDIZACIÓN: si sobra tiempo.
- 🔗 = conexión con otra materia (aparece como recuadro en las dos unidades que se tocan).
- Los temarios de Cálculo Vectorial y E&M no tienen programa oficial detallado; lo que se supuso
  está en `DECISIONES.md`.

---

## Módulo 0 — Común (va primero)

| Página | Contenido |
|---|---|
| Diagnóstico general | 24 preguntas autocalificadas sobre: límites, derivadas, trigonometría, álgebra, vectores, números complejos, Newton y energía, sistemas lineales y valores propios. Resultado por tema y enlace al mini-repaso correspondiente. |
| Python mínimo | numpy (arreglos, `linspace`, operaciones vectorizadas), matplotlib (`plot`, ejes, etiquetas, varias curvas, subgráficas), ipywidgets (`interact`, deslizadores). Cómo leer y modificar las simulaciones del sitio. |
| Mini-repaso: límites | Idea de límite, límites laterales, formas indeterminadas, $\lim \frac{\sin x}{x}$, límites al infinito, continuidad. |
| Mini-repaso: derivadas | Definición, reglas (producto, cociente, cadena), derivadas de funciones elementales, derivada implícita, aproximación lineal, L'Hôpital. |
| Mini-repaso: trigonometría | Círculo unitario, identidades (pitagórica, ángulo doble, suma), radianes, gráficas, funciones inversas. |
| Mini-repaso: álgebra | Factorización, fracciones algebraicas, completar cuadrados, exponentes y logaritmos, desigualdades. |
| Mini-repaso: vectores | Componentes, norma, producto punto y cruz, proyecciones, rectas y planos. |
| Mini-repaso: números complejos | Forma binómica y polar, fórmula de Euler, multiplicación como rotación, raíces. |
| Mini-repaso: Newton y energía | Segunda ley, diagramas de cuerpo libre, trabajo, energía cinética y potencial, conservación, ley de Hooke. |
| Mini-repaso: sistemas lineales y valores propios | Eliminación de Gauss, determinante, valores y vectores propios, diagonalización de matrices simétricas 2×2. |

---

## 1. Cálculo Integral en una Variable (2015556)

Presentación, mini-diagnóstico (5 preguntas: derivadas, cadena, áreas, sumatorias, límites al infinito).

### U1A. Primitivas, sumatorias y sumas de Riemann
- [N] Primitiva (antiderivada) y la constante $C$; tabla básica de primitivas.
- [N] Problemas de valor inicial: posición a partir de velocidad, velocidad a partir de aceleración.
- [N] Notación sigma, propiedades, fórmulas $\sum k$, $\sum k^2$, $\sum k^3$.
- [N] Área bajo una curva como límite; sumas de Riemann (izquierda, derecha, punto medio).
- [P] Sumas superiores e inferiores; idea de integrabilidad.

### U1B. Integral definida, teorema fundamental e integración numérica
- [N] Integral definida y propiedades (linealidad, aditividad, comparación).
- [N] Teorema del valor medio para integrales; valor promedio de una función.
- [N] Teorema fundamental del cálculo (partes 1 y 2); derivar $\int_a^{g(x)} f(t)\,dt$.
- [N] Integración numérica: regla del trapecio y de Simpson; orden del error.
- [P] Demostración del TFC; estimación de error de Simpson.
- 🔗 Oscilaciones: integración numérica de movimientos y del periodo del péndulo.

### U2A. Sustitución e integración por partes
- [N] Sustitución (cambio de variable) en integrales indefinidas y definidas.
- [N] Integración por partes; regla LIATE como heurística; integrales cíclicas ($e^x\sin x$).
- [P] Fórmulas de reducción.

### U2B. Integrales trigonométricas y sustitución trigonométrica
- [N] Potencias de seno y coseno; productos $\sin(mx)\cos(nx)$.
- [N] Potencias de tangente y secante.
- [N] Sustitución trigonométrica para $\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$, $\sqrt{x^2-a^2}$.
- 🔗 Oscilaciones: $\int_0^{2\pi}\sin(mx)\sin(nx)\,dx = \pi\,\delta_{mn}$, base de la ortogonalidad de Fourier.

### U2C. Fracciones parciales, sustituciones especiales e integrales impropias
- [N] Fracciones parciales (factores lineales, repetidos, cuadráticos irreducibles).
- [N] Integrales impropias de tipo 1 (intervalo infinito) y tipo 2 (integrando no acotado); criterio $p$ y comparación.
- [P] Sustituciones especiales: $t=\tan(x/2)$ (Weierstrass), racionalización de raíces.
- 🔗 Probabilidad: $\int_0^\infty \lambda e^{-\lambda x}dx = 1$ y la integral gaussiana.

### U3A. Área entre curvas y volúmenes
- [N] Área entre curvas (integrando en $x$ o en $y$).
- [N] Volúmenes por secciones transversales; discos y arandelas; cascarones cilíndricos.
- [P] Elección del método según la geometría; sólidos con secciones no circulares.

### U3B. Longitud de arco, superficies, centros de masa, trabajo e introducción a EDO
- [N] Longitud de arco; área de superficie de revolución.
- [N] Momentos y centros de masa (varillas y láminas).
- [N] Trabajo de una fuerza variable (resorte, bombeo de líquidos).
- [N] Introducción a EDO: variables separables, crecimiento y decaimiento exponencial, ley de enfriamiento.
- [P] Teorema de Pappus; campo de pendientes.
- 🔗 E&M: la carga de un condensador (circuito RC) es una EDO separable.

### U4. Coordenadas polares
- [N] Coordenadas polares, conversión, gráficas (círculos, cardioides, rosas, espirales).
- [N] Área en polares $\frac12\int r^2\,d\theta$; longitud de arco en polares.
- [P] Tangentes en polares; cónicas en polares (órbitas).
- 🔗 Vectorial: integrales dobles en polares.

### U5A. Sucesiones y series: convergencia y criterios
- [N] Sucesiones: límite, monotonía y acotación.
- [N] Series: sumas parciales, serie geométrica, telescópica, criterio de divergencia.
- [N] Criterios: integral, comparación directa y en el límite, razón, raíz; series $p$.
- [P] Estimación del residuo con el criterio de la integral.

### U5B. Series alternantes, series de potencias y Taylor
- [N] Series alternantes (criterio de Leibniz, cota del error); convergencia absoluta y condicional.
- [N] Series de potencias: radio e intervalo de convergencia; derivar e integrar término a término.
- [N] Series de Taylor y Maclaurin de $e^x$, $\sin x$, $\cos x$, $\ln(1+x)$, $(1+x)^k$; polinomio de Taylor y residuo.
- [P] Fórmula de Euler a partir de series; series binomiales en física.
- 🔗 Oscilaciones: $\sin\theta\approx\theta$ para ángulos pequeños; corrección al periodo del péndulo.

Además: formulario de una página, evaluación final tipo parcial, referencias.

---

## 2. Cálculo Vectorial (2015162)

Presentación, mini-diagnóstico (5 preguntas: producto punto y cruz, derivadas parciales intuitivas, integrales iteradas simples, parametrización, determinantes).

### U01. Funciones de varias variables y derivadas parciales
- [N] Campos escalares, gráficas, curvas y superficies de nivel.
- [N] Límites y continuidad (idea; caminos que dan límites distintos).
- [N] Derivadas parciales, interpretación geométrica, derivadas de orden superior (Clairaut).
- [N] Plano tangente, aproximación lineal y diferencial.
- [P] Diferenciabilidad rigurosa.

### U02. Gradiente, derivada direccional y regla de la cadena
- [N] Derivada direccional y gradiente; el gradiente es perpendicular a las curvas de nivel.
- [N] Regla de la cadena (formas con diagramas de árbol y matricial).
- [N] Campos vectoriales y su matriz jacobiana (derivada de una función $\mathbb{R}^n\to\mathbb{R}^m$).
- [P] Derivación implícita en varias variables.
- 🔗 E&M: $\mathbf{E}=-\nabla V$.

### U03. Máximos, mínimos y multiplicadores de Lagrange
- [N] Puntos críticos, criterio de la segunda derivada (hessiana).
- [N] Extremos absolutos en regiones cerradas y acotadas.
- [N] Multiplicadores de Lagrange (una restricción).
- [P] Dos restricciones; interpretación del multiplicador.

### U04. Integrales dobles
- [N] Integral doble como volumen; teorema de Fubini; regiones tipo I y tipo II; cambiar el orden.
- [N] Integrales dobles en coordenadas polares.
- [N] Aplicaciones: área, masa, centro de masa, momento de inercia.
- 🔗 Integral: área en polares $\frac12\int r^2d\theta$.

### U05. Integrales triples y cambio de variables
- [N] Integrales triples sobre regiones generales.
- [N] Coordenadas cilíndricas y esféricas (elementos de volumen).
- [N] Cambio de variables general y el jacobiano.
- [P] Jacobiano en transformaciones no lineales poco comunes.
- 🔗 E&M: cargas con densidad volumétrica en esferas y cilindros.

### U06. Campos vectoriales e integrales de línea
- [N] Curvas parametrizadas, velocidad, longitud de arco.
- [N] Integral de línea de un campo escalar y de un campo vectorial (trabajo).
- [N] Campos conservativos, función potencial, teorema fundamental de las integrales de línea, independencia del camino.
- [P] Prueba de que un campo es conservativo en regiones simplemente conexas.
- 🔗 E&M: potencial eléctrico y fem.

### U07. Teorema de Green
- [N] Circulación y flujo en el plano; enunciado y uso del teorema de Green.
- [N] Área con integrales de línea.
- [P] Regiones con huecos.

### U08. Divergencia y rotacional
- [N] Definiciones, interpretación física (fuentes y remolinos), operador nabla.
- [N] Identidades: $\nabla\times\nabla f = 0$, $\nabla\cdot(\nabla\times\mathbf F)=0$; laplaciano.
- [P] Divergencia y rotacional en coordenadas cilíndricas y esféricas.
- 🔗 E&M: $\nabla\cdot\mathbf E=\rho/\varepsilon_0$, $\nabla\times\mathbf B=\mu_0\mathbf J$.

### U09. Superficies paramétricas e integrales de superficie
- [N] Superficies parametrizadas, vector normal, área de superficie.
- [N] Integral de superficie de un campo escalar; flujo de un campo vectorial; orientación.
- [P] Superficies a trozos.
- 🔗 E&M: flujo eléctrico.

### U10. Teoremas de Stokes y de Gauss
- [N] Teorema de Stokes (rotacional ↔ circulación); teorema de la divergencia (Gauss).
- [N] Aplicaciones: leyes de Maxwell en forma diferencial, ecuación de continuidad.
- [P] Visión unificada (teorema fundamental generalizado).
- 🔗 E&M: paso de las leyes integrales a las diferenciales.

Además: formulario, evaluación final, referencias.

---

## 3. Electricidad y Magnetismo (2016657)

Nivel Purcell / Griffiths caps. 1-7, unidades SI. Presentación, mini-diagnóstico (5 preguntas:
vectores en 3D, integrales simples con $1/r^2$, energía potencial, circuito en serie, producto cruz).

Incluye el **kit de cálculo vectorial justo a tiempo** (páginas K1-K4), ubicado justo antes de
la unidad que lo usa y enlazado a la unidad completa de Vectorial.

### U01. Ley de Coulomb y campo eléctrico
- [N] Carga, cuantización y conservación; ley de Coulomb; superposición.
- [N] Campo eléctrico de cargas puntuales y de distribuciones continuas (varilla, anillo, disco).
- [N] Líneas de campo; dipolo eléctrico.
- [P] Dipolo en campo externo (torque y energía).

### K1. Kit justo a tiempo: flujo
- [N] Flujo de un campo a través de una superficie; $\mathbf F\cdot\hat n\,dA$; superficies cerradas.

### K2. Kit justo a tiempo: divergencia
- [N] Divergencia como "fuente por unidad de volumen"; teorema de la divergencia intuitivo.

### U02. Ley de Gauss
- [N] Flujo eléctrico; ley de Gauss; simetrías esférica, cilíndrica y plana.
- [N] Forma diferencial $\nabla\cdot\mathbf E=\rho/\varepsilon_0$.
- [P] Campo dentro de una esfera con densidad no uniforme.

### K3. Kit justo a tiempo: integral de línea y gradiente
- [N] Integral de línea (trabajo), independencia del camino, gradiente.

### U03. Potencial eléctrico
- [N] Diferencia de potencial, $V$ de cargas puntuales y distribuciones; $\mathbf E=-\nabla V$.
- [N] Superficies equipotenciales; energía potencial de un sistema de cargas.
- [P] Energía almacenada en el campo; ecuación de Poisson y Laplace (idea).

### U04. Conductores y capacitancia
- [N] Conductores en equilibrio; campo superficial; blindaje.
- [N] Capacitancia (placas paralelas, esférico, cilíndrico); serie y paralelo; energía $\frac12CV^2$.
- [P] Método de imágenes (idea).

### U05. Dieléctricos
- [N] Polarización, constante dieléctrica, efecto en la capacitancia.
- [N] Campo $\mathbf D$ y ley de Gauss en medios.
- [P] Cargas ligadas superficiales y volumétricas.

### U06. Corriente, resistencia y circuitos DC
- [N] Corriente, densidad de corriente, ley de Ohm (micro y macro), resistividad, potencia.
- [N] Reglas de Kirchhoff, resistencias en serie y paralelo, fem y resistencia interna.
- [N] Circuito RC: carga y descarga, constante de tiempo.
- [P] Ecuación de continuidad.
- 🔗 Integral: la EDO del circuito RC.

### U07. Campo magnético y fuerza de Lorentz
- [N] Fuerza de Lorentz, movimiento ciclotrónico, selector de velocidades.
- [N] Fuerza sobre corrientes; torque sobre una espira; momento magnético.
- [P] Efecto Hall.

### K4. Kit justo a tiempo: rotacional y circulación
- [N] Circulación, rotacional como "remolino por unidad de área", teorema de Stokes intuitivo.

### U08. Biot-Savart y ley de Ampère
- [N] Ley de Biot-Savart (alambre recto, espira circular).
- [N] Ley de Ampère; solenoide y toroide; fuerza entre alambres.
- [N] Forma diferencial $\nabla\times\mathbf B=\mu_0\mathbf J$; $\nabla\cdot\mathbf B=0$.
- [P] Potencial vectorial (idea).

### U09. Inducción: Faraday, Lenz e inductancia
- [N] Flujo magnético, ley de Faraday, ley de Lenz, fem de movimiento.
- [N] Autoinductancia, inductancia mutua, energía magnética $\frac12LI^2$.
- [P] Corrientes de Foucault.

### U10. Circuitos RL, LC y RLC
- [N] Circuito RL (crecimiento y decaimiento de corriente).
- [N] Circuito LC: oscilación de energía entre $C$ y $L$.
- [N] Circuito RLC: amortiguamiento; RLC forzado y resonancia (introducción con fasores).
- 🔗 Oscilaciones: es el mismo oscilador amortiguado y forzado.

### U11. Materiales magnéticos
- [N] Magnetización, $\mathbf H$, susceptibilidad; dia-, para- y ferromagnetismo; histéresis.
- [P] Corrientes de magnetización.

### U12. Ecuaciones de Maxwell
- [N] Corriente de desplazamiento; las cuatro ecuaciones en forma integral y diferencial.
- [N] Paso de la forma integral a la diferencial con Gauss y Stokes.
- [N] Ecuación de onda para $\mathbf E$ y $\mathbf B$; $c=1/\sqrt{\mu_0\varepsilon_0}$.
- 🔗 Oscilaciones: ondas electromagnéticas (unidad 10).

Además: formulario, evaluación final, referencias.

---

## 4. Oscilaciones y Ondas (2016682)

Temario tipo Crawford / French, siguiendo las notas de A. Guerrero de Mesa (UNAL, 2005).
Presentación, mini-diagnóstico (5 preguntas: complejos, derivadas de $e^{i\omega t}$, Hooke,
valores propios, identidades trigonométricas).

### P1. Pre-módulo: números complejos y fasores
- [N] Forma polar, fórmula de Euler, $e^{i\omega t}$ como vector que gira; fasores.
- [N] Sumar oscilaciones de igual frecuencia con fasores; parte real.
- [P] Impedancia compleja.

### P2. Pre-módulo: EDO lineales de 2.º orden con coeficientes constantes
- [N] Ecuación característica; raíces reales distintas, repetidas y complejas.
- [N] Condiciones iniciales; principio de superposición.
- [N] Ecuación no homogénea con forzamiento sinusoidal: solución particular con exponenciales complejas.
- [P] Método numérico (Euler, Runge-Kutta en Python).

### U01. Osciladores libres y amortiguados
- [N] Masa-resorte, péndulo (ángulos pequeños), circuito LC: misma ecuación.
- [N] Energía del oscilador; amortiguamiento débil, crítico y sobreamortiguado.
- [N] Factor de calidad $Q$ y decaimiento de la energía.
- 🔗 Integral: $\sin\theta\approx\theta$ (Taylor). 🔗 E&M: circuito LC.

### U02. Oscilador amortiguado y forzado; resonancia
- [N] Transitorio y estado estacionario; amplitud y fase en función de $\omega$.
- [N] Resonancia; ancho de banda y $Q$; potencia absorbida (curva lorentziana).
- [N] Superposición de forzamientos.
- 🔗 E&M: circuito RLC forzado.

### U03. Dos osciladores acoplados
- [N] Modos normales, determinante secular, frecuencias normales.
- [N] Pulsaciones (batidos) e intercambio de energía.
- 🔗 Álgebra Lineal: modos normales = vectores propios; determinante secular = polinomio característico.

### U04. Dos osciladores amortiguados y forzados
- [N] Coordenadas normales; respuesta forzada de un sistema acoplado; absorción resonante en dos picos.
- [P] Absorbedor dinámico de vibraciones.

### U05. N osciladores acoplados
- [N] Cadena de masas y resortes (y cuerda con cuentas); condiciones de frontera.
- [N] Espectro de frecuencias $\omega_n = 2\omega_0\sin\frac{n\pi}{2(N+1)}$; relación de dispersión.
- 🔗 Álgebra Lineal: matriz tridiagonal y sus valores propios.

### U06. Redes forzadas: rango dispersivo y reactivo
- [N] Forzar una cadena por un extremo; por encima de la frecuencia de corte la respuesta decae (rango reactivo).
- [N] Filtros mecánicos y eléctricos (pasa-bajos).

### U07. Límite continuo: ecuación de onda
- [N] De la cadena a la cuerda: ecuación de onda $\partial_t^2 y = v^2\partial_x^2 y$.
- [N] Ondas viajeras (d'Alembert) y estacionarias; ecuación de Klein-Gordon y ondas evanescentes.
- [P] Velocidad de grupo y de fase en medios dispersivos.

### U08A. Series de Fourier desde cero
- [N] Ortogonalidad de senos y cosenos; coeficientes; ejemplos (onda cuadrada, diente de sierra).
- [N] Fenómeno de Gibbs; modos de una cuerda pulsada.
- 🔗 Integral: integrales de productos de senos y cosenos.

### U08B. Transformada de Fourier, paquetes de onda e incertidumbre
- [N] Paquetes de onda; modulación; relación $\Delta\omega\,\Delta t \sim 1$ y $\Delta k\,\Delta x\sim1$.
- [N] Transformada de Fourier (idea, FFT en Python).
- [P] Relación con la incertidumbre cuántica.

### U09. Ondas sonoras
- [N] Ondas en cuerdas (impedancia, reflexión y transmisión), membranas (modos), tubos abiertos y cerrados.
- [N] Velocidad del sonido; intensidad y decibeles; sonido musical (armónicos, timbre).

### U10. Ondas electromagnéticas (**después de ver Maxwell en E&M**)
- [N] Línea de transmisión como límite continuo LC; impedancia característica.
- [N] Ondas planas, polarización (lineal, circular, elíptica).
- [P] Medios conductores (profundidad de penetración), guías de onda (frecuencia de corte).
- 🔗 E&M: ecuaciones de Maxwell.

Además: formulario, evaluación final, referencias.

---

## 5. Probabilidad y Estadística Fundamental (1000013)

Presentación, mini-diagnóstico (5 preguntas: sumatorias, integrales de densidades, fracciones,
conteo básico, lectura de gráficas). Ejemplos con datos de física simulados (mediciones de
péndulos, tiempos de caída, conteos radiactivos, resistencias).

### U01. Conceptos básicos, tipos de variables y escalas
- [N] Población, muestra, parámetro, estadístico; variables cualitativas y cuantitativas; escalas nominal, ordinal, de intervalo y de razón.

### U02. Datos de una variable
- [N] Tablas de frecuencia, histogramas, diagramas de caja.
- [N] Media, mediana, moda, cuartiles, percentiles, varianza, desviación estándar, rango intercuartílico.
- [N] Forma (asimetría) y datos atípicos.

### U03. Datos de dos variables y correlación
- [N] Diagramas de dispersión, covarianza, coeficiente de correlación de Pearson.
- [N] Correlación no es causalidad; tablas de contingencia.

### U04. Probabilidad
- [N] Espacio muestral, eventos, axiomas; conteo (permutaciones y combinaciones).
- [N] Probabilidad condicional, independencia, probabilidad total y teorema de Bayes.

### U05. Variables aleatorias
- [N] Discretas y continuas; función de probabilidad, densidad, distribución acumulada.
- [N] Esperanza, varianza, percentiles; propiedades de linealidad.
- 🔗 Integral: esperanza y varianza como integrales.

### U06A. Modelos discretos
- [N] Bernoulli, binomial, hipergeométrica, Poisson (conteos radiactivos).

### U06B. Modelos continuos
- [N] Uniforme, exponencial, normal; estandarización y tabla normal.
- 🔗 Integral: integrales impropias de la normal y la exponencial.

### U07. Muestreo y teorema central del límite
- [N] Distribución de la media muestral; error estándar; teorema central del límite.
- [N] Distribuciones $t$, $\chi^2$ (presentación).

### U08. Estimación puntual e intervalos de confianza
- [N] Estimadores (insesgamiento); intervalos para la media ($\sigma$ conocida y desconocida), proporción y varianza; tamaño de muestra.
- 🔗 Laboratorios: reportar $\bar x \pm$ incertidumbre.

### U09. Pruebas de hipótesis
- [N] Hipótesis nula y alterna, errores tipo I y II, valor $p$.
- [N] Pruebas para media, proporción, varianza y dos poblaciones.

### U10. Regresión lineal simple
- [N] Mínimos cuadrados, interpretación de pendiente e intercepto, $R^2$, residuos.
- [N] Incertidumbre de la pendiente; propagación de errores.
- 🔗 Laboratorios: ajustes lineales (ley de Hooke, periodo del péndulo vs. $\sqrt{L}$).

Además: formulario, evaluación final, referencias.
