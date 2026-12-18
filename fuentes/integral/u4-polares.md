# U4 · Coordenadas polares

**Tiempo estimado:** 2 h · **Prerrequisitos:** [U3B](u3b-arco-masa-trabajo-edo.ipynb) (longitud de
arco) y el [repaso de trigonometría](../modulo0/repasos/trigonometria.ipynb).
**Al terminar podrás:** pasar de cartesianas a polares y al revés, reconocer las curvas polares
típicas (círculos, cardioides, rosas, espirales), calcular áreas y longitudes en polares y leer
una órbita de Kepler escrita como $r(\theta)$.

## La idea · Esencial

Hay figuras que se describen mejor diciendo **qué tan lejos** está cada punto de un centro y
**en qué dirección**: la órbita de un planeta alrededor del Sol, el patrón de radiación de una
antena, el campo de una carga puntual, una espiral. Para eso se usan coordenadas polares
$(r,\theta)$: $r$ es la distancia al origen y $\theta$ el ángulo medido desde el eje $x$
positivo.

Al calcular áreas cambia el pedazo típico: en vez de rectángulos verticales se usan
**sectores circulares** delgados, como tajadas de pizza. Un sector de radio $r$ y ángulo
$d\theta$ tiene área $\frac12r^2\,d\theta$, y sumándolos:

$$
A=\frac12\int_\alpha^\beta r(\theta)^2\,d\theta .
$$

Esa misma fórmula, leída con $\theta$ dependiendo del tiempo, es la **segunda ley de Kepler**.

## 1. Coordenadas polares y conversión · Esencial

$$
x=r\cos\theta,\qquad y=r\sin\theta;\qquad\qquad r^2=x^2+y^2,\qquad\tan\theta=\frac yx .
$$

Tres cosas que no pasan en cartesianas:

- **Un punto tiene muchos nombres.** $(r,\theta)$, $(r,\theta+2\pi)$ y $(-r,\theta+\pi)$ son el
  mismo punto. Se permite $r<0$: significa "camina $|r|$ en la dirección opuesta a $\theta$".
- **$\tan\theta=y/x$ no fija el cuadrante.** $(1,1)$ y $(-1,-1)$ dan el mismo cociente; hay
  que mirar los signos de $x$ y $y$ (en Python, `np.arctan2(y, x)` lo hace bien).
- **El origen** tiene $r=0$ y cualquier $\theta$.

### Ejemplo 1

*De cartesianas a polares.* $(-1,\sqrt3)$: $r=\sqrt{1+3}=2$; $\tan\theta=-\sqrt3$ y el punto
está en el segundo cuadrante, así que $\theta=\frac{2\pi}{3}$ (no $-\frac\pi3$, que apunta al
cuarto cuadrante).

*De una ecuación polar a una cartesiana.* $r=2\sin\theta$. Multiplicando por $r$:
$r^2=2r\sin\theta$, es decir, $x^2+y^2=2y$, o sea $x^2+(y-1)^2=1$: un **círculo de radio 1
centrado en $(0,1)$** que pasa por el origen. El truco de multiplicar por $r$ sirve casi siempre
que aparecen $r\cos\theta$ o $r\sin\theta$.

## 2. Gráficas de curvas polares · Esencial

Una curva polar $r=f(\theta)$ se dibuja como un radar: para cada dirección $\theta$, marcas el
punto a distancia $f(\theta)$. Estrategia práctica:

1. Haz una tabla con $\theta=0,\frac\pi6,\frac\pi4,\frac\pi3,\frac\pi2,\dots$.
2. Busca **simetrías**: si $f(-\theta)=f(\theta)$ la curva es simétrica respecto al eje $x$
   (pasa con funciones de $\cos\theta$).
3. Busca **dónde $r=0$**: ahí la curva pasa por el origen, y lo hace tangente a la recta
   $\theta=\theta_0$.
4. Fíjate en dónde $r<0$: esa parte se dibuja del lado opuesto.

| Ecuación | Curva |
|---|---|
| $r=a$ | círculo de radio $a$ centrado en el origen |
| $\theta=\alpha$ | recta por el origen |
| $r=2a\cos\theta$, $r=2a\sin\theta$ | círculo de radio $a$ que pasa por el origen |
| $r=a(1+\cos\theta)$ | cardioide (tiene un "pico" en el origen) |
| $r=b+a\cos\theta$ | caracol o limazón; con $b<a$ tiene un lazo interno |
| $r=a\cos(k\theta)$ | rosa: $k$ pétalos si $k$ es impar, $2k$ si es par |
| $r=a\theta$ | espiral de Arquímedes (vueltas igualmente espaciadas) |
| $r=ae^{c\theta}$ | espiral logarítmica (concha del nautilo) |

