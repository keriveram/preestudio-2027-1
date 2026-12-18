# U12 · Movimiento planetario: Kepler, Bertrand y virial

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U11](u11-fuerza-central.ipynb) (masa reducida, $V_{\text{ef}}$, Binet y cuadraturas) y, para las dos últimas secciones,
[U10](u10-ecuaciones-hamilton.ipynb) (corchetes de Poisson).
**Al terminar podrás:** enunciar y deducir las tres leyes de Kepler a partir de la fuerza $1/r^2$, calcular períodos y velocidades con la ecuación de la energía, decidir cuándo una órbita circular es
estable y con qué frecuencias oscila, enunciar el teorema de Bertrand, calcular la precesión causada por una perturbación y usar el teorema del virial.

## La idea · Esencial

La [U11](u11-fuerza-central.ipynb) dejó una sola pregunta abierta: ¿por qué la fuerza del inverso del cuadrado es tan especial? Tiene tres rarezas. Sus órbitas ligadas son **cerradas** (la partícula pasa una y otra vez por los mismos puntos, sin
rosetas). Sus órbitas son **cónicas** con el centro en un foco. Y su período depende solo del eje mayor. Ninguna otra fuerza central hace esto, salvo el oscilador armónico (con la elipse centrada).
El teorema de Bertrand dice que no hay más. Detrás hay una simetría extra y oculta, el vector de Laplace-Runge-Lenz, que se conserva solo en estos dos casos. La unidad también estudia qué pasa cuando
la fuerza se desvía un poco de $1/r^2$: la órbita ya no se cierra y el perihelio **precesa**, que fue la primera prueba de la relatividad general (Mercurio).

## 1. Las tres leyes de Kepler · Esencial

Para una fuerza $F=-\frac{k}{r^2}$ (con $k=Gm_1m_2$ para la gravedad o $k=\frac{|q_1q_2|}{4\pi\varepsilon_0}$ para Coulomb atractivo) la [U11](u11-fuerza-central.ipynb) dio la órbita $r=\frac{p}{1+e\cos\varphi}$ con $p=\frac{\ell^2}{\mu k}$. De ahí salen:

1. **Primera ley.** Las órbitas ligadas son elipses con el centro de fuerza en un foco. Semieje mayor $a=\frac{p}{1-e^2}$ y semieje menor $b=a\sqrt{1-e^2}$; distancias extremas $r_{\min}=a(1-e)$ y $r_{\max}=a(1+e)$.
2. **Segunda ley.** $\frac{dA}{dt}=\frac{\ell}{2\mu}$ (vale para toda fuerza central, [U11](u11-fuerza-central.ipynb)). Consecuencia: $\frac{v_{\text{peri}}}{v_{\text{afe}}}=\frac{r_{\max}}{r_{\min}}=\frac{1+e}{1-e}$.
3. **Tercera ley.** En un período $T$ se barre el área $\pi ab$, así que $\pi ab=\frac{\ell}{2\mu}T$. Con $\ell^2=\mu ka(1-e^2)$ y $b=a\sqrt{1-e^2}$:

$$
\boxed{\ T^2=\frac{4\pi^2\mu}{k}\,a^3\ }\qquad\Longrightarrow\qquad T^2=\frac{4\pi^2a^3}{G(m_1+m_2)}\ \text{(gravedad)}
$$

Como $m_{\text{Sol}}\gg m_{\text{planeta}}$, el cociente $T^2/a^3$ es casi igual para todos los planetas, y Kepler lo descubrió con los datos de Tycho Brahe sin conocer la gravitación.

**La energía solo depende de $a$.** Las dos expresiones $E=\frac{\mu k^2}{2\ell^2}(e^2-1)$ de la U11 y $\ell^2=\mu ka(1-e^2)$ dan

$$
E=-\frac{k}{2a},\qquad\text{y la ecuación **vis-viva**}\quad v^2=\frac k\mu\left(\frac2r-\frac1a\right).
$$

La vis-viva se lee de $\frac12\mu v^2-\frac kr=-\frac{k}{2a}$. Para una órbita circular ($r=a$): $v^2=\frac k{\mu a}$. Para la parabólica ($a\to\infty$) da la velocidad de escape $v_{\text{esc}}=\sqrt{\frac{2k}{\mu r}}=\sqrt2\,v_{\text{circ}}$.

> **Conexión con Electricidad y Magnetismo.** Con $k=\frac{e^2}{4\pi\varepsilon_0}$ el mismo cálculo describe el átomo de hidrógeno **clásico**: electrón en órbita elíptica alrededor del protón, con $E=-\frac{k}{2a}$ (el $-13.6$ eV del estado base es $-\frac{k}{2a_0}$ con
> $a_0$ el radio de Bohr). La [Ley de Coulomb](../em/u01-coulomb-campo.ipynb) es la que pone $k$. Lo que el modelo clásico no explica es que solo ciertos valores de $a$ existan y que el electrón no irradie; ahí empieza la cuántica.

## 2. El tiempo en la órbita: ecuación de Kepler · Para profundizar

