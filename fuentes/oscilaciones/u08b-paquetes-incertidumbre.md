# U08B · Transformada de Fourier, paquetes de onda e incertidumbre

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U08A](u08a-series-fourier.ipynb) (serie exponencial y tren de pulsos), [U07](u07-limite-continuo.ipynb) (velocidad de
grupo), el ancho de la resonancia de la [U02](u02-forzado-resonancia.ipynb) y la fórmula de Euler ([P1](p1-complejos-fasores.ipynb)).
**Al terminar podrás:** explicar las pulsaciones y la modulación de amplitud como sumas de frecuencias, pasar de la serie de Fourier a la transformada, calcular la
transformada de un pulso rectangular y de uno gaussiano, usar las relaciones $\Delta\omega\,\Delta t\sim1$ y $\Delta k\,\Delta x\sim1$ para estimar, analizar una señal con la
FFT de NumPy (frecuencias, resolución y aliasing) y conectar todo con la incertidumbre cuántica.

## La idea · 🟢 NÚCLEO

Un diapasón que vibra para siempre tiene **una** frecuencia. Un aplauso, que dura unos milisegundos, tiene **todas**: no suena a ninguna nota. Entre esos dos extremos
está todo lo interesante. Una señal que dura un tiempo $\Delta t$ está hecha de frecuencias que ocupan una banda de ancho

$$
\Delta\omega\,\Delta t\sim1 .
$$

No hace falta física cuántica para esto: es una propiedad de cualquier onda, y sale de Fourier. En la U08A una señal **periódica** era una suma de armónicos
separados. Una señal que **no se repite** (un pulso, una nota que empieza y termina) también se puede descomponer en frecuencias, pero ahora ocupan un rango
continuo: la serie se vuelve una integral, la **transformada de Fourier**. Con ella se entiende por qué un pulso corto necesita una banda ancha, por qué una
resonancia angosta tarda en apagarse y cómo un computador saca el espectro de una grabación.

## 1. Pulsaciones y modulación · 🟢 NÚCLEO

La señal más sencilla que "empieza y termina" es la suma de dos frecuencias cercanas. Con la identidad de suma a producto:

$$
\cos\omega_1t+\cos\omega_2t=2\cos\Big(\frac{\Delta\omega}2t\Big)\cos(\bar\omega t),\qquad \bar\omega=\frac{\omega_1+\omega_2}2,\quad\Delta\omega=\omega_1-\omega_2 .
$$

Se oye una nota de frecuencia $\bar\omega$ cuyo volumen sube y baja: son las **pulsaciones** de la [U03](u03-acoplados-modos.ipynb), ahora en sonido. El volumen depende
de $|\cos\frac{\Delta\omega}2t|$, que se repite con frecuencia $f_{\text{puls}}=|f_1-f_2|$. Así se afina una guitarra de oído: dos cuerdas a $440$ y $442$ Hz dan $2$ pulsaciones
por segundo, y se gira la clavija hasta que desaparecen.

Ya aquí aparece la relación inversa. Cada "paquete" entre dos silencios dura $\Delta t=\frac{2\pi}{|\Delta\omega|}$, así que $\Delta\omega\,\Delta t=2\pi$: mientras más cercanas las
frecuencias, más largos los paquetes. Y para **distinguir** dos frecuencias que difieren en $\Delta f$ hay que escuchar al menos una pulsación, un tiempo $\sim1/\Delta f$.

**Modulación de amplitud (AM).** Una emisora de radio AM transmite una onda **portadora** $\cos\omega_ct$ cuya amplitud sigue al sonido. Con un tono de audio $\omega_m$:

$$
(1+m\cos\omega_mt)\cos\omega_ct=\cos\omega_ct+\frac m2\cos(\omega_c+\omega_m)t+\frac m2\cos(\omega_c-\omega_m)t .
$$

Es la portadora más dos **bandas laterales** en $\omega_c\pm\omega_m$: es la cuenta de las pulsaciones al revés. Si el audio llega hasta $f_m$, la emisora ocupa una banda de
ancho $2f_m$ alrededor de su portadora. Por eso las emisoras de AM se reparten el dial cada pocos kilohercios: el sonido que transmiten tiene que caber en esa
banda (ejercicio 2).

## 2. De la serie a la transformada · 🟢 NÚCLEO

En la U08A, un tren de pulsos de duración $\tau$ que se repite cada $T$ tiene coeficientes exponenciales

$$
c_n=\frac{\tau}{T}\,\frac{\sin(n\omega\tau/2)}{n\omega\tau/2},\qquad\omega=\frac{2\pi}T .
$$

Deja $\tau$ fijo y alarga $T$, para que el pulso quede cada vez más solo. Las líneas del espectro, en $n\omega$, se **juntan** (están separadas $\frac{2\pi}T$) y se hacen más
**bajas** (por el $\frac1T$), pero la **envolvente** $\frac{\sin(\Omega\tau/2)}{\Omega\tau/2}$ no cambia. Cuando $T\to\infty$ hay un solo pulso y el espectro es la envolvente misma, una
función continua de la frecuencia. Se define

