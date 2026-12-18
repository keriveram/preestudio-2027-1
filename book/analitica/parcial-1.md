# Parcial 1 · Capítulo 1: formulación lagrangiana (U01-U06)

Simulacro de parcial de la UNAL. Hazlo **con reloj** (110 minutos, calculadora sí, Python no), con el [formulario](formulario.md) a la mano y sin mirar las
soluciones hasta terminar. Cada problema mezcla **planteamiento** (escoger coordenadas, ligaduras y lagrangiano) y **resolución** (ecuaciones, números y revisión).
Las soluciones están plegadas debajo de cada problema. Todos los datos son inventados para el ejercicio. Hay un cronómetro opcional (puedes cambiar su duración) para saber si vas justo, sobrado o corto.

<div class="cronometro" data-minutos="110" data-titulo="Parcial 1" data-id="analitica-p1"></div>

| Problema | Tema | Unidades | Puntos |
|---|---|---|---|
| 1 | Péndulo elástico: ecuaciones, pequeñas oscilaciones y resonancia 2:1 | U01, U03 | 20 |
| 2 | Atwood doble con multiplicadores: aceleraciones y tensiones | U01, U03, U04 | 20 |
| 3 | Partícula en un cono: cantidades conservadas y oscilaciones radiales | U03, U06 | 20 |
| 4 | Cuenta cargada en un anillo con $B(t)$: potenciales, momento canónico y energía | U05, U06 | 20 |
| 5 | Cadena de dos barras: equilibrio por trabajo virtual e impulso | U02, U05 | 20 |
| | **Total** | | **100** |

**Cómo leer el resultado** (la nota de la UNAL es $\text{puntos}/20$). Con $70$ o más, el capítulo está listo. Entre $50$ y $70$, repasa las unidades de los problemas que
fallaste (cada solución las nombra). Con menos de $50$, vuelve a las unidades y repite sus ejercicios ★★. Si vas corto de tiempo, prioriza los problemas 1, 2 y 4.

---

**Problema 1 (20 pts).** *Péndulo elástico.* Una masa $m$ cuelga de un resorte de constante $k$ y longitud natural $\ell_0$, sin masa, y se mueve en un **plano vertical**
(el resorte puede estirarse y también balancearse). Usa $r$ para la longitud del resorte y $\theta$ para el ángulo con la vertical hacia abajo.

(a) **(3 pts)** ¿Cuántos grados de libertad tiene la masa? ¿Hay ligaduras? Justifica por qué $(r,\theta)$ son buenas coordenadas generalizadas.
(b) **(6 pts)** Escribe $T$, $V$ y $L$, y obtén las dos ecuaciones de Euler-Lagrange. ¿Se conserva $p_\theta$? ¿Qué cantidad sí se conserva y por qué?
(c) **(6 pts)** Halla el equilibrio estable y linealiza las ecuaciones a su alrededor. Da las frecuencias $\omega_r$ y $\omega_\theta$ de las pequeñas oscilaciones en símbolos.
(d) **(5 pts)** Con $m=0.100$ kg, $\ell_0=0.300$ m, $k=10.0$ N/m y $g=9.81$ m/s²: calcula $r_0$, $\omega_r$, $\omega_\theta$ y su cociente. ¿Qué valor de $k$ da exactamente $\omega_r=2\omega_\theta$?

<details>
<summary>Pista</summary>

En (c), el equilibrio tiene $\theta=0$. Al linealizar, $\cos\theta\approx1$ y $\sin\theta\approx\theta$; en la ecuación de $\theta$ no olvides que $r$ también es $r_0+\delta r$, pero el término $2\dot r\dot\theta$ es de segundo orden.

</details>

<details>
<summary>Solución</summary>

(a) Una partícula en el plano tiene $2$ grados de libertad; el resorte no es una ligadura (su longitud cambia libremente), así que no hay ninguna. $r$ y $\theta$ son las polares de la masa con origen en el punto de suspensión: dan la posición sin ambigüedad y el resorte se estira a lo largo de $\hat{\mathbf r}$.

