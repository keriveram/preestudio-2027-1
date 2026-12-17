# U09 · Ondas sonoras: impedancia, tubos y membranas

**Tiempo estimado:** 3.5 h · **Prerrequisitos:** [U07](u07-limite-continuo.ipynb) (ecuación de onda y modos de la cuerda), [U08A](u08a-series-fourier.ipynb) (armónicos y
espectro), la impedancia de la [U06](u06-redes-forzadas.ipynb) (sección 4) y las coordenadas polares ([U4 de Integral](../integral/u4-polares.ipynb)).
**Al terminar podrás:** calcular cuánto de una onda se refleja y cuánto se transmite en la unión de dos medios usando sus impedancias, deducir la velocidad del
sonido en un fluido, pasar de intensidad a decibeles, hallar las frecuencias de tubos abiertos y cerrados, describir los modos de una membrana rectangular y
de una circular (con funciones de Bessel) y explicar por qué un violín, un clarinete y un tambor suenan distinto aunque toquen la misma nota.

## La idea · 🟢 NÚCLEO

El sonido es la ecuación de onda de la U07 en el aire: en vez de una cuerda que sube y baja, son capas de aire que se empujan unas a otras. Casi todo lo de la
cuerda se traslada con un diccionario. Los extremos fijos y libres se vuelven extremos cerrados y abiertos de un tubo, la tensión y la densidad se vuelven la
rigidez y la densidad del aire, y aparece un número que manda sobre lo que pasa en cada frontera: la **impedancia**, el "qué tan difícil es mover" el medio.

Cuando una onda pasa de un medio a otro con distinta impedancia, parte se refleja. Por eso se oye un eco, por eso no oyes a nadie desde debajo del agua y por eso
los ecógrafos usan gel. Y cuando la onda queda atrapada entre fronteras (una cuerda, un tubo, la piel de un tambor) solo sobreviven ciertas frecuencias, los
modos. En la cuerda y en el tubo los modos son múltiplos enteros de la fundamental (armónicos) y el sonido tiene una nota clara. En una membrana no, y por eso
un tambor suena distinto.

## 1. Reflexión y transmisión en una cuerda: la impedancia · 🟢 NÚCLEO

Dos cuerdas con la misma tensión $T$ y densidades $\mu_1$ y $\mu_2$ se unen en $x=0$. Una onda llega desde la izquierda. En la unión pasan dos cosas: la cuerda no se
rompe (el desplazamiento es continuo) y el nudo, sin masa, no puede sentir fuerza neta (la pendiente también es continua). Con una onda incidente
$A\,e^{i(\omega t-k_1x)}$, una reflejada $rA\,e^{i(\omega t+k_1x)}$ y una transmitida $tA\,e^{i(\omega t-k_2x)}$, las dos condiciones en $x=0$ dan

$$
1+r=t,\qquad k_1(1-r)=k_2\,t .
$$

Como $k=\omega/v$ y $v=\sqrt{T/\mu}$, el cociente $k_2/k_1$ es el de las **impedancias** de la U06, $Z=\sqrt{T\mu}=\mu v$:

$$
\boxed{\ r=\frac{Z_1-Z_2}{Z_1+Z_2},\qquad t=\frac{2Z_1}{Z_1+Z_2}\ }
$$

**Cómo leerlas.**

- **De liviano a pesado** ($Z_2>Z_1$): $r<0$, la reflejada sale **invertida**. En el límite $Z_2\to\infty$ es un extremo fijo: $r=-1$, $t=0$, como el reflejo invertido de la U07.
- **De pesado a liviano** ($Z_2<Z_1$): $r>0$, la reflejada sale derecha y la transmitida es **más grande** que la incidente ($t>1$). En el límite $Z_2\to0$ es un extremo libre: $r=+1$.
- **Impedancias iguales**: $r=0$. La onda pasa entera aunque las cuerdas sean distintas en otra cosa. Esto se llama **acople de impedancias**, y es lo que hace un
  filtro LC terminado en $\sqrt{L/C}$ (U06) o un cable de antena bien terminado.

**La energía se reparte, no se pierde.** La potencia que lleva una onda es $\frac12Z\omega^2A^2$, así que las fracciones reflejada y transmitida son

$$
R=r^2,\qquad \mathcal T=\frac{Z_2}{Z_1}\,t^2,\qquad R+\mathcal T=1 .
$$

Que $t$ sea mayor que $1$ no viola nada: la segunda cuerda es más liviana y necesita más amplitud para llevar la misma potencia.

### Ejemplo (una cuerda cuatro veces más pesada)

Si $\mu_2=4\mu_1$, entonces $v_2=v_1/2$ y $Z_2=2Z_1$: $r=-\frac13$, $t=\frac23$. Se refleja $R=\frac19\approx11\,\%$ de la energía y pasa el $89\,\%$. La transmitida va a la mitad de la
velocidad, así que un pulso se **comprime** a la mitad de su ancho al cruzar.

## Simulación: un pulso que llega a la unión de dos cuerdas

Un pulso viaja por la cuerda 1 (izquierda) hacia la unión en $x=0$. Escoge el cociente $\mu_2/\mu_1$ y el instante. El título da $r$, $t$ y cómo se reparte la energía.

