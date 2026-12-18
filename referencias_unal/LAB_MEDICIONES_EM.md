# Laboratorio de Mediciones Electromagnéticas (2026-2): qué se hizo y qué física había detrás

Resumen de los 12 informes de un grupo de laboratorio (Mediciones Electromagnéticas 2016680, UNAL Bogotá, 2026-2). Lo escribió Claude a partir de los informes. Los números son los que reportó el grupo. No hay nombres de compañeros ni texto copiado de los informes.

**Para qué sirve:** el objetivo es *entender qué se hizo en cada práctica del laboratorio*. En el sitio los números aparecen como datos de ejemplo de un laboratorio, sin dar crédito a nadie. Cada práctica midió algo que la teoría de E&M (y en parte la de Oscilaciones) explica. Úsalo así:

1. **Recuadros en las unidades.** En cada unidad relacionada (ver la columna "Unidad" abajo), agrega un recuadro con el formato
   `> 🧪 **Esto lo mediste en el Lab N (título)**`
   y 3-6 líneas sobre qué midieron, qué predice la teoría de esa unidad, qué salió y por qué se desvió. Cuando se pueda, agrega un mini-ejercicio "con tus números": reproducir el valor teórico que usaron o explicar la desviación.
2. **Página de cierre de E&M**, "Lo que hicimos en el lab, explicado" (`em/laboratorio`). Recorre las 12 prácticas en orden. Para cada una: idea física, montaje en una frase, resultado y lección de medición. Termina con la sección "Hilos entre prácticas" de abajo. Incluye al menos una simulación, por ejemplo la curva de resonancia RLC con los valores de la Práctica 11, mostrando cómo la resistencia interna del generador baja Q.
3. **Probabilidad y Estadística.** Las prácticas usaron regresión ponderada, χ² reducido, incertidumbre interna y externa de una media ponderada, y propagación de errores. Usa estos resultados como ejemplos reales, marcándolos como "resultado reportado en el Lab N", en las unidades de estimación (U08) y regresión (U10).

## Las prácticas

| # | Práctica | Unidad del sitio |
|---|---|---|
| 1 | Fenómenos electrostáticos | E&M U01; un guiño a U06 (descarga como un RC) |
| 2 | Líneas de campo eléctrico | E&M U01, K3 |
| 3 | Líneas equipotenciales | E&M U03 (y U04: blindaje) |
| 4 | Caracterización de elementos de circuito | E&M U06 |
| 5 | Carga y descarga de un condensador (RC con multímetro) | E&M U06; Probabilidad U10 |
| 6 | Resistencias equivalentes | E&M U06 |
| 7 | Puente de Wheatstone | E&M U06; Probabilidad U08 |
| 8 | Campo magnético terrestre con el celular | E&M U07 |
| 9 | Campo de una bobina plana | E&M U08 (Biot-Savart) |
| 10 | Circuito RC con osciloscopio | E&M U06/U10 |
| 11 | Circuito RLC: resonancia | E&M U10; Oscilaciones U01-U02 |
| 12 | Condensador de placas paralelas (guía hecha por el propio grupo) | E&M U04-U05 |

### Práctica 1. Fenómenos electrostáticos
- **Qué hicieron:** cargaron láminas de acrílico y acetato por frotamiento y usaron un electróforo y un electroscopio de hojas para comparar la carga por contacto y la carga por inducción. Midieron cuánto tarda en descargarse el electroscopio por el aire, por puentes de cinta adhesiva de 5, 10 y 15 cm, y con una llama.
- **Resultado:** hay dos signos de carga (el acrílico queda positivo y el acetato negativo con el mismo paño); las cargas se suman y se neutralizan. Tiempos de descarga: aire ≈ 1896 s; cinta de 5, 10 y 15 cm: 478, 546 y 677 s; llama: instantánea.
- **Física detrás:** serie triboeléctrica, conservación de la carga, inducción. La descarga es un "RC" con una resistencia enorme: el tiempo crece con la resistencia del camino (más cinta, más tiempo) y la llama ioniza el aire y la resistencia se desploma.
- **Para el sitio:** en U01, el recuadro de inducción frente a contacto. En U06, un ejercicio que estime el orden de magnitud de la resistencia del aire o de la cinta suponiendo τ = RC con la capacitancia de un electroscopio (unos pF).

