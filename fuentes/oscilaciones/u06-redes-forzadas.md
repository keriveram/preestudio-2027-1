# U06 · Redes forzadas: rango dispersivo y rango reactivo

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U05](u05-n-osciladores.ipynb) (cadena de $N$ masas y relación de dispersión), [U02](u02-forzado-resonancia.ipynb)
(estado estacionario de un oscilador forzado) y funciones hiperbólicas $\cosh$, $\sinh$ (sección 1 de este cuaderno las recuerda).
**Al terminar podrás:** hallar la respuesta estacionaria de una cadena forzada por un extremo, distinguir el **rango dispersivo** (la perturbación se propaga
como onda) del **rango reactivo** (decae exponencialmente sin propagarse), calcular la constante de decaimiento, reconocer una cadena como **filtro**
(pasa-bajos, pasa-banda) mecánico o eléctrico, y explicar por qué en el rango reactivo no se transmite energía.

## La idea · Esencial

En la U05 dejamos la cadena oscilar sola y encontramos sus modos. Ahora la **forzamos**: movemos la primera masa con una frecuencia $\omega$ que escogemos
nosotros y preguntamos qué hace el resto. La respuesta depende de dónde cae $\omega$ respecto a la banda de frecuencias propias de la cadena,
$0<\omega\le2\omega_0$:

- **Dentro de la banda** (rango dispersivo), cada masa repite el movimiento con un desfase que crece a lo largo de la cadena: la perturbación **viaja**, como
  una onda. Si la cadena es finita, hay resonancias justo en las frecuencias de los modos de la U05.
- **Por encima de la banda** (rango reactivo), la cadena "no sabe" oscilar tan rápido. Las masas vecinas van en oposición y la amplitud **cae
  exponencialmente** con la distancia al punto forzado. La perturbación se queda pegada a la fuente y no se lleva energía.

Así funciona un **filtro**: deja pasar las frecuencias de su banda y frena las demás. Es lo que hace una red de bobinas y condensadores en un equipo de
sonido, y es la misma física por la que la ionosfera refleja las ondas de radio AM y deja pasar las de FM.

## 1. Forzar una cadena por un extremo · Esencial

Tomamos la cadena de la U05: $N$ masas $m$ unidas por resortes $k$, con $\omega_0^2=k/m$. La pared de la derecha está fija ($x_{N+1}=0$), pero la de la izquierda
ahora es un **pistón** que movemos nosotros:

$$
x_0(t)=A\cos\omega t .
$$

Las ecuaciones de las masas son las mismas, $\ddot x_j=\omega_0^2(x_{j+1}-2x_j+x_{j-1})$; la fuerza externa entra solo a través de $x_0$. Sin amortiguamiento, después del
transitorio cada masa oscila con la frecuencia del pistón (como el oscilador forzado de la U02):

$$
x_j(t)=A_j\cos\omega t .
$$

Reemplazando, las amplitudes cumplen una **ecuación en diferencias** que es la misma de los modos, pero con $\omega$ fija:

$$
-\omega^2A_j=\omega_0^2\,(A_{j+1}-2A_j+A_{j-1}),\qquad A_0=A,\quad A_{N+1}=0 .
$$

La pregunta es qué forma tienen las $A_j$. Hay dos casos.

**Recordatorio: funciones hiperbólicas.** $\cosh u=\frac{e^u+e^{-u}}2$ y $\sinh u=\frac{e^u-e^{-u}}2$. Cumplen $\cosh^2u-\sinh^2u=1$ y la identidad
$\sinh(u+v)+\sinh(u-v)=2\sinh u\cosh v$, la gemela de la que usamos con senos en la U05. Para $u$ grande, $\sinh u\approx\cosh u\approx\frac12e^u$.

### 1a. Rango dispersivo: $\omega<2\omega_0$

Como en la U05, probamos senos: $A_j\propto\sin(j\theta+\alpha)$. La identidad de suma de ángulos da la **misma relación de dispersión**:

$$
\omega=2\omega_0\sin\frac\theta2\quad\Longrightarrow\quad\theta=2\arcsin\frac{\omega}{2\omega_0}.
$$

La diferencia con la U05 es que ahora $\omega$ la pone el pistón y de ella sale $\theta$ (el desfase espacial entre masas vecinas). Para que $A_{N+1}=0$ escribimos el
seno "contado desde la pared derecha", y lo escalamos para que $A_0=A$:

$$
\boxed{\ A_j=A\,\frac{\sin\big((N+1-j)\theta\big)}{\sin\big((N+1)\theta\big)}\qquad(\omega<2\omega_0).\ }
$$

Las amplitudes **oscilan** a lo largo de la cadena. Y el denominador se anula cuando $(N+1)\theta=n\pi$, es decir cuando $\omega$ coincide con la frecuencia del modo $n$
de la U05: son las **resonancias** de la cadena finita. Sin amortiguamiento, la respuesta se dispara; con un poco de fricción, queda un pico alto.

### 1b. Rango reactivo: $\omega>2\omega_0$

