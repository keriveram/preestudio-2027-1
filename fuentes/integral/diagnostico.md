# Mini-diagnóstico: Cálculo Integral

Cinco preguntas sobre lo que **esta materia** usa desde la primera semana. Si fallas alguna,
el resultado te dice qué repasar antes de la U1A.

```{diagnostico} Mini-diagnóstico de Cálculo Integral
@tema derivadas | Derivadas y regla de la cadena | modulo0/repasos/derivadas.html | Base de todas las técnicas de integración
@tema areas | Áreas y geometría | modulo0/repasos/algebra.html | U1A (sumas de Riemann), U3A
@tema sumas | Sumatorias | integral/u1a-primitivas-riemann.html | U1A, U5A
@tema limites | Límites al infinito | modulo0/repasos/limites.html | U1A, U2C (impropias), U5 (series)
@tema trig | Identidades trigonométricas | modulo0/repasos/trigonometria.html | U2B

? [derivadas] ¿Qué función tiene derivada $2x\cos(x^2)$?
- [x] $\sin(x^2)$
- [ ] $\cos(x^2)$ :: La derivada de $\cos$ lleva un signo menos.
- [ ] $x^2\sin(x^2)$ :: Deriva tu respuesta para comprobar: sale un término de más.
- [ ] $2\sin(x^2)$
> Por la regla de la cadena, $\frac{d}{dx}\sin(x^2)=\cos(x^2)\cdot 2x$. Integrar es reconocer esto al revés.

? [areas] ¿Cuál es el área del triángulo bajo $y=2x$ entre $x=0$ y $x=3$?
= 9
> Base 3, altura $2\cdot3=6$: área $\frac12\cdot3\cdot6=9$.

? [sumas] ¿Cuánto vale $\displaystyle\sum_{k=1}^{4} k^2$?
= 30
> $1+4+9+16=30$.

? [limites] ¿Cuánto vale $\displaystyle\lim_{n\to\infty}\frac{n(n+1)}{2n^2}$?
= 1/2
> Manda la potencia mayor: $\frac{n^2}{2n^2}=\frac12$.

? [trig] $\sin^2 x$ es igual a:
- [x] $\dfrac{1-\cos 2x}{2}$
- [ ] $\dfrac{1+\cos 2x}{2}$ :: Esa es $\cos^2 x$.
- [ ] $2\sin x\cos x$ :: Esa es $\sin 2x$.
- [ ] $1-\cos^2 2x$
> Sale de $\cos 2x = 1-2\sin^2x$.
```

Si fallaste la pregunta de sumatorias no hay problema: la U1A las explica desde cero.
