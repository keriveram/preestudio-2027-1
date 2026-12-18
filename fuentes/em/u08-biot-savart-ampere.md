# U08 · Biot-Savart y ley de Ampère

**Tiempo estimado:** 3 h · **Prerrequisitos:** la fuerza magnética de la [U07](u07-campo-magnetico-lorentz.ipynb), el
[kit K4](kit4-rotacional.ipynb) (circulación y rotacional) y las integrales con sustitución trigonométrica de la
[U2B de Integral](../integral/u2b-trigonometricas.ipynb).
**Al terminar podrás:** calcular campos magnéticos con la ley de Biot-Savart (alambre recto, espira), usar la ley de
Ampère con simetría (alambre, solenoide, toroide), hallar la fuerza entre alambres y escribir
$\nabla\times\mathbf B=\mu_0\mathbf J$ y $\nabla\cdot\mathbf B=0$.

## La idea · 🟢 NÚCLEO

En la U07 el campo $\mathbf B$ estaba dado. Ahora la pregunta es la otra mitad: **¿qué campo produce una corriente?**
La respuesta tiene la misma estructura que la electrostática, con dos diferencias:

| | Electrostática | Magnetostática |
|---|---|---|
| fuente | carga $dq$ | elemento de corriente $I\,d\mathbf l$ |
| ley "de Coulomb" | $d\mathbf E=\frac{1}{4\pi\varepsilon_0}\frac{dq\,\hat{\mathbf r}}{r^2}$ | $d\mathbf B=\frac{\mu_0}{4\pi}\frac{I\,d\mathbf l\times\hat{\mathbf r}}{r^2}$ (Biot-Savart) |
| ley integral útil con simetría | Gauss: $\oint\mathbf E\cdot d\mathbf a=Q/\varepsilon_0$ | Ampère: $\oint\mathbf B\cdot d\mathbf l=\mu_0I$ |
| forma diferencial | $\nabla\cdot\mathbf E=\rho/\varepsilon_0$, $\nabla\times\mathbf E=\mathbf 0$ | $\nabla\cdot\mathbf B=0$, $\nabla\times\mathbf B=\mu_0\mathbf J$ |

Primera diferencia: el producto cruz. El campo de un trozo de corriente es **perpendicular** a la corriente y a la línea
que va al punto: las líneas de $\mathbf B$ **rodean** las corrientes en vez de salir de ellas. Segunda diferencia: **no hay
cargas magnéticas** (monopolos); las líneas de $\mathbf B$ nunca empiezan ni terminan, y por eso $\nabla\cdot\mathbf B=0$. La constante es
$\mu_0=4\pi\times10^{-7}$ T·m/A (con la definición del SI de 2019 es $1.25663706\times10^{-6}$, muy cerca de ese valor).

## 1. Ley de Biot-Savart · 🟢 NÚCLEO

$$
\boxed{\ \mathbf B(\mathbf r)=\frac{\mu_0}{4\pi}\int\frac{I\,d\mathbf l\times\hat{\boldsymbol{\mathscr r}}}{\mathscr r^2}\ }
$$

donde $\boldsymbol{\mathscr r}$ va del elemento $d\mathbf l$ al punto donde se calcula el campo. Regla práctica de la **mano derecha**: el
pulgar en la dirección de la corriente, los dedos se curvan en la dirección de $\mathbf B$.

### Ejemplo 1 (alambre recto)

Un alambre sobre el eje $z$ con corriente $I$ hacia $+z$; punto a distancia $s$. Para el elemento en $z$:
$|d\mathbf l\times\hat{\boldsymbol{\mathscr r}}|=dz\,\sin\alpha=dz\frac{s}{\mathscr r}$, con $\mathscr r=\sqrt{s^2+z^2}$. Todos los aportes apuntan en $\hat{\boldsymbol\phi}$ (rodeando el alambre):

$$
B=\frac{\mu_0I}{4\pi}\int_{z_1}^{z_2}\frac{s\,dz}{(s^2+z^2)^{3/2}}=\frac{\mu_0I}{4\pi s}\left(\sin\theta_2-\sin\theta_1\right),
$$

