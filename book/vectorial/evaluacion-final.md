# Evaluación final · Cálculo Vectorial

Simulacro en dos partes, como los parciales del semestre. Hazlo **con reloj, sin calculadora** y sin
mirar las soluciones hasta terminar cada parte. Las soluciones están plegadas debajo de cada problema. Cada parte trae un cronómetro opcional; puedes cambiar su duración para saber si vas justo, sobrado o corto.

- **Parte A** (unidades U01-U05: derivadas, extremos, integrales múltiples): 100 minutos, 50 puntos.
- **Parte B** (unidades U06-U10: campos, integrales de línea y de superficie, teoremas): 100 minutos,
  50 puntos.

**Cómo leer el resultado.** Si sacas 35 o más en una parte, esa parte está lista para el semestre.
Entre 25 y 35, repasa las unidades de los problemas que fallaste. Con menos de 25, vuelve a esas
unidades y repite sus ejercicios ★★. Si vas a ver E&M en paralelo, la Parte B es la que más importa
para las primeras semanas: los problemas B1, B4 y B6 son el "kit" que E&M da por sabido.

---

## Parte A · Derivadas, extremos e integrales múltiples (50 puntos)

<div class="cronometro" data-minutos="100" data-titulo="Parte A" data-id="vectorial-A"></div>


**A1 (8 pts).** (a) Muestra que $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y}{x^4+y^2}$ no existe.
(b) Con $f(x,y)=x\,e^{xy}$, calcula $f_x$, $f_y$ y comprueba que $f_{xy}=f_{yx}$.

<details>
<summary>Solución</summary>

(a) Por las rectas $y=mx$ el límite es $\lim\frac{mx^3}{x^4+m^2x^2}=\lim\frac{mx}{x^2+m^2}=0$, pero por las
parábolas $y=mx^2$ vale $\frac{mx^4}{x^4+m^2x^4}=\frac{m}{1+m^2}$, que depende de $m$ (por ejemplo $\frac12$ con
$m=1$). Dos caminos con límites distintos: no existe. (Moraleja: probar solo rectas no basta.)

(b) $f_x=e^{xy}+xy\,e^{xy}=e^{xy}(1+xy)$, $f_y=x^2e^{xy}$.
$f_{xy}=\partial_y[e^{xy}(1+xy)]=x\,e^{xy}(1+xy)+x\,e^{xy}=x\,e^{xy}(2+xy)$;
$f_{yx}=\partial_x[x^2e^{xy}]=2x\,e^{xy}+x^2y\,e^{xy}=x\,e^{xy}(2+xy)$ ✓.

*Unidad:* [U01](u01-derivadas-parciales.ipynb).

</details>

**A2 (8 pts).** La temperatura en una región es $T(x,y,z)=x^2+2y^2-z$.
(a) ¿A qué ritmo cambia en $P=(1,1,2)$ hacia el punto $Q=(2,3,4)$?
(b) ¿En qué dirección crece más rápido desde $P$, y a qué ritmo?
(c) Halla el plano tangente a la superficie isoterma que pasa por $P$.

<details>
<summary>Solución</summary>

$\nabla T=(2x,\ 4y,\ -1)=(2,4,-1)$ en $P$.
(a) $\overrightarrow{PQ}=(1,2,2)$, $\mathbf u=\frac13(1,2,2)$: $D_{\mathbf u}T=\frac13(2+8-2)=\frac83$.
(b) En la dirección de $(2,4,-1)$, a ritmo $|\nabla T|=\sqrt{21}\approx4.58$.
(c) La isoterma es $T=1$ y $\nabla T\perp$ isoterma: $2(x-1)+4(y-1)-(z-2)=0$, es decir $2x+4y-z=4$.

*Unidad:* [U02](u02-gradiente-cadena.ipynb).

</details>

**A3 (8 pts).** Si $z=f(x,y)$ con $x=r\cos\theta$, $y=r\sin\theta$, demuestra que
$\left(\dfrac{\partial z}{\partial r}\right)^2+\dfrac{1}{r^2}\left(\dfrac{\partial z}{\partial\theta}\right)^2=f_x^2+f_y^2$.
¿Qué dice esto del gradiente?