### Práctica 2. Líneas de campo eléctrico
- **Qué hicieron:** en una cubeta con agua, entre un electrodo plano y uno circular con 20 V de diferencia, trazaron 5 líneas de campo siguiendo la dirección de máxima diferencia de potencial local.
- **Resultado:** cada línea recupera entre el 97 % y el 99 % de los 20 V. Las líneas llegan perpendiculares al electrodo circular y se concentran cerca de él (el campo es mayor ahí). Cerca del electrodo plano hay efecto de borde. El campo no es uniforme en ninguna parte, porque la separación (20 cm) es comparable al tamaño de los electrodos.
- **Física detrás:** E = −∇V; un conductor es una equipotencial y el campo le llega perpendicular; el campo se intensifica donde hay más curvatura.
- **Para el sitio:** en U01 o K3, una simulación de las líneas de campo y equipotenciales de un plano y un disco, para comparar con lo que mapearon. Pregunta de quiz: ¿por qué en el plano no se cumple la perpendicularidad?

### Práctica 3. Líneas equipotenciales
- **Qué hicieron:** en el mismo montaje, mapearon las equipotenciales de 2, 5, 10, 15 y 18 V (100 puntos).
- **Resultado:** cerca del plano son casi rectas y cerca del anillo se curvan y lo rodean. Sobre el eje, el campo crece de (72 ± 1) V/m a (132 ± 4) V/m al acercarse al anillo. El campo promedio (≈ 91 V/m) coincide en un 4 % con el de la Práctica 2 (94 V/m), medido por otro método. Dentro del anillo, V = (19,69 ± 0,02) V y E ≈ 0: blindaje electrostático.
- **Física detrás:** las líneas de campo son ortogonales a las equipotenciales, y |E| ≈ ΔV/Δs. El interior de un conductor hueco es una equipotencial (jaula de Faraday).
- **Para el sitio:** en U03, un ejercicio "con tus números": a partir de la separación entre equipotenciales, estimar |E| y comparar con 72-132 V/m. En U04, el blindaje del anillo.

### Práctica 4. Caracterización de elementos de un circuito
- **Qué hicieron:** curvas I-V de una resistencia de 690 Ω, un bombillo y un diodo.
- **Resultado:** la resistencia es óhmica, R = (682 ± 9) Ω (R² = 0,99994). El bombillo no es óhmico: pasa de ≈ 3,6 Ω en frío a ≈ 32,6 Ω a 6,5 V porque el filamento se calienta (≈ 1900 K), con I ∝ V^0,54, muy cerca del 7/13 del modelo radiativo. El diodo sigue la ecuación de Shockley (factor de idealidad n = 1,76 ± 0,05) y en inversa bloquea. Con el diodo en inversa midieron la resistencia interna del voltímetro: R_V = (10,6 ± 0,2) MΩ.
- **Física detrás:** ley de Ohm como propiedad del material (no de todos los elementos), resistividad que cambia con la temperatura, efecto de carga de los instrumentos.
- **Para el sitio:** en U06, el recuadro "óhmico frente a no óhmico" y el porqué de un voltímetro con R_V enorme. Ejercicio: qué R_V se necesita para medir 10 kΩ con menos del 1 % de error (respuesta del informe: más de 990 kΩ).

### Práctica 5. Carga y descarga de un condensador (RC con multímetro)
- **Qué hicieron:** cargaron y descargaron un condensador electrolítico (nominal 1 mF) a 10 V a través de una resistencia de unas decenas de kΩ. Grabaron el multímetro en video, obtuvieron 100 puntos por proceso y linealizaron con logaritmos.
- **Resultado:** las curvas son exponenciales y las linealizaciones dan rectas. Por regresión ponderada, τ queda un 7,7 % por encima del teórico en ambos procesos. Como las dos diferencias van en el mismo sentido, la causa es sistemática: la capacitancia real es ≈ 1,08 mF, dentro de la tolerancia. Ponderar fue esencial: sin pesos, los puntos finales (cerca de la resolución del voltímetro) sesgan la pendiente. El χ² reducido de los cuatro métodos (≈ 7,5) mostró dispersión mayor que la esperada, y por eso se reportó la incertidumbre externa.
- **Física detrás:** V_C(t) = V₀(1 − e^{−t/τ}), I(t) = I₀ e^{−t/τ}, τ = RC; la linealización ln V contra t.
- **Para el sitio:** en E&M U06, la simulación de carga y descarga. En Probabilidad U10, el ejemplo de por qué ponderar una regresión cuando la incertidumbre cambia entre puntos y qué significa un χ² reducido ≫ 1.

### Práctica 6. Resistencias equivalentes
- **Qué hicieron:** cuatro resistencias en serie, en paralelo y en mixto, medidas con tres métodos: cálculo teórico con propagación de incertidumbres, óhmetro y ajuste de la curva V-I entre 0 y 30 V.
- **Resultado:** el óhmetro coincide con la teoría en las tres configuraciones. Las curvas V-I salen óhmicas, pero en serie y en mixto dan un 6-8 % más. La causa: el voltaje se leyó en la fuente, así que incluye la caída en la resistencia interna del amperímetro, (1,21 ± 0,18) kΩ en la escala de 2 mA.
- **Física detrás:** reglas de serie y paralelo; el amperímetro ideal tiene R = 0, pero el real no.
- **Para el sitio:** en U06, el recuadro "amperímetro real". Ejercicio: con R_A = 1,2 kΩ, ¿cuánto error introduce en un circuito de unos 15 kΩ? ¿Por qué en paralelo casi no se nota?

