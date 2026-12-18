# U02 · Ley de Gauss

**Tiempo estimado:** 3 h · **Prerrequisitos:** el campo eléctrico de la [U01](u01-coulomb-campo.ipynb), el
flujo del [kit K1](kit1-flujo.ipynb) y la divergencia del [kit K2](kit2-divergencia.ipynb).
**Al terminar podrás:** enunciar la ley de Gauss, escoger la superficie gaussiana adecuada para
distribuciones con simetría esférica, cilíndrica o plana, calcular con ella el campo en pocas líneas, y
pasar de la forma integral a la diferencial $\nabla\cdot\mathbf E=\rho/\varepsilon_0$.

## La idea · 🟢 NÚCLEO

En la U01 el campo de una varilla infinita costó una sustitución trigonométrica, y el de un plano, una
integral doble. Con la ley de Gauss, cada uno cabe en un renglón. La ley dice:

$$
\boxed{\ \oint_S\mathbf E\cdot d\mathbf a=\frac{Q_{\text{enc}}}{\varepsilon_0}\ }
$$

**para toda superficie cerrada $S$**, donde $Q_{\text{enc}}$ es la carga que hay adentro. No es una ley nueva:
es la ley de Coulomb vista con otros ojos (el K1 mostró por qué: el flujo de una carga puntual por
cualquier superficie que la rodee es $q/\varepsilon_0$, y la superposición hace el resto).

**Siempre es cierta, pero solo a veces es útil.** Sirve para *calcular* $\mathbf E$ cuando la simetría
permite sacarlo de la integral: si en la superficie gaussiana $\mathbf E$ es perpendicular y de magnitud
constante, el flujo es $E\cdot(\text{área})$, y se despeja $E$. Hay exactamente tres simetrías que lo
permiten: **esférica, cilíndrica y plana**.

## 1. La receta · 🟢 NÚCLEO

1. **Simetría.** ¿Hacia dónde puede apuntar $\mathbf E$ y de qué variable puede depender? (Argumento
   típico: si girar o desplazar la distribución la deja igual, el campo también debe quedar igual.)
2. **Superficie gaussiana.** Una superficie cerrada, imaginaria, que pase por el punto donde quieres $E$,
   en cuyas partes $\mathbf E$ sea **perpendicular con magnitud constante** o **paralelo** (aporta cero).
3. **Flujo:** $\oint\mathbf E\cdot d\mathbf a=E\cdot A_\perp$, con $A_\perp$ el área de las partes perpendiculares.
4. **Carga encerrada:** $Q_{\text{enc}}=\iiint\rho\,dV$ solo sobre la parte de la distribución que queda
   adentro (con simetría esférica, $dV=4\pi r^2\,dr$; con cilíndrica, $dV=2\pi sL\,ds$).
5. **Despeja** $E$ y **revisa** límites: lejos, ¿parece una carga puntual (o un hilo, o un plano)?

| Simetría | Superficie gaussiana | Flujo | Ejemplo |
|---|---|---|---|
| esférica | esfera concéntrica de radio $r$ | $E\cdot4\pi r^2$ | esfera cargada, cáscara |
| cilíndrica | cilindro coaxial de radio $s$ y largo $L$ (las tapas no aportan) | $E\cdot2\pi sL$ | hilo, cilindro, cable coaxial |
| plana | "caja de pastillas": cilindro corto que atraviesa el plano | $E\cdot2A$ (dos tapas) | plano, placa gruesa |

## 2. Simetría esférica · 🟢 NÚCLEO

### Ejemplo 1 (esfera maciza con carga uniforme)

Esfera de radio $R$ con carga $Q$ repartida uniformemente: $\rho=\frac{Q}{\frac43\pi R^3}$. Por simetría,
$\mathbf E=E(r)\,\hat{\mathbf r}$. Gaussiana: esfera de radio $r$.

- **Afuera** ($r\ge R$): $Q_{\text{enc}}=Q$, así que $E\cdot4\pi r^2=\frac{Q}{\varepsilon_0}$ y $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$: **igual que una
  carga puntual en el centro**.