con $\theta_{1,2}$ los ángulos con que se ven los extremos desde el punto (sustitución $z=s\tan\theta$, como en la U01). Para un
alambre **infinito** ($\theta\to\pm90°$):

$$
\boxed{\ B=\frac{\mu_0I}{2\pi s}\ }
$$

A $1$ cm de un cable con $10$ A: $B=2\times10^{-4}$ T, unas siete veces el campo terrestre. Por eso una brújula junto a un
cable se desvía (experimento de Ørsted, 1820).

### Ejemplo 2 (espira circular, en el eje)

Espira de radio $a$ con corriente $I$, punto en el eje a altura $z$. Cada $d\mathbf l$ es perpendicular a $\boldsymbol{\mathscr r}$, con
$\mathscr r=\sqrt{a^2+z^2}$. Las componentes perpendiculares al eje se cancelan por simetría y queda la axial, con el factor
$\frac{a}{\mathscr r}$:

$$
B_z=\frac{\mu_0I}{4\pi}\frac{2\pi a}{a^2+z^2}\frac{a}{\sqrt{a^2+z^2}}=\frac{\mu_0Ia^2}{2(a^2+z^2)^{3/2}}.
$$

En el centro: $B=\frac{\mu_0I}{2a}$. Lejos ($z\gg a$): $B\approx\frac{\mu_0}{4\pi}\frac{2\mu}{z^3}$ con $\mu=I\pi a^2$, **la misma forma que el campo de un dipolo
eléctrico** en su eje ($\frac{2kp}{z^3}$): la espira es un **dipolo magnético**.

> 🧪 **Esto lo mediste en el Lab 9 (campo de una bobina plana).** Con bobinas de 5, 10 y 15 espiras de unos 12 cm de diámetro
> y corrientes hasta 0.5 A, el celular midió en el centro un campo proporcional a $NI$, con pendiente
> $(12.6\pm0.2)\ \mu$T/(A·vuelta), igual en las tres series. Restaste el fondo (la lectura con corriente cero, 42-43 μT) gracias
> a la superposición. Con $B=\frac{\mu_0NI}{2a}$ (ejemplo 2) sale $\mu_0=(1.51\pm0.07)\times10^{-6}$ T·m/A, un 20 % por encima de
> $4\pi\times10^{-7}$. Un error igual en las tres series es sistemático. La gráfica de abajo muestra una causa que basta: si el sensor
> queda unos 2.8 cm fuera del centro, en el plano de las espiras, el campo sube un 20 %. El ejercicio 10 rehace la cuenta.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import quad as _quad
_a = 0.06
def _bz_plano(rho):
    f = lambda p: _a * (_a - rho * np.cos(p)) / (_a**2 + rho**2 - 2 * _a * rho * np.cos(p))**1.5
    return _quad(f, 0, 2 * np.pi, limit=200)[0]
