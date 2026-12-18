# U10 · Circuitos RL, LC y RLC

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** el circuito RC de la [U06](u06-corriente-circuitos-dc.ipynb), la inductancia de la
[U09](u09-induccion.ipynb) y los números complejos ([mini-repaso](../modulo0/repasos/complejos.ipynb)). Ayuda mucho haber visto
los pre-módulos [P1](../oscilaciones/p1-complejos-fasores.ipynb) y [P2](../oscilaciones/p2-edo-segundo-orden.ipynb) de Oscilaciones.
**Al terminar podrás:** resolver el circuito RL, explicar la oscilación de energía en el LC, clasificar el RLC en
subamortiguado, crítico y sobreamortiguado, y analizar el RLC forzado con impedancias y fasores hasta la resonancia.

## La idea · Esencial

Con resistencias y condensadores, los circuitos solo pueden **decaer** (U06). Al agregar una bobina aparece algo nuevo:
el circuito puede **oscilar**. El condensador guarda energía en su campo eléctrico, $\frac{q^2}{2C}$; la bobina, en su campo
magnético, $\frac12LI^2$. Un condensador cargado que se descarga por una bobina empuja corriente; la bobina, por su
"inercia", no deja que la corriente se detenga cuando el condensador queda vacío, y lo carga al revés. La energía va y
viene entre $C$ y $L$, como entre el resorte y la masa de un oscilador. La resistencia hace de fricción.

No es una analogía vaga: las ecuaciones son **idénticas**.

| Masa y resorte | Circuito RLC en serie |
|---|---|
| posición $x$ | carga $q$ |
| velocidad $\dot x$ | corriente $I=\dot q$ |
| masa $m$ | inductancia $L$ |
| fricción $b$ | resistencia $R$ |
| constante del resorte $k$ | $1/C$ |
| fuerza externa $F(t)$ | fem $\mathcal E(t)$ |
| $m\ddot x+b\dot x+kx=F(t)$ | $L\ddot q+R\dot q+\frac qC=\mathcal E(t)$ |

> **Conexión con Oscilaciones y Ondas.** Todo lo de esta unidad es el oscilador amortiguado y forzado de las
> unidades [U01](../oscilaciones/u01-osciladores-libres.ipynb) y [U02](../oscilaciones/u02-forzado-resonancia.ipynb) de Oscilaciones, con otros nombres:
> $\omega_0=1/\sqrt{LC}$, $\gamma=R/L$, $Q=\omega_0L/R$. Allá se estudia a fondo (energía, factor de calidad, potencia absorbida); aquí basta
> con reconocer la ecuación. En el laboratorio de Oscilaciones, los osciladores más fáciles de medir son justamente
> estos circuitos.
> Y si se encadenan muchos LC en escalera (bobinas en serie, condensadores a tierra), el circuito se vuelve una red de
> osciladores acoplados que deja pasar las frecuencias bajas y bloquea las altas: el filtro pasa-bajos de la
> [U06 de Oscilaciones](../oscilaciones/u06-redes-forzadas.ipynb).

## 1. Circuito RL · Esencial

Una batería $\mathcal E$, una resistencia $R$ y una bobina $L$ en serie; se cierra el interruptor en $t=0$. Malla:
$\mathcal E-IR-L\frac{dI}{dt}=0$. Es la misma EDO de primer orden del RC:

$$
\boxed{\ I(t)=\frac{\mathcal E}{R}\left(1-e^{-t/\tau}\right),\qquad\tau=\frac LR\ }
$$

Al principio la bobina se opone al cambio y la corriente es cero (la bobina se comporta como un **circuito abierto**);
al final, la corriente es constante y la bobina es un **cable**. Justo al revés que el condensador. Al quitar la batería
(cerrando el circuito sobre la resistencia), $I=I_0e^{-t/\tau}$.

### Ejemplo 1

$L=0.5$ H, $R=10$ Ω, $\mathcal E=12$ V: $\tau=50$ ms, corriente final $1.2$ A, energía final en la bobina $\frac12LI^2=0.36$ J.