Ahora $\sin\frac\theta2=\frac{\omega}{2\omega_0}>1$ no tiene solución real: no hay ningún seno que sirva. La simulación de la U05 sugiere qué probar: cerca del corte las vecinas
van en oposición. Escribimos $A_j=(-1)^jB_j$ y la ecuación queda

$$
\omega^2B_j=\omega_0^2\,(B_{j+1}+2B_j+B_{j-1}) .
$$

Con $B_j\propto\sinh(j\kappa)$ o $\cosh(j\kappa)$ y la identidad hiperbólica, $B_{j+1}+B_{j-1}=2\cosh\kappa\,B_j$, y entonces $\omega^2=2\omega_0^2(1+\cosh\kappa)=4\omega_0^2\cosh^2\frac\kappa2$:

$$
\omega=2\omega_0\cosh\frac\kappa2\quad\Longrightarrow\quad\kappa=2\,\mathrm{arccosh}\frac{\omega}{2\omega_0},
\qquad
\boxed{\ A_j=A\,(-1)^j\,\frac{\sinh\big((N+1-j)\kappa\big)}{\sinh\big((N+1)\kappa\big)}\approx A\,(-1)^je^{-j\kappa}.\ }
$$

La aproximación vale lejos de la pared derecha. Cada masa se mueve en **oposición** a su vecina y con una amplitud $e^{-\kappa}$ veces menor: la respuesta **decae
exponencialmente**. El número $1/\kappa$ es la **longitud de penetración** (en número de masas). Cuanto más por encima del corte se fuerce, más grande es $\kappa$ y
más rápido muere la perturbación. Aquí no hay resonancias: $\sinh$ nunca se anula.

> **Conexión con la U02.** Un solo oscilador forzado muy por encima de su frecuencia natural se mueve en **oposición** a la fuerza y con amplitud
> pequeña ($\approx F_0/m\omega^2$). La cadena hace lo mismo masa por masa: cada una está "forzada demasiado rápido" por su vecina, responde en contrafase y con menos
> amplitud, y le pasa a la siguiente una fuerza todavía menor. El decaimiento exponencial es esa reducción repetida.

### Ejemplo (forzar por encima del corte)

Una cadena larga con $\omega_0=100$ rad/s se fuerza con $\omega=250$ rad/s. Entonces $\cosh\frac\kappa2=\frac{250}{200}=1.25$. Como $\cosh(\ln2)=\frac{2+1/2}2=1.25$, sale $\frac\kappa2=\ln2$ y
$\kappa=2\ln2=1.386$. Cada masa tiene $e^{-\kappa}=\frac14$ de la amplitud de la anterior, con el signo cambiado: $A$, $-\frac A4$, $\frac A{16}$, $-\frac A{64}$, … A la tercera masa ya
llega menos del $2\,\%$.

## Simulación: la respuesta de la cadena según la frecuencia

Una cadena de $N$ masas forzada por la izquierda con amplitud $1$, con un amortiguamiento pequeño $\gamma$ (para que las resonancias tengan altura finita). La
respuesta estacionaria se calcula resolviendo el sistema lineal de amplitudes complejas. **Izquierda:** mapa de color de la amplitud $|A_j|$ (en escala
logarítmica) para cada masa $j$ y cada frecuencia; la línea vertical marca la frecuencia escogida y la horizontal punteada, el corte $2\omega_0$. **Derecha:** el
desplazamiento de las masas a esa frecuencia en varios instantes de un período.

```{code-cell}
:tags: [hide-input]
from matplotlib.ticker import MaxNLocator

def respuesta_cadena(w, N, gamma, wp=0.0):
    """Amplitudes complejas A_1..A_N de una cadena (ω₀ = 1) forzada con x_0 = 1, pared fija a la derecha.
    wp > 0 agrega a cada masa un péndulo (resorte a tierra) de frecuencia wp."""
    M = (2 + wp**2 - w**2 + 1j * w * gamma) * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
    b = np.zeros(N, complex); b[0] = 1.0
    return np.linalg.solve(M, b)

def dibujar_red_forzada(w=1.5, N=20, gamma=0.02):
    ws = np.linspace(0.02, 3.0, 400)
    mapa = np.array([np.abs(respuesta_cadena(wi, N, gamma)) for wi in ws])
    A = respuesta_cadena(w, N, gamma)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.8), gridspec_kw={"width_ratios": [1.1, 1]})
    im = a1.pcolormesh(ws, np.arange(1, N + 1), np.log10(mapa.T + 1e-12), cmap="magma", vmin=-4, vmax=1.5, shading="auto")
    fig.colorbar(im, ax=a1, label="log₁₀ |A_j|")
    a1.axvline(2, color="w", ls=":", lw=1.5); a1.text(2.04, N * 0.92, "corte 2ω₀", color="w", fontsize=9)
    a1.axvline(w, color="c", lw=1.5)
    a1.set_xlabel("frecuencia del pistón ω / ω₀"); a1.set_ylabel("masa j")
    a1.yaxis.set_major_locator(MaxNLocator(integer=True))
    a1.set_title("amplitud de cada masa: bandas brillantes = resonancias (modos)", fontsize=10)
    j = np.arange(0, N + 2); x = np.concatenate([[1.0], A, [0.0]])
    for fase, alfa in zip(np.linspace(0, np.pi, 5), [1, 0.55, 0.3, 0.55, 1]):
        a2.plot(j, np.real(x * np.exp(1j * fase)), "o-", color="C0", ms=4, lw=1, alpha=alfa)
    a2.plot([0], [1], "s", color="C3", ms=9, label="pistón (amplitud 1)")
    a2.plot([N + 1], [0], "s", color="0.4", ms=9, label="pared fija")
    lim = max(1.2, 1.1 * np.abs(x).max())
    a2.set_ylim(-lim, lim); a2.set_xlabel("masa j"); a2.set_ylabel("desplazamiento")
    rango = "dispersivo: llega a toda la cadena" if w < 2 else "reactivo: decae en contrafase"
    a2.set_title(f"ω = {w:.2f} ω₀  →  rango {rango}", fontsize=10)
    a2.legend(fontsize=8, loc="upper right"); plt.tight_layout(); plt.show()

dibujar_red_forzada()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_red_forzada, w=FloatSlider(min=0.05, max=3.0, step=0.01, value=1.5, description="ω / ω₀"),
         N=IntSlider(min=2, max=40, value=20, description="N"),
         gamma=FloatSlider(min=0.0, max=0.3, step=0.01, value=0.02, description="γ / ω₀"));
```

