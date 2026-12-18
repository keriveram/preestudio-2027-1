# U5A · Sucesiones y series: convergencia y criterios

**Tiempo estimado:** 3 h · **Prerrequisitos:** [repaso de límites](../modulo0/repasos/limites.ipynb)
e integrales impropias ([U2C](u2c-fracciones-impropias.ipynb)).
**Al terminar podrás:** calcular límites de sucesiones, sumar series geométricas y telescópicas,
y decidir si una serie converge con los criterios de divergencia, integral, comparación, razón y
raíz.

## La idea · Esencial

¿Se pueden sumar infinitos números y obtener un número finito? A veces sí:

$$
\frac12+\frac14+\frac18+\frac1{16}+\cdots=1 ,
$$

porque cada término cubre la mitad de lo que falta para llegar a 1. Y a veces no, aunque los
términos se hagan tan pequeños como quieras:

$$
1+\frac12+\frac13+\frac14+\cdots=\infty .
$$

Esta unidad es sobre cómo distinguir los dos casos **sin tener que sumar**. Te importa porque
casi toda la física aproximada está escrita como series: $\sin\theta\approx\theta-\frac{\theta^3}6$
(siguiente unidad), las series de Fourier de una onda (Oscilaciones), la energía de una red de
cargas, las reflexiones múltiples en un vidrio. Usar una serie que no converge produce números
sin sentido.

Dos palabras que no hay que confundir:

- una **sucesión** es una lista infinita $a_1,a_2,a_3,\dots$;
- una **serie** es la *suma* de una sucesión, $\sum a_n$, y su valor es el límite de las **sumas
  parciales** $S_N=a_1+\cdots+a_N$.

## 1. Sucesiones · Esencial

$a_n\to L$ significa que, para $n$ grande, $a_n$ queda tan cerca de $L$ como se quiera. Las
herramientas son las de los límites de funciones:

- Si $a_n=f(n)$ y $\lim_{x\to\infty}f(x)=L$, entonces $a_n\to L$ (así se puede usar L'Hôpital).
- **Sándwich:** si $b_n\le a_n\le c_n$ y $b_n,c_n\to L$, entonces $a_n\to L$.
- $r^n\to0$ si $|r|<1$; $r^n\to\infty$ si $r>1$; $(-1)^n$ no converge.
- **Sucesión monótona y acotada converge.** Si $a_n$ crece y nunca pasa de $M$, tiene límite
  (aunque no sepamos cuál). Es el teorema que garantiza que existen números como $e$.

Jerarquía de crecimiento, muy útil en todo lo que sigue (de más lento a más rápido):

$$
\ln n\;\ll\;n^p\;\ll\;a^n\;(a>1)\;\ll\;n!\;\ll\;n^n .
$$

### Ejemplo 1

- $\dfrac{3n^2-n}{n^2+5}\to3$ (divide entre $n^2$).
- $\dfrac{\ln n}{n}\to0$: con $f(x)=\frac{\ln x}{x}$, L'Hôpital da $\frac{1/x}{1}\to0$.
- $\dfrac{\cos n}{n}\to0$: sándwich entre $-\frac1n$ y $\frac1n$.
- $\left(1+\dfrac1n\right)^n\to e$ y, en general, $\left(1+\dfrac xn\right)^n\to e^x$ (interés compuesto continuo).

### Ejemplo 2 (sucesión recursiva)

$a_1=\sqrt2$, $a_{n+1}=\sqrt{2+a_n}$: $\sqrt2,\ \sqrt{2+\sqrt2},\ \sqrt{2+\sqrt{2+\sqrt2}},\dots$

*Crece:* por inducción, si $a_n>a_{n-1}$ entonces $\sqrt{2+a_n}>\sqrt{2+a_{n-1}}$.
*Acotada:* si $a_n<2$, entonces $a_{n+1}<\sqrt{4}=2$.
Por el teorema de la sucesión monótona converge a algún $L$, y tomando límite en la recursión,
$L=\sqrt{2+L}$, o sea $L^2-L-2=0$: $L=2$ (la raíz $-1$ se descarta porque $a_n>0$).

**Ojo:** tomar límite en la recursión solo es válido **después** de saber que el límite existe.
La recursión $a_{n+1}=2a_n$ con $a_1=1$ "da" $L=2L$, o sea $L=0$, pero la sucesión diverge.

## 2. Series: geométricas, telescópicas y el criterio de divergencia · Esencial

### La serie geométrica

$$
\sum_{n=0}^{\infty}ar^n=a+ar+ar^2+\cdots=\frac{a}{1-r}\quad\text{si }|r|<1,\qquad\text{y diverge si }|r|\ge1 .
$$

*Por qué:* $S_N=a+ar+\cdots+ar^N$ y $rS_N=ar+\cdots+ar^{N+1}$; restando,
$S_N(1-r)=a(1-r^{N+1})$, y $r^{N+1}\to0$ cuando $|r|<1$. La regla para no equivocarse con
el índice inicial: **suma = primer término / (1 − razón)**.

### Ejemplo 3 (la pelota que rebota)

Una pelota cae desde 2 m y en cada rebote sube $\frac34$ de la altura anterior. Distancia total
recorrida:

$$
D=2+2\left(2\cdot\tfrac34+2\left(\tfrac34\right)^2+\cdots\right)=2+2\cdot\frac{2\cdot\frac34}{1-\frac34}=2+12=14\text{ m}.
$$

(El factor 2 dentro es porque cada rebote se recorre subiendo y bajando.) En el ejercicio 10
verás que también el **tiempo** total es finito: infinitos rebotes en unos 9 segundos.

### Series telescópicas

Si el término se escribe como diferencia $a_n=b_n-b_{n+1}$, la suma parcial se colapsa:
$S_N=b_1-b_{N+1}$. Por ejemplo, con fracciones parciales
([U2C](u2c-fracciones-impropias.ipynb)):

$$
\sum_{n=1}^\infty\frac1{n(n+1)}=\sum_{n=1}^\infty\left(\frac1n-\frac1{n+1}\right),\qquad S_N=1-\frac1{N+1}\to1 .
$$

### Criterio de divergencia

$$
\text{Si } a_n\not\to0,\text{ entonces }\sum a_n\text{ diverge.}
$$

El recíproco es **falso**: que $a_n\to0$ no garantiza nada. El contraejemplo es la **serie
armónica** $\sum\frac1n$, que diverge. Una prueba de hace siete siglos, agrupando:

$$
1+\tfrac12+\underbrace{\tfrac13+\tfrac14}_{\ge\frac12}+\underbrace{\tfrac15+\cdots+\tfrac18}_{\ge\frac12}+\underbrace{\tfrac19+\cdots+\tfrac1{16}}_{\ge\frac12}+\cdots=\infty .
$$

Diverge muy despacio: $S_N\approx\ln N+0.5772$, así que mil términos suman apenas $7.49$.

## 3. El criterio de la integral · Esencial

Si $a_n=f(n)$ con $f$ **positiva, continua y decreciente**, la serie y la integral impropia van
juntas:

$$
\sum_{n=1}^\infty a_n\text{ converge}\iff\int_1^\infty f(x)\,dx\text{ converge}.
$$

La razón es un dibujo (lo ves en la simulación): los rectángulos de ancho 1 y altura $a_n$
quedan por encima de la curva si los apoyas a la izquierda y por debajo si los apoyas a la
derecha. Así

$$
\int_1^{N+1}f\,dx\;\le\;S_N\;\le\;a_1+\int_1^N f\,dx .
$$

Aplicado a $f(x)=x^{-p}$ y usando la [U2C](u2c-fracciones-impropias.ipynb):

$$
\boxed{\;\sum_{n=1}^\infty\frac1{n^p}\text{ converge}\iff p>1\;}\qquad\text{(series }p\text{)}.
$$

**La integral no es la suma.** $\int_1^\infty\frac{dx}{x^2}=1$, pero $\sum\frac1{n^2}=\frac{\pi^2}6\approx1.645$.
El criterio dice *si* converge, no *a cuánto*.

### Ejemplo 4

$\sum_{n=2}^\infty\frac{1}{n\ln n}$: con $u=\ln x$,
$\int_2^\infty\frac{dx}{x\ln x}=\lim_{b\to\infty}\left[\ln(\ln x)\right]_2^b=\infty$. Diverge,
aún más despacio que la armónica.

## Simulación: rectángulos, integral y sumas parciales

A la izquierda, los términos $\frac1{n^p}$ como rectángulos y la curva $\frac1{x^p}$. A la
derecha, las sumas parciales $S_N$ (con el eje horizontal en escala logarítmica). Con $p=1$
crecen como $\ln N$ sin detenerse; con $p>1$ se aplanan hacia un límite. Prueba $p=1.1$: converge,
pero tan despacio que a ojo parece divergir. La línea discontinua es la cota inferior
$\int_1^{N+1}x^{-p}\,dx$ del criterio de la integral.

```{code-cell}
:tags: [hide-input]
from scipy.special import zeta

def dibujar_series(p=1.0, N=1000):
    fig, (izq, der) = plt.subplots(1, 2, figsize=(11, 4))
    n = np.arange(1, 11)
    x = np.linspace(1, 11, 400)
    izq.bar(n, 1 / n**p, width=1, align="edge", color="C1", alpha=0.5, edgecolor="C1",
            label=r"rectángulos de altura $1/n^p$")
    izq.plot(x, 1 / x**p, "C0", lw=2, label=r"$f(x)=1/x^p$")
    izq.set_xlim(1, 11); izq.set_ylim(0, 1.05)
    izq.set_xlabel("x"); izq.set_ylabel("y"); izq.legend(fontsize=8)
    izq.set_title(f"p = {p:.2f}: el área de los rectángulos supera la integral")
    k = np.arange(1, N + 1)
    S = np.cumsum(1 / k**p)
    der.semilogx(k, S, "C3", lw=2, label=r"$S_N$")
    # cota inferior del criterio de la integral: S_N >= integral de 1 a N+1 de x^(-p)
    if abs(p - 1) < 1e-9:
        cota = np.log(k + 1)
    else:
        cota = ((k + 1)**(1 - p) - 1) / (1 - p)
    der.semilogx(k, cota, "C0--", lw=1.5, label=r"$\int_1^{N+1}x^{-p}\,dx$ (cota inferior)")
    if p > 1:
        der.axhline(zeta(p), color="k", ls=":", lw=1.5, label=f"límite = {zeta(p):.4f}")
    der.set_xlabel("N (escala logarítmica)"); der.set_ylabel(r"$S_N$")
    der.set_title(f"S_{N} = {S[-1]:.4f}"); der.legend(fontsize=8)
    plt.tight_layout(); plt.show()

dibujar_series()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_series, p=FloatSlider(value=1.0, min=0.5, max=3, step=0.05),
         N=IntSlider(value=1000, min=10, max=100000, step=10));
```

## 4. Criterios de comparación · Esencial

Para series de términos **positivos**:

- **Comparación directa.** Si $0\le a_n\le b_n$: si $\sum b_n$ converge, $\sum a_n$ también; si
  $\sum a_n$ diverge, $\sum b_n$ también. (Ser *menor* que algo divergente no dice nada.)
- **Comparación en el límite.** Si $\frac{a_n}{b_n}\to c$ con $0<c<\infty$, las dos series hacen
  lo mismo.

La receta práctica: **quédate con los términos dominantes** para adivinar con qué comparar
(casi siempre una serie $p$ o una geométrica) y después confírmalo con el límite.

### Ejemplo 5

$\sum\frac{2n+3}{n^3+n}$: para $n$ grande se parece a $\frac{2n}{n^3}=\frac2{n^2}$. Con $b_n=\frac1{n^2}$,

$$
\frac{a_n}{b_n}=\frac{2n^3+3n^2}{n^3+n}\to2 ,
$$

y como $\sum\frac1{n^2}$ converge, la serie converge. En cambio $\sum\frac{1}{\sqrt{n^2+1}}$ se
parece a $\sum\frac1n$ y diverge.

## 5. Criterios de la razón y de la raíz · Esencial

$$
L=\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|\qquad\text{o}\qquad L=\lim_{n\to\infty}\sqrt[n]{|a_n|}\,.
$$

- $L<1$: la serie converge (de hecho **absolutamente**, idea que formaliza la U5B);
- $L>1$ (o $\infty$): diverge;
- $L=1$: **el criterio no decide.** Pasa con todas las series $p$, así que no lo uses ahí.

La idea: si $L<1$, a partir de cierto punto la serie se comporta como una geométrica de razón
cercana a $L$.

### Ejemplo 6

- $\sum\frac{n}{2^n}$: $\frac{a_{n+1}}{a_n}=\frac{n+1}{2n}\to\frac12$. Converge (suma 2).
- $\sum\frac{n!}{n^n}$: $\frac{a_{n+1}}{a_n}=\frac{(n+1)!\,n^n}{(n+1)^{n+1}n!}=\left(\frac{n}{n+1}\right)^n\to\frac1e$. Converge.
- $\sum\left(\frac{n}{2n+1}\right)^n$: la raíz $n$-ésima es $\frac{n}{2n+1}\to\frac12$. Converge.

**Cuándo usar cuál:** razón si hay factoriales o potencias $a^n$; raíz si todo el término está
elevado a la $n$.

### Estrategia

| Si el término… | Prueba primero |
|---|---|
| no tiende a 0 | divergencia (y terminas) |
| es $ar^n$ o se reduce a eso | geométrica |
| es una diferencia $b_n-b_{n+1}$ (o fracciones parciales) | telescópica |
| es racional o con raíces en $n$ | comparación en el límite con una serie $p$ |
| tiene $n!$ o $a^n$ | razón |
| está elevado a la $n$ | raíz |
| es $f(n)$ con $f$ fácil de integrar | integral |
| alterna de signo | Leibniz ([U5B](u5b-potencias-taylor.ipynb)) |

> **Conexión con Probabilidad.** Una variable aleatoria discreta con infinitos valores tiene
> probabilidades que forman una serie que debe sumar 1. La distribución geométrica (número de
> intentos hasta el primer éxito) tiene $P(X=k)=p(1-p)^{k-1}$, y
> $\sum_{k\ge1}p(1-p)^{k-1}=\frac{p}{1-(1-p)}=1$; su media $\sum k\,p(1-p)^{k-1}=\frac1p$ sale de
> derivar la serie geométrica. Lo usarás en la
> [U06A de Probabilidad](../probabilidad/u06a-modelos-discretos.ipynb).

## 6. Estimación del residuo · Para profundizar

Si usas $S_N$ en vez de la suma $S$, el error es el **residuo** $R_N=S-S_N=a_{N+1}+a_{N+2}+\cdots$.
Con las mismas hipótesis del criterio de la integral (mira otra vez los rectángulos):

$$
\int_{N+1}^\infty f(x)\,dx\;\le\;R_N\;\le\;\int_N^\infty f(x)\,dx .
$$

### Ejemplo 7

$\sum\frac1{n^2}$ con 10 términos: $S_{10}=1.5498$. El residuo está entre $\frac1{11}$ y
$\frac1{10}$, así que $1.6407\le S\le1.6498$. Tomando el punto medio,
$S\approx1.5498+\frac12\left(\frac1{10}+\frac1{11}\right)=1.6452$, a menos de $0.0003$ del
valor exacto $\frac{\pi^2}{6}=1.64493$. Es mucho mejor que sumar mil términos a ciegas.

Para series con criterio de la razón, el residuo se acota con una geométrica: si
$\left|\frac{a_{n+1}}{a_n}\right|\le r<1$ para $n\ge N+1$, entonces $R_N\le\frac{a_{N+1}}{1-r}$.

> **Conexión con Oscilaciones y Ondas.** Evaluar una serie de Fourier en un punto da series numéricas de este tipo: la cuadrada en $x=\frac\pi2$ da la serie de Leibniz ([U08A de Oscilaciones](../oscilaciones/u08a-series-fourier.ipynb)).

## Ejercicios

**1 ★.** Calcula el límite o di que no existe: (a) $\frac{5n^3-2}{2n^3+n}$; (b) $\frac{(-1)^n n}{n+1}$;
(c) $\frac{\sin^2 n}{\sqrt n}$; (d) $\left(1+\frac2n\right)^n$.

<details>
<summary>Solución completa</summary>

(a) $\frac52$. (b) No existe: los términos se acercan alternadamente a $1$ y a $-1$.
(c) $0$ por sándwich ($0\le\frac{\sin^2n}{\sqrt n}\le\frac1{\sqrt n}$). (d) $e^2$.

</details>

**2 ★ · opcional** *(salta si el 1 te salió sin dudar).* (a) $\frac{\ln n}{\sqrt n}$; (b) $n^{1/n}$;
(c) $\frac{2^n}{n!}$.

<details>
<summary>Pista 1</summary>

(b) Escribe $n^{1/n}=e^{\ln n/n}$. (c) Usa la jerarquía de crecimiento.

</details>

<details>
<summary>Solución completa</summary>

(a) $0$ (L'Hôpital: $\frac{1/x}{1/(2\sqrt x)}=\frac{2}{\sqrt x}\to0$). (b) $e^0=1$. (c) $0$:
$n!$ crece más rápido que $2^n$.

</details>

**3 ★★★.** El método babilónico para $\sqrt3$: $a_1=2$, $a_{n+1}=\frac12\left(a_n+\frac3{a_n}\right)$.
Demuestra que converge y halla el límite. ¿Cuántas cifras correctas tiene $a_4$?

<details>
<summary>Pista 1</summary>

Por la desigualdad entre media aritmética y geométrica, $\frac12\left(a+\frac3a\right)\ge\sqrt{a\cdot\frac3a}=\sqrt3$:
la sucesión está acotada por abajo por $\sqrt3$.

</details>

<details>
<summary>Pista 2</summary>

$a_{n+1}-a_n=\frac{3-a_n^2}{2a_n}\le0$ si $a_n\ge\sqrt3$: decrece.

</details>

<details>
<summary>Solución completa</summary>

Decreciente y acotada por abajo, converge a $L>0$ con $L=\frac12\left(L+\frac3L\right)$, es
decir $L^2=3$, $L=\sqrt3$. Los términos: $2,\ 1.75,\ 1.732143,\ 1.7320508100$; $a_4$ tiene unas
10 cifras correctas ($\sqrt3=1.7320508076$). Es el método de Newton aplicado a $x^2-3$: el
número de cifras correctas se duplica en cada paso.

</details>

**4 ★.** Suma: (a) $\sum_{n=1}^\infty3\left(-\frac25\right)^n$; (b) $\sum_{n=0}^\infty\frac{2^{n+1}}{3^n}$;
(c) escribe $0.272727\ldots$ como fracción.

<details>
<summary>Solución completa</summary>

(a) Primer término $-\frac65$, razón $-\frac25$: $\frac{-6/5}{7/5}=-\frac67$.
(b) $2\sum\left(\frac23\right)^n=\frac{2}{1/3}=6$.
(c) $\frac{27}{100}+\frac{27}{100^2}+\cdots=\frac{27/100}{99/100}=\frac{27}{99}=\frac3{11}$.

</details>

**5 ★★.** (a) $\sum_{n=1}^\infty\frac{1}{n^2+3n+2}$. (b) ¿Converge $\sum\ln\left(1+\frac1n\right)$?
Sus términos tienden a 0.

<details>
<summary>Pista 1</summary>

(a) $n^2+3n+2=(n+1)(n+2)$. (b) $\ln\left(1+\frac1n\right)=\ln(n+1)-\ln n$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac1{n+1}-\frac1{n+2}$: $S_N=\frac12-\frac1{N+2}\to\frac12$.
(b) $S_N=\ln(N+1)\to\infty$: diverge. Otro ejemplo de que $a_n\to0$ no basta.

</details>

**6 ★★.** Con el criterio de la integral: (a) $\sum_{n=2}^\infty\frac{1}{n(\ln n)^2}$;
(b) $\sum_{n=1}^\infty ne^{-n^2}$.

<details>
<summary>Solución completa</summary>

(a) $\int_2^\infty\frac{dx}{x(\ln x)^2}=\left[-\frac1{\ln x}\right]_2^\infty=\frac1{\ln2}$: converge.
Compara con el ejemplo 4: el cuadrado en el logaritmo basta para converger.
(b) $\int_1^\infty xe^{-x^2}dx=\frac1{2e}$: converge (la función es decreciente para $x\ge1$).

</details>

**7 ★★.** ¿Convergen? (a) $\sum\frac1{n^2+n+1}$; (b) $\sum\frac{1}{\sqrt{n^3+1}}$;
(c) $\sum\frac{\sin^2n}{n^2}$; (d) $\sum\frac{n+1}{\sqrt{n^3}}$.

<details>
<summary>Pista 1</summary>

Quédate con los términos dominantes: (a) $\frac1{n^2}$, (b) $\frac1{n^{3/2}}$, (d) $\frac{1}{\sqrt n}$.
En (c) acota $\sin^2n\le1$.

</details>

<details>
<summary>Solución completa</summary>

(a) Sí (menor que $\frac1{n^2}$). (b) Sí (comparación en el límite con $p=\frac32$).
(c) Sí (comparación directa con $\frac1{n^2}$). (d) No (comparación en el límite con $p=\frac12$).

</details>

**8 ★★.** Criterio de la razón: (a) $\sum\frac{n^2}{3^n}$; (b) $\sum\frac{3^n}{n^2}$;
(c) $\sum\frac{(n!)^2}{(2n)!}$.

<details>
<summary>Pista 1</summary>

(c) $\frac{a_{n+1}}{a_n}=\frac{(n+1)^2}{(2n+2)(2n+1)}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $L=\frac13$: converge. (b) $L=3$: diverge (además, sus términos no tienden a 0).
(c) $L=\frac14$: converge.

</details>

**9 ★ · opcional** *(salta si entendiste el último caso del ejemplo 6).* Criterio de la raíz:
(a) $\sum\left(\frac{2n+1}{3n}\right)^n$; (b) $\sum\left(1-\frac1n\right)^{n^2}$.

<details>
<summary>Solución completa</summary>

(a) $\sqrt[n]{a_n}\to\frac23$: converge. (b) $\sqrt[n]{a_n}=\left(1-\frac1n\right)^n\to\frac1e<1$: converge.

</details>

**10 ★★★.** La pelota del ejemplo 3 ($h=2$ m, cada rebote a $\frac34$ de la altura anterior,
$g=9.8$ m/s²). ¿Cuánto tiempo pasa hasta que queda quieta?

<details>
<summary>Pista 1</summary>

Caer desde una altura $H$ toma $\sqrt{2H/g}$. Si la altura del rebote $k$ es $h\left(\frac34\right)^k$,
el tiempo de ese rebote (subir y bajar) es $2\sqrt{2h/g}\,\left(\sqrt{3/4}\right)^k$.

</details>

<details>
<summary>Pista 2</summary>

Con $t_0=\sqrt{2h/g}$: $T=t_0+2t_0\sum_{k=1}^\infty r^k$ con $r=\sqrt{3/4}\approx0.866$.

</details>

<details>
<summary>Solución completa</summary>

$t_0=\sqrt{4/9.8}\approx0.639$ s y $\sum_{k\ge1}r^k=\frac{r}{1-r}\approx6.46$, así que
$T=t_0\left(1+\frac{2r}{1-r}\right)\approx0.639\cdot13.93\approx8.9$ s. Infinitos rebotes en
tiempo finito: es la paradoja de Zenón con física de verdad.

</details>

**11 ★★.** Una lámina de vidrio refleja la fracción $R=0.04$ de la intensidad en cada cara y
transmite el resto, sin absorber. La luz que atraviesa puede rebotar adentro varias veces antes
de salir. Si cada camino que sale tiene intensidad $(1-R)^2R^{2k}$ ($k$ = número de idas y
vueltas internas), ¿qué fracción total se transmite?

<details>
<summary>Solución completa</summary>

$(1-R)^2\sum_{k\ge0}R^{2k}=\frac{(1-R)^2}{1-R^2}=\frac{1-R}{1+R}=\frac{0.96}{1.04}\approx0.923$.
(Sumamos intensidades: vale cuando la luz no es coherente; con luz coherente hay que sumar
amplitudes con fase, y aparecen las franjas de interferencia que verás en Oscilaciones y Ondas.)

</details>

**12 ★★★ · para profundizar.** ¿Cuántos términos de $\sum\frac1{n^3}$ garantizan un error menor que $0.0005$?

<details>
<summary>Pista 1</summary>

$R_N\le\int_N^\infty\frac{dx}{x^3}=\frac{1}{2N^2}$.

</details>

<details>
<summary>Solución completa</summary>

$\frac1{2N^2}<0.0005\iff N^2>1000\iff N\ge32$. Comprobación: $R_{32}\approx0.00047$ (y
$R_{31}\approx0.00050$, justo en el borde).

</details>

**13 ★★.** *(Tipo parcial: verdadero o falso.)* Justifica cada una o da un contraejemplo.
(a) Si $a_n\to0$, entonces $\sum a_n$ converge.
(b) Si $a_n>0$ y $\sum a_n$ converge, entonces $\sum a_n^2$ converge.
(c) Si $\sum a_n$ y $\sum b_n$ divergen, entonces $\sum(a_n+b_n)$ diverge.
(d) Si $a_n>0$ y $\frac{a_{n+1}}{a_n}<1$ para todo $n$, entonces $\sum a_n$ converge.

<details>
<summary>Pista 1</summary>

Para (a) y (d) piensa en la armónica. Para (b): si $a_n\to0$, a partir de algún $n$ se cumple
$a_n<1$; ¿qué pasa con $a_n^2$ comparado con $a_n$?

</details>

<details>
<summary>Solución completa</summary>

(a) **Falso**: $a_n=\frac1n$.
(b) **Verdadero**: como $\sum a_n$ converge, $a_n\to0$, así que $a_n<1$ desde algún $n$ y ahí
$0<a_n^2<a_n$. Por comparación, $\sum a_n^2$ converge.
(c) **Falso**: $a_n=1$ y $b_n=-1$; la suma es $\sum0=0$.
(d) **Falso**: con $a_n=\frac1n$ la razón es $\frac{n}{n+1}<1$ siempre, pero tiende a $1$. El
criterio de la razón pide que el **límite** sea menor que 1.

</details>

## Errores comunes

- **"Los términos tienden a 0, luego la serie converge."** Falso: armónica, $\sum\ln(1+\frac1n)$.
  El criterio de divergencia solo sirve para probar divergencia.
- **Concluir algo con $L=1$** en razón o raíz. Con $L=1$ hay que cambiar de criterio.
- **Comparar al revés.** Ser menor que una serie divergente, o mayor que una convergente, no
  prueba nada.
- **Confundir la integral con la suma.** El criterio de la integral dice si converge; el valor de
  la integral no es la suma de la serie.
- **Equivocarse en el primer término de la geométrica.** $\sum_{n=1}^\infty r^n=\frac{r}{1-r}$, no $\frac1{1-r}$.

## Quiz

```{quiz} U5A · Sucesiones y series
? Suma de $\sum_{n=0}^{\infty}\left(\frac13\right)^n$:
= 3/2
> Primer término 1, razón $\frac13$: $\frac{1}{1-1/3}=\frac32$.

? Si $a_n\to0$, entonces $\sum a_n$ converge.
- [ ] Verdadero :: Piensa en la serie armónica.
- [x] Falso
> La armónica $\sum\frac1n$ tiene términos que tienden a 0 y diverge.

? La serie $\sum\frac1{n^p}$ converge exactamente cuando:
- [x] $p>1$
- [ ] $p\ge1$ :: Con $p=1$ es la armónica, que diverge.
- [ ] $p>0$ :: Con $p\le1$ el criterio de la integral da divergencia.
> Criterio de la integral con $\int_1^\infty x^{-p}\,dx$.

? Suma de $\sum_{n=1}^\infty\frac1{n(n+1)}$:
= 1
> Telescópica: $S_N=1-\frac1{N+1}$.

? Con el criterio de la razón, $\sum\frac{n^{10}}{2^n}$:
- [x] converge, porque $L=\frac12$
- [ ] diverge, porque $n^{10}$ crece :: $2^n$ crece mucho más rápido que cualquier potencia de $n$.
- [ ] no se puede decidir, porque $L=1$
> $\frac{a_{n+1}}{a_n}=\left(\frac{n+1}{n}\right)^{10}\frac12\to\frac12$.

? $\sum\frac{n^2+1}{n^4+3}$ se comporta como:
- [x] $\sum\frac1{n^2}$, luego converge
- [ ] $\sum\frac1n$, luego diverge :: Quédate con los términos dominantes de arriba y de abajo: $\frac{n^2}{n^4}$.
- [ ] $\sum1$, luego diverge
> Comparación en el límite: $\frac{a_n}{1/n^2}\to1$.
```

## Tarjetas de repaso

<details>
<summary>Sucesiones</summary>

Monótona y acotada ⇒ converge. $r^n\to0$ si $|r|<1$. $\left(1+\frac xn\right)^n\to e^x$.
Jerarquía: $\ln n\ll n^p\ll a^n\ll n!\ll n^n$.

</details>

<details>
<summary>Serie geométrica</summary>

$\sum_{n\ge0}ar^n=\frac{a}{1-r}$ si $|r|<1$. Suma = primer término / (1 − razón).

</details>

<details>
<summary>Divergencia y armónica</summary>

Si $a_n\not\to0$ diverge. Pero $a_n\to0$ no basta: $\sum\frac1n=\infty$, con $S_N\approx\ln N+0.577$.

</details>

<details>
<summary>Integral y series p</summary>

$f$ positiva y decreciente: $\sum f(n)$ y $\int^\infty f$ van juntas. $\sum\frac1{n^p}$ converge $\iff p>1$.
Residuo: $\int_{N+1}^\infty f\le R_N\le\int_N^\infty f$.

</details>

<details>
<summary>Comparación, razón y raíz</summary>

Comparación: términos dominantes → serie $p$ o geométrica. Razón/raíz: $L<1$ converge, $L>1$
diverge, $L=1$ no decide.

</details>

## Para leer más

- **Stewart**: en el capítulo de **sucesiones y series infinitas**, las secciones
  **"Sucesiones"**, **"Series"**, **"La prueba de la integral y estimación de sumas"**,
  **"Pruebas por comparación"**, **"Convergencia absoluta y las pruebas de la razón y la raíz"**
  y **"Estrategia para probar series"** (la tabla de esta unidad es una versión corta de esa
  sección).
- **Apostol**, vol. 1: el capítulo de **sucesiones, series e integrales impropias**, con las
  pruebas de convergencia demostradas con cuidado y la relación entre series e integrales.
- **Spivak**: los capítulos de **sucesiones infinitas** (incluido el teorema de la sucesión
  monótona a partir del axioma del supremo) y de **series infinitas**.