## 2. Circuito LC · Esencial

Un condensador con carga $Q_0$ se conecta a una bobina (sin resistencia). Malla: $-L\frac{dI}{dt}-\frac qC=0$, es decir

$$
\ddot q+\frac{1}{LC}q=0\quad\Longrightarrow\quad q(t)=Q_0\cos\omega_0t,\qquad\boxed{\ \omega_0=\frac{1}{\sqrt{LC}}\ }
$$

Un **oscilador armónico** exacto. La energía total $\frac{q^2}{2C}+\frac12LI^2=\frac{Q_0^2}{2C}$ es constante: un cuarto de período después de
empezar, el condensador está vacío y toda la energía está en la bobina; medio período después, el condensador está
cargado al revés. Con $L=1$ mH y $C=1$ nF: $f_0=\frac{1}{2\pi\sqrt{10^{-12}}}=159$ kHz. Así se sintoniza una radio: un condensador
variable cambia $f_0$ hasta coincidir con la frecuencia de la emisora.

## 3. Circuito RLC libre · Esencial

Con resistencia: $L\ddot q+R\dot q+\frac qC=0$, o bien $\ddot q+\gamma\dot q+\omega_0^2q=0$ con $\gamma=R/L$. Se prueban soluciones $e^{st}$ (pre-módulo
[P2](../oscilaciones/p2-edo-segundo-orden.ipynb)): $s^2+\gamma s+\omega_0^2=0$, $s=-\frac\gamma2\pm\sqrt{\frac{\gamma^2}{4}-\omega_0^2}$. Tres casos:

- **Subamortiguado** ($R<2\sqrt{L/C}$): $q=Q_0e^{-\gamma t/2}\cos(\omega_dt+\phi)$ con $\omega_d=\sqrt{\omega_0^2-\gamma^2/4}$. Oscila con amplitud que decae.
- **Crítico** ($R=2\sqrt{L/C}$): $q=(A+Bt)e^{-\gamma t/2}$. Vuelve a cero lo más rápido posible sin oscilar.
- **Sobreamortiguado** ($R>2\sqrt{L/C}$): suma de dos exponenciales decrecientes; vuelve a cero lento, sin oscilar.

El **factor de calidad** $Q=\frac{\omega_0}{\gamma}=\frac1R\sqrt{\frac LC}$ (no confundir con la carga) mide cuánto dura la oscilación: la
energía decae como $e^{-\gamma t}$, así que en cada período se pierde una fracción $\approx2\pi/Q$ de ella. Un $Q$ alto oscila muchas
veces antes de apagarse.

## 4. RLC forzado: impedancia y resonancia · Esencial

Con una fuente alterna $\mathcal E(t)=\mathcal E_0\cos\omega t$, después de que el transitorio se apaga, la corriente oscila a la frecuencia
$\omega$ **de la fuente**, con una amplitud y una fase que dependen de $\omega$. El método eficiente son los **fasores**: se escribe
$\mathcal E=\operatorname{Re}(\mathcal E_0e^{i\omega t})$ e $I=\operatorname{Re}(\tilde Ie^{i\omega t})$. Como derivar es multiplicar por $i\omega$, cada elemento queda con una **impedancia**
compleja $Z$ tal que $\tilde V=Z\tilde I$:

$$
Z_R=R,\qquad Z_L=i\omega L,\qquad Z_C=\frac{1}{i\omega C}=-\frac{i}{\omega C}.
$$

En serie se suman, como resistencias: $Z=R+i\left(\omega L-\frac1{\omega C}\right)$, y entonces

$$
|\tilde I|=\frac{\mathcal E_0}{|Z|}=\frac{\mathcal E_0}{\sqrt{R^2+\left(\omega L-\frac{1}{\omega C}\right)^2}},\qquad\tan\phi=\frac{\omega L-\frac1{\omega C}}{R}.
$$

