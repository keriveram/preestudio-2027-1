# U10 · Ondas electromagnéticas: polarización e interferencia

**Tiempo estimado:** 3.5 h · **Prerrequisitos:** la [U12 de E&M](../em/u12-maxwell.ipynb) (las ecuaciones de Maxwell dan la ecuación de onda), la
[U07](u07-limite-continuo.ipynb) (ondas viajeras), la impedancia de la [U09](u09-sonido.ipynb) y la suma de fasores de la [P1](p1-complejos-fasores.ipynb).
**Al terminar podrás:** escribir una onda plana y una esférica, calcular el campo y la intensidad de una onda de luz, reconocer una polarización lineal, circular o
elíptica a partir de sus componentes, usar la ley de Malus y el ángulo de Brewster, predecir dónde están las franjas de Young y cómo se afinan con $N$ rendijas,
explicar por qué un láser hace franjas nítidas y el sol casi no, y (en profundización) tratar una línea de transmisión, un conductor y una guía de onda.

## La idea · Esencial

En la U12 de E&M, Maxwell dejó una ecuación de onda para cada componente de $\mathbf E$ y de $\mathbf B$, con velocidad $c$. Todo lo que aprendiste con cuerdas y sonido vale
para la luz, con una novedad: la onda es **transversal** en tres dimensiones, así que el campo puede oscilar en cualquier dirección perpendicular al viaje. La
dirección en que oscila $\mathbf E$ es la **polarización**, y la cuerda no tenía nada parecido (o casi: una cuerda también puede moverse en dos planos).

La segunda idea es la **interferencia**. Dos ondas que llegan al mismo punto se suman como fasores (P1, ejemplo 5). Si llegan en fase, se refuerzan; si llegan en
oposición, se anulan. Con luz, eso pinta franjas brillantes y oscuras en una pared, y la distancia entre franjas mide la longitud de onda, que es diez mil veces
más pequeña que un pelo. Ese experimento, el de Young, fue la prueba de que la luz es una onda.

> **Conexión con E&M.** La ecuación de onda de esta unidad sale de las ecuaciones de Maxwell en el vacío, en la
> [U12 de E&M](../em/u12-maxwell.ipynb): el rotacional de la ley de Faraday combinado con la corrección de Maxwell a la ley de Ampère da
> $\nabla^2\mathbf E=\mu_0\varepsilon_0\,\partial_t^2\mathbf E$, con $c=1/\sqrt{\mu_0\varepsilon_0}$. Allá se deduce; aquí se usa, y la U12 de E&M remite de vuelta a esta unidad para la
> polarización, la interferencia y las líneas de transmisión.

## 1. Ondas planas y esféricas · Esencial

En tres dimensiones, una **onda plana** que viaja en la dirección del vector de onda $\mathbf k$ es

$$
\psi(\mathbf r,t)=A\cos(\mathbf k\cdot\mathbf r-\omega t),\qquad|\mathbf k|=\frac{2\pi}\lambda,\qquad\omega=v|\mathbf k| .
$$

Los **frentes de onda** (los puntos con la misma fase) son los planos $\mathbf k\cdot\mathbf r=$ constante, perpendiculares a $\mathbf k$. Una fuente pequeña emite en cambio una
**onda esférica**

$$
\psi(r,t)=\frac{A}{r}\cos(kr-\omega t),
$$

con frentes que son esferas. El $\frac1r$ hace que la intensidad (que va como el cuadrado de la amplitud) caiga como $\frac1{r^2}$: la energía se reparte en esferas de área
$4\pi r^2$. Es la misma ley de los $6$ dB menos al doblar la distancia de la U09. Lejos de la fuente, un pedazo pequeño de un frente esférico es casi plano: por eso la
luz del sol, que sale esférica, llega a la Tierra como una onda plana.

**La onda electromagnética plana.** Para una onda que viaja en $+z$ (U12 de E&M):

$$
\mathbf E=E_0\cos(kz-\omega t)\,\hat{\mathbf x},\qquad\mathbf B=\frac{E_0}c\cos(kz-\omega t)\,\hat{\mathbf y},\qquad\langle S\rangle=\frac12c\varepsilon_0E_0^2 .
$$

$\mathbf E$, $\mathbf B$ y $\mathbf k$ forman una terna perpendicular, y $\mathbf E\times\mathbf B$ apunta hacia donde viaja la onda.

**El vacío tiene impedancia.** El cociente $E/H$ (con $H=B/\mu_0$) es $Z_0=\sqrt{\mu_0/\varepsilon_0}\approx377\ \Omega$, la **impedancia del espacio libre**. En un medio con índice $n$ la
impedancia es $Z_0/n$, y las fórmulas de reflexión de la U09 se traducen directamente: en incidencia normal,

$$
r=\frac{n_1-n_2}{n_1+n_2},\qquad R=r^2 .
$$

Del aire al vidrio ($n=1.5$) se refleja $R=0.2^2=4\,\%$ de la luz por cada cara. Por eso ves tu reflejo en una ventana, y por eso las lentes de las gafas y las cámaras llevan
una capa antirreflejo.

### Ejemplo (la luz del sol)

Al mediodía, sobre la atmósfera, llegan $1361$ W/m². Despejando, $E_0=\sqrt{\frac{2\langle S\rangle}{c\varepsilon_0}}\approx1010$ V/m y $B_0=E_0/c\approx3.4\ \mu$T, una décima del campo magnético de la
Tierra medido en la práctica 8 del laboratorio. Un campo eléctrico de $1000$ V/m suena grande, pero oscila $5\times10^{14}$ veces por segundo.

