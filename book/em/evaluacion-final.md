# Evaluación final · Electricidad y Magnetismo

Simulacro en dos partes, como los parciales del semestre. Hazlo **con reloj** (calculadora sí, para los números), con el
[formulario](formulario.md) a la mano y sin mirar las soluciones hasta terminar cada parte. Las soluciones están plegadas
debajo de cada problema.

- **Parte A** (U01-U06: electrostática, dieléctricos y circuitos DC): 110 minutos, 50 puntos.
- **Parte B** (U07-U12: magnetismo, inducción, circuitos RLC y Maxwell): 110 minutos, 50 puntos.

**Cómo leer el resultado.** Con 35 o más en una parte, esa parte está lista. Entre 25 y 35, repasa las unidades de los
problemas que fallaste (cada solución dice cuál). Con menos de 25, vuelve a esas unidades y repite sus ejercicios ★★. La
Parte A es la del primer parcial; si vas corto de tiempo, prioriza A2, A3 y A5.

---

## Parte A · Electrostática y circuitos (50 puntos)

**A1 (8 pts).** Una carga $q_1=+2\ \mu$C está en el origen y otra $q_2=-3\ \mu$C en $(0.3\ \mathrm m,\ 0)$. (a) Halla el campo eléctrico
(componentes, magnitud y dirección) en $P=(0,\ 0.4\ \mathrm m)$. (b) ¿Qué fuerza siente una carga de $+1\ \mu$C puesta en $P$?

<details>
<summary>Solución</summary>

(a) $q_1$: distancia $0.4$ m, $E_1=\frac{kq_1}{0.16}=1.124\times10^5$ N/C hacia $+y$. $q_2$: distancia $0.5$ m, $E_2=\frac{k|q_2|}{0.25}=1.079\times10^5$ N/C
**hacia** $q_2$ (es negativa), en la dirección $(0.3,-0.4)/0.5=(0.6,-0.8)$: $\mathbf E_2=(6.47,-8.63)\times10^4$ N/C. Total:
$\mathbf E=(6.47\times10^4,\ 2.61\times10^4)$ N/C, de magnitud $6.98\times10^4$ N/C, a $21.9°$ sobre el eje $+x$.
(b) $\mathbf F=q\mathbf E$: $0.070$ N en la misma dirección.

*Unidad:* [U01](u01-coulomb-campo.ipynb).

</details>

**A2 (8 pts).** Una varilla delgada de largo $L$ con densidad uniforme $\lambda$ está sobre el eje $x$, entre $x=0$ y $x=L$. (a) Halla el campo
eléctrico en el punto $x=-d$ (sobre la prolongación de la varilla). (b) Halla el potencial en ese mismo punto y comprueba
que $E_x=-\frac{dV}{dx}$. (c) Comprueba que para $d\gg L$ los dos se parecen a los de una carga puntual.

<details>
<summary>Solución</summary>

(a) Todos los aportes apuntan hacia $-x$: $E=\int_0^L\frac{k\lambda\,dx}{(x+d)^2}=k\lambda\left(\frac1d-\frac1{d+L}\right)=\frac{k\lambda L}{d(d+L)}$, hacia $-x$.
(b) $V=\int_0^L\frac{k\lambda\,dx}{x+d}=k\lambda\ln\frac{d+L}{d}$. Para derivar respecto a la posición $x_P=-d$ del punto, se escribe
$V(x_P)=k\lambda\left[\ln(L-x_P)-\ln(-x_P)\right]$, así que $\frac{dV}{dx_P}=k\lambda\left(-\frac{1}{L-x_P}-\frac{1}{x_P}\right)$, que en $x_P=-d$ vale
$k\lambda\left(\frac1d-\frac{1}{d+L}\right)$. Entonces $E_x=-\frac{dV}{dx_P}=-\frac{k\lambda L}{d(d+L)}$ ✓ (hacia $-x$, como en (a)).
(c) $d\gg L$: $E\approx\frac{kQ}{d^2}$ y $V\approx\frac{kQ}{d}$, con $Q=\lambda L$ ✓.

