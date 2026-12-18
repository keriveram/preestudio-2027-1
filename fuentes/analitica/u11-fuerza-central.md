# U11 · Dos cuerpos, fuerza central y potencial efectivo

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U09](u09-hamilton-legendre.ipynb) (coordenadas ignorables), [U10](u10-ecuaciones-hamilton.ipynb) (ecuaciones de Hamilton y retratos de fase), [U06](u06-simetrias-noether.ipynb) (Noether: el
momento angular) y polares de la [U4 de Integral](../integral/u4-polares.ipynb).
**Al terminar podrás:** reducir un problema de dos cuerpos a uno de un cuerpo con masa reducida, deducir la conservación de $\ell$ y la ley de las áreas, construir y leer el potencial efectivo, usar
la ecuación de Binet y resolver el movimiento por cuadraturas.

## La idea · Esencial

Dos cuerpos que solo interactúan entre sí parecen un problema de 12 variables (posición y velocidad de cada uno en 3D). Pero seis las regala la conservación del momento total (el centro de masa se mueve en
línea recta) y, de las seis que quedan, otras tres son el momento angular, que fija un **plano**. Lo que sobra es un problema de **una dimensión** para la distancia $r$, con una "energía potencial"
modificada, el **potencial efectivo**. Este es el esqueleto de toda la mecánica celeste: planetas, satélites, átomos de hidrógeno clásicos y partículas que chocan (la dispersión de la [U13](u13-dispersion.ipynb)).

Es también el primer ejemplo grande en el que la formulación hamiltoniana de las dos unidades anteriores paga lo que costó: las coordenadas ignorables dejan de ser una curiosidad y reducen el problema
de 4 variables $(r,\varphi,p_r,p_\varphi)$ a una sola gráfica.

## 1. Reducción a un cuerpo: la masa reducida · Esencial

Dos masas $m_1$, $m_2$ con una energía potencial que solo depende de la distancia, $V(|\mathbf r_1-\mathbf r_2|)$. Se cambia a las coordenadas del **centro de masa** $\mathbf R$ y de la posición **relativa** $\mathbf r$:

$$
\mathbf R=\frac{m_1\mathbf r_1+m_2\mathbf r_2}{m_1+m_2},\qquad \mathbf r=\mathbf r_1-\mathbf r_2,\qquad
\mathbf r_1=\mathbf R+\frac{m_2}{M}\mathbf r,\quad \mathbf r_2=\mathbf R-\frac{m_1}{M}\mathbf r,\quad M=m_1+m_2 .
$$

Sustituyendo en $T=\frac12m_1\dot{\mathbf r}_1^2+\frac12m_2\dot{\mathbf r}_2^2$, los términos cruzados $\dot{\mathbf R}\cdot\dot{\mathbf r}$ se cancelan (porque $\frac{m_1m_2}M-\frac{m_2m_1}M=0$) y queda

$$
L=\underbrace{\tfrac12M\dot{\mathbf R}^2}_{\text{libre}}+\underbrace{\tfrac12\mu\dot{\mathbf r}^2-V(r)}_{\text{un cuerpo}},\qquad \boxed{\ \mu=\frac{m_1m_2}{m_1+m_2}\ }
$$

$\mathbf R$ es cíclica: $M\ddot{\mathbf R}=0$, el centro de masa va en línea recta con velocidad constante y se puede escoger como origen. Lo que queda es **una** partícula de masa $\mu$ que se mueve
en el potencial $V(r)$. Dos casos límite que conviene tener a mano: si $m_2\gg m_1$ (Sol y planeta), $\mu\approx m_1$ y el cuerpo pesado casi no se mueve; si $m_1=m_2=m$, $\mu=\frac m2$.

## 2. Momento angular y ley de las áreas · Esencial

Con $\mathbf R=0$, la partícula relativa se mueve en un **plano**, el perpendicular a $\boldsymbol\ell=\mu\,\mathbf r\times\dot{\mathbf r}$, que se conserva porque la fuerza es central ($\mathbf r\times\mathbf F=0$). En polares $(r,\varphi)$ del plano,

$$
L=\tfrac12\mu\left(\dot r^2+r^2\dot\varphi^2\right)-V(r).
$$

$\varphi$ es **cíclica**: su momento canónico es el momento angular (Noether, [U06](u06-simetrias-noether.ipynb)),

$$
p_\varphi=\mu r^2\dot\varphi=\ell=\text{constante}.
$$