- **Adentro** ($r<R$): $Q_{\text{enc}}=Q\frac{r^3}{R^3}$, así que $E=\dfrac{Q\,r}{4\pi\varepsilon_0R^3}=\dfrac{\rho\,r}{3\varepsilon_0}$: crece
  **linealmente** desde cero en el centro.

El campo es continuo en $r=R$ y máximo ahí. (El mismo cálculo para la gravedad dice que dentro de un
planeta uniforme $g\propto r$; ejercicio 10.)

### Ejemplo 2 (cáscara esférica)

Carga $Q$ en una cáscara delgada de radio $R$. Afuera, igual que antes. **Adentro, $Q_{\text{enc}}=0$ y $E=0$**
en todo el interior. Es el "teorema de la cáscara" de Newton, que a él le costó geometría muy fina. La
razón: desde cualquier punto interior, la carga que está cerca (pero ocupa poca área del cielo) y la
que está lejos (pero ocupa mucha) se compensan exactamente, gracias al $1/r^2$.

## 3. Simetría cilíndrica · 🟢 NÚCLEO

### Ejemplo 3 (hilo infinito)

Hilo con densidad $\lambda$. Por simetría (girar alrededor del hilo o desplazarse a lo largo de él no
cambia nada), $\mathbf E=E(s)\,\hat{\mathbf s}$, radial desde el eje. Gaussiana: cilindro coaxial de radio $s$ y
largo $L$. En las tapas, $\mathbf E$ es paralelo a la superficie: no aportan. En la pared, $E$ es constante:

$$
E\cdot2\pi sL=\frac{\lambda L}{\varepsilon_0}\quad\Longrightarrow\quad E=\frac{\lambda}{2\pi\varepsilon_0\,s}.
$$

Es el resultado de la U01 (Ejemplo 3 con $L\to\infty$), sin integrar. $L$ se cancela, como debe ser.

### Ejemplo 4 (cilindro macizo)

Cilindro infinito de radio $a$ con densidad uniforme $\rho$. Afuera, como un hilo con $\lambda=\rho\pi a^2$:
$E=\frac{\rho a^2}{2\varepsilon_0s}$. Adentro, $Q_{\text{enc}}=\rho\pi s^2L$ y $E=\frac{\rho\,s}{2\varepsilon_0}$. Es el último campo de la
simulación del K2.

## 4. Simetría plana · 🟢 NÚCLEO

### Ejemplo 5 (plano infinito)

Plano con densidad $\sigma$. Por simetría, $\mathbf E$ es perpendicular al plano, apunta alejándose de él (si
$\sigma>0$) y tiene la misma magnitud a ambos lados a la misma distancia. Gaussiana: una "caja de pastillas"
de tapas de área $A$, una a cada lado. Por la pared lateral no hay flujo; por cada tapa sale $EA$:

$$
2EA=\frac{\sigma A}{\varepsilon_0}\quad\Longrightarrow\quad E=\frac{\sigma}{2\varepsilon_0}.
$$

Otra vez el resultado de la U01 (disco con $a\to\infty$), en un renglón. Con dos planos de $+\sigma$ y $-\sigma$:
$E=\sigma/\varepsilon_0$ entre ellos y $0$ afuera (superposición): el condensador de la U04.

