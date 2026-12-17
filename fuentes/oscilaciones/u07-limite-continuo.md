# U07 · Límite continuo: la ecuación de onda

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U05](u05-n-osciladores.ipynb) (cadena y relación de dispersión), [U06](u06-redes-forzadas.ipynb) (rango reactivo),
derivadas parciales y regla de la cadena ([U01 de Vectorial](../vectorial/u01-derivadas-parciales.ipynb)) y la aproximación de Taylor de orden 2
([mini-repaso de aproximaciones](../modulo0/repasos/aproximaciones.ipynb)).
**Al terminar podrás:** deducir la ecuación de onda como límite de la cadena y directamente para una cuerda, resolverla con ondas viajeras (d'Alembert) y con
ondas estacionarias, hallar los modos de una cuerda con extremos fijos o libres, reconocer la ecuación de Klein-Gordon y sus ondas evanescentes, y
distinguir la velocidad de fase de la de grupo.

## La idea · 🟢 NÚCLEO

Una cuerda de guitarra es una cadena de átomos, pero con tantos y tan juntos que no tiene sentido seguirlos uno por uno. En la U05 vimos que los modos de
onda larga de la cadena no "ven" la separación entre masas: se comportan como una cuerda continua con velocidad $v=a\omega_0$. Aquí hacemos ese paso en serio.
Las $N$ ecuaciones de las masas se vuelven **una sola ecuación** para una función de dos variables, $y(x,t)$:

$$
\frac{\partial^2y}{\partial t^2}=v^2\frac{\partial^2y}{\partial x^2}.
$$

Es la **ecuación de onda**, la más importante del curso. La cumplen la cuerda, el sonido (U09), la luz (U10) y, con un término extra, los péndulos acoplados
y las ondas en un plasma (Klein-Gordon). Tiene dos familias de soluciones que son dos maneras de ver lo mismo: **ondas que viajan** sin deformarse y **ondas
estacionarias** (los modos).

## 1. De la cadena a la cuerda · 🟢 NÚCLEO

En la cuerda con cuentas de la U05, cada cuenta (masa $m$, separación $a$, tensión $T$) cumple

$$
\ddot y_j=\frac{T}{ma}\,(y_{j+1}-2y_j+y_{j-1}).
$$

Ahora pensamos que las cuentas están tan juntas que $y_j(t)$ es el valor de una función suave $y(x,t)$ en $x=ja$. Con Taylor alrededor de $x$:

$$
y(x\pm a)=y\pm a\,y_x+\tfrac{a^2}{2}y_{xx}\pm\tfrac{a^3}{6}y_{xxx}+\dots
\quad\Longrightarrow\quad
y_{j+1}-2y_j+y_{j-1}\approx a^2\,\frac{\partial^2y}{\partial x^2}.
$$

Los términos impares se cancelan y queda la **segunda derivada**: la combinación $y_{j+1}-2y_j+y_{j-1}$ mide cuánto se aparta $y_j$ del promedio de sus vecinas, que es
justo lo que mide la curvatura. Reemplazando, con $\mu=m/a$ la masa por unidad de longitud:

$$
\frac{\partial^2y}{\partial t^2}=\frac{T}{ma}\,a^2\frac{\partial^2y}{\partial x^2}=\frac{T}{\mu}\frac{\partial^2y}{\partial x^2},
\qquad\boxed{\ v=\sqrt{\frac{T}{\mu}}\ }
$$

La aproximación vale mientras la longitud de onda sea mucho mayor que $a$: es el límite de onda larga de la relación de dispersión.

> 🔗 **Conexión con Cálculo Integral (y el Módulo 0).** La deducción usa la serie de Taylor de orden 2 de la
> [U5B de Integral](../integral/u5b-potencias-taylor.ipynb). La misma combinación $\frac{f(x+h)-2f(x)+f(x-h)}{h^2}$ es la fórmula con la que un computador aproxima
> una segunda derivada (diferencias finitas): así resuelven los programas la ecuación de onda, volviendo a la cadena.

**Deducción directa.** Toma un pedacito de cuerda entre $x$ y $x+dx$, de masa $\mu\,dx$. La tensión tira de cada extremo a lo largo de la cuerda; para ángulos pequeños,
su componente vertical es $T$ por la pendiente. La fuerza vertical neta es

$$
T\,y_x(x+dx)-T\,y_x(x)\approx T\,y_{xx}\,dx ,
$$

y Newton da $\mu\,dx\,y_{tt}=T\,y_{xx}\,dx$: la misma ecuación. Una cuerda **recta** no siente fuerza neta aunque esté inclinada; lo que la acelera es que esté
**curvada**.

**Otras ondas, misma ecuación** (🔵 PROFUNDIZACIÓN). En una barra, las ondas longitudinales tienen $v=\sqrt{Y/\rho}$ ($Y$ el módulo de Young, $\rho$ la densidad); en un
gas, el sonido tiene $v=\sqrt{\gamma p/\rho}$ (U09). Siempre $v^2$ es "rigidez sobre inercia".

> 🔗 **Conexión con E&M.** En la [U12 de E&M](../em/u12-maxwell.ipynb) las ecuaciones de Maxwell en el vacío dan esta misma ecuación para cada componente de
> $\mathbf E$ y de $\mathbf B$, con $v=1/\sqrt{\mu_0\varepsilon_0}=c$. Todo lo de esta unidad (d'Alembert, modos, velocidad de grupo) vale para la luz; la
> [U10](u10-ondas-em.ipynb) lo aplica a las ondas electromagnéticas.

## 2. Ondas viajeras: la solución de d'Alembert · 🟢 NÚCLEO

**Cualquier** función de la forma $f(x-vt)$ cumple la ecuación de onda. Con la regla de la cadena, si $u=x-vt$: $y_t=-vf'(u)$, $y_{tt}=v^2f''(u)$, $y_x=f'(u)$, $y_{xx}=f''(u)$,
y $y_{tt}=v^2y_{xx}$ ✓. Es un pulso con la forma de $f$ que viaja hacia la derecha a velocidad $v$ **sin deformarse**: en el instante $t$ es la misma gráfica corrida
$vt$. Igual, $g(x+vt)$ viaja a la izquierda. Y como la ecuación es lineal, la solución general es

$$
y(x,t)=f(x-vt)+g(x+vt).
$$

Si la cuerda parte con forma $y_0(x)$ y **en reposo**, se puede ver que $f=g=\frac12y_0$:

$$
y(x,t)=\tfrac12\big[y_0(x-vt)+y_0(x+vt)\big].
$$

El pulso inicial **se parte en dos mitades** que viajan en sentidos opuestos: lo que vimos en la simulación de la cadena de la U05, ahora sin dispersión. (Si la
cuerda parte con velocidad $\dot y_0(x)$, se agrega $\frac1{2v}\int_{x-vt}^{x+vt}\dot y_0(s)\,ds$: es la **fórmula de d'Alembert**.)

**La onda armónica.** El caso más importante es $y=A\cos(kx-\omega t)$, con

$$
k=\frac{2\pi}{\lambda}\ \text{(número de onda)},\qquad\omega=\frac{2\pi}{T_{\text{per}}},\qquad v=\frac\omega k=\lambda f .
$$

Para la ecuación de onda, $\omega=vk$: la relación de dispersión es una recta, todas las longitudes de onda viajan igual de rápido y un pulso no se deforma.

**Reflexión en un extremo fijo.** Si la cuerda está amarrada en $x=0$, hay que cumplir $y(0,t)=0$ siempre. El truco es imaginar la cuerda prolongada hacia $x<0$
con un pulso "imagen" **invertido** que viene hacia la pared: los dos se cancelan justo en $x=0$. Cuando el pulso real llega a la pared, sale el imagen: el
pulso **se refleja invertido**. En un extremo libre, la imagen va derecha y el pulso vuelve sin invertirse (la U09 lo generaliza con la impedancia).

> 🔗 **Conexión con Cálculo Vectorial.** En la [U01 de Vectorial](../vectorial/u01-derivadas-parciales.ipynb) comprobaste que $\sin(x-vt)$ cumple $y_{tt}=v^2y_{xx}$. Aquí se
> usa para cualquier $f(x-vt)$: es solo la regla de la cadena de la [U02 de Vectorial](../vectorial/u02-gradiente-cadena.ipynb) con la variable $u=x-vt$. Toda la teoría de
> ondas de este curso se hace con esas dos herramientas.

## Simulación: d'Alembert en una cuerda con extremos fijos

Una cuerda de largo $L$ con los dos extremos fijos parte del reposo con una forma inicial. La solución es la suma de dos mitades que viajan; los extremos
fijos se cumplen prolongando la forma inicial de manera **impar y periódica** (las imágenes). **Izquierda:** la cuerda en el instante $t$ (línea negra) y las dos
mitades viajeras (punteadas). **Derecha:** la cuerda en varios instantes de un período completo $2L/v$, uno encima de otro.

```{code-cell}
:tags: [hide-input]
def forma_inicial(x, forma, L=1.0):
    if forma == "pulso gaussiano":
        return np.exp(-((x - 0.3 * L) / (0.06 * L))**2)
    # cuerda pulsada: triángulo con el pico en x = 0.25 L
    xp = 0.25 * L
    return np.where(x < xp, x / xp, (L - x) / (L - xp))

def extension_impar(x, forma, L=1.0):
    """Prolonga la forma inicial de [0, L] de manera impar y con período 2L."""
    u = np.mod(x, 2 * L)
    return np.where(u <= L, forma_inicial(u, forma, L), -forma_inicial(2 * L - u, forma, L))

def dibujar_dalembert(t=0.2, forma="pulso gaussiano"):
    L, v = 1.0, 1.0
    x = np.linspace(0, L, 600)
    der = 0.5 * extension_impar(x - v * t, forma); izq = 0.5 * extension_impar(x + v * t, forma)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.6))
    a1.plot(x, der + izq, "k", lw=4, alpha=0.3, label="y(x, t) = suma")
    a1.plot(x, der, "C0--", lw=1.6, label="½ y₀(x − vt): viaja →")
    a1.plot(x, izq, "C3--", lw=1.6, label="½ y₀(x + vt): viaja ←")
    a1.plot([0, L], [0, 0], "s", color="0.4", ms=9)
    a1.set_ylim(-1.15, 1.15); a1.set_xlabel("x / L"); a1.set_ylabel("desplazamiento y")
    a1.set_title(f"{forma}, t = {t:.2f} L/v", fontsize=10); a1.legend(fontsize=8, loc="lower right")
    ts = np.linspace(0, 2, 9)
    for i, ti in enumerate(ts):
        yi = 0.5 * (extension_impar(x - v * ti, forma) + extension_impar(x + v * ti, forma))
        a2.plot(x, yi - 1.3 * i, color="C0" if abs(ti - t) > 0.13 else "C3", lw=1.4)
        a2.text(1.02, -1.3 * i, f"t = {ti:.2f}", fontsize=8, va="center")
    a2.set_yticks([]); a2.set_xlabel("x / L"); a2.set_xlim(0, 1.18)
    a2.set_title("un período completo, 2L/v (de arriba a abajo)", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_dalembert()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_dalembert, t=FloatSlider(min=0, max=2, step=0.01, value=0.2, description="t (L/v)"),
         forma=Dropdown(options=["pulso gaussiano", "cuerda pulsada"], value="pulso gaussiano", description="forma"));
```

**Para explorar:**

1. Con el pulso gaussiano, mueve $t$ de $0$ a $0.3$: el pulso se parte en dos. En $t\approx0.3$ la mitad izquierda llega a la pared, y en $t=0.5$ ya volvió **invertida**.
2. En $t=1$ la cuerda tiene la forma inicial invertida y en $t=2$ vuelve a la original: el período de cualquier movimiento de la cuerda es $2L/v$, el tiempo que
   tarda una perturbación en ir y volver. Por eso la frecuencia fundamental es $f_1=v/2L$ (sección 3).
3. Con la cuerda pulsada (la guitarra), la forma no es un triángulo que sube y baja: son dos "quiebres" que corren por la cuerda y la vuelven un trapecio.
   Así se mueve de verdad una cuerda pulsada, y se ve en cámara lenta.

## 3. Ondas estacionarias y modos de la cuerda · 🟢 NÚCLEO

Ahora buscamos movimientos en los que **toda la cuerda oscila en fase**, como en un modo normal: $y(x,t)=X(x)\cos\omega t$. Reemplazando en la ecuación de onda,

$$
X''(x)=-k^2X(x),\qquad k=\frac\omega v,
$$

que es la ecuación del MAS pero en el espacio: $X=C_1\sin kx+C_2\cos kx$. Las **condiciones de frontera** escogen cuáles $k$ sirven.

**Extremos fijos** ($y(0)=y(L)=0$). $C_2=0$ y $\sin kL=0$:

$$
k_n=\frac{n\pi}{L},\qquad\lambda_n=\frac{2L}{n},\qquad\boxed{\ f_n=\frac{n\,v}{2L}=\frac{n}{2L}\sqrt{\frac T\mu},\quad n=1,2,3,\dots\ }
$$

Todas las frecuencias son múltiplos de la **fundamental** $f_1$: son los **armónicos**, y por eso la cuerda suena "afinada". El modo $n$ tiene $n-1$ **nodos** (puntos
quietos) y $n$ **antinodos**. Es el límite de la U05: $2\omega_0\sin\frac{n\pi}{2(N+1)}\approx\omega_0\frac{n\pi}{N+1}=\frac{n\pi v}{L}$ cuando $n\ll N$. La diferencia es que la cuerda continua tiene
**infinitos** modos, y ninguna frecuencia de corte.

**Estacionaria = dos viajeras.** Con la identidad de producto a suma,

$$
2A\sin kx\cos\omega t=A\sin(kx-\omega t)+A\sin(kx+\omega t):
$$

una onda estacionaria es la superposición de dos ondas iguales que viajan en sentidos opuestos. Es la onda que va y la que vuelve reflejada en las paredes.

**Otras fronteras.** Un extremo **libre** (la cuerda amarrada a un anillo sin masa que desliza sin fricción por una varilla vertical) no puede ejercer fuerza
vertical, así que ahí la pendiente es cero: $y_x=0$, un antinodo.

| Extremos | Forma $X_n(x)$ | $k_n$ | Frecuencias | Qué suena |
|---|---|---|---|---|
| fijo-fijo | $\sin\frac{n\pi x}{L}$ | $\frac{n\pi}{L}$ | $\frac{nv}{2L}$, $n=1,2,\dots$ | todos los armónicos |
| fijo-libre | $\sin\frac{(2n-1)\pi x}{2L}$ | $\frac{(2n-1)\pi}{2L}$ | $\frac{(2n-1)v}{4L}$ | solo los impares, una octava más grave |
| libre-libre | $\cos\frac{n\pi x}{L}$ | $\frac{n\pi}{L}$ | $\frac{nv}{2L}$, $n=0,1,\dots$ | todos ($n=0$: la cuerda se traslada) |

Las mismas tres situaciones reaparecen en los **tubos** de la U09: un tubo cerrado en un extremo y abierto en el otro es "fijo-libre" y solo da armónicos impares.

### Ejemplo (afinar una guitarra)

La cuerda más grave de una guitarra (mi, $82.4$ Hz) tiene una longitud vibrante de $0.65$ m y, en un juego típico, $\mu\approx6.0$ g/m. ¿Qué tensión necesita?
De $f_1=\frac1{2L}\sqrt{T/\mu}$: $T=\mu(2Lf_1)^2=0.006\times(2\cdot0.65\cdot82.4)^2=0.006\times(107.1)^2\approx69$ N, el peso de unos $7$ kg. La onda viaja a $v=2Lf_1=107$ m/s. Para
subir la nota una octava (el doble de frecuencia) con la misma cuerda habría que cuadruplicar la tensión; por eso las cuerdas agudas son **más delgadas**, no
más tensas (ejercicio 3).

## Simulación: los modos de una cuerda según sus extremos

Escoge los extremos y el número del modo. **Izquierda:** la forma del modo en varios instantes de un período (los extremos fijos son cuadros grises; los
libres, círculos abiertos). **Derecha:** las primeras frecuencias permitidas en unidades de $v/2L$; la barra roja es el modo escogido.

```{code-cell}
:tags: [hide-input]
def dibujar_modos_cuerda(n=2, extremos="fijo-fijo"):
    x = np.linspace(0, 1, 500)
    if extremos == "fijo-fijo":
        k = lambda m: m * np.pi; X = lambda m: np.sin(k(m) * x); ms = np.arange(1, 9)
    elif extremos == "fijo-libre":
        k = lambda m: (2 * m - 1) * np.pi / 2; X = lambda m: np.sin(k(m) * x); ms = np.arange(1, 9)
    else:
        k = lambda m: m * np.pi; X = lambda m: np.cos(k(m) * x); ms = np.arange(0, 8)
    n = int(np.clip(n, ms[0], ms[-1]))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.4), gridspec_kw={"width_ratios": [1.6, 1]})
    for fase, alfa in zip(np.linspace(0, np.pi, 7), [1, .6, .35, .2, .35, .6, 1]):
        a1.plot(x, np.cos(fase) * X(n), color="C0", lw=1.5, alpha=alfa)
    izq, der = extremos.split("-")
    for xe, tipo in [(0, izq), (1, der)]:
        if tipo == "fijo":
            a1.plot([xe], [0], "s", color="0.4", ms=10)
        else:
            a1.plot([xe], [0], "o", mfc="w", mec="0.3", ms=10)
    a1.axhline(0, color="0.8", lw=0.8)
    a1.set_ylim(-1.3, 1.3); a1.set_xlabel("x / L"); a1.set_ylabel("forma del modo")
    f_n = k(n) / np.pi                                         # f_n en unidades de v/2L
    a1.set_title(f"{extremos}, modo n = {n}:  λ = {2 / f_n:.2f} L,  f = {f_n:.2f} (v/2L)" if f_n > 0 else
                 f"{extremos}, modo n = 0: traslación (f = 0)", fontsize=10)
    fs = np.array([k(m) / np.pi for m in ms])
    a2.bar(ms, fs, color=["C3" if m == n else "C0" for m in ms])
    a2.set_xlabel("número de modo n"); a2.set_ylabel("f_n en unidades de v/2L")
    a2.set_xticks(ms); a2.set_title("frecuencias permitidas", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_modos_cuerda()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_modos_cuerda, n=IntSlider(min=0, max=8, value=2, description="modo n"),
         extremos=Dropdown(options=["fijo-fijo", "fijo-libre", "libre-libre"], value="fijo-fijo", description="extremos"));
```

**Para explorar:**

1. Con fijo-fijo, cuenta los nodos interiores de cada modo: siempre $n-1$. Las barras forman una escalera de pasos iguales (armónicos).
2. Cambia a fijo-libre: la fundamental baja a $0.5$ (la mitad de la de fijo-fijo) y las barras saltan de $2$ en $2$ ($0.5$, $1.5$, $2.5$…): solo armónicos impares.
3. En libre-libre con $n=0$ la cuerda entera sube y baja sin deformarse. No es una vibración, pero cuenta como solución.

## 4. Klein-Gordon y ondas evanescentes · 🟢 NÚCLEO

Hagamos el límite continuo de los **péndulos acoplados** de la U06. Al término de la cadena se le suma la restitución de cada péndulo, $-\omega_p^2y$:

$$
\frac{\partial^2y}{\partial t^2}=v^2\frac{\partial^2y}{\partial x^2}-\omega_p^2\,y .
$$

Es la **ecuación de Klein-Gordon**. Con $y=A\cos(kx-\omega t)$, su relación de dispersión es

$$
\omega^2=\omega_p^2+v^2k^2 ,
$$

el límite de onda larga de la U06. Ya no es una recta: hay **dispersión** y una frecuencia mínima $\omega_p$.

**Por debajo de $\omega_p$.** Si se fuerza un extremo con $\omega<\omega_p$, la ecuación $k^2=\frac{\omega^2-\omega_p^2}{v^2}<0$ no tiene $k$ real. Con $y=X(x)\cos\omega t$ queda $X''=\kappa^2X$, con

$$
\kappa=\frac{\sqrt{\omega_p^2-\omega^2}}{v},\qquad y(x,t)=A\,e^{-\kappa x}\cos\omega t .
$$

Es una **onda evanescente**: toda la cuerda oscila en fase, con una amplitud que muere en una distancia $\sim1/\kappa$. No viaja y, como en la U06, no se lleva
energía. Es el rango reactivo, ahora en el continuo. (Es el segundo de los "dos casos que vas a ver mucho" de la [P2](p2-edo-segundo-orden.ipynb), con $x$ en
lugar de $t$.)

**Dónde aparece.** Las ondas de radio en la ionosfera ($\omega_p$ la frecuencia de plasma, U06), la luz en un metal por debajo de su frecuencia de plasma (por eso
los metales brillan: reflejan), la **reflexión total interna** en óptica (del otro lado del vidrio hay una onda evanescente) y, en mecánica cuántica, la
ecuación de Schrödinger dentro de una barrera de energía: el **efecto túnel** es una onda evanescente que alcanza a salir por el otro lado si la barrera es
delgada (ejercicio 10).

## 5. Velocidad de fase y velocidad de grupo · 🔵 PROFUNDIZACIÓN

Con dispersión hay **dos** velocidades. La de **fase**, $v_f=\omega/k$, es la de las crestas de una onda armónica infinita. La de **grupo**, $v_g=d\omega/dk$, es la de la
envolvente de un paquete: la de la energía y la información. Para verlo, suma dos ondas de frecuencias cercanas:

$$
\cos(k_1x-\omega_1t)+\cos(k_2x-\omega_2t)=2\cos\Big(\tfrac{\Delta k}2x-\tfrac{\Delta\omega}2t\Big)\cos(\bar kx-\bar\omega t).
$$

Las crestas (el factor rápido) viajan a $\bar\omega/\bar k=v_f$, y la envolvente (las pulsaciones de la U03, ahora en el espacio) viaja a $\Delta\omega/\Delta k\to d\omega/dk=v_g$.

Para Klein-Gordon: $v_f=\frac{\sqrt{\omega_p^2+v^2k^2}}{k}>v$ y $v_g=\frac{v^2k}{\omega}<v$, con $v_fv_g=v^2$. En la ionosfera, $v_f>c$: las crestas van más rápido que la luz, pero no llevan
información. La señal viaja a $v_g<c$, como debe ser. Sin dispersión ($\omega_p=0$), las dos son iguales a $v$.

```{code-cell}
:tags: [hide-input]
def dibujar_grupo(wp=1.5, T=12.0):
    v, k0, dk = 1.0, 3.0, 0.4
    ks = np.linspace(k0 - 4 * dk, k0 + 4 * dk, 300)
    peso = np.exp(-((ks - k0) / dk)**2 / 2)
    w = np.sqrt(wp**2 + v**2 * ks**2)
    x = np.linspace(-5, 30, 2000)
    def paquete(t):
        return (peso[:, None] * np.cos(ks[:, None] * x - w[:, None] * t)).sum(0) / peso.sum()
    w0 = np.sqrt(wp**2 + v**2 * k0**2); vf = w0 / k0; vg = v**2 * k0 / w0
    fig, ax = plt.subplots(figsize=(11, 4.6))
    for i, (t, c) in enumerate([(0, "0.45"), (T, "C0")]):
        ax.plot(x, paquete(t) - 2.4 * i, color=c, lw=1, label=f"t = {t:.0f}")
    ax.axvline(vg * T, color="C3", ls="--", lw=1.3, label=f"x = v_g t  (v_g = {vg:.2f} v)")
    ax.axvline(vf * T, color="C2", ls=":", lw=1.6, label=f"x = v_f t  (v_f = {vf:.2f} v)")
    ax.axvline(v * T, color="0.5", ls="-.", lw=1, label="x = v t")
    ax.set_xlim(-5, 30); ax.set_ylim(-3.8, 1.4)
    ax.set_xlabel("posición x (unidades arbitrarias, con v = 1)"); ax.set_ylabel("paquete (el de abajo, desplazado)")
    ax.set_title(f"paquete de Klein-Gordon con ω_p = {wp:.2f}: la envolvente llega a v_g t", fontsize=10)
    ax.legend(fontsize=8, loc="upper right", ncol=2); plt.tight_layout(); plt.show()

dibujar_grupo()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_grupo, wp=FloatSlider(min=0, max=4, step=0.1, value=1.5, description="ω_p"),
         T=FloatSlider(min=0, max=20, step=0.5, value=12, description="t final"));
```

**Para explorar:**

1. Con $\omega_p=0$ las tres líneas coinciden: sin dispersión, el paquete viaja a $v$ sin deformarse.
2. Con $\omega_p=1.5$ la envolvente queda en la línea roja ($v_g$), detrás de $vt$. Las crestas de adentro se adelantan respecto a la envolvente: nacen por atrás,
   la recorren y se apagan por delante.
3. Sube $\omega_p$ a $4$: $v_g$ baja mucho y el paquete se ensancha (cada componente viaja a su propia velocidad). Es la dispersión de la U05, ahora en el continuo.

## Ejercicios

**1 ★.** Una cuerda de $0.5$ m con $\mu=10$ g/m y tensión $100$ N está fija en los dos extremos. Halla la velocidad de las ondas y las tres primeras frecuencias.

<details>
<summary>Pista 1</summary>

La velocidad es $v=\sqrt{T/\mu}$, con $\mu$ en kg/m. Con los dos extremos fijos caben medias longitudes de onda enteras: $L=n\frac{\lambda}2$.

</details>

<details>
<summary>Solución completa</summary>

$v=\sqrt{100/0.01}=100$ m/s; $f_n=\frac{n\cdot100}{2\cdot0.5}=100\,n$ Hz: $100$, $200$, $300$ Hz.

</details>

**2 ★.** Comprueba que $y=A\sin kx\cos\omega t$ cumple la ecuación de onda solo si $\omega=vk$.

<details>
<summary>Pista 1</summary>

Deriva dos veces respecto a $t$ y dos veces respecto a $x$. Las dos segundas derivadas son múltiplos de la misma $y$.

</details>

<details>
<summary>Solución completa</summary>

$y_{tt}=-\omega^2y$ y $y_{xx}=-k^2y$, así que $y_{tt}=v^2y_{xx}$ pide $\omega^2=v^2k^2$.

</details>

**3 ★★ (tipo tarea: la guitarra).** Las seis cuerdas de una guitarra (largo vibrante $0.65$ m) se afinan en mi ($82.4$ Hz), la ($110.0$), re ($146.8$), sol ($196.0$), si
($246.9$) y mi ($329.6$). (a) Si todas tuvieran la misma tensión, $70$ N, ¿qué $\mu$ debería tener cada una? (b) La cuerda aguda tiene una frecuencia $4$ veces mayor que
la grave: ¿cuántas veces más delgada es (en diámetro), si las dos fueran del mismo material?

<details>
<summary>Pista 1</summary>

$\mu=\frac{T}{(2Lf)^2}$. Para el diámetro: $\mu=\rho\,\pi d^2/4$, así que $\mu\propto d^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\mu=\frac{70}{(1.3f)^2}$: $6.1$, $3.4$, $1.9$, $1.08$, $0.68$ y $0.38$ g/m. (b) $\mu\propto1/f^2$ da un factor $16$ en $\mu$ y $4$ en el diámetro. En la práctica las cuerdas graves
se **entorchan** (un alambre enrollado encima) para ganar masa sin perder flexibilidad.

</details>

**4 ★★.** La cuerda del ejercicio 1 parte del reposo con un pulso estrecho en $x=0.1$ m. (a) ¿Dónde están las dos mitades en $t=2$ ms? (b) ¿Cuándo vuelve la cuerda por
primera vez a su forma inicial? (c) ¿Cuándo tiene la forma inicial pero invertida y reflejada respecto al centro?

<details>
<summary>Pista 1</summary>

La solución de d'Alembert parte el pulso en dos mitades que viajan a $\pm v$. En un extremo fijo, cada mitad rebota invertida.

</details>

<details>
<summary>Pista 2</summary>

Una mitad que va hacia la izquierda recorre $0.1$ m hasta la pared y vuelve. Para (b) y (c), piensa cuánto tarda una mitad en ir a una pared y volver a donde empezó.

</details>

<details>
<summary>Solución completa</summary>

(a) Cada mitad avanzó $vt=0.2$ m: la de la derecha está en $0.3$ m; la de la izquierda llegó a la pared en $1$ ms y volvió invertida, y está en $0.1$ m (abajo).
(b) Después de un período, $2L/v=10$ ms. (c) En $L/v=5$ ms la cuerda es $-y_0(L-x)$: las dos mitades se reflejaron una vez cada una y la forma aparece invertida
y como en un espejo.

</details>

**5 ★★ ⏭️** *(repite la tabla de la sección 3).* Una cuerda de $1$ m con $v=200$ m/s, fija en un extremo y libre en el otro. ¿Cuáles son sus tres primeras frecuencias?

<details>
<summary>Pista 1</summary>

Usa la fila fijo-libre de la tabla: en el extremo libre hay un vientre, así que caben cuartos de longitud de onda impares, $L=(2n-1)\frac\lambda4$.

</details>

<details>
<summary>Solución completa</summary>

$f=\frac{(2n-1)v}{4L}=50(2n-1)$: $50$, $150$, $250$ Hz.

</details>

**6 ★★ (cuánto falla el continuo).** (a) Escribe la serie de Taylor hasta orden 4 y muestra que $y(x+a)-2y(x)+y(x-a)=a^2y''+\frac{a^4}{12}y''''+\dots$ (b) Para $y=\sin kx$, compara con el valor
exacto, $-4\sin^2\frac{ka}2\sin kx$, y deduce que el continuo subestima la frecuencia de la cadena en una fracción $\approx\frac{(ka)^2}{24}$… o la sobreestima. ¿Cuál de las dos?

<details>
<summary>Pista 1</summary>

$\sin^2u\approx u^2-\frac{u^4}{3}$. Compara $\omega_{\text{cadena}}=2\omega_0\sin\frac{ka}2$ con $\omega_{\text{continuo}}=a\omega_0k$.

</details>

<details>
<summary>Solución completa</summary>

(a) Los términos impares se cancelan y los pares se duplican: $2\left(\frac{a^2}2y''+\frac{a^4}{24}y''''\right)$. (b) Para $\sin kx$, la serie da $\left(-k^2a^2+\frac{k^4a^4}{12}\right)\sin kx$, y el exacto,
$-4\left(\frac{k^2a^2}4-\frac{k^4a^4}{48}\right)=-k^2a^2+\frac{k^4a^4}{12}$ ✓. En frecuencias, $\omega_{\text{cadena}}=a\omega_0k\left(1-\frac{(ka)^2}{24}+\dots\right)$: el continuo **sobreestima** la frecuencia de la cadena, como en
el ejercicio 3 de la U05.

</details>

**7 ★★ (evanescente: continuo contra cadena).** Los péndulos del ejercicio 6 de la U06 ($\omega_p=4.43$ rad/s, $\omega_0=3$ rad/s) están separados $a=0.5$ m, así que $v=a\omega_0=1.5$ m/s. Se
fuerza el primero a $2$ rad/s. (a) Con Klein-Gordon, halla $\kappa$ y la longitud de penetración. (b) En la U06 salió $\kappa=1.24$ por masa: ¿cuánto es por metro? ¿Por qué
no coinciden exactamente?

<details>
<summary>Pista 1</summary>

Klein-Gordon con $\omega<\omega_p$ da $k$ imaginario: $\kappa=\frac{\sqrt{\omega_p^2-\omega^2}}v$. La longitud de penetración es $1/\kappa$.

</details>

<details>
<summary>Pista 2</summary>

Un $\kappa$ por masa se pasa a por metro dividiendo entre la separación $a$. El continuo supone que la amplitud cambia poco de una masa a la siguiente: compara $\kappa a$ con $1$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\kappa=\frac{\sqrt{19.6-4}}{1.5}=2.63$ m⁻¹, penetración $0.38$ m. (b) $1.24/0.5=2.47$ m⁻¹. Difieren un $6\,\%$ porque $\kappa a\approx1.3$ no es pequeño: la amplitud cambia mucho de una masa a
la siguiente y el continuo ya no es una buena aproximación.

</details>

**8 ★★★ (la ionosfera otra vez).** Con $f_p=9$ MHz, una señal de $20$ MHz atraviesa la ionosfera. Para el plasma, $\omega^2=\omega_p^2+c^2k^2$. Calcula $v_f/c$ y $v_g/c$ y comprueba
que $v_fv_g=c^2$. ¿Contradice la relatividad que $v_f>c$?

<details>
<summary>Pista 1</summary>

Despeja $k$ de la relación de dispersión. Luego $v_f=\omega/k$ y $v_g=d\omega/dk$; deriva $\omega^2=\omega_p^2+c^2k^2$ implícitamente: $2\omega\,d\omega=2c^2k\,dk$.

</details>

<details>
<summary>Pista 2</summary>

De la derivada implícita sale $v_g=\frac{c^2k}{\omega}=\frac{c^2}{v_f}$. Para la pregunta de relatividad, piensa qué parte de la onda lleva un mensaje.

</details>

<details>
<summary>Solución completa</summary>

$ck=\sqrt{\omega^2-\omega_p^2}$, así que $v_g/c=\sqrt{1-(f_p/f)^2}=\sqrt{1-0.2025}=0.893$ y $v_f/c=1/0.893=1.12$. El producto es $c^2$ ✓. No contradice nada: las crestas de una onda
infinita no llevan información; un mensaje es un cambio de la envolvente y viaja a $v_g<c$.

</details>

**9 ★★★.** Deduce la fórmula de la suma de dos ondas de la sección 5 con la identidad $\cos A+\cos B=2\cos\frac{A-B}2\cos\frac{A+B}2$. Luego, para la cadena de la U05
($\omega=2\omega_0\sin\frac{ka}2$), calcula $v_g$ y explica por qué un pulso hecho de ondas cortas se queda atrás.

<details>
<summary>Pista 1</summary>

Escribe $A$ y $B$ con las dos ondas y calcula $\frac{A-B}2$ y $\frac{A+B}2$. Para la cadena, $v_g=\frac{d\omega}{dk}$.

</details>

<details>
<summary>Pista 2</summary>

$\frac{d}{dk}\Big(2\omega_0\sin\frac{ka}2\Big)=a\omega_0\cos\frac{ka}2$. Mira cómo cambia con $k$ y qué vale en el borde de la zona, $ka=\pi$.

</details>

<details>
<summary>Solución completa</summary>

Con $A=k_1x-\omega_1t$ y $B=k_2x-\omega_2t$: $\frac{A-B}2=\frac{\Delta k}2x-\frac{\Delta\omega}2t$ y $\frac{A+B}2=\bar kx-\bar\omega t$. Para la cadena, $v_g=a\omega_0\cos\frac{ka}2$, que disminuye con $k$ y vale $0$ en el corte.
Las componentes de onda corta avanzan más despacio que las largas, y la cola del pulso se va quedando.

</details>

**10 ★★★ (🔵, túnel).** Una cuerda con Klein-Gordon solo en un tramo de largo $d$ (péndulos solo ahí) y cuerda normal a los dos lados. Se manda una onda de frecuencia
$\omega<\omega_p$. Estima qué fracción de la amplitud alcanza a pasar si $\kappa d=3$, y cuánto si se duplica $d$. ¿Qué se parece a esto en mecánica cuántica?

<details>
<summary>Pista 1</summary>

Dentro del tramo la frecuencia está por debajo de $\omega_p$, así que la onda no oscila en $x$: decae como $e^{-\kappa x}$.

</details>

<details>
<summary>Pista 2</summary>

La amplitud que llega al otro borde es, en orden de magnitud, $e^{-\kappa d}$. Compara $e^{-3}$ con $e^{-6}$. Para la cuántica, piensa en una partícula frente a una barrera de energía mayor que la suya.

</details>

<details>
<summary>Solución completa</summary>

Dentro del tramo la onda es evanescente y la amplitud cae como $e^{-\kappa x}$: pasa del orden de $e^{-3}\approx5\,\%$. Con el doble de largo, $e^{-6}\approx0.25\,\%$: el paso depende
**exponencialmente** del grosor. (El cálculo exacto agrega un factor que depende de las impedancias de los dos lados, pero la dependencia exponencial
domina.) Es el efecto túnel: una partícula cuántica con energía menor que la de una barrera tiene una función de onda evanescente dentro de ella, y una
probabilidad $\propto e^{-2\kappa d}$ de aparecer del otro lado. Así funcionan el decaimiento alfa y el microscopio de efecto túnel.

</details>

## Errores comunes

- **Confundir la velocidad de la onda con la de la cuerda.** $v=\sqrt{T/\mu}$ es la rapidez con que viaja la **forma**; cada punto de la cuerda se mueve hacia arriba y
  hacia abajo con $\partial y/\partial t$, que no tiene nada que ver con $v$.
- **Pensar que la frecuencia depende de la amplitud.** En la cuerda (pequeñas oscilaciones), $f_n$ depende solo de $L$, $T$ y $\mu$.
- **Olvidar que con extremos fijos $\lambda_n=2L/n$**, no $L/n$: la fundamental es media longitud de onda.
- **Aplicar $\omega=vk$ con dispersión.** En Klein-Gordon o en la cadena, $\omega/k$ depende de $k$ y hay que distinguir $v_f$ de $v_g$.
- **Creer que una onda evanescente viaja.** Toda la región oscila en fase; solo cambia la amplitud con la posición.

## Quiz

```{quiz} U07 · Límite continuo
? Una cuerda tiene tensión $T$ y densidad $\mu$. Si se cuadruplica la tensión, la velocidad de las ondas:
- [x] se duplica
- [ ] se cuadruplica :: $v=\sqrt{T/\mu}$.
- [ ] no cambia :: Depende de la tensión.
> $v\propto\sqrt T$.

? Una cuerda de $0.8$ m fija en los extremos tiene $v=240$ m/s. ¿Cuál es su frecuencia fundamental en Hz?
= 150 ~ 1%
> $f_1=v/2L=240/1.6=150$ Hz.

? ¿Cuál de estas funciones **no** es solución de $y_{tt}=v^2y_{xx}$?
- [x] $e^{-(x^2+v^2t^2)}$
- [ ] $(x-vt)^3$ :: Es de la forma $f(x-vt)$.
- [ ] $\sin(x+vt)$ :: Es de la forma $g(x+vt)$.
> No se puede escribir como $f(x-vt)+g(x+vt)$.

? En una cuerda fija en un extremo y libre en el otro, el cociente $f_2/f_1$ entre las dos primeras frecuencias es:
= 3 ~ 1%
> Solo armónicos impares: $f_1=\frac v{4L}$, $f_2=\frac{3v}{4L}$.

? Para Klein-Gordon con $\omega<\omega_p$, la solución estacionaria forzada es:
- [x] una oscilación en fase cuya amplitud decae como $e^{-\kappa x}$
- [ ] una onda que viaja más rápido que $v$ :: Eso pasa con $v_f$ cuando $\omega>\omega_p$.
- [ ] una onda estacionaria con nodos :: No hay $k$ real; no hay nodos.
> Onda evanescente, el rango reactivo del continuo.

? En un medio con $\omega^2=\omega_p^2+v^2k^2$, si $v_f=2v$, ¿cuánto vale $v_g$ en unidades de $v$?
= 0.5 ~ 1%
> $v_fv_g=v^2$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Ecuación de onda</summary>

$y_{tt}=v^2y_{xx}$, con $v=\sqrt{T/\mu}$ en la cuerda. Sale de la cadena con $y_{j+1}-2y_j+y_{j-1}\approx a^2y_{xx}$, o de Newton en un pedacito curvado.

</details>

<details>
<summary>🃏 d'Alembert</summary>

$y=f(x-vt)+g(x+vt)$. Desde el reposo: $y=\frac12[y_0(x-vt)+y_0(x+vt)]$, el pulso se parte en dos. Extremo fijo: se refleja invertido.

</details>

<details>
<summary>🃏 Modos de la cuerda</summary>

Fijo-fijo: $\sin\frac{n\pi x}L$, $f_n=\frac{nv}{2L}$ (todos los armónicos). Fijo-libre: $f=\frac{(2n-1)v}{4L}$ (impares). Estacionaria = dos viajeras opuestas.

</details>

<details>
<summary>🃏 Klein-Gordon</summary>

$y_{tt}=v^2y_{xx}-\omega_p^2y$, $\omega^2=\omega_p^2+v^2k^2$. Si $\omega<\omega_p$: evanescente, $Ae^{-\kappa x}\cos\omega t$ con $\kappa=\sqrt{\omega_p^2-\omega^2}/v$.

</details>

<details>
<summary>🃏 Fase y grupo</summary>

$v_f=\omega/k$ (crestas), $v_g=d\omega/dk$ (envolvente, energía, información). Klein-Gordon: $v_fv_g=v^2$, $v_f>v>v_g$.

</details>

## Para leer más

- **Alonso-Finn**, vol. 2: el capítulo de **movimiento ondulatorio** (ecuación de onda, ondas en una cuerda, ondas estacionarias, velocidad de grupo).
- **Apostol**, vol. 2, y **Marsden-Tromba**: las derivadas parciales y la regla de la cadena que usa la solución de d'Alembert.
- **Stewart**: las series de Taylor de la deducción, en el capítulo de series de potencias.
- Lecturas estándar que no tienes: Crawford, *Ondas* (Berkeley vol. 3), los capítulos de sistemas continuos, ondas viajeras y dispersión (de ahí vienen la
  cuerda como límite de la cadena y las ondas evanescentes); French, *Vibraciones y ondas*, los capítulos de la cuerda continua y de ondas progresivas.
