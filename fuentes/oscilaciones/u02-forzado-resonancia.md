# U02 · Oscilador amortiguado y forzado; resonancia

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [P1](p1-complejos-fasores.ipynb) (fasores), la sección 4 de [P2](p2-edo-segundo-orden.ipynb)
(solución particular con $p(i\omega)$) y la [U01](u01-osciladores-libres.ipynb) (energía y factor $Q$).
**Al terminar podrás:** hallar la amplitud y la fase del estado estacionario de un oscilador forzado, explicar sus tres regímenes (rigidez,
resonancia, inercia), calcular la energía y la potencia absorbida promedio, leer $Q$ en el ancho de una curva de resonancia y usar la superposición
para fuerzas que no son sinusoidales.

## La idea · 🟢 NÚCLEO

Para subir alto en un columpio no hace falta empujar fuerte: hay que empujar **al ritmo** del columpio. Un oscilador forzado responde poco a una
fuerza que va demasiado lento o demasiado rápido, y mucho a una que va a su frecuencia natural. Eso es la **resonancia**, y aparece en todas partes:
la radio que sintoniza una emisora, el vaso que se rompe con una nota, la absorción de luz por los átomos, el circuito RLC del laboratorio.

El plan es el de la [P2](p2-edo-segundo-orden.ipynb): la solución es transitorio más estado estacionario; el transitorio se apaga en un tiempo del
orden de $1/\gamma$ y queda una oscilación **a la frecuencia de la fuerza**, con una amplitud y un atraso que dependen de cuán cerca está $\omega$ de
$\omega_0$. Como en el curso real, al final de cada cálculo miramos la **energía**: cuánta guarda el oscilador y cuánta potencia absorbe de la fuerza.

## 1. El estado estacionario · 🟢 NÚCLEO

$$
m\ddot x+b\dot x+kx=F_0\cos\omega t\qquad\Longleftrightarrow\qquad\ddot x+\gamma\dot x+\omega_0^2x=\frac{F_0}{m}\cos\omega t .
$$

Con fasores: $x=\operatorname{Re}(\tilde Ae^{i\omega t})$ y $(-\omega^2+i\gamma\omega+\omega_0^2)\tilde A=\frac{F_0}m$, así que

$$
\tilde A=\frac{F_0/m}{\omega_0^2-\omega^2+i\gamma\omega},\qquad A(\omega)=|\tilde A|=\frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}},\qquad\tan\delta=\frac{\gamma\omega}{\omega_0^2-\omega^2},
$$

con $x=A\cos(\omega t-\delta)$ y $0\le\delta\le\pi$: la respuesta siempre va **atrasada** respecto a la fuerza. La solución general es esto más un transitorio de la
homogénea, que decae como $e^{-\gamma t/2}$ (la [simulación de P2](p2-edo-segundo-orden.ipynb) lo muestra). Después de unas $Q/\pi$ oscilaciones el
sistema ya olvidó cómo empezó.

### Los tres regímenes

| Régimen | Amplitud | Atraso $\delta$ | Quién manda |
|---|---|---|---|
| $\omega\ll\omega_0$ | $\approx\dfrac{F_0}{k}$ (desplazamiento estático) | $\approx0$: en fase con la fuerza | el resorte: $kx\approx F$ |
| $\omega=\omega_0$ | $\dfrac{F_0}{m\gamma\omega_0}=Q\,\dfrac{F_0}{k}$ | $90°$ | la fricción: $b\dot x\approx F$ |
| $\omega\gg\omega_0$ | $\approx\dfrac{F_0}{m\omega^2}\to0$ | $\approx180°$: en contra de la fuerza | la inercia: $m\ddot x\approx F$ |

En resonancia la amplitud es **$Q$ veces el desplazamiento estático**: un oscilador con $Q=100$ se mueve cien veces más con la misma fuerza si se le
empuja a su ritmo. Y en $\omega=\omega_0$ el atraso de $90°$ significa que la **velocidad** ($90°$ adelante de $x$) está en fase con la fuerza: la fuerza empuja
siempre en el sentido del movimiento.

**El máximo de amplitud** no está exactamente en $\omega_0$ sino en $\omega_A=\sqrt{\omega_0^2-\gamma^2/2}$, un poco por debajo (ejercicio 3). Con $Q$ grande la diferencia
es despreciable; si $Q<1/\sqrt2$ no hay pico.

