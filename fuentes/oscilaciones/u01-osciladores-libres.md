# U01 · Osciladores libres y amortiguados

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [P2](p2-edo-segundo-orden.ipynb) (los tres casos de $\ddot x+\gamma\dot x+\omega_0^2x=0$) y las secciones 2.1
(MAS) y 2.2 (ángulos pequeños) de [Antes de empezar](nivelacion.ipynb).
**Al terminar podrás:** hallar la frecuencia de pequeñas oscilaciones de cualquier sistema a partir de su energía potencial, calcular la energía de un
oscilador y sus promedios en un período, describir cómo decae la energía con fricción viscosa y usar el factor de calidad $Q$ para leer un oscilador real.

## La idea · Esencial

Toma cualquier sistema en equilibrio estable, muévelo un poco y suéltalo: oscila. La razón está en la **energía potencial**. El equilibrio estable
es un mínimo de $U(x)$, y cerca de un mínimo toda curva suave se parece a una parábola (Taylor de grado 2, con $U'(x_0)=0$):

$$
U(x)\approx U(x_0)+\tfrac12U''(x_0)\,(x-x_0)^2 .
$$

Una parábola es un resorte con constante $k_{\text{ef}}=U''(x_0)$. Así que **todo** sistema cerca de un equilibrio estable es un oscilador armónico, con
$\omega_0=\sqrt{U''(x_0)/m}$. Esta unidad hace dos cosas con esa idea, siguiendo el orden del curso: primero los osciladores **libres** (péndulo, resorte,
circuito LC), mirando siempre su energía; después, qué le pasa a esa energía cuando hay **fricción**.

## 1. Oscilaciones libres: el péndulo y la región de pequeñas oscilaciones · Esencial

Un péndulo simple (masa $m$, cuerda $L$) tiene energía

$$
E=\tfrac12mL^2\dot\theta^2+mgL(1-\cos\theta).
$$

Como $E$ se conserva, $\frac{dE}{dt}=mL^2\dot\theta\ddot\theta+mgL\sin\theta\,\dot\theta=0$, y queda la ecuación del péndulo $\ddot\theta=-\frac gL\sin\theta$. **No** es la de un oscilador
armónico. Pero con la serie de Taylor $\cos\theta=1-\frac{\theta^2}{2}+\frac{\theta^4}{24}-\cdots$,

$$
U(\theta)=mgL(1-\cos\theta)\approx\tfrac12mgL\,\theta^2\qquad\Longrightarrow\qquad\ddot\theta\approx-\frac gL\theta,\qquad\omega_0=\sqrt{\frac gL}.
$$

¿Hasta dónde vale? El error relativo de la parábola es $\approx\theta^2/12$: menos del 1 % hasta $\theta\approx20°$ ($0.35$ rad). Esa franja es la **región de
pequeñas oscilaciones** de la gráfica de $U$. Fuera de ella la parábola sube más rápido que el potencial real, el péndulo "siente" un resorte más
blando y su período se alarga (sección 5).

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp
from scipy.special import ellipk

def dibujar_pendulo(theta0=30.0):
    g, L = 9.8, 1.0; w0 = np.sqrt(g / L); T0 = 2 * np.pi / w0
    th0 = np.radians(theta0)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1, 1.3]})
    th = np.linspace(-np.pi, np.pi, 721)
    a1.axvspan(-20, 20, color="C2", alpha=0.15, label="pequeñas oscilaciones (error < 1 %)")
    a1.plot(np.degrees(th), 1 - np.cos(th), "k", lw=2.2, label="U/(mgL) = 1 − cos θ")
    a1.plot(np.degrees(th), th**2 / 2, "C0--", lw=1.6, label="parábola θ²/2")
    E = 1 - np.cos(th0)
    a1.plot([-theta0, theta0], [E, E], "C3", lw=2, label=f"energía E para θ₀ = {theta0:.0f}°")
    a1.plot([-theta0, theta0], [E, E], "o", color="C3")
    a1.set_xlim(-180, 180); a1.set_ylim(0, 2.3); a1.set_xticks(range(-180, 181, 60))
    a1.set_xlabel("θ (grados)"); a1.set_ylabel("U / (mgL)"); a1.legend(fontsize=8, loc="upper center")
    a1.set_title("energía potencial del péndulo", fontsize=10)
    razon = 2 / np.pi * ellipk(np.sin(th0 / 2)**2)        # T/T0 exacto
    t = np.linspace(0, 3 * T0, 1500)
    sol = solve_ivp(lambda t, y: [y[1], -g / L * np.sin(y[0])], (0, t[-1]), [th0, 0.0], t_eval=t, rtol=1e-9, atol=1e-11)
    a2.plot(t, np.degrees(sol.y[0]), "k", lw=2, label="péndulo real")
    a2.plot(t, theta0 * np.cos(w0 * t), "C0--", lw=1.6, label="aproximación lineal θ₀ cos ω₀t")
    a2.axhline(0, color="0.5", lw=0.8)
    a2.set_ylim(-1.75 * theta0, 1.15 * theta0)
    a2.set_xlabel("t (s)   (L = 1 m, T₀ = 2.01 s)"); a2.set_ylabel("θ (grados)"); a2.legend(fontsize=8, loc="lower center", ncol=2)
    a2.set_title(f"θ₀ = {theta0:.0f}°: T/T₀ = {razon:.4f}  (el péndulo real se atrasa)", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_pendulo()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_pendulo, theta0=FloatSlider(min=5, max=175, step=5, value=30, description="θ₀ (°)"));