```{code-cell}
:tags: [hide-input]
fig, ejes = plt.subplots(2, 3, figsize=(10, 6.4))
t = np.linspace(0, 2 * np.pi, 1000)
curvas = [
    (r"$r=2\sin\theta$", 2 * np.sin(t), t),
    (r"$r=1+\cos\theta$", 1 + np.cos(t), t),
    (r"$r=1+2\cos\theta$", 1 + 2 * np.cos(t), t),
    (r"$r=\cos 3\theta$", np.cos(3 * t), t),
    (r"$r=\cos 2\theta$", np.cos(2 * t), t),
    (r"$r=\theta/(2\pi)$, $0\leq\theta\leq 6\pi$", np.linspace(0, 3, 1000), np.linspace(0, 6 * np.pi, 1000)),
]
for eje, (nombre, r, th) in zip(ejes.flat, curvas):
    eje.plot(r * np.cos(th), r * np.sin(th), color="C0", lw=2)
    eje.axhline(0, color="gray", lw=0.6); eje.axvline(0, color="gray", lw=0.6)
    eje.set_aspect("equal"); eje.set_title(nombre)
    eje.set_xlabel("x"); eje.set_ylabel("y")
plt.tight_layout(); plt.show()
```

Mira la rosa $r=\cos3\theta$: tiene 3 pétalos, no 6. Entre $\theta=\pi$ y $2\pi$ los valores de
$r$ son los de antes con signo cambiado, y como $r<0$ dibuja hacia el lado opuesto, **la curva
vuelve a pasar por los mismos pétalos**. Por eso, para recorrerla una sola vez, basta
$0\le\theta\le\pi$. Con $k$ par no pasa: $r=\cos2\theta$ necesita todo $[0,2\pi]$ y tiene 4
pétalos.

## 3. Área en polares · Esencial

Corta la región entre $\theta=\alpha$ y $\theta=\beta$ en tajadas de ángulo $\Delta\theta$. Cada
tajada es casi un sector circular de radio $r(\theta_i)$, con área $\frac12r(\theta_i)^2\Delta\theta$.
Sumando y tomando el límite:

$$
\boxed{\;A=\frac12\int_\alpha^\beta r^2\,d\theta\;}
\qquad\qquad
A_{\text{entre curvas}}=\frac12\int_\alpha^\beta\left(r_{\text{ext}}^2-r_{\text{int}}^2\right)d\theta .
$$

Atención: es $\frac12\int(r_{\text{ext}}^2-r_{\text{int}}^2)$ y **no** $\frac12\int(r_{\text{ext}}-r_{\text{int}})^2$.

### Ejemplo 2 (cardioide)

$$
A=\frac12\int_0^{2\pi}(1+\cos\theta)^2\,d\theta=\frac12\int_0^{2\pi}\left(1+2\cos\theta+\cos^2\theta\right)d\theta
=\frac12\left(2\pi+0+\pi\right)=\frac{3\pi}{2}.
$$

Usamos $\int_0^{2\pi}\cos^2\theta\,d\theta=\pi$ (de la [U2B](u2b-trigonometricas.ipynb)).

### Ejemplo 3 (un pétalo de rosa)

En $r=\cos3\theta$ un pétalo va de un cero de $r$ al siguiente: $3\theta=\pm\frac\pi2$, o sea
$-\frac\pi6\le\theta\le\frac\pi6$.

$$
A_{\text{pétalo}}=\frac12\int_{-\pi/6}^{\pi/6}\cos^2 3\theta\,d\theta
=\frac12\int_{-\pi/6}^{\pi/6}\frac{1+\cos6\theta}{2}\,d\theta=\frac12\cdot\frac\pi6=\frac{\pi}{12}.
$$

Los tres pétalos suman $\frac\pi4$. Si hubieras integrado en $[0,2\pi]$ habrías obtenido
$\frac\pi2$: el doble, porque la curva se recorre dos veces.

### Ejemplo 4 (entre dos curvas)

Área dentro de $r=3\cos\theta$ y fuera de la cardioide $r=1+\cos\theta$. Se cortan donde
$3\cos\theta=1+\cos\theta$, o sea $\cos\theta=\frac12$, $\theta=\pm\frac\pi3$. Entre esos ángulos
el círculo está por fuera:

