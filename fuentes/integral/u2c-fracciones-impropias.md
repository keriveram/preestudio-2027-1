# U2C · Fracciones parciales, sustituciones especiales e integrales impropias

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U2A](u2a-sustitucion-partes.ipynb),
[U2B](u2b-trigonometricas.ipynb), [álgebra: factorizar y completar cuadrados](../modulo0/repasos/algebra.ipynb).
**Al terminar podrás:** integrar cualquier cociente de polinomios, racionalizar integrales con
raíces, y decidir si una integral sobre un intervalo infinito (o con el integrando no acotado)
converge, y a qué valor.

## La idea · Esencial

**Fracciones parciales.** Un cociente de polinomios complicado se puede escribir como una suma
de piezas simples, cada una con primitiva conocida ($\ln$, potencias, $\arctan$). Es álgebra
pura, pero aparece en física cada vez que algo crece con freno (crecimiento logístico) o en una
cadena de decaimientos radiactivos.

**Integrales impropias.** ¿Cuánto trabajo hay que hacer para llevar un cohete desde la
superficie de la Tierra "hasta el infinito"? La fuerza $\frac{GMm}{r^2}$ actúa en una distancia
infinita, pero se debilita tan rápido que el trabajo total es **finito**:
$\int_R^\infty\frac{GMm}{r^2}dr=\frac{GMm}{R}$. De ahí sale la velocidad de escape. Las
densidades de probabilidad (normal, exponencial) también viven en intervalos infinitos y deben
integrar exactamente 1.

## 1. Fracciones parciales · Esencial

Para $\displaystyle\int\frac{P(x)}{Q(x)}\,dx$:

0. **Si $\operatorname{grado}P\ge\operatorname{grado}Q$, primero divide**: $\frac PQ=S(x)+\frac{R(x)}{Q(x)}$
   con $\operatorname{grado}R<\operatorname{grado}Q$.
1. **Factoriza** $Q$ en factores lineales $(x-a)$ y cuadráticos irreducibles $(x^2+bx+c)$
   (con $b^2-4c<0$).
2. **Escribe la descomposición:**

| Factor en $Q$ | Términos que aporta |
|---|---|
| $(x-a)$ | $\dfrac{A}{x-a}$ |
| $(x-a)^k$ (repetido) | $\dfrac{A_1}{x-a}+\dfrac{A_2}{(x-a)^2}+\dots+\dfrac{A_k}{(x-a)^k}$ |
| $(x^2+bx+c)$ irreducible | $\dfrac{Bx+C}{x^2+bx+c}$ |

3. **Encuentra las constantes:** multiplica todo por $Q$ y evalúa en las raíces (rápido), o
   iguala coeficientes.
4. **Integra cada pieza:** $\int\frac{A}{x-a}dx=A\ln|x-a|$, $\int\frac{A}{(x-a)^k}dx=\frac{A}{(1-k)(x-a)^{k-1}}$,
   y para el cuadrático completa el cuadrado: sale un $\ln$ y un $\arctan$.

### Ejemplo 1 (factores lineales distintos)

$$
\frac{x+5}{x^2+x-2}=\frac{x+5}{(x-1)(x+2)}=\frac{A}{x-1}+\frac{B}{x+2}.
$$

Multiplicando: $x+5=A(x+2)+B(x-1)$. Con $x=1$: $6=3A$, $A=2$. Con $x=-2$: $3=-3B$, $B=-1$.

$$
\int\frac{x+5}{x^2+x-2}\,dx=2\ln|x-1|-\ln|x+2|+C .
$$

### Ejemplo 2 (factor repetido)

$\frac{1}{x^2(x+1)}=\frac Ax+\frac{B}{x^2}+\frac{C}{x+1}$, es decir $1=Ax(x+1)+B(x+1)+Cx^2$.
Con $x=0$: $B=1$. Con $x=-1$: $C=1$. Coeficiente de $x^2$: $0=A+C$, así que $A=-1$.