```

**Para explorar:**

1. Con $\theta_0=15°$ las dos curvas de la derecha casi coinciden durante tres períodos ($T/T_0=1.004$).
2. Con $\theta_0=90°$, $T/T_0=1.18$: al cabo de tres oscilaciones el péndulo real va media oscilación atrasado.
3. Cerca de $180°$ el péndulo arranca casi en el punto más alto, donde $U$ tiene un máximo (equilibrio inestable), y el período crece sin límite.

> **Conexión con Cálculo Integral.** La aproximación $\cos\theta\approx1-\frac{\theta^2}2$ y la regla general $U\approx U(x_0)+\frac12U''(x_0)(x-x_0)^2$ son polinomios de
> Taylor de la [U5B de Integral](../integral/u5b-potencias-taylor.ipynb). El período exacto, para cualquier amplitud, es una integral que la
> [U1B de Integral](../integral/u1b-tfc-numerica.ipynb) calcula con la regla de Simpson; aquí se deduce en la sección 5.

## 2. La receta general y sus disfraces · Esencial

**Receta.** (1) Escribe la energía con una sola coordenada $q$: $E=\frac12M\dot q^2+U(q)$. (2) Busca el mínimo: $U'(q_0)=0$, $U''(q_0)>0$. (3) La frecuencia de
pequeñas oscilaciones es

$$
\omega_0=\sqrt{\frac{U''(q_0)}{M}},
$$

donde $M$ es la "masa" que acompaña a $\dot q^2$ (para un ángulo, es un momento de inercia).

| Sistema | Coordenada | "Masa" $M$ | "Resorte" $U''$ | $\omega_0$ |
|---|---|---|---|---|
| masa y resorte | $x$ | $m$ | $k$ | $\sqrt{k/m}$ |
| péndulo simple | $\theta$ | $mL^2$ | $mgL$ | $\sqrt{g/L}$ |
| péndulo físico (cuerpo rígido) | $\theta$ | $I$ (respecto al pivote) | $mgd$ ($d$: pivote–centro de masa) | $\sqrt{mgd/I}$ |
| bloque que flota | $y$ | $m$ | $\rho gA$ | $\sqrt{\rho gA/m}$ |
| circuito LC | $q$ (carga) | $L$ | $1/C$ | $1/\sqrt{LC}$ |

El circuito LC entra en la tabla porque su energía es $\frac12L\dot q^2+\frac{q^2}{2C}$: la inductancia hace de masa y $1/C$ de constante del resorte.

### Ejemplo 1 (un potencial que no es una parábola)

Una partícula de masa $m$ se mueve con $U(x)=U_0\left(\frac{x^2}{a^2}-1\right)^2$ (un "doble pozo"). $U'(x)=\frac{4U_0}{a^2}x\left(\frac{x^2}{a^2}-1\right)$ se anula en $x=0$ y $x=\pm a$.
$U''(x)=\frac{4U_0}{a^2}\left(\frac{3x^2}{a^2}-1\right)$: en $x=0$ vale $-\frac{4U_0}{a^2}<0$ (máximo, inestable), y en $x=\pm a$ vale $\frac{8U_0}{a^2}>0$. Las pequeñas oscilaciones
alrededor de cada fondo tienen $\omega_0=\sqrt{\frac{8U_0}{ma^2}}$. Es un modelo de una molécula que puede estar en dos configuraciones (el amoniaco, por ejemplo).

### Ejemplo 2 (péndulo físico)

Una varilla uniforme de largo $\ell$ cuelga de un extremo. $I=\frac13m\ell^2$, $d=\frac\ell2$: $\omega_0=\sqrt{\frac{mg\ell/2}{m\ell^2/3}}=\sqrt{\frac{3g}{2\ell}}$. Oscila como un péndulo simple de largo
$\frac23\ell$, más rápido de lo que sugiere su tamaño porque parte de su masa está cerca del pivote.

> **Conexión con Electricidad y Magnetismo.** El mismo oscilador aparece una y otra vez en E&M: un electrón en el eje de un anillo cargado
> ([U01 de E&M](../em/u01-coulomb-campo.ipynb), ejercicio del anillo), un objeto que cae por un túnel que atraviesa una esfera uniforme
> ([U02](../em/u02-gauss.ipynb)), una brújula que oscila alrededor de $\mathbf B$ ([U07](../em/u07-campo-magnetico-lorentz.ipynb)) y, sobre todo, el
> circuito LC, cuya energía $\frac{q^2}{2C}$ ([U04](../em/u04-conductores-capacitancia.ipynb)) hace de potencial y $\frac12LI^2$
> ([U09](../em/u09-induccion.ipynb)) de cinética ([U10](../em/u10-circuitos-rl-lc-rlc.ipynb)).

## 3. La energía del oscilador armónico · Esencial

Con $x=A\cos(\omega_0t+\varphi)$ y $v=-A\omega_0\sin(\omega_0t+\varphi)$:

$$
K=\tfrac12mA^2\omega_0^2\sin^2(\omega_0t+\varphi),\qquad U=\tfrac12kA^2\cos^2(\omega_0t+\varphi),\qquad E=K+U=\tfrac12kA^2,
$$

porque $m\omega_0^2=k$. La energía total depende del **cuadrado de la amplitud**: duplicar la amplitud cuadruplica la energía.

**Promedios en un período.** Con $\cos^2u=\frac{1+\cos2u}{2}$ y $\sin^2u=\frac{1-\cos2u}{2}$, y como $\cos2u$ promedia cero en un período,

$$
\langle\sin^2\rangle=\langle\cos^2\rangle=\tfrac12\qquad\Longrightarrow\qquad\langle K\rangle=\langle U\rangle=\tfrac12E=\tfrac14kA^2 .
$$

La energía se reparte **en partes iguales** entre cinética y potencial, en promedio. Y como $K$ y $U$ dependen de $\cos2u$, **oscilan al doble de la
frecuencia** del movimiento: la energía cinética es máxima dos veces por período (al pasar por el centro en cada sentido).

```{code-cell}
:tags: [hide-input]
w0 = 2 * np.pi; t = np.linspace(0, 2, 800)          # T = 1 s, A = 1, k = 1
K = 0.5 * np.sin(w0 * t)**2; U = 0.5 * np.cos(w0 * t)**2
fig, ax = plt.subplots(figsize=(9, 3.8))
ax.plot(t, np.cos(w0 * t) * 0.5, color="0.6", lw=1, label="x(t) (escalada)")
ax.plot(t, K, "C3", lw=2, label="K"); ax.plot(t, U, "C0", lw=2, label="U"); ax.plot(t, K + U, "k", lw=2.5, label="E = K + U")
ax.axhline(0.25, color="C2", ls="--", lw=1.2, label="⟨K⟩ = ⟨U⟩ = E/2")
ax.set_xlabel("t / T"); ax.set_ylabel("energía / (kA²)"); ax.set_ylim(-0.8, 0.62)
ax.set_title("K y U oscilan al doble de la frecuencia; su suma es constante", fontsize=10)
ax.legend(fontsize=8, ncol=5, loc="lower center"); plt.tight_layout(); plt.show()
```

## 4. El oscilador amortiguado y el decaimiento de la energía · Esencial

Con una fricción viscosa $-b\dot x$ (aire, aceite, la resistencia de un circuito): $m\ddot x+b\dot x+kx=0$, o sea $\ddot x+\gamma\dot x+\omega_0^2x=0$ con $\gamma=b/m$. Los
tres casos (sub, crítico, sobre) están en la [sección 3 de P2](p2-edo-segundo-orden.ipynb). Aquí interesa la energía.

**La fricción se come la energía a una tasa $bv^2$.** Derivando $E=\frac12m\dot x^2+\frac12kx^2$:

$$
\frac{dE}{dt}=\dot x\,(m\ddot x+kx)=\dot x\,(-b\dot x)=-b\dot x^2\le0 .
$$

La energía nunca sube. Baja más rápido al pasar por el centro (donde $v$ es máxima) y casi no baja en los extremos (donde $v=0$): $E(t)$ desciende en
**escalones**.

**Amortiguamiento débil** ($\gamma\ll\omega_0$). La solución es casi un coseno con amplitud que decae: $x\approx A_0e^{-\gamma t/2}\cos(\omega_dt+\varphi)$, con
$\omega_d=\sqrt{\omega_0^2-\gamma^2/4}\approx\omega_0$. Promediando en un período, $\langle\dot x^2\rangle=\frac{2\langle K\rangle}{m}=\frac Em$, así que

$$
\left\langle\frac{dE}{dt}\right\rangle=-\frac bmE=-\gamma E\qquad\Longrightarrow\qquad E(t)=E_0\,e^{-\gamma t}.
$$

**La amplitud decae con $\gamma/2$ y la energía con $\gamma$** (la energía va como el cuadrado de la amplitud). El tiempo de vida de la energía es $\tau=1/\gamma$.

**El factor de calidad.** $Q=\dfrac{\omega_0}{\gamma}$. Tres lecturas equivalentes (para $Q\gg1$):

1. $Q=\omega_0\tau$: cuántos **radianes** oscila el sistema mientras su energía cae a $1/e$.
2. $Q=2\pi\dfrac{\text{energía almacenada}}{\text{energía perdida por ciclo}}$ (ejercicio 10).
3. La **amplitud** cae a $1/e$ en $Q/\pi$ oscilaciones (P2, ejercicio 9).

| Oscilador | $Q$ (orden de magnitud) |
|---|---|
| amortiguador de carro | $\approx0.5$ (casi crítico) |
| circuito RLC de la práctica 11 | $\approx5$ |
| cuerda de guitarra | $10^3$ |
| diapasón | $10^3$-$10^4$ |
| cristal de cuarzo de un reloj | $10^4$-$10^6$ |

**El decremento logarítmico.** En un oscilador débilmente amortiguado, dos máximos consecutivos ($x_n$ y $x_{n+1}$, separados por un período $T_d$) cumplen
$\frac{x_n}{x_{n+1}}=e^{\gamma T_d/2}$. Su logaritmo, $\delta=\ln\frac{x_n}{x_{n+1}}=\frac{\gamma T_d}2\approx\frac\pi Q$, se mide fácil en un osciloscopio o en un video, y da $\gamma$
y $Q$ directamente (ejercicio 7).

> **En el laboratorio, práctica 11 (circuito RLC: resonancia).** El factor de calidad salió $Q\approx4.75$ (del ancho de banda, que es la U02),
> frente a $7.07$ teórico. Con lo de esta unidad se lee qué significa: la amplitud de la oscilación **libre** cae a $1/e$ en $Q/\pi\approx1.5$ oscilaciones,
> y en cada ciclo se va casi el 75 % de la energía (ejercicio 9). Por eso un circuito así casi no "suena" solo y se estudia forzándolo. El $Q$ bajo
> sale de una $R$ total mayor que la del resistor: $Q=\frac1R\sqrt{L/C}$, y en serie también estaban los $\approx50\ \Omega$ del generador (práctica 10) y la
> resistencia del alambre de la bobina.

## Simulación: energía y espacio de fases

El oscilador tiene $\omega_0=2\pi$ rad/s (período natural 1 s) y $\gamma=\omega_0/Q$. A la izquierda, $x(t)$; en el centro, la energía $E(t)/E_0$ (negro) frente a
$e^{-\gamma t}$ (azul); a la derecha, la trayectoria en el **espacio de fases** $(x,\,v/\omega_0)$: sin fricción es una circunferencia (energía constante); con
fricción, una espiral que cae al origen.

```{code-cell}
:tags: [hide-input]
def homogenea(gamma, w0, x0, v0, t):
    disc = gamma**2 / 4 - w0**2
    if abs(disc) < 1e-9:
        s0 = -gamma / 2
        return (x0 + (v0 - s0 * x0) * t) * np.exp(s0 * t)
    r = np.sqrt(complex(disc)); s1, s2 = -gamma / 2 + r, -gamma / 2 - r
    C1 = (v0 - s2 * x0) / (s1 - s2); C2 = (s1 * x0 - v0) / (s1 - s2)
    return (C1 * np.exp(s1 * t) + C2 * np.exp(s2 * t)).real