La forma $r(\varphi)$ no da $\varphi(t)$. La cuadratura $t=\int\frac{dr}{\dot r}$ se simplifica con la **anomalía excéntrica** $\psi$, definida por $r=a(1-e\cos\psi)$:

$$
\boxed{\ n\,t=\psi-e\sin\psi\ },\qquad n=\sqrt{\frac{k}{\mu a^3}}=\frac{2\pi}{T}
$$

(el tiempo $t$ se mide desde el perihelio). Para comprobar: con $r=a(1-e\cos\psi)$, la energía $\frac12\mu\dot r^2=-\frac k{2a}+\frac kr-\frac{\ell^2}{2\mu r^2}$ se reduce a $\dot\psi=\frac{n}{1-e\cos\psi}$,
que integra a la ecuación de arriba (ejercicio 8). La ecuación $\psi-e\sin\psi=nt$ no se despeja en $\psi$ con funciones elementales, pero se resuelve numéricamente con Newton en pocas
iteraciones. Con $\psi$ en mano, $x=a(\cos\psi-e)$ y $y=b\sin\psi$ dan la posición.

## 3. Órbitas circulares: estabilidad y frecuencias · Esencial

En una fuerza central atractiva de módulo $f(r)$, una órbita circular de radio $r_0$ cumple $\frac{\ell^2}{\mu r_0^3}=f(r_0)$. Si se perturba un poco, $r$ oscila alrededor de $r_0$ con
$\omega_r^2=\frac{V_{\text{ef}}''(r_0)}{\mu}$ (la [U11](u11-fuerza-central.ipynb), sección 7), mientras el ángulo avanza con $\omega_\varphi=\frac{\ell}{\mu r_0^2}$. Usando $V'=f$ y $\frac{\ell^2}{\mu r_0^3}=f(r_0)$:

$$
\frac{\omega_r^2}{\omega_\varphi^2}=3+\frac{r_0f'(r_0)}{f(r_0)}\equiv\beta^2 .
$$

- **Estabilidad.** La órbita circular es estable si $\beta^2>0$, es decir $\frac{d\ln f}{d\ln r}>-3$. Para una ley de potencias $f=kr^n$: $\beta^2=3+n$ y la condición es $n>-3$. Con $f\propto r^{-3}$ no hay órbitas circulares estables, y para $n<-3$ tampoco.
- **Ángulo entre pericentros.** Para órbitas casi circulares, $r$ completa un ciclo en el tiempo en que $\varphi$ avanza $\Delta\varphi_{\text{ap}}=\frac{2\pi}{\beta}$. La órbita se cierra solo si $\beta$ es racional.
- **Ejemplos.** Kepler, $n=-2$: $\beta=1$ (una oscilación radial por vuelta, órbita cerrada). Oscilador, $n=1$: $\beta=2$ (dos por vuelta, la elipse centrada). Fuerza $n=-1$ (potencial logarítmico): $\beta=\sqrt2$ irracional, rosetas.

## 4. Teorema de Bertrand · Esencial

¿Para qué fuerzas centrales todas las órbitas **ligadas** son cerradas? La condición casi circular obliga a que $\beta$ sea racional, y como $\beta$ es una función continua de $r_0$ debe ser constante: la fuerza es una ley de potencias,
$f\propto r^n$ con $\beta=\sqrt{3+n}$ racional. Pero que cierren las órbitas casi circulares no basta: hay que pedir lo mismo para todas las amplitudes. La conclusión, que Bertrand demostró en 1873, es:

$$
\boxed{\ \text{Solo } F\propto-\frac1{r^2}\ (\beta=1)\ \text{y}\ F\propto-r\ (\beta=2)\ \text{tienen todas las órbitas ligadas cerradas.}\ }
$$

(La demostración completa, que compara el comportamiento de las órbitas casi circulares con el de las de gran amplitud, está en Goldstein.) Hay otras leyes con $\beta$ racional ($n=6$ da $\beta=3$,
$n=-\frac34$ da $\beta=\frac32$), pero solo para las órbitas **casi** circulares: cuando se aleja la amplitud, la órbita deja de cerrar. En el cielo esto es una suerte: un universo con otra ley de fuerza no tendría planetas con órbitas repetidas.

La siguiente simulación integra una órbita para $F=-r^n$ (con $\mu=k=1$), partiendo de $r=1$ con velocidad tangencial $f\cdot v_{\text{circ}}$ (con $f=1$ la órbita es un círculo). Compara el ángulo entre pericentros sucesivos con $2\pi/\beta$.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp
from scipy.signal import argrelmin
from scipy.optimize import minimize_scalar

def pericentros(sol, t, r, order):
    """Instantes de los mínimos de r(t), refinados con la solución densa."""
    dt = t[1] - t[0]
    rr = lambda tt: np.hypot(*sol.sol(tt)[:2])
    return np.array([minimize_scalar(rr, bounds=(t[i] - dt, t[i] + dt), method="bounded",
                                     options={"xatol": 1e-9}).x for i in argrelmin(r, order=order)[0]])

def bertrand(n=-2.0, f=0.7, tmax=90.0):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.1, 1]})
    def rhs(t, y):
        x, yy, vx, vy = y
        r = np.hypot(x, yy)
        return [vx, vy, -(r ** n) * x / r, -(r ** n) * yy / r]
    sol = solve_ivp(rhs, [0, tmax], [1.0, 0.0, 0.0, f], rtol=1e-10, atol=1e-12, dense_output=True)
    t = np.linspace(0, tmax, 12000)
    x, y, _, _ = sol.sol(t)
    r = np.hypot(x, y)
    beta = np.sqrt(3 + n)
    a1.plot(x, y, "C0", lw=0.9)
    a1.plot(0, 0, "o", color="C1", ms=8)
    lim = 1.15 * np.max(r)
    a1.set_xlim(-lim, lim); a1.set_ylim(-lim, lim); a1.set_aspect("equal")
    a1.set_xlabel("x"); a1.set_ylabel("y")
    a1.set_title(f"F = −r^{n:.1f},   β = √(3+n) = {beta:.3f}", fontsize=10)
    tp = pericentros(sol, t, r, 40)
    a2.plot(t, r, "C0", lw=1.5)
    if len(tp) >= 2:
        xp, yp, _, _ = sol.sol(tp)
        a2.plot(tp, np.hypot(xp, yp), "o", color="C3", ms=6, label="pericentros")
        dphi = np.degrees(np.diff(np.interp(tp, t, np.unwrap(np.arctan2(y, x)))))
        a2.legend(fontsize=8, loc="upper right")
        msg = f"entre pericentros: {dphi.mean():.0f}°   (casi circular: 360°/β = {360 / beta:.0f}°)"
    else:
        msg = "muy pocos pericentros: sube tmax o acerca f a 1"
    a2.set_xlabel("t"); a2.set_ylabel("r(t)"); a2.set_title(msg, fontsize=10)
    plt.tight_layout(); plt.show()

