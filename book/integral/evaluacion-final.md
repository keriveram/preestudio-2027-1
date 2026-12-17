# Evaluación final · Cálculo Integral

Simulacro en dos partes, como los parciales del semestre. Hazlo **con reloj, sin calculadora**
(salvo donde se indica) y sin mirar las soluciones hasta terminar cada parte. Las soluciones
están plegadas debajo de cada problema.

- **Parte A** (unidades U1-U2, tipo primer parcial): 90 minutos, 50 puntos.
- **Parte B** (unidades U3-U5, tipo segundo y tercer parcial): 90 minutos, 50 puntos.

**Cómo leer el resultado.** Si sacas 35 o más en una parte, esa parte está lista para el
semestre. Entre 25 y 35, repasa las unidades de los problemas que fallaste. Con menos de 25,
vuelve a las unidades correspondientes y repite sus ejercicios ★★.

---

## Parte A · Integral definida y técnicas (50 puntos)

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

**A2 (8 pts).** $\displaystyle\int_0^1x^2e^{-x}\,dx$.

<details>
<summary>Solución</summary>

Partes dos veces ($u=x^2$, luego $u=x$), o la tabla de partes:
$\int x^2e^{-x}dx=-e^{-x}(x^2+2x+2)+C$. Entre 0 y 1: $-5e^{-1}+2=2-\frac5e\approx0.161$.

*Unidad:* [U2A](u2a-sustitucion-partes.ipynb).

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

## Parte B · Aplicaciones, polares y series (50 puntos)

**B1 (10 pts).** $R$ es la región entre $y=x^2$ y $y=2x$. (a) Área de $R$. (b) Volumen al girar
$R$ alrededor del eje $x$. (c) Volumen al girar $R$ alrededor del eje $y$.

<details>
<summary>Solución</summary>

Se cortan en $x=0$ y $x=2$, con $2x\ge x^2$ entre ellos.
(a) $\int_0^2(2x-x^2)\,dx=4-\frac83=\frac43$.
(b) Arandelas: $\pi\int_0^2\left(4x^2-x^4\right)dx=\pi\left(\frac{32}3-\frac{32}5\right)=\frac{64\pi}{15}$.
(c) Cascarones: $2\pi\int_0^2x(2x-x^2)\,dx=2\pi\left(\frac{16}{3}-4\right)=\frac{8\pi}3$.

*Unidad:* [U3A](u3a-areas-volumenes.ipynb).

</details>

**B2 (8 pts).** Un tinto a 90 °C se deja en un cuarto a 20 °C. A los 10 minutos está a 60 °C.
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

**B4 (8 pts).** ¿Convergen? Justifica: (a) $\sum\frac{n^2}{n^4+1}$; (b) $\sum_{n\ge2}\frac{(-1)^n}{\ln n}$
(¿absoluta o condicionalmente?); (c) $\sum\frac{n!}{10^n}$.

<details>
<summary>Solución</summary>

(a) Converge: comparación en el límite con $\frac{1}{n^2}$.
(b) Converge por Leibniz ($\frac1{\ln n}$ decrece a 0), pero $\frac{1}{\ln n}>\frac1n$ y
$\sum\frac1n$ diverge: **condicional**.
(c) Diverge: la razón es $\frac{n+1}{10}\to\infty$ (el factorial gana).

*Unidades:* [U5A](u5a-sucesiones-series.ipynb), [U5B](u5b-potencias-taylor.ipynb).

</details>

**B5 (8 pts).** Intervalo de convergencia de $\displaystyle\sum_{n\ge1}\frac{(x+1)^n}{n\,2^n}$.

<details>
<summary>Solución</summary>

Razón: $\frac{|x+1|}{2}\cdot\frac{n}{n+1}\to\frac{|x+1|}{2}<1\iff-3<x<1$. En $x=1$: $\sum\frac1n$,
diverge. En $x=-3$: $\sum\frac{(-1)^n}{n}$, converge. Intervalo: $[-3,1)$.

*Unidad:* [U5B](u5b-potencias-taylor.ipynb).

</details>

**B6 (8 pts).** (a) Escribe la serie de Maclaurin de $\sin(x^2)$. (b) Úsala para calcular
$\int_0^1\sin(x^2)\,dx$ con error menor que $0.001$ y justifica la cota del error.

<details>
<summary>Solución</summary>

(a) $\sin(x^2)=x^2-\frac{x^6}{3!}+\frac{x^{10}}{5!}-\cdots=\sum_{n\ge0}\frac{(-1)^nx^{4n+2}}{(2n+1)!}$.
(b) Integrando término a término: $\frac13-\frac1{42}+\frac1{1320}-\frac{1}{75600}+\cdots$. Es
alternante con términos decrecientes, así que $\frac13-\frac1{42}=0.3095$ ya tiene error menor
que $\frac1{1320}\approx0.00076<0.001$. (Con tres términos, $0.31028$; el valor real es $0.310268$.)

*Unidad:* [U5B](u5b-potencias-taylor.ipynb).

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
