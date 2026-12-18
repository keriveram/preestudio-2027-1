# U2B · Integrales trigonométricas y sustitución trigonométrica

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U2A](u2a-sustitucion-partes.ipynb),
[identidades trigonométricas](../modulo0/repasos/trigonometria.ipynb).
**Al terminar podrás:** integrar potencias y productos de senos y cosenos, usar la ortogonalidad
de $\sin(mx)$ y $\sin(nx)$, integrar potencias de tangente y secante, y resolver integrales con
$\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$ o $\sqrt{x^2-a^2}$ con un cambio a ángulos.

## La idea · Esencial

Senos y cosenos aparecen siempre que algo oscila. Dos preguntas físicas que llevan a estas
integrales:

- **¿Cuánta energía en promedio?** La potencia de una corriente alterna es proporcional a
  $\sin^2(\omega t)$. Su promedio en un periodo es exactamente $\frac12$: de ahí que el voltaje
  "eficaz" de una toma de 120 V tenga picos de $120\sqrt2\approx170$ V.
- **¿Qué tanto se parecen dos oscilaciones?** $\int_{-\pi}^{\pi}\sin(mx)\sin(nx)\,dx$ es cero si
  $m\neq n$: las oscilaciones de frecuencias distintas son "perpendiculares". Esa es la base de
  las series de Fourier.

Y la **sustitución trigonométrica** convierte raíces como $\sqrt{a^2-x^2}$ (un círculo) o
$\sqrt{x^2+a^2}$ (una distancia en el plano) en algo sin raíz, usando
$1-\sin^2\theta=\cos^2\theta$ y $1+\tan^2\theta=\sec^2\theta$. Es la técnica que calcula el
campo eléctrico de una varilla cargada.

## 1. Potencias de seno y coseno · Esencial

Para $\displaystyle\int\sin^mx\cos^nx\,dx$:

- **Si alguna potencia es impar** (digamos la del seno): guarda un factor $\sin x$, convierte el
  resto con $\sin^2x=1-\cos^2x$ y sustituye $u=\cos x$. (Igual con el coseno impar y $u=\sin x$.)
- **Si las dos son pares:** baja las potencias con las fórmulas del ángulo mitad

$$
\sin^2x=\frac{1-\cos2x}{2},\qquad\cos^2x=\frac{1+\cos2x}{2},\qquad\sin x\cos x=\frac{\sin2x}{2}.
$$

### Ejemplo 1 (potencia impar)

$$
\int\sin^3x\,dx=\int(1-\cos^2x)\sin x\,dx\overset{u=\cos x}{=}-\int(1-u^2)\,du=-\cos x+\frac{\cos^3x}{3}+C .
$$

### Ejemplo 2

$$
\int\sin^2x\cos^3x\,dx=\int\sin^2x\,(1-\sin^2x)\cos x\,dx\overset{u=\sin x}{=}\frac{\sin^3x}{3}-\frac{\sin^5x}{5}+C .
$$

### Ejemplo 3 (las dos pares: el promedio de $\sin^2$)

$$
\int_0^{T}\sin^2(\omega t)\,dt=\int_0^T\frac{1-\cos2\omega t}{2}\,dt=\frac T2\qquad\left(T=\frac{2\pi}{\omega}\right),
$$

porque el coseno integra cero en periodos completos. **El promedio de $\sin^2$ (y de $\cos^2$)
en un periodo es $\frac12$.** Para la energía de un oscilador $x=A\cos\omega t$, eso dice que en
promedio la energía cinética y la potencial valen lo mismo: $\frac14kA^2$ cada una.

### Ejemplo 4

$$
\int\cos^4x\,dx=\int\left(\frac{1+\cos2x}{2}\right)^2dx=\frac14\int\left(1+2\cos2x+\frac{1+\cos4x}{2}\right)dx
=\frac{3x}{8}+\frac{\sin2x}{4}+\frac{\sin4x}{32}+C .
$$