```{code-cell}
:tags: [hide-input]
def dibujar_union(t=4.5, mu_ratio=4.0):
    v1, v2 = 1.0, 1 / np.sqrt(mu_ratio)
    Z = np.sqrt(mu_ratio)                                   # Z2 / Z1
    r, tt = (1 - Z) / (1 + Z), 2 / (1 + Z)
    f = lambda s: np.exp(-(s + 3)**2 / (2 * 0.35**2))       # pulso que en t = 0 está en x = -3
    x1 = np.linspace(-6, 0, 1200); x2 = np.linspace(0, 6, 1200)
    y1 = f(x1 - v1 * t) + r * f(-x1 - v1 * t)
    y2 = tt * f(x2 / v2 - v1 * t)
    fig, ax = plt.subplots(figsize=(11.5, 4.2))
    ax.axvspan(-6, 0, color="C0", alpha=0.05); ax.axvspan(0, 6, color="C1", alpha=0.08)
    ax.plot(x1, y1, color="C0", lw=2); ax.plot(x2, y2, color="C1", lw=2 + min(mu_ratio, 9) / 3)
    ax.axvline(0, color="0.4", lw=1, ls=":")
    ax.text(-5.8, 1.55, "cuerda 1", fontsize=9); ax.text(4.6, 1.55, "cuerda 2", fontsize=9)
    ax.set_xlim(-6, 6); ax.set_ylim(-1.1, 1.8)
    ax.set_xlabel("posición x (unidades arbitrarias, v₁ = 1)"); ax.set_ylabel("y")
    ax.set_title(f"μ₂/μ₁ = {mu_ratio:.2f}:  r = {r:+.2f},  t = {tt:.2f},  "
                 f"energía reflejada {100 * r**2:.0f} %, transmitida {100 * (1 - r**2):.0f} %", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_union()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_union, t=FloatSlider(min=0, max=8, step=0.05, value=4.5, description="t"),
         mu_ratio=FloatSlider(min=0.05, max=20, step=0.05, value=4, description="μ₂/μ₁"));
```

**Para explorar:**

1. Con $\mu_2/\mu_1=4$, mueve $t$ de $0$ a $6$: el pulso llega, se parte, vuelve uno invertido y pequeño, y sigue uno derecho, más angosto y más lento.
2. Pon $\mu_2/\mu_1=0.25$ (de pesado a liviano): la reflejada sale derecha y la transmitida es más alta que la incidente, más ancha y más rápida.
3. Pon $\mu_2/\mu_1=1$: no hay reflexión. Ahora lleva el deslizador al máximo ($20$): la segunda cuerda casi no se mueve y la unión se porta como un extremo fijo.

## 2. Ondas sonoras en un fluido · 🟢 NÚCLEO

En un tubo de sección $A$ lleno de aire, sea $s(x,t)$ cuánto se corre la capa de aire que en reposo estaba en $x$. Si las capas vecinas se corren distinto, el aire se
comprime o se expande, y la presión cambia en

$$
p=-B\,\frac{\partial s}{\partial x},
$$

donde $B$ es el **módulo de compresibilidad** (cuánta presión hace falta para cambiar el volumen en una fracción). El signo dice que si $s$ crece hacia la derecha
el aire se estira y la presión baja. Una capa de grosor $dx$ tiene masa $\rho A\,dx$ y la empuja la diferencia de presión entre sus caras:

$$
\rho A\,dx\,\frac{\partial^2s}{\partial t^2}=-A\,\frac{\partial p}{\partial x}dx=AB\,\frac{\partial^2s}{\partial x^2}dx
\quad\Longrightarrow\quad
\frac{\partial^2s}{\partial t^2}=\frac{B}{\rho}\frac{\partial^2s}{\partial x^2},\qquad\boxed{\ v=\sqrt{\frac B\rho}\ }
$$

Es la misma ecuación de onda, otra vez con "rigidez sobre inercia". El sonido es una onda **longitudinal**: el aire se mueve en la misma dirección en que viaja la
onda.

**En un gas**, las compresiones son tan rápidas que no hay tiempo de intercambiar calor (proceso adiabático), y $B=\gamma P$, con $\gamma=1.4$ para el aire. Con el gas
ideal, $P/\rho=RT/M$:

$$
v=\sqrt{\frac{\gamma P}{\rho}}=\sqrt{\frac{\gamma RT}{M}}\approx343\ \text{m/s a }20\ °\text{C}.
$$

La velocidad depende de la **temperatura**, no de la presión: en Bogotá, con la presión del aire un $25\,\%$ más baja que al nivel del mar, el sonido va igual de rápido a
la misma temperatura. A $14\ °$C, una temperatura típica de Bogotá, va a unos $339$ m/s. En el agua, con $B\approx2.2\times10^9$ Pa, va a unos $1480$ m/s, y en el acero (barra,
$v=\sqrt{Y/\rho}$) a unos $5000$ m/s.

**Presión y desplazamiento están desfasados.** Si $s=s_0\cos(kx-\omega t)$, la presión es $p=Bks_0\sin(kx-\omega t)$, con amplitud $p_0=Bks_0=\rho v\omega s_0$. Donde el aire está
más corrido ($s$ máximo) la presión no cambia, y donde no se corre ($s=0$) la presión cambia más.

**Impedancia acústica.** El papel de $Z=\mu v$ lo toma $Z=\rho v$ (presión sobre velocidad del aire). Para el aire, $Z\approx413$ Pa·s/m; para el agua, $Z\approx1.48\times10^6$ Pa·s/m,
unas $3600$ veces más. Con las fórmulas de la sección 1, una onda que pasa del aire al agua transmite apenas $\mathcal T=\frac{4Z_1Z_2}{(Z_1+Z_2)^2}\approx\frac{4Z_1}{Z_2}\approx0.1\,\%$ de su
energía (ejercicio 6). El resto rebota. Por eso, bajo el agua, las voces de afuera casi no se oyen, y por eso un ecógrafo pone gel entre la sonda y la piel: sin
gel queda una capa de aire y casi todo el ultrasonido se refleja antes de entrar.