**Para explorar:**

1. Con $N=5$ verás cinco franjas brillantes verticales en el mapa: las cinco frecuencias de los modos de la U05, $2\omega_0\sin\frac{n\pi}{12}$. Pon $\omega$ en una de ellas y mira cómo la
   cadena entera oscila con la forma de ese modo.
2. Pasa de $\omega=1.9$ a $\omega=2.2$: el perfil cambia de una onda que llena la cadena a un "zigzag" que muere en pocas masas.
3. En el rango reactivo, sube $\omega$ hasta $3$: la caída es todavía más rápida. Con $\omega=2.5$ comprueba el ejemplo: cada masa tiene un cuarto de la amplitud de la
   anterior.
4. Sube $\gamma$ hasta $0.3$ con $\omega=1.5$ y $N=40$: las resonancias se borran y la amplitud va bajando suavemente hacia la derecha. Así se comporta una cadena
   **muy larga** con fricción: la onda viaja desde el pistón y se va apagando, sin que la reflexión en la pared alcance a volver.

## 2. Una cadena con dos cortes: péndulos acoplados · Esencial

Cuelga cada masa de un hilo de largo $\ell$ y únelas con resortes. Ahora cada masa siente, además de los resortes, la fuerza de restitución de su péndulo,
$-\frac{mg}{\ell}x_j$. Con $\omega_p^2=g/\ell$:

$$
\ddot x_j=-\omega_p^2x_j+\omega_0^2(x_{j+1}-2x_j+x_{j-1}) .
$$

Con senos, la relación de dispersión es

$$
\omega^2=\omega_p^2+4\omega_0^2\sin^2\frac{ka}2 .
$$

Ahora la banda tiene **dos bordes**: $\omega_p\le\omega\le\sqrt{\omega_p^2+4\omega_0^2}$. El modo más lento es el de todos los péndulos en fase, que no estira ningún resorte:
oscila con $\omega_p$, no con $0$. La cadena es un **filtro pasa-banda**.

- **Por debajo de $\omega_p$** (rango reactivo inferior): las masas van **en fase** y la amplitud decae, $A_j\approx Ae^{-j\kappa}$, con $\omega^2=\omega_p^2-4\omega_0^2\sinh^2\frac\kappa2$. El pistón
  empuja, pero los péndulos "quieren" ir más rápido y la perturbación no se propaga.
- **Por encima del borde superior** (rango reactivo superior): en contrafase, como en la sección 1, con $\omega^2=\omega_p^2+4\omega_0^2\cosh^2\frac\kappa2$.

**El límite continuo y la ionosfera.** Si la onda es larga ($ka\ll1$), $\omega^2\approx\omega_p^2+v^2k^2$ con $v=a\omega_0$. Esta relación de dispersión es la de la **ecuación de
Klein-Gordon**, que veremos en la [U07](u07-limite-continuo.ipynb). Las ondas electromagnéticas en un plasma (un gas de electrones libres, como la ionosfera)
cumplen exactamente $\omega^2=\omega_p^2+c^2k^2$, con $\omega_p$ la **frecuencia de plasma**. En la ionosfera, $f_p=\omega_p/2\pi$ es del orden de $10$ MHz. Una emisora de AM
($\sim1$ MHz) está por debajo: su onda entra en el rango reactivo, no se propaga y se **refleja**. Por eso la radio AM rebota en la ionosfera y se oye lejos de
noche. Una de FM ($\sim100$ MHz) está en el rango dispersivo y atraviesa la ionosfera hacia el espacio.

