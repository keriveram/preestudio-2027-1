# Doce prácticas de laboratorio de E&M, explicadas

**Tiempo estimado:** 1.5 h · **Para quién:** esta página recorre las 12 prácticas de un curso típico de Mediciones
Electromagnéticas y dice qué física hay detrás de cada una. Si no tomaste ese curso, sirve igual: cada práctica es un experimento clásico de E&M.
**Al terminar podrás:** explicar en dos frases qué midió cada práctica y por qué salió como salió, reconocer cuándo una
desviación es sistemática y no ruido, y ver los hilos que unen las prácticas entre sí y con el curso.

Los números son los que reportó un grupo de estudiantes en sus informes y se usan como datos de ejemplo. Cada práctica tiene cuatro partes: la **idea física**, el
**montaje** en una frase, el **resultado** y la **lección de medición**, que es lo que la práctica enseña sobre medir y que
sirve para el siguiente laboratorio. El enlace al final de cada una lleva a la unidad donde está la teoría y el recuadro «En el laboratorio».

## Electrostática: Prácticas 1 a 3 · Esencial

### Práctica 1. Fenómenos electrostáticos

- **Idea física:** hay dos signos de carga, la carga se conserva y se puede separar sin tocar (inducción).
- **Montaje:** láminas de acrílico y acetato frotadas, un electróforo y un electroscopio de hojas.
- **Resultado:** con el mismo paño, el acrílico quedó positivo y el acetato negativo; las cargas se sumaron y se
  neutralizaron. El electroscopio se descargó en ≈ 1896 s por el aire, en 478, 546 y 677 s por puentes de cinta de 5, 10 y
  15 cm, y al instante con una llama.
- **Lección de medición:** un tiempo de descarga mide una resistencia. La descarga es un RC con $R$ enorme: más cinta, más
  $R$, más tiempo; la llama ioniza el aire y $R$ se desploma. Ver [U01](u01-coulomb-campo.ipynb) y el ejercicio 12 de la
  [U06](u06-corriente-circuitos-dc.ipynb).

### Práctica 2. Líneas de campo eléctrico

- **Idea física:** el campo apunta hacia donde el potencial baja más rápido, $\mathbf E=-\nabla V$, y llega perpendicular a un
  conductor.
- **Montaje:** cubeta con agua, un electrodo plano y uno circular a 20 V; cinco líneas trazadas buscando la dirección de
  máxima diferencia de potencial.
- **Resultado:** cada línea recuperó entre el 97 % y el 99 % de los 20 V. Las líneas llegaron perpendiculares al electrodo
  circular y se apretaron cerca de él; junto a los extremos del plano se abrieron (efecto de borde).
- **Lección de medición:** un modelo ideal (placas infinitas) falla cuando la separación es comparable al tamaño de los
  electrodos; aquí 20 cm lo era, y el campo no fue uniforme en ninguna parte. Ver [U01](u01-coulomb-campo.ipynb).

### Práctica 3. Líneas equipotenciales

- **Idea física:** equipotenciales y líneas de campo son perpendiculares, y $|\mathbf E|\approx\Delta V/\Delta n$. Un conductor
  hueco blinda su interior.
- **Montaje:** el mismo de la Práctica 2; 100 puntos sobre las equipotenciales de 2, 5, 10, 15 y 18 V.
- **Resultado:** sobre el eje, el campo creció de $(72\pm1)$ V/m a $(132\pm4)$ V/m hacia el anillo. El promedio, ≈ 91 V/m,
  coincidió en un 4 % con los 94 V/m de la Práctica 2. Dentro del anillo, $V=(19.69\pm0.02)$ V y $E\approx0$.
- **Lección de medición:** dos métodos independientes que coinciden son la mejor prueba de que ambos funcionan. Ver
  [U03](u03-potencial.ipynb) y el blindaje en la [U04](u04-conductores-capacitancia.ipynb).

## Circuitos de corriente continua: Prácticas 4 a 7 · Esencial

### Práctica 4. Caracterización de elementos de circuito

- **Idea física:** la ley de Ohm es una propiedad de algunos materiales, no una ley de todos los elementos.
- **Montaje:** curvas I-V de una resistencia de 690 Ω, un bombillo y un diodo.
- **Resultado:** la resistencia dio una recta con $R=(682\pm9)$ Ω y $R^2=0.99994$. El bombillo pasó de ≈ 3.6 Ω en frío a
  ≈ 32.6 Ω a 6.5 V, con $I\propto V^{0.54}$, muy cerca del $7/13\approx0.54$ que predice un filamento que pierde calor por
  radiación. El diodo siguió la ecuación de Shockley con factor de idealidad $n=1.76\pm0.05$ y bloqueó en inversa. Con el
  diodo en inversa salió la resistencia interna del voltímetro, $R_V=(10.6\pm0.2)$ MΩ.