> 🔗 **Conexión con Cálculo Vectorial.** La carga encerrada es una integral triple: con simetría esférica,
> $Q_{\text{enc}}=\int_0^r\rho(r')\,4\pi r'^2\,dr'$, como en la [U05 de Vectorial](../vectorial/u05-triples-cambio-variables.ipynb);
> el flujo por las superficies gaussianas es la integral de superficie de la
> [U09](../vectorial/u09-integrales-superficie.ipynb); y el paso a la forma diferencial (sección 5) es el teorema
> de la divergencia de la [U10](../vectorial/u10-stokes-gauss.ipynb).

## Simulación: el campo de distribuciones con simetría esférica

Escoge un perfil de densidad de carga $\rho(r)$ (todos dentro de $r\le1$, salvo la nube del átomo, que se
desvanece exponencialmente; unidades con $\varepsilon_0=1$) y el
radio $r_G$ de la esfera gaussiana. A la izquierda, un corte de la distribución (rojo: carga positiva;
azul: negativa) con la esfera gaussiana. En el centro, la carga encerrada $Q_{\text{enc}}(r)$. A la derecha,
$E(r)=\frac{Q_{\text{enc}}(r)}{4\pi r^2}$: así de directo es Gauss cuando hay simetría.

```{code-cell}
:tags: [hide-input]
def _cascara(r, signo=1.0):
    return np.where((r > 0.95) & (r <= 1), signo / (4 * np.pi / 3 * (1 - 0.95**3)), 0.0)

PERFILES = {   # densidad ρ(r) y carga puntual en el centro
    "esfera uniforme (Q = 1)": (lambda r: np.where(r <= 1, 3 / (4 * np.pi), 0.0), 0.0),
    "cáscara delgada (Q = 1)": (lambda r: _cascara(r), 0.0),
    "ρ ∝ (1 − r), más densa en el centro (Q = 1)": (lambda r: np.where(r <= 1, 3 / np.pi * (1 - r), 0.0), 0.0),
    "ρ ∝ r, más densa afuera (Q = 1)": (lambda r: np.where(r <= 1, r / np.pi, 0.0), 0.0),
    "carga central +1 y cáscara −1": (lambda r: _cascara(r, -1.0), 1.0),
    "átomo de H: protón + nube e^(−2r/a), a = 0.3": (lambda r: -np.exp(-2 * r / 0.3) / (np.pi * 0.3**3), 1.0),
}

def dibujar_gauss_esferico(perfil="esfera uniforme (Q = 1)", rG=0.6):
    rho, Q0 = PERFILES[perfil]
    r = np.linspace(1e-4, 2.5, 5001)
    dQ = 4 * np.pi * r**2 * rho(r)
    Qenc = Q0 + np.concatenate([[0], np.cumsum((dQ[1:] + dQ[:-1]) / 2 * np.diff(r))])   # trapecios
    E = Qenc / (4 * np.pi * r**2)
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(13.5, 4.4), gridspec_kw={"width_ratios": [1.1, 1, 1]})

    g = np.linspace(-1.6, 1.6, 321)
    X, Y = np.meshgrid(g, g)
    D = rho(np.hypot(X, Y))
    lim = max(np.max(np.abs(D)), 1e-9)
    a1.imshow(D, extent=[-1.6, 1.6, -1.6, 1.6], origin="lower", cmap="RdBu_r", vmin=-lim, vmax=lim)
    if Q0:
        a1.plot(0, 0, "o", color="C3", ms=9, mec="k")
    t = np.linspace(0, 2 * np.pi, 300)
    a1.plot(rG * np.cos(t), rG * np.sin(t), "--", color="C2", lw=2.5, label=f"esfera gaussiana r = {rG:.1f}")
    a1.set_aspect("equal"); a1.set_xlabel("x"); a1.set_ylabel("y")
    a1.legend(loc="upper right", fontsize=8); a1.set_title("densidad de carga (corte)", fontsize=10)

    i = np.searchsorted(r, rG)
    a2.plot(r, Qenc, "k", lw=2)
    a2.plot(rG, Qenc[i], "o", color="C2", ms=9)
    a2.axhline(0, color="0.5", lw=0.8); a2.axvline(1, color="0.6", ls=":", lw=1)
    a2.set_xlabel("r"); a2.set_ylabel("Q_enc(r)"); a2.set_title(f"carga encerrada: Q_enc({rG:.1f}) = {Qenc[i]:.3f}", fontsize=10)
    a2.grid(alpha=0.3)

    a3.plot(r, E, "C3", lw=2, label="E(r) = Q_enc / (4π r²)")
    if abs(Qenc[-1]) > 1e-3:
        a3.plot(r[r > 1], Qenc[-1] / (4 * np.pi * r[r > 1] ** 2), "k:", lw=1.5, label="carga puntual Q/(4π r²)")
    a3.plot(rG, E[i], "o", color="C2", ms=9)
    a3.axhline(0, color="0.5", lw=0.8); a3.axvline(1, color="0.6", ls=":", lw=1)
    a3.set_ylim(min(-0.05, 1.2 * E[r > 0.05].min()), max(0.12, 1.2 * np.max(E[r > 0.05])) if not Q0 else 0.6)
    a3.set_xlabel("r"); a3.set_ylabel("E(r)")
    a3.set_title(f"flujo 4πr²E = {4 * np.pi * rG**2 * E[i]:.3f} = Q_enc", fontsize=10)
    a3.legend(fontsize=8); a3.grid(alpha=0.3)
    plt.tight_layout(); plt.show()

dibujar_gauss_esferico()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_gauss_esferico, perfil=Dropdown(options=list(PERFILES)),
         rG=FloatSlider(min=0.1, max=2.4, step=0.1, value=0.6, description="r_G"));
```

**Para explorar:**

1. Esfera uniforme: $E$ crece en línea recta hasta $r=1$ y luego cae como $1/r^2$. Afuera coincide con la
   línea punteada: desde afuera, la esfera es una carga puntual.
2. Cáscara: adentro, $Q_{\text{enc}}=0$ y $E=0$. Afuera, la misma curva que la esfera uniforme: Gauss no
   distingue cómo está repartida la carga mientras tenga la misma simetría.
3. $\rho\propto(1-r)$: el máximo del campo ya no está en el borde sino adentro, en $r=2/3$ (ejercicio 8).
4. Carga central y cáscara opuesta: afuera $E=0$. Es la idea del **blindaje** (U04).
5. Átomo de hidrógeno: lejos del núcleo, la nube encierra casi toda la carga del protón y el campo cae
   **mucho** más rápido que $1/r^2$: un átomo neutro casi no produce campo afuera.

## 5. La forma diferencial · 🟢 NÚCLEO

Con el teorema de la divergencia ([K2](kit2-divergencia.ipynb)),
$\oint_S\mathbf E\cdot d\mathbf a=\iiint_V\nabla\cdot\mathbf E\,dV$; y $Q_{\text{enc}}=\iiint_V\rho\,dV$. Como la ley de Gauss vale para
**todo** volumen $V$, los integrandos tienen que ser iguales:

$$
\boxed{\ \nabla\cdot\mathbf E=\frac{\rho}{\varepsilon_0}\ }
$$

Es la primera de las cuatro ecuaciones de Maxwell (U12). La forma integral sirve para **calcular** campos
con simetría; la diferencial dice qué pasa **en cada punto** y vale aunque no haya simetría.

### Ejemplo 6 (comprobación)

Esfera uniforme por dentro: $\mathbf E=\frac{\rho}{3\varepsilon_0}\mathbf r$ y $\nabla\cdot\mathbf r=3$, así que $\nabla\cdot\mathbf E=\frac{\rho}{\varepsilon_0}$ ✓.
Por fuera: $\mathbf E\propto\hat{\mathbf r}/r^2$, de divergencia cero, y ahí $\rho=0$ ✓.

**Lo que Gauss no puede hacer.** Para un cubo con carga uniforme, un disco finito o un dipolo, la ley
sigue siendo cierta, pero no hay superficie donde $E$ sea constante y perpendicular: no se puede despejar
$E$. Para esos casos queda la integral de la U01 o el potencial de la U03.

## 6. Densidades no uniformes · 🔵 PROFUNDIZACIÓN

Con simetría esférica, cualquier $\rho(r)$ se maneja igual: $Q_{\text{enc}}(r)=\int_0^r\rho(r')\,4\pi r'^2\,dr'$ y
$E(r)=\frac{Q_{\text{enc}}(r)}{4\pi\varepsilon_0r^2}$. Al revés, si se conoce $E(r)$, la densidad sale de la forma
diferencial en esféricas: $\rho=\varepsilon_0\frac{1}{r^2}\frac{d}{dr}(r^2E)$.

Un caso físico importante es el **átomo de hidrógeno** en su estado fundamental: un protón rodeado por una
"nube" de carga electrónica con $\rho(r)=-\frac{e}{\pi a^3}e^{-2r/a}$ ($a=0.529\times10^{-10}$ m, el radio de Bohr). La
carga encerrada resulta $Q_{\text{enc}}(r)=e\,e^{-2r/a}\left(1+\frac{2r}{a}+\frac{2r^2}{a^2}\right)$ (ejercicio 9): el campo del protón
queda **apantallado** por la nube y desaparece exponencialmente lejos del átomo.

> 🔗 **Conexión con Oscilaciones y Ondas.** Un objeto que cae por un túnel que atraviesa una esfera uniforme siente una fuerza lineal en $r$ (por Gauss) y oscila como un resorte: el oscilador de la [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb).

## Ejercicios

**1 ★.** Dentro de una superficie cerrada hay cargas de $+3$ nC y $-5$ nC; afuera hay una de $+7$ nC. ¿Cuál es el
flujo eléctrico por la superficie?

<details>
<summary>Solución completa</summary>

Solo cuenta la de adentro: $\Phi=\frac{-2\times10^{-9}}{8.854\times10^{-12}}=-226$ N·m²/C. La de afuera cambia el campo en la superficie,
pero no el flujo neto.

</details>

**2 ★.** Una esfera de radio $10$ cm tiene $5$ nC repartidos uniformemente en su volumen. Halla $E$ a $5$ cm y a
$20$ cm del centro.

<details>
<summary>Solución completa</summary>

Adentro: $E=\frac{kQr}{R^3}=\frac{8.99\times10^9\cdot5\times10^{-9}\cdot0.05}{0.1^3}=2.25\times10^3$ N/C. Afuera:
$E=\frac{kQ}{r^2}=\frac{44.9}{0.04}=1.12\times10^3$ N/C.

</details>

**3 ★.** Un hilo muy largo tiene $2\ \mu$C/m. ¿Qué campo produce a $10$ cm?

<details>
<summary>Solución completa</summary>

$E=\frac{\lambda}{2\pi\varepsilon_0s}=\frac{2\times10^{-6}}{2\pi\cdot8.854\times10^{-12}\cdot0.1}=3.6\times10^5$ N/C, radial.

</details>

**4 ★★.** Un **cable coaxial** tiene un conductor interior (cilindro de radio $a$) con carga $+\lambda$ por unidad de
longitud y uno exterior (cáscara cilíndrica de radio $b>a$) con $-\lambda$. Halla $E$ para $s<a$, $a<s<b$ y $s>b$.

<details>
<summary>Pista 1</summary>

En un conductor en equilibrio la carga está en la superficie y el campo adentro es cero (U04). Usa
cilindros gaussianos en las tres regiones.

</details>

<details>
<summary>Solución completa</summary>

$s<a$: $Q_{\text{enc}}=0$, $E=0$. $a<s<b$: $E=\frac{\lambda}{2\pi\varepsilon_0s}$. $s>b$: $Q_{\text{enc}}=\lambda L-\lambda L=0$, $E=0$. El campo queda
confinado entre los conductores: por eso los cables coaxiales no "radian" ni captan interferencia.

</details>

**5 ★★.** Una placa infinita de espesor $d$ (entre $x=-d/2$ y $x=d/2$) tiene densidad uniforme $\rho$. Halla
$E(x)$ adentro y afuera. ¿Es continuo?

<details>
<summary>Pista 1</summary>

Por simetría $E(0)=0$. Usa una caja de pastillas con una tapa en $x=0$... o simétrica, con tapas en $\pm x$.

</details>

<details>
<summary>Solución completa</summary>

Caja simétrica con tapas en $\pm x$: $2EA=\frac{\rho\cdot2xA}{\varepsilon_0}$. Adentro ($|x|<d/2$): $E=\frac{\rho x}{\varepsilon_0}$ (con signo:
apunta hacia afuera de la placa). Afuera: $E=\frac{\rho d}{2\varepsilon_0}$, como un plano con $\sigma=\rho d$. Es continuo en $x=\pm d/2$;
la forma diferencial $\frac{dE_x}{dx}=\frac{\rho}{\varepsilon_0}$ se cumple adentro ✓.

</details>

**6 ★★.** Dos cáscaras esféricas concéntricas: la de radio $a$ tiene carga $+Q$ y la de radio $b>a$ tiene $-2Q$.
Halla $E$ en las tres regiones y dibuja $E(r)$.

<details>
<summary>Solución completa</summary>

$r<a$: $E=0$. $a<r<b$: $E=\frac{kQ}{r^2}$ hacia afuera. $r>b$: $Q_{\text{enc}}=-Q$, $E=\frac{kQ}{r^2}$ **hacia adentro**. El campo salta en cada
cáscara (en $\sigma/\varepsilon_0$, como al cruzar un plano cargado).

</details>

**7 ★★ ⏭️** *(salta si la sección 5 te convenció).* ¿Por qué la ley de Gauss no sirve para calcular el campo de
una varilla **finita** cargada, si la ley es cierta para cualquier superficie?

<details>
<summary>Solución completa</summary>

No hay superficie cerrada donde $E$ sea constante y perpendicular. En un cilindro alrededor de la varilla, el
campo cambia de magnitud y de dirección a lo largo de la pared (cerca de los extremos se inclina) y atraviesa
las tapas. La ley da una relación entre la integral de $E$ y la carga, pero no se puede despejar $E$.

</details>

**8 ★★★.** Una esfera de radio $R$ tiene densidad $\rho=\rho_0\left(1-\frac rR\right)$. (a) Halla la carga total. (b) Halla
$E(r)$ adentro y afuera. (c) ¿Dónde es máximo el campo?

<details>
<summary>Pista 1</summary>

$Q_{\text{enc}}(r)=4\pi\rho_0\int_0^r\left(r'^2-\frac{r'^3}{R}\right)dr'$.

</details>

<details>
<summary>Solución completa</summary>

(a) $Q=4\pi\rho_0\left(\frac{R^3}{3}-\frac{R^3}{4}\right)=\frac{\pi\rho_0R^3}{3}$ (es el ejemplo de carga de la
[U05 de Vectorial](../vectorial/u05-triples-cambio-variables.ipynb)).
(b) Adentro: $Q_{\text{enc}}=4\pi\rho_0\left(\frac{r^3}3-\frac{r^4}{4R}\right)$ y $E=\frac{\rho_0}{\varepsilon_0}\left(\frac r3-\frac{r^2}{4R}\right)$. Afuera: $E=\frac{Q}{4\pi\varepsilon_0r^2}$.
(c) $\frac{dE}{dr}=0\Rightarrow\frac13-\frac{r}{2R}=0\Rightarrow r=\frac{2R}{3}$, donde $E_{\max}=\frac{\rho_0R}{9\varepsilon_0}$.

</details>

**9 ★★★ ⏭️.** Para el átomo de hidrógeno de la sección 6, comprueba la fórmula de $Q_{\text{enc}}(r)$ y calcula qué
fracción de la carga del protón "se ve" a una distancia $r=2a$.

<details>
<summary>Pista 1</summary>

$\int_0^rr'^2e^{-2r'/a}\,dr'$ sale con partes dos veces (o con la tabla de partes de la
[U2A de Integral](../integral/u2a-sustitucion-partes.ipynb)).