La corriente es **máxima** cuando la parte imaginaria se anula, en $\omega=\omega_0=1/\sqrt{LC}$: **resonancia**. Ahí $Z=R$, la corriente está
en fase con la fuente y vale $\mathcal E_0/R$. Lejos de la resonancia, a baja frecuencia domina el condensador (que bloquea la
corriente continua) y a alta frecuencia domina la bobina (que bloquea los cambios rápidos). El **ancho** del pico es
$\Delta\omega\approx\gamma=R/L$, así que $\frac{\omega_0}{\Delta\omega}=Q$: un $Q$ alto da un pico estrecho y selectivo.

**Potencia media.** $\langle P\rangle=\frac12|\tilde I|^2R$, que es máxima en resonancia. (Los valores "eficaces" o RMS son
$I_{\text{rms}}=|\tilde I|/\sqrt2$: los $120$ V de un tomacorriente son RMS; el pico es $170$ V.)

### Ejemplo 2

$R=10$ Ω, $L=10$ mH, $C=1\ \mu$F, $\mathcal E_0=5$ V. $\omega_0=10^4$ rad/s ($f_0=1.59$ kHz); en resonancia $|\tilde I|=0.5$ A. $Q=\frac{\omega_0L}{R}=10$, y el
ancho del pico es $\Delta\omega=10^3$ rad/s. A $\omega=2\omega_0$: $\omega L-\frac1{\omega C}=200-50=150$ Ω, $|Z|=150.3$ Ω y $|\tilde I|=33$ mA, quince veces menos.

> **En el laboratorio, práctica 11 (resonancia RLC).** Barriendo la frecuencia del generador, la potencia en la resistencia
> llegó a un máximo de ≈ 29 mW cerca de 82.5 kHz, y ahí el desfase entre la corriente y la fuente fue mínimo (≈ 4.5° a 83 kHz):
> en resonancia $X_L=X_C$, $Z=R$ y corriente y voltaje van casi en fase. Del ancho de banda a media potencia salió $Q\approx4.75$,
> frente a 7.07 teórico. Como $Q=\frac1R\sqrt{L/C}$, una $Q$ menor indica **más resistencia en serie de la que se contó**: los ≈ 50 Ω
> internos del generador medidos en la práctica 10 y la resistencia del alambre de la bobina (ejercicio 9). Los valores de $L$, $C$
> y $R$ que trae la sección de procedimiento del informe no son coherentes con 82.5 kHz, así que aquí solo se usan $f_0$ y $Q$
> medidos.

## Simulación: el RLC libre y forzado

Escoge $R$, $L$ y $C$. Arriba, la carga del condensador en la descarga libre desde $q=1$ (con la clasificación
automática). Abajo, la curva de resonancia: amplitud de la corriente estacionaria contra la frecuencia de la fuente
($\mathcal E_0=1$ V), con $\omega_0$ y el ancho del pico marcados.