## 2. Polarización · Esencial

Para una onda que viaja en $z$, el campo eléctrico puede tener componentes en $x$ y en $y$, cada una con su amplitud y su fase:

$$
E_x=E_{0x}\cos(kz-\omega t),\qquad E_y=E_{0y}\cos(kz-\omega t+\delta).
$$

En un punto fijo, la punta de $\mathbf E$ dibuja una curva en el plano $xy$ mientras pasa el tiempo. Según el desfase $\delta$:

- **Lineal:** $\delta=0$ o $\pi$. La punta va y viene sobre una recta, inclinada un ángulo $\tan\theta=\pm E_{0y}/E_{0x}$.
- **Circular:** $\delta=\pm\frac\pi2$ y $E_{0x}=E_{0y}$. La punta da vueltas sobre un círculo con módulo constante.
- **Elíptica:** cualquier otro caso. La punta recorre una elipse. Las dos anteriores son casos extremos de esta.

El signo de $\delta$ dice el sentido de giro. El nombre (derecha o izquierda) depende de si se mira hacia la fuente o desde ella, y los libros no se ponen de
acuerdo, así que aquí solo se dice el sentido en el dibujo.

Es exactamente lo que verías con dos osciladores perpendiculares: con $\delta=\frac\pi2$ son las figuras de Lissajous con frecuencias iguales.

> **Conexión con Cálculo Integral.** La punta de $\mathbf E$ recorre una **curva paramétrica**
> con parámetro $t$. Eliminar el parámetro (con $\cos^2+\sin^2=1$) muestra que es una elipse, y
> el área que encierra sale de $\int x\,y'\,dt$: ver la [U4B de Integral](../integral/u4b-parametricas.ipynb).

> **Conexión con Álgebra Lineal.** Una polarización se describe con el vector de dos fasores $(E_{0x},\ E_{0y}e^{i\delta})$, el **vector de Jones**. Un polarizador lineal
> en la dirección $\hat{\mathbf u}$ es la **proyección** sobre $\hat{\mathbf u}$: la matriz $\hat{\mathbf u}\hat{\mathbf u}^{\mathsf T}$, que cumple $P^2=P$. Poner dos polarizadores iguales seguidos es lo mismo que uno.

**Polarizadores y ley de Malus.** Un polarizador deja pasar solo la componente de $\mathbf E$ a lo largo de su eje. Si la luz ya está polarizada linealmente a un ángulo $\theta$
del eje, pasa $E_0\cos\theta$ y la intensidad queda

$$
\boxed{\ I=I_0\cos^2\theta\ }\qquad\text{(ley de Malus).}
$$

La luz del sol y la de un bombillo son **no polarizadas**: la dirección de $\mathbf E$ cambia al azar miles de millones de veces por segundo. Al pasar por un polarizador
queda el promedio de $\cos^2$, que es $\frac12$: sale la **mitad** de la intensidad, ya polarizada.

**Polarización por reflexión.** Cuando la luz se refleja en vidrio o en agua, la componente de $\mathbf E$ paralela al plano de incidencia se refleja menos que la
perpendicular, y a un ángulo especial, el **ángulo de Brewster**, no se refleja nada de ella:

$$
\tan\theta_B=\frac{n_2}{n_1}.
$$

Para el agua, $\theta_B\approx53°$; para el vidrio, $\approx56°$. El reflejo del sol en un lago está casi polarizado horizontalmente, y las gafas polarizadas tienen el eje vertical
para quitarlo. Las pantallas LCD también emiten luz polarizada: si inclinas unas gafas polarizadas frente al celular, la pantalla se oscurece.

## Simulación: la punta del campo y un polarizador

Escoge las amplitudes, el desfase y el ángulo de un polarizador. **Izquierda:** la curva que dibuja la punta de $\mathbf E$ en el plano $xy$; los puntos marcan cómo avanza
en el tiempo y la línea gris es el eje del polarizador. **Derecha:** $E_x$ y $E_y$ contra el tiempo. El título dice qué tipo de polarización es y qué fracción de la
intensidad atraviesa el polarizador.