_rho = np.linspace(0, 0.045, 120)
_rel = np.array([_bz_plano(r) for r in _rho]) / _bz_plano(0)
fig, eje = plt.subplots(figsize=(7, 3.8))
eje.plot(100 * _rho, _rel, color="C0", lw=2)
eje.axhline(1.2, color="C3", ls="--", lw=1, label="20 % más que en el centro")
eje.axvline(2.8, color="gray", ls=":", lw=1)
eje.set_xlabel("distancia al centro, en el plano de la espira (cm)")
eje.set_ylabel("B / B(centro)")
eje.set_title("Espira de radio 6 cm: el campo crece hacia el alambre")
eje.legend(fontsize=8); plt.show()
```

## 2. Fuerza entre alambres · 🟢 NÚCLEO

El alambre 1 produce en el alambre 2 (a distancia $d$) un campo $\frac{\mu_0I_1}{2\pi d}$; con la U07, la fuerza por unidad de largo
sobre el 2 es

$$
\frac{F}{L}=\frac{\mu_0I_1I_2}{2\pi d}.
$$

**Corrientes paralelas se atraen; antiparalelas se repelen** (al revés que las cargas). Hasta 2019, el amperio se
definía así: la corriente que, en dos alambres paralelos separados $1$ m, produce $2\times10^{-7}$ N por metro.

## 3. Ley de Ampère · 🟢 NÚCLEO

Para el alambre infinito, la circulación en un círculo de radio $s$ alrededor de él es $B\cdot2\pi s=\mu_0I$: **no depende de
$s$**. Eso es general (el [K4](kit4-rotacional.ipynb) muestra por qué: el remolino $1/s$ tiene circulación constante):

$$
\boxed{\ \oint_C\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}\ }
$$

para cualquier curva cerrada $C$, con $I_{\text{enc}}$ la corriente que atraviesa una superficie con borde $C$ (signo por la mano
derecha). Como Gauss, **siempre es cierta pero solo sirve para calcular $B$ con simetría**: hace falta una "curva
amperiana" donde $\mathbf B$ sea tangente con magnitud constante, o perpendicular (no aporta).

### Ejemplo 3 (alambre grueso)

Alambre de radio $R$ con corriente $I$ uniforme. Afuera: $B=\frac{\mu_0I}{2\pi s}$. Adentro, la amperiana de radio $s$ encierra
$I\frac{s^2}{R^2}$: $B=\frac{\mu_0Is}{2\pi R^2}$, que crece linealmente (como el campo eléctrico dentro de un cilindro cargado, U02).

### Ejemplo 4 (solenoide largo)

Un solenoide con $n$ vueltas por metro y corriente $I$. Por simetría (y porque las contribuciones de vueltas
vecinas se cancelan afuera), el campo es axial, uniforme adentro y casi cero afuera. Amperiana: un rectángulo
con un lado de largo $\ell$ adentro, paralelo al eje, y el otro afuera. Solo aporta el lado de adentro:
$B\ell=\mu_0(n\ell)I$:

$$
\boxed{\ B=\mu_0nI\ }\quad\text{(adentro, independiente de la posición)}
$$

Es el "condensador de placas paralelas" del magnetismo: un campo uniforme en una región. Con $n=1000$ vueltas/m y
$I=2$ A: $B=2.5$ mT.

### Ejemplo 5 (toroide)

$N$ vueltas enrolladas en una dona. Amperiana: círculo de radio $s$ dentro del núcleo, que encierra $NI$:
$B=\frac{\mu_0NI}{2\pi s}$ adentro y $0$ afuera. Todo el campo queda atrapado en la dona.

## 4. Forma diferencial · 🟢 NÚCLEO

Con Stokes ([K4](kit4-rotacional.ipynb)), $\oint\mathbf B\cdot d\mathbf l=\iint(\nabla\times\mathbf B)\cdot d\mathbf a$, y como $I_{\text{enc}}=\iint\mathbf J\cdot d\mathbf a$ para **toda**
superficie:

$$
\boxed{\ \nabla\times\mathbf B=\mu_0\mathbf J,\qquad\nabla\cdot\mathbf B=0\ }
$$

La segunda dice que el flujo de $\mathbf B$ por cualquier superficie cerrada es cero: tantas líneas entran como salen.
**Comprobación** dentro del alambre grueso: $\mathbf B=\frac{\mu_0Is}{2\pi R^2}\hat{\boldsymbol\phi}$; en cartesianas, $\mathbf B=\frac{\mu_0I}{2\pi R^2}(-y,x,0)$, cuyo
rotacional es $\frac{\mu_0I}{2\pi R^2}(0,0,2)=\mu_0\frac{I}{\pi R^2}\hat{\mathbf z}=\mu_0\mathbf J$ ✓ (la rotación rígida del K4).

> 🔗 **Conexión con Cálculo Vectorial.** La ley de Ampère en forma integral y en forma diferencial son la misma
> afirmación, traducida por el teorema de Stokes de la [U10 de Vectorial](../vectorial/u10-stokes-gauss.ipynb). La
> comprobación de arriba es un cálculo de rotacional de la [U08](../vectorial/u08-divergencia-rotacional.ipynb). Y que el
> campo de un alambre sea conservativo fuera de él pero tenga circulación no nula alrededor es el ejemplo clásico
> de la [U06](../vectorial/u06-campos-integrales-linea.ipynb) de un campo con rotacional cero en una región **con agujero**.

## Simulación: de una espira a un solenoide

Se calcula $\mathbf B$ con Biot-Savart, sumando numéricamente los aportes de $N$ espiras de radio $1$ repartidas en un largo
$\ell$ (unidades con $\mu_0I=1$). A la izquierda, las líneas de campo en un corte que contiene el eje; a la derecha, $B_z$
sobre el eje comparado con el de un solenoide infinito, $\mu_0nI$, con $n$ el número de espiras por unidad de largo
(el inverso del espaciado, $n=(N-1)/\ell$).

```{code-cell}
:tags: [hide-input]
def campo_espiras(Xp, Zp, N=8, largo=4.0, segmentos=72):
    """B (componentes x, z) en el plano y = 0 de N espiras de radio 1 centradas en el eje z (μ0 I = 1)."""
    zs = np.linspace(-largo / 2, largo / 2, N) if N > 1 else np.array([0.0])
    ph = np.linspace(0, 2 * np.pi, segmentos, endpoint=False)
    dph = 2 * np.pi / segmentos
    lx, ly = np.cos(ph), np.sin(ph)                     # puntos de la espira
    dlx, dly = -np.sin(ph) * dph, np.cos(ph) * dph      # elementos dl
    Bx = np.zeros_like(Xp); Bz = np.zeros_like(Xp)
    P = np.stack([Xp.ravel(), np.zeros(Xp.size), Zp.ravel()], axis=1)[:, None, :]
    for z0 in zs:
        S = np.stack([lx, ly, np.full_like(lx, z0)], axis=1)[None, :, :]
        R = P - S
        r3 = np.linalg.norm(R, axis=2) ** 3 + 1e-9
        dl = np.stack([dlx, dly, np.zeros_like(dlx)], axis=1)[None, :, :]
        dB = np.cross(dl, R) / r3[..., None] / (4 * np.pi)
        Bx += dB[..., 0].sum(axis=1).reshape(Xp.shape)
        Bz += dB[..., 2].sum(axis=1).reshape(Xp.shape)
    return Bx, Bz