def dibujar_amortiguado(Q=8.0, x0=1.0, v0=0.0):
    w0 = 2 * np.pi; gamma = w0 / Q
    t = np.linspace(0, 6, 6001)
    x = homogenea(gamma, w0, x0, v0, t); v = np.gradient(x, t)
    E = 0.5 * v**2 + 0.5 * w0**2 * x**2; E0 = 0.5 * v0**2 + 0.5 * w0**2 * x0**2
    if E0 == 0:
        E0 = 1.0
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(14, 4.3), gridspec_kw={"width_ratios": [1.3, 1.1, 0.9]})
    a1.plot(t, x, "k", lw=1.6)
    if gamma < 2 * w0:
        A = np.hypot(x0, (v0 + gamma * x0 / 2) / np.sqrt(w0**2 - gamma**2 / 4))
        a1.plot(t, A * np.exp(-gamma * t / 2), "C0--", lw=1); a1.plot(t, -A * np.exp(-gamma * t / 2), "C0--", lw=1)
        caso = "subamortiguado"
    else:
        caso = "crítico" if abs(gamma - 2 * w0) < 1e-9 else "sobreamortiguado"
    a1.axhline(0, color="0.5", lw=0.8); a1.set_xlabel("t (s)"); a1.set_ylabel("x (m)")
    a1.set_title(f"Q = {Q:.1f}: {caso}, γ = {gamma:.2f} 1/s", fontsize=10)
    a2.plot(t, E / E0, "k", lw=2, label="E(t)/E₀ exacta")
    if Q >= 1:
        a2.plot(t, np.exp(-gamma * t), "C0--", lw=1.5, label="e^(−γt)")
        a2.set_title(f"τ = 1/γ = {1/gamma:.2f} s;  Q/π = {Q/np.pi:.1f} oscilaciones", fontsize=10)
    else:
        a2.set_title("Q < 1: e^(−γt) ya no describe la energía", fontsize=10)
    a2.set_ylim(0, 1.05); a2.set_xlabel("t (s)"); a2.set_ylabel("E / E₀"); a2.legend(fontsize=8)
    R = 1.1 * np.sqrt(2 * E0) / w0
    a3.plot(x, v / w0, "C3", lw=1.2); a3.plot(x[0], v[0] / w0, "ko", ms=6, label="inicio")
    a3.add_patch(plt.Circle((0, 0), np.sqrt(2 * E0) / w0, fill=False, color="0.6", ls="--"))
    a3.set_xlim(-R, R); a3.set_ylim(-R, R); a3.set_aspect("equal")
    a3.axhline(0, color="0.5", lw=0.8); a3.axvline(0, color="0.5", lw=0.8)
    a3.set_xlabel("x (m)"); a3.set_ylabel("v/ω₀ (m)"); a3.set_title("espacio de fases", fontsize=10); a3.legend(fontsize=8)
    plt.tight_layout(); plt.show()