```{code-cell}
:tags: [hide-input]
r = np.linspace(0.01, 2.5, 1000)                        # ω/ω₀
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.4))
for Q, c in [(0.5, "C7"), (1, "C2"), (2, "C0"), (5, "C1"), (10, "C3")]:
    den = (1 - r**2) + 1j * r / Q                       # p(iω)/ω₀²
    a1.plot(r, 1 / np.abs(den), c, lw=2, label=f"Q = {Q}")
    a2.plot(r, np.degrees(np.angle(den)), c, lw=2, label=f"Q = {Q}")
a1.set_ylim(0, 11); a1.set_xlabel("ω / ω₀"); a1.set_ylabel("A / (F₀/k)"); a1.axvline(1, color="0.5", ls=":")
a1.set_title("amplitud del estado estacionario", fontsize=10); a1.legend(fontsize=8)
a2.set_yticks([0, 45, 90, 135, 180]); a2.set_xlabel("ω / ω₀"); a2.set_ylabel("atraso δ (grados)"); a2.axvline(1, color="0.5", ls=":")
a2.axhline(90, color="0.5", ls=":"); a2.set_title("fase: el atraso pasa de 0° a 180°", fontsize=10); a2.legend(fontsize=8, loc="lower right")
plt.tight_layout(); plt.show()
```

Cuanto mayor $Q$, más alto y angosto es el pico y más brusco el salto de fase en $\omega_0$. Lejos de la resonancia todas las curvas coinciden: ahí la
fricción no importa.

## Simulación: amplitud, fase y el movimiento

Escoge $Q$ y la frecuencia de la fuerza. A la izquierda y al centro, el punto rojo marca dónde estás en las curvas de amplitud y de fase; a la derecha,
la fuerza (gris) y la respuesta estacionaria (negro) en el tiempo, ambas normalizadas, para ver el atraso.

```{code-cell}
:tags: [hide-input]
def dibujar_respuesta(Q=5.0, razon=0.9):
    r = np.linspace(0.01, 2.5, 800)
    den = lambda u: (1 - u**2) + 1j * u / Q
    d0 = den(razon); A = 1 / abs(d0); delta = np.angle(d0)
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(14, 4.2), gridspec_kw={"width_ratios": [1, 1, 1.3]})
    a1.plot(r, 1 / np.abs(den(r)), "k", lw=2); a1.plot(razon, A, "o", color="C3", ms=9)
    a1.set_xlabel("ω / ω₀"); a1.set_ylabel("A / (F₀/k)"); a1.set_title(f"A = {A:.2f} F₀/k", fontsize=10)
    a1.set_ylim(0, max(1.15 / np.min(np.abs(den(r))), 1.5))
    a2.plot(r, np.degrees(np.angle(den(r))), "k", lw=2); a2.plot(razon, np.degrees(delta), "o", color="C3", ms=9)
    a2.set_yticks([0, 45, 90, 135, 180]); a2.set_xlabel("ω / ω₀"); a2.set_ylabel("atraso δ (grados)")
    a2.set_title(f"δ = {np.degrees(delta):.0f}°", fontsize=10)
    u = np.linspace(0, 3, 600)                                   # tiempo en períodos de la fuerza
    a3.plot(u, np.cos(2 * np.pi * u), color="0.55", lw=2, label="fuerza F/F₀")
    a3.plot(u, np.cos(2 * np.pi * u - delta), "k", lw=2, label="respuesta x/A")
    a3.axhline(0, color="0.5", lw=0.8); a3.set_ylim(-1.3, 1.6)
    a3.set_xlabel("t (en períodos de la fuerza)"); a3.set_ylabel("normalizadas")
    a3.set_title(f"la respuesta va {np.degrees(delta)/360:.2f} de período atrasada", fontsize=10)
    a3.legend(fontsize=8, loc="upper right", ncol=2)
    plt.tight_layout(); plt.show()

dibujar_respuesta()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_respuesta, Q=FloatSlider(min=0.3, max=30, step=0.1, value=5, description="Q"),
         razon=FloatSlider(min=0.05, max=2.5, step=0.01, value=0.9, description="ω/ω₀"));
```

**Para explorar:**

1. Con $\omega/\omega_0=0.2$ la respuesta sigue a la fuerza casi sin atraso; con $2$, va casi al revés.
2. En $\omega/\omega_0=1$ el atraso es $90°$ para **cualquier** $Q$: el máximo de la respuesta coincide con el cero de la fuerza.
3. Con $Q=30$, mueve $\omega/\omega_0$ entre $0.97$ y $1.03$: la fase da casi toda la vuelta de $0°$ a $180°$ en esa franja angosta.

## 2. Energía y potencia absorbida · 🟢 NÚCLEO

**Energía guardada.** Con $x=A\cos(\omega t-\delta)$, $\langle U\rangle=\frac14kA^2$ y $\langle K\rangle=\frac14m\omega^2A^2$ (la velocidad tiene amplitud $\omega A$):