</details>

<details>
<summary>Solución completa</summary>

La nube encierra $-\frac{4e}{a^3}\int_0^rr'^2e^{-2r'/a}dr'=-e\left[1-e^{-2r/a}\left(1+\frac{2r}a+\frac{2r^2}{a^2}\right)\right]$; sumando el protón queda
la fórmula. En $r=2a$: $e^{-4}(1+4+8)=13e^{-4}\approx0.24$: se ve solo el 24 % de la carga del protón.

</details>

**10 ★★.** La ley de Gauss para la gravedad es $\oint\mathbf g\cdot d\mathbf a=-4\pi GM_{\text{enc}}$. (a) Muestra que dentro
de un planeta uniforme $g=g_0\frac{r}{R}$, con $g_0$ la gravedad en la superficie. (b) En un túnel recto que
atraviese la Tierra por el centro, un objeto oscila con movimiento armónico simple. Halla el período
($R=6.37\times10^6$ m, $g_0=9.81$ m/s²).

<details>
<summary>Solución completa</summary>

(a) Como el Ejemplo 1: $g\cdot4\pi r^2=4\pi GM\frac{r^3}{R^3}$, así que $g=\frac{GM}{R^2}\frac rR=g_0\frac rR$.
(b) $\ddot x=-\frac{g_0}{R}x$: $\omega=\sqrt{g_0/R}$ y $T=2\pi\sqrt{R/g_0}=5.06\times10^3$ s $\approx84$ min (lo mismo que tarda un
satélite rasante en dar la vuelta). Es el oscilador de la [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb).