## 2. Productos $\sin mx\cos nx$ y ortogonalidad · Esencial

Con las fórmulas de producto a suma,

$$
\sin A\sin B=\tfrac12[\cos(A-B)-\cos(A+B)],\quad\cos A\cos B=\tfrac12[\cos(A-B)+\cos(A+B)],\quad
\sin A\cos B=\tfrac12[\sin(A-B)+\sin(A+B)],
$$

cada producto se convierte en una suma de senos y cosenos sueltos, que integran cero en
$[-\pi,\pi]$ salvo el término constante que aparece cuando $m=n$. Resultado, para enteros
$m,n\ge1$:

$$
\int_{-\pi}^{\pi}\sin mx\,\sin nx\,dx=\int_{-\pi}^{\pi}\cos mx\,\cos nx\,dx=
\begin{cases}0&m\neq n\\ \pi&m=n\end{cases},\qquad
\int_{-\pi}^{\pi}\sin mx\,\cos nx\,dx=0 .
$$

### Ejemplo 5

$\int_0^\pi\sin3x\sin5x\,dx=\frac12\int_0^\pi[\cos2x-\cos8x]\,dx=0$, mientras que
$\int_0^\pi\sin^23x\,dx=\frac\pi2$.

> **Conexión con Oscilaciones y Ondas.** Estas integrales son la **ortogonalidad** de las
> funciones $\sin nx$ y $\cos nx$: funcionan como vectores perpendiculares de una base. Con ellas,
> en la [U08A de Oscilaciones](../oscilaciones/u08a-series-fourier.ipynb), se calculan los
> coeficientes de una serie de Fourier: $b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,dx$ es "la
> proyección de $f$ sobre $\sin nx$".

## Simulación: ortogonalidad

Arriba las dos funciones; abajo su producto. El área con signo (verde menos rojo) es la
integral en $[-\pi,\pi]$. Prueba $m\neq n$ y $m=n$.

```{code-cell}
:tags: [hide-input]
def integrar(y, x):
    return np.sum((y[1:] + y[:-1])/2*np.diff(x))       # regla del trapecio

def dibujar_ortogonalidad(m=2, n=3, tipo="sin·sin"):
    x = np.linspace(-np.pi, np.pi, 2001)
    f1 = np.sin(m*x) if tipo in ("sin·sin", "sin·cos") else np.cos(m*x)
    f2 = np.sin(n*x) if tipo == "sin·sin" else np.cos(n*x)
    p = f1*f2
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.5, 5.5), sharex=True)
    n1, n2 = tipo.split("·")
    ax1.plot(x, f1, label=f"{n1}({m}x)"); ax1.plot(x, f2, label=f"{n2}({n}x)")
    ax1.set_ylabel("funciones"); ax1.legend(loc="upper right", fontsize=9)
    ax2.plot(x, p, "k", lw=1)
    ax2.fill_between(x, p, where=p >= 0, color="C2", alpha=0.4)
    ax2.fill_between(x, p, where=p < 0, color="C3", alpha=0.4)
    ax2.set_xlabel("x"); ax2.set_ylabel("producto")
    ax2.set_title(f"∫ producto en [−π, π] = {integrar(p, x):+.4f}   (π = {np.pi:.4f})", fontsize=10)
    plt.show()

dibujar_ortogonalidad()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_ortogonalidad, m=IntSlider(value=2, min=1, max=8), n=IntSlider(value=3, min=1, max=8),
         tipo=["sin·sin", "cos·cos", "sin·cos"]);
```

## 3. Potencias de tangente y secante · Esencial

Primero las básicas:

$$
\int\tan x\,dx=\ln|\sec x|+C,\qquad\int\sec x\,dx=\ln|\sec x+\tan x|+C,\qquad\int\tan^2x\,dx=\tan x-x+C .
$$

