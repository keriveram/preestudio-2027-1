# Mini-diagnóstico: Electricidad y Magnetismo

Once preguntas sobre lo que **esta materia** usa desde la primera semana (unos 15 minutos). El resultado te dice qué
repasar y si conviene hacer la página [Antes de empezar](nivelacion.ipynb) completa antes de la U01.

```{diagnostico} Mini-diagnóstico de Electricidad y Magnetismo
@tema vectores | Vectores en 3D: componentes y vector unitario | em/nivelacion.html#nivel-vectores | U01-U03 (campo de cargas puntuales)
@tema integrales | Integrales con $1/r^2$ (sustitución trigonométrica) | modulo0/repasos/kit-integrales.html | U01 (distribuciones continuas), U03
@tema energia | Energía potencial, trabajo y gravedad | em/nivelacion.html#nivel-energia | U03, U04
@tema circuitos | Circuito en serie y ley de Ohm (se repasa en la U06) | em/u06-corriente-circuitos-dc.html | U06, U10
@tema cruz | Producto cruz y regla de la mano derecha | modulo0/repasos/vectores.html | U07, U08
@tema densidades | Densidades de carga y simetría | em/nivelacion.html#nivel-integrales | U01, U02
@tema unidades | Prefijos, unidades y aproximaciones | em/nivelacion.html#nivel-aproximaciones | Todo el curso
@tema coordenadas | Coordenadas cilíndricas y esféricas | em/nivelacion.html#nivel-coordenadas | U02, U03, U08
@nivel 0.85 | Listo para empezar: ve a la U01.
@nivel 0.6 | Repasa los temas marcados en la página Antes de empezar (≈ 1 h) y luego empieza la U01.
@nivel 0 | Haz la página Antes de empezar completa (≈ 3-4 h) antes de la U01, con los mini-repasos que enlaza (sobre todo el kit de integrales).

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

? [densidades] Un disco de radio $R$ tiene densidad superficial uniforme $\sigma$. La carga de un anillo de radio $r$ y ancho $dr$ es:
- [x] $dq=\sigma\,2\pi r\,dr$
- [ ] $dq=\sigma\,dr$ :: Falta el largo del anillo, $2\pi r$.
- [ ] $dq=\sigma\,\pi r^2$ :: Esa es la carga de todo el disco de radio $r$, no del anillo.
- [ ] $dq=\sigma\,2\pi R\,dr$ :: El anillo tiene radio $r$, no $R$.
> Área del anillo: circunferencia por ancho.

? [densidades] En el eje de un anillo con carga uniforme, el campo eléctrico:
- [x] apunta a lo largo del eje: las componentes perpendiculares se cancelan
- [ ] es cero en todo el eje :: Solo es cero en el centro.
- [ ] es perpendicular al eje :: Las componentes perpendiculares de lados opuestos se anulan.
- [ ] no se puede saber sin integrar :: La simetría ya dice la dirección.
> Por eso solo hay que integrar la componente axial (U01).

? [energia] La fuerza eléctrica entre dos cargas y la gravitacional entre dos masas tienen en común que:
- [x] las dos son proporcionales a $1/r^2$
- [ ] las dos son siempre atractivas :: La eléctrica puede ser repulsiva.
- [ ] tienen la misma intensidad para un protón :: La eléctrica es $\sim10^{36}$ veces mayor.
- [ ] las dos dependen de la velocidad :: Ninguna de las dos, en reposo.
> Por eso casi todo lo de gravitación se traduce a electrostática.

? [unidades] ¿Cuántos picofaradios son $0.01\ \mu$F?
= 10000
> $1\ \mu$F $=10^6$ pF.

? [unidades] Lejos de una distribución con carga neta $Q\neq0$, su campo se parece al de:
- [x] una carga puntual $Q$
- [ ] un dipolo :: Eso pasa solo si la carga neta es cero.
- [ ] un plano infinito
- [ ] nada en particular
> Es la revisión más útil de cualquier resultado: el límite lejano.

? [coordenadas] En esféricas (convención de física), ¿cuánto vale $r$ para el punto $(2,3,6)$?
= 7
> $\sqrt{4+9+36}=7$.
```

El vector "de la fuente al punto" de la primera pregunta es la pieza central de la U01. Aquí lo
escribimos $\mathbf R=\mathbf r-\mathbf r'$ ($\mathbf r'$: dónde está la carga; $\mathbf r$: dónde se mide el
campo); Griffiths lo escribe con una r cursiva.