dibujar_amortiguado()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_amortiguado, Q=FloatSlider(min=0.2, max=40, step=0.1, value=8, description="Q"),
         x0=FloatSlider(min=-1, max=1, step=0.1, value=1, description="x₀ (m)"),
         v0=FloatSlider(min=-6, max=6, step=0.5, value=0, description="v₀ (m/s)"));
```

**Para explorar:**

1. Con $Q=8$ cuenta las oscilaciones hasta que la envolvente baja a $1/e\approx0.37$: unas $Q/\pi\approx2.5$.
2. Observa los escalones de $E(t)$: son planos en los extremos ($v=0$) y empinados al pasar por $x=0$. La curva $e^{-\gamma t}$ pasa por el medio de los escalones.
3. Pon $Q=0.5$ (crítico) y $Q=0.2$ (sobreamortiguado): la espiral del espacio de fases se vuelve una curva que entra al origen sin dar la vuelta.
4. Con $Q=40$ la espiral es tan cerrada que parece una circunferencia: el oscilador casi conserva la energía en cada ciclo.

## 5. Más allá de lo lineal · Para profundizar

**El período del péndulo para cualquier amplitud.** De la energía, $\dot\theta^2=\frac{2g}{L}(\cos\theta-\cos\theta_0)$. Un cuarto de período es el tiempo de ir de $0$ a $\theta_0$:

$$
T=4\int_0^{\theta_0}\frac{d\theta}{\dot\theta}=\frac{4}{\omega_0}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}=T_0\left(1+\frac{\theta_0^2}{16}+\frac{11\,\theta_0^4}{3072}+\cdots\right).
$$

La integral es impropia (el integrando explota en $\theta_0$, donde el péndulo se detiene) pero converge; es una **integral elíptica**, y la serie sale de
expandir el integrando con Taylor. A $30°$ el período es un $1.7\,\%$ más largo; a $60°$, un $7.3\,\%$ (el mismo número del ejercicio 12 de P2).

**Fricción seca.** Si la fricción es de Coulomb (fuerza de magnitud constante $\mu mg$ opuesta a la velocidad), en cada medio ciclo el bloque hace un
MAS alrededor de un equilibrio corrido $\pm\frac{\mu g}{\omega_0^2}$, y la amplitud baja **lo mismo en cada ciclo**, $\frac{4\mu g}{\omega_0^2}$: decae en línea recta, no
exponencialmente, y el bloque se detiene en un tiempo finito. Para saber qué fricción tiene un oscilador real, se grafican los máximos contra el número
de oscilación: si $\ln x_n$ da una recta, es viscosa; si $x_n$ da una recta, es seca.

> **Conexión con Mecánica Analítica I.** En el plano $(x,p)$ el oscilador amortiguado dibuja una **espiral** y el área de fases se encoge; el retrato de fases, la energía y esa pérdida de área se desarrollan en la [U10 de Analítica](../analitica/u10-ecuaciones-hamilton.ipynb).

## Ejercicios

**1 ★.** ¿Cuál es el período de un péndulo de $1.00$ m en Bogotá, donde $g=9.77$ m/s²? ¿Cuánto debe medir para que $T=2.00$ s exactos?

<details>
<summary>Solución completa</summary>

$T=2\pi\sqrt{1/9.77}=2.010$ s. Para $T=2.00$ s: $L=g\left(\frac{T}{2\pi}\right)^2=9.77/\pi^2=0.990$ m.

</details>

**2 ★★.** Un condensador de $1\ \mu$F cargado a $10$ V se conecta a una bobina de $10$ mH. (a) Halla $\omega_0$, la corriente máxima y la energía total.
(b) Comprueba que la energía en la bobina cuando la corriente es máxima es igual a la del condensador al inicio. (c) Si el circuito tiene $2\ \Omega$
de resistencia, ¿cuánto vale $Q$ y en cuántos períodos cae la energía a $1/e$?

<details>
<summary>Pista 1</summary>

$q(t)=Q_0\cos\omega_0t$ con $Q_0=CV_0$; $I_{\max}=\omega_0Q_0$. Con resistencia, $\gamma=R/L$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\omega_0=1/\sqrt{LC}=10^4$ rad/s; $Q_0=10\ \mu$C; $I_{\max}=0.1$ A; $E=\frac12CV_0^2=50\ \mu$J. (b) $\frac12LI_{\max}^2=\frac12(0.01)(0.01)=50\ \mu$J ✓.
(c) $\gamma=R/L=200$ s⁻¹, $Q=\omega_0/\gamma=50$. $\tau=1/\gamma=5$ ms y $T=2\pi/\omega_0=0.63$ ms: unos $8$ períodos ($=Q/2\pi$).

</details>

**3 ★★.** Un aro delgado de radio $R$ cuelga de un clavo y oscila en su plano. Halla $\omega_0$ y la longitud del péndulo simple equivalente.

<details>
<summary>Pista 1</summary>

Teorema de ejes paralelos: $I=I_{\text{cm}}+mR^2$ con $I_{\text{cm}}=mR^2$; el centro de masa está a $d=R$ del clavo.

</details>

<details>
<summary>Solución completa</summary>

$I=2mR^2$, $\omega_0=\sqrt{\frac{mgR}{2mR^2}}=\sqrt{\frac{g}{2R}}$. Equivale a un péndulo simple de largo $2R$, el diámetro del aro.

</details>

**4 ★★.** El potencial de Lennard-Jones entre dos átomos, escrito con su mínimo en $r=a$ y profundidad $U_0$, es $U(r)=U_0\left[\left(\frac ar\right)^{12}-2\left(\frac ar\right)^6\right]$.
Halla la frecuencia de las pequeñas vibraciones de la molécula si la masa efectiva (masa reducida) es $\mu$.

<details>
<summary>Pista 1</summary>

$U''(r)=U_0\left[\frac{156\,a^{12}}{r^{14}}-\frac{84\,a^6}{r^8}\right]$. Evalúa en $r=a$.

</details>

<details>
<summary>Solución completa</summary>

$U''(a)=\frac{72U_0}{a^2}$, así que $\omega_0=\sqrt{\frac{72U_0}{\mu a^2}}$. Las moléculas vibran a frecuencias de $10^{13}$-$10^{14}$ Hz (infrarrojo): por eso absorben esa
luz. Lejos del fondo del pozo la vibración deja de ser armónica.

</details>

**5 ★★.** Una masa de $0.2$ kg en un resorte de $20$ N/m oscila con amplitud $5$ cm. Halla $E$, la rapidez cuando $x=3$ cm y la energía cinética
promedio en un período.

<details>
<summary>Solución completa</summary>

$E=\frac12(20)(0.05)^2=0.025$ J. En $x=0.03$ m: $U=0.009$ J, $K=0.016$ J, $v=\sqrt{2K/m}=0.40$ m/s. $\langle K\rangle=E/2=0.0125$ J.

</details>

**6 ★ · opcional** *(repite la sección 3).* Calcula $\frac1T\int_0^T\sin^2\left(\frac{2\pi t}{T}\right)dt$ con la identidad del ángulo doble.

<details>
<summary>Solución completa</summary>

$\frac1T\int_0^T\frac{1-\cos(4\pi t/T)}{2}dt=\frac12-0=\frac12$.

</details>

**7 ★★.** En un video de un péndulo amortiguado, dos máximos consecutivos de la oscilación miden $10.0$ cm y $8.0$ cm, separados por $0.50$ s.
(a) Halla el decremento logarítmico $\delta$, $\gamma$ y $Q$. (b) ¿Después de cuántos períodos la amplitud baja de $1$ cm?

<details>
<summary>Pista 1</summary>

$\delta=\ln\frac{x_n}{x_{n+1}}=\frac{\gamma T_d}{2}$, y $Q=\omega_0/\gamma\approx\pi/\delta$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\delta=\ln1.25=0.223$; $\gamma=\frac{2\delta}{T_d}=0.89$ s⁻¹; $\omega_d=2\pi/0.5=12.57$ rad/s $\approx\omega_0$; $Q=\frac{12.57}{0.89}\approx14$ (igual a $\pi/\delta$). (b) $10(0.8)^n<1$ si
$n>\frac{\ln10}{\ln1.25}=10.3$: después de 11 períodos, unos $5.5$ s.

</details>

**8 ★★.** Un diapasón de $500$ Hz se golpea y la intensidad de su sonido (proporcional a su energía) cae a la mitad cada $2$ s. Halla $\gamma$, $Q$ y
cuántas oscilaciones hace mientras su energía cae a $1/e$.

<details>
<summary>Solución completa</summary>

$e^{-\gamma\cdot2}=\frac12$: $\gamma=\frac{\ln2}{2}=0.35$ s⁻¹. $Q=\frac{2\pi\cdot500}{0.35}\approx9\times10^3$. En $\tau=1/\gamma=2.9$ s hace $500\times2.9\approx1.4\times10^3$ oscilaciones ($=Q/2\pi$).

</details>

**9 ★★ (datos de la práctica 11).** Con $Q=4.75$: (a) ¿qué fracción de la energía se pierde en un ciclo de la oscilación libre? Usa
$E(t+T_d)=E(t)e^{-\gamma T_d}$. (b) Compárala con la estimación $2\pi/Q$ de amortiguamiento débil. ¿Por qué no sirve aquí? (c) Si la $R$ del circuito fuera
la única resistencia y el teórico daba $Q=7.07$, ¿por qué factor aumentó la $R$ total?

<details>
<summary>Pista 1</summary>

$\gamma T_d=\frac{2\pi\gamma}{\omega_d}=\frac{2\pi}{Q\sqrt{1-1/(4Q^2)}}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\gamma T_d=\frac{2\pi}{4.75\times0.994}=1.33$, y $1-e^{-1.33}=0.74$: se pierde el 74 % de la energía por ciclo. (b) $2\pi/Q=1.32$, ¡más del 100 %! La fórmula
$Q=2\pi E/\Delta E$ supone $Q\gg1$, y aquí $Q$ es apenas 5. (c) $Q\propto1/R$ con $L$ y $C$ fijos: $R_{\text{total}}/R=7.07/4.75=1.49$. Una $R$ extra de la mitad
de la nominal; los $50\ \Omega$ del generador explican al menos parte.

</details>

**10 ★★★.** Demuestra que, para amortiguamiento débil, $Q=2\pi\frac{E}{\Delta E_{\text{ciclo}}}$, donde $\Delta E_{\text{ciclo}}$ es la energía perdida en un período.

<details>
<summary>Pista 1</summary>

$\Delta E_{\text{ciclo}}=E(t)-E(t+T)=E(1-e^{-\gamma T})$, y $e^{-u}\approx1-u$ si $u$ es pequeño.

</details>

<details>
<summary>Solución completa</summary>

Con $\gamma T\ll1$: $\Delta E\approx E\gamma T=E\gamma\frac{2\pi}{\omega_0}$. Entonces $2\pi\frac{E}{\Delta E}=\frac{\omega_0}{\gamma}=Q$.

</details>

**11 ★★★ (tipo tarea).** Un carro de $1000$ kg se hunde $1.0$ cm cuando se sube una persona de $100$ kg. (a) Halla la constante efectiva de la
suspensión y la frecuencia de oscilación con la persona adentro. (b) ¿Qué constante $b$ deben tener los amortiguadores (en total) para que la
suspensión sea crítica? (c) Con los amortiguadores gastados, $Q=3$. Después de un hueco, ¿cuántos rebotes se ven antes de que la amplitud baje a
$1/e$?

<details>
<summary>Pista 1</summary>

$k\,\Delta y=mg$ con la masa de la persona; la masa que oscila es la de los dos, $1100$ kg.

</details>

<details>
<summary>Solución completa</summary>

(a) $k=\frac{100\cdot9.8}{0.010}=9.8\times10^4$ N/m; $\omega_0=\sqrt{\frac{9.8\times10^4}{1100}}=9.4$ rad/s, $f_0=1.5$ Hz. (b) $b=2m\omega_0=2(1100)(9.4)\approx2.1\times10^4$ kg/s.
(c) $Q/\pi\approx1$ rebote: el carro "flota" una o dos veces después de cada hueco. Con amortiguadores sanos, $Q\approx0.5$ y no rebota.

</details>

**12 ★★★ (para profundizar, tipo tarea).** Un reloj de péndulo se calibró para oscilar con amplitud de $5°$. Por el polvo, la amplitud sube a $6°$. ¿Cuántos segundos por
día se atrasa?

<details>
<summary>Pista 1</summary>

$\frac{T}{T_0}\approx1+\frac{\theta_0^2}{16}$ con $\theta_0$ en radianes. Lo que importa es la diferencia entre las dos amplitudes.

</details>

<details>
<summary>Solución completa</summary>

$\frac{\Delta T}{T}\approx\frac{(0.1047)^2-(0.0873)^2}{16}=2.1\times10^{-4}$. En un día, $86400\times2.1\times10^{-4}\approx18$ s de atraso. Por eso los relojes de precisión
controlan la amplitud, o usan un péndulo de cicloide, que sí es isócrono.

</details>

## Errores comunes

- **Usar grados en $\sin\theta\approx\theta$.** La aproximación (y $\omega_0=\sqrt{g/L}$) es en radianes: $20°=0.35$ rad.
- **Confundir la tasa de la amplitud con la de la energía.** La amplitud decae como $e^{-\gamma t/2}$; la energía, como $e^{-\gamma t}$.
- **Aplicar las fórmulas de $Q$ grande cuando $Q$ es pequeño.** $Q=2\pi E/\Delta E$ y $\omega_d\approx\omega_0$ suponen $Q\gg1$ (ejercicio 9).
- **Olvidar que la "masa" de un péndulo físico es un momento de inercia** respecto al pivote, no al centro de masa.

## Quiz

```{quiz} U01 · Osciladores libres y amortiguados
? Si un péndulo se lleva a la Luna ($g$ seis veces menor), su período:
- [x] se multiplica por $\sqrt6\approx2.4$
- [ ] se multiplica por 6 :: $T\propto1/\sqrt g$.
- [ ] no cambia :: Depende de $g$.
> $T=2\pi\sqrt{L/g}$.