def dibujar_solenoide(N=8, largo=4.0):
    x = np.linspace(-3, 3, 61); z = np.linspace(-4, 4, 81)
    X, Z = np.meshgrid(x, z)
    Bx, Bz = campo_espiras(X, Z, N, largo)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 5.2), gridspec_kw={"width_ratios": [1, 1.2]})
    a1.streamplot(X, Z, Bx, Bz, color=np.log10(np.hypot(Bx, Bz) + 1e-6), cmap="viridis", density=1.4, linewidth=0.9)
    zs = np.linspace(-largo / 2, largo / 2, N) if N > 1 else np.array([0.0])
    a1.plot(-np.ones_like(zs), zs, "o", color="C3", ms=5, label="corriente saliendo de la pantalla")
    a1.plot(np.ones_like(zs), zs, "x", color="C3", ms=6, mew=2, label="corriente entrando")
    a1.set_aspect("equal"); a1.set_xlabel("x"); a1.set_ylabel("z (eje)")
    a1.set_title(f"líneas de B de {N} espira(s)", fontsize=10); a1.legend(fontsize=7, loc="lower right")
    ze = np.linspace(-4, 4, 201)
    _, Bze = campo_espiras(np.zeros_like(ze)[:, None], ze[:, None], N, largo)
    a2.plot(ze, Bze.ravel(), "C0", lw=2.5, label="B_z en el eje (Biot-Savart)")
    if N > 1:
        n = (N - 1) / largo
        a2.axhline(n, color="C3", ls="--", label=f"solenoide infinito μ₀nI = {n:.2f}")
        a2.axvspan(-largo / 2, largo / 2, color="C3", alpha=0.07)
    a2.set_xlabel("z"); a2.set_ylabel("B_z (μ₀I = 1)"); a2.legend(fontsize=8)
    a2.set_title("campo sobre el eje", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_solenoide()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_solenoide, N=IntSlider(min=1, max=25, step=1, value=8, description="espiras N"),
         largo=FloatSlider(min=1, max=7, step=0.5, value=4.0, description="largo ℓ"));