$$
F(\omega)=\lim_{T\to\infty}T\,c_n=\int_{-\infty}^{\infty}f(t)\,e^{-i\omega t}\,dt,
$$

y la suma $f=\sum c_ne^{in\omega t}=\frac1{2\pi}\sum F(n\omega)\,e^{in\omega t}\,\frac{2\pi}T$ es una suma de Riemann con paso $\frac{2\pi}T$, que se vuelve una integral:

$$
\boxed{\ F(\omega)=\int_{-\infty}^{\infty}f(t)\,e^{-i\omega t}\,dt,\qquad f(t)=\frac1{2\pi}\int_{-\infty}^{\infty}F(\omega)\,e^{i\omega t}\,d\omega\ }
$$

$F(\omega)$ es la **transformada de Fourier** de $f$ y dice cuánto de cada frecuencia hay en la señal. La segunda fórmula reconstruye la señal sumando todas las
frecuencias: es la serie de Fourier con infinitos armónicos infinitamente juntos. (Algunos libros ponen el $\frac1{2\pi}$ en la otra fórmula o lo reparten como $\frac1{\sqrt{2\pi}}$
en cada una; cambia la escala de $F$, no la física.)

**Pulso rectangular.** $f=1$ para $|t|<\frac\tau2$ y $0$ fuera:

$$
F(\omega)=\int_{-\tau/2}^{\tau/2}e^{-i\omega t}dt=\frac{2\sin(\omega\tau/2)}{\omega}=\tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2}.
$$

El lóbulo central llega a cero en $\omega=\pm\frac{2\pi}\tau$, es decir en $f=\pm\frac1\tau$. Un pulso de $1$ ms ocupa una banda de unos $1$ kHz; uno de $1\ \mu$s, de unos $1$ MHz.

**Pulso gaussiano.** $f=e^{-t^2/2\sigma_t^2}$, una campana de ancho $\sigma_t$. Completando el cuadrado en el exponente (ejercicio 9):

$$
F(\omega)=\sigma_t\sqrt{2\pi}\;e^{-\omega^2\sigma_t^2/2}.
$$

¡La transformada de una gaussiana es otra gaussiana!, con ancho $\sigma_\omega=\frac1{\sigma_t}$. El producto $\sigma_t\sigma_\omega=1$ no depende de cuánto dure el pulso.

> 🔗 **Conexión con Cálculo Vectorial y Probabilidad.** La constante $\sigma_t\sqrt{2\pi}$ sale de $\int_{-\infty}^\infty e^{-x^2}dx=\sqrt\pi$, que se calcula con coordenadas polares
> en el [ejemplo 5 de la U04 de Vectorial](../vectorial/u04-integrales-dobles.ipynb). La misma campana, normalizada, es la distribución normal de la
> [U06B de Probabilidad](../probabilidad/u06b-modelos-continuos.ipynb), y $\sigma$ es su desviación estándar.

**Dos propiedades que se usan todo el tiempo** (ejercicio 4):

- **Retraso:** $f(t-t_0)$ tiene transformada $e^{-i\omega t_0}F(\omega)$. Correr la señal en el tiempo no cambia $|F|$, solo las fases.
- **Modulación:** $f(t)\cos\omega_0t$ tiene transformada $\frac12[F(\omega-\omega_0)+F(\omega+\omega_0)]$. Multiplicar por una portadora **corre** el espectro hasta $\pm\omega_0$, como
  las bandas laterales de AM. Un **paquete** (una portadora con una envolvente que empieza y termina) tiene el espectro de su envolvente, centrado en $\omega_0$.

## Simulación: un paquete y su espectro

Una nota de frecuencia $f_0$ que dura un tiempo $\Delta t$ (el ancho de la envolvente a media altura). **Izquierda:** la señal. **Derecha:** $|F|$ normalizado, solo para
frecuencias positivas, con su ancho a media altura $\Delta f$ marcado. El título da el producto $\Delta t\,\Delta f$.