(b) $T=\frac12m(\dot r^2+r^2\dot\theta^2)$ y $V=-mgr\cos\theta+\frac12k(r-\ell_0)^2$, de modo que
$$L=\tfrac12m(\dot r^2+r^2\dot\theta^2)+mgr\cos\theta-\tfrac12k(r-\ell_0)^2.$$
Para $r$: $\frac{d}{dt}(m\dot r)-\left[mr\dot\theta^2+mg\cos\theta-k(r-\ell_0)\right]=0$, es decir
$$m\ddot r=mr\dot\theta^2+mg\cos\theta-k(r-\ell_0).$$
Para $\theta$: $\frac{d}{dt}(mr^2\dot\theta)+mgr\sin\theta=0$, es decir
$$r\ddot\theta+2\dot r\dot\theta+g\sin\theta=0.$$
$p_\theta=mr^2\dot\theta$ **no** se conserva: $\dot p_\theta=-mgr\sin\theta\neq0$ porque $\theta$ aparece en $L$ (la gravedad ejerce un torque). Sí se conserva la energía: $r$ y $\theta$ no dependen del tiempo en $\mathbf r(r,\theta)$ y $V=V(r,\theta)$, así que $h=T+V=E$ es constante ([U06](u06-simetrias-noether.ipynb)).

(c) El equilibrio es $\theta=0$, $\dot r=\dot\theta=0$: de la ecuación de $r$, $0=mg-k(r_0-\ell_0)$, o sea $r_0=\ell_0+\frac{mg}k$. Con $r=r_0+\delta r$ y $\theta$ pequeño:
$m\,\delta\ddot r=-k\,\delta r$ (el término $mr\dot\theta^2$ y la corrección $\cos\theta\approx1-\theta^2/2$ son de segundo orden), y $r_0\ddot\theta+g\theta=0$. Las dos ecuaciones **se desacoplan** a primer orden:
$$\omega_r^2=\frac km,\qquad \omega_\theta^2=\frac g{r_0}=\frac g{\ell_0+mg/k}.$$
Casos límite: si $k\to\infty$, $r_0\to\ell_0$ y $\omega_\theta\to\sqrt{g/\ell_0}$ (péndulo rígido); si $\theta=0$ siempre, queda el oscilador vertical de la [U03](u03-euler-lagrange.ipynb).

(d) $r_0=0.300+\frac{0.100\cdot9.81}{10.0}=0.3981$ m; $\omega_r=\sqrt{10.0/0.100}=10.0$ rad/s; $\omega_\theta=\sqrt{9.81/0.3981}=4.964$ rad/s; cociente $\omega_r/\omega_\theta=2.014$, casi $2$.
La condición $\omega_r=2\omega_\theta$ es $\frac km=\frac{4g}{\ell_0+mg/k}$. Con $s=\frac{mg}k$ queda $\frac gs=\frac{4g}{\ell_0+s}$, o sea $\ell_0+s=4s$ y $s=\frac{\ell_0}3$:
$$k=\frac{3mg}{\ell_0}=\frac{3(0.100)(9.81)}{0.300}=9.81\ \text{N/m}.$$
Con $k=10.0$ N/m el sistema está casi en esa **resonancia 2:1**: el término cuadrático $mr\dot\theta^2$ (que acopla ambas coordenadas) transfiere energía del estiramiento al balanceo y de vuelta. Comprobado integrando numéricamente: el balanceo pequeño oscila a $\approx4.96$ rad/s y el estiramiento a $\approx10.0$ rad/s.

*Unidades:* [U01](u01-configuracion-ligaduras.ipynb), [U03](u03-euler-lagrange.ipynb), [U06](u06-simetrias-noether.ipynb).

</details>

