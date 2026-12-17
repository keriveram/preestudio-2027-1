# Nivelación de entrada por materia (encargo de Orizo, 17 dic 2026)

**Objetivo, en palabras de Orizo:** entrar a cada materia "sin que todo me parezca chino". El diagnóstico general y los mini-diagnósticos de 5 preguntas ya existen, pero no bastan: cada materia necesita una **puerta de entrada** que diga qué debe saber, lo evalúe y lo nivele, y le muestre el vocabulario y la notación de las primeras semanas.

## Qué agregar en cada materia

Orden dentro de cada sección: `index` (Presentación) → `diagnostico` (ampliado) → **`nivelacion` (nueva)** → U01…

### 1. Ampliar `diagnostico` (de 5 a 10-12 preguntas)
- Mantén las 5 actuales y agrega 5-7. Cubre todos los prerrequisitos de la lista de abajo.
- Cada `@tema` debe enlazar a la sección correspondiente de `nivelacion` de esa materia, o a un mini-repaso del Módulo 0.
- Al final, un mensaje según el puntaje: "Listo para empezar", "Repasa estos temas (≈ 1 h)" o "Haz la nivelación completa (≈ 3-4 h) antes de la U01".

### 2. Página nueva `nivelacion` ("Antes de empezar")
Secciones, en este orden:
1. **Qué vas a ver y por qué** (media página): la idea grande de la materia en lenguaje llano y para qué la usa un físico.
2. **Lo que necesitas saber** (los prerrequisitos de la lista de abajo): para cada uno, un repaso corto (explicación de 5-10 líneas, 1 ejemplo resuelto y 2-3 ejercicios con pistas plegadas), o un enlace al mini-repaso del Módulo 0 si ya existe y basta.
3. **Glosario de las primeras semanas**: 12-20 términos que el profesor va a usar desde la clase 1, cada uno con una definición en una frase y un ejemplo ("flujo", "densidad lineal de carga λ", "modo normal", "variable aleatoria", "primitiva"…).
4. **Notación que vas a ver**: una tabla de símbolos con su lectura en voz alta y su significado (∮, ∇·, dA, Δ, ∑, ∫∫_R, ε₀, μ₀, ω₀, γ, Q, P(A|B), E[X], σ²…), con las convenciones que pueden confundir (por ejemplo, θ y φ en esféricas: matemáticos frente a físicos, ya anotado en DECISIONES.md).
5. **Cómo se ven las dos primeras semanas**: qué temas y qué tipo de ejercicio esperar, y un ejercicio típico de primera semana resuelto paso a paso.
6. **Quiz de salida** (5 preguntas): "¿ya puedo empezar la U01?".

### 3. Mini-repasos nuevos del Módulo 0 (`modulo0/repasos/`)
Agrega estos repasos, que usan varias materias y hoy no existen. Agrega también sus temas al diagnóstico general (2-3 preguntas por tema nuevo):
- **Funciones elementales y sus gráficas:** exponencial, logaritmo, trigonométricas inversas, valor absoluto, funciones a trozos, transformaciones de gráficas. (Integral, Probabilidad)
- **Geometría analítica en 2D y 3D:** rectas y cónicas; rectas y planos en el espacio; esfera, cilindro y paraboloide. (Vectorial, E&M)
- **Aproximaciones lineales y de orden 2:** sen x ≈ x, cos x ≈ 1 − x²/2, (1+x)^n ≈ 1 + nx, con su interpretación física (pequeñas oscilaciones, campo lejano de un dipolo). Viene de Diferencial y aquí se ve sin series. (Oscilaciones, E&M)
- **Kit mínimo de integrales para empezar:** qué es una integral como "suma de pedacitos", ∫xⁿ, ∫1/x, ∫e^{ax}, ∫sen y cos, sustitución simple, y cómo plantear dq = λ dx o dm = ρ dV. **Importante:** E&M, Vectorial y Probabilidad usan integrales desde las primeras semanas, mientras Integral las está apenas definiendo. Este kit es el equivalente del "kit de cálculo vectorial justo a tiempo" de E&M, pero para integrales. (E&M, Vectorial, Probabilidad)
- **Conjuntos y conteo básico:** unión, intersección, complemento, diagramas de Venn, principio multiplicativo, factorial, combinaciones. (Probabilidad)
- **Unidades SI, prefijos y órdenes de magnitud:** μ, n, p, k, M; análisis dimensional; valores típicos (carga del electrón, ε₀, campo terrestre ≈ 30 μT, según LAB_MEDICIONES_EM.md). (E&M, Oscilaciones)

### Prerrequisitos por materia (lo que debe cubrir cada `nivelacion`)

- **Cálculo Integral:** derivadas de todas las funciones elementales, incluidas las trigonométricas inversas, exp y ln (integrar es derivar al revés: hay que reconocerlas); regla de la cadena; gráficas de funciones; áreas geométricas; sumatorias y su notación; límites al infinito; identidades trigonométricas; álgebra de fracciones, división de polinomios y completar el cuadrado (para fracciones parciales y sustitución trigonométrica); teorema del valor medio de Diferencial.
- **Cálculo Vectorial:** vectores, producto punto y cruz, proyecciones; rectas y planos en 3D; cónicas y cuádricas (reconocer z = x² + y², x² + y² = 1 en 3D…); curvas de nivel; derivadas de una variable; determinantes 2×2 y 3×3 (Álgebra Lineal); coordenadas polares (en Integral U4 llegan tarde: aquí, lo mínimo); el kit mínimo de integrales.
- **Electricidad y Magnetismo:** vectores y componentes; segunda ley de Newton, trabajo, energía potencial y fuerzas conservativas; gravedad de Newton como modelo de una ley del inverso del cuadrado; el kit mínimo de integrales con densidades (λ, σ, ρ); simetría (qué componentes se cancelan); prefijos SI y órdenes de magnitud; aproximaciones (campo lejano); coordenadas polares, cilíndricas y esféricas a nivel de dibujo.
- **Oscilaciones y Ondas:** el MAS de Newtoniana (x(t) = A cos(ωt + φ), ω = √(k/m), energía); aproximaciones de ángulo pequeño; números complejos y la fórmula de Euler; derivar e^{iωt}; identidades de suma de ángulos y de producto a suma (pulsaciones); matrices, valores y vectores propios (Álgebra Lineal); integrales de productos de senos y cosenos (lo mínimo).
- **Probabilidad y Estadística:** conjuntos y conteo; fracciones y porcentajes; sumatorias y series geométricas; exponencial y logaritmo; el kit mínimo de integrales (densidades, ∫e^{−λx}); lectura de gráficas e histogramas; promedio, desviación estándar e incertidumbre como se usaron en los laboratorios (ver LAB_MEDICIONES_EM.md).

## Reglas
- Mismo formato que el resto del sitio: NÚCLEO / PROFUNDIZACIÓN, pistas plegadas, quices que se califican solos, gráficas con números en los ejes, al menos una visualización por página `nivelacion`.
- Nivel: alguien que aprobó Diferencial, Lineal y Newtoniana pero puede tener los temas oxidados. Tono amable, sin dar nada por obvio.
- Agrega las páginas nuevas a `INDICE` en `herramientas/construir.py` (el `_toc.yml` se genera desde ahí) y verifica que el libro compile.
- Cada página nueva es una casilla de PROGRESO.md: construir, ejecutar, compilar, commit y push.