```{code-cell}
:tags: [hide-input]
def dibujar_pendulos(w=1.0, wp=1.2, N=25):
    ws = np.linspace(0.02, 3.2, 500)
    fin = np.array([np.abs(respuesta_cadena(wi, N, 0.03, wp)[N // 2]) for wi in ws])
    wmax = np.sqrt(wp**2 + 4)
    A = respuesta_cadena(w, N, 0.03, wp)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.5))
    a1.semilogy(ws, fin, "k", lw=1.2)
    a1.axvspan(wp, wmax, color="C2", alpha=0.15, label="banda de paso")
    a1.axvline(w, color="C3", lw=1.5, label="ω escogida")
    a1.set_xlabel("frecuencia del pistón ω / ω₀"); a1.set_ylabel(f"|A| de la masa {N // 2 + 1}  (escala log)")
    a1.set_ylim(1e-8, 1e3); a1.legend(fontsize=8, loc="lower center")
    a1.set_title(f"péndulos acoplados (ω_p = {wp:.2f} ω₀): filtro pasa-banda [{wp:.2f}, {wmax:.2f}] ω₀", fontsize=10)
    j = np.arange(0, N + 2); x = np.concatenate([[1.0], A, [0.0]])
    a2.plot(j, np.real(x), "o-", color="C0", ms=4, lw=1, label="desplazamiento en t = 0")
    a2.plot(j, np.abs(x), "--", color="C1", lw=1, label="amplitud |A_j|")
    lim = max(1.2, 1.1 * np.abs(x).max())
    a2.set_ylim(-lim, lim); a2.set_xlabel("masa j"); a2.set_ylabel("desplazamiento")
    if w < wp:
        txt = "por debajo de la banda: en fase y decae"
    elif w > wmax:
        txt = "por encima de la banda: contrafase y decae"
    else:
        txt = "dentro de la banda: se propaga"
    a2.set_title(f"ω = {w:.2f} ω₀  →  {txt}", fontsize=10)
    a2.legend(fontsize=8, loc="upper right"); plt.tight_layout(); plt.show()

dibujar_pendulos()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_pendulos, w=FloatSlider(min=0.05, max=3.2, step=0.01, value=1.0, description="ω / ω₀"),
         wp=FloatSlider(min=0.0, max=2.0, step=0.05, value=1.2, description="ω_p / ω₀"),
         N=IntSlider(min=4, max=40, value=25, description="N"));
```

**Para explorar:**

1. Con $\omega_p=1.2$ y $\omega=1.0$ (debajo de la banda) las masas van todas hacia el mismo lado y la amplitud cae: es el "AM en la ionosfera".
2. Pon $\omega_p=0$: vuelves a la cadena de la sección 1, con banda $[0,2]$ y un solo corte.
3. Sube $\omega_p$ hasta $2$: la banda se angosta en términos relativos ($[2,2.83]$). Un filtro pasa-banda estrecho deja pasar solo un rango pequeño de frecuencias.

## 3. Filtros mecánicos y eléctricos · Esencial

La cadena de la sección 1 deja pasar las frecuencias bajas y frena las altas: es un **filtro pasa-bajos**. Cuantas más masas, más brusco el corte, porque en el
rango reactivo cada masa adicional multiplica la amplitud por $e^{-\kappa}$.

**La versión eléctrica: la escalera LC.** Una cadena de bobinas $L$ en serie, con un condensador $C$ de cada nodo a tierra. Si $V_j$ es el voltaje del nodo $j$ e $I_j$ la
corriente por la bobina que llega a él, $L\dot I_j=V_{j-1}-V_j$ (ley de Faraday en la bobina) y $C\dot V_j=I_j-I_{j+1}$ (la carga que se acumula en el condensador).
Derivando la segunda y reemplazando la primera:

$$
\ddot V_j=\frac{1}{LC}\,(V_{j+1}-2V_j+V_{j-1}) .
$$

Es la ecuación de la cadena, con $V_j$ en el papel del desplazamiento, $C$ en el de la masa y $1/L$ en el del resorte. Su frecuencia de corte es

$$
\omega_c=\frac{2}{\sqrt{LC}} .
$$

Por encima de $\omega_c$, el voltaje decae de nodo en nodo y casi no llega señal a la salida. Así se construyen los filtros de **crossover** de un parlante (los
graves van al woofer, los agudos al tweeter) y los filtros que limpian el ruido de alta frecuencia de una fuente de poder.

> **Conexión con E&M.** En la [U10 de E&M](../em/u10-circuitos-rl-lc-rlc.ipynb) viste que un circuito LC solo oscila con $\omega=1/\sqrt{LC}$. La escalera es una **red** de
> circuitos LC acoplados: tiene una banda de frecuencias propias, $0<\omega\le2/\sqrt{LC}$, en vez de una sola, igual que pasar de un oscilador a $N$. En el límite de
> muchas secciones pequeñas, la escalera es una **línea de transmisión** (un cable coaxial), que veremos en la [U10](u10-ondas-em.ipynb).

