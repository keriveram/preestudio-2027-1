# Parcial 3 · Capítulos 3 y 4: fuerza central, dispersión, sistemas rotantes y cuerpo rígido (U11-U16)

Simulacro de parcial de la UNAL. Hazlo **con reloj** (110 minutos, calculadora sí, Python no), con el [formulario](formulario.md) a la mano y sin mirar las
soluciones hasta terminar. Cada problema mezcla **planteamiento** (reducir el problema, escoger coordenadas o ejes, escribir el lagrangiano o el hamiltoniano) y
**resolución** (integrales, números y revisión). Las soluciones están plegadas debajo de cada problema. Todos los datos son inventados para el ejercicio. Hay un cronómetro opcional (puedes cambiar su duración) para saber si vas justo, sobrado o corto.

<div class="cronometro" data-minutos="110" data-titulo="Parcial 3" data-id="analitica-p3"></div>

| Problema | Tema | Unidades | Puntos |
|---|---|---|---|
| 1 | Potencial apantallado (Yukawa): órbitas circulares, estabilidad y precesión | U11, U12 | 20 |
| 2 | Dispersión por un potencial $\alpha/r^2$: ángulo, sección eficaz y total | U11, U13 | 20 |
| 3 | Disco libre visto desde una plataforma que gira: Lagrange, $H$ y fuerzas ficticias | U14 | 20 |
| 4 | Placa rectangular girando alrededor de una diagonal: $\mathbf L$, torque y estabilidad libre | U15 | 20 |
| 5 | Trompo pesado: umbral del trompo dormido, precesión estacionaria y nutación | U16 | 20 |
| | **Total** | | **100** |

**Cómo leer el resultado** (la nota de la UNAL es $\text{puntos}/20$). Con $70$ o más, el bloque está listo. Entre $50$ y $70$, repasa las unidades de los problemas que
fallaste (cada solución las nombra). Con menos de $50$, vuelve a las unidades y repite sus ejercicios ★★. Si vas corto de tiempo, prioriza los problemas 1, 4 y 5.

---

**Problema 1 (20 pts).** *Potencial apantallado.* Dos cuerpos de masa reducida $\mu$ interactúan con el potencial de Yukawa
$$V(r)=-\frac kr\,e^{-r/a},\qquad k>0,\ a>0.$$
(Es el potencial de una carga apantallada en un plasma; para $r\ll a$ se parece al de Coulomb.)

(a) **(4 pts)** Escribe el potencial efectivo y la ecuación radial. ¿Qué cantidades se conservan?
(b) **(4 pts)** Halla la condición de órbita circular: $\ell^2$ en función de $r_0$, y la energía $E_c(r_0)$. Escribe todo en función de $x=r_0/a$.
(c) **(6 pts)** Halla $\beta^2=\omega_r^2/\omega_\varphi^2$ para las pequeñas oscilaciones radiales y la condición de estabilidad de la órbita circular. ¿Hasta qué radio existen órbitas circulares estables?
(d) **(6 pts)** Para $x=0.50$: calcula $\beta$, el ángulo que recorre la partícula entre dos pericentros sucesivos y cuánto avanza el pericentro por revolución. ¿Es cerrada la órbita? Señala algo raro sobre el signo de $E_c$ para $1<x<x_{\max}$.

<details>
<summary>Pista</summary>