$$
\langle E\rangle=\tfrac14mA^2(\omega^2+\omega_0^2),\qquad\frac{\langle K\rangle}{\langle U\rangle}=\frac{\omega^2}{\omega_0^2}.
$$

A diferencia del oscilador libre, la energía **no** se reparte igual: a baja frecuencia casi toda es potencial y a alta frecuencia casi toda es cinética.
Solo en resonancia vuelven a ser iguales.

**Potencia.** En estado estacionario la energía guardada no cambia en promedio, así que la potencia que entrega la fuerza es igual a la que disipa la
fricción, $\langle b\dot x^2\rangle=\frac12b\omega^2A^2$:

$$
\langle P\rangle=\tfrac12m\gamma\,\omega^2A^2=\frac{F_0^2}{2m}\,\frac{\gamma\,\omega^2}{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}.
$$

Esta curva tiene su máximo **exactamente** en $\omega_0$ (para cualquier $\gamma$), donde vale $P_{\max}=\frac{F_0^2}{2m\gamma}=\frac{F_0^2}{2b}$. Cerca del pico, con
$\omega_0^2-\omega^2\approx2\omega_0(\omega_0-\omega)$, toma la forma de una **lorentziana**:

$$
\langle P\rangle\approx P_{\max}\,\frac{(\gamma/2)^2}{(\omega-\omega_0)^2+(\gamma/2)^2}.
$$

Cae a la mitad en $\omega=\omega_0\pm\frac\gamma2$, así que el **ancho a media potencia** es $\Delta\omega=\gamma$ (de hecho es exacto, ejercicio 4) y

$$
Q=\frac{\omega_0}{\Delta\omega}.
$$

Es la forma práctica de medir $Q$: barrer la frecuencia, ubicar los dos puntos donde la potencia cae a la mitad y dividir. Y cuadra con la U01: en
resonancia, $\frac{\langle E\rangle}{\langle P\rangle}=\frac1\gamma=\tau$, de modo que $Q=\omega_0\tau=2\pi\frac{\text{energía guardada}}{\text{energía disipada por ciclo}}$. El mismo número dice cuánto dura
una oscilación libre y cuán selectiva es la resonancia.

```{code-cell}
:tags: [hide-input]
r = np.linspace(0.3, 1.7, 1500)
fig, ax = plt.subplots(figsize=(9.5, 4.2))
for Q, c in [(2, "C0"), (5, "C1"), (10, "C3")]:
    P = (r**2 / Q) / ((1 - r**2)**2 + r**2 / Q**2) / Q     # ⟨P⟩/P_max (P_max = Q en estas unidades)
    ax.plot(r, P, c, lw=2, label=f"Q = {Q}:  Δω/ω₀ = {1/Q:.2f}")
    lo, hi = (-1 / Q + np.sqrt(1 / Q**2 + 4)) / 2, (1 / Q + np.sqrt(1 / Q**2 + 4)) / 2
    ax.annotate("", xy=(lo, 0.5), xytext=(hi, 0.5), arrowprops=dict(arrowstyle="<->", color=c, lw=1.5))
ax.axhline(0.5, color="0.5", ls=":", lw=1)
ax.set_xlabel("ω / ω₀"); ax.set_ylabel("⟨P⟩ / P_max"); ax.set_ylim(0, 1.08)
ax.set_title("potencia absorbida: el ancho a media potencia es Δω = γ = ω₀/Q", fontsize=10)
ax.legend(fontsize=9); plt.tight_layout(); plt.show()
```

> 🔗 **Conexión con Electricidad y Magnetismo.** El RLC en serie con una fuente $\mathcal E_0\cos\omega t$ es este mismo oscilador con $q$ en lugar de $x$:
> $\gamma=R/L$, $\omega_0=1/\sqrt{LC}$ y $Q=\frac1R\sqrt{L/C}$. La amplitud de la **corriente** (la "velocidad" $\dot q$) tiene su máximo exactamente en $\omega_0$, y la
> potencia media es $\frac12|\tilde I|^2R$, la curva de esta sección. La [U10 de E&M](../em/u10-circuitos-rl-lc-rlc.ipynb) lo hace con la impedancia
> $Z=R+i\left(\omega L-\frac1{\omega C}\right)$.

## 3. El RLC del laboratorio · 🟢 NÚCLEO