</details>

**11 ★★.** En coordenadas cilíndricas, para un campo radial $\mathbf E=E_s(s)\,\hat{\mathbf s}$ la divergencia es
$\frac1s\frac{d}{ds}(sE_s)$. Comprueba con ella $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ dentro y fuera del cilindro macizo del Ejemplo 4.

<details>
<summary>Solución completa</summary>

Adentro: $\frac1s\frac{d}{ds}\left(\frac{\rho s^2}{2\varepsilon_0}\right)=\frac{\rho}{\varepsilon_0}$ ✓. Afuera: $sE_s=\frac{\rho a^2}{2\varepsilon_0}$ es constante, divergencia
cero ✓.

</details>

**12 ★★★ (tipo complemento: superposición con una cavidad).** Un cilindro infinito de radio $R$ tiene densidad volumétrica
uniforme $\rho$, salvo un agujero cilíndrico de radio $a$, paralelo al eje, cuyo eje está a una distancia $d$ del eje del
cilindro ($d+a<R$). (a) Escribe en forma vectorial el campo dentro de un cilindro lleno: $\mathbf E=\frac{\rho}{2\varepsilon_0}\mathbf s$, con $\mathbf s$
el vector perpendicular que va del eje al punto. (b) Muestra que **dentro del agujero el campo es uniforme**, y da su magnitud
y su dirección. (c) ¿Qué pasa si $d=0$?

