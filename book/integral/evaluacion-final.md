# Evaluación final · Cálculo Integral

Simulacro en dos partes, como los parciales del semestre. Hazlo **con reloj, sin calculadora**
(salvo donde se indica) y sin mirar las soluciones hasta terminar cada parte. Las soluciones
están plegadas debajo de cada problema. Cada parte trae un cronómetro opcional; puedes cambiar su duración para saber si vas justo, sobrado o corto.

- **Parte A** (unidades U1-U2, tipo primer parcial): 90 minutos, 50 puntos.
- **Parte B** (unidades U3-U5, tipo segundo y tercer parcial): 90 minutos, 50 puntos.

**Cómo leer el resultado.** Si sacas 35 o más en una parte, esa parte está lista para el
semestre. Entre 25 y 35, repasa las unidades de los problemas que fallaste. Con menos de 25,
vuelve a las unidades correspondientes y repite sus ejercicios ★★.

---

## Parte A · Integral definida y técnicas (50 puntos)

<div class="cronometro" data-minutos="90" data-titulo="Parte A" data-id="integral-A"></div>


**A1 (10 pts).** (a) Calcula $\displaystyle\frac{d}{dx}\int_{x^2}^{\sin x}e^{t^2}\,dt$.
(b) Escribe $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac1n\sqrt{\frac in}$ como una integral
definida y calcúlala. (c) Calcula $\int_0^3|x-1|\,dx$.

<details>
<summary>Solución</summary>

(a) TFC con regla de la cadena en los dos límites: $e^{\sin^2x}\cos x-2x\,e^{x^4}$.
(b) Suma de Riemann con puntos derechos en $[0,1]$: $\int_0^1\sqrt x\,dx=\frac23$.
(c) Partiendo en $x=1$: $\int_0^1(1-x)\,dx+\int_1^3(x-1)\,dx=\frac12+2=\frac52$ (dos triángulos).

*Unidades:* [U1A](u1a-primitivas-riemann.ipynb), [U1B](u1b-tfc-numerica.ipynb).

</details>

**A2 (8 pts).** (a) $f$ es continua, $f(2x)=3f(x)$ para todo $x$ y $\int_0^1f(x)\,dx=4$.
Calcula $\int_0^2f(x)\,dx$ y $\int_0^{1/2}f(x)\,dx$. (b) Halla $k$ tal que
$\int_0^kx\,e^x\,dx=1$. Justifica que es el único valor positivo.

<details>
<summary>Solución</summary>

(a) Con $u=2x$: $\int_0^2f(u)\,du=2\int_0^1f(2x)\,dx=6\int_0^1f=24$. En $[0,1]$:
$\int_0^1f(u)\,du=2\int_0^{1/2}f(2x)\,dx=6\int_0^{1/2}f$, así que $\int_0^{1/2}f=\frac46=\frac23$.
(b) Por partes, $\int x\,e^x\,dx=(x-1)e^x+C$, y $\int_0^kx\,e^x\,dx=(k-1)e^k+1=1$ da $k=1$. Es
único porque la función $G(k)=\int_0^kx\,e^x\,dx$ tiene $G'(k)=k\,e^k>0$ para $k>0$: es
creciente y solo pasa una vez por el valor 1.

*Unidades:* [U2A](u2a-sustitucion-partes.ipynb), [U1B](u1b-tfc-numerica.ipynb).

</details>

**A3 (8 pts).** $\displaystyle\int_0^{\pi/2}\sin^3x\cos^2x\,dx$.

<details>
<summary>Solución</summary>

Potencia impar de seno: separa un $\sin x$ y usa $\sin^2x=1-\cos^2x$ con $u=\cos x$:
$\int_0^1(1-u^2)u^2\,du=\frac13-\frac15=\frac2{15}$.

*Unidad:* [U2B](u2b-trigonometricas.ipynb).

</details>

**A4 (8 pts).** $\displaystyle\int_1^2\frac{dx}{x^2\sqrt{x^2+4}}$.

<details>
<summary>Solución</summary>

$x=2\tan\theta$, $dx=2\sec^2\theta\,d\theta$, $\sqrt{x^2+4}=2\sec\theta$:

$$
\int\frac{2\sec^2\theta}{4\tan^2\theta\cdot2\sec\theta}\,d\theta=\frac14\int\frac{\cos\theta}{\sin^2\theta}\,d\theta=-\frac{1}{4\sin\theta}+C=-\frac{\sqrt{x^2+4}}{4x}+C .
$$

Entre 1 y 2: $-\frac{\sqrt8}{8}+\frac{\sqrt5}{4}=\frac{\sqrt5-\sqrt2}{4}\approx0.205$.

*Unidad:* [U2B](u2b-trigonometricas.ipynb).