```{code-cell}
:tags: [hide-input]
def dibujar_rlc(R=20.0, L_mH=10.0, C_uF=1.0):
    L, C = L_mH * 1e-3, C_uF * 1e-6
    w0 = 1 / np.sqrt(L * C); g = R / L
    Rc = 2 * np.sqrt(L / C)
    t = np.linspace(0, 12 * 2 * np.pi / w0, 2000)
    disc = g**2 / 4 - w0**2
    if abs(R - Rc) < 1e-9 * Rc:
        q = (1 + g / 2 * t) * np.exp(-g * t / 2); tipo = "crítico"
    elif disc < 0:
        wd = np.sqrt(-disc)
        q = np.exp(-g * t / 2) * (np.cos(wd * t) + g / (2 * wd) * np.sin(wd * t)); tipo = "subamortiguado"
    else:
        r = np.sqrt(disc); s1, s2 = -g / 2 + r, -g / 2 - r
        q = (s2 * np.exp(s1 * t) - s1 * np.exp(s2 * t)) / (s2 - s1); tipo = "sobreamortiguado"
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.5, 7))
    a1.plot(t * 1e3, q, "C0", lw=2)
    if tipo == "subamortiguado":
        a1.plot(t * 1e3, np.exp(-g * t / 2), "k:", lw=1); a1.plot(t * 1e3, -np.exp(-g * t / 2), "k:", lw=1)
    a1.axhline(0, color="0.5", lw=0.8)
    a1.set_xlabel("t (ms)"); a1.set_ylabel("q / Q₀")
    a1.set_title(f"{tipo}:  R = {R:.0f} Ω,  R_crítica = 2√(L/C) = {Rc:.0f} Ω,  Q = {w0 * L / R:.1f}", fontsize=10)
    w = np.linspace(0.05 * w0, 3 * w0, 2000)
    I = 1 / np.sqrt(R**2 + (w * L - 1 / (w * C)) ** 2)
    a2.plot(w / w0, I * 1e3, "C3", lw=2.5)
    a2.axvline(1, color="0.5", ls="--")
    a2.axhline(1 / R / np.sqrt(2) * 1e3, color="0.6", ls=":", lw=1)
    a2.set_xlabel("ω / ω₀"); a2.set_ylabel("|I| (mA) con ε₀ = 1 V")
    a2.set_title(f"resonancia en f₀ = {w0 / (2 * np.pi):.0f} Hz;  ancho Δω/ω₀ ≈ 1/Q = {R / (w0 * L):.2f} (línea punteada: pico/√2)", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_rlc()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_rlc, R=FloatSlider(min=1, max=400, step=1, value=20, description="R (Ω)"),
         L_mH=FloatSlider(min=1, max=50, step=1, value=10, description="L (mH)"),
         C_uF=FloatSlider(min=0.1, max=10, step=0.1, value=1.0, description="C (μF)"));
```

**Para explorar:**

1. Sube $R$ hasta $R_{\text{crítica}}=200$ Ω (con los valores iniciales): las oscilaciones desaparecen. Más allá, la carga vuelve a cero
   **más despacio**.
2. Con $R$ pequeña ($Q$ alto), el pico de resonancia se vuelve alto y estrecho. Con $R$ grande, la curva es chata: el
   circuito ya no "escoge" una frecuencia.
3. Cambia $L$ y $C$ manteniendo $LC$ fijo (por ejemplo, $L=20$ mH y $C=0.5\ \mu$F): $\omega_0$ no cambia, pero $Q$ y $R_{\text{crítica}}$ sí.

## 5. Fasores en el plano complejo · Para profundizar

Un fasor es un número complejo que gira con $e^{i\omega t}$; lo que se mide es su proyección sobre el eje real. En el RLC en
serie, el fasor de la corriente $\tilde I$ es común; el del voltaje en la resistencia, $R\tilde I$, está en fase con él; el de la bobina,
$i\omega L\tilde I$, va **adelantado** $90°$; el del condensador, $-\frac{i}{\omega C}\tilde I$, va **atrasado** $90°$. La suma vectorial de los tres es el fasor de la
fuente. En resonancia, los voltajes de $L$ y $C$ son iguales y opuestos y se cancelan, ¡aunque cada uno puede ser $Q$
veces mayor que el de la fuente! (Con $Q=100$ y $1$ V de fuente, el condensador ve $100$ V: hay que escogerlo con cuidado.)

El mismo método funciona para cualquier red lineal: se reemplaza cada elemento por su impedancia y se aplican Kirchhoff y
las reglas de serie y paralelo con números complejos. Un filtro **pasa-bajas** RC, por ejemplo, tiene
$\frac{\tilde V_C}{\tilde V}=\frac{1}{1+i\omega RC}$: deja pasar las frecuencias $\omega\ll1/RC$ y atenúa las altas.

> **Conexión con Oscilaciones y Ondas (fasores).** Los circuitos de corriente alterna son los fasores e impedancias del [módulo P1](../oscilaciones/p1-complejos-fasores.ipynb), y el RLC en serie es la misma ecuación de la [P2](../oscilaciones/p2-edo-segundo-orden.ipynb) con $\gamma=R/L$ y $\omega_0=1/\sqrt{LC}$.