<details>
<summary>Pista 1</summary>

Un cilindro con agujero es lo mismo que un cilindro lleno de densidad $\rho$ más un cilindro de radio $a$ con densidad $-\rho$
justo donde está el agujero. El campo de cada uno se saca con Gauss y después se suman.

</details>

<details>
<summary>Pista 2</summary>

Llama $\mathbf s$ al vector desde el eje del cilindro grande y $\mathbf s'$ al vector desde el eje del agujero. Si $\mathbf d$ va de un eje al otro,
$\mathbf s-\mathbf s'=\mathbf d$ para todos los puntos.

</details>

<details>
<summary>Solución completa</summary>

(a) Gauss con un cilindro de radio $s$ y largo $\ell$: $E\,2\pi s\ell=\frac{\rho\pi s^2\ell}{\varepsilon_0}$, así que $E=\frac{\rho s}{2\varepsilon_0}$, radial: $\mathbf E=\frac{\rho}{2\varepsilon_0}\mathbf s$.
(b) Dentro del agujero están los dos cilindros: $\mathbf E=\frac{\rho}{2\varepsilon_0}\mathbf s-\frac{\rho}{2\varepsilon_0}\mathbf s'=\frac{\rho}{2\varepsilon_0}\mathbf d$. No depende del punto:
es **uniforme**, de magnitud $\frac{\rho d}{2\varepsilon_0}$ y apunta del eje del cilindro hacia el eje del agujero.
(c) Con $d=0$ el campo en el agujero es cero, como pide Gauss para una región sin carga encerrada y con simetría cilíndrica.
La versión con esferas (esfera con hueco esférico) da $\frac{\rho}{3\varepsilon_0}\mathbf d$ por la misma cuenta. El potencial de este
problema sigue en el [ejercicio 12 de la U03](u03-potencial.ipynb).