```{code-cell}
:tags: [hide-input]
def tipo_polarizacion(Ex0, Ey0, delta_grados):
    d = np.radians(delta_grados) % (2 * np.pi)
    if Ex0 < 1e-9 or Ey0 < 1e-9 or abs(np.sin(d)) < 1e-3:
        return "lineal"
    if abs(Ex0 - Ey0) < 1e-3 and abs(abs(np.sin(d)) - 1) < 1e-3:
        return "circular"
    return "elíptica"

def dibujar_polarizacion(Ex0=1.0, Ey0=1.0, delta=90, pol=0):
    wt = np.linspace(0, 2 * np.pi, 400)
    d = np.radians(delta)
    Ex = Ex0 * np.cos(-wt); Ey = Ey0 * np.cos(-wt + d)            # en z = 0
    u = np.array([np.cos(np.radians(pol)), np.sin(np.radians(pol))])
    frac = np.mean((Ex * u[0] + Ey * u[1])**2) / np.mean(Ex**2 + Ey**2)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1, 1.5]})
    a1.plot(Ex, Ey, color="C0", lw=2)
    idx = np.arange(0, 400, 40)
    a1.scatter(Ex[idx], Ey[idx], c=np.arange(len(idx)), cmap="viridis", s=35, zorder=3)
    a1.annotate("", xy=(Ex[12], Ey[12]), xytext=(Ex[0], Ey[0]), arrowprops=dict(arrowstyle="->", color="C3", lw=2))
    a1.plot([-1.4 * u[0], 1.4 * u[0]], [-1.4 * u[1], 1.4 * u[1]], color="0.5", lw=3, alpha=0.5)
    a1.set_xlim(-1.5, 1.5); a1.set_ylim(-1.5, 1.5); a1.set_aspect("equal")
    a1.set_xlabel("E_x / E₀"); a1.set_ylabel("E_y / E₀")
    a1.set_title(f"polarización {tipo_polarizacion(Ex0, Ey0, delta)}", fontsize=10)
    a2.plot(wt / (2 * np.pi), Ex, label="E_x", lw=2); a2.plot(wt / (2 * np.pi), Ey, label="E_y", lw=2, ls="--")
    a2.set_xlabel("tiempo (períodos)"); a2.set_ylabel("campo en z = 0 (unidades de E₀)"); a2.set_ylim(-1.5, 1.5)
    a2.legend(fontsize=8, loc="upper right")
    a2.set_title(f"desfase δ = {delta}°;  atraviesa el polarizador a {pol}°: {100 * frac:.0f} % de la intensidad", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_polarizacion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_polarizacion, Ex0=FloatSlider(min=0, max=1, step=0.05, value=1, description="E₀x"),
         Ey0=FloatSlider(min=0, max=1, step=0.05, value=1, description="E₀y"),
         delta=IntSlider(min=-180, max=180, step=5, value=90, description="δ (°)"),
         pol=IntSlider(min=0, max=180, step=5, value=0, description="polarizador (°)"));
```

**Para explorar:**

1. Con $\delta=90°$ y amplitudes iguales la polarización es circular. Gira el polarizador: siempre pasa el $50\,\%$, en cualquier ángulo.
2. Pon $\delta=0$: lineal a $45°$. Gira el polarizador y comprueba la ley de Malus: $100\,\%$ a $45°$, $50\,\%$ a $0°$ y a $90°$, $0\,\%$ a $135°$.
3. Cambia el signo de $\delta$ (de $90$ a $-90$): la curva es la misma pero la flecha roja gira al revés. Con $\delta=45°$ aparece una elipse inclinada.

## 3. Interferencia: el experimento de Young · Esencial

Dos rendijas separadas $d$ se iluminan con la misma onda, así que emiten en fase. En un punto de una pantalla lejana (a distancia $L\gg d$), en la dirección $\theta$, la onda
de una rendija recorre $d\sin\theta$ más que la de la otra, y llega con un desfase

$$
\varphi=\frac{2\pi}\lambda\,d\sin\theta .
$$

Sumando los dos fasores como en la P1 (ejemplo 5), la amplitud es $2A\cos\frac\varphi2$ y la intensidad

$$
I(\theta)=4I_1\cos^2\Big(\frac{\pi d\sin\theta}\lambda\Big).
$$

Hay **franjas brillantes** donde la diferencia de camino es un número entero de longitudes de onda, $d\sin\theta=m\lambda$, y oscuras en los medios enteros. Para ángulos pequeños,
$\sin\theta\approx y/L$, y las franjas brillantes quedan igualmente espaciadas en la pantalla:

$$
\boxed{\ \Delta y=\frac{\lambda L}d\ }
$$

En el centro brilla $4I_1$, cuatro veces una sola rendija y no el doble. La energía no aparece de la nada: las franjas oscuras tienen cero, y el promedio sobre la
pantalla es $2I_1$. La interferencia **redistribuye** la energía.

### Ejemplo (un apuntador láser)

Un apuntador rojo ($\lambda=650$ nm) sobre dos rendijas con $d=0.25$ mm, y una pared a $2$ m: $\Delta y=\frac{650\times10^{-9}\cdot2}{0.25\times10^{-3}}=5.2$ mm. Las franjas se ven a simple vista. Al revés,
midiendo $\Delta y$ con una regla se obtiene $\lambda$: una longitud de $0.00065$ mm medida con milímetros.

## 4. Muchas rendijas y la red de difracción · Esencial

Con $N$ rendijas igualmente espaciadas, cada una desfasada $\varphi$ de la anterior, la suma de fasores es una serie geométrica:

$$
A\big(1+e^{i\varphi}+\dots+e^{i(N-1)\varphi}\big)=A\,\frac{e^{iN\varphi}-1}{e^{i\varphi}-1}
\quad\Longrightarrow\quad
I=I_1\left(\frac{\sin(N\varphi/2)}{\sin(\varphi/2)}\right)^2 .
$$

- Los **máximos principales** siguen en $d\sin\theta=m\lambda$ (todos los fasores alineados) y valen $N^2I_1$.
- Entre dos máximos principales hay $N-1$ ceros y $N-2$ máximos secundarios, muy pequeños.
- El ancho de cada máximo principal va como $\frac1N$: con más rendijas, los picos se **afinan**.

Una **red de difracción** tiene miles de rendijas, y sus picos son tan finos que separan colores muy parecidos. Es lo que hace un espectrómetro. Un CD es una red: sus
pistas están separadas $1.6\ \mu$m, y por eso refleja arcoíris.