> 🧪 **Esto lo mediste en el Lab 11 (circuito RLC en serie: resonancia).** Barrieron la frecuencia del generador y midieron con el osciloscopio el
> voltaje en la resistencia (proporcional a la corriente) y su desfase respecto a la fuente. La potencia fue máxima, $\approx29$ mW, en $f_0\approx82.5$ kHz, y
> ahí el desfase era mínimo ($\approx4.5°$ a $83$ kHz): corriente y fuente casi en fase, como en $\omega=\omega_0$ de la sección 1. Del ancho a media potencia
> salió $Q\approx4.75$, frente a $7.07$ calculado con los valores nominales. Esta unidad explica el porqué: $Q=\omega_0/\Delta\omega$ y, en un RLC, $\Delta\omega=R_{\text{total}}/L$.
> Toda resistencia en serie ensancha el pico: los $\approx50\ \Omega$ internos del generador (Lab 10), la resistencia del alambre de la bobina y las pérdidas.
> Una $R_{\text{total}}$ un 49 % mayor que la nominal basta para pasar de $7.07$ a $4.75$ (ejercicio 5).

La simulación usa solo lo que se midió: $f_0=82.5$ kHz y $Q=7.07$ cuando la única resistencia es la nominal $R$. El deslizador agrega resistencia en serie
($R_{\text{total}}/R$). Se grafica la potencia en la resistencia $R$, que es lo que se midió, en unidades de su máximo ideal.

```{code-cell}
:tags: [hide-input]
def dibujar_lab11(Rtot_sobre_R=1.49):
    f0, Q0 = 82.5, 7.07                                       # kHz; Q con la R nominal
    Q = Q0 / Rtot_sobre_R
    f = np.linspace(55, 120, 1500)
    X = f / f0 - f0 / f
    P = lambda Qx, s: (1 / s**2) / (1 + Qx**2 * X**2)          # potencia en R / máximo ideal
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw={"width_ratios": [1.5, 1]})
    a1.plot(f, P(Q0, 1.0), "C0--", lw=1.5, label="solo la R nominal (Q = 7.07)")
    Pr = P(Q, Rtot_sobre_R)
    a1.plot(f, Pr, "k", lw=2.2, label=f"R_total = {Rtot_sobre_R:.2f} R  (Q = {Q:.2f})")
    fl = f0 * (-1 / Q + np.sqrt(1 / Q**2 + 4)) / 2; fh = f0 * (1 / Q + np.sqrt(1 / Q**2 + 4)) / 2
    a1.axvspan(fl, fh, color="C1", alpha=0.18, label=f"ancho a media potencia Δf = {fh - fl:.1f} kHz")
    a1.axhline(Pr.max() / 2, color="C1", ls=":", lw=1)
    a1.set_xlabel("f (kHz)"); a1.set_ylabel("potencia en R / máximo ideal"); a1.set_ylim(0, 1.08)
    a1.set_title(f"f₀ = {f0} kHz;  f₀/Δf = {f0/(fh - fl):.2f} = Q", fontsize=10); a1.legend(fontsize=8, loc="upper right")
    fase = np.degrees(np.arctan(Q * X))
    a2.plot(f, fase, "k", lw=2, label="atraso de la corriente")
    a2.plot(f, np.degrees(np.arctan(Q0 * X)), "C0--", lw=1.5, label="solo R nominal")
    f83 = 83.0; X83 = f83 / f0 - f0 / f83
    a2.plot(f83, np.degrees(np.arctan(Q * X83)), "o", color="C3", ms=8, label=f"83 kHz: {np.degrees(np.arctan(Q * X83)):.1f}° (medido ≈ 4.5°)")
    a2.axhline(0, color="0.5", lw=0.8); a2.set_yticks([-90, -45, 0, 45, 90])
    a2.set_xlabel("f (kHz)"); a2.set_ylabel("φ = arg Z (grados)"); a2.legend(fontsize=8, loc="lower right")
    a2.set_title("fase: φ < 0, la corriente adelanta; φ > 0, atrasa", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_lab11(7.07 / 4.75)
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_lab11, Rtot_sobre_R=FloatSlider(min=1, max=2.5, step=0.01, value=1.49, description="R_total/R"));
```

**Para explorar:** con $R_{\text{total}}/R=1$ el ancho es $11.7$ kHz; con $1.49$, $17.4$ kHz. El pico baja como $(R/R_{\text{total}})^2$ porque la corriente en resonancia es
$\mathcal E_0/R_{\text{total}}$, y la potencia en $R$ va como su cuadrado. La frecuencia de resonancia **no** se mueve: $f_0$ solo depende de $L$ y $C$.

## 4. Superposición de fuerzas · 🟢 NÚCLEO

La ecuación es lineal: si $F_1(t)$ produce $x_1(t)$ y $F_2(t)$ produce $x_2(t)$, la suma $F_1+F_2$ produce $x_1+x_2$. Con varias frecuencias, cada una tiene su
propia amplitud $A(\omega_n)$ y su propio atraso, y **el oscilador amplifica las que están cerca de $\omega_0$**: funciona como un filtro.