</details>

## Errores comunes

- **"Si $Q_{\text{enc}}=0$, entonces $E=0$ en la superficie."** Falso: solo el **flujo neto** es cero. Una
  superficie que no encierra carga puede estar llena de campo (el de las cargas de afuera).
- **Usar Gauss sin simetría.** La ley es cierta siempre, pero despejar $E$ exige que sea constante y
  perpendicular en la superficie gaussiana. Sin eso, $\oint E\,da=E\oint da$ es un error.
- **Contar toda la carga en vez de la encerrada.** Dentro de una esfera cargada, $Q_{\text{enc}}$ depende de $r$.
- **Contar mal el área en la caja de pastillas.** Para el plano hay **dos** tapas ($2EA$); si una tapa está
  dentro de un conductor, donde $E=0$, hay una sola (U04).

## Quiz

```{quiz} U02 · Ley de Gauss
? El flujo por una superficie cerrada que encierra una carga de $+2q$ y otra de $-q$, con una carga de $+5q$ afuera, es:
- [x] $q/\varepsilon_0$
- [ ] $6q/\varepsilon_0$ :: La carga de afuera no produce flujo neto.
- [ ] $3q/\varepsilon_0$ :: Las cargas se suman con su signo: $2q-q$.
> Solo cuenta la carga neta encerrada.

? Dentro de una cáscara esférica delgada con carga uniforme, el campo es:
- [x] cero en todo el interior
- [ ] máximo en el centro :: Por simetría, en el centro tiene que ser cero; y Gauss dice que es cero en todo el interior.
- [ ] igual al de una carga puntual en el centro :: Eso es afuera.
> $Q_{\text{enc}}=0$ y la simetría esférica dan $E=0$.

? Dentro de una esfera maciza con carga uniforme, $E$ es proporcional a:
- [x] $r$
- [ ] $1/r^2$ :: Eso es afuera.
- [ ] $r^2$ :: $Q_{\text{enc}}\propto r^3$ y el área $\propto r^2$: queda $r$.
> $E=\rho r/(3\varepsilon_0)$.

? Para el campo de un hilo infinito, la superficie gaussiana adecuada es:
- [x] un cilindro coaxial con el hilo
- [ ] una esfera centrada en el hilo :: En una esfera el campo no es perpendicular ni de magnitud constante.
- [ ] un cubo :: No respeta la simetría del hilo.
> Por las tapas no pasa flujo y en la pared $E$ es constante.

? Un hilo infinito con $\lambda$ produce a distancia $s$ un campo $E_1$. ¿Cuánto vale el campo a distancia $2s$, en unidades de $E_1$?
= 1/2
> $E\propto1/s$.

? La ley de Gauss es:
- [x] siempre cierta, pero solo útil para calcular $E$ con simetría esférica, cilíndrica o plana
- [ ] cierta solo para distribuciones simétricas :: Es cierta siempre; la simetría solo hace falta para despejar $E$.
- [ ] una aproximación de la ley de Coulomb :: Es equivalente a la ley de Coulomb en electrostática, y más general (vale también para cargas en movimiento).
> Ver la sección 5.
```

