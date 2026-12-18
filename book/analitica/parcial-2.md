# Parcial 2 · Capítulo 2: método variacional (U07-U10)

Simulacro de parcial de la UNAL. Hazlo **con reloj** (110 minutos, calculadora sí, Python no), con el [formulario](formulario.md) a la mano y sin mirar las
soluciones hasta terminar. Cada problema mezcla **planteamiento** (escribir el funcional o el hamiltoniano y decir qué se conserva) y **resolución** (integrar, comprobar
y dar números). Las soluciones están plegadas debajo de cada problema. Todos los datos son inventados para el ejercicio. Hay un cronómetro opcional (puedes cambiar su duración) para saber si vas justo, sobrado o corto.

<div class="cronometro" data-minutos="110" data-titulo="Parcial 2" data-id="analitica-p2"></div>

| Problema | Tema | Unidades | Puntos |
|---|---|---|---|
| 1 | Extremal con peso $x^2$: ecuación de Euler, mínimo y condición de frontera natural | U07 | 20 |
| 2 | Geodésicas de un cono: Beltrami, solución cerrada y comparación con otras rutas | U07, U08 | 25 |
| 3 | Cuenta en un alambre parabólico que gira: hamiltoniano, $H\neq E$ y bifurcación | U09, U10 | 30 |
| 4 | Oscilador con lagrangiano que depende de $t$: Legendre, Hamilton y área de fases | U09, U10 | 25 |
| | **Total** | | **100** |

**Cómo leer el resultado** (la nota de la UNAL es $\text{puntos}/20$). Con $70$ o más, el capítulo está listo. Entre $50$ y $70$, repasa las unidades de los problemas que
fallaste (cada solución las nombra). Con menos de $50$, vuelve a las unidades y repite sus ejercicios ★★. Si vas corto de tiempo, prioriza los problemas 2 y 3.

---

**Problema 1 (20 pts).** *Un funcional con peso.* Considera
$$J[y]=\int_1^2\left(x^2y'^2+2y^2\right)dx$$
entre las funciones $y(x)$ con $y(1)=0$ y $y(2)=3$.

(a) **(4 pts)** Escribe la ecuación de Euler del funcional.
(b) **(5 pts)** Resuélvela (es de Cauchy-Euler: prueba $y=x^m$) e impón las condiciones de frontera.
(c) **(4 pts)** Muestra que la extremal es un **mínimo**: usa Legendre, y además calcula exactamente $J[y+\eta]-J[y]$ para una variación $\eta$ con $\eta(1)=\eta(2)=0$.
(d) **(4 pts)** Halla $J_{\min}$. Compáralo con el de la recta de prueba $y=3(x-1)$.
(e) **(3 pts)** Ahora $y(1)=1$ y el extremo $y(2)$ queda **libre**. Deduce la condición de frontera natural, halla la extremal y su valor $J$.

<details>
<summary>Pista</summary>

En (d), una vez que $y$ cumple la ecuación de Euler, integrar por partes da $J=\left[x^2yy'\right]_1^2$. En (e), la variación del funcional deja el término de borde $\left[\frac{\partial f}{\partial y'}\eta\right]_1^2$, y $\eta(2)$ ya no es cero.

</details>

<details>
<summary>Solución</summary>