- **Lección de medición:** el voltímetro también es parte del circuito, pero con $R_V$ tan grande casi no perturba. Ver
  [U06](u06-corriente-circuitos-dc.ipynb), ejercicio 10.

### Práctica 5. Carga y descarga de un condensador

- **Idea física:** $V_C(t)=V_0\left(1-e^{-t/\tau}\right)$ al cargar y $V_0e^{-t/\tau}$ al descargar, con $\tau=RC$.
- **Montaje:** condensador de 1 mF nominal, 10 V, una resistencia de decenas de kΩ; el multímetro grabado en video, 100
  puntos por proceso, linealizados con $\ln V$ contra $t$.
- **Resultado:** la regresión ponderada dio un $\tau$ un 7.7 % mayor que el teórico **en carga y en descarga**. La
  capacitancia real era ≈ 1.08 mF, dentro de la tolerancia. El $\chi^2$ reducido de los cuatro métodos, ≈ 7.5, obligó a
  reportar la incertidumbre externa.
- **Lección de medición:** ponderar importa. Sin pesos, los últimos puntos, cerca de la resolución del multímetro, sesgan la
  pendiente. Ver [U06](u06-corriente-circuitos-dc.ipynb) y la regresión ponderada en
  [Probabilidad U10](../probabilidad/u10-regresion.ipynb).

### Práctica 6. Resistencias equivalentes

- **Idea física:** en serie las resistencias se suman y en paralelo se suman sus inversos.
- **Montaje:** cuatro resistencias en serie, paralelo y mixto, medidas por cálculo con propagación de incertidumbres, con el
  óhmetro y con el ajuste de la curva V-I de 0 a 30 V.
- **Resultado:** el óhmetro coincidió con la teoría en las tres configuraciones. Las curvas V-I en serie y mixto dieron un
  6-8 % más, porque el voltaje se leyó en la fuente e incluía la caída en el amperímetro, $R_A=(1.21\pm0.18)$ kΩ en la escala
  de 2 mA.
- **Lección de medición:** un amperímetro real no tiene resistencia cero, y el lugar donde se lee el voltaje decide si su
  caída entra o no en la medida. Ver [U06](u06-corriente-circuitos-dc.ipynb), ejercicio 11.

### Práctica 7. Puente de Wheatstone

- **Idea física:** con corriente cero en el galvanómetro, Kirchhoff da $\frac{R_1}{R_2}=\frac{L_3}{L_4}$, y en un alambre la resistencia es
  proporcional a la longitud.
- **Montaje:** puente de hilo de 1 m, cuatro resistencias desconocidas, cinco ensayos por resistencia.
- **Resultado:** $R_A\approx(6530\pm100)$ Ω, $R_B\approx(8150\pm70)$ Ω, $R_C\approx(1740\pm30)$ Ω y $R_D\approx(142\pm3)$ Ω. Los cinco ensayos se
  dispersaron más de lo que decían sus incertidumbres ($\chi^2$ reducido entre 3 y 11): la posición del equilibrio se
  conocía con 0.3-1 cm, no con 0.05 cm.
- **Lección de medición:** la incertidumbre de una lectura no es la de la regla, sino la de lo que de verdad decides con
  ella. Y el error del puente es mínimo cuando el equilibrio cae en el centro del hilo. Ver
  [U06](u06-corriente-circuitos-dc.ipynb), ejercicio 9, y la media ponderada en
  [Probabilidad U08](../probabilidad/u08-estimacion-intervalos.ipynb).

## Magnetismo: Prácticas 8 y 9 · Esencial

### Práctica 8. Campo magnético terrestre con el celular

- **Idea física:** el campo magnético es un vector con tres componentes; su inclinación depende de la latitud magnética.
- **Montaje:** el magnetómetro del celular durante 24 h en una casa en Bogotá, unas 200 lecturas por hora.
- **Resultado:** $\mathbf B\approx(-0.16;\ 26.75;\ -13.5)\ \mu$T, con norma $(30.01\pm0.57)\ \mu$T e inclinación $(26.8\pm2.9)°$, de
  acuerdo con el modelo WMM2025 (29.88 μT y 26.4°). $B_z<0$: el campo apunta hacia adentro de la Tierra.