Esto importa porque casi ninguna fuerza real es un coseno puro. Una fuerza **periódica** cualquiera se puede escribir como suma de cosenos de
frecuencias $\omega,2\omega,3\omega,\dots$ (es la serie de Fourier de la [U08A](u08a-series-fourier.ipynb)). Una onda cuadrada de frecuencia $\omega$ y amplitud $F_0$, por
ejemplo, es

$$
F(t)=\frac{4F_0}{\pi}\left(\cos\omega t-\frac13\cos3\omega t+\frac15\cos5\omega t-\cdots\right).
$$

Si $\omega=\omega_0/3$, el armónico $3\omega$ cae **justo en la resonancia** y, con $Q$ grande, domina la respuesta: el oscilador vibra a su propia frecuencia aunque
la fuerza se repita tres veces más despacio (ejercicio 7).

```{code-cell}
:tags: [hide-input]
w0, Q = 1.0, 20.0; w = w0 / 3; gamma = w0 / Q
t = np.linspace(0, 4 * 2 * np.pi / w, 4000)
F = np.sign(np.cos(w * t)); x = np.zeros_like(t)
for n in range(1, 200, 2):                                 # suma de las respuestas a cada armónico
    cn = 4 / np.pi * (-1)**((n - 1) // 2) / n
    x += (cn / (w0**2 - (n * w)**2 + 1j * gamma * n * w) * np.exp(1j * n * w * t)).real
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 5), sharex=True)
a1.plot(t, F, color="0.4", lw=1.8); a1.set_ylabel("F / F₀"); a1.set_ylim(-1.4, 1.4)
a1.set_title("fuerza cuadrada con ω = ω₀/3 (Q = 20): la respuesta oscila a ω₀", fontsize=10)
a2.plot(t, x * w0**2, "k", lw=1.6); a2.set_ylabel("x / (F₀/k)"); a2.set_xlabel("t (s), con ω₀ = 1 rad/s")
a2.axhline(0, color="0.5", lw=0.8); plt.tight_layout(); plt.show()
```

En cada período de la fuerza caben tres oscilaciones de la respuesta. Es lo que pasa cuando se empuja un columpio cada dos o tres vueltas: también
funciona, aunque con menos eficacia.

## 5. Impedancia mecánica · 🔵 PROFUNDIZACIÓN

Con la velocidad como variable, $\tilde v=i\omega\tilde A$, la ecuación queda $\left[b+i\left(m\omega-\frac k\omega\right)\right]\tilde v=\tilde F$. El número

$$
Z_m=\frac{\tilde F}{\tilde v}=b+i\left(m\omega-\frac{k}{\omega}\right)
$$

es la **impedancia mecánica**, el análogo exacto de $Z=R+i\left(\omega L-\frac{1}{\omega C}\right)$ con $b\leftrightarrow R$, $m\leftrightarrow L$, $k\leftrightarrow1/C$. En resonancia la parte imaginaria
(la "reactancia") se anula: la masa y el resorte se cancelan y solo queda la fricción. La potencia media es $\frac12\operatorname{Re}(\tilde F\bar{\tilde v})=\frac12|\tilde v|^2b$, como
$\frac12|\tilde I|^2R$ en un circuito. La impedancia vuelve en la [U09](u09-sonido.ipynb), donde decide cuánto de una onda se refleja al pasar de una cuerda a otra.

## Ejercicios

**1 ★.** Una masa de $0.5$ kg en un resorte de $50$ N/m, con $b=1$ kg/s, se fuerza con $F_0=2$ N. Halla $\omega_0$, $\gamma$, $Q$, el desplazamiento estático $F_0/k$ y la
amplitud en resonancia.

<details>
<summary>Solución completa</summary>

$\omega_0=10$ rad/s, $\gamma=2$ s⁻¹, $Q=5$. $F_0/k=4$ cm; en resonancia $A=\frac{F_0}{m\gamma\omega_0}=\frac{2}{0.5\cdot2\cdot10}=0.20$ m $=Q\cdot\frac{F_0}k$ ✓.

</details>

**2 ★ ⏭️** *(repite la sección 1).* El mismo sistema con $\omega=5$ rad/s y con $\omega=20$ rad/s. Halla $A$ y $\delta$ en cada caso.

<details>
<summary>Solución completa</summary>

$\omega=5$: $A=\frac{4}{\sqrt{75^2+10^2}}=5.3$ cm, $\delta=\arctan\frac{10}{75}=7.6°$. $\omega=20$: $A=\frac{4}{\sqrt{300^2+40^2}}=1.3$ cm, $\delta=180°-7.6°=172.4°$.

</details>

**3 ★★.** Muestra que la amplitud es máxima en $\omega_A=\sqrt{\omega_0^2-\gamma^2/2}$, que ese máximo solo existe si $Q>1/\sqrt2$ y que vale $A_{\max}=\frac{F_0}{m\gamma\omega_d}$.