Como el área barrida por el radio vector en $dt$ es $dA=\frac12r^2\,d\varphi$ (la fórmula de área en polares de la [U4 de Integral](../integral/u4-polares.ipynb)),

$$
\frac{dA}{dt}=\frac12r^2\dot\varphi=\frac{\ell}{2\mu}=\text{constante}
$$

que es la **segunda ley de Kepler** y vale para *cualquier* fuerza central, no solo la gravitatoria. Una consecuencia: la partícula nunca invierte el sentido de giro, porque $\dot\varphi$
tiene el signo de $\ell$. Si $\ell=0$ el movimiento es radial.

> **Conexión con Oscilaciones y Ondas.** Dos masas unidas por un resorte de constante $k$ en una línea son el mismo problema, con $V=\frac12k(r-r_0)^2$: la variable relativa oscila con
> $\omega=\sqrt{k/\mu}=\sqrt{k\left(\frac1{m_1}+\frac1{m_2}\right)}$. Es el modo de "respiración" que aparece en los [osciladores acoplados](../oscilaciones/u03-acoplados-modos.ipynb) y en la vibración de una molécula diatómica (ejercicio 3).

## 3. El potencial efectivo · Esencial

Las ecuaciones de Lagrange (o de Hamilton, [U10](u10-ecuaciones-hamilton.ipynb)) en $r$ y $\varphi$ son

$$
\mu\ddot r=\mu r\dot\varphi^2-V'(r),\qquad \frac{d}{dt}\left(\mu r^2\dot\varphi\right)=0 .
$$

Eliminando $\dot\varphi=\frac{\ell}{\mu r^2}$ **en las ecuaciones de movimiento** (no en el lagrangiano; recuerda el error común de la [U03](u03-euler-lagrange.ipynb)):

$$
\mu\ddot r=-\frac{d}{dr}\left[V(r)+\frac{\ell^2}{2\mu r^2}\right]\qquad\Longrightarrow\qquad V_{\text{ef}}(r)=V(r)+\frac{\ell^2}{2\mu r^2} .
$$

El segundo término es la **barrera centrífuga**: crece como $\ell^2/r^2$ cuando $r\to0$ y mantiene a la partícula lejos del centro si $\ell\neq0$. La energía se escribe

$$
E=\tfrac12\mu\dot r^2+V_{\text{ef}}(r)\qquad\Longrightarrow\qquad \dot r=\pm\sqrt{\frac2\mu\left[E-V_{\text{ef}}(r)\right]},
$$

que es la ecuación de la partícula en una dimensión de las clases de Newtoniana. Se lee igual: $r$ solo puede estar donde $E\ge V_{\text{ef}}$; los **puntos de retorno** son las raíces de $E=V_{\text{ef}}(r)$; un mínimo
de $V_{\text{ef}}$ es una **órbita circular** (estable), y la energía mínima posible con ese $\ell$ es $V_{\text{ef}}(r_0)$.

Con $V=-\frac kr$ (gravitatorio o coulombiano atractivo), $V_{\text{ef}}=-\frac kr+\frac{\ell^2}{2\mu r^2}$ tiene un mínimo en $r_0=\frac{\ell^2}{\mu k}$ con valor $-\frac{\mu k^2}{2\ell^2}$. Hay tres regímenes:

| $E$ | movimiento en $r$ | órbita |
|---|---|---|
| $E=-\frac{\mu k^2}{2\ell^2}$ | un solo valor, $r=r_0$ | círculo |
| $-\frac{\mu k^2}{2\ell^2}<E<0$ | $r_{\min}\le r\le r_{\max}$ | ligada (elipse) |
| $E\ge0$ | $r\ge r_{\min}$, sin cota superior | abierta (parábola, hipérbola) |

> **Hamiltoniano.** La descripción de la [U09](u09-hamilton-legendre.ipynb) da lo mismo con más claridad: $H=\frac{p_r^2}{2\mu}+\frac{p_\varphi^2}{2\mu r^2}+V(r)$, con $p_\varphi=\ell$ **un parámetro**. Fijarlo es lo que
> se hace al pasar de $(r,\varphi,p_r,p_\varphi)$ al retrato de fase $(r,p_r)$: el plano de fases de un problema de un solo grado de libertad con $H_\ell(r,p_r)=\frac{p_r^2}{2\mu}+V_{\text{ef}}(r)$.

## 4. Simulación: potencial efectivo y órbita · Esencial