```

**Para explorar:**

1. $N=1$: el campo de una espira. De lejos, las líneas son las de un dipolo (compara con el dipolo eléctrico de la U01).
   En el centro, $B_z=\frac{\mu_0I}{2a}=0.5$.
2. $N=25$, $\ell=6$: adentro el campo es casi uniforme y coincide con $\mu_0nI$; afuera casi no hay campo. En los extremos
   cae a **la mitad** (ejercicio 8).
3. Con pocas espiras muy separadas, el campo adentro tiene "ondas": el solenoide ideal es un límite.
4. Las líneas de $\mathbf B$ son cerradas: salen por un extremo, dan la vuelta por afuera y entran por el otro.
   Ninguna empieza ni termina ($\nabla\cdot\mathbf B=0$).

## 5. Potencial vectorial · 🔵 PROFUNDIZACIÓN

Como $\nabla\cdot\mathbf B=0$ y la divergencia de un rotacional siempre es cero, se puede escribir $\mathbf B=\nabla\times\mathbf A$, con $\mathbf A$ el
**potencial vectorial**. Es el análogo de $\mathbf E=-\nabla V$. Con la elección $\nabla\cdot\mathbf A=0$, cada componente de $\mathbf A$ cumple una
ecuación de Poisson, $\nabla^2\mathbf A=-\mu_0\mathbf J$, que tiene la solución

$$
\mathbf A(\mathbf r)=\frac{\mu_0}{4\pi}\int\frac{\mathbf J\,dV}{\mathscr r},
$$

idéntica a la del potencial eléctrico, componente por componente. Para un solenoide, $\mathbf B=0$ afuera pero $\mathbf A\neq0$ (con
$\oint\mathbf A\cdot d\mathbf l=\Phi_B$, por Stokes). En mecánica cuántica eso tiene consecuencias medibles (efecto Aharonov-Bohm):
$\mathbf A$ resulta más fundamental que $\mathbf B$.

> 🔗 **Conexión con Mecánica Analítica I.** En la [U05 de Analítica](../analitica/u05-lagrangiano-em.ipynb), $\mathbf A$ deja de ser opcional: el
> lagrangiano de una carga es $L=\frac12mv^2-qV+q\mathbf v\cdot\mathbf A$, y de él sale la fuerza de Lorentz. La fuerza magnética no se puede escribir con $\mathbf B$
> dentro de un lagrangiano, y el momento que se conserva es $m\mathbf v+q\mathbf A$.

> 🔗 **Conexión con Cálculo Vectorial (Taylor).** El desarrollo de segundo orden de la [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb) en una variable es el de las bobinas de Helmholtz del ejercicio 7 de esta unidad.

## Ejercicios

**1 ★.** ¿Qué campo produce un alambre recto muy largo con $25$ A a $5$ cm?

<details>
<summary>Solución completa</summary>

$B=\frac{\mu_0I}{2\pi s}=\frac{2\times10^{-7}\cdot25}{0.05}=1.0\times10^{-4}$ T.

</details>

**2 ★.** Dos alambres paralelos separados $10$ cm llevan $20$ A y $30$ A en sentidos opuestos. ¿Qué fuerza por metro
sienten? ¿Se atraen o se repelen?

<details>
<summary>Solución completa</summary>

$\frac FL=\frac{2\times10^{-7}\cdot20\cdot30}{0.1}=1.2\times10^{-3}$ N/m; se repelen.

</details>

**3 ★ ⏭️** *(repite el Ejemplo 4).* Un solenoide de $30$ cm con $600$ vueltas lleva $1.5$ A. ¿Cuánto vale $B$ adentro?

<details>
<summary>Solución completa</summary>

$n=2000$ m⁻¹; $B=4\pi\times10^{-7}\cdot2000\cdot1.5=3.8$ mT.

</details>

**4 ★★.** Un alambre forma un cuadrado de lado $a$ con corriente $I$. Halla $B$ en el centro.

<details>
<summary>Pista 1</summary>

Usa el alambre finito: cada lado está a distancia $a/2$ del centro y se ve con ángulos $\pm45°$.

</details>

<details>
<summary>Solución completa</summary>

Cada lado: $\frac{\mu_0I}{4\pi(a/2)}(\sin45°+\sin45°)=\frac{\sqrt2\mu_0I}{2\pi a}$. Los cuatro apuntan igual: $B=\frac{2\sqrt2\mu_0I}{\pi a}\approx0.90\frac{\mu_0I}{a}$.
(Una espira circular de diámetro $a$ daría $\frac{\mu_0I}{a}$: parecido.)

</details>

**5 ★★.** Un **cable coaxial**: conductor interior de radio $a$ con corriente $I$ hacia $+z$ y conductor exterior (cáscara
delgada de radio $b$) con $I$ de vuelta. Halla $B(s)$ en todas partes.

<details>
<summary>Solución completa</summary>

$s<a$: $\frac{\mu_0Is}{2\pi a^2}$. $a<s<b$: $\frac{\mu_0I}{2\pi s}$. $s>b$: $I_{\text{enc}}=0$, $B=0$. Como en el coaxial eléctrico de la U02, el campo queda adentro.

</details>

**6 ★★.** Una espira circular de radio $5$ cm con $3$ A. (a) ¿Cuánto vale $B$ en el centro? (b) ¿Y en el eje a $5$ cm del
centro? (c) ¿Cuál es su momento magnético?

<details>
<summary>Solución completa</summary>

(a) $\frac{\mu_0I}{2a}=3.77\times10^{-5}$ T. (b) $\frac{\mu_0Ia^2}{2(2a^2)^{3/2}}=\frac{\mu_0I}{2a}\cdot\frac{1}{2^{3/2}}=1.33\times10^{-5}$ T. (c) $\mu=I\pi a^2=0.0236$ A·m².

</details>

**7 ★★★ (tipo complemento: bobinas de Helmholtz).** Dos espiras coaxiales de radio $a$, con la misma corriente $I$ en el mismo
sentido, están en $z=\pm\frac b2$. (a) Usa el ejemplo 2 para escribir $B_z(z)$ en el eje. (b) Desarrolla $B_z(z)$ en serie de Taylor
alrededor de $z=0$ hasta orden 2. ¿Por qué no hay términos de orden impar? (c) Halla la separación $b$ que anula el término
cuadrático. (d) Mira la gráfica de abajo: ¿qué pasa en el centro con $b<a$ y con $b>a$?

<details>
<summary>Pista 1</summary>

Con $f(u)=(a^2+u^2)^{-3/2}$, el campo es $\frac{\mu_0Ia^2}{2}\left[f\left(z-\frac b2\right)+f\left(z+\frac b2\right)\right]$. Desarrolla cada término alrededor de
$\mp\frac b2$: los términos con $f'$ se cancelan.

</details>

<details>
<summary>Pista 2</summary>

$f''(u)=3(a^2+u^2)^{-7/2}(4u^2-a^2)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $B_z(z)=\frac{\mu_0Ia^2}{2}\left[f\left(z-\frac b2\right)+f\left(z+\frac b2\right)\right]$.
(b) $f$ es par, así que $B_z$ es par en $z$ y solo sobreviven potencias pares. Con $f\left(\pm\frac b2+z\right)\approx f\left(\frac b2\right)\pm f'\left(\frac b2\right)z+\frac12f''\left(\frac b2\right)z^2$:

$$
B_z(z)\approx B_z(0)\left[1+\frac32\,\frac{b^2-a^2}{\left(a^2+b^2/4\right)^2}\,z^2\right],\qquad B_z(0)=\frac{\mu_0Ia^2}{\left(a^2+b^2/4\right)^{3/2}} .
$$

(c) El término cuadrático se anula con $b=a$: es la **condición de Helmholtz**. Entonces el primer término que queda es de
orden 4 y el campo es uniforme a menos del 1 % en buena parte de la región central.
(d) Con $b<a$ el coeficiente es negativo: el campo es máximo en el centro y cae hacia los lados. Con $b>a$ es positivo: el
centro es un mínimo local entre dos picos, uno en cada espira. Helmholtz es la frontera entre los dos casos. Es la misma
cuenta del Taylor de segundo orden de [Integral U5B](../integral/u5b-potencias-taylor.ipynb) (en varias variables, la
sección 2 de la [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb)), y estas bobinas son las que se usan
para producir campos uniformes, por ejemplo en el experimento de $e/m$. Tu bobina del Lab 9 era una sola espira múltiple: su
campo en el eje cae desde el centro como el caso $b\to0$.

</details>

```{code-cell}
:tags: [hide-input]
fig, eje = plt.subplots(figsize=(7.5, 4))
z = np.linspace(-1.5, 1.5, 600)
f = lambda u: (1 + u**2) ** -1.5
for b, color in [(0.6, "C1"), (1.0, "C0"), (1.4, "C2")]:
    B = f(z - b / 2) + f(z + b / 2)
    eje.plot(z, B / B[300], color=color, lw=2, label=f"b/a = {b}")