<details>
<summary>Solución</summary>

Regla de la cadena: $z_r=f_x\cos\theta+f_y\sin\theta$ y $z_\theta=-f_x\,r\sin\theta+f_y\,r\cos\theta$. Entonces
$z_r^2+\frac{z_\theta^2}{r^2}=(f_x\cos\theta+f_y\sin\theta)^2+(-f_x\sin\theta+f_y\cos\theta)^2=f_x^2+f_y^2$, porque los
términos cruzados se cancelan y $\cos^2+\sin^2=1$. Dice que $|\nabla f|$ no depende de las coordenadas: en
polares, $\nabla f=z_r\,\hat{\mathbf r}+\frac{1}{r}z_\theta\,\hat{\boldsymbol\theta}$.

*Unidad:* [U02](u02-gradiente-cadena.ipynb).

</details>

**A4 (10 pts).** (a) Halla y clasifica los puntos críticos de $f(x,y)=x^3-3x+y^2-2y$.
(b) Halla los valores máximo y mínimo de $g(x,y)=x+2y$ sobre la circunferencia $x^2+y^2=5$.

<details>
<summary>Solución</summary>

(a) $f_x=3x^2-3=0\Rightarrow x=\pm1$; $f_y=2y-2=0\Rightarrow y=1$. $f_{xx}=6x$, $f_{yy}=2$, $f_{xy}=0$, $D=12x$.
En $(1,1)$: $D=12>0$ y $f_{xx}=6>0$: **mínimo local**, $f=-3$. En $(-1,1)$: $D=-12<0$: **silla**, $f=1$.

(b) Lagrange: $(1,2)=\lambda(2x,2y)$, así que $y=2x$. Con $x^2+4x^2=5$: $x=\pm1$. En $(1,2)$, $g=5$
(**máximo**); en $(-1,-2)$, $g=-5$ (**mínimo**). Geométricamente: las rectas $x+2y=c$ tangentes al
círculo.

*Unidad:* [U03](u03-maximos-lagrange.ipynb).

</details>

**A5 (8 pts).** (a) Calcula $\displaystyle\int_0^1\!\int_{\sqrt y}^1\sqrt{1+x^3}\,dx\,dy$ invirtiendo el orden.
(b) Calcula $\displaystyle\iint_D(x^2+y^2)^{3/2}\,dA$, con $D$ la parte del anillo $1\le x^2+y^2\le4$ en el
primer cuadrante.

<details>
<summary>Solución</summary>

(a) La región es $0\le y\le1$, $\sqrt y\le x\le1$, es decir $0\le x\le1$, $0\le y\le x^2$:
$\int_0^1\!\int_0^{x^2}\sqrt{1+x^3}\,dy\,dx=\int_0^1x^2\sqrt{1+x^3}\,dx=\frac29(1+x^3)^{3/2}\Big|_0^1=\frac29(2\sqrt2-1)\approx0.406$.

(b) Polares: $\int_0^{\pi/2}\!\int_1^2r^3\cdot r\,dr\,d\theta=\frac\pi2\cdot\frac{32-1}{5}=\frac{31\pi}{10}$.

*Unidad:* [U04](u04-integrales-dobles.ipynb).

</details>

**A6 (8 pts).** Una semiesfera maciza $x^2+y^2+z^2\le a^2$, $z\ge0$, tiene densidad $\delta=\delta_0\,z/a$.
Halla su masa y la altura de su centro de masa.

<details>
<summary>Solución</summary>

En esféricas, $z=\rho\cos\phi$ y $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$, con $0\le\phi\le\pi/2$:
$M=\frac{\delta_0}{a}\int_0^{2\pi}\!\int_0^{\pi/2}\!\int_0^a\rho^3\cos\phi\sin\phi\,d\rho\,d\phi\,d\theta=\frac{\delta_0}{a}\cdot\frac{a^4}{4}\cdot\frac12\cdot2\pi=\frac{\pi\delta_0a^3}{4}$.