## 3. Intensidad y decibeles · 🟢 NÚCLEO

La **intensidad** es la potencia por unidad de área que lleva la onda:

$$
I=\frac{p_0^2}{2\rho v}=\frac12\rho v\,\omega^2s_0^2\qquad(\text{W/m}^2).
$$

El oído responde a intensidades desde $10^{-12}$ W/m² (lo más débil que se oye a $1$ kHz) hasta cerca de $1$ W/m² (donde empieza a doler): doce órdenes de magnitud. Por
eso se usa una escala logarítmica, el **nivel de intensidad** en decibeles:

$$
\beta=10\log_{10}\frac{I}{I_0}\ \text{dB},\qquad I_0=10^{-12}\ \text{W/m}^2 .
$$

Cada $10$ dB es multiplicar la intensidad por $10$; cada $3$ dB, casi por $2$. Una conversación tiene unos $60$ dB; un concierto, unos $110$ dB.

De una fuente pequeña que emite una potencia $P$ en todas direcciones, la intensidad a una distancia $r$ es $I=\frac{P}{4\pi r^2}$: al **doblar la distancia**, la intensidad cae a
la cuarta parte, unos **6 dB menos**.

### Ejemplo (qué tan poco se mueve el aire)

A $60$ dB, $I=10^{-6}$ W/m². La amplitud de presión es $p_0=\sqrt{2\rho vI}=\sqrt{2\cdot413\cdot10^{-6}}\approx0.03$ Pa, unas tres millonésimas de la presión atmosférica. A $1$ kHz, el
aire se corre $s_0=\frac{p_0}{\rho v\omega}\approx\frac{0.03}{413\cdot6283}\approx10^{-8}$ m: unos $10$ nanómetros. El oído detecta movimientos mucho más pequeños que una longitud de onda de la luz.

## 4. Tubos abiertos y cerrados · 🟢 NÚCLEO

Un tubo atrapa el sonido entre sus extremos, igual que la cuerda entre sus soportes. Lo que cambia es la condición en cada extremo:

- **Extremo cerrado:** el aire no puede atravesar la pared, así que $s=0$. Es un **nodo de desplazamiento** (y un máximo de presión), como un extremo fijo de cuerda.
- **Extremo abierto:** el aire se conecta con la atmósfera y la presión no puede cambiar: $p=0$, es decir $\partial s/\partial x=0$. Es un **nodo de presión** (y un máximo de
  desplazamiento), como un extremo libre.

Con la tabla de la U07:

| Tubo | Como la cuerda | Frecuencias | Armónicos |
|---|---|---|---|
| abierto-abierto (flauta, tubo de órgano abierto) | libre-libre | $f_n=\dfrac{nv}{2L}$ | todos |
| cerrado-abierto (clarinete, tubo de órgano tapado) | fijo-libre | $f_n=\dfrac{(2n-1)v}{4L}$ | solo impares |
| cerrado-cerrado | fijo-fijo | $f_n=\dfrac{nv}{2L}$ | todos |

Dos consecuencias que se oyen. Un tubo **tapado** suena una **octava más grave** que uno abierto del mismo largo (su fundamental es $\frac v{4L}$ y no $\frac v{2L}$). Y como solo
tiene armónicos impares, su timbre es distinto: el clarinete, que se porta como un tubo cerrado-abierto, tiene un sonido "hueco" que se reconoce por la falta de
pares.

**Corrección de extremo** (🔵 PROFUNDIZACIÓN). En un extremo abierto, el nodo de presión queda un poco **afuera** del tubo, a unos $0.6\,r$ ($r$ el radio). El tubo "suena" como si
fuera un poco más largo, y las frecuencias reales quedan algo por debajo de las de la tabla.

> 🔗 **Conexión con la U07.** Son exactamente los modos de la cuerda con distintas fronteras: el tubo abierto-abierto tiene la forma $\cos\frac{n\pi x}L$ en el desplazamiento,
> como la cuerda libre-libre, y su modo $n=0$ (todo el aire corriéndose junto) no suena. Lo que en la cuerda era "fijo" y "libre" aquí es "cerrado" y "abierto".

## Simulación: los modos de un tubo

Escoge el tipo de tubo, el modo y el largo. **Arriba:** el desplazamiento del aire en el modo (azul) y la presión (rojo); el extremo cerrado es la pared gris.
**Abajo:** las frecuencias permitidas en Hz con $v=343$ m/s.

