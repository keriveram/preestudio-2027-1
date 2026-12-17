# Formulario · Cálculo Integral

Una página para imprimir (en el navegador: *Imprimir → Guardar como PDF*; la barra lateral y los
botones no salen). Cada fórmula está explicada en su unidad.

:::{container} formulario

## Integral y teorema fundamental

$\displaystyle\int_a^bf\,dx=\lim_{n\to\infty}\sum_{i=1}^nf(x_i^*)\,\Delta x$, $\Delta x=\frac{b-a}n$.

$\sum_{i=1}^n i=\frac{n(n+1)}2$, $\sum i^2=\frac{n(n+1)(2n+1)}6$, $\sum i^3=\left[\frac{n(n+1)}2\right]^2$.

**TFC 1:** $\frac{d}{dx}\int_a^{g(x)}f(t)\,dt=f(g(x))\,g'(x)$. **TFC 2:** $\int_a^bf=F(b)-F(a)$.

Valor medio: $\bar f=\frac1{b-a}\int_a^bf=f(c)$ para algún $c\in[a,b]$.

## Primitivas básicas

$\int x^n=\frac{x^{n+1}}{n+1}$ ($n\ne-1$) · $\int\frac{dx}x=\ln|x|$ · $\int e^x=e^x$ · $\int a^x=\frac{a^x}{\ln a}$

$\int\sin=-\cos$ · $\int\cos=\sin$ · $\int\sec^2=\tan$ · $\int\sec\tan=\sec$ · $\int\csc^2=-\cot$

$\int\tan=\ln|\sec x|$ · $\int\sec=\ln|\sec x+\tan x|$ · $\int\sinh=\cosh$ · $\int\cosh=\sinh$

$\int\frac{dx}{a^2+x^2}=\frac1a\arctan\frac xa$ · $\int\frac{dx}{\sqrt{a^2-x^2}}=\arcsin\frac xa$

## Técnicas

**Sustitución:** $\int f(g(x))g'(x)\,dx=\int f(u)\,du$ (cambia los límites).

**Partes:** $\int u\,dv=uv-\int v\,du$; $u$ = lo que se simplifica al derivar (log, arco, polinomio).

$\sin^2x=\frac{1-\cos2x}2$, $\cos^2x=\frac{1+\cos2x}2$, $\sin x\cos x=\frac{\sin2x}{2}$.

$\int_0^{2\pi}\sin mx\sin nx\,dx=\int_0^{2\pi}\cos mx\cos nx\,dx=\pi\,\delta_{mn}$ ($m,n\ge1$); $\int_0^{2\pi}\sin mx\cos nx\,dx=0$.

| Raíz | Sustitución | Identidad |
|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin\theta$ | $1-\sin^2=\cos^2$ |
| $\sqrt{a^2+x^2}$ | $x=a\tan\theta$ | $1+\tan^2=\sec^2$ |
| $\sqrt{x^2-a^2}$ | $x=a\sec\theta$ | $\sec^2-1=\tan^2$ |

**Fracciones parciales** (grado arriba < grado abajo): $\frac{A}{x-a}$; $(x-a)^2\to\frac{A}{x-a}+\frac{B}{(x-a)^2}$; $x^2+bx+c$ irreducible $\to\frac{Bx+C}{x^2+bx+c}$.

**Weierstrass:** $t=\tan\frac x2$, $\sin x=\frac{2t}{1+t^2}$, $\cos x=\frac{1-t^2}{1+t^2}$, $dx=\frac{2\,dt}{1+t^2}$.

## Numérica ($h=\frac{b-a}{n}$)

Trapecio: $\frac h2[f_0+2f_1+\cdots+2f_{n-1}+f_n]$, error $\le\frac{K_2(b-a)h^2}{12}$.

Simpson ($n$ par): $\frac h3[f_0+4f_1+2f_2+\cdots+4f_{n-1}+f_n]$, error $\le\frac{K_4(b-a)h^4}{180}$.