En unidades $\mu=k=1$. Elige el potencial, la energía $E$ y el momento angular $\ell$. A la izquierda: $V$ (punteada), la barrera centrífuga (rayada) y su suma $V_{\text{ef}}$, con la
línea de energía y los puntos de retorno. A la derecha, la órbita en el plano, integrada numéricamente desde el punto de retorno interior $r_{\min}$ con $\dot r=0$.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

POTENCIALES = {
    "gravitatorio  V = −1/r": (lambda r: -1 / r, lambda r: -1 / r**2),
    "oscilador  V = r²/2": (lambda r: r**2 / 2, lambda r: -r),
}

def potencial_efectivo(pot="gravitatorio  V = −1/r", E=-0.3, ell=1.0):
    V, F = POTENCIALES[pot]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.1, 1]})
    r = np.geomspace(0.005, 6, 6000)
    Vef = lambda x: V(x) + ell**2 / (2 * x**2)
    a1.plot(r, V(r), "C0", ls=":", lw=1.6, label="V(r)")
    a1.plot(r, ell**2 / (2 * r**2), "C1", ls="--", lw=1.6, label=r"$\ell^2/2\mu r^2$")
    a1.plot(r, Vef(r), "k", lw=2.4, label=r"$V_{ef}$")
    a1.axhline(E, color="C3", lw=1.5, label=f"E = {E:.2f}")
    a1.set_xlim(0, 6); a1.set_ylim(-1.5, 2.5)
    a1.set_xlabel("r"); a1.set_ylabel("energía"); a1.legend(fontsize=8, loc="upper right")
    f = E - Vef(r)
    cambios = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
    raices = [brentq(lambda x: E - Vef(x), r[i], r[i + 1]) for i in cambios]
    if not raices:
        a1.set_title("E por debajo del mínimo de V_ef: no hay movimiento", fontsize=10)
        a2.axis("off"); plt.tight_layout(); plt.show(); return
    a1.plot(raices, [E] * len(raices), "o", color="C3", mec="k", ms=7)
    a1.fill_between(r, E, Vef(r), where=(f > 0), color="C3", alpha=0.12)
    rmin = raices[0]
    ligada = len(raices) >= 2
    a1.set_title(f"r_min = {rmin:.2f}" + (f",  r_max = {raices[1]:.2f}  → órbita ligada" if ligada else "  → órbita abierta"), fontsize=10)
    def rhs(t, y):
        x, yy, vx, vy = y
        rr = np.hypot(x, yy)
        return [vx, vy, F(rr) * x / rr, F(rr) * yy / rr]
    tmax = 40.0
    sol = solve_ivp(rhs, [0, tmax], [rmin, 0, 0, ell / rmin], rtol=1e-10, atol=1e-12, dense_output=True)
    t = np.linspace(0, tmax, 4000)
    x, y, _, _ = sol.sol(t)
    dentro = np.hypot(x, y) < 8
    a2.plot(x[dentro], y[dentro], "C0", lw=1.6)
    a2.plot(0, 0, "o", color="C1", ms=9, label="centro")
    a2.plot(rmin, 0, "o", color="C3", mec="k", ms=7, label="inicio (r_min)")
    for rv in raices:
        a2.add_patch(plt.Circle((0, 0), rv, fill=False, ls=":", color="0.5"))
    lim = max(2.0, 1.15 * np.max(np.hypot(x[dentro], y[dentro])))
    a2.set_xlim(-lim, lim); a2.set_ylim(-lim, lim); a2.set_aspect("equal")
    a2.set_xlabel("x"); a2.set_ylabel("y"); a2.legend(fontsize=8, loc="upper right")
    a2.set_title("órbita en el plano", fontsize=10)
    plt.tight_layout(); plt.show()

potencial_efectivo()
```

```{code-cell}
:tags: [interactivo]
interact(potencial_efectivo, pot=Dropdown(options=list(POTENCIALES), value="gravitatorio  V = −1/r", description="potencial"),
         E=FloatSlider(min=-0.6, max=2.0, step=0.02, value=-0.3, description="E"),
         ell=FloatSlider(min=0.4, max=1.8, step=0.05, value=1.0, description="ℓ"));