<details>
<summary>Pista 1</summary>

Maximizar $A$ es minimizar $D(u)=(\omega_0^2-u)^2+\gamma^2u$ con $u=\omega^2$.

</details>

<details>
<summary>Solución completa</summary>

$D'(u)=-2(\omega_0^2-u)+\gamma^2=0$ da $u=\omega_0^2-\frac{\gamma^2}2$, que es positivo si $\gamma^2<2\omega_0^2$, es decir $Q>\frac1{\sqrt2}$. Ahí $D=\frac{\gamma^4}4+\gamma^2\omega_0^2-\frac{\gamma^4}2=\gamma^2\left(\omega_0^2-\frac{\gamma^2}4\right)=\gamma^2\omega_d^2$, así que
$A_{\max}=\frac{F_0/m}{\gamma\omega_d}$.

</details>

**4 ★★.** Muestra que la potencia media cae a la mitad de su máximo exactamente en las dos frecuencias $\omega_\pm$ que cumplen $\omega_0^2-\omega^2=\pm\gamma\omega$, y que
$\omega_+-\omega_-=\gamma$ **sin aproximar**.

<details>
<summary>Pista 1</summary>

$\frac{\langle P\rangle}{P_{\max}}=\frac{\gamma^2\omega^2}{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}$ vale $\frac12$ cuando $(\omega_0^2-\omega^2)^2=\gamma^2\omega^2$.

</details>

<details>
<summary>Solución completa</summary>

$\omega^2\pm\gamma\omega-\omega_0^2=0$ tiene raíces positivas $\omega_\mp=\frac{\mp\gamma+\sqrt{\gamma^2+4\omega_0^2}}{2}$. Restando, $\omega_+-\omega_-=\gamma$. (Con la amplitud no sale tan limpio: el ancho a **media amplitud** es
$\approx\gamma\sqrt3$, y el ancho a $A_{\max}/\sqrt2$ es $\gamma$ solo aproximadamente. Por eso $Q$ se define con la potencia.)

</details>

**5 ★★ (con tus números del Lab 11).** Con $f_0=82.5$ kHz: (a) ¿cuál es el ancho a media potencia para $Q=7.07$ y para $Q=4.75$? (b) Si $L$ y $C$ no
cambian, ¿cuánto vale $R_{\text{total}}/R$? (c) Con $Q=4.75$, ¿qué desfase predice la teoría a $83$ kHz? Compáralo con los $4.5°$ medidos.

<details>
<summary>Pista 1</summary>

En un RLC en serie, $\tan\varphi=Q\left(\frac f{f_0}-\frac{f_0}f\right)$ y $\Delta f=f_0/Q$ exacto.

</details>

<details>
<summary>Solución completa</summary>

(a) $11.7$ kHz y $17.4$ kHz. (b) $Q\propto1/R_{\text{total}}$: $7.07/4.75=1.49$. (c) $\frac{83}{82.5}-\frac{82.5}{83}=0.0121$; $\varphi=\arctan(4.75\times0.0121)=3.3°$ (con $Q=7.07$ serían $4.9°$).
La medición, $4.5°$, cae en ese rango: con $0.5$ kHz de diferencia entre $83$ kHz y $f_0$, un error de pocos grados en el osciloscopio es esperable.

</details>

**6 ★★.** Un niño en un columpio de $2.5$ m. (a) ¿Cada cuánto hay que empujarlo para entrar en resonancia? (b) Si se le empuja solo cada **dos**
oscilaciones, ¿sigue habiendo resonancia? Explica con la superposición.

<details>
<summary>Solución completa</summary>

(a) $T=2\pi\sqrt{2.5/9.8}=3.2$ s. (b) Sí. Una serie de empujones con período $2T$ es una fuerza periódica de frecuencia $\omega_0/2$; su serie de Fourier tiene
armónicos en $\omega_0/2,\ \omega_0,\ 3\omega_0/2,\dots$, y el segundo cae en la resonancia. Se transfiere menos energía por unidad de tiempo, pero se transfiere.

</details>

**7 ★★★.** Con la onda cuadrada de la sección 4, $\omega=\omega_0/3$ y $Q=20$: compara la amplitud de la respuesta al armónico fundamental ($\omega_0/3$) con la del
armónico $3\omega=\omega_0$. ¿Cuál domina?

<details>
<summary>Pista 1</summary>

Fundamental: fuerza $\frac{4F_0}{\pi}$ a $\omega_0/3$, lejos de la resonancia: $A_1\approx\frac{4F_0/\pi}{k(1-1/9)}$. Tercer armónico: fuerza $\frac{4F_0}{3\pi}$ justo en resonancia: $A_3=Q\frac{4F_0/(3\pi)}{k}$.