```{code-cell}
:tags: [hide-input]
def ancho_media_altura(x, y):
    i0 = np.argmax(y); m = y[i0] / 2
    i1 = i0
    while i1 > 0 and y[i1 - 1] >= m: i1 -= 1
    i2 = i0
    while i2 < len(y) - 1 and y[i2 + 1] >= m: i2 += 1
    return x[i2] - x[i1]

def dibujar_paquete(forma="gaussiano", duracion=10.0, f0=440.0):
    tau = duracion / 1000                                  # en segundos
    t = np.linspace(-0.08, 0.08, 16000)
    if forma == "gaussiano":
        s = tau / (2 * np.sqrt(2 * np.log(2)))             # σ con ancho a media altura = duración
        env = np.exp(-t**2 / (2 * s**2))
        E = lambda f: s * np.sqrt(2 * np.pi) * np.exp(-(2 * np.pi * f * s)**2 / 2)
    else:
        env = (np.abs(t) < tau / 2).astype(float)
        E = lambda f: tau * np.sinc(f * tau)               # np.sinc(x) = sin(πx)/(πx)
    f = np.linspace(0, 8000, 16000)
    F = np.abs(E(f - f0) + E(f + f0)) / 2
    F /= F.max()
    df = ancho_media_altura(f, F)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.4))
    a1.plot(t * 1000, env * np.cos(2 * np.pi * f0 * t), color="C0", lw=0.9)
    a1.plot(t * 1000, env, color="C3", lw=1.2, ls="--", label="envolvente")
    lim = max(2 * duracion, 5)
    a1.set_xlim(-lim, lim); a1.set_ylim(-1.15, 1.25)
    a1.set_xlabel("tiempo t (ms)"); a1.set_ylabel("señal")
    a1.set_title(f"{forma}: dura Δt = {duracion:.1f} ms, unas {f0 * tau:.1f} oscilaciones", fontsize=10)
    a1.legend(fontsize=8, loc="upper right")
    a2.plot(f, F, color="C0", lw=1.5)
    a2.axhline(0.5, color="0.6", ls=":", lw=1)
    a2.axvline(f0, color="C3", ls="--", lw=1, label=f"f₀ = {f0:.0f} Hz")
    a2.set_xlim(0, min(8000, f0 + 5 / tau)); a2.set_ylim(0, 1.08)
    a2.set_xlabel("frecuencia f (Hz)"); a2.set_ylabel("|F| normalizado")
    a2.set_title(f"Δf = {df:.0f} Hz   →   Δt · Δf = {tau * df:.2f}", fontsize=10)
    a2.legend(fontsize=8, loc="upper right")
    plt.tight_layout(); plt.show()

dibujar_paquete()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_paquete, forma=Dropdown(options=["gaussiano", "rectangular"], value="gaussiano", description="forma"),
         duracion=FloatSlider(min=1, max=40, step=0.5, value=10, description="Δt (ms)"),
         f0=FloatSlider(min=100, max=1000, step=10, value=440, description="f₀ (Hz)"));
```

**Para explorar:**

1. Con la gaussiana, mueve la duración de $40$ ms a $2$ ms. El espectro se ensancha en la misma proporción y el producto $\Delta t\,\Delta f$ se queda en $0.88$.
2. Cambia a rectangular: aparecen lóbulos laterales (la sinc) y el producto sube a $\approx1.2$. El número exacto depende de la forma y de cómo se mida el ancho,
   pero siempre es de **orden uno** y no depende de la duración.
3. Pon $\Delta t=2$ ms con $f_0=440$ Hz: menos de una oscilación. El espectro se vuelve una loma de unos $440$ Hz de ancho, tan ancha como la frecuencia misma, y
   con la forma rectangular hasta el pico se corre a unos $520$ Hz. Así suena un "clic", sin nota definida.
4. Deja $\Delta t$ fijo y cambia $f_0$: el espectro se corre pero su ancho no cambia. El ancho lo pone la envolvente, no la portadora.

## 3. Paquetes de onda y la relación $\Delta\omega\,\Delta t\sim1$ · 🟢 NÚCLEO

Todo lo anterior cabe en una regla de estimación:

$$
\boxed{\ \Delta\omega\,\Delta t\sim1\qquad\text{y, en el espacio,}\qquad\Delta k\,\Delta x\sim1\ }
$$

Una señal que dura $\Delta t$ ocupa una banda $\Delta\omega\sim1/\Delta t$ (en hercios, $\Delta f\sim\frac1{2\pi\Delta t}$, o $\sim\frac1{\Delta t}$ si se mide de cero a cero). Y un paquete de onda de
largo $\Delta x$ está hecho de números de onda en un rango $\Delta k\sim1/\Delta x$: solo una onda infinita tiene un $k$ (una longitud de onda) bien definido. El "$\sim$" quiere
decir **orden de magnitud**: el número exacto depende de la forma y de la definición de ancho. Con las desviaciones estándar de la gaussiana, $\sigma_t\sigma_\omega=1$ es
el valor **mínimo** posible; cualquier otra forma da más.

Una consecuencia útil: si un pulso tiene $N$ oscilaciones de la portadora, dura $\Delta t\approx N/f_0$ y su banda relativa es $\frac{\Delta f}{f_0}\sim\frac1N$. Un pulso de una sola
oscilación tiene una banda tan ancha como su propia frecuencia.

**Ejemplos.**

- **Música.** Para que una nota se oiga afinada tiene que durar varias oscilaciones. Un la de $440$ Hz de $20$ ms tiene unas $9$ oscilaciones y una banda del
  $10\,\%$ (ejercicio 5).
- **Láseres de pulsos ultracortos.** Un pulso de $10$ fs $=10^{-14}$ s tiene $\Delta f\sim10^{14}$ Hz, del orden de la frecuencia misma de la luz infrarroja
  ($\approx4\times10^{14}$ Hz): un pulso tan corto no puede ser de un solo color.
- **Comunicaciones.** Un canal de ancho de banda $B$ solo deja pasar pulsos de duración $\gtrsim1/B$, así que limita cuántos pulsos (bits) por segundo caben.