> **Conexión con la U08B.** Que el pico se afine como $\frac1N$ es el principio de incertidumbre de la U08B en el espacio: una red más larga ($Nd$) da una dirección mejor
> definida, igual que un tren de onda más largo da una frecuencia mejor definida. De hecho, el patrón lejano es la transformada de Fourier de la forma de la red.

**El ancho de cada rendija** (para profundizar). Una rendija de ancho $a$ no es un punto: cada pedacito de ella emite, y su suma da una **envolvente** de difracción
$\Big(\frac{\sin\beta}\beta\Big)^2$ con $\beta=\frac{\pi a\sin\theta}\lambda$, la sinc de la U08A. El patrón real es el de $N$ rendijas multiplicado por esa envolvente; donde la envolvente es cero,
desaparece un máximo principal.

## Simulación: el patrón de N rendijas

Escoge el número de rendijas, la separación en longitudes de onda y, si quieres, el ancho de cada rendija. **Arriba:** cómo se vería en la pantalla. **Abajo:** la
intensidad contra $\sin\theta$, en unidades de la de una sola rendija.

```{code-cell}
:tags: [hide-input]
def intensidad_rendijas(s, N, d, a=0.0):
    phi = 2 * np.pi * d * s
    num, den = np.sin(N * phi / 2), np.sin(phi / 2)
    with np.errstate(invalid="ignore", divide="ignore"):
        rejilla = np.where(np.abs(den) < 1e-9, N**2, (num / den)**2)
    if a > 0:
        b = np.pi * a * s
        rejilla = rejilla * np.sinc(b / np.pi)**2
    return rejilla

def dibujar_rendijas(N=2, d=5.0, a=0.0):
    s = np.linspace(-1, 1, 6000)
    I = intensidad_rendijas(s, N, d, a)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11.5, 5.4), gridspec_kw={"height_ratios": [1, 2.4]}, sharex=True)
    a1.imshow(np.tile(I / I.max(), (40, 1)), extent=[-1, 1, 0, 1], aspect="auto", cmap="inferno", vmin=0, vmax=1)
    a1.grid(False); a1.set_yticks([]); a1.set_title(f"N = {N} rendijas, d = {d:.1f} λ" + (f", ancho a = {a:.1f} λ" if a > 0 else ""), fontsize=10)
    a2.plot(s, I, color="C3", lw=1.2)
    m = np.arange(-int(d), int(d) + 1)
    a2.vlines(m / d, 0, N**2 * 1.05, color="0.75", lw=0.8, ls=":")
    a2.set_xlim(-1, 1); a2.set_ylim(0, N**2 * 1.1)
    a2.set_xlabel("sen θ"); a2.set_ylabel("intensidad / I₁")
    plt.tight_layout(); plt.show()

dibujar_rendijas()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_rendijas, N=IntSlider(min=1, max=20, value=2, description="N"),
         d=FloatSlider(min=1, max=10, step=0.1, value=5, description="d / λ"),
         a=FloatSlider(min=0, max=5, step=0.1, value=0, description="a / λ"));
```

**Para explorar:**

1. Con $N=2$ ves el $\cos^2$ de Young. Sube a $N=3$, $5$, $10$: los máximos principales (líneas punteadas, en $\sin\theta=m/d$) crecen como $N^2$ y se vuelven agujas, con $N-2$
   máximos pequeños entre cada par.
2. Con $d=5\lambda$ caben $5$ órdenes a cada lado. Baja $d$ a $1.5\lambda$: solo queda el orden $1$. Por eso una red con rendijas muy juntas abre mucho los colores.
3. Pon $a=2.5\lambda$ con $d=5\lambda$: la envolvente se anula justo donde estaría el orden $2$, y ese máximo desaparece. Es un **orden ausente**.

## 5. Láser contra luz del sol: la coherencia · Esencial

Para que haya franjas, las dos ondas tienen que mantener un desfase fijo. Una fuente real no emite un coseno eterno sino trenes de onda de duración $\tau_c$ (U08B),
con un ancho espectral $\Delta\nu\sim1/\tau_c$. Dos pedazos de luz que recorrieron caminos distintos solo interfieren si la diferencia de camino es menor que la **longitud de
coherencia**

$$
\ell_c=c\,\tau_c\approx\frac{\lambda^2}{\Delta\lambda}.
$$

- **Luz del sol:** blanca, con $\Delta\lambda\approx300$ nm alrededor de $550$ nm, $\ell_c\approx1\ \mu$m. Solo interfiere cuando la diferencia de camino es de una o dos longitudes de
  onda: en Young se ve la franja central blanca y unas pocas franjas de colores a cada lado, y luego todo se lava a blanco.
- **Apuntador láser:** $\Delta\lambda\approx1$ nm, $\ell_c\approx0.4$ mm, cientos de franjas. Un láser de laboratorio de helio-neón llega a centímetros o metros.

Además, la luz tiene que salir de las dos rendijas en fase. El sol es un disco con mucho tamaño angular; Young lo resolvió haciendo pasar la luz primero por un
agujero pequeño, y así iluminó las dos rendijas con la misma onda.

La figura simula Young con luz blanca: suma los patrones de cada color (con $d=0.25$ mm y $L=2$ m). Cada color tiene su $\Delta y$, y solo en el centro coinciden todos.