eje.set_xlabel("z / a"); eje.set_ylabel("B(z) / B(0)")
eje.set_title("Dos espiras coaxiales: campo en el eje para tres separaciones")
eje.set_ylim(0, 1.3); eje.legend(fontsize=8); plt.show()
```

**8 ★★★ ⏭️.** Para un solenoide de largo finito, integra los campos de las espiras en el eje para mostrar que
$B=\frac{\mu_0nI}{2}(\cos\alpha_1-\cos\alpha_2)$, con $\alpha_{1,2}$ los ángulos con que se ven los bordes. ¿Cuánto vale en el borde de
un solenoide muy largo?

<details>
<summary>Solución completa</summary>

Una franja $dz'$ tiene $n\,dz'$ espiras: $dB=\frac{\mu_0nIa^2\,dz'}{2(a^2+(z-z')^2)^{3/2}}$. Con $z-z'=a\cot\alpha$ la integral da $\frac{\mu_0nI}{2}\int\sin\alpha\,d\alpha$, y sale
la fórmula. En el borde de uno muy largo, un ángulo es $90°$ y el otro $180°$ (o $0°$): $B=\frac{\mu_0nI}{2}$, la mitad
(como se ve en la simulación).

</details>

**9 ★★.** Una lámina infinita en el plano $xy$ lleva una corriente superficial $\mathbf K=K\hat{\mathbf x}$ (amperios por metro de ancho).
Con Ampère, halla $\mathbf B$ arriba y abajo de la lámina.

<details>
<summary>Solución completa</summary>

Por simetría, $\mathbf B$ es paralelo a $\pm\hat{\mathbf y}$, opuesto arriba y abajo. Rectángulo que atraviesa la lámina, de ancho $\ell$ en $y$: $2B\ell=\mu_0K\ell$,
así que $B=\frac{\mu_0K}{2}$: $-\hat{\mathbf y}$ arriba, $+\hat{\mathbf y}$ abajo. Es el "plano cargado" del magnetismo; dos láminas opuestas forman un
solenoide aplanado.

</details>

**10 ★★ (con tus números, Lab 9).** (a) Con $B=\frac{\mu_0NI}{2a}$ y $a=6$ cm, ¿qué pendiente $B/(NI)$ esperabas con
$\mu_0=4\pi\times10^{-7}$ T·m/A? (b) A partir de la pendiente medida, $(12.6\pm0.2)\ \mu$T/(A·vuelta), recalcula $\mu_0$ y su
incertidumbre (supón el radio exacto). (c) ¿Por qué una desviación que es igual en las tres series no puede ser ruido?

<details>
<summary>Solución completa</summary>

(a) $\frac{\mu_0}{2a}=\frac{1.2566\times10^{-6}}{0.12}=10.47\ \mu$T/(A·vuelta).
(b) $\mu_0=2a\cdot\text{pendiente}=0.12\times12.6\times10^{-6}=1.51\times10^{-6}$ T·m/A, con incertidumbre $0.12\times0.2\times10^{-6}\approx0.02\times10^{-6}$ solo
por la pendiente. El informe da $\pm0.07$ porque también incluye la incertidumbre del radio. El cociente $\frac{12.6}{10.47}=1.20$ es
el 20 %.
(c) El ruido sube unas lecturas y baja otras; un factor multiplicativo igual en todas las series apunta a algo fijo del
montaje: la posición del sensor (la gráfica de arriba), el radio efectivo o materiales magnéticos cerca.

</details>

## Errores comunes

- **Dirección de $\mathbf B$.** Rodea la corriente (mano derecha), no apunta hacia ella ni sale de ella.
- **Usar Ampère sin simetría** (por ejemplo, para un alambre finito o una espira). La ley es cierta, pero $B$ no sale de
  la integral.
- **Contar mal la corriente encerrada:** en un solenoide, una amperiana de largo $\ell$ encierra $n\ell I$, no $I$; en un toroide,
  $NI$.
- **Paralelas se atraen.** Al revés que las cargas del mismo signo: es fácil confundirlo.

## Quiz

```{quiz} U08 · Biot-Savart y ley de Ampère
? El campo magnético de un alambre recto infinito a distancia $s$ es proporcional a:
- [x] $1/s$
- [ ] $1/s^2$ :: Esa es una carga puntual (o un elemento de corriente aislado).
- [ ] $s$ :: Eso es dentro de un alambre grueso.
> $B=\mu_0I/(2\pi s)$.