## Ejercicios

**1 ★.** ¿Cuál es la frecuencia natural (en Hz) de un circuito LC con $L=25$ mH y $C=10\ \mu$F?

<details>
<summary>Solución completa</summary>

$\omega_0=\frac{1}{\sqrt{2.5\times10^{-7}}}=2000$ rad/s; $f_0=318$ Hz.

</details>

**2 ★.** Un RL tiene $L=2$ H y $R=50$ Ω. ¿Cuánto tarda la corriente en llegar al $90\ \%$ de su valor final?

<details>
<summary>Solución completa</summary>

$\tau=40$ ms; $1-e^{-t/\tau}=0.9\Rightarrow t=\tau\ln10=92$ ms.

</details>

**3 ★ · opcional** *(repite el Ejemplo 2).* Un RLC en serie con $R=5$ Ω, $L=2$ mH y $C=5\ \mu$F. Halla $\omega_0$, $Q$ y la corriente en resonancia con
$\mathcal E_0=10$ V.

<details>
<summary>Solución completa</summary>

$\omega_0=10^4$ rad/s; $Q=\frac{10^4\cdot0.002}{5}=4$; $|\tilde I|=2$ A.

</details>

**4 ★★.** En un LC con $Q_0=10\ \mu$C, $L=4$ mH y $C=1\ \mu$F: (a) ¿cuál es la corriente máxima? (b) ¿Cuánto tiempo pasa desde que el
condensador está lleno hasta que la energía está repartida por mitades?

<details>
<summary>Solución completa</summary>

(a) Por energía: $\frac{Q_0^2}{2C}=\frac12LI_{\max}^2\Rightarrow I_{\max}=\frac{Q_0}{\sqrt{LC}}=\omega_0Q_0=0.158$ A (con $\omega_0=1.58\times10^4$ rad/s).
(b) $\cos^2\omega_0t=\frac12\Rightarrow\omega_0t=\frac\pi4$, $t=\frac{\pi}{4\omega_0}=50\ \mu$s (un octavo de período).

</details>

**5 ★★.** Muestra que en un RLC la energía total $U=\frac{q^2}{2C}+\frac12LI^2$ cumple $\frac{dU}{dt}=-I^2R$. ¿Qué significa?

<details>
<summary>Solución completa</summary>

$\frac{dU}{dt}=\frac{q\dot q}{C}+LI\dot I=I\left(\frac qC+L\ddot q\right)=I(-R\dot q)=-I^2R$, usando la ecuación del circuito. La energía se pierde exactamente
como calor en la resistencia (efecto Joule). Sin $R$, se conserva (LC).

</details>

**6 ★★.** Un **pasa-altas**: una fuente $\tilde V$, un condensador $C$ en serie y la salida tomada sobre una resistencia $R$. Halla
$\frac{|\tilde V_R|}{|\tilde V|}$ en función de $\omega$ y la frecuencia de corte donde vale $1/\sqrt2$.

<details>
<summary>Solución completa</summary>

$\frac{\tilde V_R}{\tilde V}=\frac{R}{R+\frac{1}{i\omega C}}=\frac{i\omega RC}{1+i\omega RC}$, con módulo $\frac{\omega RC}{\sqrt{1+(\omega RC)^2}}$. Vale $1/\sqrt2$ en $\omega=1/RC$. Bloquea la continua y
deja pasar lo rápido: es lo que separa la señal de audio de una componente continua.

</details>

**7 ★★★.** Para el RLC forzado, muestra que la potencia media $\langle P\rangle=\frac12|\tilde I|^2R$ cae a la mitad de su máximo cuando
$\omega L-\frac1{\omega C}=\pm R$, y que si $Q\gg1$ esas dos frecuencias están separadas $\Delta\omega\approx R/L$.

<details>
<summary>Pista 1</summary>