### Práctica 7. Puente de Wheatstone
- **Qué hicieron:** midieron cuatro resistencias desconocidas con un puente de hilo de 1 m y las compararon con el código de colores y el óhmetro. Hicieron cinco ensayos por resistencia.
- **Resultado:** R_A ≈ (6530 ± 100) Ω, R_B ≈ (8150 ± 70) Ω, R_C ≈ (1740 ± 30) Ω, R_D ≈ (142 ± 3) Ω. Se verificó la condición de equilibrio R₁/R₂ = L₃/L₄: con R₂ ≈ Rx, el equilibrio queda en el centro del hilo. Los cinco ensayos se dispersan más de lo que dicen sus incertidumbres (χ² reducido de 3 a 11), porque la posición real de equilibrio se determinaba con 0,3-1 cm de incertidumbre, no con 0,05 cm. El error del puente es mínimo cuando el equilibrio está en el centro del hilo.
- **Física detrás:** leyes de Kirchhoff con corriente nula en el galvanómetro; la resistencia de un alambre es proporcional a su longitud.
- **Para el sitio:** en U06, un ejercicio de deducir la condición de equilibrio con Kirchhoff. En Probabilidad U08, la media ponderada, la incertidumbre interna frente a la externa y cuándo usar cada una.

### Práctica 8. Campo magnético terrestre con el celular
- **Qué hicieron:** midieron las tres componentes del campo durante 24 h en una casa de Bogotá con el magnetómetro del celular (Phyphox), unas 200 lecturas por hora.
- **Resultado:** B ≈ (−0,16; 26,75; −13,5) μT, con norma (30,01 ± 0,57) μT e inclinación (26,8 ± 2,9)°, que coinciden con el modelo WMM2025 para Bogotá (29,88 μT y 26,4°). Bz < 0: el campo apunta hacia adentro de la Tierra, porque Bogotá está al norte del ecuador magnético. Las variaciones (hasta 5 μT) eran del entorno de la casa, no del campo terrestre, cuya variación diurna (10-50 nT) es cientos de veces menor.
- **Física detrás:** el campo como vector y sus componentes, la inclinación y la declinación (−8,8° en Bogotá).
- **Para el sitio:** en U07, un recuadro que dé escala: 30 μT es el campo de la Tierra; compararlo con el de la bobina de la Práctica 9 y con un imán de nevera.

### Práctica 9. Campo magnético de una bobina plana
- **Qué hicieron:** midieron el campo en el centro de una bobina de 5, 10 y 15 espiras (D ≈ 12 cm) con corrientes de 0 a 0,5 A, usando el celular y restando el campo de fondo (la lectura con corriente cero).
- **Resultado:** B ∝ NI, con una pendiente de (12,6 ± 0,2) μT/(A·vuelta), igual en las tres series. De ahí sale μ₀ = (1,51 ± 0,07)×10⁻⁶ T·m/A, un 20 % por encima de 4π×10⁻⁷. Es un error sistemático multiplicativo; la causa más probable es que el sensor no quedó en el centro (un corrimiento de ≈ 2,8 cm en el plano de las espiras explica ese 20 %), además de materiales cercanos (el fondo era de 42-43 μT, más que el terrestre). Restar el fondo funcionó gracias a la superposición.
- **Física detrás:** Biot-Savart: en el centro de una espira, B = μ₀NI/(2R); superposición de campos.
- **Para el sitio:** en U08, un ejercicio "con tus números": deducir B = μ₀NI/(2R) y recalcular μ₀ con la pendiente medida. Simulación: B en el plano de la espira en función de la distancia al centro, para ver por qué un corrimiento de 2,8 cm sube el campo un 20 %. Esto enlaza con el problema de bobinas de Helmholtz de los parciales (ver FUENTES_UNAL.md).

