# Evaluación final · Oscilaciones y Ondas

Simulacro en dos partes, como los parciales del curso real: problemas largos de varios pasos, en los que hay que hallar
parámetros y justificar. Hazlo **con reloj** (calculadora sí), con el [formulario](formulario.md) a la mano y sin mirar las
soluciones hasta terminar cada parte. Las soluciones están plegadas debajo de cada problema. Cada parte trae un cronómetro opcional; puedes cambiar su duración para saber si vas justo, sobrado o corto.

- **Parte A** (U01-U05: un oscilador, osciladores acoplados y N osciladores): 100 minutos, 50 puntos. Es el material del
  primer parcial.
- **Parte B** (U06-U10: ecuación de onda, Fourier, sonido y ondas electromagnéticas): 100 minutos, 50 puntos.

**Cómo leer el resultado.** Con 35 o más en una parte, esa parte está lista. Entre 25 y 35, repasa las unidades de los
problemas que fallaste (cada solución dice cuál). Con menos de 25, vuelve a esas unidades y repite sus ejercicios ★★. Si
vas corto de tiempo antes del primer parcial, prioriza A2, A4 y A5.

---

## Parte A · Osciladores (50 puntos)

<div class="cronometro" data-minutos="100" data-titulo="Parte A" data-id="oscilaciones-A"></div>


**A1 (8 pts).** Una partícula de masa $m=0.05$ kg se mueve en una dimensión con energía potencial
$U(x)=U_0\left[\left(\frac xa\right)^4-2\left(\frac xa\right)^2\right]$, con $U_0=0.02$ J y $a=0.1$ m. (a) Halla los puntos de equilibrio y di cuáles son estables.
(b) Halla la frecuencia angular de las pequeñas oscilaciones alrededor de un equilibrio estable. (c) Si la partícula está quieta
en el fondo de un pozo, ¿cuánta energía hay que darle para que pueda pasar al otro?

<details>
<summary>Solución</summary>

(a) $U'(x)=\frac{4U_0}{a^2}x\left(\frac{x^2}{a^2}-1\right)=0$: $x=0$ y $x=\pm a$. $U''(x)=\frac{4U_0}{a^2}\left(\frac{3x^2}{a^2}-1\right)$ vale $-\frac{4U_0}{a^2}<0$ en $0$ (inestable) y $\frac{8U_0}{a^2}>0$
en $\pm a$ (estables).
(b) $\omega=\sqrt{\frac{U''(a)}m}=\sqrt{\frac{8U_0}{ma^2}}=\sqrt{\frac{0.16}{0.05\cdot0.01}}\approx17.9$ rad/s.
(c) En el fondo $U(\pm a)=-U_0$ y en la cima $U(0)=0$: hace falta $U_0=0.02$ J.

*Unidad:* [U01](u01-osciladores-libres.ipynb).

</details>

**A2 (9 pts).** Una masa de $0.2$ kg cuelga de un resorte de $80$ N/m y oscila en el aire. Su amplitud baja de $5$ cm a $3$ cm en $10$ oscilaciones.
(a) Halla $\gamma$ y el factor $Q$. (b) ¿Qué fracción de la energía pierde en cada oscilación? Compárala con $2\pi/Q$. (c) ¿Cuánto tarda en
perder el $99\,\%$ de la energía inicial?

<details>
<summary>Solución</summary>

(a) $\omega_0=\sqrt{80/0.2}=20$ rad/s, $T\approx0.314$ s. La amplitud va como $e^{-\gamma t/2}$: $\frac\gamma2\cdot10T=\ln\frac53=0.511$, así que $\gamma\approx0.325$ s⁻¹ y $Q=\frac{\omega_0}\gamma\approx61.5$.
(b) $1-e^{-\gamma T}\approx9.7\,\%$, y $\frac{2\pi}Q\approx10.2\,\%$: coinciden porque el amortiguamiento es débil.
(c) $e^{-\gamma t}=0.01$: $t=\frac{\ln100}\gamma\approx14.2$ s, unas $45$ oscilaciones.

*Unidad:* [U01](u01-osciladores-libres.ipynb).

</details>