(a) Con $f=x^2y'^2+2y^2$: $f_y=4y$, $f_{y'}=2x^2y'$. La ecuación de Euler $f_y-\frac d{dx}f_{y'}=0$ da $4y-2(x^2y')'=0$, o sea
$$x^2y''+2xy'-2y=0.$$

(b) Con $y=x^m$: $m(m-1)+2m-2=m^2+m-2=(m+2)(m-1)=0$, así que $y=Ax+\dfrac B{x^2}$. Condiciones: $y(1)=A+B=0$ y $y(2)=2A+\frac B4=3$. Entonces $B=-A$ y $\frac74A=3$:
$$y(x)=\frac{12}7\left(x-\frac1{x^2}\right).$$

(c) $f_{y'y'}=2x^2>0$ en $[1,2]$: se cumple Legendre. De hecho, como $f$ es **cuadrática** en $(y,y')$, la expansión es exacta: con $\eta(1)=\eta(2)=0$,
$$J[y+\eta]-J[y]=\int_1^2\left(2x^2y'\eta'+4y\eta\right)dx+\int_1^2\left(x^2\eta'^2+2\eta^2\right)dx.$$
El primer término es $\delta J=0$ (por la ecuación de Euler y $\eta=0$ en los extremos) y el segundo es positivo salvo que $\eta\equiv0$. Entonces $J[y+\eta]>J[y]$: es un **mínimo global**.

(d) $J_{\min}=\left[x^2yy'\right]_1^2$, porque $\int(x^2y'^2+2y^2)\,dx=\left[x^2yy'\right]-\int y\left[(x^2y')'-2y\right]dx$ y el corchete se anula. Con $y(1)=0$, $y(2)=3$ y $y'(x)=\frac{12}7\left(1+\frac2{x^3}\right)$, $y'(2)=\frac{12}7\cdot\frac54=\frac{15}7$:
$$J_{\min}=4\cdot3\cdot\frac{15}7=\frac{180}7\approx25.71.$$
Para $y=3(x-1)$: $J=\int_1^2\left(9x^2+18(x-1)^2\right)dx=21+6=27>25.71$ ✓ (es mayor, como debe ser para un mínimo).

(e) Con $\eta(1)=0$ y $\eta(2)$ arbitrario, $\delta J=\int(\dots)\eta\,dx+\left[2x^2y'\eta\right]_1^2$; el término de borde en $x=2$ debe anularse: $f_{y'}(2)=8y'(2)=0$, esto es
$$y'(2)=0\quad(\text{condición natural}).$$
Con $y=Ax+Bx^{-2}$: $y(1)=A+B=1$ y $y'(2)=A-\frac B4=0$, de donde $B=4A$, $A=\frac15$, $B=\frac45$:
$$y(x)=\frac x5+\frac4{5x^2},\qquad J=\left[x^2yy'\right]_1^2=4\cdot y(2)\cdot0-1\cdot1\cdot y'(1)=-y'(1)=\frac75=1.4.$$
(Con $y'(1)=\frac15-\frac85=-\frac75$.) Sin la condición en $x=2$ el funcional baja de $25.71$ a $1.4$: soltar un extremo siempre puede reducir el mínimo.

*Unidad:* [U07](u07-calculo-variacional.ipynb).

</details>

**Problema 2 (25 pts).** *Geodésicas de un cono.* Un cono de semiángulo $\alpha$ tiene $s$ como distancia al vértice **sobre la superficie** (la generatriz) y $\varphi$ como ángulo alrededor del eje. Un elemento de longitud sobre él es
$$d\ell^2=ds^2+s^2\sin^2\alpha\,d\varphi^2.$$

(a) **(4 pts)** Escribe la longitud de una curva $s(\varphi)$ como un funcional $J[s]=\int f(s,s')\,d\varphi$.
(b) **(7 pts)** ¿Qué primera integral tiene la ecuación de Euler? Úsala para hallar $s(\varphi)$ y muestra que es $s(\varphi)=\dfrac{s_m}{\cos\left[\sin\alpha\,(\varphi-\varphi_0)\right]}$, con $s_m$ el punto más cercano al vértice.
(c) **(6 pts)** Dos puntos están a la misma distancia $s_0$ del vértice y a un ángulo $\Delta\varphi$ de diferencia. Halla $s_m$ y la longitud de la geodésica en función de $s_0$, $\alpha$ y $\Delta\varphi$.
(d) **(5 pts)** Para $\alpha=30^\circ$, $s_0=0.80$ m y $\Delta\varphi=\pi$ (puntos diametralmente opuestos): longitud de la geodésica, $s_m$, y comparación con el arco del círculo $s=s_0$ y con el camino por el vértice.
(e) **(3 pts)** Interpreta el resultado "desenrollando" el cono. ¿Hasta qué $\Delta\varphi$ vale la fórmula?

<details>
<summary>Pista</summary>

En (b), $f$ no depende de $\varphi$, así que $f-s'f_{s'}$ es constante (Beltrami). Evalúa la constante en el punto $s=s_m$, donde $s'=0$, y despeja $d\varphi/ds$; la integral resultante es de la forma $\int\frac{ds}{s\sqrt{s^2/s_m^2-1}}=\arccos\frac{s_m}s$.

</details>

<details>
<summary>Solución</summary>

(a) Con $\varphi$ como variable independiente: $J[s]=\int\sqrt{s'^2+s^2\sin^2\alpha}\;d\varphi$, o sea $f=\sqrt{s'^2+\sigma^2s^2}$ con $\sigma=\sin\alpha$.

(b) $f$ no depende explícitamente de $\varphi$, así que $f-s'f_{s'}=C$:
$$\sqrt{s'^2+\sigma^2s^2}-\frac{s'^2}{\sqrt{s'^2+\sigma^2s^2}}=\frac{\sigma^2s^2}{\sqrt{s'^2+\sigma^2s^2}}=C.$$
En el punto más cercano al vértice, $s=s_m$ y $s'=0$: $C=\sigma s_m$. Despejando, $s'^2+\sigma^2s^2=\frac{\sigma^2s^4}{s_m^2}$, o sea $s'^2=\sigma^2s^2\left(\frac{s^2}{s_m^2}-1\right)$ y
$$\sigma\,d\varphi=\frac{ds}{s\sqrt{s^2/s_m^2-1}}\ \Rightarrow\ \sigma(\varphi-\varphi_0)=\arccos\frac{s_m}s\ \Rightarrow\ s(\varphi)=\frac{s_m}{\cos\left[\sin\alpha\,(\varphi-\varphi_0)\right]}.$$
(Se comprobó con la ecuación de Euler: la residual es cero.)

(c) Por simetría, $\varphi_0$ está en el medio: los puntos están en $\varphi=\varphi_0\pm\frac{\Delta\varphi}2$ con $s=s_0$:
$$s_0=\frac{s_m}{\cos\left(\sin\alpha\,\Delta\varphi/2\right)}\ \Rightarrow\ s_m=s_0\cos\left(\frac{\Delta\varphi\sin\alpha}2\right).$$
Sobre la extremal, $f=\frac{\sigma^2s^2}{C}=\frac{\sigma s^2}{s_m}$, y con $\psi'=\sigma(\varphi-\varphi_0)$, $\psi=\Delta\varphi\sin\alpha$:
$$\ell=\int f\,d\varphi=\sigma s_m\int\sec^2\psi'\,d\varphi=s_m\Big[\tan\psi'\Big]_{-\psi/2}^{\psi/2}=2s_m\tan\frac\psi2=2s_0\sin\frac\psi2.$$

(d) $\sin\alpha=\frac12$ y $\frac{\Delta\varphi\sin\alpha}2=\frac\pi4$: $s_m=0.80\cos\frac\pi4=0.566$ m y $\ell=2(0.80)\sin\frac\pi4=1.131$ m. Comparación: el arco del círculo $s=s_0$ mide $s_0\sin\alpha\,\Delta\varphi=0.80\cdot\frac12\cdot\pi=1.257$ m (un $11\,\%$ más largo) y el camino por el vértice, $2s_0=1.600$ m ($41\,\%$ más largo). Se verificó integrando $\int\sqrt{s'^2+\sigma^2s^2}\,d\varphi$ numéricamente: da $1.1314$ m.

(e) El cono se corta a lo largo de una generatriz y se extiende: queda un sector plano de ángulo $2\pi\sin\alpha$, y los dos puntos quedan a distancia $s_0$ del vértice con ángulo $\psi=\Delta\varphi\sin\alpha$ entre ellos. En el plano la geodésica es la **recta** entre ambos, de longitud $2s_0\sin\frac\psi2$ ✓, y $s=\frac{s_m}{\cos(\psi')}$ es la ecuación polar de una recta a distancia $s_m$ del origen. La fórmula vale mientras $\psi=\Delta\varphi\sin\alpha<\pi$; si $\psi\ge\pi$ la recta pasaría por fuera del sector (ángulo mayor que $\pi$) y el camino más corto es por el vértice, con $\ell=2s_0$. Con $\alpha=90^\circ$ (plano) se recupera $\ell=2s_0\sin\frac{\Delta\varphi}2$, la cuerda del plano.

> **Nota (Integral):** el funcional de esta página es la longitud de arco de la [U3B de Integral](../integral/u3b-arco-masa-trabajo-edo.ipynb) escrita en coordenadas del cono.

*Unidades:* [U07](u07-calculo-variacional.ipynb), [U08](u08-problemas-variacionales.ipynb).

</details>

**Problema 3 (30 pts).** *Cuenta en un alambre parabólico que gira.* Una cuenta de masa $m$ se desliza sin fricción por un alambre con forma de parábola $z=a\rho^2$ (con $z$ vertical y $\rho$ la distancia al eje), que gira alrededor del eje $z$ con velocidad angular **constante** $\omega$. Hay gravedad $g$.

(a) **(5 pts)** Escribe el lagrangiano en la coordenada $\rho$. ¿La ligadura es esclerónoma o reónoma? ¿Cuántos grados de libertad tiene la cuenta?
(b) **(6 pts)** Halla $p_\rho$ y el hamiltoniano $H(\rho,p)$. Compara $H$ con la energía $E=T+V$: ¿cuál es su diferencia? ¿Cuál de los dos se conserva?
(c) **(7 pts)** Escribe las ecuaciones de Hamilton. Halla los equilibrios y su estabilidad según $\omega$. Da la frecuencia de las pequeñas oscilaciones para $a=2.5$ m$^{-1}$ y $\omega=4.0$ rad/s.
(d) **(6 pts)** Muestra que para un valor crítico $\omega_c$ **todos los puntos** del alambre en reposo son equilibrios. Interprétalo físicamente (¿qué forma tiene el agua en un balde que gira?).
(e) **(6 pts)** Describe el retrato de fases para $\omega<\omega_c$ y para $\omega>\omega_c$ (curvas de nivel de $H$, tipo de punto fijo en el origen). Para $\omega=8.0$ rad/s, ¿con qué rapidez crece una perturbación pequeña?

<details>
<summary>Pista</summary>

En (a), sobre el alambre $z=a\rho^2$ y $\dot z=2a\rho\dot\rho$; la velocidad tiene la parte en el plano del alambre, $\dot\rho^2+\dot z^2$, y la tangencial, $\rho\omega$. En (b), $E-H=2T_0$, con $T_0$ el término de $T$ sin velocidades generalizadas.

</details>

<details>
<summary>Solución</summary>

(a) La posición es $\mathbf r=(\rho\cos\omega t,\rho\sin\omega t,a\rho^2)$: depende de $t$ explícitamente, así que la ligadura es **reónoma**. Es $1$ grado de libertad ($\rho$). Con $v^2=\dot\rho^2(1+4a^2\rho^2)+\rho^2\omega^2$:
$$L=\tfrac12m\left[(1+4a^2\rho^2)\dot\rho^2+\omega^2\rho^2\right]-mga\rho^2.$$

(b) $p=\frac{\partial L}{\partial\dot\rho}=m(1+4a^2\rho^2)\dot\rho$, y
$$H=p\dot\rho-L=\frac{p^2}{2m(1+4a^2\rho^2)}+mga\rho^2-\tfrac12m\omega^2\rho^2=T_2-T_0+V.$$
La energía es $E=T_2+T_0+V$, así que $E-H=2T_0=m\omega^2\rho^2$: **no** son iguales (la ligadura es reónoma). $L$ no depende de $t$, así que $H$ **se conserva**. La energía no: $\frac{dE}{dt}=\frac d{dt}\left(m\omega^2\rho^2\right)=2m\omega^2\rho\dot\rho$ (el alambre, al girar, hace trabajo sobre la cuenta a través de la normal).

(c) $\dot\rho=\dfrac p{m(1+4a^2\rho^2)}$ y
$$\dot p=-\frac{\partial H}{\partial\rho}=\frac{4a^2\rho\,p^2}{m(1+4a^2\rho^2)^2}-2mga\rho+m\omega^2\rho.$$
Equilibrio: $\dot\rho=0\Rightarrow p=0$, y entonces $\dot p=m\rho(\omega^2-2ga)=0$. Para $\omega^2\ne2ga$ el **único** equilibrio es $\rho=0$. Cerca de él, $H\approx\frac{p^2}{2m}+\frac12m(2ga-\omega^2)\rho^2$: es un mínimo (centro, **estable**) si $\omega<\omega_c=\sqrt{2ga}$ con
$$\omega_0^2=2ga-\omega^2,$$
y un punto de silla (**inestable**) si $\omega>\omega_c$. Con $a=2.5$ m$^{-1}$: $\omega_c=\sqrt{2(9.81)(2.5)}=7.00$ rad/s y para $\omega=4.0$ rad/s, $\omega_0=\sqrt{49.05-16.0}=5.75$ rad/s (período $1.093$ s; se verificó integrando la ecuación completa).

(d) Con $\omega=\omega_c=\sqrt{2ga}$ el término $m\rho(\omega^2-2ga)$ desaparece y, con $p=0$, $\dot p=0$ para **todo** $\rho$: la cuenta se queda quieta donde la pongas. La fuerza centrífuga $m\omega^2\rho$ (horizontal) y la gravedad proyectada sobre el alambre son proporcionales a $\rho$ con la misma constante, y se cancelan en toda la parábola. Es la forma de la superficie del agua en un balde que gira: $z=\frac{\omega^2}{2g}\rho^2$, o sea $a=\frac{\omega^2}{2g}$ ✓. El líquido, en reposo respecto al balde, está en equilibrio en toda su superficie.

(e) $H$ se conserva, así que las trayectorias son las curvas de nivel $H=E_0$ en el plano $(\rho,p)$ (con $\rho\in\mathbb R$ si se piensa el alambre completo, simétrico respecto al eje). Si $\omega<\omega_c$, $V_{\rm ef}=m(ga-\frac12\omega^2)\rho^2$ es un pozo y $H\to\infty$ al alejarse: las curvas son **cerradas** alrededor del origen (centro). Si $\omega>\omega_c$, $V_{\rm ef}=-m(\frac12\omega^2-ga)\rho^2$ es una colina: el origen es un **punto de silla**, las curvas son hipérbolas y toda perturbación sale hacia afuera. Para $\omega=8.0$ rad/s: la tasa de crecimiento es $\lambda=\sqrt{\omega^2-2ga}=\sqrt{64.0-49.05}=3.87$ s$^{-1}$ (las perturbaciones crecen como $e^{\lambda t}$, y se duplican cada $0.18$ s). Atención: a diferencia del aro que gira de la [U03](u03-euler-lagrange.ipynb), aquí **no** aparece un nuevo equilibrio fuera del eje al pasar $\omega_c$, porque $V_{\rm ef}$ no tiene término cuártico (la parábola hace que ambos efectos crezcan igual con $\rho$): en $\omega_c$ la bifurcación es de golpe (todo el alambre) y no una horquilla.

*Unidades:* [U09](u09-hamilton-legendre.ipynb), [U10](u10-ecuaciones-hamilton.ipynb); el contraste con el aro está en la [U03](u03-euler-lagrange.ipynb).

</details>

**Problema 4 (25 pts).** *Un oscilador con lagrangiano que depende del tiempo.* Una masa $m$ con un resorte $k$ se describe con
$$L(x,\dot x,t)=e^{\gamma t}\left(\tfrac12m\dot x^2-\tfrac12kx^2\right),\qquad\gamma>0.$$

(a) **(4 pts)** Obtén la ecuación de Euler-Lagrange e identifícala. ¿Qué hace el factor $e^{\gamma t}$?
(b) **(5 pts)** Halla $p$ y el hamiltoniano $H(x,p,t)$. Escribe las ecuaciones de Hamilton y comprueba que dan la misma ecuación.
(c) **(5 pts)** Calcula $\frac{dH}{dt}$. ¿Se conserva $H$? Escribe $H$ en función de $x$, $\dot x$ y $t$, y relaciónalo con la energía mecánica $E_m=\frac12m\dot x^2+\frac12kx^2$.
(d) **(6 pts)** Comprueba que la divergencia del campo $(\dot x,\dot p)$ es cero (teorema de Liouville) y calcula cómo cambia con $t$ el área del retrato en $(x,p)$ y la del retrato físico $(x,m\dot x)$.
(e) **(5 pts)** Con $m=0.50$ kg, $k=8.0$ N/m y $\gamma=0.40$ s$^{-1}$, ¿cuánto vale la razón de áreas físicas entre $t=5$ s y $t=0$? ¿Cuánto decae la energía $E_m$ en promedio en ese tiempo?

<details>
<summary>Pista</summary>

En (a), $\frac{\partial L}{\partial x}=-e^{\gamma t}kx$ y $\frac{\partial L}{\partial\dot x}=e^{\gamma t}m\dot x$; al derivar respecto de $t$ aparece $\gamma e^{\gamma t}m\dot x$. En (d), la relación entre los dos retratos es $p=e^{\gamma t}\,m\dot x$.

</details>

<details>
<summary>Solución</summary>

(a) $\frac{d}{dt}\left(e^{\gamma t}m\dot x\right)+e^{\gamma t}kx=0\ \Rightarrow\ e^{\gamma t}\left(m\ddot x+\gamma m\dot x+kx\right)=0$, o sea
$$\ddot x+\gamma\dot x+\omega_0^2x=0,\qquad\omega_0^2=\frac km:$$
**el oscilador amortiguado** con $b=m\gamma$. El factor $e^{\gamma t}$ produce el amortiguamiento sin necesidad de una función de disipación: un lagrangiano que depende explícitamente del tiempo puede describir un sistema disipativo (así evitas la función de Rayleigh de la [U04](u04-multiplicadores-disipacion.ipynb)).

(b) $p=\frac{\partial L}{\partial\dot x}=e^{\gamma t}m\dot x$ y
$$H=p\dot x-L=\frac{e^{-\gamma t}p^2}{2m}+\frac12e^{\gamma t}kx^2.$$
Hamilton: $\dot x=\frac{\partial H}{\partial p}=\frac{e^{-\gamma t}p}m$ y $\dot p=-\frac{\partial H}{\partial x}=-e^{\gamma t}kx$. De la primera, $p=e^{\gamma t}m\dot x$; derivando, $\dot p=e^{\gamma t}m(\ddot x+\gamma\dot x)=-e^{\gamma t}kx$, que es la ecuación de (a) ✓.

(c) $\dfrac{dH}{dt}=\dfrac{\partial H}{\partial t}=-\gamma\frac{e^{-\gamma t}p^2}{2m}+\gamma\frac12e^{\gamma t}kx^2\neq0$: **no se conserva** (porque $\partial_tL\ne0$). En función de las variables físicas, $p=e^{\gamma t}m\dot x$ da
$$H=e^{\gamma t}\left(\tfrac12m\dot x^2+\tfrac12kx^2\right)=e^{\gamma t}E_m.$$
Es la energía mecánica **multiplicada por un factor que crece**. Como $E_m$ decae (sub-amortiguado, $E_m\sim e^{-\gamma t}$ en promedio), $H$ se mantiene aproximadamente constante en promedio; exactamente, $\frac{dE_m}{dt}=-m\gamma\dot x^2$, que es la potencia disipada por $b=m\gamma$.

(d) $\nabla\cdot(\dot x,\dot p)=\frac{\partial\dot x}{\partial x}+\frac{\partial\dot p}{\partial p}=\frac{\partial^2H}{\partial x\,\partial p}-\frac{\partial^2H}{\partial p\,\partial x}=0$: el flujo en $(x,p)$ **conserva el área** (Liouville), aunque el sistema sea disipativo. El retrato físico $(x,m\dot x)$ se relaciona con el canónico por $p=e^{\gamma t}\,m\dot x$, es decir, $m\dot x=e^{-\gamma t}p$: el área se **comprime** por el factor $e^{-\gamma t}$:
$$A_{\rm fis}(t)=e^{-\gamma t}A_{\rm can}=e^{-\gamma t}A_{\rm fis}(0).$$
Comprobación directa: para $\ddot x+\gamma\dot x+\omega_0^2x=0$, la matriz de evolución en $(x,\dot x)$ tiene determinante $e^{-\gamma t}$ (la traza del sistema es $-\gamma$); en $(x,p)$ el determinante es $e^{\gamma t}\cdot e^{-\gamma t}=1$ (se verificó numéricamente).

(e) $\frac{A_{\rm fis}(5)}{A_{\rm fis}(0)}=e^{-0.40\cdot5}=e^{-2}=0.135$. El área física es proporcional a (amplitud)$^2$ y a $E_m$, así que la energía cae al $13.5\,\%$ en promedio ($E_m\propto e^{-\gamma t}$, es decir, $\tau_E=1/\gamma=2.5$ s) y la amplitud, a $e^{-1}=36.8\,\%$ ($A\propto e^{-\gamma t/2}$). Consistencia con la [U10](u10-ecuaciones-hamilton.ipynb): allí, con $\ddot x+2\gamma'\dot x+\dots=0$, el área decae como $e^{-2\gamma't}$; aquí $\gamma=2\gamma'$.

*Unidades:* [U09](u09-hamilton-legendre.ipynb), [U10](u10-ecuaciones-hamilton.ipynb); la comparación con el amortiguamiento está en la [U04](u04-multiplicadores-disipacion.ipynb).

</details>
