# Diagnóstico: Mecánica Analítica I

Once preguntas sobre lo que **esta materia** usa desde la primera semana (unos 15 minutos): Mecánica Newtoniana, derivadas
parciales, coordenadas curvilíneas, rotaciones, ecuaciones diferenciales y un poco de E&M. El resultado te dice qué repasar
y si conviene hacer la página [Antes de empezar](nivelacion.ipynb) completa antes de la [U01](u01-configuracion-ligaduras.ipynb).

```{diagnostico} Diagnóstico de Mecánica Analítica I
@tema newton | Energía, momento angular y momento de inercia (Newtoniana) | analitica/nivelacion.html#nivel-newton | U03, U11, U15
@tema parciales | Derivadas parciales y regla de la cadena | analitica/nivelacion.html#nivel-parciales | U03 (todo el curso)
@tema coordenadas | Velocidad en polares, cilíndricas y esféricas | analitica/nivelacion.html#nivel-coordenadas | U01, U03, U11
@tema rotaciones | Matrices de rotación y valores propios | analitica/nivelacion.html#nivel-rotaciones | U14, U15, U16
@tema edo | Ecuaciones diferenciales que salen de los lagrangianos | analitica/nivelacion.html#nivel-edo | U03, U10, U11
@tema lorentz | Fuerza de Lorentz y potenciales | analitica/nivelacion.html#nivel-lorentz | U05
@nivel 0.85 | Listo para empezar: ve a la U01.
@nivel 0.6 | Repasa los temas marcados en la página Antes de empezar (≈ 1.5 h) y luego empieza la U01.
@nivel 0 | Haz la página Antes de empezar completa (≈ 3 h) antes de la U01, con los mini-repasos que enlaza.

? [newton] Un bloque parte del reposo y baja sin fricción por una rampa curva desde una altura de $0.80$ m. ¿Con qué rapidez llega abajo, en m/s? ($g=9.8$ m/s²)
= 3.96 ~ 1%
> Conservación de la energía: $mgh=\frac12mv^2$, $v=\sqrt{2gh}=\sqrt{15.68}\approx3.96$ m/s. La forma de la rampa no importa: esa es la ventaja de trabajar con energías, que la mecánica analítica lleva hasta el final.

? [newton] ¿Cuál es el momento de inercia de una varilla uniforme de $3$ kg y $2$ m alrededor de un eje perpendicular que pasa por **un extremo**, en kg·m²?
= 4 ~ 1%
> $I=\frac13M\ell^2=\frac13\cdot3\cdot4=4$ kg·m². (Por el centro sería $\frac1{12}M\ell^2=1$; el teorema de Steiner suma $M(\ell/2)^2=3$.)

? [parciales] Con $L(q,\dot q)=\frac32\dot q^2-5q$, donde $q$ y $\dot q$ se tratan como variables **independientes**, ¿cuánto vale $\dfrac{\partial L}{\partial q}$?
= -5
> Al derivar respecto a $q$, el término $\frac32\dot q^2$ es una constante. En mecánica analítica, $q$ y $\dot q$ son dos variables distintas de $L$; solo después, al derivar respecto al tiempo, se recuerda que una es la derivada de la otra.

? [parciales] Una partícula se mueve sobre un círculo de radio $2$ con ángulo $\theta(t)=t^2$, así que $x=2\cos\theta(t)$. ¿Cuánto vale $\dot x$ en $t=1$? (tres cifras)
= -3.37 ~ 1%
> Regla de la cadena: $\dot x=-2\sin\theta\,\dot\theta=-2\sin(t^2)\cdot2t$. En $t=1$: $-4\sin1\approx-3.37$.

? [coordenadas] En polares, una partícula tiene $r=2$, $\dot r=1$ y $\dot\theta=3$ (en unidades SI). ¿Cuánto vale $v^2$?
= 37
> $v^2=\dot r^2+r^2\dot\theta^2=1+4\cdot9=37$. El término $r^2\dot\theta^2$ es el que más se olvida.

? [coordenadas] ¿Cuál es el cuadrado de la rapidez en coordenadas esféricas $(r,\theta,\phi)$, con $\theta$ el ángulo polar?
- [x] $\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2$
- [ ] $\dot r^2+r^2\dot\theta^2+r^2\dot\phi^2$ :: Al girar en $\phi$, el radio del círculo que se recorre es $r\sin\theta$, no $r$.
- [ ] $\dot r^2+\dot\theta^2+\dot\phi^2$ :: Los ángulos no tienen unidades de longitud: cada $\dot\theta$ va multiplicado por un radio.
- [ ] $\dot r^2+r^2\sin^2\theta\,\dot\theta^2+r^2\dot\phi^2$ :: El $\sin\theta$ acompaña al ángulo azimutal $\phi$, no al polar.
> Cada desplazamiento elemental es $dr$, $r\,d\theta$ y $r\sin\theta\,d\phi$, perpendiculares entre sí.

? [rotaciones] ¿Cuál de estas matrices es una **rotación** del plano?
- [x] $\begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$
- [ ] $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ :: Es un cizallamiento: no conserva longitudes ($R^TR\ne I$).
- [ ] $\begin{pmatrix}2&0\\0&2\end{pmatrix}$ :: Duplica las longitudes.
- [ ] $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ :: Es ortogonal pero tiene determinante $-1$: es una reflexión.
> Una rotación cumple $R^TR=I$ y $\det R=1$: $0.6^2+0.8^2=1$ y $\det=0.36+0.64=1$. Es la rotación de $\arccos0.6\approx53°$.

? [rotaciones] ¿Cuál es el **mayor** valor propio de la matriz simétrica $\begin{pmatrix}2&1\\1&2\end{pmatrix}$?
= 3
> $\det\begin{pmatrix}2-\lambda&1\\1&2-\lambda\end{pmatrix}=(2-\lambda)^2-1=0$ da $\lambda=1$ y $\lambda=3$, con vectores propios $(1,-1)$ y $(1,1)$. Así se hallan los ejes principales de un cuerpo rígido (U15).

? [edo] ¿Cuál es el período de las soluciones de $\ddot x+4x=0$? (cuatro cifras)
= 3.1416 ~ 0.5% | π
> $\omega=2$, $T=\frac{2\pi}\omega=\pi\approx3.1416$.

? [edo] Si $\dot x=-3x$ con $x(0)=2$, ¿cuánto vale $x(1)$? (tres cifras)
= 0.0996 ~ 1%
> $x(t)=2e^{-3t}$, así que $x(1)=2e^{-3}\approx0.0996$.

? [lorentz] Un protón ($q=1.6\times10^{-19}$ C) se mueve a $10^6$ m/s perpendicular a un campo magnético de $0.5$ T. ¿Cuál es la magnitud de la fuerza, en unidades de $10^{-14}$ N?
= 8 ~ 1%
> $F=qvB=1.6\times10^{-19}\cdot10^6\cdot0.5=8\times10^{-14}$ N, perpendicular a la velocidad: no hace trabajo.
```

Las derivadas parciales y la velocidad en coordenadas curvilíneas son los dos prerrequisitos que más pesan: si fallaste
esas preguntas, haz las secciones correspondientes de [Antes de empezar](nivelacion.ipynb) **antes** de la U03, porque todo
el curso consiste en escribir $T$ en coordenadas generalizadas y derivarla.