La fuerza (atractiva) tiene magnitud $f(r)=\left|\frac{dV}{dr}\right|=\frac{k\,e^{-r/a}(a+r)}{a\,r^2}$ y la órbita circular pide $\mu\Omega^2r_0=f(r_0)$, con $\ell=\mu r_0^2\Omega$. Para (c) usa el resultado de la [U12](u12-kepler.ipynb): $\beta^2=3+\frac{rf'}{f}$; deriva $\ln f$ respecto de $\ln r$. En (d) el ángulo entre pericentros es $2\pi/\beta$.

</details>

<details>
<summary>Solución</summary>

(a) Con $\ell=\mu r^2\dot\varphi$ conservado (fuerza central) y $E$ conservada,
$$V_{\rm ef}(r)=-\frac kr\,e^{-r/a}+\frac{\ell^2}{2\mu r^2},\qquad \mu\ddot r=-V_{\rm ef}'(r)=\frac{\ell^2}{\mu r^3}-f(r).$$

(b) La órbita circular es un extremo de $V_{\rm ef}$: $\frac{\ell^2}{\mu r_0^3}=f(r_0)$, o sea
$$\ell^2=\mu\,k\,r_0\,\frac{a+r_0}a\,e^{-r_0/a}=\mu k a\,x(1+x)e^{-x}.$$
La energía es $E_c=\frac12\mu v^2+V=\frac12r_0f(r_0)-\frac k{r_0}e^{-x}$ (porque $\mu v^2=r_0f$):
$$E_c=\frac{k\,e^{-x}}{a}\,\frac{x-1}{2x}.$$
(Para $x\to0$ da $E_c\to-\frac{k}{2r_0}$, el resultado de Kepler.)

(c) Con $f=\frac{k}{a}e^{-r/a}\frac{a+r}{r^2}$: $\ln f=\text{cte}-\frac ra+\ln(a+r)-2\ln r$, y
$$\frac{d\ln f}{d\ln r}=-x+\frac x{1+x}-2.$$
Por lo tanto $\beta^2=3+\frac{rf'}{f}=1-x+\frac x{1+x}=\dfrac{1+x-x^2}{1+x}$. (Comprobado también con $V_{\rm ef}''(r_0)/\mu\Omega^2$.) La órbita es estable si $\beta^2>0$: $x^2-x-1<0$, o sea
$$x=\frac{r_0}a<\frac{1+\sqrt5}2=1.618\ \ (\text{la razón áurea}).$$
Más allá de $r_0=1.618\,a$ las órbitas circulares existen pero son **inestables**. Casos límite: $x\to0$ da $\beta\to1$ (Kepler, órbitas cerradas); para $x=1$, $\beta^2=\frac12$.

(d) Con $x=0.50$: $\beta^2=\frac{1+0.5-0.25}{1.5}=\frac56$, $\beta=0.913$. Entre dos pericentros sucesivos la partícula recorre
$$\Delta\varphi=\frac{2\pi}\beta=2\pi\sqrt{\tfrac65}=6.883\ \text{rad}=394.4^\circ,$$
así que el pericentro **avanza** $34.4^\circ$ por revolución y la órbita **no se cierra** (el valor de Kepler sería $360^\circ$, con $\beta=1$). Se verificó integrando la ecuación radial: $\Delta\varphi=394.36^\circ$. Lo raro: $E_c=\frac{ke^{-x}}{a}\frac{x-1}{2x}>0$ para $x>1$, de modo que entre $1<x<1.618$ hay órbitas circulares **estables con energía positiva**: la partícula tiene energía para escapar a infinito, pero la barrera centrífuga la mantiene atrapada porque el potencial apantallado casi desaparece lejos del centro (se vuelve aproximadamente libre más allá de $r\sim a$).

*Unidades:* [U11](u11-fuerza-central.ipynb), [U12](u12-kepler.ipynb).

</details>

**Problema 2 (20 pts).** *Dispersión por un potencial $1/r^2$.* Un proyectil de energía $E$ (en el centro de masa) se dispersa por el potencial repulsivo $V=\dfrac\alpha{r^2}$, con $\alpha>0$.

(a) **(4 pts)** Muestra que la ecuación radial es la de una partícula libre con un momento angular efectivo $\ell'$, y da $\ell'$ en función de $\ell=b\sqrt{2\mu E}$ y $\alpha$.
(b) **(5 pts)** Halla el ángulo de dispersión $\Theta(b)$ (con la integral de la órbita o con el resultado de (a)).
(c) **(6 pts)** Invierte para hallar $b(\Theta)$ y obtén la sección eficaz diferencial $\sigma(\Theta)$. Usa $x=\Theta/\pi$.
(d) **(5 pts)** Con $\alpha/E=3.0$ m$^2$: calcula $b$ y $\sigma$ para $\Theta=30^\circ,\,90^\circ,\,150^\circ$. ¿Cómo se comporta $\sigma$ cuando $\Theta\to0$ y cuando $\Theta\to\pi$? ¿Es finita la sección eficaz total?

<details>
<summary>Pista</summary>

Con $V=\alpha/r^2$, el potencial efectivo es $\frac{\ell^2+2\mu\alpha}{2\mu r^2}$: la parte radial es la de una partícula libre con $\ell'^2=\ell^2+2\mu\alpha$, pero el ángulo sigue avanzando con $\dot\varphi=\frac{\ell}{\mu r^2}$. Por eso el ángulo total barrido es el de la partícula libre ($\pi$) multiplicado por $\ell/\ell'$. La dispersión es $\Theta=\pi-\Delta\varphi$.

</details>

<details>
<summary>Solución</summary>

(a) La energía es $E=\frac12\mu\dot r^2+\frac{\ell^2}{2\mu r^2}+\frac\alpha{r^2}=\frac12\mu\dot r^2+\frac{\ell'^2}{2\mu r^2}$: la parte radial es la de una partícula libre con $\ell^2\to\ell'^2=\ell^2+2\mu\alpha$, mientras que el ángulo avanza con el $\ell$ original, $\dot\varphi=\frac{\ell}{\mu r^2}$. Con $\ell=b\sqrt{2\mu E}$:
$$\ell'=\sqrt{2\mu E\left(b^2+\frac\alpha E\right)}.$$

(b) El ángulo total barrido en la pasada es $\Delta\varphi=\int\frac{\ell\,dr/\mu r^2}{\sqrt{\frac2\mu\left(E-\frac{\ell'^2}{2\mu r^2}\right)}}=\pi\frac\ell{\ell'}$ (la misma integral que da $\pi$ para la libre, multiplicada por $\ell/\ell'$). Entonces
$$\Theta(b)=\pi-\Delta\varphi=\pi\left(1-\frac b{\sqrt{b^2+\alpha/E}}\right).$$
(Se comprobó con la integral $\Theta=\pi-2\int_{r_{\min}}^\infty\frac{b\,dr}{r^2\sqrt{1-V/E-b^2/r^2}}$ numéricamente para tres valores de $b$.) Si $b\to\infty$, $\Theta\to0$; si $b\to0$, $\Theta\to\pi$ (retrodispersión), como para cualquier fuerza repulsiva.

(c) Con $x=\Theta/\pi$: $1-x=\frac b{\sqrt{b^2+\alpha/E}}\Rightarrow(1-x)^2(b^2+\frac\alpha E)=b^2$, de donde
$$b^2=\frac\alpha E\,\frac{(1-x)^2}{x(2-x)}.$$
La sección eficaz es $\sigma=\frac b{\sin\Theta}\left|\frac{db}{d\Theta}\right|=\frac1{2\sin\Theta}\left|\frac{d(b^2)}{d\Theta}\right|$. Como $(x(2-x))+(1-x)^2=1$,
$$\frac{d(b^2)}{dx}=-\frac{2\alpha}E\frac{1-x}{x^2(2-x)^2}\ \Rightarrow\ \boxed{\ \sigma(\Theta)=\frac{\alpha}{\pi E}\,\frac{1-x}{x^2(2-x)^2\,\sin\pi x}\ }.$$
(Se comprobó derivando numéricamente $b(\Theta)$.)

(d) Con $\alpha/E=3.0$ m$^2$:

| $\Theta$ | $x$ | $b$ (m) | $\sigma$ (m$^2$/sr) |
|---|---|---|---|
| $30^\circ$ | $1/6$ | $2.61$ | $17.0$ |
| $90^\circ$ | $1/2$ | $1.00$ | $0.849$ |
| $150^\circ$ | $5/6$ | $0.293$ | $0.337$ |

(En $90^\circ$ se puede comprobar con $\sigma=\frac{8\alpha}{9\pi E}=0.849$ y $b^2=\frac\alpha{3E}$.) Para $\Theta\to0$ ($x\to0$): $\sigma\to\frac{\alpha}{4\pi^2E\,x^3}=\frac{\pi\alpha}{4E\,\Theta^3}$, que crece como $\Theta^{-3}$. Para $\Theta\to\pi$: $\sigma\to\frac\alpha{\pi^2E}=0.304$ m$^2$/sr, **finito** (no hay divergencia hacia atrás). Sección total: $\sigma_{\rm tot}=\int\sigma\,2\pi\sin\Theta\,d\Theta\sim\int\frac{\pi^2\alpha}{2E}\frac{d\Theta}{\Theta^2}$ **diverge** en $\Theta\to0$: el potencial $1/r^2$ tiene alcance infinito (aunque más corto que el de Coulomb) y todo $b$, por grande que sea, produce algún desvío, como en la discusión de la [U13](u13-dispersion.ipynb) sobre el apantallamiento.

*Unidades:* [U11](u11-fuerza-central.ipynb), [U13](u13-dispersion.ipynb).

</details>

**Problema 3 (20 pts).** *Disco de hockey en una plataforma que gira.* Una plataforma horizontal sin fricción gira con $\omega=1.00$ rad/s constante. Un disco de masa $m$ se suelta **en reposo respecto de la plataforma**, a una distancia $r_0=1.00$ m del eje, y se desliza sin fricción. Usa coordenadas polares $(r,\varphi)$ **de la plataforma** (el marco que gira).

(a) **(5 pts)** Escribe el lagrangiano en el marco rotante, el momento canónico $p_\varphi$ y el hamiltoniano $H(r,p_r,p_\varphi)$. ¿Qué se conserva? ¿$H$ es la energía en ese marco?
(b) **(5 pts)** Evalúa las constantes para las condiciones iniciales y obtén $\dot r$ en función de $r$.
(c) **(5 pts)** Integra y muestra que $r(t)=r_0\sqrt{1+\omega^2t^2}$. Comprueba con lo que ve un observador inercial.
(d) **(3 pts)** El borde de la plataforma está a $R=3.00$ m. ¿Cuánto tarda el disco en llegar y qué ángulo $\varphi$ de la plataforma ha girado (visto desde ella)?
(e) **(2 pts)** ¿Cuáles son las fuerzas ficticias sobre el disco justo al soltarlo? ¿Hacia dónde se desvía después, visto desde la plataforma?

<details>
<summary>Pista</summary>

El lagrangiano en el marco rotante, con $V=0$, es $L=\frac12m\left[\dot r^2+r^2(\dot\varphi+\omega)^2\right]$ (la velocidad inercial es $\mathbf v'+\boldsymbol\omega\times\mathbf r$). Es cíclico en $\varphi$ y no depende de $t$, así que $p_\varphi$ y $H$ son constantes. En (c), usa $w=r^2$ para que la ecuación quede lineal.

</details>

<details>
<summary>Solución</summary>

(a) $L=\frac12m\left[\dot r^2+r^2(\dot\varphi+\omega)^2\right]$. Los momentos son $p_r=m\dot r$ y $p_\varphi=mr^2(\dot\varphi+\omega)$ (es el momento angular **inercial**). El hamiltoniano es
$$H=\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}-\omega p_\varphi=\tfrac12m\dot r^2+\tfrac12mr^2\dot\varphi^2-\tfrac12m\omega^2r^2=T_2-T_0.$$
$L$ no depende de $\varphi$ ni de $t$: se conservan $p_\varphi$ y $H$. $H$ **no** es la energía en el marco (esta sería $T_2+T_0$, que no se conserva); es la "energía de Jacobi".

(b) En el instante inicial $\dot r=0$ y $\dot\varphi=0$ (en reposo respecto de la plataforma): $p_\varphi=m\omega r_0^2$ y $H=\frac{p_\varphi^2}{2mr_0^2}-\omega p_\varphi=\frac12m\omega^2r_0^2-m\omega^2r_0^2=-\frac12m\omega^2r_0^2$. Entonces
$$\tfrac12m\dot r^2=H-\frac{p_\varphi^2}{2mr^2}+\omega p_\varphi=-\tfrac12m\omega^2r_0^2-\frac{m\omega^2r_0^4}{2r^2}+m\omega^2r_0^2\ \Rightarrow\ \dot r^2=\omega^2r_0^2\left(1-\frac{r_0^2}{r^2}\right).$$

(c) Con $w=r^2$: $\dot w^2=4r^2\dot r^2=4\omega^2r_0^2(w-r_0^2)$, o sea $\frac{\dot w}{2\sqrt{w-r_0^2}}=\omega r_0$ y $\sqrt{w-r_0^2}=\omega r_0t$:
$$r(t)=r_0\sqrt{1+\omega^2t^2}.$$
El observador inercial ve que el disco, soltado con velocidad $\omega r_0$ tangente, sigue una **recta** a rapidez constante $\omega r_0$ a distancia perpendicular $r_0$ del eje: $r^2=r_0^2+(\omega r_0t)^2$ ✓. La ecuación angular da $\dot\varphi=\frac{p_\varphi}{mr^2}-\omega=\omega\left(\frac1{1+\omega^2t^2}-1\right)$ y $\varphi(t)=-\left(\omega t-\arctan\omega t\right)$ (el ángulo inercial es $\arctan\omega t$, y la plataforma gira $\omega t$).

(d) $r=R$: $t=\frac1\omega\sqrt{\frac{R^2}{r_0^2}-1}=\sqrt{8}=2.83$ s. El ángulo: $\varphi=-(2.83-\arctan2.83)=-(2.828-1.231)=-1.597$ rad $=-91.5^\circ$: visto desde la plataforma, el disco se desvía unos $91.5^\circ$ **hacia atrás** (sentido contrario a la rotación) mientras sale. En ese instante, $\dot r=\omega r_0\sqrt{1-r_0^2/R^2}=0.943$ m/s y $R\dot\varphi=-\omega\frac{R^2-r_0^2}R=-2.667$ m/s, con rapidez en la plataforma $\omega\sqrt{R^2-r_0^2}=2.83$ m/s (se verificó integrando las ecuaciones de movimiento en el marco rotante).

(e) Al soltarlo, $\mathbf v'=0$: la fuerza de Coriolis $-2m\boldsymbol\omega\times\mathbf v'$ es nula y solo actúa la **centrífuga**, $m\omega^2r_0$ radial hacia afuera (la de Euler es nula porque $\dot{\boldsymbol\omega}=0$). Cuando el disco sale con $\mathbf v'=\dot r\,\hat{\mathbf r}$, aparece Coriolis: $-2m\omega\dot r\,\hat{\mathbf z}\times\hat{\mathbf r}=-2m\omega\dot r\,\hat{\boldsymbol\varphi}$, que apunta **contra** el sentido de giro (a la derecha de la velocidad). Por eso el disco se desvía hacia atrás. Energía en el marco: $\frac12m|\mathbf v'|^2=\frac12m\omega^2(r^2-r_0^2)$ crece porque la centrífuga hace trabajo positivo mientras el disco sale.

*Unidad:* [U14](u14-sistemas-rotantes.ipynb).

</details>

**Problema 4 (20 pts).** *Placa girando sobre una diagonal.* Una placa rectangular delgada y homogénea, de masa $M=3.00$ kg y lados $a=0.400$ m (a lo largo de $x$) y $b=0.300$ m (a lo largo de $y$), está montada en cojinetes sin fricción en dos esquinas opuestas, de modo que gira alrededor de su **diagonal**, que pasa por su centro. Gira con $\omega=50.0$ rad/s constante. Desprecia el peso.

(a) **(4 pts)** Con origen en el centro y ejes $x,y$ paralelos a los lados y $z$ normal a la placa, halla por integración el tensor de inercia. ¿Son principales esos ejes?
(b) **(5 pts)** Halla $\boldsymbol\omega$, $\mathbf L$ en esos ejes, el ángulo entre $\mathbf L$ y $\boldsymbol\omega$ y la energía cinética.
(c) **(6 pts)** ¿Qué torque ejercen los cojinetes? ¿Qué fuerza hace cada cojinete?
(d) **(5 pts)** Si en cambio se lanza la placa libre girando alrededor de su eje $y$ con $\omega=10.0$ rad/s y una perturbación pequeña, ¿con qué tasa crece la perturbación? ¿Y qué frecuencia tiene la perturbación si gira sobre $z$ (la normal)?

<details>
<summary>Pista</summary>

En (c), el torque de los cojinetes es el que mantiene $\mathbf L$ girando con la placa: $\mathbf N=\boldsymbol\omega\times\mathbf L$ (en un instante dado, $\dot{\mathbf L}_{\rm cuerpo}=0$ porque $\boldsymbol\omega$ es constante en el cuerpo). Las dos fuerzas son iguales y opuestas, perpendiculares a la diagonal, en las esquinas separadas $d=\sqrt{a^2+b^2}$.

</details>

<details>
<summary>Solución</summary>

(a) Con $dm=\frac M{ab}\,dx\,dy$:
$$I_{xx}=\int y^2dm=\frac{Mb^2}{12}=0.0225,\quad I_{yy}=\int x^2dm=\frac{Ma^2}{12}=0.0400,\quad I_{zz}=I_{xx}+I_{yy}=\frac{M(a^2+b^2)}{12}=0.0625\ \text{kg m}^2,$$
y $I_{xy}=-\int xy\,dm=0$ (por simetría, el integrando es impar). Los ejes $x,y,z$ son **principales** (las simetrías de reflexión lo garantizan) y $I_{zz}=I_{xx}+I_{yy}$ por ser una lámina plana (igualdad en la desigualdad triangular).

(b) La diagonal tiene dirección $\hat{\mathbf n}=\frac{(a,b,0)}d=(0.8,0.6,0)$ con $d=0.500$ m: $\boldsymbol\omega=50(0.8,0.6,0)=(40,30,0)$ rad/s. Entonces $\mathbf L=I\boldsymbol\omega=(I_{xx}\omega_x,I_{yy}\omega_y,0)=(0.900,\ 1.200,\ 0)$ kg m²/s, que **no** es paralelo a $\boldsymbol\omega$ ($\boldsymbol\omega$ no es un eje principal):
$$\cos\gamma=\frac{\mathbf L\cdot\boldsymbol\omega}{L\omega}=\frac{72}{1.5\cdot50}=0.96\ \Rightarrow\ \gamma=16.3^\circ.$$
$T=\frac12\boldsymbol\omega\cdot\mathbf L=\frac12(40\cdot0.9+30\cdot1.2)=36.0$ J.

(c) $\mathbf N=\boldsymbol\omega\times\mathbf L=\hat{\mathbf z}\left(\omega_xL_y-\omega_yL_x\right)=\hat{\mathbf z}(40\cdot1.2-30\cdot0.9)=21.0\ \hat{\mathbf z}$ N m. En símbolos:
$$N=\omega^2\,\frac{M(a^2-b^2)\,ab}{12\,(a^2+b^2)}.$$
Es nula si $a=b$ (entonces la diagonal es un eje principal). Es un torque normal a la placa (a lo largo de $z$ del cuerpo), de $21.0$ N m, que **gira con la placa**. Lo hacen dos fuerzas iguales y opuestas, perpendiculares a la diagonal y contenidas en el plano de la placa, en las dos esquinas separadas $d=0.500$ m:
$$F=\frac Nd=\frac{21.0}{0.500}=42.0\ \text{N}.$$
Esa es la carga alternante que siente cada cojinete por una placa mal alineada con el eje (balanceo dinámico).

(d) Los momentos son $I_1=I_{xx}=0.0225<I_2=I_{yy}=0.0400<I_3=I_{zz}=0.0625$: el eje $y$ es el **intermedio**. La tasa es
$$\lambda=\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}\,\omega=\sqrt{\frac{0.0225\cdot0.0175}{0.0225\cdot0.0625}}\,(10.0)=\sqrt{0.28}\,(10.0)=5.29\ \text{s}^{-1},$$
así que la perturbación se multiplica por $e$ cada $0.19$ s y casi por $10^3$ en $1.3$ s (se verificó integrando las ecuaciones de Euler: $5.2915$ s$^{-1}$). Alrededor del eje $z$ (momento máximo) el movimiento es estable, con frecuencia de perturbación
$$\Omega=\sqrt{\frac{(I_3-I_1)(I_3-I_2)}{I_1I_2}}\,\omega_3=\sqrt{\frac{0.0400\cdot0.0225}{0.0225\cdot0.0400}}\,\omega_3=\omega_3,$$
exactamente igual a la velocidad de giro, porque en una lámina plana $I_3=I_1+I_2$. Es la misma coincidencia del disco delgado de la [U15](u15-cuerpo-rigido.ipynb) ($\Omega_b=\omega_3$): el bamboleo da una vuelta por cada vuelta de la placa.

*Unidad:* [U15](u15-cuerpo-rigido.ipynb).

</details>

**Problema 5 (20 pts).** *Trompo pesado.* Un trompo simétrico tiene masa $M=0.200$ kg, su centro de masa está a $\ell=0.0400$ m del punto fijo de apoyo, y sus momentos de inercia respecto del apoyo son $I_1=3.00\times10^{-4}$ kg m$^2$ (ejes perpendiculares al de simetría) e $I_3=1.00\times10^{-4}$ kg m$^2$ (eje de simetría). Usa los ángulos de Euler $(\phi,\theta,\psi)$ con $\theta$ medido desde la vertical hacia arriba, $g=9.81$ m/s$^2$ y $\omega_3=\dot\phi\cos\theta+\dot\psi$ para la componente del espín.

(a) **(4 pts)** Escribe el lagrangiano y las tres cantidades conservadas, indicando qué coordenada cíclica produce cada una.
(b) **(4 pts)** Con la cúbica o el potencial efectivo, deduce la condición de "trompo dormido" ($\theta=0$ estable) y evalúa el espín mínimo para este trompo.
(c) **(6 pts)** El trompo gira con $\omega_3=200$ rad/s y se mantiene en $\theta_0=60^\circ$ con precesión estacionaria. Halla las dos velocidades de precesión posibles y compara la lenta con la aproximación del giróscopo.
(d) **(6 pts)** Halla la frecuencia de las pequeñas oscilaciones en $\theta$ (nutación) alrededor de la precesión lenta, exacta y aproximada $I_3\omega_3/I_1$. ¿Cuántas nutaciones ocurren por revolución de precesión?

<details>
<summary>Pista</summary>

$U_{\rm ef}(\theta)=\frac{(p_\phi-p_\psi\cos\theta)^2}{2I_1\sin^2\theta}+Mg\ell\cos\theta$ y $E'=\frac12I_1\dot\theta^2+U_{\rm ef}$. La precesión estacionaria cumple $I_1\cos\theta_0\,\dot\phi^2-I_3\omega_3\dot\phi+Mg\ell=0$. Para (d), $\omega_{\rm nut}^2=U_{\rm ef}''(\theta_0)/I_1$ con $p_\phi$ y $p_\psi$ fijados por la precesión estacionaria.

</details>

<details>
<summary>Solución</summary>

(a) $L=\frac12I_1\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\frac12I_3\left(\dot\phi\cos\theta+\dot\psi\right)^2-Mg\ell\cos\theta$. Las coordenadas $\phi$ y $\psi$ son cíclicas: se conservan $p_\phi=I_1\dot\phi\sin^2\theta+I_3\omega_3\cos\theta=L_Z$ (simetría de rotación alrededor de la vertical) y $p_\psi=I_3\omega_3$ (simetría de rotación alrededor del eje del trompo; $\omega_3$ es constante). $L$ no depende de $t$: se conserva $E'=\frac12I_1\dot\theta^2+U_{\rm ef}(\theta)$.

(b) Cerca de $\theta=0$ el trompo dormido tiene $p_\phi=p_\psi=I_3\omega_3$ (en $\theta=0$) y $U_{\rm ef}\approx\frac{I_3^2\omega_3^2}{8I_1}\theta^2+Mg\ell\left(1-\frac{\theta^2}2\right)$. Es un mínimo si
$$\omega_3^2>\frac{4I_1Mg\ell}{I_3^2}\ \Rightarrow\ \omega_3>\frac{2\sqrt{I_1Mg\ell}}{I_3}=\frac{2\sqrt{(3.00\times10^{-4})(0.0785)}}{1.00\times10^{-4}}=97.0\ \text{rad/s}.$$
($Mg\ell=0.2\cdot9.81\cdot0.04=0.0785$ J.) Con $\omega_3=200$ rad/s el trompo dormido sería estable: lo que sigue es un trompo ya inclinado.

(c) La precesión estacionaria es la raíz de $A\dot\phi^2-B\dot\phi+C=0$ con $A=I_1\cos60^\circ=1.50\times10^{-4}$, $B=I_3\omega_3=2.00\times10^{-2}$ y $C=Mg\ell=0.0785$:
$$\dot\phi=\frac{B\pm\sqrt{B^2-4AC}}{2A}=\frac{0.0200\pm\sqrt{4.00\times10^{-4}-4.71\times10^{-5}}}{3.00\times10^{-4}}=\begin{cases}4.05\ \text{rad/s (lenta)}\\129.3\ \text{rad/s (rápida)}\end{cases}$$
La aproximación del giróscopo, $\dot\phi\approx\frac{Mg\ell}{I_3\omega_3}=3.92$ rad/s, difiere $3\,\%$ de la raíz lenta (la diferencia viene del término $I_1\cos\theta\,\dot\phi^2$). La precesión lenta tarda $2\pi/4.05=1.55$ s por vuelta; la rápida casi no se usa en la práctica.

(d) Con $p_\phi=I_1\dot\phi\sin^2\theta_0+I_3\omega_3\cos\theta_0$ evaluado para $\dot\phi=4.05$ rad/s y $p_\psi=I_3\omega_3=0.0200$ J s, se tiene $U_{\rm ef}'(\theta_0)=0$ (equilibrio) y $U_{\rm ef}''(\theta_0)=1.180$ J, de modo que
$$\omega_{\rm nut}=\sqrt{\frac{U_{\rm ef}''}{I_1}}=62.7\ \text{rad/s}\quad(\text{aprox. }I_3\omega_3/I_1=66.7\ \text{rad/s}).$$
La aproximación tiene un error de $6\,\%$. Se verificó integrando la ecuación de $\theta$: $62.72$ rad/s. El período de nutación es $2\pi/62.7=0.100$ s; por cada vuelta de precesión (1.55 s) hay $\approx15.5$ nutaciones: es un temblor fino superpuesto a la precesión lenta. En la precesión rápida la nutación sería de $128.3$ rad/s.

*Unidad:* [U16](u16-trompo.ipynb); la aproximación del giróscopo es la de la [U15](u15-cuerpo-rigido.ipynb) y la [U16](u16-trompo.ipynb).

</details>