bertrand()
```

```{code-cell}
:tags: [interactivo]
interact(bertrand, n=FloatSlider(min=-2.5, max=3.0, step=0.25, value=-2.0, description="n"),
         f=FloatSlider(min=0.5, max=1.5, step=0.05, value=0.7, description="v/v_circ"), tmax=fixed(90.0));
```

**Para explorar:**

1. $n=-2$ (Kepler): la figura es una elipse y el ángulo entre pericentros es $360°$ sin importar $f$. $n=1$ (oscilador): una elipse centrada, el pericentro se repite cada $180°$.
2. $n=-1$, $\beta=\sqrt2$: rosetas que no cierran, con $\approx255°$ entre pericentros si la órbita es casi circular ($f$ cercano a 1), pero distinto para $f$ lejos de 1.
3. $n=-0.75$ da $\beta=\frac32$, racional: con $f=0.95$ el pericentro se repite cada $240°$ y la órbita cierra tras dos vueltas, pero con $f=0.5$ el ángulo entre pericentros baja a $\approx234°$ y la figura no cierra. Es lo que dice Bertrand: $\beta$ racional solo basta cerca del círculo.

> **Conexión con Oscilaciones y Ondas.** Una órbita casi circular son *dos* osciladores desacoplados con frecuencias $\omega_r$ y $\omega_\varphi$; la figura que dibujan es una **curva de Lissajous** en el plano (ver la
> [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb)). Se cierra si la razón $\omega_r/\omega_\varphi=\beta$ es racional: $\beta=1$ da una elipse y $\beta=2$ la elipse centrada con dos oscilaciones radiales por vuelta.

## 5. Precesión: cuando la fuerza no es exactamente $1/r^2$ · Esencial

Si se agrega a la gravedad un término $-\frac{2\varepsilon}{r^3}$ (potencial $V=-\frac kr-\frac\varepsilon{r^2}$, atractivo), el potencial efectivo sigue siendo de la forma "$-\frac kr+\frac{\text{cte}}{r^2}$" con una constante nueva, $\ell'^2=\ell^2-2\mu\varepsilon$. La ecuación de Binet queda

$$
u''+\left(1-\frac{2\mu\varepsilon}{\ell^2}\right)u=\frac{\mu k}{\ell^2}\quad\Longrightarrow\quad u=\frac{\mu k}{\ell'^2}\left(1+e\cos\gamma\varphi\right),\qquad \gamma=\sqrt{1-\frac{2\mu\varepsilon}{\ell^2}} .
$$

Es la órbita de Kepler con $\varphi$ reemplazada por $\gamma\varphi$: la distancia es mínima cuando $\gamma\varphi=2\pi$, es decir, cada $\frac{2\pi}\gamma>2\pi$. El perihelio avanza por órbita

$$
\boxed{\ \Delta\varphi=2\pi\left(\frac1\gamma-1\right)\approx\frac{2\pi\mu\varepsilon}{\ell^2}\ }
$$

(para $\varepsilon$ pequeño). Con un término repulsivo ($\varepsilon<0$) el perihelio retrocede. La causa física real puede ser el achatamiento del Sol, la atracción de otros planetas o, en el caso famoso de Mercurio, la relatividad general:
$\Delta\varphi_{\text{RG}}=\frac{6\pi GM}{c^2a(1-e^2)}$ por órbita, que para Mercurio da $5.0\times10^{-7}$ rad por órbita, es decir, $43''$ por siglo (ejercicio 7): la parte del avance que la gravedad newtoniana con los otros planetas no explicaba.

En la simulación ($\mu=k=\ell=1$), el potencial es $V=-\frac1r-\frac\varepsilon{r^2}$ y la órbita parte del pericentro de Kepler $r_p=\frac1{1+e}$. A la derecha, el ángulo de cada pericentro, con la recta de pendiente $\Delta\varphi$ predicha.

```{code-cell}
:tags: [hide-input]
def precesion(e=0.5, eps=0.1, norbitas=7):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.2, 1]})
    gam = np.sqrt(1 - 2 * eps)
    def rhs(t, y):
        x, yy, vx, vy = y
        r = np.hypot(x, yy)
        F = -1 / r**2 - 2 * eps / r**3
        return [vx, vy, F * x / r, F * yy / r]
    rp = 1 / (1 + e)
    a = 1 / (1 - e**2)
    tmax = norbitas * 2 * np.pi * a**1.5 / gam
    sol = solve_ivp(rhs, [0, tmax], [rp, 0, 0, 1 / rp], rtol=1e-10, atol=1e-12, dense_output=True)
    t = np.linspace(0, tmax, 30000)
    x, y, _, _ = sol.sol(t)
    r = np.hypot(x, y)
    tp = np.concatenate([[0], pericentros(sol, t, r, 100)])
    xp, yp, _, _ = sol.sol(tp)
    a1.plot(x, y, "C0", lw=0.9)
    a1.plot(xp, yp, "o", color="C3", ms=5, label="pericentros")
    a1.plot(0, 0, "o", color="C1", ms=9)
    lim = 1.1 * np.max(r)
    a1.set_xlim(-lim, lim); a1.set_ylim(-lim, lim); a1.set_aspect("equal")
    a1.set_xlabel("x"); a1.set_ylabel("y"); a1.legend(fontsize=8, loc="upper right")
    a1.set_title(f"órbita con ε = {eps:.2f},  e = {e:.2f}", fontsize=10)
    phip = np.interp(tp, t, np.unwrap(np.arctan2(y, x)))
    k = np.arange(len(tp))
    ang = np.degrees(phip - phip[0]) - 360 * k
    pred = np.degrees(2 * np.pi * (1 / gam - 1))
    a2.plot(k, ang, "o", color="C3", ms=7, label="medido")
    a2.plot(k, pred * k, "k--", lw=1.4, label=f"predicho: {pred:.1f}° por órbita")
    a2.set_xlabel("número de órbita"); a2.set_ylabel("avance del pericentro (grados)")
    medido = ang[-1] / k[-1] if len(k) > 1 else float("nan")
    a2.set_title(f"precesión medida: {medido:.1f}° por órbita", fontsize=10)
    a2.legend(fontsize=8, loc="upper left")
    plt.tight_layout(); plt.show()