```

**Para explorar:**

1. Con $V=-1/r$ y $\ell=1$, el mínimo de $V_{\text{ef}}$ está en $r_0=1$ con $E_{\min}=-0.5$. Pon $E=-0.5$: la órbita es un círculo. Sube a $E=-0.3$: elipse con $r_{\min}\approx0.61$ y $r_{\max}\approx2.72$ (ejercicio 4).
2. Cruza $E=0$: la elipse se abre y no vuelve. Sube $E$ a $1$: la trayectoria se endereza (hipérbola).
3. Cambia a $V=r^2/2$ con $\ell=1$ y $E=1.5$: la órbita es una elipse **centrada en el origen**, no con el centro en un foco. Ese contraste es el tema de la [U12](u12-kepler.ipynb).
4. Baja $\ell$ con $E$ fijo: $r_{\min}$ se acerca al centro. En el límite $\ell\to0$ el movimiento es radial.

## 5. La ecuación de Binet · Esencial

Muchas veces interesa la **forma** de la órbita $r(\varphi)$ y no la dependencia en el tiempo. Se cambia a $u=\frac1r$ y se usa $\varphi$ como "tiempo": con $\dot\varphi=\frac{\ell u^2}{\mu}$,

$$
\dot r=-\frac\ell\mu\frac{du}{d\varphi},\qquad \ddot r=-\frac{\ell^2u^2}{\mu^2}\frac{d^2u}{d\varphi^2},
$$

y sustituyendo en $\mu\ddot r=F(r)+\frac{\ell^2}{\mu r^3}$ (con $F=-V'$ la fuerza radial):

$$
\boxed{\ \frac{d^2u}{d\varphi^2}+u=-\frac{\mu}{\ell^2u^2}\,F\!\left(\frac1u\right)\ }
$$

Para la fuerza del inverso del cuadrado, $F=-ku^2$, el lado derecho es una constante y la ecuación es la de un oscilador forzado con $\omega=1$:

$$
u''+u=\frac{\mu k}{\ell^2}\quad\Longrightarrow\quad u=\frac{\mu k}{\ell^2}\left(1+e\cos(\varphi-\varphi_0)\right)\quad\Longleftrightarrow\quad r=\frac{p}{1+e\cos\varphi},\ \ p=\frac{\ell^2}{\mu k}.
$$

Es una **cónica** con el centro de fuerza en un foco, y $e$ queda fijada por la energía: evaluando $E=\frac{\ell^2}{2\mu r^2}-\frac kr$ en el perihelio $r=\frac{p}{1+e}$ se obtiene

$$
E=\frac{\mu k^2}{2\ell^2}\left(e^2-1\right)\qquad\Longleftrightarrow\qquad e=\sqrt{1+\frac{2E\ell^2}{\mu k^2}} .
$$

Los casos $e=0$, $0<e<1$, $e=1$, $e>1$ son círculo, elipse, parábola e hipérbola, que coinciden con la tabla de la sección 3 ($E=E_{\min}$, $E<0$, $E=0$, $E>0$). Los puntos de retorno son $r_{\min,\max}=\frac{p}{1\pm e}$.

Para la fuerza del oscilador, $F=-kr$, la ecuación es $u''+u=\frac{\mu k}{\ell^2u^3}$: no lineal, pero la solución es una elipse centrada en el origen, $u^2=\frac{\cos^2\varphi}{a^2}+\frac{\sin^2\varphi}{b^2}$ (ejercicio 9).

## 6. Solución por cuadraturas · Esencial

Tanto $t(r)$ como $\varphi(r)$ salen de integrar. De $\dot r=\pm\sqrt{\frac2\mu[E-V_{\text{ef}}(r)]}$ y $\dot\varphi=\frac\ell{\mu r^2}$:

$$
t-t_0=\int\frac{dr}{\sqrt{\frac2\mu\left[E-V(r)-\frac{\ell^2}{2\mu r^2}\right]}},\qquad
\varphi-\varphi_0=\int\frac{\ell\,dr/(\mu r^2)}{\sqrt{\frac2\mu\left[E-V(r)-\frac{\ell^2}{2\mu r^2}\right]}}.
$$

Para $V=-\frac kr$ la segunda integral da $\varphi=\arccos\left[\frac{1}{e}\left(\frac{\ell^2}{\mu kr}-1\right)\right]$, es decir, la misma órbita $r=\frac{p}{1+e\cos\varphi}$ que dio Binet. Son el mismo tipo de integral
que aparece en Hamilton-Jacobi (sección 8 de la [U10](u10-ecuaciones-hamilton.ipynb)): $W=\int p_r\,dr$ con $p_r=\sqrt{2\mu(E-V_{\text{ef}})}$.
Cuando el tiempo no es necesario, Binet es más corto; cuando sí lo es (el período), las cuadraturas son el camino.

> **Conexión con Cálculo Vectorial.** El plano de movimiento es el perpendicular al vector constante $\boldsymbol\ell$, y la fórmula de Kepler $dA/dt=\ell/2\mu$ es el área barrida por el producto vectorial $\frac12\mathbf r\times d\mathbf r$, que se estudia
> en las [teorema de Green](../vectorial/u07-green.ipynb) ($A=\frac12\oint(x\,dy-y\,dx)$).

## 7. Órbitas circulares y su estabilidad · Para profundizar

Una órbita circular de radio $r_0$ exige $V_{\text{ef}}'(r_0)=0$, es decir, $\frac{\ell^2}{\mu r_0^3}=V'(r_0)$ (la fuerza central iguala a $\mu\omega^2r_0$). Es **estable** si $V_{\text{ef}}''(r_0)>0$. Para $V=-\frac kr$,
$V_{\text{ef}}''(r_0)=\frac{k}{r_0^3}>0$ siempre: toda órbita circular de Kepler es estable. Una perturbación pequeña hace oscilar $r$ alrededor de $r_0$ con frecuencia $\omega_r=\sqrt{V_{\text{ef}}''(r_0)/\mu}$, y comparada con la
frecuencia de giro $\omega_\varphi=\frac{\ell}{\mu r_0^2}$, para Kepler sale $\omega_r=\omega_\varphi$: la elipse se cierra exactamente después de una vuelta (ejercicio 5). Para el oscilador, $\omega_r=2\omega_\varphi$. Este contraste es el corazón del teorema de
Bertrand de la [U12](u12-kepler.ipynb).

## Ejercicios

**1 ★.** La Luna ($m_L=0.0123\,m_T$) y la Tierra distan $384\,400$ km. ¿A qué distancia del centro de la Tierra está el centro de masa? ¿Cuánto vale $\mu/m_L$? (Radio terrestre: $6371$ km.)

<details>
<summary>Solución completa</summary>

$R_{\text{CM}}=d\,\frac{m_L}{m_T+m_L}=384\,400\cdot\frac{0.0123}{1.0123}\approx4671$ km, dentro de la Tierra (a unos $0.73$ de su radio). La masa reducida es $\mu=\frac{m_Lm_T}{m_L+m_T}=\frac{m_L}{1+0.0123}\approx0.988\,m_L$.

</details>

**2 ★.** Demuestra que para cualquier fuerza central $\frac{dA}{dt}=\frac{\ell}{2\mu}$ y calcula el área de una elipse de semiejes $a$, $b$ a partir de ella, en función del período $T$. Resultado: $ab\,\pi=\frac{\ell}{2\mu}T$.

<details>
<summary>Solución completa</summary>

$dA=\frac12r^2d\varphi$, así que $\frac{dA}{dt}=\frac12r^2\dot\varphi=\frac{\ell}{2\mu}$. En un período se barre toda la elipse, de área $\pi ab$: $\pi ab=\frac{\ell}{2\mu}T$, de donde $T=\frac{2\pi\mu ab}{\ell}$.

</details>

**3 ★ · opcional** *(es el oscilador de siempre con otra masa)*. Dos masas $m_1$ y $m_2$ unidas por un resorte de constante $k$ y longitud natural $\ell_0$, sobre una línea. Muestra que la distancia relativa oscila con $\omega=\sqrt{k/\mu}$. Para $m_1=m_2=m$, ¿cuánto vale?

<details>
<summary>Solución completa</summary>

$m_1\ddot x_1=k(x_2-x_1-\ell_0)$ y $m_2\ddot x_2=-k(x_2-x_1-\ell_0)$. Restando, $\ddot x_2-\ddot x_1=-k\left(\frac1{m_1}+\frac1{m_2}\right)(x_2-x_1-\ell_0)=-\frac k\mu(x_2-x_1-\ell_0)$, de donde $\omega=\sqrt{k/\mu}$. Con $m_1=m_2=m$, $\mu=\frac m2$ y $\omega=\sqrt{2k/m}$: más rápido que una sola masa $m$ en el mismo resorte.

</details>

**4 ★★.** Para $V=-\frac{k}{r}$ calcula el radio de la órbita circular, la energía mínima para un $\ell$ dado y los puntos de retorno de una órbita con $E<0$.

<details>
<summary>Pista 1</summary>

$V_{\text{ef}}'(r_0)=0$. Para los puntos de retorno, $E=V_{\text{ef}}(r)$ es una ecuación cuadrática en $u=\frac1r$.

</details>

<details>
<summary>Solución completa</summary>

$V_{\text{ef}}'=\frac k{r^2}-\frac{\ell^2}{\mu r^3}=0\Rightarrow r_0=\frac{\ell^2}{\mu k}$, y $E_{\min}=-\frac k{r_0}+\frac{\ell^2}{2\mu r_0^2}=-\frac{\mu k^2}{2\ell^2}$. Los puntos de retorno son $r_{\min,\max}=\frac{\ell^2}{\mu k(1\pm e)}$ con
$e=\sqrt{1+\frac{2E\ell^2}{\mu k^2}}$. Con $\mu=k=\ell=1$ y $E=-0.3$: $e=\sqrt{0.4}\approx0.632$ y $r_{\min}\approx0.613$, $r_{\max}\approx2.72$ (compara con la simulación).

</details>

**5 ★★.** Con $V=-\frac kr$, perturba la órbita circular $r_0=\frac{\ell^2}{\mu k}$ y halla la frecuencia $\omega_r$ de las oscilaciones radiales. Compárala con $\omega_\varphi=\frac{\ell}{\mu r_0^2}$.

<details>
<summary>Solución completa</summary>

$V_{\text{ef}}''(r_0)=-\frac{2k}{r_0^3}+\frac{3\ell^2}{\mu r_0^4}=-\frac{2k}{r_0^3}+\frac{3k}{r_0^3}=\frac k{r_0^3}$, usando $\ell^2=\mu kr_0$. Entonces $\omega_r^2=\frac{k}{\mu r_0^3}$. Por otro lado $\omega_\varphi^2=\frac{\ell^2}{\mu^2r_0^4}=\frac{k}{\mu r_0^3}$. Son iguales: $\omega_r=\omega_\varphi$.

</details>

**6 ★★.** Deduce la órbita $r(\varphi)$ de la fuerza $F=-\frac k{r^2}$ con la ecuación de Binet y comprueba que $E=\frac{\mu k^2}{2\ell^2}(e^2-1)$.

<details>
<summary>Solución completa</summary>

$u''+u=\frac{\mu k}{\ell^2}$ tiene solución $u=\frac{\mu k}{\ell^2}(1+e\cos\varphi)$ (el origen de $\varphi$ se escoge en el perihelio). En ese punto $r=\frac{\ell^2}{\mu k(1+e)}$ y $\dot r=0$, así que $E=\frac{\ell^2}{2\mu r^2}-\frac kr=\frac{\mu k^2(1+e)^2}{2\ell^2}-\frac{\mu k^2(1+e)}{\ell^2}=\frac{\mu k^2}{2\ell^2}\left[(1+e)^2-2(1+e)\right]=\frac{\mu k^2}{2\ell^2}(e^2-1)$.

</details>

**7 ★★ · opcional** *(otra forma de usar Binet)*. Para la fuerza atractiva $F=-\frac{k}{r^3}$, ¿cuál es la ecuación de Binet? Distingue los casos $\ell^2>\mu k$ y $\ell^2<\mu k$.

<details>
<summary>Solución completa</summary>

$F(1/u)=-ku^3$, así que $u''+u=\frac{\mu k}{\ell^2}u$, es decir, $u''+\left(1-\frac{\mu k}{\ell^2}\right)u=0$. Si $\ell^2>\mu k$ el coeficiente es positivo y $u=A\cos(\lambda\varphi)$ con $\lambda=\sqrt{1-\mu k/\ell^2}$: la partícula pasa una vez cerca del centro y se aleja. Si $\ell^2<\mu k$ el coeficiente es negativo, $u$ crece exponencialmente
con $\varphi$ y la partícula cae en espiral al centro. El caso $\ell^2=\mu k$ es la frontera.

</details>

**8 ★★.** Escribe $H(r,p_r,p_\varphi)$ para el problema de dos cuerpos reducido, deduce las ecuaciones de Hamilton, y comprueba que $\mu\ddot r=-V_{\text{ef}}'(r)$ con $\ell=p_\varphi$.

<details>
<summary>Solución completa</summary>

$H=\frac{p_r^2}{2\mu}+\frac{p_\varphi^2}{2\mu r^2}+V(r)$. $\dot r=\frac{p_r}\mu$, $\dot\varphi=\frac{p_\varphi}{\mu r^2}$, $\dot p_r=\frac{p_\varphi^2}{\mu r^3}-V'(r)$, $\dot p_\varphi=0$. Derivando la primera, $\mu\ddot r=\dot p_r=\frac{\ell^2}{\mu r^3}-V'=-\frac d{dr}\left[V+\frac{\ell^2}{2\mu r^2}\right]$.

</details>

**9 ★★★.** Muestra que la elipse centrada $u^2=\frac{\cos^2\varphi}{a^2}+\frac{\sin^2\varphi}{b^2}$ resuelve la ecuación de Binet de la fuerza $F=-kr$ si $\ell=\mu ab\sqrt{k/\mu}$. ¿Cuántas veces oscila $r$ entre máximo y mínimo en una vuelta?

<details>
<summary>Pista 1</summary>

La ecuación es $u''+u=\frac{\mu k}{\ell^2u^3}$. Calcula $u''+u$ para esa $u$ y compárala con $\frac1{a^2b^2u^3}$.

</details>

<details>
<summary>Solución completa</summary>

Derivando $u^2$ dos veces con respecto a $\varphi$ y usando $u''u+u'^2$ se obtiene $u''+u=\frac1{a^2b^2u^3}$ (se comprueba con SymPy). Igualando con $\frac{\mu k}{\ell^2u^3}$: $\ell^2=\mu k\,a^2b^2$, es decir $\ell=\mu ab\sqrt{k/\mu}=ab\sqrt{\mu k}$. La distancia al centro es máxima ($r=a$) en $\varphi=0$ y $\pi$ y mínima ($r=b$) en $\pm\frac\pi2$: dos oscilaciones completas por vuelta, $\omega_r=2\omega_\varphi$, y por eso $r(\varphi)$ se repite cada $\pi$ (media vuelta).

</details>

## Errores comunes

- **Reemplazar $\dot\varphi$ por $\ell/\mu r^2$ en el lagrangiano.** Cambia el signo de la barrera centrífuga. Se hace en las **ecuaciones de movimiento** (o en $H$, donde $p_\varphi$ sí es una variable).
- **Olvidar la masa reducida.** En problemas con masas comparables (Tierra-Luna, un átomo de hidrógeno, estrellas binarias) la masa que entra en $\ell$, $E$ y $T$ es $\mu$, no $m_1$.
- **Dibujar solo $V$ y no $V_{\text{ef}}$.** El $\ell^2/2\mu r^2$ es esencial: sin él, $V=-k/r$ no tendría un mínimo y no habría órbitas circulares.
- **Pensar que la elipse de Kepler y la del oscilador son lo mismo.** En Kepler el centro de fuerza está en un **foco**; en el oscilador, en el **centro**. En $\ell\to0$ las dos degeneran en un segmento, pero uno pasa por el centro de fuerza en el extremo y el otro, por el medio.
- **Usar Binet con $\ell=0$.** La fórmula divide entre $\ell^2$; el movimiento radial se trata con $E=\frac12\mu\dot r^2+V$.

## Quiz

```{quiz} U11 · Fuerza central y potencial efectivo
? La masa reducida de un sistema de dos cuerpos $m_1$, $m_2$ es
- [x] $\frac{m_1m_2}{m_1+m_2}$
- [ ] $\frac{m_1+m_2}{2}$ :: Ese es el promedio, no la masa reducida.
- [ ] $m_1+m_2$ :: Esa es la masa total, que se mueve con el centro de masa.
> Si $m_2\gg m_1$, $\mu\approx m_1$.