**Problema 2 (20 pts).** *Máquina de Atwood doble.* Una polea fija (sin masa ni fricción) sostiene, con una cuerda, la masa $m_1$ de un lado y una **polea móvil sin masa** del otro. Por la polea móvil pasa una segunda cuerda que une las masas $m_2$ y $m_3$. Las cuerdas son inextensibles. Mide las alturas hacia abajo desde el eje de la polea fija: $x_1$ y $x_p$ (la polea móvil) para las cuerdas, y $x_2$, $x_3$ para las masas.

(a) **(3 pts)** Escribe las ligaduras, clasifícalas y cuenta los grados de libertad.
(b) **(5 pts)** Escribe $L$ con las cuatro coordenadas $(x_1,x_p,x_2,x_3)$ y las ecuaciones de Euler-Lagrange con multiplicadores. Muestra que como la polea móvil no tiene masa, los multiplicadores cumplen $\lambda_1=2\lambda_2$.
(c) **(8 pts)** Halla las aceleraciones $\ddot x_1,\ddot x_2,\ddot x_3$ y las dos tensiones.
(d) **(4 pts)** Comprueba el resultado con $m_2=m_3$ y halla la condición de equilibrio ($\ddot x_1=0$). Da los números para $m_1=3$ kg, $m_2=1$ kg, $m_3=2$ kg, $g=9.81$ m/s².

<details>
<summary>Pista 1</summary>

Con $\ell_1,\ell_2$ las longitudes de las cuerdas, las ligaduras son $f_1=x_1+x_p-\ell_1=0$ y $f_2=(x_2-x_p)+(x_3-x_p)-\ell_2=0$. La ecuación de la coordenada $x_p$ no tiene masa a la izquierda: $0=\lambda_1\frac{\partial f_1}{\partial x_p}+\lambda_2\frac{\partial f_2}{\partial x_p}$.

</details>

<details>
<summary>Pista 2</summary>

De las ecuaciones de $m_2$ y $m_3$ salen $\ddot x_2$ y $\ddot x_3$ en función de $\lambda_2$. Deriva dos veces $f_1$ y $f_2$ para relacionar las aceleraciones y despeja $\lambda_2$.

</details>

<details>
<summary>Solución</summary>

(a) $f_1=x_1+x_p-\ell_1=0$ y $f_2=x_2+x_3-2x_p-\ell_2=0$: dos ligaduras holónomas y esclerónomas. Con cuatro coordenadas, $n=4-2=2$ grados de libertad (la polea móvil se mueve, pero su posición queda fijada por las otras).

(b) $L=\frac12m_1\dot x_1^2+\frac12m_2\dot x_2^2+\frac12m_3\dot x_3^2+g(m_1x_1+m_2x_2+m_3x_3)$ (la polea móvil no tiene masa, no aparece). Las ecuaciones son $\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=\sum_a\lambda_a\frac{\partial f_a}{\partial q_j}$:
$$m_1\ddot x_1-m_1g=\lambda_1,\qquad m_2\ddot x_2-m_2g=\lambda_2,\qquad m_3\ddot x_3-m_3g=\lambda_2,\qquad 0=\lambda_1-2\lambda_2.$$
La última (coordenada $x_p$) dice $\lambda_1=2\lambda_2$: la cuerda de la polea fija tira el doble que la de las masas (una polea sin masa no puede tener fuerza neta). Como $m\ddot x=mg+\lambda$, el multiplicador es **menos la tensión**: $T_1=-\lambda_1$, $T_2=-\lambda_2$, $T_1=2T_2$.

(c) De las ecuaciones, $\ddot x_1=g-\frac{T_1}{m_1}=g-\frac{2T_2}{m_1}$, $\ddot x_2=g-\frac{T_2}{m_2}$, $\ddot x_3=g-\frac{T_2}{m_3}$. Derivando dos veces: $\ddot x_p=-\ddot x_1$ y $\ddot x_2+\ddot x_3=2\ddot x_p=-2\ddot x_1$. Sustituyendo:
$$2g-T_2\left(\frac1{m_2}+\frac1{m_3}\right)=-2g+\frac{4T_2}{m_1}\ \Rightarrow\ T_2=\frac{4g}{\frac1{m_2}+\frac1{m_3}+\frac4{m_1}},\quad T_1=2T_2=\frac{8g\,m_1m_2m_3}{m_1m_2+m_1m_3+4m_2m_3}.$$
Con $D=m_1m_2+m_1m_3+4m_2m_3$:
$$\ddot x_1=g\frac{m_1(m_2+m_3)-4m_2m_3}{D},\quad \ddot x_2=g\frac{m_1m_2-3m_1m_3+4m_2m_3}{D},\quad \ddot x_3=g\frac{-3m_1m_2+m_1m_3+4m_2m_3}{D}.$$
(Se comprobó con un lagrangiano de dos coordenadas independientes $x_1,x_2$: da las mismas aceleraciones.)