? Dos alambres paralelos con corrientes en el mismo sentido:
- [x] se atraen
- [ ] se repelen :: Las corrientes antiparalelas se repelen.
- [ ] no interactúan :: Son neutros, pero sí interactúan magnéticamente.
> Corrientes paralelas se atraen.

? Un solenoide tiene $500$ vueltas por metro y lleva $4$ A. ¿Cuánto vale $B$ adentro, en mT? (Usa $\mu_0=4\pi\times10^{-7}$.)
= 4*pi*0.2 ~ 1%
> $B=\mu_0nI=4\pi\times10^{-7}\cdot2000=2.51$ mT.

? $\nabla\cdot\mathbf B=0$ significa que:
- [x] no hay cargas magnéticas: las líneas de $\mathbf B$ no empiezan ni terminan
- [ ] el campo magnético es conservativo :: Eso sería $\nabla\times\mathbf B=0$, que es falso donde hay corriente.
- [ ] el campo magnético es uniforme :: No: el de un alambre no lo es y tiene divergencia cero.
> El flujo de $\mathbf B$ por cualquier superficie cerrada es cero.

? Dentro de un alambre de radio $R$ con corriente uniforme, a distancia $R/2$ del eje, el campo vale (en unidades del campo en la superficie):
= 1/2
> Adentro, $B\propto s$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Biot-Savart</summary>