- **Lección de medición:** las variaciones de hasta 5 μT eran del entorno donde se midió; la variación diaria del campo
  terrestre es de 10 a 50 nT, cientos de veces menor. Saber el tamaño de lo que buscas te dice si tu instrumento lo puede ver.
  Ver [U07](u07-campo-magnetico-lorentz.ipynb).

### Práctica 9. Campo de una bobina plana

- **Idea física:** por Biot-Savart, en el centro de una bobina de $N$ espiras, $B=\frac{\mu_0NI}{2R}$.
- **Montaje:** bobinas de 5, 10 y 15 espiras de ≈ 12 cm de diámetro, corrientes de 0 a 0.5 A, el celular en el centro y el
  fondo restado.
- **Resultado:** $B\propto NI$ con pendiente $(12.6\pm0.2)\ \mu$T/(A·vuelta), igual en las tres series, y
  $\mu_0=(1.51\pm0.07)\times10^{-6}$ T·m/A, un 20 % por encima de $4\pi\times10^{-7}$. Un corrimiento del sensor de unos 2.8 cm en el
  plano de las espiras basta para explicar ese 20 %. El fondo era de 42-43 μT, más que el terrestre, por materiales cercanos.
- **Lección de medición:** restar el fondo funciona porque los campos se superponen. Ver
  [U08](u08-biot-savart-ampere.ipynb), con la gráfica del campo fuera del centro y el ejercicio 10.

## Circuitos en el tiempo: Prácticas 10 y 11 · Esencial

### Práctica 10. Circuito RC con osciloscopio

- **Idea física:** la misma $\tau=RC$ de la Práctica 5, ahora en microsegundos, y un generador que es una fuente real.
- **Montaje:** onda cuadrada del generador; tiempo medio de descarga medido con cursores, primero sin resistencia externa
  ($C=0.05$; 0.1 y 0.5 μF) y luego con resistencias externas.
- **Resultado:** sin resistencia externa apareció la resistencia interna del generador, ≈ 50.5 Ω (nominal 50 Ω). Con
  resistencias externas, $\tau=(R+R_{\text{int}})C$ se cumplió con un error promedio del 3.5 %. Se usó $t_{1/2}=\tau\ln2$.
- **Lección de medición:** la resistencia interna de la fuente queda **en serie** con el circuito. A tiempos muy cortos
  aparecen la capacitancia parásita y la respuesta del cable. Ver [U06](u06-corriente-circuitos-dc.ipynb).

### Práctica 11. Circuito RLC en serie: resonancia

- **Idea física:** el RLC es un oscilador amortiguado y forzado. En resonancia $X_L=X_C$, la impedancia es mínima ($Z=R$),
  corriente y voltaje van en fase, y $Q=\frac{\omega_0}{\Delta\omega}=\frac1R\sqrt{\frac LC}$.
- **Montaje:** barrido de frecuencia con el generador sinusoidal; voltaje en la resistencia y desfase medidos con el
  osciloscopio; potencia calculada.
- **Resultado:** resonancia en ≈ 82.5 kHz con ≈ 29 mW de potencia máxima, desfase mínimo (≈ 4.5° a 83 kHz) y $Q\approx4.75$
  medido con el ancho a media potencia, frente a 7.07 teórico.
- **Lección de medición:** una $Q$ más baja que la teórica significa más resistencia en serie de la que se contó: los ≈ 50 Ω
  del generador de la Práctica 10, la resistencia del alambre de la bobina y las tolerancias. La simulación de abajo lo
  muestra. Los valores de $L$, $C$ y $R$ de la sección de procedimiento del informe no son coherentes con 82.5 kHz, así que
  aquí solo se usan $f_0$ y $Q$ medidos. Ver [U10](u10-circuitos-rl-lc-rlc.ipynb), ejercicio 9, y la misma física desde el
  oscilador en [Oscilaciones U02](../oscilaciones/u02-forzado-resonancia.ipynb).

## Simulación: la curva de resonancia de la Práctica 11

Con la amplitud de la fuente fija, la potencia en la resistencia $R$ del circuito es $P=I^2R$, con
$I=\frac{V}{\sqrt{R_{\text{tot}}^2+\left(\omega L-\frac1{\omega C}\right)^2}}$. Escrita con $f_0$ y $Q$ queda