$$
A=\frac12\int_{-\pi/3}^{\pi/3}\left[9\cos^2\theta-(1+\cos\theta)^2\right]d\theta
=\int_{0}^{\pi/3}\left(8\cos^2\theta-2\cos\theta-1\right)d\theta
=\left[3\theta+2\sin2\theta-2\sin\theta\right]_0^{\pi/3}=\pi .
$$

(Usamos la simetría para integrar de $0$ a $\frac\pi3$ y $8\cos^2\theta=4+4\cos2\theta$.)

**Cuidado con las intersecciones.** Resolver $r_1(\theta)=r_2(\theta)$ puede no darte todos los
puntos donde las curvas se cortan: las dos pueden pasar por el origen en ángulos distintos, o
cruzarse en un punto que una curva alcanza con $r>0$ y la otra con $r<0$. **Dibuja siempre.**

## Simulación: trazar una curva polar y medir el área barrida

Mueve $\theta_{\text{fin}}$ para ver cómo se va trazando la curva desde $\theta=0$. La región
sombreada es la que barre el radio, y el título muestra $\frac12\int_0^{\theta_{\text{fin}}}r^2\,d\theta$.
Prueba la rosa con $k=3$: a partir de $\theta=\pi$ la curva repasa los pétalos y el "área"
sigue creciendo aunque no aparezca región nueva.

```{code-cell}
:tags: [hide-input]
def dibujar_polar(curva="rosa r = cos(kθ)", k=3, b=0.5, theta_fin=2 * np.pi):
    th = np.linspace(0, theta_fin, 1500)
    if curva.startswith("rosa"):
        f = lambda t: np.cos(k * t)
    elif curva.startswith("caracol"):
        f = lambda t: b + np.cos(t)
    else:
        f = lambda t: t / (2 * np.pi)
    r = f(th)
    x, y = r * np.cos(th), r * np.sin(th)
    area = 0.5 * np.trapezoid(r**2, th) if hasattr(np, "trapezoid") else 0.5 * np.trapz(r**2, th)
    fig, eje = plt.subplots(figsize=(6, 6))
    eje.fill(np.r_[0, x, 0], np.r_[0, y, 0], color="C1", alpha=0.35, lw=0)
    eje.plot(x, y, color="C0", lw=2, label=curva)
    eje.plot([0, x[-1]], [0, y[-1]], color="C3", lw=1.5, label="radio en θ_fin")
    lim = 1.1 * max(1.0, np.max(np.abs(np.r_[x, y])))
    eje.set_xlim(-lim, lim); eje.set_ylim(-lim, lim); eje.set_aspect("equal")
    eje.axhline(0, color="gray", lw=0.6); eje.axvline(0, color="gray", lw=0.6)
    eje.set_xlabel("x"); eje.set_ylabel("y")
    eje.set_title(f"θ_fin = {theta_fin:.2f} rad    ½∫ r² dθ = {area:.4f}")
    eje.legend(loc="upper right", fontsize=8); plt.show()

dibujar_polar()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_polar,
         curva=Dropdown(options=["rosa r = cos(kθ)", "caracol r = b + cos θ", "espiral r = θ/(2π)"]),
         k=IntSlider(value=3, min=1, max=8),
         b=FloatSlider(value=0.5, min=0, max=2, step=0.1),
         theta_fin=FloatSlider(value=2 * np.pi, min=0.1, max=4 * np.pi, step=0.05));
```

Cosas para probar: con $k=1$ la "rosa" es un círculo (¿cuál?); el caracol con $b=1$ es la
cardioide y su área llega a $\frac{3\pi}2\approx4.712$ en $\theta_{\text{fin}}=2\pi$; con $b<1$
aparece el lazo interno y el área barrida lo cuenta dos veces.

## 4. Longitud de arco en polares · Esencial

Una curva polar es una curva paramétrica con parámetro $\theta$:
$x=r(\theta)\cos\theta$, $y=r(\theta)\sin\theta$. Derivando y sumando los cuadrados (los términos
cruzados se cancelan):

$$
x'^2+y'^2=r^2+\left(\frac{dr}{d\theta}\right)^2
\qquad\Longrightarrow\qquad
L=\int_\alpha^\beta\sqrt{r^2+\left(\frac{dr}{d\theta}\right)^2}\,d\theta .
$$