*Unidades:* [U01](u01-coulomb-campo.ipynb), [U03](u03-potencial.ipynb).

</details>

**A3 (9 pts).** Una esfera aislante de radio $R$ tiene densidad de carga $\rho(r)=\rho_0\frac rR$. (a) Halla su carga total. (b) Con la ley de
Gauss, halla $E(r)$ adentro y afuera. (c) Halla el potencial en el centro (con $V=0$ en el infinito).

<details>
<summary>Solución</summary>

(a) $Q=\int_0^R\rho_0\frac rR4\pi r^2dr=\pi\rho_0R^3$.
(b) Adentro: $Q_{\text{enc}}=\frac{\pi\rho_0r^4}{R}$, así que $E=\frac{Q_{\text{enc}}}{4\pi\varepsilon_0r^2}=\frac{\rho_0r^2}{4\varepsilon_0R}$. Afuera: $E=\frac{kQ}{r^2}=\frac{\rho_0R^3}{4\varepsilon_0r^2}$ (continuo en $R$ ✓).
(c) $V(0)=\int_0^\infty E\,dr=\frac{\rho_0R^2}{4\varepsilon_0}+\int_0^R\frac{\rho_0r^2}{4\varepsilon_0R}dr=\frac{\rho_0R^2}{4\varepsilon_0}+\frac{\rho_0R^2}{12\varepsilon_0}=\frac{\rho_0R^2}{3\varepsilon_0}$.

*Unidades:* [U02](u02-gauss.ipynb), [U03](u03-potencial.ipynb).

</details>

**A4 (8 pts).** Un condensador $C_1=6\ \mu$F está en serie con el paralelo de $C_2=4\ \mu$F y $C_3=2\ \mu$F, y el conjunto se conecta a $30$ V.
(a) Halla la capacitancia equivalente, la carga y el voltaje de cada condensador y la energía total. (b) Sin desconectar la
batería, se llena $C_1$ con un dieléctrico de $\kappa=2$. ¿Cómo quedan la carga total y el voltaje de $C_1$?

<details>
<summary>Solución</summary>

(a) $C_{23}=6\ \mu$F; con $C_1$ en serie, $C_{\text{eq}}=3\ \mu$F. $Q=90\ \mu$C (la de $C_1$), $V_1=15$ V, $V_{23}=15$ V, $Q_2=60\ \mu$C, $Q_3=30\ \mu$C.
$U=\frac12C_{\text{eq}}V^2=1.35$ mJ.
(b) $C_1=12\ \mu$F, $C_{\text{eq}}=\frac{12\cdot6}{18}=4\ \mu$F, $Q=120\ \mu$C, $V_1=10$ V y $V_{23}=20$ V. El dieléctrico le "quita" voltaje a $C_1$.

*Unidades:* [U04](u04-conductores-capacitancia.ipynb), [U05](u05-dielectricos.ipynb).

</details>

**A5 (9 pts).** Tres ramas en paralelo unen los nodos $a$ y $b$: (1) una batería de $12$ V (borne $+$ hacia $a$) en serie con $4$ Ω; (2) una
resistencia de $6$ Ω; (3) una batería de $6$ V (borne $+$ hacia $a$) en serie con $2$ Ω. (a) Halla $V_a-V_b$ y la corriente de cada rama.
(b) ¿Alguna batería se está cargando? ¿Qué potencia recibe?

<details>
<summary>Solución</summary>

(a) Con $V=V_a-V_b$: la rama 1 lleva hacia $a$ $\frac{12-V}{4}$; la 3, $\frac{6-V}{2}$; la 2 saca de $a$ $\frac V6$. Nodo $a$:
$\frac{12-V}{4}+\frac{6-V}{2}=\frac V6\Rightarrow72=11V$, $V=6.55$ V. Corrientes: $I_1=1.36$ A (hacia $a$), $I_2=1.09$ A (de $a$ a $b$),
$I_3=-0.27$ A, es decir, $0.27$ A **saliendo** de $a$ por la rama 3.
(b) Por la batería de 6 V la corriente entra por el borne $+$: se está cargando. Recibe $\mathcal E|I_3|=6\cdot0.273=1.64$ W (y su
resistencia disipa $0.15$ W).