$$
\frac{P(f)}{P_{\text{ideal}}}=\left(\frac{R}{R_{\text{tot}}}\right)^2\frac{1}{1+Q^2\left(\frac f{f_0}-\frac{f_0}f\right)^2},\qquad Q=7.07\,\frac{R}{R_{\text{tot}}},
$$

donde $P_{\text{ideal}}$ es el pico que tendrías si $R$ fuera la única resistencia, y el ángulo $\varphi$ que la corriente se atrasa respecto a la fuente cumple
$\tan\varphi=Q\left(\frac f{f_0}-\frac{f_0}f\right)$. El deslizador agrega resistencia en serie, como múltiplo de $R$. Mira tres cosas: el pico baja
(parte de la potencia se queda en el generador y en la bobina), la curva se ensancha y la frecuencia de resonancia **no se
mueve**, porque $f_0=\frac1{2\pi\sqrt{LC}}$ no depende de $R$. Con $R_{\text{tot}}\approx1.49R$ obtienes la $Q\approx4.75$ medida.

```{code-cell}
:tags: [hide-input]
def resonancia_lab(r_tot=1.49):
    f0, Q0 = 82.5, 7.07
    f = np.linspace(55, 115, 1200)
    u = f / f0 - f0 / f
    Q = Q0 / r_tot
    p_ideal = 1 / (1 + Q0**2 * u**2)
    p = (1 / r_tot) ** 2 / (1 + Q**2 * u**2)
    fase = np.degrees(np.arctan(Q * u))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    a1.plot(f, p_ideal, color="gray", ls="--", lw=1.2, label="solo R (Q = 7.07)")
    a1.plot(f, p, color="C0", lw=2, label=f"R_tot = {r_tot:.2f} R  (Q = {Q:.2f})")
    media = p.max() / 2
    raiz = np.sqrt(1 + 4 * Q**2)
    f1, f2 = f0 * (raiz - 1) / (2 * Q), f0 * (raiz + 1) / (2 * Q)
    a1.hlines(media, f1, f2, color="C3", lw=2, label=f"ancho a media potencia: {f2 - f1:.1f} kHz")
    a1.axvline(f0, color="gray", ls=":", lw=1)
    a1.set_xlabel("frecuencia (kHz)"); a1.set_ylabel("P / P_ideal")
    a1.set_ylim(0, 1.08); a1.legend(fontsize=8, loc="upper right")
    a1.set_title("Potencia en la resistencia")
    a2.plot(f, np.degrees(np.arctan(Q0 * u)), color="gray", ls="--", lw=1.2, label="solo R")
    a2.plot(f, fase, color="C0", lw=2, label=f"R_tot = {r_tot:.2f} R")
    a2.axhline(0, color="gray", lw=0.6); a2.axvline(f0, color="gray", ls=":", lw=1)
    a2.set_xlabel("frecuencia (kHz)"); a2.set_ylabel("atraso de la corriente (grados)")
    a2.set_ylim(-90, 90); a2.legend(fontsize=8, loc="upper left")
    a2.set_title("Desfase: cero en resonancia, negativo = adelanto")
    plt.tight_layout(); plt.show()

resonancia_lab()
```

```{code-cell}
:tags: [interactivo]
interact(resonancia_lab, r_tot=FloatSlider(value=1.49, min=1.0, max=3.0, step=0.01, description="R_tot / R"));
```

Prueba a llevar el deslizador a 1: es el circuito del informe, sin resistencias escondidas. Con 1.49 tienes
lo que se midió. El ancho de banda pasa de ≈ 11.7 kHz a ≈ 17.4 kHz.

## Hilos entre prácticas · Para profundizar

Las doce prácticas parecen sueltas, pero tienen hilos que las cruzan. Son lo que vale la pena recordar del laboratorio.

- **El mismo campo, medido dos veces.** Las Prácticas 2 y 3 midieron el campo del mismo montaje con métodos independientes,
  líneas de campo y separación de equipotenciales, y coincidieron en un 4 %. Es $\mathbf E=-\nabla V$ visto con datos.
- **Los instrumentos también son circuito.** El voltímetro tiene $R_V\approx10.6$ MΩ (Práctica 4), el amperímetro ≈ 1.2 kΩ en la
  escala de 2 mA (Práctica 6) y el generador ≈ 50 Ω (Práctica 10). Cada uno explica una desviación: casi nada en la 4, un
  6-8 % en la 6 y parte de la $Q$ baja en la 11. Antes de culpar a la teoría, pregunta qué resistencia tiene tu instrumento.
