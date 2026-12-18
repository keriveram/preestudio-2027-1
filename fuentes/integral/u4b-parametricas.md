# U4B · Curvas paramétricas

**Tiempo estimado:** 2 h · **Prerrequisitos:** [U3B](u3b-arco-masa-trabajo-edo.ipynb) (longitud de
arco y superficies de revolución) y la [U2B](u2b-trigonometricas.ipynb) (potencias de seno y
coseno). La [U4](u4-polares.ipynb) ayuda pero no es indispensable.
**Al terminar podrás:** describir una curva con un parámetro y volver a la ecuación cartesiana,
calcular pendientes y concavidad sin despejar $y$, calcular áreas, longitudes y superficies de
revolución de curvas paramétricas, y leer la cicloide como la trayectoria de un punto de una rueda.

## La idea · Esencial

Hasta ahora las curvas eran gráficas $y=f(x)$: a cada $x$ le toca un solo $y$. Pero la trayectoria
de algo que se mueve no tiene por qué ser así. Un punto pegado al borde de una llanta de
bicicleta sube, baja, se detiene un instante al tocar el piso y vuelve a subir; un círculo
completo no es la gráfica de ninguna función. La salida es describir la curva como un
**recorrido en el tiempo**:

$$
x=x(t),\qquad y=y(t),\qquad t_0\le t\le t_1 .
$$

$t$ es el **parámetro** (casi siempre se lee como tiempo). Con esa descripción se recuperan
todas las herramientas de la U3: la pendiente es un cociente de velocidades, el área es
$\int y\,dx$ escrita con $dx=x'(t)\,dt$ y la longitud es la integral de la rapidez.

## 1. Curvas paramétricas y cómo eliminar el parámetro · Esencial

Una curva paramétrica trae más información que su dibujo: dice **por dónde** pasa el punto,
**en qué sentido** y **con qué rapidez**. Dos parametrizaciones pueden dar el mismo dibujo:

- $x=\cos t$, $y=\sin t$, $0\le t\le2\pi$: el círculo unitario, una vuelta, en sentido antihorario.
- $x=\cos2t$, $y=\sin2t$, $0\le t\le2\pi$: el mismo círculo, pero **dos vueltas** y al doble de
  velocidad.
- $x=\sin t$, $y=\cos t$: el mismo círculo en sentido **horario**, empezando arriba.

**Eliminar el parámetro** es buscar una relación entre $x$ y $y$ sin $t$. Dos trucos cubren casi
todo: despejar $t$ de una ecuación y reemplazarlo en la otra, o usar una identidad como
$\cos^2t+\sin^2t=1$.

### Ejemplo 1

*Una elipse.* $x=1+2\cos t$, $y=-1+3\sin t$. Despejando, $\cos t=\frac{x-1}2$ y
$\sin t=\frac{y+1}3$, y con $\cos^2t+\sin^2t=1$:

$$
\left(\frac{x-1}{2}\right)^2+\left(\frac{y+1}{3}\right)^2=1,
$$

una elipse centrada en $(1,-1)$ con semiejes $2$ (horizontal) y $3$ (vertical).

*Media parábola.* $x=e^t$, $y=e^{2t}$, $t\in\mathbb R$. Como $y=(e^t)^2=x^2$, el dibujo está
sobre la parábola $y=x^2$, pero **solo la mitad con $x>0$**, porque $e^t$ nunca es negativo ni
cero. Eliminar el parámetro puede hacerte olvidar esa restricción: revísala siempre.