(d) Con $m_2=m_3=m$: $\ddot x_1=g\frac{2mm_1-4m^2}{2mm_1+4m^2}=g\frac{m_1-2m}{m_1+2m}$: es la Atwood simple con una masa $m_1$ y otra de $2m$, como debe ser (las dos masas iguales se mueven juntas y la polea móvil funciona como una masa $2m$). El equilibrio $\ddot x_1=0$ pide $m_1(m_2+m_3)=4m_2m_3$, es decir $m_1=\frac{4m_2m_3}{m_2+m_3}$ (el doble de la media armónica de $m_2$ y $m_3$).
Números: $D=3+6+8=17$ kg²; $\ddot x_1=9.81\cdot\frac{9-8}{17}=0.577$ m/s² (hacia abajo); $T_1=\frac{8(9.81)(6)}{17}=27.7$ N y $T_2=13.85$ N; $\ddot x_2=-4.04$ m/s² (sube) y $\ddot x_3=+2.89$ m/s² (baja). Revisión: $\ddot x_2+\ddot x_3=-1.15=-2\ddot x_1$ ✓.

*Unidades:* [U01](u01-configuracion-ligaduras.ipynb), [U03](u03-euler-lagrange.ipynb), [U04](u04-multiplicadores-disipacion.ipynb).

</details>

**Problema 3 (20 pts).** *Partícula en un cono.* Una partícula de masa $m$ se mueve sin fricción por la superficie **interior** de un cono de eje vertical y vértice abajo, de semiángulo $\alpha$ (la superficie es $z=\rho\cot\alpha$, con $\rho$ la distancia al eje). Hay gravedad $g$.

(a) **(4 pts)** Escribe el lagrangiano en las coordenadas $(\rho,\varphi)$ (cilíndricas sobre la superficie). ¿Cuántos grados de libertad tiene?
(b) **(4 pts)** Identifica las cantidades conservadas y di qué simetría las produce (teorema de Noether). ¿Es $h$ igual a la energía?
(c) **(5 pts)** Reduce el problema radial a un potencial efectivo. Halla el radio $\rho_0$ de la órbita circular para un $\ell_z$ dado y la velocidad angular $\Omega_0$ en función de $\rho_0$.
(d) **(7 pts)** Halla la frecuencia $\omega_\rho$ de las pequeñas oscilaciones radiales alrededor de la órbita circular y el cociente $\omega_\rho/\Omega_0$. Evalúa para $\alpha=45^\circ$ y $\rho_0=0.50$ m. ¿Para qué $\alpha$ se cierra la órbita?

<details>
<summary>Pista</summary>

En (a), sobre la superficie $dz=\cot\alpha\,d\rho$, así que $v^2=\dot\rho^2(1+\cot^2\alpha)+\rho^2\dot\varphi^2$ y $1+\cot^2\alpha=\frac1{\sin^2\alpha}$. En (d) la ecuación radial tiene el factor $\sin^2\alpha$ delante del lado derecho.

</details>

<details>
<summary>Solución</summary>

(a) Sobre la superficie, $v^2=\dot\rho^2+\rho^2\dot\varphi^2+\dot z^2=\frac{\dot\rho^2}{\sin^2\alpha}+\rho^2\dot\varphi^2$, y $V=mgz=mg\rho\cot\alpha$:
$$L=\tfrac12m\left(\frac{\dot\rho^2}{\sin^2\alpha}+\rho^2\dot\varphi^2\right)-mg\rho\cot\alpha.$$
Son $2$ grados de libertad (tres coordenadas del espacio menos la ligadura del cono).

