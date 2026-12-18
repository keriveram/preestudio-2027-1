# Mini-repaso: unidades SI, prefijos y órdenes de magnitud

**Por qué importa este semestre.** En E&M los números cubren treinta órdenes de magnitud: capacitancias de picofaradios,
cargas de nanocoulombs, campos de microteslas, constantes como $\varepsilon_0=8.854\times10^{-12}$. Un prefijo mal leído da un resultado
mil veces equivocado. Y el **análisis dimensional** es la revisión más barata que existe: si las unidades no cuadran, el
resultado está mal. Este repaso toma unos 25 minutos.

## Ideas clave

**Unidades base** (las del curso): metro (m), kilogramo (kg), segundo (s), amperio (A), kelvin (K). **Derivadas** que se usan todo el
semestre:

| Magnitud | Unidad | En unidades base | Relación útil |
|---|---|---|---|
| fuerza | newton (N) | kg·m/s² | $F=ma$ |
| energía | julio (J) | N·m | $W=Fd$ |
| potencia | vatio (W) | J/s | $P=IV$ |
| carga | culombio (C) | A·s | $Q=It$ |
| potencial | voltio (V) | J/C | $U=qV$ |
| resistencia | ohmio (Ω) | V/A | $V=IR$ |
| capacitancia | faradio (F) | C/V | $Q=CV$ |
| campo magnético | tesla (T) | N/(A·m) | $F=ILB$ |
| inductancia | henrio (H) | V·s/A | $\mathcal E=L\,dI/dt$ |
| frecuencia | hercio (Hz) | 1/s | $\omega=2\pi f$ |

**Prefijos:**

| p | n | μ | m | k | M | G |
|---|---|---|---|---|---|---|
| $10^{-12}$ | $10^{-9}$ | $10^{-6}$ | $10^{-3}$ | $10^{3}$ | $10^{6}$ | $10^{9}$ |
| pico | nano | micro | mili | kilo | mega | giga |

Cuidado: $1\ \mathrm{cm}^2=10^{-4}\ \mathrm m^2$ y $1\ \mathrm{mm}^3=10^{-9}\ \mathrm m^3$: el prefijo también se eleva.

**Análisis dimensional.** Las dos partes de una ecuación, y cada término de una suma, tienen las mismas unidades. Los argumentos
de $e^x$, $\ln x$, $\sin x$ deben ser **adimensionales** (por eso aparece $e^{-t/\tau}$ con $\tau$ en segundos).

**Valores que conviene tener a mano:**

| Cantidad | Valor |
|---|---|
| carga del electrón $e$ | $1.602\times10^{-19}$ C |
| masa del electrón / del protón | $9.11\times10^{-31}$ kg / $1.67\times10^{-27}$ kg |
| $k=\frac1{4\pi\varepsilon_0}$ | $8.99\times10^9$ N·m²/C² |
| $\varepsilon_0$ | $8.854\times10^{-12}$ F/m |
| $\mu_0$ | $1.2566\times10^{-6}$ T·m/A $\approx4\pi\times10^{-7}$ |
| velocidad de la luz $c$ | $3.00\times10^8$ m/s |
| campo magnético terrestre en Bogotá | $\approx30\ \mu$T (medido con un celular en la práctica 8: $30.0\pm0.6\ \mu$T) |
| imán de nevera / resonador de hospital | $\sim10$ mT / $1.5$-$3$ T |
| gravedad en Bogotá | $9.77$ m/s² (un poco menos que $9.81$ por la altura y la latitud) |

## Ejemplos

**Ejemplo 1.** Un condensador de $47\ \mu$F a $12$ V: $Q=CV=47\times10^{-6}\cdot12=5.6\times10^{-4}$ C $=0.56$ mC.

**Ejemplo 2** (análisis dimensional). ¿De qué puede depender el período de un péndulo? De $L$ (m), $g$ (m/s²) y $m$ (kg). La única
combinación con unidades de tiempo es $\sqrt{L/g}$; la masa no puede entrar porque nada más tiene kg. Así, $T=C\sqrt{L/g}$ (y la física
dice $C=2\pi$).

**Ejemplo 3.** ¿Qué unidades tiene $\frac{1}{\sqrt{\mu_0\varepsilon_0}}$? $[\mu_0\varepsilon_0]=\frac{\mathrm{T\,m}}{\mathrm A}\cdot\frac{\mathrm F}{\mathrm m}$, y con $\mathrm T=\frac{\mathrm N}{\mathrm{A\,m}}$, $\mathrm F=\frac{\mathrm C}{\mathrm V}=\frac{\mathrm C^2}{\mathrm J}$ y $\mathrm C=\mathrm{A\,s}$, sale
$\mathrm{s^2/m^2}$: es una velocidad (la de la luz, U12 de E&M).