```{code-cell}
:tags: [hide-input]
def color_de_onda(lam):
    """Color RGB aproximado de una longitud de onda visible en nm."""
    if lam < 440: r, g, b = -(lam - 440) / 60, 0.0, 1.0
    elif lam < 490: r, g, b = 0.0, (lam - 440) / 50, 1.0
    elif lam < 510: r, g, b = 0.0, 1.0, -(lam - 510) / 20
    elif lam < 580: r, g, b = (lam - 510) / 70, 1.0, 0.0
    elif lam < 645: r, g, b = 1.0, -(lam - 645) / 65, 0.0
    else: r, g, b = 1.0, 0.0, 0.0
    return np.array([r, g, b])

d, L = 0.25e-3, 2.0
y = np.linspace(-0.025, 0.025, 1400)
lams = np.linspace(400, 700, 61)
img = np.zeros((len(y), 3))
for lam in lams:
    img += np.outer(np.cos(np.pi * d * y / (lam * 1e-9 * L))**2, color_de_onda(lam))
img /= img.max(axis=0)
roja = np.cos(np.pi * d * y / (650e-9 * L))**2
fig, axs = plt.subplots(2, 1, figsize=(11.5, 3.6), sharex=True)
axs[0].imshow(np.tile(roja[None, :, None] * np.array([1, 0, 0]), (30, 1, 1)), extent=[-25, 25, 0, 1], aspect="auto")
axs[0].grid(False); axs[1].grid(False); axs[0].set_yticks([]); axs[0].set_title("láser rojo de 650 nm: franjas iguales cada 5.2 mm", fontsize=10, loc="left")
axs[1].imshow(np.tile(img[None, :, :], (30, 1, 1)), extent=[-25, 25, 0, 1], aspect="auto")
axs[1].set_yticks([]); axs[1].set_title("luz blanca (400 a 700 nm): franja central blanca y pocas franjas de colores", fontsize=10, loc="left")
axs[1].set_xlabel("posición en la pantalla (mm)")
plt.tight_layout(); plt.show()
```

## 6. Línea de transmisión · Para profundizar

La escalera LC de la U06, en el límite de secciones muy pequeñas, es un **cable coaxial**. Con inductancia $L'$ y capacitancia $C'$ por unidad de longitud, el voltaje y la
corriente cumplen

$$
\frac{\partial V}{\partial x}=-L'\frac{\partial I}{\partial t},\qquad\frac{\partial I}{\partial x}=-C'\frac{\partial V}{\partial t}
\quad\Longrightarrow\quad
\frac{\partial^2V}{\partial t^2}=\frac1{L'C'}\frac{\partial^2V}{\partial x^2}.
$$

La señal viaja a $v=\frac1{\sqrt{L'C'}}$ y la línea tiene una **impedancia característica** $Z_0=\sqrt{L'/C'}$, el cociente $V/I$ de una onda viajera (es el $\sqrt{L/C}$ de la U06). Si la
línea termina en una carga $Z_L$, la onda se refleja con

$$
r=\frac{Z_L-Z_0}{Z_L+Z_0},
$$

la misma fórmula de la U09 escrita al revés (aquí $Z$ es voltaje sobre corriente, no fuerza sobre velocidad). Línea abierta: $r=+1$. En corto: $r=-1$. Terminada en $Z_0$: no
hay eco. Un cable coaxial típico de laboratorio (RG-58) tiene $Z_0=50\ \Omega$ y $v\approx0.66c$.

> **En el laboratorio, práctica 10 (circuito RC con osciloscopio).** Un grupo encontró que la resistencia interna del generador es $\approx50.5\ \Omega$. No es casualidad: los
> generadores se fabrican con $50\ \Omega$ de salida para que queden acoplados a los cables coaxiales de $50\ \Omega$ y la señal no rebote en la unión. Los efectos raros que se ven a
> tiempos muy cortos ("la respuesta del cable BNC") son el cable portándose como línea de transmisión.

## 7. Conductores: la profundidad de penetración · Para profundizar

Dentro de un buen conductor, con conductividad $\sigma$, la corriente de conducción domina sobre la de desplazamiento, y la onda deja de propagarse: se **amortigua** en una
distancia

$$
\delta=\sqrt{\frac2{\mu_0\sigma\omega}} ,
$$

la **profundidad de penetración**. Para el cobre ($\sigma=5.96\times10^7$ S/m): $8.4$ mm a $60$ Hz, $0.065$ mm a $1$ MHz y $1.3\ \mu$m a $2.45$ GHz. A alta frecuencia la corriente solo va
por la piel del cable (**efecto piel**). En el mar ($\sigma\approx4$ S/m), a $10$ kHz, $\delta\approx2.5$ m: por eso a los submarinos se les comunica con frecuencias muy bajas y casi
nunca con radio normal.

## 8. Guías de onda · Para profundizar

Un tubo metálico de sección rectangular $a\times b$ ($a>b$) guía microondas. Las paredes imponen que el campo eléctrico tangencial sea cero, igual que el borde fijo
de la membrana de la U09, y solo caben ciertos patrones transversales. El más simple, el modo $\text{TE}_{10}$, tiene una **frecuencia de corte**

$$
f_c=\frac c{2a},\qquad\omega^2=\omega_c^2+c^2k^2 .
$$