$$
\int\frac{dx}{x^2(x+1)}=-\ln|x|-\frac1x+\ln|x+1|+C .
$$

### Ejemplo 3 (cuadrático irreducible)

$\frac{3x^2+2}{x(x^2+1)}=\frac Ax+\frac{Bx+C}{x^2+1}$. Con $x=0$: $A=2$. Entonces
$3x^2+2=2(x^2+1)+(Bx+C)x$, y comparando, $B=1$, $C=0$:

$$
\int\frac{3x^2+2}{x(x^2+1)}\,dx=2\ln|x|+\frac12\ln(x^2+1)+C .
$$

Y cuando el cuadrático queda solo, se completa el cuadrado:

$$
\int\frac{dx}{x^2+2x+5}=\int\frac{dx}{(x+1)^2+4}=\frac12\arctan\frac{x+1}{2}+C .
$$

## 2. Sustituciones especiales · Para profundizar

**Racionalizar.** Si aparece $\sqrt[n]{g(x)}$, a veces conviene $u=\sqrt[n]{g(x)}$. Por ejemplo,
con $u=\sqrt x$ ($x=u^2$, $dx=2u\,du$):

$$
\int\frac{dx}{1+\sqrt x}=\int\frac{2u\,du}{1+u}=2\int\left(1-\frac{1}{1+u}\right)du=2\sqrt x-2\ln\left(1+\sqrt x\right)+C .
$$

**La sustitución de Weierstrass** $t=\tan\frac x2$ convierte **cualquier** cociente de senos y
cosenos en un cociente de polinomios:

$$
\sin x=\frac{2t}{1+t^2},\qquad\cos x=\frac{1-t^2}{1+t^2},\qquad dx=\frac{2\,dt}{1+t^2}.
$$

Por ejemplo, $\int\frac{dx}{1+\cos x}=\int\frac{2\,dt/(1+t^2)}{2/(1+t^2)}=\int dt=\tan\frac x2+C$.
Funciona siempre, aunque no siempre es el camino más corto.

## 3. Integrales impropias · Esencial

**Tipo 1 (intervalo infinito):**

$$
\int_a^\infty f(x)\,dx=\lim_{T\to\infty}\int_a^Tf(x)\,dx .
$$

Si el límite existe y es finito, la integral **converge**; si no, **diverge**. Si los dos
extremos son infinitos, se parte en un punto: $\int_{-\infty}^{\infty}=\int_{-\infty}^{0}+\int_0^\infty$,
y **las dos** deben converger.

**Tipo 2 (integrando no acotado):** si $f$ se dispara en $x=a$,
$\int_a^bf=\lim_{c\to a^+}\int_c^bf$. Si se dispara en un punto **interior** $c$, se parte en
$\int_a^c+\int_c^b$.

**Criterio $p$** (el que hay que saber de memoria):

$$
\int_1^\infty\frac{dx}{x^p}\ \text{converge}\iff p>1\ \left(\text{y vale }\tfrac{1}{p-1}\right),\qquad
\int_0^1\frac{dx}{x^p}\ \text{converge}\iff p<1\ \left(\text{y vale }\tfrac{1}{1-p}\right).
$$

**Comparación:** si $0\le f\le g$, entonces $\int g$ converge $\Rightarrow\int f$ converge, y
$\int f$ diverge $\Rightarrow\int g$ diverge. **Comparación en el límite:** si
$\frac{f}{g}\to L$ con $0<L<\infty$, las dos convergen o las dos divergen.

### Ejemplo 4

$\int_1^\infty\frac{dx}{x^2}=\lim_{T\to\infty}\left[-\frac1x\right]_1^T=\lim\left(1-\frac1T\right)=1$,
pero $\int_1^\infty\frac{dx}{x}=\lim_{T\to\infty}\ln T=\infty$ (diverge).
**Área infinita o finita depende de qué tan rápido decae la función.**