```{code-cell}
:tags: [hide-input]
fig, ejes = plt.subplots(1, 4, figsize=(13, 3.6))
t = np.linspace(0, 2 * np.pi, 1000)
curvas = [
    ("círculo: (cos t, sen t)", np.cos(t), np.sin(t)),
    ("elipse: (1+2cos t, −1+3sen t)", 1 + 2 * np.cos(t), -1 + 3 * np.sin(t)),
    ("cicloide: (t − sen t, 1 − cos t)", t - np.sin(t), 1 - np.cos(t)),
    ("Lissajous: (sen 3t, sen 2t)", np.sin(3 * t), np.sin(2 * t)),
]
for eje, (nombre, x, y) in zip(ejes, curvas):
    eje.plot(x, y, color="C0", lw=2)
    eje.plot(x[0], y[0], "o", color="C3", label="t = 0")
    k = 60
    eje.annotate("", xy=(x[k + 5], y[k + 5]), xytext=(x[k], y[k]),
                 arrowprops=dict(arrowstyle="->", color="C3", lw=1.5))
    eje.axhline(0, color="gray", lw=0.6); eje.axvline(0, color="gray", lw=0.6)
    eje.set_aspect("equal"); eje.set_title(nombre, fontsize=9)
    eje.set_xlabel("x"); eje.set_ylabel("y"); eje.legend(fontsize=7, loc="best")
plt.tight_layout(); plt.show()
```

El punto rojo marca dónde empieza cada curva y la flecha el sentido de recorrido. La última es una
**figura de Lissajous**: dos oscilaciones perpendiculares con frecuencias $3$ y $2$.

## 2. La cicloide · Esencial

Una rueda de radio $a$ rueda sin deslizar sobre el eje $x$. ¿Qué curva dibuja un punto de su
borde que empieza tocando el piso?

Después de girar un ángulo $t$, la rueda avanzó lo mismo que desenrolló de su borde: el centro
está en $(at,\ a)$. Visto desde el centro, el punto quedó a distancia $a$ en la dirección que
forma un ángulo $t$ con la vertical hacia abajo, girada hacia atrás: $(-a\sin t,\ -a\cos t)$.
Sumando:

$$
\boxed{\;x=a(t-\sin t),\qquad y=a(1-\cos t)\;}
$$

Cada vuelta ($t$ de $0$ a $2\pi$) dibuja un **arco** de ancho $2\pi a$ y altura $2a$. En
$t=0,2\pi,4\pi,\dots$ el punto toca el piso y su velocidad es **cero**: ahí la curva tiene una
punta (un *cúspide*). La cicloide es famosa por dos propiedades de la mecánica: es la curva de
descenso más rápido entre dos puntos (la *braquistócrona*) y un péndulo que oscila sobre ella
tiene un período que no depende de la amplitud (la *tautócrona*).

> **Conexión con Mecánica Analítica I.** Las dos propiedades se demuestran en la
> [U08 de Analítica](../analitica/u08-problemas-variacionales.ipynb), con la cicloide colgando hacia abajo: la ecuación de la curva más
> rápida se integra justo con esta parametrización, $y=a(1-\cos t)$, y una simulación pone a competir una bolita por la cicloide contra
> una por la recta y otra por una parábola.

## 3. Tangentes y concavidad · Esencial

Si $x'(t)\neq0$, la regla de la cadena $\frac{dy}{dt}=\frac{dy}{dx}\frac{dx}{dt}$ da la pendiente
sin despejar $y$:

$$
\boxed{\;\frac{dy}{dx}=\frac{dy/dt}{dx/dt}\;}
\qquad\qquad
\frac{d^2y}{dx^2}=\frac{\dfrac{d}{dt}\!\left(\dfrac{dy}{dx}\right)}{dx/dt}.
$$

- Tangente **horizontal**: $y'(t)=0$ con $x'(t)\neq0$.
- Tangente **vertical**: $x'(t)=0$ con $y'(t)\neq0$.
- Si **las dos** derivadas son cero, la fórmula no decide: hay que tomar el límite del cociente.
  Puede salir una tangente normal, una punta o cualquier cosa.

Cuidado con la segunda derivada: **no** es $\frac{y''(t)}{x''(t)}$. Se deriva la pendiente
respecto a $t$ y se divide otra vez por $x'(t)$.

### Ejemplo 2 (la cicloide)

Con $x'=a(1-\cos t)$ y $y'=a\sin t$:

$$
\frac{dy}{dx}=\frac{\sin t}{1-\cos t}=\frac{2\sin\frac t2\cos\frac t2}{2\sin^2\frac t2}=\cot\frac t2 .
$$