precesion()
```

```{code-cell}
:tags: [interactivo]
interact(precesion, e=FloatSlider(min=0.1, max=0.7, step=0.05, value=0.5, description="e"),
         eps=FloatSlider(min=0.0, max=0.2, step=0.01, value=0.1, description="ε"), norbitas=fixed(7));
```

**Para explorar:**

1. Con $\varepsilon=0$ los pericentros caen todos en el mismo punto: la elipse de Kepler no precesa.
2. Con $\varepsilon=0.1$ ($\gamma=0.894$) el avance es $42.5°$ por órbita: las posiciones del pericentro dibujan una **roseta**. Con $\varepsilon=0.02$ el avance es $\approx7.4°$ y la aproximación $2\pi\mu\varepsilon/\ell^2=7.2°$ es razonable.
3. El avance no depende de $e$ (en esta perturbación solo importa $\ell$): cambia $e$ y comprueba que el número de grados es el mismo.

## 6. El teorema del virial · Esencial

Para un sistema de partículas con **movimiento acotado**, el promedio temporal de $\frac{d}{dt}\sum\mathbf p_i\cdot\mathbf r_i$ es cero (la cantidad es acotada). Pero $\frac{d}{dt}\sum\mathbf p_i\cdot\mathbf r_i=2T+\sum\mathbf F_i\cdot\mathbf r_i$, y se obtiene

$$
\boxed{\ 2\langle T\rangle=-\Big\langle\sum_i\mathbf F_i\cdot\mathbf r_i\Big\rangle\ }
$$

Para una fuerza central derivada de un potencial $V=Ar^s$ (con $\mathbf F\cdot\mathbf r=-sV$):

$$
2\langle T\rangle=s\langle V\rangle\qquad\Longrightarrow\qquad E=\left(\frac s2+1\right)\langle V\rangle=\left(1+\frac2s\right)\langle T\rangle .
$$

| Potencial | $s$ | $\langle T\rangle$ | $\langle V\rangle$ | $E$ |
|---|---|---|---|---|
| Kepler / Coulomb, $-\frac kr$ | $-1$ | $-E$ | $2E$ | $-\langle T\rangle=\frac12\langle V\rangle$ |
| Oscilador, $\frac12kr^2$ | $2$ | $\frac E2$ | $\frac E2$ | $2\langle T\rangle$ |

Se verifica con el movimiento exacto de Kepler: promediando en el tiempo, $\left\langle\frac1r\right\rangle=\frac1a$ y por eso $\langle V\rangle=-\frac ka=2E$; y para el oscilador, con $x=A\cos\omega t$, $y=B\sin\omega t$, las dos energías promedian lo mismo. Para el átomo de hidrógeno clásico, $E=-13.6$ eV implica $\langle T\rangle=+13.6$ eV y $\langle V\rangle=-27.2$ eV. Para un sistema ligado de gravedad, $E<0$ siempre y $\langle T\rangle=-E$ es positiva: **un sistema autogravitante que pierde energía se calienta**
(sus constituyentes se mueven más rápido). Esa es la lógica con que se estima la masa de un cúmulo de galaxias a partir de las velocidades de sus miembros, como hizo Zwicky.

## 7. El vector de Laplace-Runge-Lenz · Para profundizar

Para $V=-\frac kr$ existe una constante del movimiento más, **vectorial**:

$$
\mathbf A=\mathbf p\times\mathbf L-\mu k\,\hat{\mathbf r},\qquad\frac{d\mathbf A}{dt}=0,\qquad |\mathbf A|=\mu ke,
$$

que apunta del centro de fuerza al perihelio y está contenido en el plano de la órbita. Que $\mathbf A$ sea constante significa que el perihelio **no se mueve**: es la razón profunda por la que las órbitas de Kepler se cierran. Cualquier perturbación
del tipo $1/r^2$ rompe esa conservación y aparece la precesión de la sección 5. Con $\mathbf L$ y $\mathbf A$ hay cinco constantes independientes (seis componentes menos la relación $\mathbf A\cdot\mathbf L=0$; la energía es función de ellas, $E=\frac{A^2-\mu^2k^2}{2\mu\ell^2}$), el máximo posible en un espacio de fases de dimensión 6: el sistema es *superintegrable*; en el átomo cuántico explica la degeneración de los niveles de energía respecto a $\ell$.
Se cumple además $A^2=\mu^2k^2+2\mu E\ell^2$ (ejercicio 9).

## Ejercicios

**1 ★.** Halley tiene un período $T\approx76$ años y excentricidad $e\approx0.967$. Halla el semieje mayor, el perihelio y el afelio, en unidades astronómicas. Comprueba la tercera ley con Júpiter ($a=5.2$ UA).

<details>
<summary>Solución completa</summary>

Con $T$ en años y $a$ en UA, $T^2=a^3$ (la masa del Sol domina), así que $a=T^{2/3}=76^{2/3}\approx17.9$ UA. Perihelio: $a(1-e)\approx17.9\cdot0.033=0.59$ UA; afelio: $a(1+e)\approx35.3$ UA. Para Júpiter, $T=5.2^{3/2}\approx11.9$ años (el valor real es $11.86$).

</details>

**2 ★.** La velocidad orbital de la Tierra es mayor en enero (perihelio) que en julio (afelio). Con $e=0.0167$, ¿cuál es el cociente?

<details>
<summary>Solución completa</summary>

De $\ell=\mu r_{\min}v_{\max}=\mu r_{\max}v_{\min}$: $\frac{v_p}{v_a}=\frac{r_{\max}}{r_{\min}}=\frac{1+e}{1-e}=\frac{1.0167}{0.9833}\approx1.034$. La velocidad cambia $3.4\,\%$ a lo largo del año.

</details>

**3 ★★.** Deduce la ecuación vis-viva y úsala para hallar la velocidad de escape de la superficie de la Tierra ($GM_T=3.986\times10^{14}$ m³/s², $R_T=6.371\times10^6$ m).

<details>
<summary>Solución completa</summary>

$E=\frac12\mu v^2-\frac kr=-\frac k{2a}$ da $v^2=\frac k\mu\left(\frac2r-\frac1a\right)$. Escape: $E=0$, $a\to\infty$, $v_{\text{esc}}=\sqrt{\frac{2k}{\mu r}}=\sqrt{\frac{2GM_T}{R_T}}=\sqrt{\frac{2\cdot3.986\times10^{14}}{6.371\times10^6}}\approx1.12\times10^4$ m/s $=11.2$ km/s.

</details>

**4 ★★ · opcional** *(es una aplicación directa de la sección 6)*. En el átomo de hidrógeno clásico con $E=-13.6$ eV, ¿cuánto valen $\langle T\rangle$ y $\langle V\rangle$? ¿Cuál es el radio de la órbita circular (con $k=\frac{e^2}{4\pi\varepsilon_0}=2.307\times10^{-28}$ J·m)?

<details>
<summary>Solución completa</summary>

Virial con $s=-1$: $\langle T\rangle=-E=13.6$ eV y $\langle V\rangle=2E=-27.2$ eV. Para una órbita circular, $E=-\frac{k}{2r}$, así que $r=\frac{k}{2|E|}=\frac{2.307\times10^{-28}}{2\cdot13.6\cdot1.602\times10^{-19}}\approx5.3\times10^{-11}$ m, el radio de Bohr.

</details>

**5 ★★.** Demuestra el teorema del virial para una partícula bajo $V=Ar^s$ y úsalo para dar la relación entre $E$ y $\langle T\rangle$ para $s=-1$, $s=2$ y $s=-2$ (esta última no tiene órbitas estables; ¿qué dice el virial?).

<details>
<summary>Solución completa</summary>

$G=\mathbf p\cdot\mathbf r$ cumple $\dot G=2T+\mathbf F\cdot\mathbf r=2T-sV$. En movimiento acotado $G$ es acotada y $\langle\dot G\rangle=\lim\frac{G(\tau)-G(0)}{\tau}=0$. Entonces $2\langle T\rangle=s\langle V\rangle$ y $E=\langle T\rangle+\langle V\rangle=\left(1+\frac2s\right)\langle T\rangle$. Para $s=-1$: $E=-\langle T\rangle$. Para $s=2$: $E=2\langle T\rangle$. Para $s=-2$: $E=0\cdot\langle T\rangle=0$, por lo que cualquier órbita acotada tendría $E=0$, que es el borde de la inestabilidad (el potencial efectivo $\frac{\ell^2/2\mu-A}{r^2}$ no tiene mínimo).

</details>

**6 ★★.** Para $V=Ar^s$ demuestra que $\frac{\omega_r^2}{\omega_\varphi^2}=s+2$ y concluye la condición de estabilidad de las órbitas circulares.

<details>
<summary>Pista 1</summary>

$V_{\text{ef}}''(r_0)=V''+\frac{3\ell^2}{\mu r_0^4}$ y de $V_{\text{ef}}'(r_0)=0$ sale $\frac{\ell^2}{\mu r_0^3}=V'(r_0)$.

</details>

<details>
<summary>Solución completa</summary>

$V_{\text{ef}}''(r_0)=V''(r_0)+\frac{3V'(r_0)}{r_0}$, y $\mu\omega_\varphi^2=\frac{V'(r_0)}{r_0}$. Para $V=Ar^s$: $V'=sAr^{s-1}$, $V''=s(s-1)Ar^{s-2}$, así que $\frac{\omega_r^2}{\omega_\varphi^2}=\frac{s(s-1)+3s}{s}=s+2$. Estable si $s+2>0$, es decir, $s>-2$ (o la fuerza decae más lento que $r^{-3}$). Con $s=-1$: $\beta=1$; con $s=2$: $\beta=2$.

</details>

**7 ★★** *(con números)*. (a) Para $V=-\frac kr-\frac\varepsilon{r^2}$ con $\mu=\ell=1$ y $\varepsilon=0.1$, ¿cuánto avanza el perihelio por órbita? (b) Para Mercurio, con la fórmula de la relatividad general $\Delta\varphi=\frac{6\pi GM}{c^2a(1-e^2)}$, calcula el avance por siglo ($a=5.79\times10^{10}$ m, $e=0.2056$, $GM_\odot=1.327\times10^{20}$ m³/s², $T=87.97$ días).

<details>
<summary>Solución completa</summary>

(a) $\gamma=\sqrt{1-0.2}=0.894$ y $\Delta\varphi=2\pi\left(\frac1\gamma-1\right)=0.742$ rad $=42.5°$ (la aproximación $2\pi\varepsilon=0.628$ rad queda corta, porque $\varepsilon$ no es tan pequeño). (b) Por órbita, $\Delta\varphi=\frac{6\pi\cdot1.327\times10^{20}}{(2.998\times10^8)^2\cdot5.79\times10^{10}\cdot0.9577}\approx5.02\times10^{-7}$ rad. En un siglo hay $\frac{36525}{87.97}\approx415$ órbitas: $2.08\times10^{-4}$ rad $\approx43''$.

</details>

**8 ★★★.** Verifica la ecuación de Kepler: con $r=a(1-e\cos\psi)$, muestra que $\dot\psi=\frac{n}{1-e\cos\psi}$ con $n=\sqrt{k/\mu a^3}$ y concluye $nt=\psi-e\sin\psi$.

<details>
<summary>Solución completa</summary>

Derivando, $\dot r=ae\sin\psi\,\dot\psi$. De la energía, $\frac12\mu\dot r^2=-\frac k{2a}+\frac kr-\frac{\ell^2}{2\mu r^2}$ con $\ell^2=\mu ka(1-e^2)$; sustituyendo $r=a(1-e\cos\psi)$ y simplificando, $\mu\dot r^2=\frac{k\,e^2\sin^2\psi}{a(1-e\cos\psi)^2}$ (se comprueba con SymPy). Igualando con $\mu a^2e^2\sin^2\psi\,\dot\psi^2$: $\dot\psi=\frac{1}{1-e\cos\psi}\sqrt{\frac{k}{\mu a^3}}$. Integrando, $\int(1-e\cos\psi)d\psi=nt$.

</details>

**9 ★★★.** Demuestra que $\mathbf A=\mathbf p\times\mathbf L-\mu k\hat{\mathbf r}$ se conserva en el problema de Kepler y que $A^2=\mu^2k^2+2\mu E\ell^2$. Concluye $|\mathbf A|=\mu ke$.

<details>
<summary>Pista 1</summary>

Usa $\dot{\mathbf p}=-\frac{k}{r^2}\hat{\mathbf r}$, $\dot{\mathbf L}=0$ y $\frac{d\hat{\mathbf r}}{dt}=\frac{\mathbf v-\dot r\,\hat{\mathbf r}}{r}$.

</details>

<details>
<summary>Solución completa</summary>

$\dot{\mathbf A}=\dot{\mathbf p}\times\mathbf L-\mu k\frac{d\hat{\mathbf r}}{dt}=-\frac k{r^2}\hat{\mathbf r}\times(\mu\,\mathbf r\times\mathbf v)-\mu k\frac{\mathbf v-\dot r\hat{\mathbf r}}r$. Con $\hat{\mathbf r}\times(\mathbf r\times\mathbf v)=r\left(\hat{\mathbf r}\cdot\mathbf v\right)\hat{\mathbf r}-r\mathbf v=r\dot r\hat{\mathbf r}-r\mathbf v$, el primer término es $-\frac{\mu k}{r}(\dot r\hat{\mathbf r}-\mathbf v)=\frac{\mu k}r(\mathbf v-\dot r\hat{\mathbf r})$, que cancela al segundo: $\dot{\mathbf A}=0$. Para el módulo,
$A^2=|\mathbf p\times\mathbf L|^2-2\mu k\,\hat{\mathbf r}\cdot(\mathbf p\times\mathbf L)+\mu^2k^2=p^2\ell^2-\frac{2\mu k\ell^2}{r}+\mu^2k^2=2\mu\ell^2\left(\frac{p^2}{2\mu}-\frac kr\right)+\mu^2k^2=2\mu E\ell^2+\mu^2k^2$, usando $\hat{\mathbf r}\cdot(\mathbf p\times\mathbf L)=\frac{\ell^2}{r}$ y $\mathbf p\perp\mathbf L$. Con $E=\frac{\mu k^2}{2\ell^2}(e^2-1)$ queda $A^2=\mu^2k^2e^2$.

</details>

**10 ★★★.** Considera $F=-kr^n$. ¿Para qué valores de $n$ (entre $-3$ y $7$) $\beta=\sqrt{3+n}$ es $\frac12,1,\frac32,2$ o $3$? ¿Cuáles de ellos cumplen el teorema de Bertrand?

<details>
<summary>Solución completa</summary>

$n=\beta^2-3$: $\beta=\frac12\Rightarrow n=-\frac{11}4$; $\beta=1\Rightarrow n=-2$; $\beta=\frac32\Rightarrow n=-\frac34$; $\beta=2\Rightarrow n=1$; $\beta=3\Rightarrow n=6$. Solo $n=-2$ y $n=1$ cierran **todas** las órbitas ligadas; las demás cierran únicamente las casi circulares y, al aumentar la amplitud, aparecen rosetas.

</details>

## Errores comunes

- **Usar $T^2=\frac{4\pi^2a^3}{GM}$ sin pensar en la masa reducida.** Es exacta con $M\to m_1+m_2$; para el Sol y un planeta la diferencia es de $0.1\,\%$, pero para estrellas binarias importa.
- **Confundir $a$ con $r$.** En la vis-viva, $r$ es la distancia instantánea y $a$ el semieje: $E$ y $T$ dependen solo de $a$.
- **Creer que el perihelio no se mueve en el mundo real.** La conservación de $\mathbf A$ es exclusiva de $1/r^2$ puro; las perturbaciones reales (otros planetas, achatamiento, RG) hacen precesar el perihelio.
- **Aplicar el virial a una trayectoria no acotada o a una sola fase.** Es un resultado sobre **promedios temporales** de movimientos acotados: en un instante, $2T\neq-\mathbf F\cdot\mathbf r$.
- **Pensar que $\beta$ racional basta para cerrar órbitas.** Solo cierra para amplitudes pequeñas; el teorema de Bertrand exige todas las amplitudes.

## Quiz

```{quiz} U12 · Kepler, Bertrand y virial
? La tercera ley de Kepler para una fuerza $F=-k/r^2$ dice que
- [x] $T^2$ es proporcional a $a^3$
- [ ] $T$ es proporcional a $a^2$ :: La proporcionalidad es $T^2\propto a^3$.
- [ ] $T$ no depende de $a$ :: Los planetas lejanos tardan más.
> $T^2=\frac{4\pi^2\mu}{k}a^3$.

