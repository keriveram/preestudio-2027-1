# Mini-diagnóstico: Cálculo Vectorial

Once preguntas sobre lo que **esta materia** usa desde la primera semana (unos 15 minutos). El resultado te dice qué
repasar y si conviene hacer la página [Antes de empezar](nivelacion.ipynb) completa antes de la U01.

```{diagnostico} Mini-diagnóstico de Cálculo Vectorial
@tema vectores | Producto punto, cruz y proyecciones | vectorial/nivelacion.html#nivel-vectores | U01-U10 (todo el curso)
@tema parciales | Derivar con varias letras | modulo0/repasos/derivadas.html | U01, U02
@tema iteradas | Integrales definidas | vectorial/nivelacion.html#nivel-integrales | U04, U05
@tema parametrizacion | Curvas parametrizadas | modulo0/repasos/trigonometria.html | U06, U09
@tema determinantes | Determinantes y producto cruz | modulo0/repasos/sistemas-valores-propios.html | U05 (jacobiano), U08, U09
@tema geometria | Planos y cuádricas | vectorial/nivelacion.html#nivel-geometria | U01, U04, U05, U09
@tema nivel | Curvas de nivel | vectorial/nivelacion.html#nivel-nivel | U01, U02
@tema polares | Coordenadas polares | vectorial/nivelacion.html#nivel-polares | U04, U05
@nivel 0.85 | Listo para empezar: ve a la U01.
@nivel 0.6 | Repasa los temas marcados en la página Antes de empezar (≈ 1 h) y luego empieza la U01.
@nivel 0 | Haz la página Antes de empezar completa (≈ 3-4 h) antes de la U01, junto con los mini-repasos que enlaza.

? [vectores] ¿Qué ángulo (en grados) forman $\mathbf u=(1,1,0)$ y $\mathbf v=(1,0,1)$?
= 60
> $\cos\theta=\frac{\mathbf u\cdot\mathbf v}{|\mathbf u||\mathbf v|}=\frac{1}{\sqrt2\sqrt2}=\frac12$, así que $\theta=60°$.

? [parciales] Si $f(x,y)=x^2y+\sin y$ y tratas $y$ como una constante, la derivada de $f$ respecto a $x$ es:
- [x] $2xy$
- [ ] $2xy+\cos y$ :: $\sin y$ es una constante si $y$ está fija: su derivada respecto a $x$ es 0.
- [ ] $x^2+\cos y$ :: Esa es la derivada respecto a $y$.
- [ ] $2x$
> Es la derivada parcial $\frac{\partial f}{\partial x}$: se deriva como si $y$ fuera un número.

? [iteradas] Calcula $\displaystyle\int_0^1\left(\int_0^2 xy\,dy\right)dx$.
= 1
> Adentro: $\int_0^2xy\,dy=x\cdot\frac{y^2}{2}\Big|_0^2=2x$. Afuera: $\int_0^12x\,dx=1$.

? [parametrizacion] La curva $\mathbf r(t)=(3\cos t,\,3\sin t)$, $0\le t\le\pi$, es:
- [x] media circunferencia de radio 3, recorrida de $(3,0)$ a $(-3,0)$ por arriba
- [ ] una circunferencia completa de radio 3 :: Con $0\le t\le\pi$ solo se recorre la mitad.
- [ ] media circunferencia de radio 3 por debajo del eje $x$ :: Para $0<t<\pi$, $\sin t>0$: $y>0$.
- [ ] un segmento de $(3,0)$ a $(-3,0)$
> $x^2+y^2=9$ y $y=3\sin t\ge0$.

? [determinantes] $(1,0,2)\times(0,1,1)$ es:
- [x] $(-2,-1,1)$
- [ ] $(2,1,-1)$ :: Es el resultado con el orden invertido: $\mathbf v\times\mathbf u=-\mathbf u\times\mathbf v$.
- [ ] $(0,0,2)$
- [ ] $3$ :: El producto cruz es un vector; el número sería el producto punto (que aquí vale 2).
> Determinante con $\mathbf i,\mathbf j,\mathbf k$ en la primera fila: $\mathbf i(0-2)-\mathbf j(1-0)+\mathbf k(1-0)$.

? [vectores] ¿Cuál es la componente de $\mathbf u=(3,4,0)$ en la dirección de $\mathbf v=(0,1,0)$?
= 4
> $\frac{\mathbf u\cdot\mathbf v}{|\mathbf v|}=4$.

? [geometria] Un vector normal al plano $2x-y+5z=3$ es:
- [x] $(2,-1,5)$
- [ ] $(2,-1,3)$ :: El 3 solo desplaza el plano.
- [ ] $(1,2,0)$ :: Ese es paralelo al plano (su producto punto con la normal es 0).
- [ ] $(0,0,1)$
> Los coeficientes de $x,y,z$ son la normal.

? [geometria] En el espacio, la ecuación $y^2+z^2=1$ describe:
- [x] un cilindro alrededor del eje $x$
- [ ] una circunferencia :: En 3D, la variable que falta ($x$) queda libre.
- [ ] una esfera :: Faltaría $x^2$.
- [ ] un cono
> La circunferencia del plano $yz$ se repite para todo $x$.

? [nivel] Las curvas de nivel de $f(x,y)=x^2-y^2$ son:
- [x] hipérbolas
- [ ] circunferencias :: Esas son las de $x^2+y^2$.
- [ ] rectas paralelas :: Esas son las de una función lineal.
- [ ] parábolas
> $x^2-y^2=c$; con $c=0$, las dos rectas $y=\pm x$.

? [polares] ¿Cómo se escribe en polares la circunferencia $x^2+y^2=2x$?
- [x] $r=2\cos\theta$
- [ ] $r=2$ :: Esa es la centrada en el origen.
- [ ] $r=2\sin\theta$ :: Esa es $x^2+y^2=2y$.
- [ ] $\theta=2$
> $r^2=2r\cos\theta$.

? [polares] ¿Qué rango de $\theta$ describe el primer cuadrante?
- [x] $0\le\theta\le\frac\pi2$
- [ ] $0\le\theta\le\pi$ :: Ese es el semiplano superior.
- [ ] $0\le\theta\le2\pi$ :: Ese es todo el plano.
- [ ] $-\frac\pi2\le\theta\le\frac\pi2$ :: Ese es el semiplano derecho.
> $x\ge0$ y $y\ge0$.
```

El producto cruz y el determinante reaparecen en el jacobiano (U05) y en el vector normal a una
superficie (U09); el producto punto, en casi todas las unidades.