En $t=\frac\pi2$ la pendiente es $\cot\frac\pi4=1$, en el punto $\left(a\left(\frac\pi2-1\right),\ a\right)$.
La tangente es horizontal donde $\cot\frac t2=0$, o sea $t=\pi$: la cima del arco. Cuando
$t\to0^+$, $\cot\frac t2\to+\infty$: la curva llega al piso **vertical**, y por eso se forma la
punta. Para la concavidad:

$$
\frac{d^2y}{dx^2}=\frac{-\frac12\csc^2\frac t2}{a(1-\cos t)}=\frac{-\frac12\csc^2\frac t2}{2a\sin^2\frac t2}=-\frac{1}{4a\sin^4\frac t2}<0 :
$$

cada arco es cóncavo hacia abajo en todo su recorrido.

## 4. Área bajo una curva paramétrica · Esencial

El área bajo una gráfica es $\int y\,dx$. Si $x$ y $y$ dependen de $t$, se cambia $dx$ por
$x'(t)\,dt$:

$$
\boxed{\;A=\int_{t_0}^{t_1}y(t)\,x'(t)\,dt\;}
$$

con $t_0$ y $t_1$ elegidos para que $x$ vaya de izquierda a derecha. Si la curva se recorre de
derecha a izquierda, la integral sale con el signo cambiado.

### Ejemplo 3 (un arco de cicloide)

$$
A=\int_0^{2\pi}a(1-\cos t)\cdot a(1-\cos t)\,dt=a^2\int_0^{2\pi}\left(1-2\cos t+\cos^2t\right)dt=a^2(2\pi-0+\pi)=3\pi a^2 .
$$

El área bajo un arco es **tres veces el área de la rueda**. Galileo lo sospechó pesando recortes
de papel; Torricelli y Roberval lo demostraron.

### Ejemplo 4 (la elipse y el signo)

$x=a\cos t$, $y=b\sin t$, $0\le t\le2\pi$ recorre la elipse una vez, en sentido antihorario.

$$
\int_0^{2\pi}y\,x'\,dt=\int_0^{2\pi}b\sin t\,(-a\sin t)\,dt=-ab\pi .
$$

El valor absoluto es el área encerrada, $\pi ab$. El signo menos aparece porque en la mitad de
arriba (la que aporta el área) el punto va de derecha a izquierda. Regla práctica: para una
curva cerrada recorrida una vez en sentido antihorario, $\int y\,x'\,dt=-A$ y
$\int x\,y'\,dt=+A$.

## Simulación: la rueda que dibuja la cicloide

La rueda de radio $1$ rueda hacia la derecha. El punto que se sigue está a distancia $d$ del eje:
$d=1$ es un punto del borde (la cicloide), $d<1$ un reflector montado en un rayo y $d>1$ un punto
de una pestaña más grande que la rueda, como la de una rueda de tren. La flecha roja es la
velocidad del punto, $(x'(t),y'(t))$, y el título compara la distancia que recorrió el punto,
$\int_0^t\sqrt{x'^2+y'^2}\,dt$, con la que recorrió el eje, que es $t$.

```{code-cell}
:tags: [hide-input]
def rueda(t_fin=4.0, d=1.0):
    t = np.linspace(0, t_fin, 1500)
    x, y = t - d * np.sin(t), 1 - d * np.cos(t)
    vx, vy = 1 - d * np.cos(t), d * np.sin(t)
    rapidez = np.sqrt(vx**2 + vy**2)
    integrar = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
    recorrido = integrar(rapidez, t)
    fig, eje = plt.subplots(figsize=(11, 3.8))
    s = np.linspace(0, 2 * np.pi, 200)
    eje.plot(t_fin + np.cos(s), 1 + np.sin(s), color="gray", lw=1.5)
    eje.plot([t_fin, x[-1]], [1, y[-1]], color="gray", lw=1)
    eje.plot(t_fin, 1, "o", color="gray", ms=4)
    eje.plot(x, y, color="C0", lw=2, label=f"trayectoria del punto (d = {d:.2f})")
    eje.plot(x[-1], y[-1], "o", color="C3", ms=7)
    eje.annotate("", xy=(x[-1] + 0.6 * vx[-1], y[-1] + 0.6 * vy[-1]), xytext=(x[-1], y[-1]),
                 arrowprops=dict(arrowstyle="->", color="C3", lw=2))
    eje.axhline(0, color="k", lw=1)
    eje.set_xlim(-1.8, 4 * np.pi + 2); eje.set_ylim(-0.3, 2.8)
    eje.set_aspect("equal"); eje.set_xlabel("x"); eje.set_ylabel("y")
    eje.set_title(f"t = {t_fin:.2f} rad   ·   recorrido del punto = {recorrido:.3f}   ·   recorrido del eje = {t_fin:.3f}")
    eje.legend(loc="upper left", fontsize=8); plt.show()

rueda(4.0, 1.0)
```

```{code-cell}
:tags: [interactivo]
interact(rueda, t_fin=FloatSlider(value=4.0, min=0.05, max=4 * np.pi, step=0.05),
         d=FloatSlider(value=1.0, min=0.0, max=1.6, step=0.05));
```

Cosas para probar: con $d=1$ y $t=2\pi$ el punto recorrió exactamente $8$ (lo demostramos en la
sección siguiente), más que los $2\pi\approx6.283$ del eje. En el instante en que el punto toca el
piso la flecha desaparece: la velocidad es cero. Con $d>1$ la curva hace un **lazo** y el punto
llega a ir **hacia atrás** mientras está abajo, aunque el tren vaya hacia adelante.

## 5. Longitud de arco · Esencial

En un paso $dt$ el punto se mueve $dx=x'\,dt$ y $dy=y'\,dt$; por Pitágoras avanza
$\sqrt{x'^2+y'^2}\,dt$. Sumando:

$$
\boxed{\;L=\int_{t_0}^{t_1}\sqrt{x'(t)^2+y'(t)^2}\,dt\;}
$$

El integrando es la **rapidez**, así que $L$ es la distancia recorrida. Coincide con la longitud
de la curva **solo si el punto la recorre una vez**: con $x=\cos2t$, $y=\sin2t$ en $[0,2\pi]$ la
integral da $4\pi$, el doble del perímetro.

### Ejemplo 5 (la circunferencia mide $2\pi R$)

Con $x=R\cos t$, $y=R\sin t$: $x'^2+y'^2=R^2\sin^2t+R^2\cos^2t=R^2$, y

$$
L=\int_0^{2\pi}R\,dt=2\pi R .
$$

Compara con la [U3B](u3b-arco-masa-trabajo-edo.ipynb), donde la misma cuenta con
$y=\sqrt{R^2-x^2}$ obligaba a una integral impropia en los extremos (la derivada se va a infinito
en $x=\pm R$). La parametrización evita ese problema.

### Ejemplo 6 (un arco de cicloide)

$$
x'^2+y'^2=a^2\left[(1-\cos t)^2+\sin^2t\right]=2a^2(1-\cos t)=4a^2\sin^2\tfrac t2 ,
$$

y como $\sin\frac t2\ge0$ en $[0,2\pi]$:

$$
L=\int_0^{2\pi}2a\sin\tfrac t2\,dt=\left[-4a\cos\tfrac t2\right]_0^{2\pi}=8a .
$$

Un número entero sin $\pi$, aunque la curva sale de una rueda.

## 6. Superficies de revolución · Para profundizar

Si la curva (con $y\ge0$) gira alrededor del eje $x$, cada pedacito de longitud $ds$ barre una
banda de radio $y$:

$$
S=2\pi\int_{t_0}^{t_1}y(t)\sqrt{x'(t)^2+y'(t)^2}\,dt .
$$

Alrededor del eje $y$ se cambia el radio $y(t)$ por $|x(t)|$.

### Ejemplo 7 (la esfera)

El semicírculo superior $x=R\cos t$, $y=R\sin t$, $0\le t\le\pi$, gira alrededor del eje $x$:

$$
S=2\pi\int_0^\pi R\sin t\cdot R\,dt=2\pi R^2\left[-\cos t\right]_0^\pi=4\pi R^2 .
$$

> **Conexión con Cálculo Vectorial.** Todo lo de esta unidad se vuelve vectorial en la
> [U06 de Vectorial](../vectorial/u06-campos-integrales-linea.ipynb): la curva es
> $\mathbf r(t)=(x(t),y(t))$, la velocidad $\mathbf r'(t)$ es tangente a ella y la longitud es
> $\int|\mathbf r'(t)|\,dt$. Con eso se definen las integrales de línea, como el trabajo
> $\int\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt$. Y la regla del ejemplo 4
> ($\oint x\,dy=A$ en sentido antihorario) es un caso del teorema de Green de la
> [U07](../vectorial/u07-green.ipynb).

> **Conexión con Oscilaciones y Ondas.** Dos oscilaciones perpendiculares,
> $x=A\cos\omega_1t$ y $y=B\cos(\omega_2t+\delta)$, dibujan una curva paramétrica. Con
> $\omega_1=\omega_2$ es una elipse, y eso es exactamente la **polarización** de una onda
> electromagnética: la punta del campo eléctrico recorre esa elipse
> ([U10 de Oscilaciones](../oscilaciones/u10-ondas-em.ipynb)). Con frecuencias distintas salen
> las figuras de Lissajous de la gráfica de la sección 1.

## Ejercicios

**1 ★.** Elimina el parámetro y describe la curva con su sentido de recorrido:
(a) $x=3\cos t$, $y=3\sin t$, $0\le t\le\pi$; (b) $x=t+1$, $y=t^2$, $-1\le t\le2$.

<details>
<summary>Solución completa</summary>

(a) $x^2+y^2=9$ con $y=3\sin t\ge0$: la **mitad superior** del círculo de radio 3, de $(3,0)$ a
$(-3,0)$ (sentido antihorario).
(b) $t=x-1$, así que $y=(x-1)^2$: el pedazo de parábola entre $(0,1)$ y $(3,4)$, recorrido de
izquierda a derecha.

</details>

**2 ★ · opcional** *(salta si el 1 te salió sin dudar).* Elimina el parámetro de $x=\sec t$, $y=\tan t$,
$-\frac\pi2<t<\frac\pi2$. ¿Qué parte de la curva se dibuja?

<details>
<summary>Pista 1</summary>

¿Qué identidad relaciona $\sec^2t$ con $\tan^2t$?

</details>

<details>
<summary>Solución completa</summary>

$\sec^2t-\tan^2t=1$, así que $x^2-y^2=1$: una hipérbola. En ese intervalo $\sec t\ge1$, de modo
que solo aparece la **rama derecha** ($x\ge1$), recorrida de abajo hacia arriba.

</details>

**3 ★★.** Para $x=e^t$, $y=t\,e^{-t}$: (a) la recta tangente en $t=0$; (b) el punto con tangente
horizontal; (c) los valores de $t$ donde la curva es cóncava hacia arriba.

<details>
<summary>Pista 1</summary>

$\frac{dy}{dx}=\frac{(1-t)e^{-t}}{e^t}=(1-t)e^{-2t}$.

</details>

<details>
<summary>Pista 2</summary>

Para la concavidad deriva $(1-t)e^{-2t}$ respecto a $t$ y divide por $x'(t)=e^t$, que es positivo:
el signo lo decide la derivada.

</details>

<details>
<summary>Solución completa</summary>

(a) En $t=0$ el punto es $(1,0)$ y la pendiente $1$: $y=x-1$.
(b) $1-t=0$: $t=1$, en el punto $\left(e,\frac1e\right)$.
(c) $\frac{d}{dt}\left[(1-t)e^{-2t}\right]=(2t-3)e^{-2t}$, y al dividir por $e^t$:
$\frac{d^2y}{dx^2}=(2t-3)e^{-3t}$. Es positiva para $t>\frac32$.

</details>

**4 ★★.** *(Tipo parcial: halla el parámetro.)* ¿En qué puntos de la curva $x=t^2$, $y=t^3$ la
recta tangente pasa por el punto $(4,0)$?

<details>
<summary>Pista 1</summary>

La recta tangente en el parámetro $t$ es $y-t^3=\frac{3t}{2}\left(x-t^2\right)$. Exige que pase
por $(4,0)$ y resuelve para $t$.

</details>

<details>
<summary>Pista 2</summary>

Queda $-t^3=6t-\frac32t^3$, es decir, $t\left(t^2-12\right)=0$. Mira aparte qué pasa en $t=0$,
donde $x'=y'=0$.

</details>

<details>
<summary>Solución completa</summary>

$t=\pm2\sqrt3$, en los puntos $\left(12,\ \pm24\sqrt3\right)$. Además $t=0$: el origen es una punta,
la curva es $y=\pm x^{3/2}$ y llega tangente al eje $x$, que también pasa por $(4,0)$. Son tres
puntos.

</details>

**5 ★★.** La **astroide** $x=\cos^3t$, $y=\sin^3t$, $0\le t\le2\pi$, es la curva con cuatro
puntas de la figura de abajo. Calcula el área que encierra.

<details>
<summary>Pista 1</summary>

Por simetría, el área es 4 veces la del primer cuadrante. Ahí $t$ va de $\frac\pi2$ a $0$ si
quieres que $x$ vaya de izquierda a derecha.

</details>

<details>
<summary>Pista 2</summary>

$x'=-3\cos^2t\sin t$. Queda $12\int_0^{\pi/2}\sin^4t\cos^2t\,dt$; usa ángulo doble como en la
[U2B](u2b-trigonometricas.ipynb).

</details>

<details>
<summary>Solución completa</summary>

$$
A=4\int_{\pi/2}^{0}\sin^3t\left(-3\cos^2t\sin t\right)dt=12\int_0^{\pi/2}\sin^4t\cos^2t\,dt=12\cdot\frac{\pi}{32}=\frac{3\pi}{8}\approx1.178 .
$$

Para la integral: $\sin^4t\cos^2t=\frac18\left(1-\cos2t\right)\sin^22t$, y en $[0,\frac\pi2]$
$\int\sin^22t=\frac\pi4$ y $\int\cos2t\sin^22t=0$.

</details>

```{code-cell}
:tags: [hide-input]
t = np.linspace(0, 2 * np.pi, 800)
fig, eje = plt.subplots(figsize=(4.2, 4.2))
eje.plot(np.cos(t)**3, np.sin(t)**3, color="C0", lw=2)
eje.fill(np.cos(t)**3, np.sin(t)**3, color="C0", alpha=0.15)
eje.axhline(0, color="gray", lw=0.6); eje.axvline(0, color="gray", lw=0.6)
eje.set_aspect("equal"); eje.set_xlabel("x"); eje.set_ylabel("y")
eje.set_title("Astroide: (cos³t, sen³t)"); plt.show()
```

**6 ★★.** Perímetro de la astroide.

<details>
<summary>Pista 1</summary>

$x'^2+y'^2=9\cos^4t\sin^2t+9\sin^4t\cos^2t=9\sin^2t\cos^2t$. Cuidado con la raíz: es
$3\left|\sin t\cos t\right|$.

</details>

<details>
<summary>Solución completa</summary>

$L=4\int_0^{\pi/2}3\sin t\cos t\,dt=4\cdot\frac32=6$. Sin el valor absoluto, la integral en
$[0,2\pi]$ daría $0$.

</details>

**7 ★ · opcional** *(salta si hiciste el 6).* Longitud de $x=t^2$, $y=\frac23t^3$ entre $t=0$ y
$t=\sqrt3$.

<details>
<summary>Solución completa</summary>

$x'^2+y'^2=4t^2+4t^4=4t^2(1+t^2)$, rapidez $2t\sqrt{1+t^2}$. Con $u=1+t^2$:
$L=\left[\frac23(1+t^2)^{3/2}\right]_0^{\sqrt3}=\frac23(8-1)=\frac{14}{3}$.

</details>

**8 ★★.** *(Tipo parcial: halla el parámetro.)* La rueda de la cicloide tiene radio $k$. ¿Qué valor
de $k$ hace que el área bajo un arco sea $12\pi$? Con ese $k$, ¿cuánto mide el arco?

<details>
<summary>Solución completa</summary>

$3\pi k^2=12\pi$: $k=2$. El arco mide $8k=16$.

</details>

**9 ★★★.** Un reflector va en un rayo de una rueda de bicicleta de radio $a$, a distancia
$\frac a2$ del eje. (a) Escribe su trayectoria. (b) Plantea la distancia que recorre en una vuelta
de la rueda y calcúlala con la simulación (o con `scipy.integrate.quad`). (c) Ordena de menor a
mayor lo que recorren en una vuelta el eje, el reflector y un punto del borde.

<details>
<summary>Pista 1</summary>

Es la cicloide con $a\sin t$ y $a\cos t$ cambiados por $\frac a2\sin t$ y $\frac a2\cos t$
(la $d$ de la simulación con $d=\frac12$).

</details>

<details>
<summary>Solución completa</summary>

(a) $x=at-\frac a2\sin t$, $y=a-\frac a2\cos t$.
(b) $x'^2+y'^2=a^2\left[\left(1-\frac12\cos t\right)^2+\frac14\sin^2t\right]=a^2\left(\frac54-\cos t\right)$,
así que $L=a\int_0^{2\pi}\sqrt{\frac54-\cos t}\,dt\approx6.682\,a$. Esta integral no tiene primitiva
elemental (es una integral elíptica); por eso se calcula numéricamente.
(c) Eje: $2\pi a\approx6.283a$. Reflector: $6.682a$. Borde: $8a$. Cuanto más lejos del eje, más
"sube y baja" el punto y más camino hace.

</details>

**10 ★★ · para profundizar.** Gira la astroide alrededor del eje $x$. Calcula el área de la superficie.

<details>
<summary>Solución completa</summary>

Basta la mitad de arriba ($0\le t\le\pi$), y por simetría el doble de $[0,\frac\pi2]$:

$$
S=2\cdot2\pi\int_0^{\pi/2}\sin^3t\cdot3\sin t\cos t\,dt=12\pi\int_0^{\pi/2}\sin^4t\cos t\,dt=12\pi\cdot\frac15=\frac{12\pi}{5}\approx7.54 .
$$

</details>

**11 ★★.** *(Tipo parcial: verdadero o falso.)* Justifica o da un contraejemplo.
(a) Si $x'(t_0)=0$, la tangente en $t_0$ es vertical.
(b) $\int_0^{2\pi}\sqrt{x'^2+y'^2}\,dt$ con $x=\cos2t$, $y=\sin2t$ es la longitud del círculo
unitario.
(c) Si una curva cerrada se recorre una vez, $\int y\,x'\,dt$ sobre una vuelta es su área.

<details>
<summary>Solución completa</summary>

(a) **Falso.** Con $x=t^2$, $y=t^3$ en $t=0$ las dos derivadas son cero y la tangente es
**horizontal** (ejercicio 4). Solo es vertical si además $y'(t_0)\neq0$.
(b) **Falso.** La integral da $4\pi$: el punto da dos vueltas. La longitud es $2\pi$.
(c) **Falso.** Da el área con signo: con $x=\cos t$, $y=\sin t$ sale $-\pi$ (ejemplo 4). El área es
su valor absoluto.

</details>

## Errores comunes

- **Olvidar el rango del parámetro.** $x=e^t$, $y=e^{2t}$ no es toda la parábola, y $x=\cos2t$,
  $y=\sin2t$ en $[0,2\pi]$ son dos vueltas, no una.
- **Segunda derivada mal hecha.** $\frac{d^2y}{dx^2}$ no es $\frac{y''}{x''}$: es la derivada de
  $\frac{dy}{dx}$ respecto a $t$ dividida por $x'(t)$.
- **Signo del área.** $\int y\,x'\,dt$ cambia de signo si la curva va de derecha a izquierda.
  Revisa el sentido o toma el valor absoluto al final.
- **La raíz de un cuadrado.** $\sqrt{4a^2\sin^2\frac t2}=2a\left|\sin\frac t2\right|$ y
  $\sqrt{9\sin^2t\cos^2t}=3\left|\sin t\cos t\right|$. Sin el valor absoluto, las longitudes salen
  cero o negativas.

## Quiz

```{quiz} U4B · Curvas paramétricas
? La curva $x=2\cos t$, $y=2\sin t$, $0\le t\le\pi$, es:
- [x] la mitad superior del círculo de radio 2
- [ ] el círculo completo de radio 2 :: Con $t$ hasta $\pi$ solo se recorre media vuelta.
- [ ] la mitad derecha del círculo de radio 2 :: En $[0,\pi]$ el que no cambia de signo es $y=2\sin t\ge0$.
> $x^2+y^2=4$ y $y\ge0$.

? Para $x=t^2+1$, $y=t^3$, ¿cuánto vale $\frac{dy}{dx}$ en $t=2$?
= 3 ~ 1% | 3
> $\frac{dy}{dx}=\frac{3t^2}{2t}=\frac{3t}{2}$; en $t=2$ vale 3.

? Área bajo un arco de la cicloide con rueda de radio $a=1$:
= 3*pi ~ 1% | 3π ≈ 9.42
> $\int_0^{2\pi}(1-\cos t)^2\,dt=2\pi+\pi$.

? Longitud de un arco de la cicloide con rueda de radio $a=1$:
= 8 ~ 1% | 8
> La rapidez es $2\sin\frac t2$ y $\int_0^{2\pi}2\sin\frac t2\,dt=8$.

? La segunda derivada $\frac{d^2y}{dx^2}$ de una curva paramétrica es:
- [x] $\dfrac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{x'(t)}$
- [ ] $\dfrac{y''(t)}{x''(t)}$ :: Error típico: no se derivan arriba y abajo por separado.
- [ ] $\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)$ :: Falta dividir por $x'(t)$ para pasar de derivar en $t$ a derivar en $x$.
> Es la regla de la cadena aplicada a la función $\frac{dy}{dx}$.

? Con $x=\cos t$, $y=\sin t$, $0\le t\le2\pi$, la integral $\int y\,x'\,dt$ vale:
- [x] $-\pi$
- [ ] $\pi$ :: El sentido antihorario hace que la mitad de arriba se recorra de derecha a izquierda.
- [ ] $2\pi$ :: Ese es el perímetro, no el área.
> $\int_0^{2\pi}-\sin^2t\,dt=-\pi$; el área es el valor absoluto.
```

## Tarjetas de repaso

<details>
<summary>Eliminar el parámetro</summary>

Despeja $t$ o usa $\cos^2+\sin^2=1$ (o $\sec^2-\tan^2=1$). Después revisa qué parte de la curva
se dibuja de verdad y en qué sentido.

</details>

<details>
<summary>Pendiente y concavidad</summary>

$\frac{dy}{dx}=\frac{y'}{x'}$. Horizontal: $y'=0$; vertical: $x'=0$.
$\frac{d^2y}{dx^2}=\frac{\frac{d}{dt}(dy/dx)}{x'}$.

</details>

<details>
<summary>Área</summary>

$A=\int y\,x'\,dt$ con $x$ creciendo. Curva cerrada antihoraria: $\int x\,y'\,dt=A$ y
$\int y\,x'\,dt=-A$. Elipse: $\pi ab$.

</details>

<details>
<summary>Longitud y superficie</summary>

$L=\int\sqrt{x'^2+y'^2}\,dt$ (la integral de la rapidez). $S=2\pi\int y\sqrt{x'^2+y'^2}\,dt$
alrededor del eje $x$.

</details>

<details>
<summary>Cicloide</summary>

$x=a(t-\sin t)$, $y=a(1-\cos t)$. Un arco: área $3\pi a^2$, longitud $8a$, pendiente
$\cot\frac t2$, punta donde toca el piso.

</details>

## Para leer más

- **Stewart**: en el capítulo de **ecuaciones paramétricas y coordenadas polares**, las
  secciones **"Curvas definidas por ecuaciones paramétricas"** (con la cicloide) y **"Cálculo con
  curvas paramétricas"** (tangentes, áreas, longitud de arco y superficies).
- **Apostol**, vol. 1: en el capítulo de **funciones vectoriales**, las partes sobre **curvas en
  el plano**, el vector velocidad y la **longitud de arco**.
- **Kleppner-Kolenkow**: en el capítulo de **movimiento de cuerpos rígidos**, la rueda que rueda
  sin deslizar y la velocidad de un punto del borde como suma de traslación y rotación.