**La resonancia de la U02 es el mismo fenómeno.** Un oscilador con amortiguamiento $\gamma$ guarda su energía un tiempo $\tau=1/\gamma$, y su curva de potencia tiene ancho
$\Delta\omega=\gamma$. Entonces $\Delta\omega\,\tau=1$ **exactamente**: una resonancia angosta (de $Q$ grande) "suena" mucho tiempo cuando se la golpea, y una que se apaga rápido
responde a una banda ancha. La curva de resonancia es, en el fondo, el espectro de la oscilación libre que decae.

> 🧪 **Esto lo mediste en el Lab 11 (circuito RLC en serie: resonancia).** Con $f_0\approx82.5$ kHz y $Q\approx4.75$, el ancho a media potencia es
> $\Delta f=f_0/Q\approx17$ kHz. La relación de esta sección dice entonces que la energía del circuito, dejado solo, cae a $1/e$ en $\tau=\frac1{2\pi\Delta f}\approx9\ \mu$s, menos de un
> período de la oscilación. Lo que midieron en el barrido de frecuencia (el ancho de la curva) y lo que habrían visto con una excitación de golpe (lo rápido que
> se apaga) son la misma información, conectada por Fourier.

**Dispersión** (🔵 PROFUNDIZACIÓN). En un medio dispersivo cada componente de un paquete viaja con su propia velocidad de fase. Un paquete muy corto tiene un $\Delta k$
grande, sus componentes se desfasan más rápido y el paquete **se ensancha** al viajar, como en la simulación de la [U07](u07-limite-continuo.ipynb). Por eso los pulsos
de luz en una fibra óptica se ensanchan y hay que espaciarlos.

## 4. La transformada en el computador: la FFT · 🟢 NÚCLEO

Una grabación no es una función continua: son $N$ **muestras** tomadas $f_s$ veces por segundo durante $T=N/f_s$ segundos. La versión discreta de la transformada se calcula con
la **FFT** (transformada rápida de Fourier), un algoritmo que la hace en un instante aunque haya millones de muestras. En NumPy:

- `np.fft.rfft(x)` da $N/2+1$ números complejos, uno por frecuencia.
- `np.fft.rfftfreq(N, 1/fs)` da esas frecuencias en hercios: $0,\frac1T,\frac2T,\dots,\frac{f_s}2$.
- `2*np.abs(X)/N` da la amplitud de cada componente (para una senoidal que cae justo en una de esas frecuencias).

Dos números mandan sobre lo que se puede ver:

- **Resolución:** las frecuencias están separadas $\Delta f=\frac1T$. Dos tonos más cercanos que eso no se distinguen. Es $\Delta f\,\Delta t\sim1$ otra vez, con $\Delta t=T$ la
  duración de la grabación: para separar frecuencias cercanas hay que **grabar más tiempo**, no muestrear más rápido.
- **Frecuencia máxima (Nyquist):** con $f_s$ muestras por segundo solo se ven frecuencias hasta $\frac{f_s}2$. Una componente más alta no desaparece: aparece **disfrazada**
  de una frecuencia baja (aliasing). Por eso el audio digital usa $f_s=44.1$ kHz: el oído llega a unos $20$ kHz y hace falta más del doble.

**Ejemplo: el espectro de una cuerda de guitarra.** El código sintetiza la cuerda de la ($110$ Hz) pulsada a un cuarto de su largo, con las amplitudes de la
[U08A](u08a-series-fourier.ipynb), un decaimiento y algo de ruido, y le saca el espectro con la FFT. Está a la vista para que lo copies y lo uses con tus propias
grabaciones.

```{code-cell}
fs = 8000                                   # muestras por segundo
T = 1.0                                     # duración de la grabación (s)
t = np.arange(0, T, 1 / fs)
n = np.arange(1, 16)
An = np.sin(n * np.pi / 4) / n**2           # cuerda pulsada en L/4 (U08A)
rng = np.random.default_rng(1)
senal = (An[:, None] * np.cos(2 * np.pi * n[:, None] * 110.0 * t)).sum(0) * np.exp(-t / 0.6)
senal += 0.02 * rng.standard_normal(t.size)

X = np.fft.rfft(senal)                      # transformada discreta
f = np.fft.rfftfreq(t.size, 1 / fs)         # frecuencias en Hz (separadas 1/T = 1 Hz)
amplitud = 2 * np.abs(X) / t.size

fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.2))
a1.plot(t * 1000, senal, lw=0.8); a1.set_xlim(0, 60)
a1.set_xlabel("tiempo (ms)"); a1.set_ylabel("señal"); a1.set_title("los primeros 60 ms de la grabación", fontsize=10)
a2.plot(f, amplitud, lw=1)
a2.set_xlim(0, 1200); a2.set_xticks(np.arange(0, 1201, 110))
a2.set_xlabel("frecuencia (Hz)"); a2.set_ylabel("amplitud")
a2.set_title("espectro: picos en múltiplos de 110 Hz, sin 440 ni 880", fontsize=10)
plt.tight_layout(); plt.show()
```