## Visualización: órdenes de magnitud del campo magnético

Escala logarítmica: cada marca es un factor 10.

```{code-cell}
:tags: [hide-input]
def dibujar_escalas(magnitud="campo magnético (T)"):
    DATOS = {
        "campo magnético (T)": [("cerebro humano", 1e-12), ("variación diurna terrestre", 3e-8),
                                ("Tierra en Bogotá (práctica 8)", 3e-5), ("bobina de la práctica 9 (0.5 A, 15 vueltas)", 9e-5),
                                ("imán de nevera", 1e-2), ("imán de neodimio", 1.2), ("resonancia magnética", 3),
                                ("récord de laboratorio", 45), ("estrella de neutrones", 1e8)],
        "capacitancia (F)": [("electroscopio", 5e-12), ("condensador de la práctica 12", 2e-11), ("cable coaxial, 1 m", 1e-10),
                             ("cerámico típico", 1e-7), ("electrolítico de la práctica 5", 1e-3), ("supercondensador", 10),
                             ("esfera del tamaño de la Tierra", 7e-4)],
        "carga (C)": [("electrón", 1.6e-19), ("frotar una regla", 1e-8), ("condensador de 1 mF a 10 V", 1e-2),
                      ("rayo", 15), ("batería de celular (3000 mAh)", 1.1e4)],
    }
    nombres, valores = zip(*sorted(DATOS[magnitud], key=lambda p: p[1]))
    fig, ax = plt.subplots(figsize=(8, 0.5 * len(nombres) + 1.2))
    ax.barh(range(len(nombres)), valores, color="C0", alpha=0.7)
    ax.set_xscale("log"); ax.set_yticks(range(len(nombres))); ax.set_yticklabels(nombres, fontsize=9)
    ax.set_xlabel(magnitud + " (escala logarítmica)")
    for i, v in enumerate(valores):
        ax.text(v, i, f"  {v:.0e}", va="center", fontsize=8)
    ax.set_xlim(min(valores) / 10, max(valores) * 1e3)
    plt.show()

dibujar_escalas()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_escalas, magnitud=Dropdown(options=["campo magnético (T)", "capacitancia (F)", "carga (C)"]));
```

## Ejercicios

**1 ★.** Convierte: $3.3$ kΩ a Ω, $220$ nF a F, $2.5$ mm² a m², $15\ \mu$T a T.

<details>
<summary>Solución completa</summary>

$3300$ Ω; $2.2\times10^{-7}$ F; $2.5\times10^{-6}$ m²; $1.5\times10^{-5}$ T.

</details>

**2 ★★.** Comprueba que $RC$ tiene unidades de tiempo y que $\frac LR$ también.

<details>
<summary>Pista 1</summary>

$\Omega=\frac VA$, $\mathrm F=\frac CV$, $\mathrm H=\frac{V\,s}{A}$, $\mathrm C=\mathrm{A\,s}$.

</details>

<details>
<summary>Solución completa</summary>

$\Omega\cdot\mathrm F=\frac VA\cdot\frac CV=\frac CA=\mathrm s$. $\frac{\mathrm H}{\Omega}=\frac{V\,s/A}{V/A}=\mathrm s$.

</details>

**3 ★★.** ¿Cuántos electrones hay en $1\ \mu$C? ¿Y en la carga de $1$ nC que deja frotar una regla?

<details>
<summary>Solución completa</summary>

$\frac{10^{-6}}{1.602\times10^{-19}}=6.2\times10^{12}$ electrones; en $1$ nC, $6.2\times10^9$. Muchísimos, pero una fracción ínfima de los $\sim10^{24}$ que tiene la regla.

</details>

## Quiz de control

```{quiz} Unidades y órdenes de magnitud
? ¿Cuántos picofaradios hay en $1$ nF?
= 1000
> $1\ \mathrm{nF}=10^{-9}$ F $=10^3\times10^{-12}$ F.

? En la expresión $e^{-t/\tau}$, la cantidad $\tau$ debe tener unidades de:
- [x] tiempo
- [ ] 1/tiempo :: Entonces $t/\tau$ tendría unidades de tiempo².
- [ ] cualquiera :: El exponente debe ser adimensional.
> El argumento de una exponencial no tiene unidades.

? El campo magnético terrestre en Bogotá es del orden de:
- [x] $30\ \mu$T
- [ ] $30$ mT :: Eso es un imán potente.
- [ ] $30$ T :: Eso supera a un resonador de hospital.
> Se puede medir con el magnetómetro de un celular.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