```{code-cell}
:tags: [hide-input]
fig, ax = plt.subplots(figsize=(9.5, 4.4))
ws = np.linspace(0.02, 4, 800)
for N, c in [(2, "C0"), (5, "C2"), (12, "C3")]:
    salida = np.array([np.abs(respuesta_cadena(wi, N, 0.15)[-1]) for wi in ws])
    ax.semilogy(ws, salida, color=c, lw=1.4, label=f"N = {N} secciones")
ax.axvline(2, color="k", ls=":", lw=1.2); ax.text(2.05, 3e1, "ω_c = 2ω₀ = 2/√(LC)", fontsize=9)
ax.set_ylim(1e-12, 1e2); ax.set_xlim(0, 4)
ax.set_xlabel("frecuencia ω / ω₀"); ax.set_ylabel("amplitud en el último nodo (escala log)")
ax.set_title("filtro pasa-bajos: con más secciones, el corte es más brusco", fontsize=10)
ax.legend(fontsize=8, loc="lower left"); plt.tight_layout(); plt.show()
```

Por debajo del corte se ven los picos de los modos (con un amortiguamiento moderado para que no sean infinitos); un filtro real se diseña con una
resistencia de carga a la salida que los suaviza (sección 4). Por encima del corte, la señal cae más órdenes de magnitud cuantas más secciones hay.

**Pasa-altos** (para profundizar). Si se intercambian los papeles (condensadores en serie y bobinas a tierra), la relación de dispersión se invierte:
$\omega=\frac{1}{2\sqrt{LC}\,\sin(ka/2)}$, y la banda queda en $\omega\ge\frac1{2\sqrt{LC}}$. Las frecuencias bajas son ahora las que decaen. El ejercicio 9 lo deduce.

## 4. ¿Quién se lleva la energía? Impedancia de la cadena · Para profundizar

Imagina una cadena **infinita** hacia la derecha (o tan larga y con tanta fricción que nada se refleja). En el rango dispersivo, la solución es una onda que se
aleja del pistón, $x_j=A\cos(\omega t-j\theta)$. El pistón empuja la primera masa a través del primer resorte con la fuerza $F=k(x_0-x_1)$, y entrega la potencia
$P=F\dot x_0$. Promediando en un período (con $\langle\cos(\omega t-\theta)\sin\omega t\rangle=\frac12\sin\theta$):

$$
\langle P\rangle=\tfrac12kA^2\omega\sin\theta .
$$

Es positiva: el pistón **entrega energía** continuamente, y la onda se la lleva hacia la derecha. En el rango reactivo, en cambio, $x_1=-Ae^{-\kappa}\cos\omega t$ va exactamente
en fase (o en contrafase) con $x_0$: la fuerza y la velocidad del pistón están desfasadas $90°$ y $\langle P\rangle=0$. El pistón empuja y recibe de vuelta la misma
energía en cada ciclo, como al empujar un resorte. De ahí el nombre **reactivo**, el mismo de la potencia reactiva de una bobina o un condensador.

Con fasores ($x_j=\mathrm{Re}\,Ae^{i(j\theta-\omega t)}$), el cociente entre la fuerza y la velocidad del pistón es la **impedancia** de la cadena:

$$
Z=\frac{\tilde F}{\tilde v}=\sqrt{km}\;e^{i\theta/2},\qquad\langle P\rangle=\tfrac12\,\mathrm{Re}(Z)\,\omega^2A^2 .
$$

En el límite de onda larga ($\theta\to0$), $Z\to\sqrt{km}$, que es real: la cadena se comporta como un **amortiguador**, aunque no tenga fricción. La energía no se pierde,
se va con la onda. Para la cuerda con cuentas ($k\to T/a$, $m\to\mu a$), $Z\to\sqrt{T\mu}$: la **impedancia característica de una cuerda**, que en la [U09](u09-sonido.ipynb) decidirá
cuánto se refleja y cuánto se transmite cuando se unen dos cuerdas. Un filtro LC se termina con una resistencia igual a su impedancia característica,
$\sqrt{L/C}$, para que la señal que llega al final no rebote.

## Ejercicios

**1 ★.** Una cuerda de $1.2$ m con tensión $50$ N lleva $5$ cuentas de $10$ g (la del ejercicio 3 de la U05; $a=0.2$ m). ¿Cuál es su frecuencia de corte en Hz? Si se
sacude un extremo a $30$ Hz y luego a $80$ Hz, ¿en qué caso llega el movimiento a la última cuenta?

<details>
<summary>Pista 1</summary>

$\omega_0^2=\frac{T}{ma}$ y el corte es $2\omega_0$.

</details>

<details>
<summary>Solución completa</summary>

$\omega_0=\sqrt{\frac{50}{0.01\cdot0.2}}=158.1$ rad/s, $f_c=\frac{2\omega_0}{2\pi}=50.3$ Hz. A $30$ Hz está en el rango dispersivo: el movimiento se propaga y llega a todas las cuentas. A $80$ Hz
está en el rango reactivo: $\cosh\frac\kappa2=\frac{80}{50.3}=1.59$, $\kappa=2.08$, y cada cuenta tiene $e^{-2.08}\approx0.13$ de la amplitud de la anterior; a la quinta llega del orden
de $(0.13)^5\approx3\times10^{-5}$ de la amplitud (aproximadamente, porque la pared final modifica un poco la última).