? En una fuerza central, ¿qué cantidad se conserva siempre además de la energía?
- [x] El momento angular $\ell=\mu r^2\dot\varphi$
- [ ] El momento lineal de la partícula relativa :: La fuerza central lo cambia.
- [ ] La distancia al centro :: Solo en órbitas circulares.
> Es el momento de la coordenada cíclica $\varphi$.

? La segunda ley de Kepler, $dA/dt=$ constante, es consecuencia de
- [x] la conservación del momento angular, válida para cualquier fuerza central
- [ ] la forma $1/r^2$ de la gravedad :: No depende de la forma de $F(r)$.
- [ ] la conservación de la energía :: La energía se conserva, pero no implica esta ley.
> $dA/dt=\ell/2\mu$.

? El potencial efectivo es
- [x] $V(r)+\frac{\ell^2}{2\mu r^2}$
- [ ] $V(r)-\frac{\ell^2}{2\mu r^2}$ :: Sale así si se reemplaza $\dot\varphi$ en el lagrangiano; es el error común.
- [ ] $V(r)+\frac12\mu\dot r^2$ :: Eso es la energía total.
> La barrera centrífuga es repulsiva.

? Con $V=-1/r$, $\mu=1$ y $\ell=1$ (unidades arbitrarias), ¿cuál es la energía mínima posible (órbita circular)?
= -0.5 ~ 0.01
> $E_{\min}=-\frac{\mu k^2}{2\ell^2}=-0.5$.