(b) $L$ no depende de $\varphi$: $p_\varphi=m\rho^2\dot\varphi=\ell_z$ se conserva (Noether para la rotación $\varphi\to\varphi+\varepsilon$, con $K=1$). $L$ no depende de $t$: se conserva $h=\dot\rho p_\rho+\dot\varphi p_\varphi-L=\frac12m\left(\frac{\dot\rho^2}{\sin^2\alpha}+\rho^2\dot\varphi^2\right)+mg\rho\cot\alpha$. Como la superficie es esclerónoma ($\mathbf r(\rho,\varphi)$ sin $t$) y $V=V(q)$, $h=T+V=E$.

(c) La ecuación de $\rho$ es $\frac{m}{\sin^2\alpha}\ddot\rho=m\rho\dot\varphi^2-mg\cot\alpha$. Con $\dot\varphi=\frac{\ell_z}{m\rho^2}$:
$$\frac{m}{\sin^2\alpha}\ddot\rho=\frac{\ell_z^2}{m\rho^3}-mg\cot\alpha=-\frac{dV_{\rm ef}}{d\rho},\qquad V_{\rm ef}=\frac{\ell_z^2}{2m\rho^2}+mg\rho\cot\alpha.$$
La órbita circular es el mínimo de $V_{\rm ef}$: $\frac{\ell_z^2}{m\rho_0^3}=mg\cot\alpha$, o sea
$$\rho_0=\left(\frac{\ell_z^2\tan\alpha}{m^2g}\right)^{1/3},\qquad \Omega_0=\frac{\ell_z}{m\rho_0^2},\quad \Omega_0^2=\frac{g\cot\alpha}{\rho_0}.$$

(d) Con $\ell_z$ fijo y $\rho=\rho_0+\delta$: $\frac d{d\rho}\!\left(\frac{\ell_z^2}{m\rho^3}\right)=-\frac{3\ell_z^2}{m\rho_0^4}=-3m\Omega_0^2$. Entonces $\frac m{\sin^2\alpha}\ddot\delta=-3m\Omega_0^2\,\delta$ y
$$\omega_\rho^2=3\Omega_0^2\sin^2\alpha,\qquad \frac{\omega_\rho}{\Omega_0}=\sqrt3\sin\alpha.$$
Para $\alpha=45^\circ$ y $\rho_0=0.50$ m: $\Omega_0=\sqrt{\frac{9.81\cdot1}{0.50}}=4.43$ rad/s, $\omega_\rho=\sqrt3\,(0.7071)(4.43)=5.42$ rad/s, y el cociente es $\sqrt{3/2}=1.225$: entre dos pericentros consecutivos la partícula avanza $2\pi/1.225=5.13$ rad $=294^\circ$, y la órbita **no se cierra** (rosa que precesa). La órbita cercana a la circular se cierra con $\omega_\rho/\Omega_0=1$, esto es $\sin\alpha=\frac1{\sqrt3}$, $\alpha=35.3^\circ$. Para $\alpha>35.3^\circ$ la partícula oscila radialmente más rápido de lo que gira; para $\alpha<35.3^\circ$, más despacio.

*Unidades:* [U03](u03-euler-lagrange.ipynb), [U06](u06-simetrias-noether.ipynb); la comparación $\omega_\rho/\Omega_0$ anticipa el criterio de Bertrand de la [U12](u12-kepler.ipynb).

</details>

**Problema 4 (20 pts).** *Cuenta cargada en un anillo con $B(t)$.* Una cuenta de masa $m$ y carga $q$ se desliza sin fricción por un anillo fijo de radio $R$ en el plano $xy$, centrado en el origen. Un campo magnético uniforme $\mathbf B=B(t)\hat{\mathbf z}$ crece linealmente desde $0$ hasta $B_0$ en un tiempo $\tau$ y después queda constante. La cuenta está en reposo en $t=0$.