Lectura geométrica: en un paso $d\theta$ el punto avanza $r\,d\theta$ de lado (por el arco) y
$dr$ hacia afuera, y esos dos desplazamientos son perpendiculares. Pitágoras hace el resto.

### Ejemplo 5 (perímetro de la cardioide)

$r=1+\cos\theta$, $r'=-\sin\theta$: $r^2+r'^2=2+2\cos\theta=4\cos^2\frac\theta2$. Entonces

$$
L=\int_0^{2\pi}2\left|\cos\tfrac\theta2\right|d\theta=2\cdot2\int_0^{\pi}\cos\tfrac\theta2\,d\theta=4\left[2\sin\tfrac\theta2\right]_0^{\pi}=8 .
$$

El valor absoluto importa: sin él, la integral de $0$ a $2\pi$ daría $0$.

## 5. Tangentes en polares · Para profundizar

Con $x(\theta)=r\cos\theta$ y $y(\theta)=r\sin\theta$, la pendiente es

$$
\frac{dy}{dx}=\frac{dy/d\theta}{dx/d\theta}=\frac{r'\sin\theta+r\cos\theta}{r'\cos\theta-r\sin\theta}.
$$

- Tangente **horizontal**: $\frac{dy}{d\theta}=0$ (con $\frac{dx}{d\theta}\neq0$).
- Tangente **vertical**: $\frac{dx}{d\theta}=0$ (con $\frac{dy}{d\theta}\neq0$).
- **En el origen**: si $r(\theta_0)=0$ y $r'(\theta_0)\neq0$, la pendiente se reduce a
  $\tan\theta_0$: la curva llega al origen tangente a la recta $\theta=\theta_0$. Así se ve en
  las rosas: cada pétalo nace tangente a las rectas donde $\cos k\theta=0$.

## 6. Cónicas en polares y órbitas · Para profundizar

Con un **foco** en el origen, todas las cónicas tienen la misma forma polar:

$$
r=\frac{p}{1+e\cos\theta},\qquad
\begin{cases}0\le e<1 & \text{elipse (}e=0\text{: círculo)}\\ e=1 & \text{parábola}\\ e>1 & \text{hipérbola}\end{cases}
$$

$e$ es la excentricidad y $p$ el *semilado recto*. Para una elipse, el punto más cercano al foco
(perihelio) está en $\theta=0$ con $r_{\min}=\frac p{1+e}$, el más lejano (afelio) en
$\theta=\pi$ con $r_{\max}=\frac p{1-e}$, y el semieje mayor es
$a=\frac{r_{\min}+r_{\max}}{2}=\frac{p}{1-e^2}$.

Esta es exactamente la forma de las órbitas bajo una fuerza $\propto1/r^2$: resolviendo las
ecuaciones de Newton en polares sale $r(\theta)$ con esta forma, con el Sol en un foco.

> **Conexión con Mecánica.** El área barrida por el radio que va del Sol al planeta cumple
> $\frac{dA}{dt}=\frac12r^2\frac{d\theta}{dt}$: es la fórmula de esta unidad con $\theta(t)$. Como
> el momento angular $L=mr^2\dot\theta$ se conserva en una fuerza central,
> $\frac{dA}{dt}=\frac{L}{2m}$ es constante: **áreas iguales en tiempos iguales** (segunda ley de
> Kepler). Lo viste en el capítulo de fuerzas centrales de Mecánica Newtoniana.

### Simulación: áreas iguales en tiempos iguales

La figura muestra una órbita $r=\frac{1}{1+e\cos\theta}$ dividida en sectores que el planeta
recorre en **tiempos iguales** (las posiciones se calculan con la ecuación de Kepler). Cerca del
perihelio los sectores son cortos y anchos; cerca del afelio, largos y delgados. El título
muestra sus áreas calculadas con $\frac12\int r^2\,d\theta$: son iguales.