### Ejemplo 5 (velocidad de escape)

Trabajo para llevar una masa $m$ desde el radio terrestre $R$ hasta el infinito:
$W=\int_R^\infty\frac{GMm}{r^2}dr=\frac{GMm}{R}$. Si la energía cinética inicial lo cubre,
$\frac12mv^2=\frac{GMm}{R}$, así que $v_{\text{esc}}=\sqrt{2GM/R}\approx11.2$ km/s.

### Ejemplo 6 (la exponencial)

$$
\int_0^\infty\lambda e^{-\lambda x}dx=\lim_{T\to\infty}\left[-e^{-\lambda x}\right]_0^T=1 .
$$

Es la **densidad exponencial**: el área total es 1, como toda densidad de probabilidad.

### Ejemplo 7 (tipo 2)

$\int_0^1\frac{dx}{\sqrt x}=\lim_{c\to0^+}\left[2\sqrt x\right]_c^1=2$ (converge aunque el
integrando se dispare). En cambio, $\int_{-1}^1\frac{dx}{x^2}$ diverge: la parte
$\int_0^1\frac{dx}{x^2}$ ya es infinita. (Es la trampa de la U1B.)

### Ejemplo 8 (comparación y la integral gaussiana)

$\int_1^\infty e^{-x^2}dx$ converge, porque para $x\ge1$, $e^{-x^2}\le e^{-x}$ y
$\int_1^\infty e^{-x}dx=e^{-1}$. La integral completa vale

$$
\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi ,
$$

aunque $e^{-x^2}$ no tiene primitiva elemental. La demostración usa un truco precioso con
integrales dobles en coordenadas polares, que verás en la
[U04 de Cálculo Vectorial](../vectorial/u04-integrales-dobles.ipynb).

> **Conexión con Probabilidad.** La exponencial (ejemplo 6) y la normal
> $\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$ (que integra 1 gracias al ejemplo 8) son
> los modelos continuos de la [U06B de Probabilidad](../probabilidad/u06b-modelos-continuos.ipynb).
> Esperanzas como $\int_0^\infty x\,\lambda e^{-\lambda x}dx$ son integrales impropias resueltas por
> partes.

## Simulación: ¿converge o diverge?

Izquierda: el área bajo $\frac{1}{x^p}$ entre 1 y $T$. Derecha: cómo cambia esa área al crecer
$T$. Para $p>1$ se estabiliza en $\frac{1}{p-1}$; para $p\le1$ crece sin límite (aunque para
$p=1$ crece tan despacio, como $\ln T$, que en la gráfica parece que se frena).

```{code-cell}
:tags: [hide-input]
def area_p(T, p):
    return np.log(T) if abs(p - 1) < 1e-9 else (T**(1 - p) - 1)/(1 - p)

def dibujar_impropia(p=2.0, T=10.0):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.8))
    x = np.linspace(1, 40, 1000)
    ax1.plot(x, x**-p, "k")
    m = x <= T
    ax1.fill_between(x[m], x[m]**-p, alpha=0.35)
    ax1.set_ylim(0, 1.05); ax1.set_xlabel("x"); ax1.set_ylabel("1/x^p")
    ax1.set_title(f"∫₁^{T:.0f} dx/x^{p:.2f} = {area_p(T, p):.3f}", fontsize=10)
    Ts = np.linspace(1, 1000, 1000)
    ax2.plot(Ts, area_p(Ts, p), "C0")
    if p > 1:
        ax2.axhline(1/(p - 1), color="C3", ls="--", label=f"límite 1/(p−1) = {1/(p-1):.2f}")
        ax2.legend()
    ax2.set_xlabel("T"); ax2.set_ylabel("área entre 1 y T")
    ax2.set_title("converge" if p > 1 else "diverge", fontsize=10)
    plt.show()

dibujar_impropia()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_impropia, p=FloatSlider(min=0.5, max=3.0, step=0.05, value=2.0),
         T=FloatSlider(min=2, max=40, step=1, value=10));
```