</details>

**2 ★.** Clasifica el rango (dispersivo o reactivo) y di si las masas vecinas van en fase, desfasadas o en contrafase: una cadena con $\omega_0=100$ rad/s forzada a
(a) $50$ rad/s, (b) $150$ rad/s, (c) $300$ rad/s.

<details>
<summary>Solución completa</summary>

El corte es $200$ rad/s. (a) Dispersivo, con $\theta=2\arcsin\frac14=0.505$ rad: desfase pequeño entre vecinas, onda larga. (b) Dispersivo, $\theta=2\arcsin0.75=1.70$ rad: vecinas
desfasadas casi $100°$, onda corta. (c) Reactivo: contrafase y decaimiento, $\kappa=2\,\mathrm{arccosh}1.5=1.92$.

</details>

**3 ★★.** En el ejemplo de la sección 1 ($\omega=2.5\omega_0$), (a) ¿cuántas masas hacen falta para que la amplitud baje a menos del $1\,\%$? (b) ¿A qué frecuencia hay que forzar
para que cada masa tenga la mitad de la amplitud de la anterior?

<details>
<summary>Pista 1</summary>

(a) $e^{-j\kappa}<0.01$. (b) Pide $e^{-\kappa}=\frac12$ y usa $\omega=2\omega_0\cosh\frac\kappa2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $j>\frac{\ln100}{\kappa}=\frac{4.61}{1.386}=3.3$: a partir de la masa $4$. (b) $\kappa=\ln2$, $\cosh\frac{\ln2}2=\frac{\sqrt2+1/\sqrt2}{2}=\frac{3}{2\sqrt2}=1.061$, así que $\omega=2.12\,\omega_0$. Muy
cerca del corte, la caída es lenta; la longitud de penetración $1/\kappa$ diverge en $\omega=2\omega_0$.

</details>

**4 ★★ · opcional** *(repite la técnica del ejercicio 3).* Con $\omega=3\omega_0$, halla $\kappa$ y la razón entre amplitudes de masas vecinas.

<details>
<summary>Solución completa</summary>

$\cosh\frac\kappa2=1.5$, $\frac\kappa2=\ln(1.5+\sqrt{1.25})=0.962$, $\kappa=1.92$ y $e^{-\kappa}=0.146$, con signo alternado.

</details>

**5 ★★ (una antirresonancia).** Una cadena de $N=3$ masas se fuerza con $\omega=\omega_0$. (a) Calcula $\theta$ y las tres amplitudes con la fórmula del rango dispersivo.
(b) ¿Qué tiene de raro la primera masa? Compruébalo directamente con su ecuación de movimiento.

<details>
<summary>Pista 1</summary>

$2\sin\frac\theta2=1$ da $\theta=\frac\pi3$. El denominador es $\sin\frac{4\pi}3$.

</details>

<details>
<summary>Solución completa</summary>

(a) $A_j=A\frac{\sin((4-j)\pi/3)}{\sin(4\pi/3)}$: $A_1=0$, $A_2=-A$, $A_3=-A$. (b) La masa que está pegada al pistón no se mueve. Su ecuación pide $-\omega_0^2A_1=\omega_0^2(A_2-2A_1+A)$; con
$A_1=0$ queda $A_2=-A$: el resorte de la izquierda la jala con $kA\cos\omega t$ y el de la derecha con $kA_2\cos\omega t=-kA\cos\omega t$, y las dos fuerzas se cancelan. Es una
**antirresonancia**: el resto de la cadena oscila justo de forma que el punto forzado queda quieto. El absorbedor dinámico de la U04 usa la misma idea.

</details>

**6 ★★ (péndulos acoplados).** Una fila de péndulos de $\ell=0.5$ m unidos por resortes con $\omega_0=3$ rad/s. (a) Halla la banda de paso. (b) Si se fuerza el primero a
$2$ rad/s, ¿cómo responden los demás? Calcula la razón entre amplitudes vecinas.

<details>
<summary>Solución completa</summary>

(a) $\omega_p=\sqrt{9.8/0.5}=4.43$ rad/s; borde superior $\sqrt{19.6+36}=7.46$ rad/s. (b) $2$ rad/s está por debajo de la banda: en fase y decaen.
$\sinh\frac\kappa2=\frac{\sqrt{\omega_p^2-\omega^2}}{2\omega_0}=\frac{\sqrt{15.6}}{6}=0.658$, $\frac\kappa2=\mathrm{arcsinh}\,0.658=0.618$, $\kappa=1.24$ y $e^{-\kappa}=0.29$.

</details>

**7 ★ (la ionosfera).** Suponiendo una frecuencia de plasma de $9$ MHz, ¿cuáles de estas señales atraviesan la ionosfera y cuáles se reflejan: AM a $1.2$ MHz, onda
corta a $6$ MHz, FM a $98$ MHz, GPS a $1.5$ GHz? ¿Por qué los satélites no transmiten en AM?

<details>
<summary>Solución completa</summary>