## Impropias

$\int_1^\infty\frac{dx}{x^p}$ converge $\iff p>1$; $\int_0^1\frac{dx}{x^p}$ converge $\iff p<1$. $\int_0^\infty e^{-ax}dx=\frac1a$.

## Aplicaciones

Área: $\int_a^b(f-g)\,dx$. Discos: $\pi\int R^2$. Arandelas: $\pi\int(R^2-r^2)$. Cascarones: $2\pi\int(\text{radio})(\text{altura})$.

Arco: $\int\sqrt{1+f'^2}\,dx$. Superficie: $2\pi\int f\sqrt{1+f'^2}\,dx$.

Centro de masa: $\bar x=\frac{\int x\,dm}{\int dm}$; lámina: $\bar x=\frac1A\int x(f-g)$, $\bar y=\frac1A\int\frac{f^2-g^2}{2}$.

Trabajo: $W=\int F\,dx$; resorte $\frac12k(x_2^2-x_1^2)$. Bombeo: $\int\rho g\,A(y)\,(\text{distancia})\,dy$.

EDO separable: $\int\frac{dy}{h(y)}=\int g(x)\,dx$. $y'=ky\Rightarrow y=y_0e^{kt}$. Enfriamiento: $T=T_a+(T_0-T_a)e^{-kt}$.

## Polares

$x=r\cos\theta$, $y=r\sin\theta$, $r^2=x^2+y^2$. Área $\frac12\int r^2\,d\theta$. Arco $\int\sqrt{r^2+r'^2}\,d\theta$.

Cónica con foco en el origen: $r=\frac{p}{1+e\cos\theta}$ (elipse $e<1$, parábola $e=1$, hipérbola $e>1$).

## Paramétricas

$\frac{dy}{dx}=\frac{y'(t)}{x'(t)}$, $\frac{d^2y}{dx^2}=\frac{\frac{d}{dt}(dy/dx)}{x'(t)}$. Área $\int y\,x'\,dt$ ($x$ creciendo). Arco $\int\sqrt{x'^2+y'^2}\,dt$. Superficie $2\pi\int y\sqrt{x'^2+y'^2}\,dt$.

Cicloide $x=a(t-\sin t)$, $y=a(1-\cos t)$: un arco tiene área $3\pi a^2$ y longitud $8a$.

## Series

Geométrica: $\sum_{n\ge0}ar^n=\frac a{1-r}$ si $|r|<1$. Serie $p$: $\sum\frac1{n^p}$ converge $\iff p>1$.

Divergencia: $a_n\not\to0\Rightarrow$ diverge. Integral: $\sum f(n)\sim\int^\infty f$; $\int_{N+1}^\infty f\le R_N\le\int_N^\infty f$.

Comparación (directa / en el límite). Razón o raíz: $L<1$ converge (abs.), $L>1$ diverge, $L=1$ ?

Leibniz: $b_n\downarrow0\Rightarrow\sum(-1)^nb_n$ converge, $|R_N|\le b_{N+1}$.

Potencias: radio con la razón; **extremos aparte**. Se derivan e integran término a término.

Taylor: $f(x)=\sum\frac{f^{(n)}(a)}{n!}(x-a)^n$, $|R_n|\le\frac{M|x-a|^{n+1}}{(n+1)!}$.

$e^x=\sum\frac{x^n}{n!}$ · $\sin x=\sum\frac{(-1)^nx^{2n+1}}{(2n+1)!}$ · $\cos x=\sum\frac{(-1)^nx^{2n}}{(2n)!}$

$\ln(1+x)=\sum_{n\ge1}\frac{(-1)^{n-1}x^n}n$ ($-1<x\le1$) · $(1+x)^k=\sum\binom knx^n$ ($|x|<1$) · $\frac1{1-x}=\sum x^n$

:::