```{code-cell}
:tags: [hide-input]
def dibujar_orbita(e=0.6, sectores=8):
    p = 1.0
    # posiciones a tiempos iguales: anomalía media M -> excéntrica E (Newton) -> verdadera θ
    M = np.linspace(0, 2 * np.pi, sectores + 1)
    E = M.copy()
    for _ in range(50):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    th = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    th = np.unwrap(th)
    r = lambda t: p / (1 + e * np.cos(t))
    fig, eje = plt.subplots(figsize=(7.5, 5))
    areas = []
    for i in range(sectores):
        t = np.linspace(th[i], th[i + 1], 300)
        areas.append(0.5 * np.sum((r(t[1:])**2 + r(t[:-1])**2) / 2 * np.diff(t)))
        eje.fill(np.r_[0, r(t) * np.cos(t), 0], np.r_[0, r(t) * np.sin(t), 0],
                 color="C1" if i % 2 == 0 else "C0", alpha=0.45, lw=0)
    t = np.linspace(0, 2 * np.pi, 800)
    eje.plot(r(t) * np.cos(t), r(t) * np.sin(t), "k", lw=1.5)
    eje.plot(r(th) * np.cos(th), r(th) * np.sin(th), "o", color="C3", ms=5, label="posición cada T/N")
    eje.plot(0, 0, "*", color="gold", ms=18, mec="k", label="Sol (foco)")
    eje.set_aspect("equal"); eje.set_xlabel("x"); eje.set_ylabel("y")
    eje.set_title("áreas de los sectores: " + ", ".join(f"{a:.3f}" for a in areas[:4]) + ", …", fontsize=10)
    eje.legend(loc="upper right", fontsize=8); plt.show()

dibujar_orbita()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_orbita, e=FloatSlider(value=0.6, min=0, max=0.85, step=0.05),
         sectores=IntSlider(value=8, min=4, max=16));
```

> **Conexión con Cálculo Vectorial.** La fórmula $\frac12\int r^2\,d\theta$ es el caso más
> simple de una integral doble en polares: el elemento de área es $dA=r\,dr\,d\theta$ (un
> "rectángulo polar" de lados $dr$ y $r\,d\theta$), y
> $\int_\alpha^\beta\int_0^{r(\theta)}r\,dr\,d\theta=\frac12\int_\alpha^\beta r(\theta)^2\,d\theta$.
> Con integrales dobles en polares calcularás masas de discos, la integral de la gaussiana y
> mucho más: [U04 de Cálculo Vectorial](../vectorial/u04-integrales-dobles.ipynb).

## Ejercicios

**1 ★.** Pasa $(r,\theta)=\left(4,\frac{5\pi}{6}\right)$ a cartesianas y $(x,y)=(-3,3)$ a polares
con $r>0$ y $0\le\theta<2\pi$.

<details>
<summary>Solución completa</summary>

$x=4\cos\frac{5\pi}6=-2\sqrt3$, $y=4\sin\frac{5\pi}6=2$.
Para $(-3,3)$: $r=3\sqrt2$; $\tan\theta=-1$ y el punto está en el segundo cuadrante:
$\theta=\frac{3\pi}4$.

</details>

**2 ★ · opcional** *(salta si el ejemplo 1 te salió sin dudar).* Escribe $r=6\cos\theta$ en
cartesianas e identifica la curva; escribe la recta $x=3$ en polares.

<details>
<summary>Pista 1</summary>

Multiplica por $r$ y completa el cuadrado.

</details>

<details>
<summary>Solución completa</summary>

$r^2=6r\cos\theta\Rightarrow x^2+y^2=6x\Rightarrow(x-3)^2+y^2=9$: círculo de radio 3 centrado
en $(3,0)$. La recta: $r\cos\theta=3$, o sea $r=3\sec\theta$ con $-\frac\pi2<\theta<\frac\pi2$.

</details>

**3 ★★.** Dibuja el caracol $r=1+2\cos\theta$: ¿dónde vale $r$ cero?, ¿en qué intervalo de
$\theta$ se traza el lazo interno?, ¿cuál es el punto más lejano del origen? Después calcula el
área del lazo interno.

<details>
<summary>Pista 1</summary>

$r=0$ cuando $\cos\theta=-\frac12$. Entre esos dos ángulos $r<0$: esa parte es el lazo interno.

</details>

<details>
<summary>Pista 2</summary>

El lazo interno va de $\theta=\frac{2\pi}3$ a $\frac{4\pi}3$. Desarrolla
$(1+2\cos\theta)^2=1+4\cos\theta+4\cos^2\theta=3+4\cos\theta+2\cos2\theta$.

</details>

<details>
<summary>Solución completa</summary>

$r=0$ en $\theta=\frac{2\pi}{3}$ y $\frac{4\pi}{3}$; el punto más lejano es $r=3$ en $\theta=0$,
es decir $(3,0)$. Lazo interno:

$$
\frac12\int_{2\pi/3}^{4\pi/3}(3+4\cos\theta+2\cos2\theta)\,d\theta
=\frac12\left[3\theta+4\sin\theta+\sin2\theta\right]_{2\pi/3}^{4\pi/3}
=\frac12\left(2\pi-4\sqrt3+\sqrt3\right)=\pi-\frac{3\sqrt3}{2}\approx0.544 .
$$