</details>

**A5 (8 pts).** $\displaystyle\int_1^2\frac{x+3}{x^3+x}\,dx$.

<details>
<summary>Solución</summary>

$\frac{x+3}{x(x^2+1)}=\frac3x+\frac{-3x+1}{x^2+1}$. Primitiva:
$3\ln x-\frac32\ln(x^2+1)+\arctan x$. Entre 1 y 2:

$$
3\ln2-\frac32\ln\frac52+\arctan2-\frac\pi4\approx1.027 .
$$

*Unidad:* [U2C](u2c-fracciones-impropias.ipynb).

</details>

**A6 (8 pts).** (a) Sin calcularla, decide si $\displaystyle\int_1^\infty\frac{dx}{x\sqrt{x^2+1}}$
converge. (b) Calcúlala con la sustitución $x=\frac1u$.

<details>
<summary>Solución</summary>

(a) Para $x$ grande el integrando se parece a $\frac{1}{x^2}$ ($p=2>1$): converge por comparación.
(b) $dx=-\frac{du}{u^2}$ y $x\sqrt{x^2+1}=\frac{\sqrt{1+u^2}}{u^2}$; los límites $1\to\infty$ pasan
a $1\to0$:

$$
\int_0^1\frac{du}{\sqrt{1+u^2}}=\left[\ln\left(u+\sqrt{1+u^2}\right)\right]_0^1=\ln\left(1+\sqrt2\right)\approx0.881 .
$$

*Unidad:* [U2C](u2c-fracciones-impropias.ipynb).

</details>

---

## Parte B · Aplicaciones, polares, paramétricas y series (50 puntos)

<div class="cronometro" data-minutos="90" data-titulo="Parte B" data-id="integral-B"></div>


**B1 (8 pts).** (a) Halla $m>0$ tal que la región $R$ entre $y=x^2$ y $y=mx$ tenga área
$\frac43$. Con ese $m$: (b) volumen al girar $R$ alrededor del eje $x$; (c) volumen al girar $R$
alrededor de la recta $x=3$.

<details>
<summary>Solución</summary>

(a) Se cortan en $x=0$ y $x=m$: $\int_0^m(mx-x^2)\,dx=\frac{m^3}6=\frac43$, así que $m=2$.
(b) Arandelas: $\pi\int_0^2\left(4x^2-x^4\right)dx=\pi\left(\frac{32}3-\frac{32}5\right)=\frac{64\pi}{15}$.
(c) Cascarones con radio $3-x$: $2\pi\int_0^2(3-x)(2x-x^2)\,dx=2\pi\left[3x^2-\frac53x^3+\frac{x^4}4\right]_0^2=2\pi\cdot\frac83=\frac{16\pi}3$.

*Unidad:* [U3A](u3a-areas-volumenes.ipynb).

</details>

**B2 (6 pts).** Un tinto a 90 °C se deja en un cuarto a 20 °C. A los 10 minutos está a 60 °C.
Con la ley de enfriamiento de Newton, ¿cuándo llega a 40 °C? (Puedes dejar la respuesta con
logaritmos.)

<details>
<summary>Solución</summary>

$T-20=70e^{-kt}$. De $40=70e^{-10k}$: $k=\frac{1}{10}\ln\frac74$. De $20=70e^{-kt}$:
$t=\frac{\ln(7/2)}{k}=10\,\frac{\ln3.5}{\ln1.75}\approx22.4$ min.

*Unidad:* [U3B](u3b-arco-masa-trabajo-edo.ipynb).

</details>

**B3 (8 pts).** Área de la región dentro de $r=3\sin\theta$ y fuera de $r=1+\sin\theta$.

<details>
<summary>Solución</summary>

Se cortan donde $\sin\theta=\frac12$: $\theta=\frac\pi6,\frac{5\pi}6$. Entre ellos el círculo
está por fuera:

$$
A=\frac12\int_{\pi/6}^{5\pi/6}\left[9\sin^2\theta-(1+\sin\theta)^2\right]d\theta
=\frac12\int_{\pi/6}^{5\pi/6}\left(3-4\cos2\theta-2\sin\theta\right)d\theta .
$$

Los tres pedazos dan $2\pi$, $2\sqrt3$ y $-2\sqrt3$: $A=\frac12\cdot2\pi=\pi$.

*Unidad:* [U4](u4-polares.ipynb).

</details>

**B4 (8 pts).** (a) ¿Converge $\sum_{n\ge2}\frac{(-1)^n}{\ln n}$? ¿Absoluta o condicionalmente?
(b) ¿Converge $\sum\frac{n!}{10^n}$? Justifica. (c) Verdadero o falso, con justificación o
contraejemplo: "si $\sum|a_n|$ diverge, entonces $\sum a_n$ diverge".