**A3 (9 pts).** Usa los datos de la práctica 11 del laboratorio: un RLC en serie con resonancia en $f_0=82.5$ kHz, $Q=4.75$ y potencia máxima de $29$ mW. (a) Halla el ancho de
banda a media potencia en Hz. (b) Halla las dos frecuencias de media potencia (sin usar la aproximación simétrica). (c) ¿Qué potencia
absorbe el circuito a $70$ kHz con la misma fuente? (d) La teoría daba $Q=7.07$. Si $Q$ es inversamente proporcional a la resistencia total, ¿qué
factor de resistencia extra explica la diferencia, y de dónde puede salir?

<details>
<summary>Pista</summary>

La potencia relativa es $\frac{P}{P_{\max}}=\frac{\gamma^2\omega^2}{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}$, con $\gamma=\omega_0/Q$. Para (b), resuelve $\omega_0^2-\omega^2=\pm\gamma\omega$.

</details>

<details>
<summary>Solución</summary>

(a) $\Delta f=\frac{f_0}Q\approx17.4$ kHz.
(b) $\omega^2\pm\gamma\omega-\omega_0^2=0$ da $f_\pm=f_0\left(\sqrt{1+\frac1{4Q^2}}\pm\frac1{2Q}\right)$: $91.6$ kHz y $74.3$ kHz. Su diferencia es exactamente $f_0/Q$, pero no están centradas en $f_0$.
(c) Con $\omega/\omega_0=70/82.5$: $\frac P{P_{\max}}\approx0.29$, unos $8.4$ mW.
(d) $\frac{7.07}{4.75}\approx1.49$: la resistencia total es casi un $50\,\%$ mayor que la del resistor. Parte sale de los $\approx50\ \Omega$ del generador (práctica 10), y
parte de la resistencia del alambre de la bobina.

*Unidad:* [U02](u02-forzado-resonancia.ipynb).

</details>

**A4 (12 pts).** Dos péndulos iguales ($m=0.5$ kg, $L=1$ m, $g=9.8$ m/s²) están unidos por un resorte débil de constante $\kappa=1$ N/m. En $t=0$ el péndulo 1 se
suelta desde $x_1=5$ cm y el 2 está quieto en su equilibrio. (a) Escribe las ecuaciones de movimiento en forma matricial y halla las
dos frecuencias normales con $\det(K-\omega^2M)=0$. (b) Escribe $x_1(t)$ y $x_2(t)$. (c) ¿Cuánto tarda toda la energía en pasar al péndulo 2? (d) ¿Cuántas
oscilaciones hace el péndulo 1 en ese tiempo?

<details>
<summary>Solución</summary>

(a) Con pequeños ángulos, $m\ddot x_1=-\frac{mg}Lx_1-\kappa(x_1-x_2)$ y lo simétrico para $x_2$: $K=\begin{pmatrix}\frac{mg}L+\kappa&-\kappa\\-\kappa&\frac{mg}L+\kappa\end{pmatrix}$, $M=m\,I$. El
determinante da $\frac{mg}L+\kappa-m\omega^2=\pm\kappa$: $\omega_1=\sqrt{g/L}=3.130$ rad/s, modo $(1,1)$, y $\omega_2=\sqrt{g/L+2\kappa/m}=3.715$ rad/s, modo $(1,-1)$.
(b) $x_1=2.5(\cos\omega_1t+\cos\omega_2t)=5\cos\frac{\Delta\omega t}2\cos\bar\omega t$ y $x_2=2.5(\cos\omega_1t-\cos\omega_2t)=5\sin\frac{\Delta\omega t}2\sin\bar\omega t$ cm, con
$\Delta\omega=0.584$ rad/s y $\bar\omega=3.42$ rad/s.
(c) Cuando $\cos\frac{\Delta\omega t}2=0$: $t=\frac\pi{\Delta\omega}\approx5.4$ s.
(d) $\frac{\bar\omega t}{2\pi}\approx\frac{3.42\cdot5.38}{2\pi}\approx2.9$: casi tres oscilaciones.

*Unidad:* [U03](u03-acoplados-modos.ipynb).

</details>

**A5 (12 pts).** Tres masas de $0.1$ kg unidas por cuatro resortes de $40$ N/m entre dos paredes fijas. (a) Halla las tres frecuencias normales y los tres modos
(con la fórmula de la cadena o con la matriz). (b) Se corre la masa del medio $1$ cm y se suelta con las otras dos en su equilibrio. ¿Qué modos se excitan
y con qué amplitudes? (c) ¿Vuelve el sistema exactamente a su configuración inicial alguna vez? Justifica.