? Júpiter está a $5.2$ UA del Sol. ¿Cuál es su período, en años?
= 11.86 ~ 0.1
> $T=5.2^{3/2}\approx11.86$ años.

? En una órbita elíptica, la energía total es
- [x] $-\frac{k}{2a}$, depende solo del semieje mayor
- [ ] $-\frac{k}{2r}$ en cada instante :: $r$ cambia y $E$ es constante.
- [ ] $-\frac{k}{2b}$, con $b$ el semieje menor :: $E$ no depende de $b$ ni de $e$.
> De la vis-viva.

? Con $e=0.5$, ¿cuál es el cociente entre la velocidad en el perihelio y en el afelio?
= 3 ~ 0.01
> $\frac{1+e}{1-e}=\frac{1.5}{0.5}=3$.

? Para una fuerza $f\propto r^n$, las órbitas circulares son estables si
- [x] $n>-3$
- [ ] $n>0$ :: Kepler ($n=-2$) tiene órbitas circulares estables.
- [ ] $n<-3$ :: Es al revés: con $n<-3$ son inestables.
> $\beta^2=3+n>0$.

? El teorema de Bertrand dice que las leyes de fuerza central con todas las órbitas ligadas cerradas son
- [x] $F\propto1/r^2$ y $F\propto r$
- [ ] cualquier ley de potencias $r^n$ con $\beta$ racional :: Eso solo cierra las órbitas casi circulares.
- [ ] solo $F\propto1/r^2$ :: El oscilador también.
> Son los casos $\beta=1$ y $\beta=2$.