*Unidad:* [U06](u06-corriente-circuitos-dc.ipynb).

</details>

**A6 (8 pts).** Un condensador de $50\ \mu$F cargado a $100$ V se descarga por una resistencia de $20$ kΩ. (a) ¿Cuánto vale $\tau$? (b) ¿Cuánto tarda
el voltaje en bajar a $10$ V? (c) ¿Cuánta energía se disipa en la resistencia durante el primer segundo?

<details>
<summary>Solución</summary>

(a) $\tau=RC=1$ s. (b) $10=100e^{-t}\Rightarrow t=\ln10=2.30$ s. (c) $U(t)=U_0e^{-2t/\tau}$ con $U_0=\frac12CV^2=0.25$ J; en el primer segundo
se disipa $U_0(1-e^{-2})=0.216$ J. (Ojo: la energía decae con $2t/\tau$, el doble de rápido que la carga.)

*Unidad:* [U06](u06-corriente-circuitos-dc.ipynb).

</details>

---

## Parte B · Magnetismo, inducción y Maxwell (50 puntos)

**B1 (7 pts).** En un espectrómetro de masas, iones de carbono-12 y carbono-14 con carga $+e$ se aceleran desde el reposo con $1000$ V y
entran perpendicularmente en un campo de $0.1$ T. Describen media circunferencia y chocan contra una placa. ¿A qué distancia
quedan los dos puntos de impacto? ($1$ u $=1.66\times10^{-27}$ kg.)

<details>
<summary>Solución</summary>

$r=\frac1B\sqrt{\frac{2mV}{q}}$. Para el C-12: $r_{12}=0.158$ m. Para el C-14: $r_{14}=r_{12}\sqrt{14/12}=0.170$ m. Los impactos están a $2r$ de la entrada:
separación $2(r_{14}-r_{12})=2.5$ cm.

*Unidad:* [U07](u07-campo-magnetico-lorentz.ipynb).

</details>

**B2 (6 pts).** Una bobina rectangular de $10\ \mathrm{cm}\times20\ \mathrm{cm}$ con $30$ vueltas lleva $0.5$ A en un campo de $0.8$ T que forma $60°$ con la
normal de la bobina. Halla el momento magnético, el torque y la energía potencial.

<details>
<summary>Solución</summary>

$\mu=NIA=0.3$ A·m²; $\tau=\mu B\sin60°=0.21$ N·m; $U=-\mu B\cos60°=-0.12$ J. El torque tiende a alinear $\boldsymbol\mu$ con $\mathbf B$.

*Unidad:* [U07](u07-campo-magnetico-lorentz.ipynb).

</details>

**B3 (8 pts).** Un tubo conductor largo, de radio interior $a$ y exterior $b$, lleva una corriente $I$ repartida uniformemente en su sección.
Con la ley de Ampère, halla $B(s)$ para $s<a$, $a<s<b$ y $s>b$.

<details>
<summary>Solución</summary>

Amperianas circulares coaxiales. $s<a$: $I_{\text{enc}}=0$, $B=0$. $a<s<b$: $I_{\text{enc}}=I\frac{s^2-a^2}{b^2-a^2}$, $B=\frac{\mu_0I}{2\pi s}\frac{s^2-a^2}{b^2-a^2}$.
$s>b$: $B=\frac{\mu_0I}{2\pi s}$. (Continuo en $a$ y en $b$.)

*Unidad:* [U08](u08-biot-savart-ampere.ipynb).

</details>

**B4 (7 pts).** Un alambre muy largo se dobla en forma de horquilla: dos tramos rectos semi-infinitos paralelos, separados $2R$, unidos por
una semicircunferencia de radio $R$. Lleva una corriente $I$. Halla $B$ en el centro de la semicircunferencia.