### Práctica 10. Circuito RC con osciloscopio
- **Qué hicieron:** con una onda cuadrada del generador midieron con cursores el tiempo medio de descarga, primero sin resistencia externa (C = 0,05; 0,1 y 0,5 μF) y luego con resistencias externas.
- **Resultado:** la resistencia interna del generador es ≈ 50,5 Ω (nominal 50 Ω, un 1 % de error). Con resistencias externas, τ = (R + R_int)C se cumple con un error promedio del 3,5 % (entre 0,7 % y 6,6 %). Se usó t_{1/2} = τ ln 2. A tiempos cortos aparecen la capacitancia parásita y la respuesta del cable BNC.
- **Física detrás:** τ = RC a escala de microsegundos; el generador como fuente real con resistencia interna.
- **Para el sitio:** en U06/U10, la relación t_{1/2} = τ ln 2, y que la resistencia interna del generador entra en serie. **Este dato explica parte de la Práctica 11.**

### Práctica 11. Circuito RLC en serie: resonancia
- **Qué hicieron:** con el generador sinusoidal hicieron un barrido de frecuencia y midieron con el osciloscopio el voltaje en la resistencia y el desfase respecto a la fuente; calcularon la potencia disipada.
- **Resultado:** la resonancia experimental quedó en ≈ 82,5 kHz, con una potencia máxima de ≈ 29 mW; ahí el desfase es mínimo (≈ 4,5° a 83 kHz), es decir, corriente y voltaje casi en fase. Con el ancho de banda a media potencia salió Q ≈ 4,75, frente a 7,07 teórico. Diferencia atribuida a resistencias internas, tolerancias y pérdidas.
- **Física detrás:** el RLC es un oscilador amortiguado y forzado: en resonancia X_L = X_C, la impedancia es mínima (Z = R) y Q = ω₀/Δω = (1/R)√(L/C).
- **Para el sitio:** en E&M U10 y en Oscilaciones U02 (resonancia y potencia absorbida), que es la misma física. Ejercicio clave: si a la R del circuito se le suman los ≈ 50 Ω del generador (Práctica 10) y la resistencia de la bobina, ¿cuánto baja Q? Simulación con deslizador de R_total que muestre la curva de potencia ensanchándose. Advertencia: la sección de procedimiento del informe trae unos valores de L, C y R que no son coherentes con 82,5 kHz, así que el sitio no debe reconstruir L y C desde ahí. Trabaja con f₀ y Q medidos.

### Práctica 12. Condensador de placas paralelas (guía diseñada por el grupo)
- **Qué hicieron:** con placas circulares ajustables y un capacímetro, midieron la capacitancia contra la separación (1 a 75 mm) en aire, y luego con láminas de papel, acrílico y vidrio entre las placas.
- **Resultado:** C contra 1/d es lineal. La pendiente da ε₀ con un error de ≈ 17,7 %, atribuido a efectos de borde, capacitancias parásitas y falta de paralelismo. Los dieléctricos aumentan la capacitancia (vidrio > acrílico > papel), pero las permitividades relativas salieron menores que las de tabla, por el aire atrapado y el mal contacto.
- **Física detrás:** C = ε₀A/d; un dieléctrico multiplica C por ε_r; una capa de aire en serie con el dieléctrico es un par de condensadores en serie.
- **Para el sitio:** en U04, el recuadro sobre C contra 1/d y por qué a separaciones grandes los bordes pesan más. En U05, un ejercicio que explique con un condensador en serie (aire + dieléctrico) por qué la ε_r medida sale menor que la real.

## Hilos entre prácticas (para la página de cierre)

- **El mismo campo, medido dos veces:** las Prácticas 2 y 3 midieron el campo del mismo montaje por métodos independientes (líneas de campo y separación de equipotenciales) y coincidieron en un 4 %. Esa es la relación E = −∇V vista con datos.
- **Los instrumentos también son circuito:** el voltímetro tiene R_V ≈ 10,6 MΩ (Práctica 4); el amperímetro, ≈ 1,2 kΩ en la escala de 2 mA (Práctica 6); el generador, ≈ 50 Ω (Práctica 10). Cada uno explica una desviación: casi nada en la 4, un 6-8 % en la 6 y parte de la Q baja en la 11.
- **De primer a segundo orden:** el RC (Prácticas 5 y 10) decae exponencialmente con una sola constante τ. El RLC (Práctica 11) ya oscila y resuena. Es el puente natural hacia Oscilaciones y Ondas.
- **Errores sistemáticos que se delatan solos:** τ un 7,7 % alto en carga y descarga por igual (Práctica 5); μ₀ un 20 % alto igual en las tres series (Práctica 9); ε₀ con ≈ 18 % (Práctica 12). Cuando la desviación es la misma en todas las series, la causa no es aleatoria.
- **Estadística real:** regresión ponderada (Prácticas 5 y 9), χ² reducido e incertidumbre externa (Prácticas 5 y 7), propagación de errores (todas). Material para Probabilidad U08 y U10.
- **El fondo que se resta:** el campo terrestre de la Práctica 8 (≈ 30 μT) es el fondo que se restó en la Práctica 9, por superposición.