(a) **(4 pts)** Comprueba que $\mathbf A=\frac{B(t)}2(-y,x,0)$ da el campo $\mathbf B$ y calcula el campo eléctrico $\mathbf E=-\partial\mathbf A/\partial t$ sobre el anillo. ¿Qué ley del electromagnetismo es esto?
(b) **(5 pts)** Con la coordenada $\varphi$ (un grado de libertad), escribe $L(\varphi,\dot\varphi,t)$, el momento canónico $p_\varphi$ y la ecuación de Euler-Lagrange.
(c) **(5 pts)** Muestra que $p_\varphi$ se conserva aunque $L$ dependa de $t$, y úsalo para hallar $\dot\varphi(t)$. ¿Hacia dónde gira la cuenta si $q>0$?
(d) **(3 pts)** ¿Se conserva $h$? Calcula $\frac{dh}{dt}$ y la energía cinética final, y comprueba que coincide con el trabajo del campo eléctrico.
(e) **(3 pts)** Un protón ($q=e=1.602\times10^{-19}$ C, $m=1.673\times10^{-27}$ kg) con $B_0=1.00$ T y $R=2.0$ cm: halla $\dot\varphi$ final, la rapidez y la energía en keV. ¿Importa el valor de $\tau$?

<details>
<summary>Pista</summary>

En (b), el término magnético de $L$ es $q\mathbf v\cdot\mathbf A$ con $\mathbf v=R\dot\varphi\,\hat{\boldsymbol\varphi}$ y $\mathbf A=\frac{B}2R\,\hat{\boldsymbol\varphi}$. En (c) no te dejes engañar: el momento **cinético** $mR^2\dot\varphi$ cambia, el **canónico** $mR^2\dot\varphi+\frac12qBR^2$ no.

</details>

<details>
<summary>Solución</summary>

(a) $\nabla\times\mathbf A=\left(\partial_xA_y-\partial_yA_x\right)\hat{\mathbf z}=\frac B2(1+1)\hat{\mathbf z}=B\hat{\mathbf z}$ ✓. El campo eléctrico es $\mathbf E=-\frac{\dot B}2(-y,x,0)$, que sobre el anillo es tangencial: $E_\varphi=-\frac12\dot BR$. Es la **ley de Faraday**: un $B$ que cambia induce un $\mathbf E$ circulante, con $\oint\mathbf E\cdot d\mathbf l=-\dot B\,\pi R^2$ ([U09 de E&M](../em/u09-induccion.ipynb)).

(b) Sobre el anillo $\mathbf v\cdot\mathbf A=R\dot\varphi\cdot\frac B2R$ y $\phi=0$:
$$L=\tfrac12mR^2\dot\varphi^2+\tfrac12qB(t)R^2\dot\varphi,\qquad p_\varphi=mR^2\dot\varphi+\tfrac12qBR^2.$$
La ecuación: $\frac d{dt}\left(mR^2\dot\varphi+\frac12qBR^2\right)-0=0$.

(c) $\frac{\partial L}{\partial\varphi}=0$, así que $\dot p_\varphi=0$: $p_\varphi$ es constante aunque $L$ dependa del tiempo a través de $B(t)$ (la cíclica no pide independencia de $t$). Con la cuenta en reposo en $t=0$ y $B(0)=0$: $p_\varphi=0$, y
$$\dot\varphi(t)=-\frac{qB(t)}{2m}.$$
Para $q>0$ gira en sentido **horario** visto desde $+z$ (negativo), el que crea un flujo que se opone al que sube (Lenz); es la frecuencia de Larmor $\omega_L=\frac{qB}{2m}$ de la [U14](u14-sistemas-rotantes.ipynb). Directamente: $mR\ddot\varphi=qE_\varphi=-\frac12q\dot BR$ da lo mismo.