También se pueden estimar numéricamente. Fíjate en que $\int_0^T xe^{-x}dx$ se estabiliza en 1
(la media de una exponencial con $\lambda=1$):

```{code-cell}
def trapecio(f, a, b, n=20000):
    x = np.linspace(a, b, n + 1); y = f(x)
    return (b - a)/n*(y[0]/2 + y[1:-1].sum() + y[-1]/2)

for T in [1, 5, 10, 20, 40]:
    print(f"T = {T:3d}:  ∫₀ᵀ x e^(−x) dx ≈ {trapecio(lambda x: x*np.exp(-x), 0, T):.6f}")
print(f"∫ e^(−x²) en [−10, 10] ≈ {trapecio(lambda x: np.exp(-x**2), -10, 10):.6f};  √π = {np.sqrt(np.pi):.6f}")
```

> **Conexión con otras materias.** La energía disipada en el RC, $\int_0^\infty I^2R\,dt=\frac12CV^2$, es una integral impropia de este tipo ([U06 de E&M](../em/u06-corriente-circuitos-dc.ipynb)); y la gaussiana, que aquí solo se declara convergente, se calcula exactamente en la [U04 de Vectorial](../vectorial/u04-integrales-dobles.ipynb).

## Ejercicios

**1 ★.** $\displaystyle\int\frac{dx}{x^2-9}$

<details>
<summary>Pista 1</summary>

$x^2-9=(x-3)(x+3)$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{1}{(x-3)(x+3)}=\frac{1/6}{x-3}-\frac{1/6}{x+3}$, así que la integral es
$\frac16\ln\left|\frac{x-3}{x+3}\right|+C$.

</details>

**2 ★ · opcional** *(salta si hiciste el 1).* $\displaystyle\int\frac{2x+3}{(x+1)(x+2)}\,dx$

<details>
<summary>Solución completa</summary>

$A=B=1$: $\ln|x+1|+\ln|x+2|+C$. (Atajo: el numerador es la derivada de $x^2+3x+2$.)

</details>

**3 ★★.** $\displaystyle\int\frac{x^3+x}{x-1}\,dx$

<details>
<summary>Pista 1</summary>

El grado del numerador es mayor: divide primero.

</details>

<details>
<summary>Solución completa</summary>

$x^3+x=(x-1)(x^2+x+2)+2$, así que la integral es
$\frac{x^3}{3}+\frac{x^2}{2}+2x+2\ln|x-1|+C$.

</details>

**4 ★★.** $\displaystyle\int\frac{dx}{x^2+6x+13}$

<details>
<summary>Pista 1</summary>

Completa el cuadrado: $x^2+6x+13=(x+3)^2+4$.

</details>

<details>
<summary>Solución completa</summary>

$\frac12\arctan\frac{x+3}{2}+C$.

</details>

**5 ★★.** $\displaystyle\int_0^\infty x\,e^{-x}\,dx$

<details>
<summary>Pista 1</summary>

Por partes en $[0,T]$ y luego $T\to\infty$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^Txe^{-x}dx=\left[-e^{-x}(x+1)\right]_0^T=1-e^{-T}(T+1)\to1$.

</details>

**6 ★★.** $\displaystyle\int_0^3\frac{dx}{(x-1)^{2/3}}$

<details>
<summary>Pista 1</summary>

El integrando se dispara en $x=1$, **dentro** del intervalo: parte la integral en dos.

</details>

<details>
<summary>Pista 2</summary>

Una primitiva es $3(x-1)^{1/3}$, y es continua en $x=1$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^1=3[0-(-1)]=3$ y $\int_1^3=3\cdot2^{1/3}$. Total: $3+3\sqrt[3]2\approx6.78$ (converge).