? Para $F\propto-1/r^2$, una órbita con $E>0$ es
- [x] una hipérbola
- [ ] una elipse :: Eso es $E<0$.
- [ ] una parábola :: Eso es $E=0$ exactamente.
> $e=\sqrt{1+2E\ell^2/\mu k^2}>1$.

? Con $\mu=k=\ell=1$ y $E=-0.3$, ¿cuánto vale la excentricidad de la órbita de Kepler?
= 0.632 ~ 0.01
> $e=\sqrt{1+2(-0.3)}=\sqrt{0.4}\approx0.632$.

? Dos masas iguales $m$ unidas por un resorte $k$ oscilan en la variable relativa con $\omega=$
- [x] $\sqrt{2k/m}$
- [ ] $\sqrt{k/m}$ :: Esa sería una sola masa $m$ contra una pared.
- [ ] $\sqrt{k/2m}$ :: La masa reducida es $m/2$, que aumenta la frecuencia.
> $\mu=\frac m2$.
```

## Tarjetas de repaso

<details>
<summary>Masa reducida</summary>

$\mathbf r=\mathbf r_1-\mathbf r_2$, $\mu=\frac{m_1m_2}{m_1+m_2}$. $L=\frac12M\dot{\mathbf R}^2+\frac12\mu\dot{\mathbf r}^2-V(r)$: el centro de masa va en línea recta y la relativa es un problema de un cuerpo.

</details>

<details>
<summary>Ley de las áreas</summary>

$p_\varphi=\mu r^2\dot\varphi=\ell$ constante. $\frac{dA}{dt}=\frac\ell{2\mu}$ para **toda** fuerza central. El movimiento es plano y no invierte el sentido de giro.

</details>

<details>
<summary>Potencial efectivo</summary>

$V_{\text{ef}}=V+\frac{\ell^2}{2\mu r^2}$, $E=\frac12\mu\dot r^2+V_{\text{ef}}$. Retornos: $E=V_{\text{ef}}$. Mínimo de $V_{\text{ef}}$: órbita circular. Kepler: $r_0=\frac{\ell^2}{\mu k}$, $E_{\min}=-\frac{\mu k^2}{2\ell^2}$.

</details>

<details>
<summary>Binet</summary>

$u=1/r$: $u''+u=-\frac{\mu}{\ell^2u^2}F(1/u)$. Para $F=-ku^2$: $u=\frac{\mu k}{\ell^2}(1+e\cos\varphi)$, $e=\sqrt{1+\frac{2E\ell^2}{\mu k^2}}$.

</details>

<details>
<summary>Cuadraturas</summary>

$t=\int\frac{dr}{\sqrt{\frac2\mu(E-V_{\text{ef}})}}$, $\varphi=\int\frac{\ell\,dr/\mu r^2}{\sqrt{\frac2\mu(E-V_{\text{ef}})}}$. *Para profundizar:* Kepler: $\omega_r=\omega_\varphi$ (se cierra); oscilador: $\omega_r=2\omega_\varphi$.

</details>

## Para leer más

- **Goldstein**: el capítulo del problema de fuerzas centrales, en las secciones de la **reducción a un cuerpo equivalente**, las **ecuaciones del movimiento y las integrales primeras**, el **potencial efectivo y la clasificación de las órbitas** y la **ecuación diferencial de la órbita** (Binet).
- **Marion y Hand-Finch**: el capítulo de movimiento en un campo de fuerzas centrales, en las secciones de **energía y potencial efectivo** y de la **ecuación de la órbita**.
- **Kleppner-Kolenkow**: el capítulo de fuerzas centrales y movimiento planetario, en las secciones de la **masa reducida** y del **movimiento en un campo central**.