(d) $h=\dot\varphi p_\varphi-L=\frac12mR^2\dot\varphi^2$ (el término lineal en $\dot\varphi$ no aporta a $h$). No se conserva: $\frac{dh}{dt}=-\frac{\partial L}{\partial t}=-\frac12q\dot BR^2\dot\varphi=\frac{q^2B\dot BR^2}{4m}$, así que
$$K_f=\frac{q^2B_0^2R^2}{8m}.$$
Trabajo del campo eléctrico: $W=\int qE_\varphi R\dot\varphi\,dt=\int\left(-\tfrac12q\dot BR\right)R\left(-\tfrac{qB}{2m}\right)dt=\frac{q^2R^2}{4m}\int B\dot B\,dt=\frac{q^2R^2B_0^2}{8m}$ ✓. La fuerza magnética no hace trabajo.

(e) $\dot\varphi_f=-\frac{eB_0}{2m_p}=-4.79\times10^{7}$ rad/s; rapidez $v=R|\dot\varphi|=(0.020)(4.79\times10^7)=9.58\times10^5$ m/s ($\ll c$, así que la cuenta no es relativista); $K=\frac12mv^2=7.67\times10^{-16}$ J $=4.79$ keV. **No** importa $\tau$: el resultado sale de $p_\varphi=0$ y de $B(t)$ solo a través de su valor final. Si el campo se enciende de golpe ($\tau\to0$) el campo eléctrico es un impulso que da a la cuenta ese mismo momento cinético; el momento canónico, en cambio, no salta (es la idea de la [U05](u05-lagrangiano-em.ipynb): impulso cinético frente a canónico).

*Unidades:* [U05](u05-lagrangiano-em.ipynb), [U06](u06-simetrias-noether.ipynb).

> **Nota (E&M):** esta es la inducción de Faraday vista desde el lagrangiano: el $\mathbf E$ circulante de la [U09 de E&M](../em/u09-induccion.ipynb) aparece aquí como $-\partial\mathbf A/\partial t$ (es también el principio del betatrón).

</details>

**Problema 5 (20 pts).** *Cadena de dos barras.* Dos barras homogéneas idénticas (masa $m$, longitud $\ell$) están articuladas entre sí en un extremo; el otro extremo de la primera cuelga de un pivote fijo. Todo se mueve en un plano vertical, con $\theta_1$ y $\theta_2$ los ángulos de cada barra con la vertical (hacia abajo, positivos hacia $+x$). En el extremo libre de la barra inferior actúa una fuerza horizontal $F$.

(a) **(3 pts)** ¿Cuántos grados de libertad tiene? Justifica con el conteo de cuerpos y ligaduras.
(b) **(7 pts)** Con trabajo virtual, halla los ángulos de equilibrio $\theta_1$ y $\theta_2$. Evalúa para $m=2.00$ kg, $\ell=0.500$ m, $F=10.0$ N, $g=9.81$ m/s².
(c) **(7 pts)** La cadena cuelga en reposo y vertical. Un golpe horizontal de impulso $J$ se da en el extremo libre. Halla $\dot\theta_1$ y $\dot\theta_2$ justo después, con $J=1.50$ N·s y los mismos $m$ y $\ell$.
(d) **(3 pts)** Comprueba con la energía cinética que el resultado de (c) es coherente. ¿Qué tiene de raro $\dot\theta_1$?

<details>
<summary>Pista 1</summary>

Para (b), el trabajo virtual de la fuerza es $F\,\delta x_{\rm ext}$ con $x_{\rm ext}=\ell\sin\theta_1+\ell\sin\theta_2$; para el peso usa $V$ con las alturas de los dos centros de masa. En equilibrio $Q_j=0$.

</details>

<details>
<summary>Pista 2</summary>

Para (c), $T=\frac12\dot q^TM\dot q$ y $M\,\Delta\dot q=\hat P$. Calcula $M$ en la posición vertical (donde $\cos(\theta_1-\theta_2)=1$): suma el término de cada barra, con $I_{\rm cm}=\frac1{12}m\ell^2$. Las fuerzas impulsivas generalizadas son $\hat P_j=\hat J\,\partial x_{\rm ext}/\partial\theta_j$.