(La de $\sec x$ sale multiplicando y dividiendo por $\sec x+\tan x$.) Para
$\int\tan^mx\sec^nx\,dx$, como $(\tan x)'=\sec^2x$ y $(\sec x)'=\sec x\tan x$:

- **$n$ par:** guarda $\sec^2x$, convierte el resto con $\sec^2x=1+\tan^2x$, $u=\tan x$.
- **$m$ impar:** guarda $\sec x\tan x$, convierte el resto con $\tan^2x=\sec^2x-1$, $u=\sec x$.

### Ejemplo 6

$$
\int\tan^2x\sec^4x\,dx=\int\tan^2x\,(1+\tan^2x)\sec^2x\,dx\overset{u=\tan x}{=}\frac{\tan^3x}{3}+\frac{\tan^5x}{5}+C .
$$

## 4. Sustitución trigonométrica · Esencial

Cuando aparece una de estas raíces, se cambia $x$ por un ángulo:

| Expresión | Sustitución | Identidad que la simplifica | Triángulo |
|---|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin\theta$ | $a^2-a^2\sin^2\theta=a^2\cos^2\theta$ | hipotenusa $a$, opuesto $x$ |
| $\sqrt{a^2+x^2}$ | $x=a\tan\theta$ | $a^2+a^2\tan^2\theta=a^2\sec^2\theta$ | adyacente $a$, opuesto $x$ |
| $\sqrt{x^2-a^2}$ | $x=a\sec\theta$ | $a^2\sec^2\theta-a^2=a^2\tan^2\theta$ | adyacente $a$, hipotenusa $x$ |

Al final, para volver a $x$, se **dibuja el triángulo** con los lados de la tabla y se leen las
otras razones. Si la raíz es de un cuadrático general, primero se **completa el cuadrado**.

### Ejemplo 7 (área de la elipse)

El área de $\frac{x^2}{a^2}+\frac{y^2}{b^2}\le1$ es $A=\frac{4b}{a}\int_0^a\sqrt{a^2-x^2}\,dx$.
Con $x=a\sin\theta$, $dx=a\cos\theta\,d\theta$, límites $0$ y $\frac\pi2$:

$$
\int_0^a\sqrt{a^2-x^2}\,dx=a^2\int_0^{\pi/2}\cos^2\theta\,d\theta=\frac{\pi a^2}{4}
\quad\Longrightarrow\quad A=\pi ab .
$$

Con $a=b$ sale el área del círculo, $\pi a^2$.

### Ejemplo 8 (la integral del campo eléctrico)

$\displaystyle\int\frac{dx}{(x^2+a^2)^{3/2}}$. Con $x=a\tan\theta$, $dx=a\sec^2\theta\,d\theta$ y
$(x^2+a^2)^{3/2}=a^3\sec^3\theta$:

$$
\int\frac{a\sec^2\theta}{a^3\sec^3\theta}\,d\theta=\frac{1}{a^2}\int\cos\theta\,d\theta=\frac{\sin\theta}{a^2}+C
=\frac{x}{a^2\sqrt{x^2+a^2}}+C,
$$

leyendo $\sin\theta=\frac{x}{\sqrt{x^2+a^2}}$ en el triángulo (opuesto $x$, adyacente $a$).

**Aplicación.** Una varilla de longitud $2L$ con carga por unidad de longitud $\lambda$ crea, a
una distancia $a$ de su centro (en la mediatriz), un campo
$E=\frac{\lambda a}{4\pi\varepsilon_0}\int_{-L}^{L}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{\lambda}{4\pi\varepsilon_0}\,\frac{2L}{a\sqrt{L^2+a^2}}$.
Si la varilla es muy larga ($L\to\infty$), $E\to\frac{\lambda}{2\pi\varepsilon_0a}$.

> **Conexión con Electricidad y Magnetismo.** Este cálculo es el campo de una distribución
> continua de carga de la [U01 de E&M](../em/u01-coulomb-campo.ipynb). Allí se arma la
> integral; aquí está la técnica para resolverla.