```{code-cell}
:tags: [hide-input]
def dibujar_tubo(tubo="abierto-abierto", n=1, L=0.65):
    v = 343.0
    x = np.linspace(0, L, 500)
    if tubo == "abierto-abierto":
        k = n * np.pi / L; s = np.cos(k * x); p = np.sin(k * x); fs = [m * v / (2 * L) for m in range(1, 9)]
    else:
        k = (2 * n - 1) * np.pi / (2 * L); s = np.sin(k * x); p = np.cos(k * x); fs = [(2 * m - 1) * v / (4 * L) for m in range(1, 9)]
    f = fs[n - 1]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6), gridspec_kw={"height_ratios": [1.4, 1]})
    a1.fill_between([0, L], -1.25, 1.25, color="0.93")
    if tubo == "cerrado-abierto":
        a1.axvline(0, color="0.35", lw=6)
    a1.plot(x, s, color="C0", lw=2, label="desplazamiento del aire s")
    a1.plot(x, p, color="C3", lw=2, ls="--", label="presión p")
    a1.axhline(0, color="0.7", lw=0.8)
    a1.set_xlim(-0.03 * L, 1.03 * L); a1.set_ylim(-1.3, 1.3)
    a1.set_xlabel("posición en el tubo (m)"); a1.set_ylabel("amplitud relativa")
    a1.set_title(f"tubo {tubo} de {L:.2f} m, modo {n}: f = {f:.0f} Hz,  λ = {v / f:.2f} m", fontsize=10)
    a1.legend(fontsize=8, loc="lower left", ncol=2)
    a2.bar(range(1, 9), fs, color=["C3" if m == n else "C0" for m in range(1, 9)])
    a2.set_xticks(range(1, 9)); a2.set_xlabel("número de modo"); a2.set_ylabel("frecuencia (Hz)")
    plt.tight_layout(); plt.show()

dibujar_tubo()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_tubo, tubo=Dropdown(options=["abierto-abierto", "cerrado-abierto"], value="abierto-abierto", description="tubo"),
         n=IntSlider(min=1, max=8, value=1, description="modo"),
         L=FloatSlider(min=0.1, max=3.0, step=0.01, value=0.65, description="L (m)"));
```

**Para explorar:**

1. En el tubo abierto, la presión (roja) es cero en los dos extremos y el desplazamiento (azul) es máximo ahí. En el modo $1$ hay un nodo de desplazamiento en el
   centro: el aire de las dos mitades entra y sale a la vez.
2. Cambia a cerrado-abierto con el mismo largo: la fundamental baja a la mitad y las barras saltan de impar en impar.
3. Busca el largo de un tubo abierto que dé $262$ Hz (un do): sale cerca de $0.65$ m, más o menos el largo de una flauta traversa.

## 5. Membranas: modos en dos dimensiones · 🟢 NÚCLEO

Una membrana tensa (la piel de un tambor) con tensión $\sigma$ por unidad de longitud y masa $\rho_s$ por unidad de área cumple la ecuación de onda en dos dimensiones:

$$
\frac{\partial^2u}{\partial t^2}=v^2\Big(\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}\Big)=v^2\nabla^2u,\qquad v=\sqrt{\frac{\sigma}{\rho_s}} .
$$

**Membrana rectangular** de lados $a$ y $b$, fija en el borde. Los modos son productos de los de dos cuerdas:

$$
u_{mn}=\sin\frac{m\pi x}a\,\sin\frac{n\pi y}b\,\cos\omega_{mn}t,\qquad\omega_{mn}=v\pi\sqrt{\frac{m^2}{a^2}+\frac{n^2}{b^2}} .
$$

Las líneas donde la membrana no se mueve (líneas nodales) son rectas paralelas a los bordes. En una membrana **cuadrada**, $\omega_{12}=\omega_{21}$: dos modos distintos con la
misma frecuencia (se dice que son **degenerados**). Y las frecuencias ya no son múltiplos de la fundamental: $\frac{\omega_{12}}{\omega_{11}}=\sqrt{\frac52}\approx1.58$.

**Membrana circular** de radio $a$. En coordenadas polares $(r,\theta)$, se buscan modos de la forma $u=R(r)\cos(m\theta)\cos\omega t$. La parte angular repite $m$ veces la
vuelta; la radial cumple la **ecuación de Bessel**

$$
r^2R''+rR'+(k^2r^2-m^2)R=0,\qquad k=\frac\omega v ,
$$

cuya solución finita en el centro es la **función de Bessel** $J_m(kr)$. No es una función elemental, pero se porta como un coseno amortiguado: oscila con ceros cada vez más
espaciados de manera regular y una amplitud que decae como $1/\sqrt r$. La condición de borde fijo, $J_m(ka)=0$, dice que $ka$ tiene que ser un **cero** de $J_m$. Si $j_{mn}$ es el
$n$-ésimo cero:

$$
f_{mn}=\frac{j_{mn}\,v}{2\pi a}.
$$

| modo $(m,n)$ | $(0,1)$ | $(1,1)$ | $(2,1)$ | $(0,2)$ | $(3,1)$ | $(1,2)$ |
|---|---|---|---|---|---|---|
| cero $j_{mn}$ | $2.405$ | $3.832$ | $5.136$ | $5.520$ | $6.380$ | $7.016$ |
| $f_{mn}/f_{01}$ | $1$ | $1.59$ | $2.14$ | $2.30$ | $2.65$ | $2.92$ |

El modo $(m,n)$ tiene $m$ **diámetros** nodales y $n-1$ **círculos** nodales (además del borde). En Python, `scipy.special.jv(m, x)` evalúa $J_m$ y
`scipy.special.jn_zeros(m, n)` da sus primeros $n$ ceros.

> 🔗 **Conexión con Cálculo Vectorial.** El operador $\nabla^2=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}$ es el **laplaciano**, la divergencia del gradiente de la
> [U08 de Vectorial](../vectorial/u08-divergencia-rotacional.ipynb). Escrito en polares es $\frac{\partial^2}{\partial r^2}+\frac1r\frac{\partial}{\partial r}+\frac1{r^2}\frac{\partial^2}{\partial\theta^2}$, y de ahí sale la ecuación de
> Bessel. El mismo laplaciano está en la ecuación de Laplace del potencial eléctrico de E&M.

## Simulación: los modos de un tambor