Por debajo de $f_c$ la onda no viaja: se apaga en pocos centímetros. Por encima, la relación entre $\omega$ y $k$ es **dispersiva**, como la cuerda sobre una base elástica
de la U07: la velocidad de grupo es menor que $c$ y la de fase, mayor. Una guía estándar WR-90 tiene $a=22.86$ mm y $f_c\approx6.6$ GHz.

El vidrio de un horno microondas tiene una rejilla metálica con agujeros de $1$ a $2$ mm. Cada agujero es una guía con $f_c\approx75$ GHz, muy por encima de los $2.45$ GHz del
horno: las microondas no pasan, y la luz visible, de cientos de terahercios, sí.

## Ejercicios

**1 ★.** Un láser de $5$ mW tiene un haz de $2$ mm de diámetro. (a) ¿Cuál es su intensidad? (b) ¿Qué amplitud tienen $\mathbf E$ y $\mathbf B$? Compara con la luz del sol.

<details>
<summary>Pista 1</summary>

$I=P/(\pi r^2)$ y $E_0=\sqrt{2I/(c\varepsilon_0)}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $I=\frac{0.005}{\pi(10^{-3})^2}\approx1590$ W/m², un poco más que el sol (por eso no se mira un láser directo: el ojo lo enfoca en un punto). (b) $E_0\approx1100$ V/m y
$B_0\approx3.7\ \mu$T.

</details>

**2 ★ (tipo tarea: tres polarizadores).** Luz no polarizada de intensidad $I_0$ pasa por dos polarizadores cruzados ($0°$ y $90°$). (a) ¿Cuánta sale? (b) Se mete un tercero
a $45°$ en medio. ¿Cuánta sale ahora? (c) ¿Cómo puede ser que agregar un filtro deje pasar más luz?

<details>
<summary>Pista 1</summary>

El primero deja $\frac{I_0}2$. Después, aplica Malus con el ángulo entre cada polarizador y el anterior.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{I_0}2\cos^290°=0$. (b) $\frac{I_0}2\cdot\cos^245°\cdot\cos^245°=\frac{I_0}8$. (c) Cada polarizador no "bloquea" sino que **proyecta**. El del medio cambia la dirección de la polarización a
$45°$, y esa luz ya tiene componente sobre el eje de $90°$. Dos proyecciones a $45°$ seguidas no son la proyección a $90°$.

</details>

**3 ★ · opcional** *(repite la sección 3).* Con un láser verde de $532$ nm, rendijas a $0.20$ mm y una pantalla a $1.5$ m, ¿cada cuánto salen las franjas? ¿Y con el láser rojo de
$650$ nm?

<details>
<summary>Solución completa</summary>

Verde: $\Delta y=\frac{532\times10^{-9}\cdot1.5}{0.2\times10^{-3}}\approx4.0$ mm. Rojo: $4.9$ mm. El rojo, de mayor longitud de onda, abre más las franjas.

</details>

**4 ★★.** (a) ¿A qué ángulo de incidencia (desde la normal) la luz reflejada en un lago queda totalmente polarizada? ($n_{\text{agua}}=1.33$.) (b) ¿En qué dirección oscila su $\mathbf E$?
(c) ¿Por qué el eje de unas gafas polarizadas va vertical?

<details>
<summary>Solución completa</summary>

(a) $\theta_B=\arctan1.33\approx53°$, es decir, con el sol a unos $37°$ sobre el horizonte. (b) Horizontal, paralela a la superficie del lago. (c) Con el eje vertical, el
polarizador elimina esa componente horizontal y quita el reflejo, mientras deja pasar la mitad de la luz no polarizada del paisaje.

</details>

**5 ★★.** Una onda tiene $E_x=E_0\cos(kz-\omega t)$ y $E_y=E_0\sin(kz-\omega t)$. (a) ¿Qué polarización tiene? (b) En $z=0$, dibuja la punta de $\mathbf E$ en $\omega t=0,\ \frac\pi2,\ \pi$
(con $x$ a la derecha y $y$ hacia arriba). ¿Gira como las agujas del reloj o al revés? (c) ¿Qué fracción pasa por un polarizador a $30°$?

<details>
<summary>Pista 1</summary>

$\sin\alpha=\cos(\alpha-\frac\pi2)$: el desfase es $\delta=-\frac\pi2$. En $z=0$, $E_x=E_0\cos\omega t$ y $E_y=-E_0\sin\omega t$.

</details>

<details>
<summary>Solución completa</summary>

(a) Circular (amplitudes iguales y $\delta=-\frac\pi2$). (b) $(E_0,0)$, $(0,-E_0)$, $(-E_0,0)$: gira como las agujas del reloj. (c) La mitad, en cualquier ángulo: la circular tiene
igual intensidad en todas las direcciones.

</details>

**6 ★★ (tipo tarea: el CD como red de difracción).** Las pistas de un CD están separadas $1.6\ \mu$m. Con un láser de $650$ nm reflejado en él, (a) ¿a qué ángulos salen los
órdenes $1$ y $2$? (b) ¿Hay orden $3$? (c) Un DVD tiene pistas a $0.74\ \mu$m. ¿Cuántos órdenes da?

<details>
<summary>Solución completa</summary>

(a) $\sin\theta_1=\frac{0.65}{1.6}=0.406$, $\theta_1\approx24°$; $\sin\theta_2=0.81$, $\theta_2\approx54°$. (b) $\sin\theta_3=1.22>1$: no existe. (c) $\sin\theta_1=0.88$, $\theta_1\approx61°$; el orden $2$ ya no cabe.
Solo uno a cada lado.