<details>
<summary>Solución</summary>

(a) Converge por Leibniz ($\frac1{\ln n}$ decrece a 0), pero $\frac{1}{\ln n}>\frac1n$ y
$\sum\frac1n$ diverge: **condicional**.
(b) Diverge: la razón es $\frac{n+1}{10}\to\infty$ (el factorial gana).
(c) **Falso**: la serie del inciso (a), o $\sum\frac{(-1)^n}{n}$, converge aunque la de valores
absolutos diverja. Lo cierto es lo contrario: si $\sum|a_n|$ converge, $\sum a_n$ converge.

*Unidades:* [U5A](u5a-sucesiones-series.ipynb), [U5B](u5b-potencias-taylor.ipynb).

</details>

**B5 (6 pts).** Intervalo de convergencia de $\displaystyle\sum_{n\ge1}\frac{(x+1)^n}{n\,2^n}$.

<details>
<summary>Solución</summary>

Razón: $\frac{|x+1|}{2}\cdot\frac{n}{n+1}\to\frac{|x+1|}{2}<1\iff-3<x<1$. En $x=1$: $\sum\frac1n$,
diverge. En $x=-3$: $\sum\frac{(-1)^n}{n}$, converge. Intervalo: $[-3,1)$.

*Unidad:* [U5B](u5b-potencias-taylor.ipynb).

</details>

**B6 (6 pts).** (a) Escribe la serie de Maclaurin de $\sin(x^2)$. (b) Úsala para calcular
$\int_0^1\sin(x^2)\,dx$ con error menor que $0.001$ y justifica la cota del error.

<details>
<summary>Solución</summary>

(a) $\sin(x^2)=x^2-\frac{x^6}{3!}+\frac{x^{10}}{5!}-\cdots=\sum_{n\ge0}\frac{(-1)^nx^{4n+2}}{(2n+1)!}$.
(b) Integrando término a término: $\frac13-\frac1{42}+\frac1{1320}-\frac{1}{75600}+\cdots$. Es
alternante con términos decrecientes, así que $\frac13-\frac1{42}=0.3095$ ya tiene error menor
que $\frac1{1320}\approx0.00076<0.001$. (Con tres términos, $0.31028$; el valor real es $0.310268$.)

*Unidad:* [U5B](u5b-potencias-taylor.ipynb).

</details>

**B7 (8 pts).** La curva $x=t^2$, $y=t^3-3t$. (a) Halla los puntos con tangente horizontal y
con tangente vertical. (b) La curva se corta a sí misma: ¿en qué punto y para qué valores de $t$?
(c) Calcula el área del lazo que se forma. (d) Plantea, sin calcularla, la longitud del lazo.

<details>
<summary>Solución</summary>

(a) $x'=2t$, $y'=3t^2-3$. Horizontal: $t=\pm1$, en $(1,-2)$ y $(1,2)$. Vertical: $t=0$, en
$(0,0)$.
(b) $x(t)=x(-t)$, así que el cruce necesita $y(t)=y(-t)=-y(t)$, o sea $y=0$: $t=\pm\sqrt3$, en
el punto $(3,0)$.
(c) El lazo es $-\sqrt3\le t\le\sqrt3$:
$\int_{-\sqrt3}^{\sqrt3}(t^3-3t)\,2t\,dt=4\left[\frac{t^5}5-t^3\right]_0^{\sqrt3}=4\left(\frac{9\sqrt3}5-3\sqrt3\right)=-\frac{24\sqrt3}5$.
El signo dice el sentido de recorrido; el área es $\frac{24\sqrt3}5\approx8.31$.
(d) $L=\int_{-\sqrt3}^{\sqrt3}\sqrt{4t^2+(3t^2-3)^2}\,dt=\int_{-\sqrt3}^{\sqrt3}\sqrt{9t^4-14t^2+9}\,dt$
($\approx10.74$ con calculadora).

*Unidad:* [U4B](u4b-parametricas.ipynb).

</details>

---

## Problema extra con calculadora (sin puntaje)

Aplica Simpson con $n=4$ a $\int_0^1\frac{dx}{1+x^2}$. ¿Qué aproximación de $\pi$ obtienes?

<details>
<summary>Solución</summary>

$h=0.25$; $f=1,\ 0.941176,\ 0.8,\ 0.64,\ 0.5$.
$S=\frac{0.25}{3}\left[1+4(0.941176)+2(0.8)+4(0.64)+0.5\right]=0.785392$, y como la integral vale
$\frac\pi4$: $\pi\approx3.14157$ (error de $2\times10^{-5}$ con solo cinco evaluaciones).

*Unidad:* [U1B](u1b-tfc-numerica.ipynb).

</details>
