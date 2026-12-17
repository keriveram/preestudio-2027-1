# Diagnóstico general de prerrequisitos

Este diagnóstico mira **qué tan frescos** están los prerrequisitos de las cinco materias. No es
una nota: es un mapa de qué repasar antes de empezar.

- Son **24 preguntas**, 3 por tema. Tómate unos **20-25 minutos**, sin calculadora salvo para
  las cuentas numéricas, y sin buscar nada: el objetivo es ver qué recuerdas hoy.
- Si no sabes una, déjala en blanco. Una respuesta adivinada esconde lo que hay que repasar.
- Al final pulsa **Calificar**: verás tus aciertos por tema y un enlace al mini-repaso de cada
  tema flojo.
- Las respuestas numéricas aceptan coma o punto (`0,25` o `0.25`) y expresiones como `1/4`,
  `pi/2` o `sqrt(2)`.

```{diagnostico} Diagnóstico general (24 preguntas)
@tema limites | Límites | modulo0/repasos/limites.html | Integral (Riemann, impropias, series), Vectorial
@tema derivadas | Derivadas | modulo0/repasos/derivadas.html | Todas
@tema trigonometria | Trigonometría | modulo0/repasos/trigonometria.html | Integral (sustitución trigonométrica), Oscilaciones, E&M
@tema algebra | Álgebra | modulo0/repasos/algebra.html | Integral (fracciones parciales), todas
@tema vectores | Vectores | modulo0/repasos/vectores.html | Vectorial, E&M
@tema complejos | Números complejos | modulo0/repasos/complejos.html | Oscilaciones (fasores), E&M (corriente alterna)
@tema newton | Newton y energía | modulo0/repasos/newton-energia.html | E&M, Oscilaciones
@tema lineal | Sistemas lineales y valores propios | modulo0/repasos/sistemas-valores-propios.html | Oscilaciones (modos normales), Vectorial

? [limites] Calcula $\displaystyle\lim_{x\to 0}\frac{\sin(3x)}{x}$.
= 3
> Escribe $\frac{\sin 3x}{x} = 3\cdot\frac{\sin 3x}{3x}$ y usa $\lim_{u\to0}\frac{\sin u}{u}=1$.

? [limites] Calcula $\displaystyle\lim_{x\to \infty}\frac{2x^2+1}{5x^2-x}$.
= 2/5
> Divide numerador y denominador entre $x^2$: queda $\frac{2+1/x^2}{5-1/x}\to\frac25$.

? [limites] Si $\lim_{x\to a^-} f(x) = 1$ y $\lim_{x\to a^+} f(x)=3$, entonces:
- [x] $\lim_{x\to a} f(x)$ no existe.
- [ ] $\lim_{x\to a} f(x) = 2$. :: El límite no es un promedio de los laterales.
- [ ] $\lim_{x\to a} f(x) = 1$, porque se toma el lateral izquierdo.
- [ ] No se puede decir nada sin conocer $f(a)$. :: El valor $f(a)$ no influye en el límite.
> El límite existe solo si los dos límites laterales existen y son iguales.

? [derivadas] ¿Cuál es la derivada de $x^2 e^{3x}$?
- [x] $2x\,e^{3x}+3x^2e^{3x}$
- [ ] $6x\,e^{3x}$ :: No se pueden derivar los factores por separado y multiplicar.
- [ ] $2x\,e^{3x}$ :: Falta derivar el segundo factor (regla del producto).
- [ ] $x^2e^{3x}$ :: Recuerda la regla de la cadena para $e^{3x}$.
> Regla del producto: $(uv)'=u'v+uv'$ con $u=x^2$, $v=e^{3x}$ y $v' = 3e^{3x}$ por la regla de la cadena.

? [derivadas] Si $f(x)=\ln(\cos x)$, entonces $f'(x)$ es:
- [x] $-\tan x$
- [ ] $\dfrac{1}{\cos x}$ :: Falta multiplicar por la derivada de $\cos x$ (regla de la cadena).
- [ ] $\tan x$ :: Revisa el signo: $(\cos x)' = -\sin x$.
- [ ] $-\sin x\,\ln(\cos x)$
> $f'(x) = \frac{1}{\cos x}\cdot(-\sin x) = -\tan x$.

? [derivadas] ¿Cuál es la pendiente de la recta tangente a $y=\sqrt{x}$ en $x=4$?
= 1/4
> $y' = \frac{1}{2\sqrt x}$, y en $x=4$ vale $\frac{1}{4}$.

? [trigonometria] ¿A qué es igual $\cos^2\theta$?
- [x] $\dfrac{1+\cos 2\theta}{2}$
- [ ] $\dfrac{1-\cos 2\theta}{2}$ :: Esa es la fórmula de $\sin^2\theta$.
- [ ] $1+\sin^2\theta$
- [ ] $2\cos\theta$
> De $\cos 2\theta = 2\cos^2\theta - 1$ se despeja $\cos^2\theta = \frac{1+\cos2\theta}{2}$. Se usa muchísimo en integrales.

? [trigonometria] Calcula $\sin(\pi/6)+\cos(\pi/3)$.
= 1
> $\sin 30° = \frac12$ y $\cos 60° = \frac12$.

? [trigonometria] ¿Cuál es el periodo de $f(t)=\sin(4t)$?
= pi/2 | π/2
> $\sin(4t)$ completa un ciclo cuando $4t$ avanza $2\pi$, es decir, cuando $t$ avanza $\frac{2\pi}{4}=\frac{\pi}{2}$.

? [algebra] Simplifica $\dfrac{1}{x-1}-\dfrac{1}{x+1}$.
- [x] $\dfrac{2}{x^2-1}$
- [ ] $\dfrac{-2}{x^2-1}$ :: Revisa el signo al restar los numeradores.
- [ ] $0$
- [ ] $\dfrac{2x}{x^2-1}$
> Común denominador $(x-1)(x+1)=x^2-1$: el numerador es $(x+1)-(x-1)=2$.

? [algebra] Al completar el cuadrado, $x^2+6x+13$ es igual a:
- [x] $(x+3)^2+4$
- [ ] $(x+3)^2+13$ :: Al sumar $9$ para completar el cuadrado hay que restarlo.
- [ ] $(x+6)^2-23$ :: Se toma la mitad del coeficiente de $x$.
- [ ] $(x-3)^2+4$
> $x^2+6x+13 = (x^2+6x+9)+4 = (x+3)^2+4$. Esto aparece en integrales con $\sqrt{x^2+6x+13}$.

? [algebra] Si $e^{2x}=5$, ¿cuánto vale $x$?
= ln(5)/2 | ln(5)/2 ≈ 0.805
> Toma logaritmo natural: $2x = \ln 5$.

? [vectores] Sean $\mathbf a=(1,2,2)$ y $\mathbf b=(2,0,-1)$. Calcula $\mathbf a\cdot\mathbf b$.
= 0 ~ 0.001
> $1\cdot2+2\cdot0+2\cdot(-1)=0$: los vectores son perpendiculares.

? [vectores] ¿Cuánto es $\hat{\mathbf x}\times\hat{\mathbf y}$?
- [x] $\hat{\mathbf z}$
- [ ] $-\hat{\mathbf z}$ :: Revisa la regla de la mano derecha: $x\to y$ gira hacia $+z$.
- [ ] $\mathbf 0$ :: El producto cruz de vectores perpendiculares no es cero.
- [ ] $1$ :: El producto cruz da un vector, no un número.
> Regla de la mano derecha: $\hat{\mathbf x}\times\hat{\mathbf y}=\hat{\mathbf z}$, $\hat{\mathbf y}\times\hat{\mathbf z}=\hat{\mathbf x}$, $\hat{\mathbf z}\times\hat{\mathbf x}=\hat{\mathbf y}$.

? [vectores] ¿Cuál es la norma del vector $(3, 4, 12)$?
= 13
> $\sqrt{9+16+144}=\sqrt{169}=13$.

? [complejos] ¿Cuánto es $(1+i)^2$?
- [x] $2i$
- [ ] $2$ :: Recuerda que $i^2=-1$.
- [ ] $0$
- [ ] $2+2i$
> $(1+i)^2 = 1+2i+i^2 = 2i$.

? [complejos] ¿Cuál es el módulo de $3-4i$?
= 5
> $|3-4i|=\sqrt{3^2+4^2}=5$.

? [complejos] ¿A qué es igual $e^{i\pi/2}$?
- [x] $i$
- [ ] $-1$ :: Ese es $e^{i\pi}$.
- [ ] $1$
- [ ] $-i$
> Fórmula de Euler: $e^{i\theta}=\cos\theta+i\sin\theta$; con $\theta=\pi/2$ queda $0+i$.

? [newton] Un bloque de 2 kg sobre una mesa sin fricción recibe una fuerza horizontal de 6 N. ¿Cuál es su aceleración, en m/s²?
= 3
> $a = F/m = 6/2 = 3$ m/s².

? [newton] Se suelta una piedra desde 5 m de altura ($g=9.8$ m/s², sin fricción). ¿Con qué rapidez llega al suelo, en m/s?
= sqrt(2*9.8*5) ~ 2% | √(2·9.8·5) ≈ 9.9
> Conservación de la energía: $mgh=\frac12 mv^2$, así que $v=\sqrt{2gh}\approx 9.9$ m/s.

? [newton] Un resorte con $k=200$ N/m está comprimido 0.1 m. ¿Cuánta energía almacena, en J?
= 1
> $U=\frac12kx^2=\frac12(200)(0.1)^2=1$ J.

? [lineal] Resuelve el sistema $x+y=3$, $x-y=1$. ¿Cuánto vale $y$?
= 1
> Sumando las ecuaciones: $2x=4$, así que $x=2$ y $y=1$.

? [lineal] ¿Cuáles son los valores propios de $\begin{pmatrix}2&1\\1&2\end{pmatrix}$?
- [x] $1$ y $3$
- [ ] $2$ y $2$ :: Los valores propios no son los elementos de la diagonal (salvo en matrices triangulares).
- [ ] $0$ y $4$
- [ ] $1$ y $2$
> $\det\begin{pmatrix}2-\lambda&1\\1&2-\lambda\end{pmatrix}=(2-\lambda)^2-1=0\Rightarrow\lambda=1,3$. Vectores propios: $(1,-1)$ y $(1,1)$.

? [lineal] Si $A$ es una matriz cuadrada con $\det A=0$, ¿qué es cierto? Marca todas las correctas.
- [x] $A\mathbf x=\mathbf 0$ tiene soluciones distintas de $\mathbf x=\mathbf 0$.
- [x] $0$ es un valor propio de $A$.
- [ ] $A$ tiene inversa. :: Una matriz es invertible si y solo si su determinante no es cero.
- [ ] $A$ es la matriz cero. :: Por ejemplo $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ tiene determinante 0.
> $\det A = 0$ significa que las columnas son linealmente dependientes: hay un $\mathbf x\neq\mathbf 0$ con $A\mathbf x=\mathbf 0 = 0\cdot\mathbf x$.
```

## Después del diagnóstico

Si el botón no aparece (por ejemplo, en un visor sin JavaScript), estos son los mini-repasos:

| Tema | Preguntas | Mini-repaso |
|---|---|---|
| Límites | 1-3 | [Repaso de límites](repasos/limites.ipynb) |
| Derivadas | 4-6 | [Repaso de derivadas](repasos/derivadas.ipynb) |
| Trigonometría | 7-9 | [Repaso de trigonometría](repasos/trigonometria.ipynb) |
| Álgebra | 10-12 | [Repaso de álgebra](repasos/algebra.ipynb) |
| Vectores | 13-15 | [Repaso de vectores](repasos/vectores.ipynb) |
| Números complejos | 16-18 | [Repaso de complejos](repasos/complejos.ipynb) |
| Newton y energía | 19-21 | [Repaso de Newton y energía](repasos/newton-energia.ipynb) |
| Sistemas lineales y valores propios | 22-24 | [Repaso de álgebra lineal](repasos/sistemas-valores-propios.ipynb) |

Cada materia trae además un **mini-diagnóstico de 5 preguntas** con lo específico de ella, al
comienzo de su sección. Hazlo justo antes de empezar esa materia.