</details>

<details>
<summary>Solución completa</summary>

$A_1=\frac{4F_0}{\pi k}\cdot\frac98=1.43\frac{F_0}k$ y $A_3=\frac{20}{3}\cdot\frac{4F_0}{\pi k}=8.5\frac{F_0}k$. El tercer armónico gana por un factor $\frac{8Q}{27}\approx6$: la masa oscila a $\omega_0$, como
en la figura de la sección 4.

</details>

**8 ★★ (tipo tarea).** La suspensión de un carro tiene $f_0=1.5$ Hz (ejercicio 11 de la U01). Una calle tiene reductores de velocidad cada $10$ m. ¿A qué
velocidad los golpes entran en resonancia con la suspensión?

<details>
<summary>Solución completa</summary>

Los golpes llegan con frecuencia $v/d$. Resonancia si $v/d=f_0$: $v=15$ m/s $=54$ km/h. Más despacio o más rápido, el carro brinca menos (por eso en
algunas calles los reductores se ponen con separaciones distintas).

</details>

**9 ★★★.** Muestra que en estado estacionario $\frac{\langle K\rangle}{\langle U\rangle}=\frac{\omega^2}{\omega_0^2}$ y calcula $\langle E\rangle$ en resonancia. Comprueba que $\frac{\langle E\rangle}{\langle P\rangle}=\frac1\gamma$ en $\omega=\omega_0$.

<details>
<summary>Solución completa</summary>

$\langle K\rangle=\frac14m\omega^2A^2$ y $\langle U\rangle=\frac14kA^2=\frac14m\omega_0^2A^2$. En resonancia $A=\frac{F_0}{m\gamma\omega_0}$ y $\langle E\rangle=\frac12m\omega_0^2A^2=\frac{F_0^2}{2m\gamma^2}$. Con $P_{\max}=\frac{F_0^2}{2m\gamma}$, el
cociente es $\frac1\gamma$: la fuerza reemplaza en un tiempo $\tau$ toda la energía guardada.

</details>

**10 ★★★ (tipo tarea).** Un sismómetro es una masa colgada de un resorte dentro de una caja que se mueve con el suelo, $y(t)=Y\cos\omega t$. (a) Muestra que la
posición **relativa** $z=x-y$ de la masa cumple $\ddot z+\gamma\dot z+\omega_0^2z=\omega^2Y\cos\omega t$. (b) ¿Qué mide $z$ si $\omega\gg\omega_0$? ¿Y si $\omega\ll\omega_0$? (c) ¿Por qué un
sismómetro usa un resorte blando y un acelerómetro (como el del celular) uno muy rígido?

<details>
<summary>Pista 1</summary>

La fuerza del resorte y la fricción dependen de $z$ y $\dot z$: $m\ddot x=-kz-b\dot z$. Escribe $\ddot x=\ddot z+\ddot y$.

</details>

<details>
<summary>Solución completa</summary>

(a) $m(\ddot z+\ddot y)=-kz-b\dot z$ con $\ddot y=-\omega^2Y\cos\omega t$. (b) $Z=\frac{\omega^2Y}{\omega_0^2-\omega^2+i\gamma\omega}$. Si $\omega\gg\omega_0$, $Z\approx-Y$: la masa se queda quieta y la
caja se mueve debajo de ella, así que $z$ mide el **desplazamiento** del suelo. Si $\omega\ll\omega_0$, $Z\approx\frac{\omega^2Y}{\omega_0^2}$, proporcional a la **aceleración** del suelo
($\omega^2Y$). (c) El sismómetro quiere $\omega_0$ por debajo de las frecuencias de los sismos (resorte blando); el acelerómetro quiere $\omega_0$ muy por encima de las
de los movimientos que mide (resorte rígido, un micro-resorte de silicio).

</details>

## Errores comunes

- **Creer que el sistema oscila a $\omega_0$.** En estado estacionario oscila a $\omega$, la de la fuerza. $\omega_0$ solo decide la amplitud y la fase.
- **Poner el máximo de amplitud y el de potencia en el mismo sitio.** La potencia (y la amplitud de la velocidad) es máxima en $\omega_0$; la amplitud de $x$, en
  $\sqrt{\omega_0^2-\gamma^2/2}$.
- **Medir el ancho a media amplitud** en vez de a media potencia: con la amplitud, los puntos están en $A_{\max}/\sqrt2$ (la potencia va como el cuadrado).
- **Signo de la fase.** Con $e^{i\omega t}$ la respuesta va atrasada ($\cos(\omega t-\delta)$, $\delta>0$). Los libros que usan $e^{-i\omega t}$ escriben lo mismo con el signo
  cambiado en el exponente.