Media potencia: $|Z|^2=2R^2$. Cerca de $\omega_0$, escribe $\omega=\omega_0+\delta$ y aproxima $\omega L-\frac1{\omega C}\approx2L\delta$.

</details>

<details>
<summary>Solución completa</summary>

$\langle P\rangle\propto\frac{1}{|Z|^2}$, que es la mitad del máximo ($1/R^2$) cuando $R^2+X^2=2R^2$, es decir, $X=\pm R$. Con $\omega=\omega_0+\delta$:
$\omega L-\frac{1}{\omega C}=\frac{L}{\omega}(\omega^2-\omega_0^2)\approx2L\delta$. Entonces $\delta=\pm\frac{R}{2L}$ y $\Delta\omega=\frac RL=\gamma$; $\frac{\omega_0}{\Delta\omega}=Q$ ✓. Es la misma cuenta de la
[U02 de Oscilaciones](../oscilaciones/u02-forzado-resonancia.ipynb).

</details>

**8 ★★★ · opcional.** ¿Qué resistencia hace crítico a un RLC con $L=10$ mH y $C=1\ \mu$F? Compara, en la simulación, cuánto tarda la carga en
quedar por debajo del $1\ \%$ en los casos $R=100$ Ω, $200$ Ω y $400$ Ω.

<details>
<summary>Solución completa</summary>

$R_c=2\sqrt{L/C}=200$ Ω. El crítico es el más rápido en quedarse cerca de cero: con $R=100$ Ω oscila y tarda en que la envolvente
baje; con $R=400$ Ω, una de las exponenciales es lenta ($s_1=-\frac{\gamma}{2}+\sqrt{\frac{\gamma^2}4-\omega_0^2}\approx-2.7\times10^3$ s⁻¹ frente a $-10^4$ del crítico).
Por eso los amortiguadores de los carros y las agujas de los instrumentos se diseñan cerca del amortiguamiento crítico.

</details>

**9 ★★ (datos de la práctica 11).** (a) Si el $Q=7.07$ teórico se calculó con la $R$ del circuito y $L$, $C$ no cambian, ¿qué
resistencia total en serie, como múltiplo de $R$, explica la $Q=4.75$ medida? (b) ¿Qué ancho de banda $\Delta f$ midieron? (c) Si
todo el exceso fuera el generador (50 Ω), ¿qué $R$ tendría que tener el circuito? Compárala con la resistencia que pusiste en el
montaje para decidir si el generador alcanza a explicarlo solo.

<details>
<summary>Solución completa</summary>

(a) Con $L$ y $C$ fijos, $Q\propto\frac1{R_{\text{total}}}$: $R_{\text{total}}=\frac{7.07}{4.75}R\approx1.49R$. Sobra casi la mitad de $R$.
(b) $\Delta f=\frac{f_0}{Q}=\frac{82.5}{4.75}\approx17.4$ kHz.
(c) $0.49R=50$ Ω da $R\approx100$ Ω. Si la resistencia del montaje era mucho mayor, 50 Ω no alcanzan y hay que sumar la
resistencia de la bobina (que a 80 kHz crece por el efecto piel) y las pérdidas. La página
La página [Doce prácticas de laboratorio](laboratorio.ipynb) simula la curva con distintas resistencias totales.

</details>

## Errores comunes

- **Confundir el comportamiento de $L$ y $C$ en $t=0$.** Condensador descargado: cable. Bobina: circuito abierto (la corriente
  empieza en cero). Al final se invierten.
- **Sumar las amplitudes de los voltajes** en un circuito de alterna. $V_R$, $V_L$ y $V_C$ están desfasados: se suman como fasores
  (vectores en el plano complejo), no como números.
- **Confundir $Q$ (factor de calidad) con $Q$ (carga).** Contexto: el factor de calidad es adimensional.
- **Olvidar el transitorio.** La solución completa del forzado es estacionaria **más** la libre; la libre se apaga con $e^{-\gamma t/2}$.

