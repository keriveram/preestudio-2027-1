# Mini-diagnóstico: Cálculo Vectorial

Cinco preguntas sobre lo que **esta materia** usa desde la primera semana. Si fallas alguna,
el resultado te dice qué repasar antes de la U01.

```{diagnostico} Mini-diagnóstico de Cálculo Vectorial
@tema vectores | Producto punto y ángulos | modulo0/repasos/vectores.html | U01-U10 (todo el curso)
@tema parciales | Derivar con varias letras | modulo0/repasos/derivadas.html | U01, U02
@tema iteradas | Integrales definidas | integral/u1b-tfc-numerica.html | U04, U05
@tema parametrizacion | Curvas parametrizadas | modulo0/repasos/trigonometria.html | U06, U09
@tema determinantes | Determinantes y producto cruz | modulo0/repasos/sistemas-valores-propios.html | U05 (jacobiano), U08, U09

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
```

El producto cruz y el determinante reaparecen en el jacobiano (U05) y en el vector normal a una
superficie (U09); el producto punto, en casi todas las unidades.