Los picos caen en $110$, $220$, $330$, $550$… y faltan $440$ y $880$ Hz: la FFT "oye" que la cuerda se pulsó en $L/4$. Con una grabación de tu celular (por ejemplo, un
archivo WAV leído con `scipy.io.wavfile.read`) el código es el mismo.

**Aliasing.** Abajo, un coseno de $900$ Hz muestreado a $1000$ Hz. Las muestras (los puntos) caen exactamente sobre un coseno de $100$ Hz: con esas muestras no hay
manera de saber cuál de los dos era. En general, una frecuencia $f$ aparece como $|f-kf_s|$ para el entero $k$ que la deje entre $0$ y $\frac{f_s}2$.

```{code-cell}
:tags: [hide-input]
tc = np.linspace(0, 0.01, 4000)
tk = np.arange(0, 0.01 + 1e-9, 1 / 1000)
fig, ax = plt.subplots(figsize=(10, 3.6))
ax.plot(tc * 1000, np.cos(2 * np.pi * 900 * tc), color="0.6", lw=1, label="señal real: 900 Hz")
ax.plot(tc * 1000, np.cos(2 * np.pi * 100 * tc), color="C3", lw=1.6, ls="--", label="lo que parece: 100 Hz")
ax.plot(tk * 1000, np.cos(2 * np.pi * 900 * tk), "o", color="C0", ms=7, label="muestras a 1000 Hz")
ax.set_xlabel("tiempo (ms)"); ax.set_ylabel("señal"); ax.set_ylim(-1.2, 1.5)
ax.set_title("aliasing: con f_s = 1000 Hz, 900 Hz se disfraza de 100 Hz", fontsize=10)
ax.legend(fontsize=8, loc="upper right", ncol=3); plt.tight_layout(); plt.show()
```

## Simulación: cuánto hay que grabar para separar dos tonos

Dos tonos, uno en $440$ Hz y otro un poco más arriba, grabados durante un tiempo $T$ a $4000$ muestras por segundo. **Los puntos** son las frecuencias que da la FFT
(separadas $1/T$). **La línea** es la misma FFT con la grabación rellenada con ceros, que dibuja la forma del pico entre los puntos pero no mejora la resolución.

```{code-cell}
:tags: [hide-input]
def dibujar_resolucion(T=0.2, f2=445.0):
    fs = 4000
    t = np.arange(0, T, 1 / fs); N = t.size
    s = np.cos(2 * np.pi * 440 * t) + 0.7 * np.cos(2 * np.pi * f2 * t)
    f = np.fft.rfftfreq(N, 1 / fs); A = 2 * np.abs(np.fft.rfft(s)) / N
    fz = np.fft.rfftfreq(32 * N, 1 / fs); Az = 2 * np.abs(np.fft.rfft(s, n=32 * N)) / N
    fig, ax = plt.subplots(figsize=(11, 4.4))
    ax.plot(fz, Az, color="C0", lw=1.3, label="FFT rellenada con ceros")
    ax.plot(f, A, "o", color="C1", ms=6, label=f"frecuencias de la FFT (cada {1 / T:.1f} Hz)")
    for fx in (440, f2):
        ax.axvline(fx, color="C3", ls="--", lw=1)
    ax.set_xlim(400, 490); ax.set_ylim(0, 1.25)
    ax.set_xlabel("frecuencia (Hz)"); ax.set_ylabel("amplitud")
    separa = "se distinguen" if f2 - 440 > 1.5 / T else ("apenas" if f2 - 440 > 0.9 / T else "no se distinguen")
    ax.set_title(f"grabación de {T * 1000:.0f} ms: resolución 1/T = {1 / T:.1f} Hz; tonos a {f2 - 440:.1f} Hz → {separa}",
                 fontsize=10)
    ax.legend(fontsize=8, loc="upper right"); plt.tight_layout(); plt.show()

dibujar_resolucion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_resolucion, T=FloatSlider(min=0.02, max=1.0, step=0.01, value=0.2, description="T (s)"),
         f2=FloatSlider(min=441, max=480, step=0.5, value=445, description="f₂ (Hz)"));
```

**Para explorar:**

1. Con $f_2=445$ Hz baja $T$ a $0.1$ s: los dos picos se funden en uno ancho. Súbelo a $0.4$ s: se separan. El límite está cerca de $T\sim1/(f_2-440)$.
2. Pon $f_2=441$ Hz: hace falta grabar casi un segundo entero para verlos separados. Es lo mismo que en la sección 1: para distinguir frecuencias que difieren en
   $1$ Hz hay que oír al menos una pulsación, que dura $1$ s.
3. Fíjate en que la línea (con ceros) tiene picos con lóbulos a los lados: es la sinc de un pulso rectangular, porque cortar la grabación es multiplicar la
   señal por una ventana rectangular de duración $T$.

## 5. La incertidumbre cuántica · 🔵 PROFUNDIZACIÓN

En mecánica cuántica una partícula se describe con una onda, y las relaciones de de Broglie y Einstein convierten número de onda en momento y frecuencia en
energía:

$$
p=\hbar k,\qquad E=\hbar\omega,\qquad\hbar\approx1.055\times10^{-34}\ \text{J·s}.
$$

Una partícula **localizada** en una región $\Delta x$ es un paquete de onda, y por Fourier necesita un rango $\Delta k\gtrsim1/\Delta x$, o sea un rango de momentos
$\Delta p=\hbar\Delta k$. Con las desviaciones estándar de la **probabilidad** $|\psi|^2$ (no de la amplitud $\psi$, por eso aparece un $\frac12$) el mínimo lo da la gaussiana:

$$
\Delta x\,\Delta p\ge\frac\hbar2 .
$$

Ese $\frac12$ sale de la sección 2: si la amplitud tiene anchos $\sigma_x$ y $\sigma_k=1/\sigma_x$, al elevar al cuadrado las dos campanas se angostan en $\sqrt2$ y el producto
queda $\frac{\sigma_x}{\sqrt2}\cdot\frac{\sigma_k}{\sqrt2}=\frac12$.

Lo nuevo de la cuántica **no** es la relación entre anchos, que tiene cualquier onda, sino que la materia sea una onda: entonces la relación limita lo que se puede
saber a la vez de la posición y el momento. Del mismo modo, un átomo excitado que vive un tiempo $\tau$ emite luz con un ancho de frecuencias $\Delta\omega\sim1/\tau$: es la
resonancia de la sección 3, con el átomo como oscilador.

## Ejercicios

**1 ★.** Dos cuerdas suenan a $440$ y $443.5$ Hz. ¿Cuántas pulsaciones por segundo se oyen? ¿Cuál es la frecuencia de la nota que se oye?

<details>
<summary>Solución completa</summary>

$3.5$ pulsaciones por segundo, con una nota de $\bar f=441.75$ Hz.

</details>

**2 ★.** Una emisora de AM tiene su portadora en $1000$ kHz y transmite audio hasta $5$ kHz. (a) ¿Qué rango de frecuencias ocupa? (b) Si las emisoras se reparten
el dial cada $10$ kHz, ¿por qué el audio de AM no puede tener la calidad de un CD (hasta $20$ kHz)?

<details>
<summary>Solución completa</summary>

(a) De $995$ a $1005$ kHz: las bandas laterales en $1000\pm f_m$ con $f_m\le5$ kHz. (b) Un audio hasta $20$ kHz ocuparía $40$ kHz de dial y se pisaría con tres emisoras
vecinas a cada lado.

</details>

**3 ★ ⏭️** *(repite la sección 2).* Calcula la transformada de un pulso rectangular de altura $V_0$ que va de $t=0$ a $t=\tau$ (no centrado). ¿En qué se diferencia $|F|$ del
pulso centrado?

<details>
<summary>Pista 1</summary>

Es el pulso centrado retrasado $\frac\tau2$: usa la propiedad de retraso.

</details>

<details>
<summary>Solución completa</summary>

$F=V_0\tau\,e^{-i\omega\tau/2}\frac{\sin(\omega\tau/2)}{\omega\tau/2}$. El módulo es el mismo; solo cambia la fase.

</details>

**4 ★★.** Demuestra las dos propiedades de la sección 2: (a) $f(t-t_0)\to e^{-i\omega t_0}F(\omega)$; (b) $f(t)\cos\omega_0t\to\frac12[F(\omega-\omega_0)+F(\omega+\omega_0)]$.

<details>
<summary>Pista 1</summary>

(a) Cambia de variable $u=t-t_0$ en la integral. (b) Escribe $\cos\omega_0t=\frac12(e^{i\omega_0t}+e^{-i\omega_0t})$ y junta cada exponencial con $e^{-i\omega t}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\int f(t-t_0)e^{-i\omega t}dt=\int f(u)e^{-i\omega(u+t_0)}du=e^{-i\omega t_0}F(\omega)$. (b) $\frac12\int f\,e^{-i(\omega-\omega_0)t}dt+\frac12\int f\,e^{-i(\omega+\omega_0)t}dt=\frac12F(\omega-\omega_0)+\frac12F(\omega+\omega_0)$.

</details>

**5 ★★.** Un la de $440$ Hz suena durante $20$ ms. (a) ¿Cuántas oscilaciones tiene? (b) Estima el ancho de su espectro en Hz y en porcentaje de $440$. (c) ¿Y si dura $2$ ms?

<details>
<summary>Pista 1</summary>

$N=f_0\Delta t$ y $\Delta f/f_0\sim1/N$.

</details>

<details>
<summary>Solución completa</summary>

(a) $440\times0.02\approx9$. (b) $\Delta f\sim1/\Delta t=50$ Hz, un $11\,\%$: ya se oye como una nota, algo "sucia". (c) $0.9$ oscilaciones y $\Delta f\sim500$ Hz, más que la frecuencia misma:
se oye como un clic.

</details>

