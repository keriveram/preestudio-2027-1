# Mini-diagnóstico: Oscilaciones y Ondas

Once preguntas sobre lo que **esta materia** usa desde la primera semana (unos 15 minutos). El resultado te dice qué
repasar y si conviene hacer la página [Antes de empezar](nivelacion.ipynb) completa antes de los pre-módulos P1 y P2.

```{diagnostico} Mini-diagnóstico de Oscilaciones y Ondas
@tema complejos | Números complejos y fórmula de Euler | oscilaciones/nivelacion.html#nivel-complejos | P1, U02, U08 (todo el curso)
@tema derivadas | Derivar exponenciales y senos | modulo0/repasos/derivadas.html | P2, U01
@tema hooke | Movimiento armónico simple y energía | oscilaciones/nivelacion.html#nivel-mas | U01, U03
@tema propios | Valores y vectores propios | oscilaciones/nivelacion.html#nivel-propios | U03, U05
@tema trigo | Identidades trigonométricas | oscilaciones/nivelacion.html#nivel-trig | U03 (pulsaciones), U08
@tema aprox | Aproximación de ángulo pequeño | oscilaciones/nivelacion.html#nivel-aprox | U01
@tema ortogonal | Integrales de senos y cosenos | oscilaciones/nivelacion.html#nivel-ortogonal | U08A
@nivel 0.85 | Listo para empezar: ve al P1 (o directo al P2 si los complejos están frescos).
@nivel 0.6 | Repasa los temas marcados en la página Antes de empezar (≈ 1 h) y luego empieza el P1.
@nivel 0 | Haz la página Antes de empezar completa (≈ 3 h) antes del P1, con los mini-repasos que enlaza.

? [complejos] ¿Cuál es el módulo de $z=3+4i$?
= 5
> $|z|=\sqrt{3^2+4^2}=5$.

? [trigo] La suma $\cos a+\cos b$ es igual a:
- [x] $2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$
- [ ] $\cos(a+b)$ :: El coseno no es lineal: $\cos0+\cos0=2\neq\cos0$.
- [ ] $2\cos\frac{a+b}{2}$ :: Falta el factor que depende de la diferencia.
- [ ] $2\sin\frac{a+b}{2}\sin\frac{a-b}{2}$ :: Esa (con un signo menos) es $\cos b-\cos a$.
> Es la identidad de suma a producto; con $a=\omega_1t$, $b=\omega_2t$ da las pulsaciones de la U03.

? [derivadas] Si $x(t)=A\cos(\omega t)$, ¿a qué es igual $\ddot x$?
- [x] $-\omega^2x$
- [ ] $\omega^2x$ :: Derivar el coseno dos veces cambia el signo.
- [ ] $-\omega x$ :: Cada derivada saca un factor $\omega$.
- [ ] $-A\omega\sin(\omega t)$ :: Esa es la primera derivada.
> $\dot x=-A\omega\sin\omega t$, $\ddot x=-A\omega^2\cos\omega t=-\omega^2x$.

? [hooke] Un resorte de $k=200$ N/m se estira $0.1$ m. ¿Cuánta energía guarda, en J?
= 1
> $\frac12kx^2=\frac12\cdot200\cdot0.01$.

? [propios] Los valores propios de $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ son:
- [x] $1$ y $3$
- [ ] $2$ y $2$ :: Esos son los de la diagonal, pero la matriz no es diagonal.
- [ ] $1$ y $2$ :: $\det(A-\lambda I)=(2-\lambda)^2-1$.
- [ ] $0$ y $4$
> $(2-\lambda)^2=1$, $\lambda=1,3$, con vectores $(1,-1)$ y $(1,1)$: así se ven los modos normales de la U03.

? [complejos] $e^{i\pi/2}$ es igual a:
- [x] $i$
- [ ] $1$ :: $e^{i0}=1$; $e^{i\pi/2}=\cos\frac\pi2+i\sin\frac\pi2$.
- [ ] $-1$ :: Ese es $e^{i\pi}$.
- [ ] $\frac\pi2$ :: El exponente es un ángulo, no el resultado.
> Fórmula de Euler: $e^{i\theta}=\cos\theta+i\sin\theta$.

? [hooke] Una masa de $0.5$ kg en un resorte de $k=50$ N/m oscila. ¿Cuál es su frecuencia angular $\omega$, en rad/s?
= 10
> $\omega=\sqrt{k/m}=\sqrt{100}$.

? [hooke] En un oscilador armónico sin fricción, cuando la masa pasa por el equilibrio:
- [x] la energía cinética es máxima y la potencial es mínima
- [ ] las dos energías son máximas :: La suma es constante.
- [ ] la velocidad es cero :: Eso pasa en los extremos.
- [ ] la aceleración es máxima :: $a=-\omega^2x=0$ en el equilibrio.
> Toda la energía es cinética en $x=0$.

? [aprox] Para un ángulo pequeño (en radianes), $\sin\theta\approx$:
- [x] $\theta$
- [ ] $1$ :: Esa es la aproximación de $\cos\theta$ a orden cero.
- [ ] $\theta^2/2$ :: Esa es la de $1-\cos\theta$.
- [ ] $0$
> Es lo que convierte el péndulo en un oscilador armónico.

? [ortogonal] ¿Cuánto vale $\displaystyle\int_0^{2\pi}\sin(2x)\cos(3x)\,dx$?
= 0 ~ 1e-9
> Seno por coseno sobre un período completo: siempre cero. Es la ortogonalidad de Fourier (U08A).

? [ortogonal] ¿Cuánto vale $\displaystyle\int_0^{2\pi}\sin^2(3x)\,dx$?
= pi | π
> $\sin^2=\frac{1-\cos6x}{2}$: el coseno integra cero y queda $\frac12\cdot2\pi$.
```

Los complejos y los valores propios son los dos prerrequisitos que más pesan: si fallaste esas preguntas, haz la sección
correspondiente de [Antes de empezar](nivelacion.ipynb) **antes** del P1.