## Quiz

```{quiz} U02 · Forzado y resonancia
? Si la fuerza oscila mucho más lento que $\omega_0$, el atraso de la respuesta es aproximadamente:
- [x] $0°$
- [ ] $90°$ :: Eso es en resonancia.
- [ ] $180°$ :: Eso es a frecuencias muy altas.
> A baja frecuencia manda el resorte y $x\approx F/k$, en fase.

? Un oscilador con $Q=10$ tiene desplazamiento estático $F_0/k=1$ cm. ¿Cuántos centímetros oscila si se le fuerza en $\omega=\omega_0$?
= 10
> En resonancia $A=Q\,F_0/k$.

? La potencia media absorbida es máxima en:
- [x] exactamente $\omega_0$
- [ ] $\sqrt{\omega_0^2-\gamma^2/2}$ :: Ese es el máximo de la amplitud de $x$.
- [ ] $\omega_d=\sqrt{\omega_0^2-\gamma^2/4}$ :: Esa es la frecuencia libre amortiguada.
> $\langle P\rangle\propto\frac{\gamma\omega^2}{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}$ es máxima en $\omega_0$ para cualquier $\gamma$.

? Una curva de resonancia tiene su pico en $1000$ Hz y un ancho a media potencia de $20$ Hz. ¿Cuánto vale $Q$?
= 50
> $Q=f_0/\Delta f$.

? En estado estacionario, un oscilador forzado a $\omega$ oscila con frecuencia:
- [x] $\omega$, la de la fuerza
- [ ] $\omega_0$ :: Esa es la natural, la del transitorio sin fricción.
- [ ] $\omega_d$ :: Esa es la del transitorio, que ya se apagó.
> El transitorio se apaga y solo queda $x_p$, a la frecuencia de la fuerza.

? En resonancia ($\omega=\omega_0$), la **velocidad** del oscilador está:
- [x] en fase con la fuerza
- [ ] atrasada $90°$ respecto a la fuerza :: Esa es la posición.
- [ ] en oposición a la fuerza :: Eso pasa a muy alta frecuencia con la posición.
> $x$ va $90°$ atrás y $v$ va $90°$ adelante de $x$: la fuerza siempre hace trabajo positivo.
```

## Tarjetas de repaso

<details>
<summary>🃏 Estado estacionario</summary>

$\tilde A=\frac{F_0/m}{\omega_0^2-\omega^2+i\gamma\omega}$; $A=\frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}}$; $\tan\delta=\frac{\gamma\omega}{\omega_0^2-\omega^2}$; oscila a $\omega$.

</details>

<details>
<summary>🃏 Tres regímenes</summary>

$\omega\ll\omega_0$: $A\approx F_0/k$, $\delta\approx0$ (resorte). $\omega=\omega_0$: $A=QF_0/k$, $\delta=90°$ (fricción). $\omega\gg\omega_0$: $A\approx F_0/m\omega^2$, $\delta\approx180°$ (inercia).

</details>

<details>
<summary>🃏 Energía</summary>

$\langle E\rangle=\frac14mA^2(\omega^2+\omega_0^2)$; $\langle K\rangle/\langle U\rangle=\omega^2/\omega_0^2$. $\langle P\rangle=\frac12m\gamma\omega^2A^2$, máxima en $\omega_0$: $P_{\max}=\frac{F_0^2}{2b}$.

</details>

<details>
<summary>🃏 Ancho y Q</summary>

Lorentziana; ancho a media potencia $\Delta\omega=\gamma$ (exacto); $Q=\omega_0/\Delta\omega=\omega_0\tau$. RLC: $\Delta\omega=R_{\text{total}}/L$.

</details>

<details>
<summary>🃏 Superposición</summary>

Fuerza = suma de cosenos → respuesta = suma de respuestas. El oscilador filtra: amplifica los armónicos cerca de $\omega_0$. $Z_m=b+i(m\omega-k/\omega)$.

</details>

## Para leer más

- **Kleppner-Kolenkow**: el capítulo del **oscilador armónico**, en la parte del oscilador forzado amortiguado: resonancia, ancho y factor $Q$.
- **Alonso-Finn**, vol. 1: el capítulo de **movimiento oscilatorio**, en las secciones de oscilaciones forzadas e impedancia de un oscilador.
- **Alonso-Finn**, vol. 2: el capítulo de **campos electromagnéticos dependientes del tiempo**, en la parte de circuitos oscilantes y del RLC con
  fuente alterna: la versión eléctrica de esta unidad.
- Lecturas estándar que no tienes: French, *Vibraciones y ondas*, el capítulo de vibraciones forzadas y resonancia; Crawford, *Ondas*, la sección
  del oscilador forzado amortiguado.