Escoge $m$ (diámetros nodales) y $n$ (círculos nodales, contando el borde). **Izquierda:** la membrana en un instante; rojo hacia arriba, azul hacia abajo y blanco
quieto. **Derecha:** las primeras frecuencias de la membrana en unidades de $f_{01}$, con líneas punteadas en los armónicos $2$ y $3$ que tendría una cuerda.

```{code-cell}
:tags: [hide-input]
from scipy.special import jv, jn_zeros

def dibujar_membrana(m=1, n=1):
    j = jn_zeros(m, n)[-1]
    r = np.linspace(0, 1, 160); th = np.linspace(0, 2 * np.pi, 240)
    R, TH = np.meshgrid(r, th)
    U = jv(m, j * R) * np.cos(m * TH)
    U /= np.abs(U).max()
    modos = sorted((jn_zeros(mm, nn)[-1], mm, nn) for mm in range(6) for nn in range(1, 4))[:10]
    j01 = jn_zeros(0, 1)[0]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1, 1.2]})
    a1.pcolormesh(R * np.cos(TH), R * np.sin(TH), U, cmap="RdBu_r", vmin=-1, vmax=1, shading="gouraud")
    a1.plot(np.cos(th), np.sin(th), color="k", lw=1.5)
    a1.set_aspect("equal"); a1.set_xlabel("x / a"); a1.set_ylabel("y / a")
    a1.set_title(f"modo (m, n) = ({m}, {n}):  f / f₀₁ = {j / j01:.3f}", fontsize=10)
    xs = [z / j01 for z, _, _ in modos]
    a2.bar(range(len(modos)), xs, color=["C3" if (mm, nn) == (m, n) else "C0" for _, mm, nn in modos])
    for h in (2, 3):
        a2.axhline(h, color="0.5", ls=":", lw=1)
    a2.set_xticks(range(len(modos))); a2.set_xticklabels([f"({mm},{nn})" for _, mm, nn in modos], fontsize=8)
    a2.set_xlabel("modo (m, n)"); a2.set_ylabel("f / f₀₁")
    a2.set_title("frecuencias de la membrana: no son múltiplos enteros", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_membrana()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_membrana, m=IntSlider(min=0, max=5, value=1, description="m"),
         n=IntSlider(min=1, max=3, value=1, description="n"));
```

**Para explorar:**

1. El modo $(0,1)$ es el más sencillo: toda la membrana sube y baja junta. El $(0,2)$ agrega un círculo nodal; el centro se mueve contra el anillo exterior.
2. Los modos con $m\ge1$ tienen diámetros nodales: con $m=1$ una mitad sube mientras la otra baja. Por eso al tocar un tambor en el centro casi no se excitan
   (el centro es nodo de todos ellos).
3. Mira las barras: $1.59$, $2.14$, $2.30$… ninguna cae en $2$ ni en $3$. Esa falta de armónicos es lo que hace que un tambor no tenga una nota tan definida.

## 6. Sonido musical: armónicos y timbre · 🟢 NÚCLEO

Tres cualidades describen un sonido:

- **Altura** (grave o agudo): la da la frecuencia fundamental. El la de afinación tiene $440$ Hz; una **octava** es multiplicar por $2$, y en la escala de los pianos cada
  semitono es multiplicar por $2^{1/12}\approx1.059$.
- **Volumen:** lo da la intensidad (sección 3).
- **Timbre** (por qué un violín y una flauta se distinguen tocando la misma nota): lo da el **espectro**, cuánto hay de cada armónico (U08A) y cómo cambia al empezar y
  terminar la nota (U08B).

Los instrumentos de cuerda y de viento tienen modos **armónicos** (múltiplos enteros), y su sonido es una nota clara. Las membranas, las barras y las campanas tienen
modos **inarmónicos**, y su sonido tiene una altura menos definida o "metálica". Abajo, los primeros modos de tres instrumentos idealizados.

```{code-cell}
:tags: [hide-input]
from scipy.special import jn_zeros
j01 = jn_zeros(0, 1)[0]
memb = sorted(jn_zeros(m, n)[-1] / j01 for m in range(6) for n in range(1, 4))[:8]
casos = [("cuerda pulsada en L/5 (guitarra)", np.arange(1, 9), np.abs(np.sin(np.arange(1, 9) * np.pi / 5)) / np.arange(1, 9)**2),
         ("tubo cerrado-abierto (clarinete)", np.arange(1, 16, 2), 1 / np.arange(1, 16, 2)),
         ("membrana circular (tambor)", np.array(memb), np.ones(8) * 0.5)]
fig, axs = plt.subplots(3, 1, figsize=(10, 6.2), sharex=True)
for ax, (nombre, fr, amp) in zip(axs, casos):
    ax.vlines(fr, 0, amp / amp.max(), color="C0", lw=3)
    for h in range(1, 16):
        ax.axvline(h, color="0.85", lw=0.8, zorder=0)
    ax.set_ylim(0, 1.15); ax.set_ylabel("amplitud"); ax.set_title(nombre, fontsize=10, loc="left")
axs[-1].set_xlim(0, 15.5); axs[-1].set_xticks(range(0, 16))
axs[-1].set_xlabel("frecuencia en unidades de la fundamental (las líneas grises son los armónicos enteros)")
axs[2].text(9, 0.75, "en el tambor las amplitudes dependen de dónde se golpee;\naquí solo importa dónde caen las frecuencias", fontsize=8)
plt.tight_layout(); plt.show()
```

## 7. La barra en voladizo y el diapasón · 🔵 PROFUNDIZACIÓN

Una barra delgada que se dobla (no que se estira) no cumple la ecuación de onda. La rigidez a la flexión da una ecuación con **cuarta** derivada:

$$
\frac{\partial^2y}{\partial t^2}=-\frac{YI}{\rho A}\frac{\partial^4y}{\partial x^4},
$$

con $Y$ el módulo de Young, $I$ el momento de área de la sección, $\rho$ la densidad y $A$ el área. Con $y=X(x)\cos\omega t$ sale $X''''=\beta^4X$, con $\beta^4=\frac{\rho A\omega^2}{YI}$.
Sus soluciones son $\cos\beta x$, $\sin\beta x$, $\cosh\beta x$ y $\sinh\beta x$: las funciones hiperbólicas de la [P2](p2-edo-segundo-orden.ipynb). Para una barra empotrada en un extremo y
libre en el otro (un voladizo, como cada brazo de un diapasón), las cuatro condiciones de borde dejan

$$
\cos\beta L\,\cosh\beta L=-1\quad\Longrightarrow\quad\beta L=1.875,\ 4.694,\ 7.855,\ \dots
$$

y como $\omega\propto\beta^2$, las frecuencias van en la proporción $1:6.27:17.5$. La relación entre $\omega$ y $\beta$ es **dispersiva** ($\omega\propto\beta^2$, no $\propto\beta$), y los sobretonos
están muy lejos de ser armónicos.

Por eso un **diapasón** de $500$ Hz da un tono casi puro: su primer sobretono está cerca de $3.1$ kHz, se excita poco y se apaga en una fracción de segundo, y lo que
queda es la fundamental. Es el instrumento de afinar por excelencia.

## Ejercicios

**1 ★.** (a) Calcula la velocidad del sonido en aire a $14\ °$C y a $30\ °$C. (b) En helio ($\gamma=\frac53$, $M=4$ g/mol) a $20\ °$C, ¿qué velocidad tiene? (c) ¿Por qué la voz suena
más aguda después de respirar helio?

<details>
<summary>Pista 1</summary>

$v=\sqrt{\gamma RT/M}$ con $T$ en kelvin, o $v\propto\sqrt T$ desde los $343$ m/s a $293$ K.

</details>

<details>
<summary>Solución completa</summary>

(a) $343\sqrt{287/293}\approx339$ m/s y $343\sqrt{303/293}\approx349$ m/s. (b) $\sqrt{\frac53\cdot8.314\cdot293/0.004}\approx1010$ m/s, casi tres veces más. (c) Las frecuencias de
resonancia del tracto vocal (un tubo) suben con $v$: cambia el timbre, que se oye como una voz de pato. Las cuerdas vocales vibran casi igual.

</details>

**2 ★.** (a) Un parlante da $70$ dB a $2$ m. ¿Cuánto da a $8$ m? (b) Dos parlantes iguales sonando juntos, ¿cuántos dB suman? ¿Y diez?

<details>
<summary>Solución completa</summary>

(a) Cuatro veces más lejos: intensidad $16$ veces menor, $10\log_{10}16\approx12$ dB menos, $58$ dB. (b) Intensidad doble: $+3$ dB, $73$ dB. Diez: $+10$ dB, $80$ dB. Los decibeles no se suman.

</details>

**3 ★ ⏭️** *(repite la sección 1).* Una onda pasa de una cuerda a otra cuatro veces **más liviana**, con la misma tensión. Halla $r$, $t$, $R$ y $\mathcal T$.

<details>
<summary>Solución completa</summary>

$Z_2=Z_1/2$: $r=\frac{1-1/2}{1+1/2}=\frac13$, $t=\frac43$, $R=\frac19$ y $\mathcal T=\frac12\cdot\frac{16}9=\frac89$. Mismo reparto de energía que en el ejemplo, pero ahora la reflejada no se
invierte y la transmitida es más alta.

</details>

**4 ★★ (tipo tarea: el tubo de órgano).** (a) ¿Qué largo tiene un tubo de órgano abierto cuya fundamental es el do grave de $65.4$ Hz, a $20\ °$C? (b) ¿Y uno tapado con la
misma nota? (c) Si la iglesia se enfría a $10\ °$C, ¿cuánto baja la nota en porcentaje? ¿Por qué los organistas afinan con la calefacción prendida?

<details>
<summary>Pista 1</summary>

Abierto: $L=\frac v{2f}$. Tapado: $L=\frac v{4f}$. La frecuencia es proporcional a $v\propto\sqrt T$.

</details>

<details>
<summary>Solución completa</summary>

(a) $L=\frac{343}{130.8}\approx2.62$ m. (b) $1.31$ m: por eso los órganos usan tubos tapados para las notas graves. (c) $\sqrt{283/293}\approx0.983$: baja un $1.7\,\%$, casi un tercio de semitono
($1.059$ es un semitono). Los tubos se afinan a la temperatura en que se van a tocar.

</details>

**5 ★★ (tipo tarea: el diapasón y el tubo de resonancia).** Un diapasón de $500$ Hz vibra sobre un tubo con agua en el fondo; el nivel del agua se baja poco a poco.
(a) ¿A qué profundidades de aire (desde la boca del tubo) suena fuerte? (b) Si las dos primeras resonancias se oyen con $16.4$ y $50.8$ cm, ¿qué velocidad del sonido sale?
¿Por qué conviene usar la diferencia y no la primera medida sola?

<details>
<summary>Pista 1</summary>

El agua cierra el tubo: es un tubo cerrado-abierto con $L=\frac{(2n-1)\lambda}4$. Dos resonancias seguidas están separadas $\frac\lambda2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\lambda=\frac{343}{500}=0.686$ m: $L=\frac\lambda4=17.2$ cm, $\frac{3\lambda}4=51.5$ cm, $\frac{5\lambda}4=85.8$ cm… (b) $\frac\lambda2=50.8-16.4=34.4$ cm, $\lambda=0.688$ m y $v=344$ m/s. La primera medida
sola incluye la corrección de extremo ($L+0.6r=\lambda/4$), que se cancela en la diferencia: con ella, $0.6r=17.2-16.4\approx0.8$ cm.

</details>

**6 ★★.** Con $Z_{\text{aire}}=413$ Pa·s/m y $Z_{\text{agua}}=1.48\times10^6$ Pa·s/m: (a) ¿qué fracción de la energía pasa del aire al agua? (b) ¿Cuántos dB se pierden?
(c) ¿Y del agua al aire?

<details>
<summary>Pista 1</summary>

$\mathcal T=1-R=\frac{4Z_1Z_2}{(Z_1+Z_2)^2}$, simétrica en $Z_1$ y $Z_2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\mathcal T\approx\frac{4\cdot413}{1.48\times10^6}\approx1.1\times10^{-3}$, un $0.11\,\%$. (b) $10\log_{10}(1.1\times10^{-3})\approx-30$ dB. (c) La misma fracción: la fórmula no cambia al
intercambiar los medios.

</details>

**7 ★★.** En el umbral de audición ($0$ dB a $1$ kHz), halla la amplitud de presión y la de desplazamiento del aire. Compárala con el tamaño de un átomo ($\sim10^{-10}$ m).

<details>
<summary>Solución completa</summary>

$p_0=\sqrt{2\cdot413\cdot10^{-12}}\approx2.9\times10^{-5}$ Pa y $s_0=\frac{p_0}{413\cdot2\pi\cdot1000}\approx1.1\times10^{-11}$ m: una décima del tamaño de un átomo. El oído es un detector
extraordinario.

</details>

**8 ★★.** Un tambor tiene una piel de $35$ cm de diámetro con $\sigma=3000$ N/m y $\rho_s=0.2$ kg/m². (a) Halla $v$ y la frecuencia del modo $(0,1)$. (b) ¿Qué frecuencias tienen los
modos $(1,1)$ y $(0,2)$? (c) Si la piel fuera cuadrada de $31$ cm de lado (casi la misma área), ¿cuál sería su fundamental?

<details>
<summary>Pista 1</summary>

$v=\sqrt{\sigma/\rho_s}$ y $f_{mn}=\frac{j_{mn}v}{2\pi a}$ con $a=0.175$ m. Cuadrada: $f_{11}=\frac v2\sqrt{\frac2{a^2}}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $v=\sqrt{15000}\approx122$ m/s y $f_{01}=\frac{2.405\cdot122}{2\pi\cdot0.175}\approx268$ Hz. (b) $1.59\times268\approx427$ Hz y $2.30\times268\approx615$ Hz. (c) $f_{11}=\frac{122}{2}\cdot\frac{\sqrt2}{0.31}\approx279$ Hz,
cerca de la circular: para la fundamental importa sobre todo el área.

</details>

**9 ★★ ⏭️** *(repite la sección 4).* Un tubo de $40$ cm. ¿Cuáles son sus tres primeras frecuencias si está abierto en los dos extremos? ¿Y si se tapa uno?

<details>
<summary>Solución completa</summary>

Abierto: $\frac{343}{0.8}\approx429$ Hz, $858$ Hz, $1286$ Hz. Tapado: $\frac{343}{1.6}\approx214$ Hz, $643$ Hz, $1072$ Hz.

</details>

**10 ★★★.** Demuestra que $R+\mathcal T=1$ con las fórmulas de $r$ y $t$, y explica por qué la potencia de una onda en una cuerda es $\frac12Z\omega^2A^2$.

<details>
<summary>Pista 1</summary>

La potencia es fuerza transversal por velocidad: $-T\,y_x\,y_t$. Para $y=A\cos(kx-\omega t)$, promedia en un período.

</details>

<details>
<summary>Solución completa</summary>

$-Ty_xy_t=TkA^2\omega\sin^2(\cdot)$, con promedio $\frac12Tk\omega A^2=\frac12\frac Tv\omega^2A^2=\frac12Z\omega^2A^2$ (porque $T/v=\mu v=Z$). Entonces
$R+\mathcal T=\frac{(Z_1-Z_2)^2+4Z_1Z_2}{(Z_1+Z_2)^2}=\frac{(Z_1+Z_2)^2}{(Z_1+Z_2)^2}=1$.

</details>

**11 ★★★ (🔵 PROFUNDIZACIÓN: el diapasón).** (a) Halla numéricamente las tres primeras raíces de $\cos x\cosh x=-1$ con `scipy.optimize.brentq` (dibuja antes la función
para escoger los intervalos). (b) Para un diapasón de $500$ Hz, ¿en qué frecuencias están sus dos primeros sobretonos? (c) ¿Por qué para $x$ grande las raíces se
acercan a $(2n-1)\frac\pi2$?

<details>
<summary>Pista 1</summary>

Escribe la ecuación como $\cos x\cosh x+1=0$. Para (b), $f\propto(\beta L)^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $1.8751$, $4.6941$, $7.8548$. (b) $500\cdot6.27\approx3.13$ kHz y $500\cdot17.5\approx8.77$ kHz. (c) $\cosh x$ crece muchísimo, así que $\cos x=-1/\cosh x$ tiene que ser casi cero: $x$
cerca de un cero del coseno.

</details>

## Errores comunes

- **Pensar que el sonido va más lento en Bogotá por la altura.** La presión no importa (a temperatura fija, $P/\rho$ es constante); importa la temperatura.
- **Confundir los nodos de presión con los de desplazamiento.** En un extremo abierto la **presión** es nula y el **desplazamiento** es máximo; en uno cerrado, al revés.
- **Sumar decibeles.** Dos fuentes de $60$ dB no dan $120$ dB sino $63$ dB: se suman intensidades, no niveles.
- **Creer que una transmitida con $t>1$ crea energía.** Lleva más amplitud en un medio de menor impedancia; la potencia transmitida siempre es menor que la incidente.
- **Esperar armónicos en un tambor.** Las frecuencias de una membrana son ceros de funciones de Bessel, no múltiplos enteros.
- **Usar la ecuación de onda para una barra que se dobla.** La flexión tiene cuarta derivada y es dispersiva.

## Quiz

```{quiz} U09 · Ondas sonoras
? Una onda pasa de una cuerda a otra con el doble de impedancia. ¿Cuánto vale el coeficiente de reflexión $r$? (con dos decimales)
= -0.33 ~ 3%
> $r=\frac{Z_1-Z_2}{Z_1+Z_2}=\frac{1-2}{1+2}=-\frac13$.

? En un extremo abierto de un tubo hay:
- [x] un nodo de presión y un máximo de desplazamiento
- [ ] un nodo de desplazamiento :: Eso es en un extremo cerrado.
- [ ] un nodo de presión y de desplazamiento a la vez :: No pueden ser los dos nodos.
> La presión se iguala a la atmosférica.

? Un tubo cerrado-abierto tiene fundamental de $200$ Hz. ¿Cuál es la frecuencia de su siguiente modo, en Hz?
= 600 ~ 1%
> Solo armónicos impares: $3\times200$.

? Si te alejas al doble de distancia de una fuente pequeña, el nivel de intensidad baja unos:
= 6 ~ 5%
> $10\log_{10}4\approx6$ dB.

? ¿De qué depende la velocidad del sonido en un gas ideal?
- [x] de la temperatura y del tipo de gas
- [ ] de la presión :: A temperatura fija, $P/\rho$ es constante.
- [ ] de la frecuencia :: El aire casi no es dispersivo.
> $v=\sqrt{\gamma RT/M}$.

? ¿Por qué un tambor tiene una nota menos definida que una guitarra?
- [x] sus frecuencias de modo no son múltiplos enteros de la fundamental
- [ ] porque tiene un solo modo :: Tiene infinitos.
- [ ] porque su sonido es más fuerte :: El volumen no define la altura.
> Los ceros de Bessel dan razones $1.59$, $2.14$, $2.30$…
```

## Tarjetas de repaso

<details>
<summary>🃏 Impedancia y reflexión</summary>

$Z=\mu v=\sqrt{T\mu}$ (cuerda), $Z=\rho v$ (sonido). $r=\frac{Z_1-Z_2}{Z_1+Z_2}$, $t=\frac{2Z_1}{Z_1+Z_2}$, $R=r^2$, $\mathcal T=\frac{Z_2}{Z_1}t^2$. Hacia más impedancia, se refleja invertida. Iguales: no hay reflexión.

</details>

<details>
<summary>🃏 Sonido en un fluido</summary>

$p=-B\,\partial_xs$, $v=\sqrt{B/\rho}$; gas: $v=\sqrt{\gamma RT/M}\approx343$ m/s a $20\ °$C. Longitudinal. Presión y desplazamiento desfasados $90°$, $p_0=\rho v\omega s_0$.

</details>

<details>
<summary>🃏 Intensidad y decibeles</summary>

$I=\frac{p_0^2}{2\rho v}$, $\beta=10\log_{10}(I/10^{-12})$. $+10$ dB = $\times10$, $+3$ dB = $\times2$. Fuente puntual: $I\propto1/r^2$, $-6$ dB al doblar la distancia.

</details>

<details>
<summary>🃏 Tubos</summary>

Abierto: nodo de presión. Cerrado: nodo de desplazamiento. Abierto-abierto: $f_n=\frac{nv}{2L}$ (todos). Cerrado-abierto: $f=\frac{(2n-1)v}{4L}$ (impares, una octava más grave).

</details>

<details>
<summary>🃏 Membranas</summary>

$u_{tt}=v^2\nabla^2u$, $v=\sqrt{\sigma/\rho_s}$. Rectangular: $\omega=v\pi\sqrt{m^2/a^2+n^2/b^2}$. Circular: $J_m(kr)\cos m\theta$, $f_{mn}=\frac{j_{mn}v}{2\pi a}$, $j_{01}=2.405$. No son armónicos.

</details>

## Para leer más

- **Alonso-Finn**, vol. 2: el capítulo de **movimiento ondulatorio**, en las secciones de ondas de presión en un gas, ondas estacionarias en tubos, reflexión y
  transmisión, y ondas en dos dimensiones.
- **Stewart**: los logaritmos de la escala de decibeles y las coordenadas polares.
- La documentación de SciPy, `scipy.special` (funciones de Bessel `jv` y `jn_zeros`) y `scipy.optimize.brentq`.
- Lecturas estándar que no tienes: Crawford, *Ondas* (Berkeley vol. 3), los capítulos de reflexión e impedancia y de ondas en dos y tres dimensiones; French,
  *Vibraciones y ondas*, los capítulos de ondas progresivas (reflexión y transmisión) y de modos de sistemas continuos (barras y membranas).