### Ejemplo 9 (completar el cuadrado primero)

$\displaystyle\int\frac{dx}{\sqrt{x^2+4x+8}}=\int\frac{dx}{\sqrt{(x+2)^2+4}}$. Con
$x+2=2\tan\theta$: $\int\sec\theta\,d\theta=\ln|\sec\theta+\tan\theta|+C$. Del triángulo,
$\sec\theta=\frac{\sqrt{x^2+4x+8}}{2}$ y $\tan\theta=\frac{x+2}{2}$, así que el resultado es
$\ln\left(x+2+\sqrt{x^2+4x+8}\right)+C'$ (el $-\ln2$ se absorbe en la constante).

## 5. La integral de $\sec^3$ y las sustituciones hiperbólicas · Para profundizar

Por partes con $u=\sec x$ y $dv=\sec^2x\,dx$ (y la identidad $\tan^2=\sec^2-1$) sale una
integral cíclica:

$$
\int\sec^3x\,dx=\frac12\left(\sec x\tan x+\ln|\sec x+\tan x|\right)+C .
$$

Aparece en la longitud de arco de una parábola (U3B). Una alternativa a la sustitución
trigonométrica para $\sqrt{a^2+x^2}$ es $x=a\sinh t$, con $\cosh^2t-\sinh^2t=1$: lleva a
$\int\frac{dx}{\sqrt{x^2+a^2}}=\operatorname{arcsinh}\frac xa+C=\ln\left(x+\sqrt{x^2+a^2}\right)+C'$.

## Ejercicios

**1 ★.** $\displaystyle\int\cos^3x\,dx$

<details>
<summary>Pista 1</summary>

Potencia impar del coseno: guarda un $\cos x$ y usa $u=\sin x$.

</details>

<details>
<summary>Solución completa</summary>

$\int(1-\sin^2x)\cos x\,dx=\sin x-\frac{\sin^3x}{3}+C$.

</details>

**2 ★ · opcional** *(salta si hiciste el 1 y el ejemplo 1).* $\displaystyle\int\sin^5x\,dx$

<details>
<summary>Solución completa</summary>

$\int(1-\cos^2x)^2\sin x\,dx=-\cos x+\frac23\cos^3x-\frac15\cos^5x+C$.

</details>

**3 ★★.** $\displaystyle\int_0^{\pi/2}\sin^2x\cos^2x\,dx$

<details>
<summary>Pista 1</summary>

$\sin x\cos x=\frac{\sin2x}{2}$, así que el integrando es $\frac{\sin^22x}{4}$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{\sin^22x}{4}=\frac{1-\cos4x}{8}$. Entre 0 y $\frac\pi2$: $\frac18\cdot\frac\pi2=\frac{\pi}{16}$.

</details>

**4 ★★.** Calcula $\displaystyle\int_0^{2\pi}\cos3x\cos5x\,dx$ y $\displaystyle\int_0^{2\pi}\cos^23x\,dx$.

<details>
<summary>Solución completa</summary>

$\frac12\int_0^{2\pi}[\cos2x+\cos8x]\,dx=0$, y $\int_0^{2\pi}\frac{1+\cos6x}{2}dx=\pi$.
(Cualquier intervalo de longitud $2\pi$ sirve igual que $[-\pi,\pi]$.)

</details>

**5 ★★.** El valor eficaz (rms) de un voltaje es $V_{\text{rms}}=\sqrt{\frac1T\int_0^TV(t)^2dt}$.
Calcúlalo para $V(t)=V_0\sin\omega t$. Si una toma en Colombia es de 120 V rms, ¿cuál es el voltaje
pico?

<details>
<summary>Pista 1</summary>

Usa el ejemplo 3: el promedio de $\sin^2$ en un periodo es $\frac12$.

</details>