</details>

**4 ★★.** Calcula con la fórmula polar el área encerrada por $r=2\sin\theta$ y comprueba con
$\pi R^2$. ¿Por qué no se integra de $0$ a $2\pi$?

<details>
<summary>Solución completa</summary>

El círculo se recorre una vez con $0\le\theta\le\pi$:
$\frac12\int_0^\pi4\sin^2\theta\,d\theta=2\cdot\frac\pi2=\pi=\pi\cdot1^2$ ✓.
De $\pi$ a $2\pi$, $r<0$ y la curva repasa el mismo círculo; integrar hasta $2\pi$ daría $2\pi$.

</details>

**5 ★★.** Área de un pétalo de $r=\sin2\theta$ y de la rosa completa.

<details>
<summary>Pista 1</summary>

Un pétalo va de un cero de $\sin2\theta$ al siguiente: $0\le\theta\le\frac\pi2$. ¿Cuántos pétalos
tiene la rosa si $k=2$?

</details>

<details>
<summary>Solución completa</summary>

$\frac12\int_0^{\pi/2}\sin^22\theta\,d\theta=\frac12\cdot\frac\pi4=\frac\pi8$. Hay 4 pétalos:
total $\frac\pi2$.

</details>

**6 ★ · opcional** *(salta si hiciste el 5).* Área total de la rosa $r=\cos4\theta$. ¿Ves un patrón con
el ejemplo 3 y el ejercicio 5?

<details>
<summary>Solución completa</summary>

8 pétalos de $\frac12\int_{-\pi/8}^{\pi/8}\cos^24\theta\,d\theta=\frac{\pi}{16}$ cada uno: total
$\frac\pi2$. Patrón: la rosa $r=\cos k\theta$ encierra $\frac\pi2$ si $k$ es par y $\frac\pi4$ si
es impar, sin importar $k$.

</details>

**7 ★★★.** Área de la región dentro de la cardioide $r=1+\cos\theta$ y fuera del círculo $r=1$.

<details>
<summary>Pista 1</summary>

Se cortan donde $\cos\theta=0$. Dibuja: ¿en qué intervalo la cardioide está por fuera?

</details>

<details>
<summary>Pista 2</summary>

$A=\frac12\int_{-\pi/2}^{\pi/2}\left[(1+\cos\theta)^2-1\right]d\theta=\frac12\int_{-\pi/2}^{\pi/2}(2\cos\theta+\cos^2\theta)\,d\theta$.

</details>

<details>
<summary>Solución completa</summary>

$\frac12\left[2\cdot2+\frac\pi2\right]=2+\frac\pi4\approx2.785$.

</details>

**8 ★★★.** Área de la región común a los círculos $r=2\cos\theta$ y $r=2\sin\theta$.

<details>
<summary>Pista 1</summary>

Se cortan en el origen y en $\theta=\frac\pi4$. Dibuja: la región común es una "lente" simétrica
respecto a la recta $\theta=\frac\pi4$.

</details>

<details>
<summary>Pista 2</summary>

Entre $0$ y $\frac\pi4$ la frontera de la lente es el círculo $r=2\sin\theta$; entre $\frac\pi4$
y $\frac\pi2$ es $r=2\cos\theta$. No es una sola integral "exterior menos interior".

</details>

<details>
<summary>Solución completa</summary>

Por simetría, $A=2\cdot\frac12\int_0^{\pi/4}4\sin^2\theta\,d\theta=4\left[\frac\theta2-\frac{\sin2\theta}{4}\right]_0^{\pi/4}=\frac\pi2-1\approx0.571$.

</details>

**9 ★★.** (a) Longitud del círculo $r=2\cos\theta$ (comprueba con $2\pi R$). (b) Longitud de la
espiral logarítmica $r=e^\theta$ para $-\infty<\theta\le0$: da infinitas vueltas alrededor del
origen, ¿su longitud es finita?

<details>
<summary>Pista 1</summary>

(b) $r^2+r'^2=2e^{2\theta}$. Es una integral impropia como las de la [U2C](u2c-fracciones-impropias.ipynb).

</details>

<details>
<summary>Solución completa</summary>

(a) $r^2+r'^2=4\cos^2\theta+4\sin^2\theta=4$: $L=\int_0^\pi2\,d\theta=2\pi=2\pi\cdot1$ ✓.
(b) $L=\int_{-\infty}^0\sqrt2\,e^\theta\,d\theta=\sqrt2$. Sí: infinitas vueltas cada vez más
pequeñas con longitud total finita.