**6 ★★ (el Lab 11).** Con $f_0\approx82.5$ kHz y $Q\approx4.75$: (a) halla el ancho a media potencia $\Delta f$; (b) el tiempo $\tau$ en que la energía cae a $1/e$; (c) ¿cuántos períodos
dura $\tau$? Compara con $Q/2\pi$.

<details>
<summary>Pista 1</summary>

$\Delta\omega=\omega_0/Q$ y $\tau=1/\Delta\omega$ (U02).

</details>

<details>
<summary>Solución completa</summary>

(a) $\Delta f=82.5/4.75\approx17.4$ kHz. (b) $\tau=\frac1{2\pi\cdot17.4\times10^3}\approx9.2\ \mu$s. (c) $f_0\tau\approx82.5\times10^3\times9.2\times10^{-6}\approx0.76$ períodos, que es $Q/2\pi$ ✓. La
**amplitud** tarda el doble en caer a $1/e$ (unas $1.5$ oscilaciones), como dice el recuadro del Lab 11 en la U01.

</details>

**7 ★★.** Grabas $0.5$ s de audio a $44.1$ kHz. (a) ¿Cuántas muestras son? (b) ¿Qué resolución en frecuencia da la FFT? (c) ¿Cuál es la frecuencia más alta que ve?
(d) ¿Puedes distinguir $440$ de $441$ Hz?

<details>
<summary>Solución completa</summary>

(a) $22\,050$. (b) $1/T=2$ Hz. (c) $22.05$ kHz. (d) No: están a $1$ Hz y la resolución es $2$ Hz. Hace falta grabar al menos $1$ s (mejor algo más).

</details>

**8 ★★.** Con $f_s=1000$ Hz, ¿en qué frecuencia aparecen tonos de (a) $300$ Hz, (b) $700$ Hz, (c) $1100$ Hz, (d) $1900$ Hz?

<details>
<summary>Pista 1</summary>

Resta el múltiplo de $f_s$ que deje el resultado entre $0$ y $500$ Hz (en valor absoluto).

</details>

<details>
<summary>Solución completa</summary>

(a) $300$ Hz (está bajo Nyquist). (b) $|700-1000|=300$ Hz. (c) $|1100-1000|=100$ Hz. (d) $|1900-2000|=100$ Hz. Por eso antes de muestrear se filtran las frecuencias por
encima de $f_s/2$.

</details>

**9 ★★★ (la transformada de la gaussiana).** Calcula $F(\omega)=\int_{-\infty}^\infty e^{-t^2/2\sigma^2}e^{-i\omega t}dt$.

<details>
<summary>Pista 1</summary>

Junta los exponentes: $-\frac{t^2}{2\sigma^2}-i\omega t=-\frac{(t+i\omega\sigma^2)^2}{2\sigma^2}-\frac{\omega^2\sigma^2}2$.

</details>

<details>
<summary>Pista 2</summary>

Con $u=t+i\omega\sigma^2$ queda $\int e^{-u^2/2\sigma^2}du=\sigma\sqrt{2\pi}$. (Correr la variable a los complejos se justifica en Variable Compleja; aquí se acepta.)

</details>

<details>
<summary>Solución completa</summary>

$F(\omega)=e^{-\omega^2\sigma^2/2}\int e^{-u^2/2\sigma^2}du=\sigma\sqrt{2\pi}\,e^{-\omega^2\sigma^2/2}$: una gaussiana de ancho $1/\sigma$.

</details>

**10 ★★★ (🔵 PROFUNDIZACIÓN: cuántica).** (a) Un electrón ($m=9.11\times10^{-31}$ kg) está confinado en un átomo de tamaño $\Delta x\approx0.1$ nm. Estima su incertidumbre
mínima en momento y la velocidad que eso representa. (b) Un átomo excitado vive $\tau=10$ ns antes de emitir. Estima el ancho en frecuencia de la luz que emite.

<details>
<summary>Pista 1</summary>

(a) $\Delta p\ge\frac\hbar{2\Delta x}$ y $v\sim\Delta p/m$. (b) $\Delta\omega\sim1/\tau$ y $\Delta f=\Delta\omega/2\pi$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\Delta p\approx\frac{1.055\times10^{-34}}{2\times10^{-10}}\approx5\times10^{-25}$ kg·m/s y $v\sim6\times10^5$ m/s: el electrón no puede estar quieto dentro del átomo. (b)
$\Delta f\approx\frac{1}{2\pi\times10^{-8}}\approx16$ MHz. Frente a la frecuencia de la luz visible, $\sim5\times10^{14}$ Hz, es una línea muy angosta.

</details>

## Errores comunes

- **Creer que la relación $\Delta\omega\,\Delta t\sim1$ es cuántica.** Es de cualquier onda. Lo cuántico es que la materia sea una onda.
- **Mezclar $\omega$ y $f$.** $\Delta\omega\,\Delta t\sim1$ equivale a $\Delta f\,\Delta t\sim\frac1{2\pi}$. Con estimaciones de orden de magnitud no importa mucho, pero en una cuenta precisa
  sí.