Se reflejan las que están por debajo de $9$ MHz (AM y onda corta): están en el rango reactivo del plasma. Atraviesan FM y GPS. Un satélite está **por encima** de la
ionosfera, así que una señal de AM que mandara hacia la Tierra se reflejaría hacia el espacio y nunca llegaría al suelo.

</details>

**8 ★★ (diseño de un filtro).** (a) Una escalera LC con $L=1$ mH y $C=100$ nF: ¿cuál es la frecuencia de corte en kHz? (b) Con bobinas de $10$ mH, ¿qué $C$ se
necesita para un corte de $3$ kHz? (c) ¿Qué resistencia de carga conviene poner en la salida en el caso (a)?

<details>
<summary>Solución completa</summary>

(a) $\omega_c=\frac2{\sqrt{LC}}=\frac2{\sqrt{10^{-10}}}=2\times10^5$ rad/s, $f_c=31.8$ kHz. (b) $\sqrt{LC}=\frac2{2\pi\cdot3000}=1.06\times10^{-4}$ s, $LC=1.13\times10^{-8}$ s² y $C=1.13\ \mu$F.
(c) La impedancia característica, $\sqrt{L/C}=\sqrt{10^{-3}/10^{-7}}=100\ \Omega$ (sección 4).

</details>

**9 ★★★ (para profundizar, pasa-altos).** Una escalera con condensadores $C$ en serie y bobinas $L$ de cada nodo a tierra. (a) Escribe la ley de nodos y deduce
$C(\ddot V_{j-1}-2\ddot V_j+\ddot V_{j+1})=V_j/L$. (b) Con $V_j\propto e^{i(j\theta-\omega t)}$, obtén $\omega=\frac1{2\sqrt{LC}\sin(\theta/2)}$. (c) ¿Dónde está la banda y qué frecuencias decaen?

<details>
<summary>Pista 1</summary>

La corriente que llega al nodo $j$ por el condensador es $C\frac{d}{dt}(V_{j-1}-V_j)$; la que baja por la bobina es $\frac1L\int V_j\,dt$. Deriva una vez la ley de nodos.

</details>

<details>
<summary>Solución completa</summary>

(a) $C(\dot V_{j-1}-\dot V_j)-C(\dot V_j-\dot V_{j+1})=\frac1L\int V_jdt$; derivando sale la ecuación. (b) $-\omega^2C(2\cos\theta-2)=\frac1L$, es decir $4\omega^2C\sin^2\frac\theta2=\frac1L$. (c) Como
$\sin\frac\theta2\le1$, la banda es $\omega\ge\frac1{2\sqrt{LC}}$. Por debajo de ese corte, el voltaje decae de nodo en nodo: un **pasa-altos**, el filtro del tweeter.

</details>

**10 ★★★ (para profundizar, en Python).** Usa `respuesta_cadena` con $N=30$ y $\gamma=0.05$ para graficar la amplitud de la última masa contra $\omega$. Luego cambia la pared fija por una
"terminación adaptada": agrega a la última masa un amortiguador que haga que $Z$ valga $\sqrt{km}$ (en unidades $\omega_0=1$, un término $+i\omega$ en el último elemento de la
diagonal). ¿Qué pasa con los picos de resonancia en la banda de paso?

<details>
<summary>Solución completa</summary>

```python
def respuesta_terminada(w, N, gamma):
    M = (2 - w**2 + 1j * w * gamma) * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
    M[-1, -1] += -1 + 1j * w      # sin pared fija (quita un resorte) y con amortiguador de impedancia √(km)
    b = np.zeros(N, complex); b[0] = 1
    return np.linalg.solve(M, b)
```

Con la terminación, los picos casi desaparecen: la onda que llega al final se absorbe en vez de reflejarse, no se forman ondas estacionarias y la respuesta
en la banda de paso queda casi plana. Es exactamente lo que se busca en un filtro o en un cable (impedancia "adaptada"). El amortiguador ideal sería
$\sqrt{km}\,e^{i\theta/2}$, que depende de la frecuencia; el valor $\sqrt{km}$ funciona muy bien para ondas largas y peor cerca del corte.

</details>

## Errores comunes

- **Creer que por encima del corte "no pasa nada".** Las masas sí se mueven, pero cada vez menos y en contrafase. La perturbación existe cerca de la fuente;
  lo que no hay es propagación ni transporte de energía.
- **Usar la relación de dispersión para hallar $\omega$.** En una red forzada la frecuencia la pone el pistón; lo que se calcula es $\theta$ (rango dispersivo) o $\kappa$ (rango reactivo).
- **Confundir el decaimiento reactivo con el amortiguamiento.** En el rango reactivo no hay fricción: la amplitud cae porque la cadena no puede seguir el ritmo.
  Con fricción, una onda en el rango dispersivo también se apaga, pero gradualmente y llevándose energía.
- **Olvidar el signo alternado.** Por encima de $2\omega_0$ la solución es $(-1)^je^{-j\kappa}$, no $e^{-j\kappa}$. Sin el signo no se cumple la ecuación.
- **Con péndulos, pensar que la banda empieza en $0$.** La empieza $\omega_p$: por debajo, la cadena es reactiva en fase.