</details>

**10 ★★★.** Longitud de la primera vuelta de la espiral de Arquímedes $r=\theta$,
$0\le\theta\le2\pi$.

<details>
<summary>Pista 1</summary>

$L=\int_0^{2\pi}\sqrt{\theta^2+1}\,d\theta$: sustitución trigonométrica $\theta=\tan u$
(U2B) o, más corto, $\theta=\sinh u$.

</details>

<details>
<summary>Solución completa</summary>

$\int\sqrt{\theta^2+1}\,d\theta=\frac12\left[\theta\sqrt{\theta^2+1}+\ln\left(\theta+\sqrt{\theta^2+1}\right)\right]+C$, así que
$L=\frac12\left[2\pi\sqrt{4\pi^2+1}+\ln\left(2\pi+\sqrt{4\pi^2+1}\right)\right]\approx21.26$.
Comprobación numérica: Simpson con 20 subintervalos ya da $21.256$.

</details>

**11 ★★ · para profundizar.** Encuentra los puntos de la cardioide $r=1+\cos\theta$ con tangente horizontal.

<details>
<summary>Pista 1</summary>

$\frac{dy}{d\theta}=r'\sin\theta+r\cos\theta=-\sin^2\theta+\cos\theta+\cos^2\theta$. Escríbelo
solo con $\cos\theta$ y factoriza.

</details>

<details>
<summary>Solución completa</summary>

$\frac{dy}{d\theta}=2\cos^2\theta+\cos\theta-1=(2\cos\theta-1)(\cos\theta+1)=0$. Con
$\cos\theta=\frac12$: $\theta=\pm\frac\pi3$, $r=\frac32$, puntos
$\left(\frac34,\pm\frac{3\sqrt3}{4}\right)$. Con $\cos\theta=-1$ se llega al origen, pero ahí
también $\frac{dx}{d\theta}=0$: es el pico de la cardioide, no una tangente horizontal.

</details>

**12 ★★★ · para profundizar.** Un cometa sigue la órbita $r=\frac{2}{1+0.8\cos\theta}$ con $r$ en unidades
astronómicas (UA) y el Sol en el origen. Halla su distancia mínima y máxima al Sol, el semieje
mayor y, con la tercera ley de Kepler ($T^2=a^3$ con $T$ en años y $a$ en UA), su periodo.

<details>
<summary>Pista 1</summary>

$r$ es mínimo cuando el denominador es máximo ($\theta=0$) y máximo cuando es mínimo ($\theta=\pi$).

</details>

<details>
<summary>Solución completa</summary>

$r_{\min}=\frac2{1.8}\approx1.11$ UA, $r_{\max}=\frac2{0.2}=10$ UA,
$a=\frac{1.11+10}2\approx5.56$ UA (igual a $\frac{p}{1-e^2}=\frac{2}{0.36}$), y
$T=a^{3/2}\approx13.1$ años.

</details>

## Errores comunes

- **Recorrer la curva dos veces.** El círculo $r=2\sin\theta$ se completa en $[0,\pi]$ y la rosa
  $r=\cos3\theta$ también; integrar en $[0,2\pi]$ duplica el área. Dibuja antes de poner límites.
- **$\theta=\arctan(y/x)$ sin mirar el cuadrante.** $(-1,\sqrt3)$ tiene $\theta=\frac{2\pi}3$, no
  $-\frac\pi3$.
- **Perder intersecciones.** Resolver $r_1=r_2$ no detecta cruces en el origen ni puntos que una
  curva alcanza con $r$ negativo.
- **Fórmulas cruzadas con las cartesianas.** El área es $\frac12\int r^2\,d\theta$ (no
  $\int r\,d\theta$) y la longitud es $\int\sqrt{r^2+r'^2}\,d\theta$ (no $\int\sqrt{1+r'^2}\,d\theta$).

## Quiz