- **Pensar que muestrear más rápido mejora la resolución.** La resolución la da la duración de la grabación, $1/T$. Muestrear más rápido solo sube la frecuencia
  máxima visible.
- **Rellenar con ceros y creer que se ganó resolución.** Los ceros dibujan el pico con más puntos, pero dos tonos más cercanos que $1/T$ siguen fundidos.
- **Olvidar el factor $2/N$ al leer amplitudes de la FFT.** `np.fft.rfft` no está normalizada: una senoidal de amplitud $1$ da un pico de altura $N/2$.
- **Ignorar el aliasing.** Un pico que no esperabas en una frecuencia baja puede ser una frecuencia alta mal muestreada.

## Quiz

```{quiz} U08B · Paquetes e incertidumbre
? Dos diapasones de $512$ y $516$ Hz suenan juntos. ¿Cuántas pulsaciones por segundo se oyen?
= 4 ~ 1%
> $|f_1-f_2|=4$ Hz.

? Si un pulso se hace la mitad de corto, el ancho de su espectro:
- [x] se duplica
- [ ] se reduce a la mitad :: Al revés: pulso más corto, banda más ancha.
- [ ] no cambia :: $\Delta\omega\,\Delta t\sim1$.
> El producto de los anchos se mantiene.

? La transformada de Fourier de un pulso gaussiano es:
- [x] otra gaussiana, de ancho inverso
- [ ] una sinc :: Esa es la del pulso rectangular.
- [ ] una sola frecuencia :: Solo una onda infinita tiene una frecuencia.
> $\sigma_\omega=1/\sigma_t$.

? Grabas $0.25$ s de una señal. ¿Cuál es la resolución en frecuencia de la FFT, en Hz?
= 4 ~ 1%
> $\Delta f=1/T$.

? Una señal de $3$ kHz se muestrea a $f_s=4$ kHz. ¿En qué frecuencia aparece, en kHz?
= 1 ~ 1%
> $|3-4|=1$ kHz: está por encima de Nyquist ($2$ kHz).

? Un oscilador tiene una curva de resonancia muy angosta. Si se le da un golpe:
- [x] oscila mucho tiempo antes de apagarse
- [ ] se apaga casi de inmediato :: Eso pasa con una resonancia ancha.
- [ ] no oscila :: Oscila a su frecuencia natural.
> $\Delta\omega\,\tau=1$: banda angosta, tiempo largo.
```

## Tarjetas de repaso

<details>
<summary>🃏 Pulsaciones y AM</summary>

$\cos\omega_1t+\cos\omega_2t=2\cos\frac{\Delta\omega}2t\cos\bar\omega t$; se oyen $|f_1-f_2|$ pulsaciones por segundo. AM: $(1+m\cos\omega_mt)\cos\omega_ct$ = portadora + bandas en $\omega_c\pm\omega_m$.

</details>

<details>
<summary>🃏 Transformada de Fourier</summary>

$F(\omega)=\int f\,e^{-i\omega t}dt$, $f=\frac1{2\pi}\int F\,e^{i\omega t}d\omega$. Es la serie de Fourier con $T\to\infty$. Retraso: $e^{-i\omega t_0}F$. Modulación: corre el espectro a $\pm\omega_0$.

</details>

<details>
<summary>🃏 Pulsos que hay que saber</summary>

Rectangular de duración $\tau$: $\tau\frac{\sin(\omega\tau/2)}{\omega\tau/2}$, ceros en $f=\pm1/\tau$. Gaussiana $\sigma_t$: gaussiana con $\sigma_\omega=1/\sigma_t$ (el producto mínimo).

</details>

<details>
<summary>🃏 Δω Δt ∼ 1</summary>

Señal de duración $\Delta t$ → banda $\Delta\omega\sim1/\Delta t$; paquete de largo $\Delta x$ → $\Delta k\sim1/\Delta x$. $N$ oscilaciones: $\Delta f/f\sim1/N$. Resonancia: $\Delta\omega=\gamma=1/\tau$.

</details>

<details>
<summary>🃏 FFT</summary>

`rfft` y `rfftfreq(N, 1/fs)`; amplitud $2|X|/N$. Resolución $1/T$ (graba más tiempo), máximo $f_s/2$ (Nyquist). Por encima, aliasing: aparece en $|f-kf_s|$.

</details>

## Para leer más

- **Alonso-Finn**, vol. 2: el capítulo de **movimiento ondulatorio**, en las secciones de velocidad de grupo y paquetes de ondas; y vol. 3 (Fundamentos cuánticos), el
  **principio de incertidumbre**.
- **Stewart**: la integral de la gaussiana en el capítulo de integrales dobles en coordenadas polares.
- La documentación de NumPy, módulo `numpy.fft`, para las funciones de la sección 4.
- Lecturas estándar que no tienes: Crawford, *Ondas* (Berkeley vol. 3), el capítulo de modulación, pulsos y paquetes de ondas, de donde vienen las relaciones
  $\Delta\omega\,\Delta t$ y $\Delta k\,\Delta x$; French, *Vibraciones y ondas*, la sección de análisis de Fourier de pulsos.