<details>
<summary>Solución completa</summary>

$V_{\text{rms}}=\sqrt{V_0^2\cdot\frac12}=\frac{V_0}{\sqrt2}$, así que $V_0=120\sqrt2\approx170$ V.

</details>

**6 ★★.** $\displaystyle\int\frac{dx}{x^2\sqrt{9-x^2}}$

<details>
<summary>Pista 1</summary>

$x=3\sin\theta$: el integrando queda $\frac{3\cos\theta\,d\theta}{9\sin^2\theta\cdot3\cos\theta}$.

</details>

<details>
<summary>Pista 2</summary>

$\frac19\int\csc^2\theta\,d\theta=-\frac19\cot\theta$. En el triángulo, $\cot\theta=\frac{\sqrt{9-x^2}}{x}$.

</details>

<details>
<summary>Solución completa</summary>

$-\dfrac{\sqrt{9-x^2}}{9x}+C$.

</details>

**7 ★★ · opcional** *(salta si hiciste el ejemplo 9).* $\displaystyle\int\frac{dx}{\sqrt{x^2+9}}$

<details>
<summary>Solución completa</summary>

$x=3\tan\theta$: $\int\sec\theta\,d\theta=\ln|\sec\theta+\tan\theta|$, que vuelve como
$\ln\left(x+\sqrt{x^2+9}\right)+C$.

</details>

**8 ★★★.** Calcula $\displaystyle\int_0^1\sqrt{1+x^2}\,dx$ (es la longitud de la parábola
$y=\frac{x^2}{2}$ entre $x=0$ y $x=1$).

<details>
<summary>Pista 1</summary>

$x=\tan\theta$ lleva a $\int_0^{\pi/4}\sec^3\theta\,d\theta$.

</details>

<details>
<summary>Pista 2</summary>

Usa la fórmula de $\int\sec^3$ de la sección para profundizar. En $\theta=\frac\pi4$: $\sec=\sqrt2$, $\tan=1$.

</details>

<details>
<summary>Solución completa</summary>

$\frac12\left[\sec\theta\tan\theta+\ln|\sec\theta+\tan\theta|\right]_0^{\pi/4}=\frac12\left(\sqrt2+\ln(1+\sqrt2)\right)\approx1.148$.

</details>

**9 ★★★.** Una varilla de longitud $L$ con carga uniforme $\lambda$ está sobre el eje $x$, de
$x=0$ a $x=L$. Calcula la componente $E_y$ del campo en el punto $(0,a)$, frente a un extremo:
$E_y=\frac{\lambda a}{4\pi\varepsilon_0}\int_0^L\frac{dx}{(x^2+a^2)^{3/2}}$.

<details>
<summary>Pista 1</summary>

Usa la primitiva del ejemplo 8.

</details>

<details>
<summary>Solución completa</summary>

$E_y=\frac{\lambda a}{4\pi\varepsilon_0}\cdot\frac{L}{a^2\sqrt{L^2+a^2}}=\frac{\lambda}{4\pi\varepsilon_0}\,\frac{L}{a\sqrt{L^2+a^2}}$.
Es exactamente la mitad del resultado del ejemplo 8 (con la misma $L$): la varilla del ejemplo 8
son dos copias de esta, una a cada lado del punto, y por simetría las dos aportan la misma $E_y$.

</details>

## Errores comunes

- **Cambiar el signo del ángulo mitad:** $\sin^2x=\frac{1-\cos2x}{2}$ (con **menos**). Truco: en
  $x=0$, $\sin^2 0=0$.
- **Integrar como si fuera potencia:** $\int\sin^2x\,dx\neq\frac{\sin^3x}{3}$ (falta la derivada
  del seno; deriva para comprobar).
- **Olvidar el $dx$ en la sustitución trigonométrica:** con $x=a\sin\theta$,
  $dx=a\cos\theta\,d\theta$.