```{quiz} U4 · Coordenadas polares
? El punto con coordenadas polares $\left(2,\frac{3\pi}{4}\right)$ es, en cartesianas:
- [x] $\left(-\sqrt2,\sqrt2\right)$
- [ ] $\left(\sqrt2,-\sqrt2\right)$ :: Ese es el punto en $\theta=-\frac\pi4$.
- [ ] $\left(-1,\sqrt3\right)$ :: Ese corresponde a $\theta=\frac{2\pi}{3}$.
> $x=2\cos\frac{3\pi}4=-\sqrt2$, $y=2\sin\frac{3\pi}4=\sqrt2$.

? Usando $A=\frac12\int r^2\,d\theta$, ¿cuál es el área encerrada por el círculo $r=3$?
= 9*pi ~ 1% | 9π ≈ 28.27
> $\frac12\int_0^{2\pi}9\,d\theta=9\pi$, que es $\pi R^2$ con $R=3$.

? ¿Cuántos pétalos tiene la rosa $r=\cos5\theta$?
- [x] 5
- [ ] 10 :: Con $k$ impar la curva repasa los mismos pétalos; el doble solo ocurre con $k$ par.
- [ ] 2.5
> $k$ impar: $k$ pétalos. $k$ par: $2k$.

? Área de un pétalo de $r=\cos2\theta$ (pétalo entre $-\frac\pi4$ y $\frac\pi4$):
= pi/8 ~ 1% | π/8 ≈ 0.3927
> $\frac12\int_{-\pi/4}^{\pi/4}\cos^22\theta\,d\theta=\frac12\cdot\frac\pi4$.

? La longitud de una curva polar $r(\theta)$ es:
- [x] $\int\sqrt{r^2+(dr/d\theta)^2}\,d\theta$
- [ ] $\int\sqrt{1+(dr/d\theta)^2}\,d\theta$ :: Esa es la versión cartesiana con $r$ en lugar de $y$; falta el desplazamiento lateral $r\,d\theta$.
- [ ] $\frac12\int r^2\,d\theta$ :: Esa es el área.
> En un paso $d\theta$ el punto se mueve $r\,d\theta$ de lado y $dr$ hacia afuera.

? La curva $r=\dfrac{4}{1+\cos\theta}$ es:
- [x] una parábola
- [ ] una elipse :: Para una elipse la excentricidad debe ser menor que 1.
- [ ] una hipérbola
> Es la forma $\frac{p}{1+e\cos\theta}$ con $e=1$.
```

## Tarjetas de repaso

<details>
<summary>Conversión</summary>

$x=r\cos\theta$, $y=r\sin\theta$, $r^2=x^2+y^2$, $\tan\theta=\frac yx$ mirando el cuadrante.
Para pasar una ecuación polar a cartesiana, multiplica por $r$.

</details>

<details>
<summary>Curvas típicas</summary>

$r=2a\cos\theta$: círculo por el origen. $r=a(1+\cos\theta)$: cardioide. $r=\cos k\theta$: $k$
pétalos ($k$ impar) o $2k$ ($k$ par). $r=a\theta$: espiral.

</details>

<details>
<summary>Área en polares</summary>

$A=\frac12\int_\alpha^\beta r^2\,d\theta$; entre curvas $\frac12\int(r_{\text{ext}}^2-r_{\text{int}}^2)\,d\theta$.
Dibuja para no recorrer la curva dos veces.

</details>

<details>
<summary>Longitud en polares</summary>

$L=\int_\alpha^\beta\sqrt{r^2+r'^2}\,d\theta$. Cardioide $r=1+\cos\theta$: $L=8$.

</details>

<details>
<summary>Cónicas y Kepler</summary>

$r=\frac p{1+e\cos\theta}$ con foco en el origen: elipse $e<1$, parábola $e=1$, hipérbola $e>1$.
$\frac{dA}{dt}=\frac12r^2\dot\theta=\frac{L}{2m}$: áreas iguales en tiempos iguales.

</details>

## Para leer más

- **Stewart**: en el capítulo de **ecuaciones paramétricas y coordenadas polares**, las
  secciones **"Coordenadas polares"** (gráficas y tangentes), **"Áreas y longitudes en
  coordenadas polares"** y **"Secciones cónicas en coordenadas polares"** (con las leyes de
  Kepler).
- **Apostol**, vol. 1: en las aplicaciones de la integración, la parte de **área en coordenadas
  polares**; y en los capítulos de geometría analítica con vectores, **cónicas en coordenadas
  polares** y la deducción de las **leyes de Kepler** con funciones vectoriales.
- **Spivak**: el apéndice sobre **coordenadas polares** y el capítulo del **movimiento
  planetario**, donde las leyes de Kepler se deducen con cuidado.
- **Kleppner-Kolenkow**: el capítulo de **fuerzas centrales** (conservación del momento angular,
  la ley de las áreas y la ecuación de la órbita como cónica).