$d\mathbf B=\frac{\mu_0}{4\pi}\frac{I\,d\mathbf l\times\hat{\boldsymbol{\mathscr r}}}{\mathscr r^2}$; $\mu_0=4\pi\times10^{-7}$ T·m/A. Mano derecha: $\mathbf B$ rodea la corriente.

</details>

<details>
<summary>🃏 Campos clave</summary>

Alambre $\frac{\mu_0I}{2\pi s}$. Espira (centro) $\frac{\mu_0I}{2a}$; eje $\frac{\mu_0Ia^2}{2(a^2+z^2)^{3/2}}$. Solenoide $\mu_0nI$. Toroide $\frac{\mu_0NI}{2\pi s}$.

</details>

<details>
<summary>🃏 Ampère</summary>

$\oint\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}$ (útil con simetría); $\nabla\times\mathbf B=\mu_0\mathbf J$.

</details>

<details>
<summary>🃏 Fuerza entre alambres</summary>

$\frac FL=\frac{\mu_0I_1I_2}{2\pi d}$; paralelas se atraen, antiparalelas se repelen.

</details>

<details>
<summary>🃏 Sin monopolos</summary>

$\nabla\cdot\mathbf B=0$; $\oint\mathbf B\cdot d\mathbf a=0$; $\mathbf B=\nabla\times\mathbf A$. La espira es un dipolo magnético $\mu=IA$.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: en el capítulo de **campos magnéticos estáticos**, el campo de una corriente rectilínea y
  de una espira, la **ley de Ampère** y la fuerza entre corrientes.
- **Marsden-Tromba** y **Stewart** (*Cálculo de varias variables*): las secciones del **teorema de Stokes**, que traen
  la ley de Ampère entre sus aplicaciones.
- Lecturas estándar que no tienes: Purcell, el capítulo de campo magnético (con la derivación relativista de la
  fuerza entre corrientes); Griffiths, las secciones de Biot-Savart y de la divergencia y el rotacional de $\mathbf B$.