? Una pequeña perturbación atractiva $-2\varepsilon/r^3$ a la fuerza de Kepler produce
- [x] un avance del perihelio en cada órbita
- [ ] una órbita parabólica :: La energía sigue siendo negativa.
- [ ] ningún efecto :: Rompe la conservación del vector de Laplace-Runge-Lenz.
> $\Delta\varphi=2\pi(1/\gamma-1)$.

? Para una órbita de Kepler ligada, el promedio temporal de la energía cinética es $\langle T\rangle=$
- [x] $-E$
- [ ] $E$ :: $E<0$ y $\langle T\rangle>0$.
- [ ] $2E$ :: Eso es $\langle V\rangle$.
> Virial con $s=-1$.
```

## Tarjetas de repaso

<details>
<summary>Leyes de Kepler</summary>

Elipse con el centro de fuerza en un foco; $\frac{dA}{dt}=\frac{\ell}{2\mu}$; $T^2=\frac{4\pi^2\mu}{k}a^3$. Extremos: $a(1\mp e)$, $\frac{v_p}{v_a}=\frac{1+e}{1-e}$.

</details>

<details>
<summary>Energía y vis-viva</summary>

$E=-\frac k{2a}$, $v^2=\frac k\mu\left(\frac2r-\frac1a\right)$. Escape: $v=\sqrt{2k/\mu r}=\sqrt2\,v_{\text{circ}}$. *Para profundizar:* Kepler: $nt=\psi-e\sin\psi$, $r=a(1-e\cos\psi)$.

</details>

<details>
<summary>Estabilidad y Bertrand</summary>

$\beta^2=\frac{\omega_r^2}{\omega_\varphi^2}=3+\frac{rf'}{f}$ (para $f\propto r^n$: $3+n$). Estable si $n>-3$. Cierran todas las órbitas ligadas solo con $1/r^2$ ($\beta=1$) y $r$ ($\beta=2$).

</details>

<details>
<summary>Precesión</summary>

$V=-\frac kr-\frac\varepsilon{r^2}$: $u=\frac{\mu k}{\ell'^2}(1+e\cos\gamma\varphi)$, $\gamma=\sqrt{1-2\mu\varepsilon/\ell^2}$, $\Delta\varphi=2\pi(\frac1\gamma-1)\approx\frac{2\pi\mu\varepsilon}{\ell^2}$. Mercurio (RG): $\frac{6\pi GM}{c^2a(1-e^2)}$, $43''$ por siglo.

</details>

<details>
<summary>Virial · Laplace-Runge-Lenz</summary>

$2\langle T\rangle=-\langle\mathbf F\cdot\mathbf r\rangle$; para $V\propto r^s$, $2\langle T\rangle=s\langle V\rangle$. Kepler: $\langle T\rangle=-E$, $\langle V\rangle=2E$. *Para profundizar:* $\mathbf A=\mathbf p\times\mathbf L-\mu k\hat{\mathbf r}$ constante, $|\mathbf A|=\mu ke$, apunta al perihelio.

</details>

## Para leer más

- **Goldstein**: el capítulo de fuerzas centrales, en las secciones del **teorema del virial**, **condiciones para órbitas cerradas (teorema de Bertrand)**, **las leyes de Kepler**, **la ecuación de Kepler** y el **vector de Laplace-Runge-Lenz**.
- **Marion y Hand-Finch**: el capítulo de movimiento en un campo central, en las secciones de las **leyes de Kepler**, **estabilidad de órbitas circulares** y **órbitas casi circulares y precesión**.
- **Kleppner-Kolenkow**: el capítulo de fuerzas centrales y movimiento planetario, en las secciones de las **leyes de Kepler** y del **cambio de órbita**.