? En un oscilador armónico, ¿qué fracción de la energía total es, en promedio, energía potencial?
= 1/2
> $\langle\cos^2\rangle=\frac12$: mitad cinética y mitad potencial.

? Si la amplitud de un oscilador decae como $e^{-\gamma t/2}$, su energía decae como:
- [x] $e^{-\gamma t}$
- [ ] $e^{-\gamma t/2}$ :: La energía va como el cuadrado de la amplitud.
- [ ] $e^{-\gamma t/4}$ :: Al revés: el cuadrado duplica el exponente.
> $E\propto A^2$.

? Un oscilador tiene $Q=100$ y $f_0=1000$ Hz. ¿En cuántos segundos cae su energía a $1/e$?
= 0.0159 ~ 2% | 0.0159 s
> $\tau=\frac1\gamma=\frac{Q}{\omega_0}=\frac{100}{2\pi\cdot1000}$.

? Una partícula de masa $1.5$ kg se mueve con $U(x)=3x^2-2x^3$ (en SI). ¿Cuál es la frecuencia angular de sus pequeñas oscilaciones alrededor de $x=0$?
= 2
> $U''(0)=6$, $\omega_0=\sqrt{6/1.5}=2$ rad/s.

? Con la misma $\omega_0$, ¿qué amortiguamiento hace que el sistema vuelva al equilibrio lo más rápido posible sin pasarse?
- [x] el crítico, $\gamma=2\omega_0$
- [ ] el sobreamortiguado :: Vuelve más despacio, se arrastra.
- [ ] el subamortiguado :: Se pasa y oscila.
> Es el diseño de los amortiguadores y de las agujas de los instrumentos.
```

## Tarjetas de repaso

<details>
<summary>Pequeñas oscilaciones</summary>

Equilibrio estable: $U'(q_0)=0$, $U''(q_0)>0$. $E=\frac12M\dot q^2+U$ → $\omega_0=\sqrt{U''(q_0)/M}$. Péndulo: $U=mgL(1-\cos\theta)\approx\frac12mgL\theta^2$, vale hasta $\approx20°$.

</details>

<details>
<summary>Disfraces</summary>

Resorte $\sqrt{k/m}$; péndulo $\sqrt{g/L}$; péndulo físico $\sqrt{mgd/I}$; LC $1/\sqrt{LC}$ ($L$ = masa, $1/C$ = resorte).

</details>

<details>
<summary>Energía del MAS</summary>

$E=\frac12kA^2$; $\langle K\rangle=\langle U\rangle=\frac E2$; $K$ y $U$ oscilan a $2\omega_0$.

</details>

<details>
<summary>Amortiguado</summary>

$\frac{dE}{dt}=-b\dot x^2$ (escalones). Débil: amplitud $\propto e^{-\gamma t/2}$, energía $E_0e^{-\gamma t}$, $\tau=1/\gamma$.

</details>

<details>
<summary>Factor Q</summary>

$Q=\omega_0/\gamma=\omega_0\tau=2\pi E/\Delta E_{\text{ciclo}}$; amplitud a $1/e$ en $Q/\pi$ oscilaciones; $\delta=\ln\frac{x_n}{x_{n+1}}\approx\pi/Q$. Crítico: $Q=\frac12$.

</details>

## Para leer más

- **Kleppner-Kolenkow**: el capítulo del **oscilador armónico**: pequeñas oscilaciones alrededor de un mínimo del potencial, el oscilador
  amortiguado y el factor $Q$.
- **French** (*Newtonian Mechanics*): el capítulo de **movimiento armónico simple**, con la energía del MAS y el péndulo.
- **Alonso-Finn**, vol. 1: el capítulo de **movimiento oscilatorio**: péndulo simple y compuesto, energía del MAS y oscilaciones amortiguadas.
- **Stewart** y **Apostol**, vol. 1: los polinomios de Taylor (para la aproximación del potencial) y las integrales impropias (para el período del péndulo).
- Otras lecturas estándar: French, *Vibraciones y ondas*, el capítulo de vibraciones libres; Crawford, *Ondas*, el primer capítulo.