$\iiint z\,\delta\,dV=\frac{\delta_0}{a}\iiint z^2\,dV=\frac{\delta_0}{a}\cdot\frac{a^5}{5}\cdot\frac13\cdot2\pi=\frac{2\pi\delta_0a^4}{15}$, así que
$\bar z=\frac{2\pi\delta_0a^4/15}{\pi\delta_0a^3/4}=\frac{8a}{15}$. (Con densidad uniforme sería $\frac{3a}{8}$: más masa arriba
sube el centro.)

*Unidad:* [U05](u05-triples-cambio-variables.ipynb).

</details>

---

## Parte B · Campos, integrales de línea y de superficie, teoremas (50 puntos)

<div class="cronometro" data-minutos="100" data-titulo="Parte B" data-id="vectorial-B"></div>


**B1 (8 pts).** (a) Calcula $\int_C(x+y)\,ds$ sobre el segmento de $(0,0)$ a $(3,4)$.
(b) Calcula el trabajo de $\mathbf F=(y,\ x^2)$ a lo largo de la parábola $y=x^2$ de $(0,0)$ a $(1,1)$.

<details>
<summary>Solución</summary>

(a) $\mathbf r(t)=(3t,4t)$, $0\le t\le1$, $|\mathbf r'|=5$: $\int_0^1(7t)\cdot5\,dt=\frac{35}{2}$.
(b) $\mathbf r(t)=(t,t^2)$, $\mathbf r'=(1,2t)$, $\mathbf F=(t^2,t^2)$: $\int_0^1(t^2+2t^3)\,dt=\frac13+\frac12=\frac56$.

*Unidad:* [U06](u06-campos-integrales-linea.ipynb).

</details>

**B2 (8 pts).** Sea $\mathbf F=(2xy+z^2,\ x^2,\ 2xz)$. (a) Muestra que es conservativo y halla un potencial.
(b) Calcula $\int_C\mathbf F\cdot d\mathbf r$ para cualquier curva de $(1,0,1)$ a $(2,1,1)$.

<details>
<summary>Solución</summary>

(a) $\nabla\times\mathbf F=(0-0,\ 2z-2z,\ 2x-2x)=\mathbf 0$ en todo $\mathbb R^3$ (sin agujeros). Integrando:
$f=x^2y+xz^2$ (comprueba: $f_x=2xy+z^2$, $f_y=x^2$, $f_z=2xz$).
(b) $f(2,1,1)-f(1,0,1)=(4+2)-(0+1)=5$.

*Unidad:* [U06](u06-campos-integrales-linea.ipynb).

</details>

**B3 (8 pts).** Usa el teorema de Green para calcular $\oint_C y^2\,dx+3xy\,dy$, donde $C$ es el borde
de la región entre $y=x^2$ y $y=x$, recorrido en sentido antihorario.

<details>
<summary>Solución</summary>

$Q_x-P_y=3y-2y=y$. $\iint_Dy\,dA=\int_0^1\!\int_{x^2}^{x}y\,dy\,dx=\int_0^1\frac{x^2-x^4}{2}\,dx=\frac12\left(\frac13-\frac15\right)=\frac1{15}$.

*Unidad:* [U07](u07-green.ipynb).

</details>

**B4 (8 pts).** Sea $\mathbf F=(xyz,\ x^2,\ yz^2)$. (a) Calcula $\nabla\cdot\mathbf F$ y $\nabla\times\mathbf F$.
(b) ¿Existe un campo $\mathbf G$ con $\mathbf F=\nabla\times\mathbf G$? (c) ¿Es $\mathbf F$ conservativo?

<details>
<summary>Solución</summary>

(a) $\nabla\cdot\mathbf F=yz+0+2yz=3yz$. $\nabla\times\mathbf F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)=(z^2,\ xy,\ 2x-xz)$.
(b) No: todo rotacional tiene divergencia cero, y $3yz\neq0$.
(c) No: su rotacional no es cero.

*Unidad:* [U08](u08-divergencia-rotacional.ipynb).

</details>

**B5 (10 pts).** (a) Calcula el área de la parte de la esfera $x^2+y^2+z^2=4$ que está por encima del
plano $z=1$. (b) Calcula el flujo de $\mathbf F=(y,\ -x,\ z)$ hacia arriba a través del paraboloide
$z=4-x^2-y^2$, $z\ge0$.

