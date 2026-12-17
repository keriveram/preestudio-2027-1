# Mini-diagnóstico: Cálculo Integral

Once preguntas sobre lo que **esta materia** usa desde la primera semana (unos 15 minutos). El resultado te dice qué
repasar y si conviene hacer la página [Antes de empezar](nivelacion.ipynb) completa antes de la U1A.

```{diagnostico} Mini-diagnóstico de Cálculo Integral
@tema derivadas | Derivadas y regla de la cadena | integral/nivelacion.html#nivel-derivadas | Base de todas las técnicas de integración
@tema areas | Áreas y geometría | modulo0/repasos/algebra.html | U1A (sumas de Riemann), U3A
@tema sumas | Sumatorias y áreas | integral/nivelacion.html#nivel-sumatorias | U1A, U5A
@tema limites | Límites al infinito | modulo0/repasos/limites.html | U1A, U2C (impropias), U5 (series)
@tema trig | Identidades trigonométricas y valor medio | integral/nivelacion.html#nivel-trig | U2B, U1B
@tema algebra | División, fracciones y completar el cuadrado | integral/nivelacion.html#nivel-algebra | U2B, U2C
@tema funciones | Exponencial, logaritmo y trigonométricas inversas | modulo0/repasos/funciones-elementales.html | U2, U3, U5
@nivel 0.85 | Listo para empezar: ve a la U1A.
@nivel 0.6 | Repasa los temas marcados en la página Antes de empezar (≈ 1 h) y luego empieza la U1A.
@nivel 0 | Haz la página Antes de empezar completa (≈ 3-4 h) antes de la U1A. Vale la pena: el curso entero es reconocer derivadas al revés.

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

? [derivadas] La derivada de $\arcsin x$ es:
- [x] $\dfrac{1}{\sqrt{1-x^2}}$
- [ ] $\dfrac{1}{1+x^2}$ :: Esa es la de $\arctan x$.
- [ ] $\dfrac{1}{\cos x}$ :: $\arcsin$ no es $\frac{1}{\sin}$.
- [ ] $-\dfrac{1}{\sqrt{1-x^2}}$ :: Esa es la de $\arccos x$.
> Se deduce derivando $\sin(\arcsin x)=x$.

? [funciones] ¿Cuál es la derivada de $\ln(x^2+1)$ evaluada en $x=1$?
= 1
> $\frac{2x}{x^2+1}$ en $x=1$ vale $\frac22$.

? [algebra] Al dividir $\dfrac{x^2+3x+5}{x+1}$ se obtiene cociente $x+2$ y residuo:
= 3
> $(x+1)(x+2)=x^2+3x+2$; falta $3$.

? [algebra] $x^2+2x+5$ escrito completando el cuadrado es:
- [x] $(x+1)^2+4$
- [ ] $(x+2)^2+1$ :: Se toma la **mitad** del coeficiente de $x$.
- [ ] $(x+1)^2+5$ :: $(x+1)^2$ ya aporta un $1$.
- [ ] $(x-1)^2+4$ :: Revisa el signo.
> $x^2+2x+1+4$.

? [trig] Si $F'(x)=G'(x)$ en todo un intervalo, entonces en ese intervalo:
- [x] $F(x)-G(x)$ es una constante
- [ ] $F(x)=G(x)$ :: Pueden diferir en una constante, como $x^2$ y $x^2+5$.
- [ ] $F$ y $G$ son constantes
- [ ] no se puede decir nada
> Es consecuencia del teorema del valor medio y la razón del $+C$.

? [funciones] La gráfica de $y=e^{-x}$:
- [x] decrece, es siempre positiva y tiende a 0 cuando $x\to\infty$
- [ ] cruza el eje $x$ en $x=1$ :: Una exponencial nunca vale cero.
- [ ] es la de $\ln x$ reflejada :: Esa sería $e^x$ reflejada en la recta $y=x$.
- [ ] crece sin límite :: Esa es $e^x$.
> El área bajo ella desde 0 hasta infinito vale 1 (integral impropia de la U2C).
```

Si fallaste la pregunta de sumatorias no hay problema: la U1A las explica desde cero. Para todo lo demás, la página
[Antes de empezar](nivelacion.ipynb) trae un repaso corto de cada tema.