<details>
<summary>Solución</summary>

Semicircunferencia: la mitad del campo de una espira, $\frac{\mu_0I}{4R}$. Cada tramo semi-infinito, visto desde el centro con ángulos de $0°$ a $90°$:
$\frac{\mu_0I}{4\pi R}$. Los tres apuntan en el mismo sentido (perpendicular al plano): $B=\frac{\mu_0I}{4R}\left(1+\frac2\pi\right)$.

*Unidad:* [U08](u08-biot-savart-ampere.ipynb).

</details>

**B5 (8 pts).** Una barra de masa $0.1$ kg y largo $0.4$ m desliza sin fricción sobre dos rieles horizontales unidos por una resistencia de $2$ Ω,
en un campo vertical de $0.5$ T. Se tira de la barra con una fuerza constante de $0.2$ N. (a) Halla la velocidad terminal. (b) ¿Qué
corriente circula entonces y qué potencia se disipa? (c) ¿Con qué constante de tiempo se acerca a la velocidad terminal?

<details>
<summary>Solución</summary>

(a) La fuerza magnética es $\frac{B^2\ell^2v}{R}$; en el régimen terminal iguala a $F$: $v=\frac{FR}{B^2\ell^2}=\frac{0.4}{0.04}=10$ m/s.
(b) $I=\frac{B\ell v}{R}=1$ A; $P=I^2R=2$ W $=Fv$ ✓.
(c) $m\dot v=F-\frac{B^2\ell^2}{R}v$: $\tau=\frac{mR}{B^2\ell^2}=5$ s, con $v=v_t(1-e^{-t/\tau})$.

*Unidad:* [U09](u09-induccion.ipynb).

</details>

**B6 (8 pts).** Un RLC en serie tiene $R=50$ Ω, $L=0.2$ H y $C=20\ \mu$F. (a) Libre, ¿es sub- o sobreamortiguado? (b) Con una fuente de amplitud
$10$ V, halla la frecuencia de resonancia, la corriente en resonancia y el factor $Q$. (c) Halla la amplitud de la corriente y el
desfase a $\omega=1000$ rad/s. ¿La corriente va adelantada o atrasada?

<details>
<summary>Solución</summary>

(a) $R_c=2\sqrt{L/C}=200$ Ω $>50$ Ω: subamortiguado.
(b) $\omega_0=\frac1{\sqrt{LC}}=500$ rad/s ($79.6$ Hz); $I=\frac{10}{50}=0.2$ A; $Q=\frac{\omega_0L}{R}=2$.
(c) $X=\omega L-\frac1{\omega C}=200-50=150$ Ω, $|Z|=158$ Ω, $|I|=63$ mA; $\tan\phi=3$, $\phi=71.6°$. Domina la bobina: la corriente va
**atrasada** respecto a la fuente.

*Unidad:* [U10](u10-circuitos-rl-lc-rlc.ipynb).

</details>

**B7 (6 pts).** (a) Escribe la ley de Ampère-Maxwell en forma integral y explica, con un condensador que se carga, por qué hace falta el
término de Maxwell. (b) Un láser de $1$ mW tiene un haz de $1$ mm² de sección. Halla la amplitud de su campo eléctrico y de su campo
magnético.

<details>
<summary>Solución</summary>

(a) $\oint\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}+\mu_0\varepsilon_0\frac{d\Phi_E}{dt}$. Sin el segundo término, una superficie que corta el cable y otra que pasa entre
las placas (con el mismo borde) darían circulaciones distintas: $\mu_0I$ y $0$. Entre las placas $\varepsilon_0\frac{d\Phi_E}{dt}=I$, y las dos coinciden.
(b) $S=10^3$ W/m²; $E_0=\sqrt{\frac{2S}{c\varepsilon_0}}=868$ V/m; $B_0=\frac{E_0}{c}=2.9\ \mu$T.

*Unidad:* [U12](u12-maxwell.ipynb).

</details>
