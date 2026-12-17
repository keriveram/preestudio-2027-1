# Mini-diagnóstico: Electricidad y Magnetismo

Cinco preguntas sobre lo que **esta materia** usa desde la primera semana. Si fallas alguna, el
resultado te dice qué repasar antes de la U01.

```{diagnostico} Mini-diagnóstico de Electricidad y Magnetismo
@tema vectores | Vectores en 3D: componentes y vector unitario | modulo0/repasos/vectores.html | U01-U03 (campo de cargas puntuales)
@tema integrales | Integrales con $1/r^2$ (sustitución trigonométrica) | integral/u2b-trigonometricas.html | U01 (distribuciones continuas), U03
@tema energia | Energía potencial y trabajo | modulo0/repasos/newton-energia.html | U03, U04
@tema circuitos | Circuito en serie y ley de Ohm (se repasa en la U06) | em/u06-corriente-circuitos-dc.html | U06, U10
@tema cruz | Producto cruz y regla de la mano derecha | modulo0/repasos/vectores.html | U07, U08

? [vectores] Una carga está en $(1,2,2)$ m y el punto de observación en el origen. ¿Cuál es el vector unitario que va **de la carga al punto**?
- [x] $-\frac13(1,2,2)$
- [ ] $\frac13(1,2,2)$ :: Ese va del punto a la carga. El vector de la fuente al punto es $\mathbf r_{\text{punto}}-\mathbf r_{\text{carga}}$.
- [ ] $(-1,-2,-2)$ :: Tiene la dirección correcta, pero no es unitario: su norma es 3.
- [ ] $-\frac15(1,2,2)$ :: La norma de $(1,2,2)$ es $\sqrt{1+4+4}=3$.
> $\mathbf R=\mathbf r-\mathbf r'=(0,0,0)-(1,2,2)$, de norma 3. En la ley de Coulomb el campo apunta en esa dirección (si la carga es positiva).

? [integrales] Calcula $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{(x^2+1)^{3/2}}$.
= 2
> Con $x=\tan\theta$: $\int_{-\pi/2}^{\pi/2}\cos\theta\,d\theta=2$. Es la integral del campo de un hilo infinito con carga (U01).

? [energia] Una fuerza conservativa hace un trabajo de $+5$ J sobre una partícula que va de $A$ a $B$. ¿Cuánto cambia la energía potencial, $U_B-U_A$ (en J)?
= -5
> $W=-\Delta U$: si la fuerza hace trabajo positivo, la energía potencial baja. En E&M: $\Delta V=-\int\mathbf E\cdot d\mathbf l$.

? [circuitos] Una batería de 12 V alimenta dos resistencias en serie de $2\ \Omega$ y $4\ \Omega$. ¿Cuál es el voltaje (en V) en la de $4\ \Omega$?
= 8
> En serie la corriente es la misma: $I=\frac{12}{2+4}=2$ A, y $V=IR=2\cdot4=8$ V (divisor de voltaje).

? [cruz] Una carga positiva se mueve con velocidad $\mathbf v=v\,\hat{\mathbf x}$ en un campo $\mathbf B=B\,\hat{\mathbf y}$ ($v,B>0$). La fuerza $q\mathbf v\times\mathbf B$ apunta en la dirección:
- [x] $+\hat{\mathbf z}$
- [ ] $-\hat{\mathbf z}$ :: Revisa el orden: $\hat{\mathbf x}\times\hat{\mathbf y}=+\hat{\mathbf z}$.
- [ ] $+\hat{\mathbf y}$ :: La fuerza es perpendicular a $\mathbf B$.
- [ ] $+\hat{\mathbf x}$ :: La fuerza es perpendicular a $\mathbf v$: no cambia la rapidez.
> $\hat{\mathbf x}\times\hat{\mathbf y}=\hat{\mathbf z}$ (mano derecha).
```

El vector "de la fuente al punto" de la primera pregunta es la pieza central de la U01. Aquí lo
escribimos $\mathbf R=\mathbf r-\mathbf r'$ ($\mathbf r'$: dónde está la carga; $\mathbf r$: dónde se mide el
campo); Griffiths lo escribe con una r cursiva.