<details>
<summary>Solución</summary>

(a) $\omega_0=20$ rad/s y $\omega_n=40\sin\frac{n\pi}8$: $15.3$, $28.3$ y $37.0$ rad/s. Modos $\sin\frac{jn\pi}4$: $(0.71,\ 1,\ 0.71)$, $(1,\ 0,\ -1)$ y $(0.71,\ -1,\ 0.71)$.
(b) $C_n=\frac24\sum_jx_j(0)\sin\frac{jn\pi}4=\frac12\sin\frac{n\pi}2$: $C_1=0.5$ cm, $C_2=0$ (la masa del medio es nodo del modo 2) y $C_3=-0.5$ cm. Comprobación en $t=0$:
$x_1=0.5\cdot0.71-0.5\cdot0.71=0$ y $x_2=0.5+0.5=1$ cm ✓.
(c) No: $\frac{\omega_3}{\omega_1}=\frac{\sin(3\pi/8)}{\sin(\pi/8)}=1+\sqrt2$, que es irracional. Los dos modos nunca vuelven a quedar en fase a la vez.

*Unidad:* [U05](u05-n-osciladores.ipynb).

</details>

---

## Parte B · Ondas (50 puntos)

<div class="cronometro" data-minutos="100" data-titulo="Parte B" data-id="oscilaciones-B"></div>


**B1 (8 pts).** La cuerda la de una guitarra mide $0.65$ m entre la cejuela y el puente, tiene $\mu=3.4$ g/m y suena a $110$ Hz. (a) ¿Qué tensión tiene? (b) Se pulsa a
un cuarto de su largo. ¿Qué armónicos faltan? (c) ¿Qué amplitud tiene el segundo armónico comparada con la fundamental?

<details>
<summary>Solución</summary>

(a) $T=\mu(2Lf)^2=0.0034\cdot143^2\approx69.5$ N.
(b) $A_n\propto\frac{\sin(n\pi/4)}{n^2}$ es cero para $n=4,8,12,\dots$
(c) $\frac{A_2}{A_1}=\frac{\sin(\pi/2)/4}{\sin(\pi/4)}\approx0.35$.

*Unidades:* [U07](u07-limite-continuo.ipynb), [U08A](u08a-series-fourier.ipynb).

</details>

**B2 (8 pts).** Un rectificador de onda completa convierte $\sin t$ en $f(t)=|\sin t|$. (a) ¿Qué período tiene $f$ y es par o impar? (b) Halla su serie de Fourier. (c) ¿Qué
fracción del valor medio de $f^2$ está en el término constante? ¿Por qué después del rectificador se pone un condensador?

<details>
<summary>Pista</summary>

El período es $\pi$, así que los armónicos son $\cos2nt$. Para la integral usa $\sin t\cos2nt=\frac12[\sin(1+2n)t+\sin(1-2n)t]$.

</details>

<details>
<summary>Solución</summary>

(a) Período $\pi$; es par, solo hay cosenos.
(b) $a_n=\frac2\pi\int_0^\pi\sin t\cos2nt\,dt=-\frac{4}{\pi(4n^2-1)}$, así que $|\sin t|=\frac2\pi-\frac4\pi\sum_{n\ge1}\frac{\cos2nt}{4n^2-1}=\frac2\pi-\frac4{3\pi}\cos2t-\frac4{15\pi}\cos4t-\dots$
(c) $\overline{f^2}=\frac12$ y el término constante aporta $\left(\frac2\pi\right)^2\approx0.405$: un $81\,\%$. El $19\,\%$ restante es el rizado, sobre todo a $2\omega$; el condensador lo filtra (un
pasa-bajos, como el RC de la práctica 10) y deja casi solo la parte continua.

*Unidad:* [U08A](u08a-series-fourier.ipynb).

</details>

**B3 (8 pts).** Grabas $0.2$ s de sonido con una frecuencia de muestreo de $8000$ Hz. (a) ¿Qué resolución en frecuencia tiene la FFT y cuál es la frecuencia
máxima que puede representar? (b) ¿Puede distinguir dos tonos de $440$ y $443$ Hz? ¿Cuánto habría que grabar? (c) Un tono de $5000$ Hz entra a la grabación sin
filtrar. ¿Dónde aparece en el espectro? (d) Un pulso de $2$ ms de un tono de $1$ kHz, ¿qué ancho de banda tiene, más o menos?