</details>

**7 ★★.** Para $N=4$ rendijas, (a) halla los valores de $\varphi$ entre $0$ y $2\pi$ donde la intensidad es cero. (b) Dibuja los cuatro fasores en cada caso y explica por qué
suman cero. (c) ¿Cuánto vale la intensidad en $\varphi=\pi$?

<details>
<summary>Pista 1</summary>

Ceros donde $\sin(N\varphi/2)=0$ pero $\sin(\varphi/2)\ne0$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\varphi=\frac\pi2,\ \pi,\ \frac{3\pi}2$. (b) Con $\frac\pi2$ los fasores apuntan a $0°,90°,180°,270°$: un cuadrado cerrado. Con $\pi$, se cancelan de a pares. (c) Cero: es uno de los ceros. Los
máximos secundarios están cerca de $\varphi=\frac{3\pi}4$ y $\frac{5\pi}4$.

</details>

**8 ★★.** (a) Calcula la longitud de coherencia de una lámpara de sodio ($\lambda=589$ nm, $\Delta\lambda\approx0.6$ nm). (b) Con Young a $d=0.25$ mm y $L=2$ m, ¿hasta qué orden de franja se
ven antes de que se laven? (c) Haz lo mismo con luz blanca.

<details>
<summary>Pista 1</summary>

La franja de orden $m$ tiene diferencia de camino $m\lambda$. Se lavan cuando $m\lambda\sim\ell_c$, es decir, $m\sim\lambda/\Delta\lambda$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\ell_c\approx\frac{589^2}{0.6}$ nm $\approx0.58$ mm. (b) $m\sim\frac{589}{0.6}\approx1000$: cientos de franjas visibles, el patrón entero de la pantalla. (c) $m\sim\frac{550}{300}\approx2$: solo un par
de franjas de colores, como en la figura.

</details>

**9 ★★ (para profundizar).** Un coaxial tiene $L'=250$ nH/m y $C'=100$ pF/m. (a) Halla $Z_0$ y $v$ (como fracción de $c$). (b) Se manda un pulso corto por $10$ m de cable
abierto al final. ¿Cuándo vuelve el eco y con qué signo? (c) ¿Y si se termina en $50\ \Omega$?

<details>
<summary>Solución completa</summary>

(a) $Z_0=\sqrt{250\times10^{-9}/100\times10^{-12}}=50\ \Omega$ y $v=\frac1{\sqrt{L'C'}}=2\times10^8$ m/s $\approx0.67c$. (b) Ida y vuelta, $20$ m, en $100$ ns; abierta, $r=+1$: el eco vuelve derecho y
del mismo tamaño. (c) Sin eco. Así se buscan fallas en cables enterrados: se mide cuánto tarda el eco.

</details>

**10 ★★★.** Deduce de las dos ecuaciones de la línea de transmisión la ecuación de onda para $I$, y muestra que para una onda viajera $V=f(x-vt)$ la corriente es
$I=V/Z_0$. ¿Qué cambia para una onda que viaja hacia la izquierda?

<details>
<summary>Pista 1</summary>

Deriva la primera respecto a $t$ y la segunda respecto a $x$. Para la segunda parte, mete $V=f(x-vt)$ en $\partial_xV=-L'\partial_tI$ e integra.

</details>

<details>
<summary>Solución completa</summary>

$\partial_x^2I=-C'\partial_x\partial_tV=-C'\partial_t(-L'\partial_tI)=L'C'\partial_t^2I$. Con $V=f(x-vt)$: $f'=-L'\partial_tI$, así que $I=\frac{f}{L'v}=\frac{f}{\sqrt{L'/C'}}=\frac V{Z_0}$. Para $f(x+vt)$ sale
$I=-V/Z_0$: la corriente cambia de signo. Por eso, en una carga, la condición $V/I=Z_L$ obliga a una reflejada con $r=\frac{Z_L-Z_0}{Z_L+Z_0}$.

</details>

**11 ★★★ (para profundizar).** (a) Calcula la profundidad de penetración del cobre a $50$ kHz y a $5$ GHz. (b) Para la guía WR-90, ¿cuál es la velocidad de grupo a $10$ GHz?
(c) ¿Por qué una cuchara metálica dentro del microondas puede hacer chispas pero el vidrio de la puerta no deja salir las ondas?

<details>
<summary>Pista 1</summary>