</details>

<details>
<summary>Solución</summary>

(a) Dos cuerpos rígidos en el plano tienen $3+3=6$ grados de libertad; el pivote fijo quita $2$ y la articulación entre barras quita $2$: $n=6-4=2$. Son $\theta_1$ y $\theta_2$.

(b) Las fuerzas generalizadas son $Q_j=-\frac{\partial V}{\partial\theta_j}+F\frac{\partial x_{\rm ext}}{\partial\theta_j}$, con $V=-mg\frac\ell2\cos\theta_1-mg\left(\ell\cos\theta_1+\frac\ell2\cos\theta_2\right)=-\frac32mg\ell\cos\theta_1-\frac12mg\ell\cos\theta_2$. Entonces
$$Q_1=-\tfrac32mg\ell\sin\theta_1+F\ell\cos\theta_1=0,\qquad Q_2=-\tfrac12mg\ell\sin\theta_2+F\ell\cos\theta_2=0,$$
$$\tan\theta_1=\frac{2F}{3mg},\qquad\tan\theta_2=\frac{2F}{mg}.$$
Números: $mg=19.62$ N, $\tan\theta_1=\frac{20.0}{58.86}=0.340$, $\theta_1=18.8^\circ$; $\tan\theta_2=1.019$, $\theta_2=45.5^\circ$. Casos límite: $F=0$ da la cadena vertical; la barra inferior se abre más que la superior porque solo carga su propio peso (y la superior carga el de las dos).

(c) La energía cinética es la de dos barras: $T=\frac12\left(\frac13m\ell^2\right)\dot\theta_1^2+\frac12m\left|\mathbf v_{\rm cm2}\right|^2+\frac12\left(\frac1{12}m\ell^2\right)\dot\theta_2^2$, con $\mathbf v_{\rm cm2}$ de la segunda barra. Cerca de la vertical, $\mathbf v_{\rm cm2}=\left(\ell\dot\theta_1+\frac\ell2\dot\theta_2\right)\hat{\mathbf x}$. Entonces
$$M=m\ell^2\begin{pmatrix}\frac43&\frac12\\[2pt]\frac12&\frac13\end{pmatrix},\qquad \hat P_1=\hat P_2=\hat J\ell\ \ (\text{porque }\partial x_{\rm ext}/\partial\theta_j=\ell\cos\theta_j=\ell).$$
Resolviendo $M\,\Delta\dot q=\hat P$ (determinante $\frac{4}{9}-\frac14=\frac7{36}$):
$$\dot\theta_1=-\frac67\,\frac{\hat J}{m\ell},\qquad\dot\theta_2=\frac{30}7\,\frac{\hat J}{m\ell}.$$
Con $\frac{\hat J}{m\ell}=\frac{1.50}{(2.00)(0.500)}=1.50$ rad/s: $\dot\theta_1=-1.29$ rad/s y $\dot\theta_2=+6.43$ rad/s.

(d) Como parte del reposo, $T=\frac12\hat P\cdot\Delta\dot q=\frac12\hat J\ell(\dot\theta_1+\dot\theta_2)=\frac{12}7\frac{\hat J^2}m=1.93$ J, y también $=\frac12\hat J\,v_{\rm ext}$ con $v_{\rm ext}=\ell(\dot\theta_1+\dot\theta_2)=\frac{24}{7}\frac{\hat J}m=2.57$ m/s ✓ (el trabajo del impulso es la mitad del impulso por la velocidad final). Lo raro es el **signo** de $\dot\theta_1$: la barra de arriba sale hacia atrás ($-x$), mientras el golpe va hacia $+x$. La barra inferior, al girar rápido, arrastra su articulación hacia atrás: es un pariente del "punto dulce" del bate de la [U05](u05-lagrangiano-em.ipynb).

*Unidades:* [U02](u02-trabajo-virtual.ipynb), [U05](u05-lagrangiano-em.ipynb).

</details>