- **No volver a $x$:** el resultado debe quedar en la variable original. Dibuja el triángulo.

## Quiz

```{quiz} U2B · Integrales trigonométricas
? Calcula $\displaystyle\int_0^{2\pi}\sin^2x\,dx$.
= pi | π
> Promedio $\frac12$ por la longitud $2\pi$.

? Para $\displaystyle\int\frac{x^2}{\sqrt{4+x^2}}\,dx$, la sustitución adecuada es:
- [x] $x=2\tan\theta$
- [ ] $x=2\sin\theta$ :: Esa es para $\sqrt{4-x^2}$.
- [ ] $x=2\sec\theta$ :: Esa es para $\sqrt{x^2-4}$.
> $4+4\tan^2\theta=4\sec^2\theta$.

? ¿Cuánto vale $\displaystyle\int_{-\pi}^{\pi}\sin2x\,\sin3x\,dx$?
= 0 ~ 0.001
> Ortogonalidad: $m\neq n$.

? El valor promedio de $\cos^2(\omega t)$ en un periodo es:
= 1/2
> $\cos^2=\frac{1+\cos2\omega t}{2}$ y el coseno promedia cero.

? ¿Cuáles de estas son primitivas de $\sin x\cos x$? Marca todas.
- [x] $\dfrac{\sin^2x}{2}+C$
- [x] $-\dfrac{\cos^2x}{2}+C$
- [x] $-\dfrac{\cos2x}{4}+C$
- [ ] $\sin x\cdot\sin x+C$ :: Deriva: sale $2\sin x\cos x$, el doble.
> Las tres primeras difieren solo en constantes: $\frac{\sin^2x}{2}=-\frac{\cos^2x}{2}+\frac12=-\frac{\cos2x}{4}+\frac14$. ¡Respuestas distintas pueden ser todas correctas!
```

## Tarjetas de repaso

<details>
<summary>$\int\sin^mx\cos^nx\,dx$: estrategia</summary>

Si una potencia es impar, guarda un factor y convierte el resto con $\sin^2+\cos^2=1$. Si las
dos son pares, ángulo mitad.

</details>

<details>
<summary>Ángulo mitad</summary>

$\sin^2x=\frac{1-\cos2x}{2}$, $\cos^2x=\frac{1+\cos2x}{2}$. El promedio de $\sin^2$ en un periodo es $\frac12$.

</details>

<details>
<summary>Ortogonalidad</summary>

$\int_{-\pi}^{\pi}\sin mx\sin nx\,dx=\pi\delta_{mn}$, igual con cosenos; $\int_{-\pi}^{\pi}\sin mx\cos nx\,dx=0$.

</details>

<details>
<summary>Sustituciones trigonométricas</summary>

$\sqrt{a^2-x^2}$: $x=a\sin\theta$. $\sqrt{a^2+x^2}$: $x=a\tan\theta$. $\sqrt{x^2-a^2}$: $x=a\sec\theta$.

</details>

<details>
<summary>$\int\sec x\,dx$ y $\int\frac{dx}{(x^2+a^2)^{3/2}}$</summary>

$\ln|\sec x+\tan x|+C$ y $\frac{x}{a^2\sqrt{x^2+a^2}}+C$.

</details>

## Para leer más

- **Stewart**: en el capítulo de técnicas de integración, **"Integrales trigonométricas"** y
  **"Sustitución trigonométrica"** (con las tablas de estrategias).
- **Apostol**, vol. 1: los ejercicios de integración de **potencias de seno y coseno** y las
  fórmulas de reducción, en las secciones de integración de funciones trigonométricas.
- **Spivak**: el capítulo de **integración en términos elementales** (incluye la sustitución
  $t=\tan\frac x2$ que verás en la U2C).
- **Alonso-Finn**, vol. II (campos y ondas): el **campo eléctrico de distribuciones continuas**
  (varilla cargada), para ver la aplicación del ejemplo 8.