</details>

**7 ★★.** Decide si convergen (sin calcularlas): (a) $\int_1^\infty\frac{1+\sin^2x}{x^2}dx$,
(b) $\int_1^\infty\frac{dx}{\sqrt x+1}$, (c) $\int_0^1\frac{dx}{x+x^2}$.

<details>
<summary>Pista 1</summary>

Compara cada una con una integral $p$ adecuada.

</details>

<details>
<summary>Solución completa</summary>

(a) Converge: $0\le\frac{1+\sin^2x}{x^2}\le\frac{2}{x^2}$. (b) Diverge: comparación en el límite
con $\frac1{\sqrt x}$ ($p=\frac12\le1$). (c) Diverge: cerca de 0, $\frac{1}{x+x^2}\approx\frac1x$
($p=1$ en $[0,1]$).

</details>

**8 ★★★.** El potencial de una carga puntual es $V(r)=\int_r^\infty E(r')\,dr'$ con
$E=\frac{kq}{r'^2}$. Calcúlalo. Después intenta lo mismo para un alambre infinito, donde
$E=\frac{\lambda}{2\pi\varepsilon_0r'}$. ¿Qué pasa y qué significa?

<details>
<summary>Pista 1</summary>

La primera es una integral $p$ con $p=2$; la segunda, con $p=1$.

</details>

<details>
<summary>Solución completa</summary>

$V=\frac{kq}{r}$. Para el alambre la integral **diverge** (es $\ln$): no se puede tomar el cero
del potencial en el infinito. Se toma en un radio de referencia $r_0$ y queda
$V=\frac{\lambda}{2\pi\varepsilon_0}\ln\frac{r_0}{r}$. Lo verás en la U03 de E&M.

</details>

**9 ★★★.** Crecimiento logístico: $\frac{dN}{dt}=rN\left(1-\frac NK\right)$. Separa variables,
$\int\frac{K\,dN}{N(K-N)}=\int r\,dt$, y despeja $N(t)$.

<details>
<summary>Pista 1</summary>

$\frac{K}{N(K-N)}=\frac1N+\frac{1}{K-N}$.

</details>

<details>
<summary>Pista 2</summary>

Queda $\ln\frac{N}{K-N}=rt+C$. Exponencia y despeja.

</details>

<details>
<summary>Solución completa</summary>

$\frac{N}{K-N}=Ae^{rt}$, así que $N(t)=\dfrac{K}{1+A^{-1}e^{-rt}}$. Escrito con $B=A^{-1}$:
$N(t)=\frac{K}{1+Be^{-rt}}$, una curva en S que tiende a $K$.

</details>

**10 ★★★ · para profundizar.** Usa $t=\tan\frac x2$ para calcular $\displaystyle\int_0^{\pi/2}\frac{dx}{1+\sin x}$.

<details>
<summary>Pista 1</summary>

$1+\sin x=\frac{(1+t)^2}{1+t^2}$ y los límites son $t=0$ y $t=1$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^1\frac{2\,dt}{(1+t)^2}=\left[-\frac{2}{1+t}\right]_0^1=-1+2=1$.

</details>

## Errores comunes

- **No dividir primero** cuando el grado del numerador es mayor o igual: las fracciones
  parciales solo valen para cocientes propios.
- **Forma incompleta con factores repetidos:** para $(x-2)^2$ hacen falta
  $\frac{A}{x-2}+\frac{B}{(x-2)^2}$, no solo el segundo término.
- **No ver una singularidad interior:** $\int_{-1}^{2}\frac{dx}{x}$ se ve inocente, pero diverge.
  Antes de aplicar el TFC, revisa que $f$ sea continua en todo el intervalo.
- **Calcular $\int_{-\infty}^\infty$ con un solo límite simétrico:**
  $\lim_{T\to\infty}\int_{-T}^{T}x\,dx=0$, pero $\int_{-\infty}^\infty x\,dx$ **diverge**
  (cada mitad es infinita).

## Quiz

```{quiz} U2C · Fracciones parciales e impropias
? La forma correcta de descomponer $\dfrac{x+1}{(x-2)^2(x^2+1)}$ es:
- [x] $\dfrac{A}{x-2}+\dfrac{B}{(x-2)^2}+\dfrac{Cx+D}{x^2+1}$
- [ ] $\dfrac{A}{(x-2)^2}+\dfrac{B}{x^2+1}$ :: Falta el término $\frac{A}{x-2}$ y el numerador del cuadrático debe ser lineal.
- [ ] $\dfrac{A}{x-2}+\dfrac{B}{x-2}+\dfrac{C}{x^2+1}$
> Factor repetido: un término por cada potencia. Cuadrático irreducible: numerador $Cx+D$.

? Calcula $\displaystyle\int_1^\infty\frac{dx}{x^3}$.
= 1/2
> Criterio $p$ con $p=3$: $\frac{1}{p-1}=\frac12$.

? Calcula $\displaystyle\int_0^1\frac{dx}{x^{1/3}}$.
= 3/2
> $\left[\frac32x^{2/3}\right]_0^1=\frac32$ (converge porque $p=\frac13<1$).

? ¿Cuáles convergen? Marca todas.
- [x] $\int_1^\infty x^{-1.01}\,dx$
- [x] $\int_0^1 x^{-1/2}\,dx$
- [ ] $\int_1^\infty x^{-1/2}\,dx$ :: En $[1,\infty)$ hace falta $p>1$.
- [ ] $\int_0^1 x^{-2}\,dx$ :: En $[0,1]$ hace falta $p<1$.
> En el infinito la función debe decaer más rápido que $\frac1x$; cerca de 0, puede dispararse más despacio que $\frac1x$.

? Calcula $\displaystyle\int_0^\infty3e^{-3x}\,dx$.
= 1
> Es una densidad exponencial con $\lambda=3$: integra 1.
```

## Tarjetas de repaso

<details>
<summary>Pasos de fracciones parciales</summary>

Dividir si hace falta → factorizar → escribir la forma (lineales, repetidos, cuadráticos) →
constantes evaluando en las raíces → integrar ($\ln$, potencias, $\arctan$).

</details>

<details>
<summary>$\int\frac{dx}{(x+h)^2+a^2}$</summary>

$\frac1a\arctan\frac{x+h}{a}+C$.

</details>

<details>
<summary>Criterio $p$</summary>

$\int_1^\infty x^{-p}dx$ converge si $p>1$; $\int_0^1x^{-p}dx$ converge si $p<1$. $p=1$ diverge en ambos.

</details>

<details>
<summary>Dos impropias que hay que saber</summary>

$\int_0^\infty\lambda e^{-\lambda x}dx=1$ y $\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi$.

</details>

<details>
<summary>Velocidad de escape</summary>

$\int_R^\infty\frac{GMm}{r^2}dr=\frac{GMm}{R}$, así que $v_{\text{esc}}=\sqrt{2GM/R}$.

</details>

## Para leer más

- **Stewart**: en técnicas de integración, **"Integración de funciones racionales mediante
  fracciones parciales"** (incluye racionalización y la sustitución $t=\tan\frac x2$),
  **"Estrategias de integración"** e **"Integrales impropias"** (con el criterio de comparación).
- **Apostol**, vol. 1: la **integración de funciones racionales** por descomposición en
  fracciones simples, y las **integrales impropias** en el capítulo de sucesiones, series e
  integrales impropias.
- **Spivak**: el capítulo de **integración en términos elementales** (la demostración de que
  toda función racional tiene primitiva elemental).
- **Kleppner-Kolenkow**: la **velocidad de escape** en el capítulo de energía (fuerzas
  conservativas y energía potencial gravitacional).