$v_g=\frac{d\omega}{dk}=c\sqrt{1-(f_c/f)^2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\delta\propto1/\sqrt f$: $0.29$ mm y $0.92\ \mu$m. (b) $v_g=c\sqrt{1-(6.56/10)^2}\approx0.75c$. (c) La cuchara es un conductor con puntas donde se acumula carga y el campo se
intensifica; la rejilla de la puerta tiene agujeros muy por debajo del corte.

</details>

## Errores comunes

- **Pensar que la luz no polarizada no tiene $\mathbf E$.** Tiene, pero su dirección cambia al azar; en promedio pasa la mitad por un polarizador.
- **Creer que un polarizador "filtra" sin cambiar la luz.** La luz que sale queda polarizada en su eje, sea cual sea la que entró. Por eso el tercer polarizador del
  ejercicio 2 deja pasar luz.
- **Usar $\Delta y=\lambda L/d$ para ángulos grandes.** Solo vale si $\sin\theta\approx\tan\theta\approx y/L$; en general se usa $d\sin\theta=m\lambda$.
- **Decir que en una franja brillante de Young hay el doble de intensidad.** Hay cuatro veces la de una rendija; el promedio sí es el doble.
- **Esperar franjas con cualquier luz.** Hace falta coherencia: una fuente de espectro angosto (o un filtro) y la misma onda en las dos rendijas.
- **Confundir impedancia de una línea con su resistencia.** $Z_0=\sqrt{L'/C'}$ no disipa energía: dice cuánta corriente acompaña a un voltaje en una onda viajera.

## Quiz

```{quiz} U10 · Ondas electromagnéticas
? Luz no polarizada de $100$ W/m² pasa por un polarizador y luego por otro a $60°$ del primero. ¿Qué intensidad sale, en W/m²?
= 12.5 ~ 2%
> $50\cos^260°=50\cdot\frac14$.

? $E_x=E_0\cos(kz-\omega t)$ y $E_y=\frac{E_0}2\cos(kz-\omega t)$. La polarización es:
- [x] lineal
- [ ] elíptica :: Sin desfase, la punta va sobre una recta aunque las amplitudes sean distintas.
- [ ] circular :: Para circular hace falta desfase de $90°$ y amplitudes iguales.
> $\delta=0$: recta con pendiente $\frac12$.

? En Young, si se juntan las rendijas a la mitad de la separación, las franjas en la pantalla quedan:
- [x] el doble de separadas
- [ ] a la mitad de separación :: $\Delta y=\lambda L/d$ crece si $d$ baja.
- [ ] igual :: Dependen de $d$.
> $\Delta y\propto1/d$.

? Con $N=6$ rendijas, ¿cuántos ceros hay entre dos máximos principales seguidos?
= 5 ~ 0%
> $N-1$ ceros.

? ¿Por qué la luz del sol casi no da franjas de Young sin preparación?
- [x] su espectro es muy ancho y su longitud de coherencia es de un micrómetro
- [ ] porque no es una onda :: Sí lo es.
- [ ] porque es demasiado intensa :: La intensidad no importa para la interferencia.
> $\ell_c\approx\lambda^2/\Delta\lambda\approx1\ \mu$m.

? ¿Qué fracción de la luz refleja una cara de vidrio ($n=1.5$) en incidencia normal, en %?
= 4 ~ 3%
> $\big(\frac{0.5}{2.5}\big)^2=0.04$.
```

## Tarjetas de repaso

<details>
<summary>Onda EM plana</summary>

$\mathbf E\perp\mathbf B\perp\mathbf k$, $B=E/c$, $\langle S\rangle=\frac12c\varepsilon_0E_0^2$, $Z_0=377\ \Omega$. Esférica: amplitud $\propto1/r$, intensidad $\propto1/r^2$. Reflexión normal: $r=\frac{n_1-n_2}{n_1+n_2}$, vidrio $4\,\%$.

</details>

<details>
<summary>Polarización</summary>

$E_x=E_{0x}\cos(kz-\omega t)$, $E_y=E_{0y}\cos(kz-\omega t+\delta)$. $\delta=0,\pi$: lineal. $\delta=\pm\frac\pi2$ y amplitudes iguales: circular. Otro: elíptica. Malus: $I=I_0\cos^2\theta$. No polarizada: pasa $\frac12$.
Brewster: $\tan\theta_B=n_2/n_1$.

</details>

<details>
<summary>Young</summary>

$\varphi=\frac{2\pi}\lambda d\sin\theta$, $I=4I_1\cos^2\frac\varphi2$. Brillantes en $d\sin\theta=m\lambda$. Ángulos pequeños: $\Delta y=\frac{\lambda L}d$.

</details>

<details>
<summary>N rendijas</summary>

$I=I_1\Big(\frac{\sin(N\varphi/2)}{\sin(\varphi/2)}\Big)^2$. Máximos de $N^2I_1$ en $d\sin\theta=m\lambda$, $N-1$ ceros entre ellos, ancho $\propto\frac1N$. Envolvente de una rendija de ancho $a$: $\big(\frac{\sin\beta}\beta\big)^2$.

</details>

<details>
<summary>Coherencia y profundización</summary>

$\ell_c\approx\lambda^2/\Delta\lambda$: sol $\sim1\ \mu$m, láser $\gtrsim0.4$ mm. Línea: $v=\frac1{\sqrt{L'C'}}$, $Z_0=\sqrt{L'/C'}$, $r=\frac{Z_L-Z_0}{Z_L+Z_0}$. Conductor: $\delta=\sqrt{2/(\mu_0\sigma\omega)}$. Guía: $f_c=\frac c{2a}$.

</details>

## Para leer más

- **Alonso-Finn**, vol. 2: los capítulos de **ondas electromagnéticas** (energía, polarización, reflexión) y de **interferencia** y **difracción** (dos fuentes, varias
  fuentes, redes).
- **Apostol**, vol. 2: las proyecciones ortogonales y sus matrices (los polarizadores de la sección 2); **Stewart**: la suma de una serie geométrica finita (la de las $N$ rendijas).
- Otras lecturas estándar: Hecht, *Óptica*, los capítulos de polarización, interferencia y coherencia; Griffiths, *Introducción a la electrodinámica*, el
  capítulo de ondas electromagnéticas (conductores y guías de onda); Crawford, *Ondas* (Berkeley vol. 3), los capítulos de polarización e interferencia.