## Quiz

```{quiz} U06 · Redes forzadas
? Una cadena simple con $\omega_0=50$ rad/s se fuerza a $120$ rad/s. La perturbación:
- [x] decae exponencialmente, con las vecinas en contrafase
- [ ] se propaga como onda :: El corte es $2\omega_0=100$ rad/s; $120$ está por encima.
- [ ] decae, con todas las masas en fase :: Eso pasa por debajo de la banda de los péndulos acoplados, no por encima del corte.
> Rango reactivo: $A_j\approx A(-1)^je^{-j\kappa}$.

? En el rango reactivo con $\omega=2.5\,\omega_0$, ¿cuánto vale la razón $|A_{j+1}/A_j|$ en una cadena larga?
= 0.25 ~ 2%
> $\cosh\frac\kappa2=1.25$ da $\kappa=2\ln2$ y $e^{-\kappa}=\frac14$.

? En una cadena finita forzada sin fricción, la respuesta se dispara cuando:
- [x] $\omega$ coincide con la frecuencia de un modo normal
- [ ] $\omega$ supera el corte :: Por encima del corte la respuesta es pequeña.
- [ ] $\omega=\omega_0$ siempre :: Solo si $\omega_0$ es la frecuencia de algún modo (por ejemplo, con $N=2$).
> El denominador $\sin((N+1)\theta)$ se anula en los modos.

? Una escalera LC con $L=4$ mH y $C=1\ \mu$F. ¿Cuál es su frecuencia de corte angular en rad/s?
= 31623 ~ 1%
> $\omega_c=2/\sqrt{LC}=2/\sqrt{4\times10^{-9}}=3.16\times10^4$ rad/s.

? ¿Cuánta potencia promedio entrega el pistón a una cadena infinita en el rango reactivo?
- [x] cero
- [ ] $\frac12kA^2\omega$ :: En el rango reactivo la fuerza y la velocidad están desfasadas $90°$.
- [ ] infinita :: No hay resonancia en una cadena infinita.
> La energía va y vuelve en cada ciclo: de ahí el nombre "reactivo".

? Una fila de péndulos acoplados se comporta como un filtro:
- [x] pasa-banda
- [ ] pasa-bajos :: Por debajo de $\omega_p$ también hay rango reactivo.
- [ ] pasa-altos :: Por encima de $\sqrt{\omega_p^2+4\omega_0^2}$ tampoco se propaga.
> La banda es $[\omega_p,\sqrt{\omega_p^2+4\omega_0^2}]$.
```

## Tarjetas de repaso

<details>
<summary>Cadena forzada por un extremo</summary>

$x_0=A\cos\omega t$, $x_{N+1}=0$. Estado estacionario $x_j=A_j\cos\omega t$ con $-\omega^2A_j=\omega_0^2(A_{j+1}-2A_j+A_{j-1})$. La frecuencia la pone el pistón.

</details>

<details>
<summary>Rango dispersivo</summary>

$\omega<2\omega_0$: $\omega=2\omega_0\sin\frac\theta2$, $A_j=A\frac{\sin((N+1-j)\theta)}{\sin((N+1)\theta)}$. Se propaga; resonancias en los modos.

</details>

<details>
<summary>Rango reactivo</summary>

$\omega>2\omega_0$: $\omega=2\omega_0\cosh\frac\kappa2$, $A_j\approx A(-1)^je^{-j\kappa}$. Decae en contrafase; penetración $1/\kappa$ masas; no transporta energía.

</details>

<details>
<summary>Péndulos acoplados</summary>

$\omega^2=\omega_p^2+4\omega_0^2\sin^2\frac{ka}2$: banda $[\omega_p,\sqrt{\omega_p^2+4\omega_0^2}]$, pasa-banda. Onda larga: $\omega^2=\omega_p^2+v^2k^2$ (Klein-Gordon, plasma).

</details>

<details>
<summary>Escalera LC e impedancia</summary>

$\ddot V_j=\frac1{LC}(V_{j+1}-2V_j+V_{j-1})$, corte $\omega_c=2/\sqrt{LC}$. Impedancia de la cadena $Z=\sqrt{km}\,e^{i\theta/2}$; de la escalera, $\sqrt{L/C}$; de la cuerda, $\sqrt{T\mu}$.

</details>

## Para leer más

- **Alonso-Finn**, vol. 2: el capítulo de **movimiento ondulatorio** (ondas en sólidos y la idea de impedancia) y el de **ondas electromagnéticas** (propagación en
  plasmas y la ionosfera).
- **Apostol**, vol. 2: ecuaciones en diferencias lineales con coeficientes constantes, la versión discreta de las EDO de la [P2](p2-edo-segundo-orden.ipynb).
- Otras lecturas estándar: Crawford, *Ondas* (Berkeley vol. 3), el capítulo de ondas viajeras en sistemas forzados (de ahí vienen los nombres
  "rango dispersivo" y "rango reactivo", y el ejemplo de la ionosfera); French, *Vibraciones y ondas*, la parte de redes de osciladores forzados.