<details>
<summary>Solución</summary>

(a) Con $dS=4\sin\phi\,d\phi\,d\theta$ y $z=2\cos\phi\ge1\iff\phi\le\pi/3$:
$A=\int_0^{2\pi}\!\int_0^{\pi/3}4\sin\phi\,d\phi\,d\theta=8\pi\left(1-\frac12\right)=4\pi$. (Arquímedes: $2\pi ah=2\pi\cdot2\cdot1$.)

(b) Gráfica con $f_x=-2x$, $f_y=-2y$: $-Pf_x-Qf_y+R=2xy-2xy+(4-x^2-y^2)$. En polares sobre $r\le2$:
$\int_0^{2\pi}\!\int_0^2(4-r^2)\,r\,dr\,d\theta=2\pi(8-4)=8\pi$.

*Unidad:* [U09](u09-integrales-superficie.ipynb).

</details>

**B6 (8 pts).** (a) Calcula el flujo de $\mathbf F=(x^3+y,\ y^3+z,\ z^3+x)$ hacia afuera de la esfera
unitaria. (b) Con el teorema de Stokes, calcula $\oint_C(-y^3\,dx+x^3\,dy+z\,dz)$, donde $C$ es la
circunferencia $x^2+y^2=1$, $z=2$, en sentido antihorario visto desde arriba.

<details>
<summary>Solución</summary>

(a) Divergencia: $\nabla\cdot\mathbf F=3(x^2+y^2+z^2)=3\rho^2$.
$\iiint3\rho^2\cdot\rho^2\sin\phi\,d\rho\,d\phi\,d\theta=3\cdot\frac15\cdot2\cdot2\pi=\frac{12\pi}{5}$.

(b) $\nabla\times\mathbf F=(0,\ 0,\ 3x^2+3y^2)$. Superficie: el disco $x^2+y^2\le1$ en $z=2$ con normal $\mathbf k$:
$\iint3r^2\cdot r\,dr\,d\theta=3\cdot\frac14\cdot2\pi=\frac{3\pi}{2}$. (Directo: $\int_0^{2\pi}(\sin^4t+\cos^4t)\,dt=\frac{3\pi}2$ ✓.)

*Unidad:* [U10](u10-stokes-gauss.ipynb).

</details>

---

## Problema extra (sin puntos): de la ley de Gauss al campo

Una esfera de radio $R$ tiene carga $Q$ distribuida uniformemente en su volumen. (a) Usa la simetría y
la ley de Gauss $\iint\mathbf E\cdot d\mathbf a=Q_{\text{enc}}/\varepsilon_0$ con una esfera de radio $r$ para hallar $\mathbf E$
dentro y fuera. (b) Comprueba que adentro se cumple $\nabla\cdot\mathbf E=\rho/\varepsilon_0$.

<details>
<summary>Solución</summary>

(a) Por simetría $\mathbf E=E(r)\,\hat{\mathbf r}$ y el flujo por la esfera de radio $r$ es $4\pi r^2E(r)$. Fuera
($r\ge R$): $Q_{\text{enc}}=Q$ y $E=\frac{Q}{4\pi\varepsilon_0r^2}$. Dentro: $Q_{\text{enc}}=Q\frac{r^3}{R^3}$ y
$E=\frac{Q\,r}{4\pi\varepsilon_0R^3}$, lineal en $r$.

(b) Adentro $\mathbf E=\frac{Q}{4\pi\varepsilon_0R^3}\mathbf r$ y $\nabla\cdot\mathbf r=3$:
$\nabla\cdot\mathbf E=\frac{3Q}{4\pi\varepsilon_0R^3}=\frac{1}{\varepsilon_0}\cdot\frac{Q}{\frac43\pi R^3}=\frac{\rho}{\varepsilon_0}$ ✓.

*Unidades:* [U08](u08-divergencia-rotacional.ipynb), [U10](u10-stokes-gauss.ipynb); en E&M,
[U02: ley de Gauss](../em/u02-gauss.ipynb).

</details>