- **De primer a segundo orden.** El RC de las Prácticas 5 y 10 decae con una sola constante $\tau$. El RLC de la 11 ya oscila y
  resuena. Es el puente hacia Oscilaciones y Ondas: la misma ecuación del resorte con amortiguamiento.
- **Errores sistemáticos que se delatan solos.** $\tau$ un 7.7 % alto en carga y descarga por igual (Práctica 5), $\mu_0$ un 20 %
  alto igual en las tres series (Práctica 9), $\varepsilon_0$ con ≈ 18 % de error (Práctica 12). Cuando la desviación es la misma en
  todas las series, no es ruido: busca algo fijo del montaje.
- **Estadística de verdad.** Regresión ponderada (Prácticas 5 y 9), $\chi^2$ reducido e incertidumbre externa (Prácticas 5 y 7) y
  propagación de errores en todas. Es el material de [Probabilidad U08](../probabilidad/u08-estimacion-intervalos.ipynb) y
  [U10](../probabilidad/u10-regresion.ipynb).
- **El fondo que se resta.** El campo terrestre de la Práctica 8, ≈ 30 μT, es parte del fondo que se restó en la Práctica 9.
  Restarlo es superposición.

## Quiz

```{quiz} Las prácticas de laboratorio
? En la Práctica 5, el $\tau$ medido salió un 7.7 % alto tanto en la carga como en la descarga. ¿Qué indica eso?
- [ ] Que el multímetro tenía mucho ruido :: El ruido sube unas medidas y baja otras; no da la misma desviación en los dos procesos.
- [x] Que hay una causa sistemática, como una capacitancia real mayor que la nominal :: Eso es: ≈ 1.08 mF, dentro de la tolerancia del condensador.
- [ ] Que la ley exponencial no se cumple :: Las linealizaciones dieron rectas; la ley sí se cumple.

? En la Práctica 11, ¿qué le pasa a la frecuencia de resonancia si se agrega resistencia en serie?
- [ ] Baja :: $f_0=\frac1{2\pi\sqrt{LC}}$ no tiene $R$.
- [x] No cambia; solo baja el pico y se ensancha la curva :: Correcto; lo que cambia es $Q$.
- [ ] Sube :: $f_0$ depende solo de $L$ y $C$.

? Si $Q$ teórico es 7.07 y el medido 4.75, con $L$ y $C$ fijos, ¿qué múltiplo de $R$ es la resistencia total en serie?
= 1.49 ~ 2% | 1.49
> $Q\propto1/R_{\text{tot}}$, así que $R_{\text{tot}}/R=7.07/4.75\approx1.49$.

? ¿Cuál de estos instrumentos casi no afectó su medida?
- [x] El voltímetro de la Práctica 4 :: Con $R_V\approx10.6$ MΩ el efecto fue de una fracción de por mil.
- [ ] El amperímetro de la Práctica 6 :: Sus 1.2 kΩ explican el 6-8 % de más en serie.
- [ ] El generador de la Práctica 11 :: Sus ≈ 50 Ω en serie bajan la $Q$.
```

## Tarjetas de repaso

<details>
<summary>¿Por qué dos métodos que coinciden valen más que uno?</summary>

Porque sus errores sistemáticos son distintos. Si las líneas de campo (Práctica 2) y las equipotenciales (Práctica 3) dan el
mismo campo en un 4 %, ninguno de los dos tiene un error grande escondido.

</details>

<details>
<summary>¿Cómo se reconoce un error sistemático?</summary>

Se repite con el mismo signo y tamaño en todas las series o procesos: $\tau$ +7.7 % en carga y descarga, $\mu_0$ +20 % en las
tres bobinas. El ruido, en cambio, sube unas medidas y baja otras.

</details>

<details>
<summary>¿Dónde queda la resistencia interna del generador?</summary>

En serie con el circuito: $\tau=(R+R_{\text{int}})C$ en el RC y $R_{\text{tot}}=R+R_{\text{int}}+\dots$ en el RLC, donde baja la $Q$.

</details>

<details>
<summary>¿Qué une el RC y el RLC?</summary>

El RC es de primer orden: decae con una constante $\tau$. El RLC es de segundo orden: oscila, se amortigua y resuena. Es el
oscilador del curso de Oscilaciones con otras letras.

</details>