<details>
<summary>Solución</summary>

(a) $\frac1{0.2}=5$ Hz y $\frac{8000}2=4000$ Hz.
(b) No: $3$ Hz es menos que la resolución. Hace falta grabar al menos $\frac13$ s; con $1$ s queda holgado.
(c) Por encima de Nyquist aparece en $|5000-8000|=3000$ Hz (aliasing).
(d) $\Delta f\sim\frac1{\Delta t}=500$ Hz alrededor de $1$ kHz: un "clic", no una nota.

*Unidad:* [U08B](u08b-paquetes-incertidumbre.ipynb).

</details>

**B4 (9 pts).** (a) Un tubo de órgano tapado de $0.5$ m, a $20\ °$C, ¿qué frecuencias tienen sus dos primeros modos? (b) Un parlante da $80$ dB a $1$ m. Suponiendo que
emite igual en todas direcciones, ¿cuánto da a $10$ m? (c) A $80$ dB, ¿qué amplitud de presión tiene la onda? ¿Qué fracción de la presión atmosférica de Bogotá
($\approx75$ kPa) es?

<details>
<summary>Solución</summary>

(a) Cerrado-abierto, solo impares: $\frac{343}{4\cdot0.5}=171.5$ Hz y $3\cdot171.5=514.5$ Hz.
(b) $10$ veces más lejos: $100$ veces menos intensidad, $20$ dB menos, $60$ dB.
(c) $I=10^{-4}$ W/m², $p_0=\sqrt{2\rho vI}=\sqrt{2\cdot413\cdot10^{-4}}\approx0.29$ Pa, unas cuatro millonésimas de la presión atmosférica.

*Unidad:* [U09](u09-sonido.ipynb).

</details>

**B5 (7 pts).** Dos cuerdas con la misma tensión están unidas; la segunda tiene $9$ veces la densidad de la primera. Una onda llega desde la primera. (a) Halla $r$,
$t$ y qué fracción de la energía se refleja y cuál se transmite. (b) ¿Cómo sale la reflejada: derecha o invertida? (c) Si la onda llegara desde la cuerda pesada,
¿cambiarían las fracciones de energía?

<details>
<summary>Solución</summary>

(a) $Z\propto\sqrt\mu$: $Z_2=3Z_1$. $r=\frac{1-3}{1+3}=-\frac12$, $t=\frac24=\frac12$, $R=\frac14$ y $\mathcal T=3\cdot\frac14=\frac34$.
(b) Invertida ($r<0$), porque va hacia más impedancia.
(c) No: $r=+\frac12$ y $t=\frac32$, pero $R=\frac14$ y $\mathcal T=\frac13\cdot\frac94=\frac34$ otra vez.

*Unidad:* [U09](u09-sonido.ipynb).

</details>

**B6 (10 pts).** (a) Luz no polarizada de intensidad $I_0$ pasa por un polarizador y luego por otro con el eje a $30°$ del primero. ¿Qué intensidad sale? (b) Un láser
verde de $532$ nm incide en una red de $500$ líneas por milímetro. ¿A qué ángulos salen los órdenes y cuántos hay a cada lado? (c) Con una sola pareja de
rendijas a la misma separación, ¿dónde estarían los máximos? ¿Qué cambia en el patrón al pasar de $2$ a $5$ rendijas (mismo $d$)?

<details>
<summary>Solución</summary>

(a) $\frac{I_0}2\cos^230°=\frac38I_0$.
(b) $d=2\ \mu$m: $\sin\theta_m=0.266\,m$, así que $\theta_1\approx15.4°$, $\theta_2\approx32.1°$ y $\theta_3\approx52.9°$; con $m=4$ saldría $1.06>1$. Hay tres órdenes a cada lado (más el central).
(c) En los mismos ángulos: los máximos principales dependen solo de $d$. Con $5$ rendijas son $25$ veces la intensidad de una sola (no $4$), más angostos (ancho $\propto\frac1N$), con
$4$ ceros y $3$ máximos secundarios pequeños entre cada par.

*Unidad:* [U10](u10-ondas-em.ipynb).

</details>