## Tarjetas de repaso

<details>
<summary>🃏 Ley de Gauss</summary>

$\oint\mathbf E\cdot d\mathbf a=Q_{\text{enc}}/\varepsilon_0$, para toda superficie cerrada. Diferencial: $\nabla\cdot\mathbf E=\rho/\varepsilon_0$.

</details>

<details>
<summary>🃏 Receta</summary>

Simetría → dirección y dependencia de $\mathbf E$. Gaussiana con $\mathbf E$ perpendicular y constante (o paralelo).
Flujo $=EA_\perp$. Carga encerrada. Despejar. Revisar límites.

</details>

<details>
<summary>🃏 Esfera</summary>

Uniforme: adentro $\frac{\rho r}{3\varepsilon_0}$, afuera $\frac{kQ}{r^2}$. Cáscara: adentro $0$, afuera $\frac{kQ}{r^2}$.

</details>

<details>
<summary>🃏 Cilindro y plano</summary>

Hilo: $\frac{\lambda}{2\pi\varepsilon_0s}$. Cilindro macizo: adentro $\frac{\rho s}{2\varepsilon_0}$. Plano: $\frac{\sigma}{2\varepsilon_0}$. Dos planos opuestos:
$\frac{\sigma}{\varepsilon_0}$ entre ellos, $0$ afuera.

</details>

<details>
<summary>🃏 Límites de Gauss</summary>

$Q_{\text{enc}}=0$ no implica $E=0$. Sin simetría la ley es cierta pero no permite despejar $E$ (varilla finita,
cubo, dipolo).

</details>

## Para leer más

- **Alonso-Finn**, vol. II (campos y ondas): en el capítulo de **interacción eléctrica**, la **ley de
  Gauss** y sus aplicaciones a distribuciones con simetría; y en el de campos estáticos, la **forma
  diferencial**.
- **Stewart** (*Cálculo de varias variables*): la sección **"Teorema de la divergencia"** termina con la
  ley de Gauss como aplicación.
- Lecturas estándar que no tienes: Purcell, el capítulo de electrostática (flujo y ley de Gauss);
  Griffiths, la sección sobre la ley de Gauss y sus aplicaciones.