## Quiz

```{quiz} U10 · Circuitos RL, LC y RLC
? En un circuito RL, justo después de cerrar el interruptor, la corriente es:
- [x] cero
- [ ] $\mathcal E/R$ :: Ese es el valor final.
- [ ] infinita :: La bobina impide cambios bruscos.
> La bobina se opone al cambio de corriente: $I(0)=0$.

? En un circuito LC ideal, cuando la carga del condensador es máxima, la corriente es:
- [x] cero
- [ ] máxima :: Eso pasa cuando el condensador está vacío.
- [ ] la mitad de la máxima :: Carga y corriente están desfasadas $90°$.
> La energía está toda en el condensador.

? Un LC tiene $L=1$ H y $C=1\ \mu$F. ¿Cuánto vale $\omega_0$, en rad/s?
= 1000
> $1/\sqrt{LC}=1/\sqrt{10^{-6}}$.

? En un RLC en serie forzado, en la resonancia:
- [x] la impedancia es igual a $R$ y la corriente está en fase con la fuente
- [ ] la impedancia es cero :: Queda $R$; solo se cancelan las partes de $L$ y $C$.
- [ ] el voltaje en el condensador es cero :: Es $Q$ veces el de la fuente; se cancela con el de la bobina.
> $\omega L=1/(\omega C)$.

? La analogía mecánica de la inductancia $L$ es:
- [x] la masa
- [ ] la constante del resorte :: Esa es $1/C$.
- [ ] la fricción :: Esa es $R$.
> $L\ddot q$ corresponde a $m\ddot x$.

? Un RLC tiene $R=4$ Ω y $L=0.02$ H. ¿Cuánto vale aproximadamente el ancho del pico de resonancia $\Delta\omega$, en rad/s?
= 200
> $\Delta\omega\approx\gamma=R/L$.
```

## Tarjetas de repaso

<details>
<summary>RL</summary>

$I=\frac{\mathcal E}{R}(1-e^{-tR/L})$, $\tau=L/R$. Bobina: circuito abierto al principio, cable al final.

</details>

<details>
<summary>LC</summary>

$\ddot q+\frac{q}{LC}=0$, $\omega_0=\frac1{\sqrt{LC}}$. Energía $\frac{q^2}{2C}\leftrightarrow\frac12LI^2$; $I_{\max}=\omega_0Q_0$.

</details>

<details>
<summary>RLC libre</summary>

$\ddot q+\frac RL\dot q+\frac{q}{LC}=0$. Crítico: $R=2\sqrt{L/C}$. Sub: oscila con $e^{-Rt/2L}$. $Q=\frac1R\sqrt{L/C}$.

</details>

<details>
<summary>Impedancias</summary>

$Z_R=R$, $Z_L=i\omega L$, $Z_C=\frac{1}{i\omega C}$. Serie: $Z=R+i(\omega L-\frac1{\omega C})$, $|\tilde I|=\mathcal E_0/|Z|$.

</details>

<details>
<summary>Resonancia</summary>

$\omega_0=1/\sqrt{LC}$, $Z=R$, $I$ en fase; ancho $\Delta\omega=R/L$; $Q=\omega_0/\Delta\omega$; $\langle P\rangle=\frac12|\tilde I|^2R$.

</details>

## Para leer más

- **French** (*Newtonian Mechanics*): el capítulo de **movimiento armónico simple**, base mecánica del circuito LC.
- **Alonso-Finn**, vol. II: en el capítulo de **campos electromagnéticos dependientes del tiempo**, los **circuitos
  oscilantes** y el **circuito RLC con fuente alterna** (impedancia y resonancia).
- **Kleppner-Kolenkow**: el capítulo del **oscilador armónico** (amortiguado y forzado, factor $Q$), que es la misma
  matemática.
- Otras lecturas estándar: Purcell, el capítulo de circuitos de corriente alterna; Crawford (*Ondas*, Berkeley
  vol. 3), el primer capítulo sobre osciladores.
