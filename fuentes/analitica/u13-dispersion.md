# U13 · Dispersión y sección eficaz (Rutherford)

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U11](u11-fuerza-central.ipynb) (masa reducida, $V_{\text{ef}}$, Binet) y [U12](u12-kepler.ipynb) (órbitas de Kepler: las de Rutherford son su versión no ligada).
**Al terminar podrás:** definir parámetro de impacto, ángulo de dispersión y sección eficaz diferencial; calcular el ángulo de deflexión de una fuerza central por cuadratura; deducir la fórmula de Rutherford; pasar de
centro de masa a laboratorio, y analizar colisiones elásticas e inelásticas.

## La idea · 🟢 NÚCLEO

Gran parte de lo que sabemos de la estructura de la materia viene de **lanzar cosas contra otras cosas y ver cómo salen desviadas**: Rutherford contra una lámina de oro (el núcleo atómico), los aceleradores de partículas, el
choque de un neutrón contra núcleos de un reactor. En esos experimentos nadie puede seguir una trayectoria individual: se lanza un haz uniforme y se **cuentan** las partículas que salen en cada dirección.
La mecánica de fuerzas centrales de la [U11](u11-fuerza-central.ipynb) y la [U12](u12-kepler.ipynb) responde la pregunta de "dado el parámetro de impacto $b$ de una partícula, ¿a qué ángulo sale?", y la **sección eficaz** convierte esa respuesta en el
número que se compara con lo medido. Es el mismo problema de Kepler con $E>0$: la hipérbola.

## 1. Geometría de la dispersión y sección eficaz · 🟢 NÚCLEO

Un haz uniforme de partículas con velocidad $v_\infty$ y energía $E=\frac12\mu v_\infty^2$ (en el sistema del centro de masa) se acerca a un centro dispersor. Cada partícula tiene un **parámetro de impacto** $b$, la distancia entre su línea de
vuelo inicial y el centro, y sale con un **ángulo de dispersión** $\Theta(b)$ respecto a la dirección inicial. El momento angular es $\ell=\mu v_\infty b=b\sqrt{2\mu E}$.

Si $I$ es la intensidad del haz (partículas por área y por tiempo), las que llegan con parámetro de impacto entre $b$ y $b+db$ son $I\,2\pi b\,db$, y salen dentro del ángulo sólido $d\Omega=2\pi\sin\Theta\,d\Theta$. La **sección eficaz diferencial** es el área de haz por unidad de ángulo sólido:

$$
\boxed{\ \sigma(\Theta)=\frac{dN/d\Omega}{I}=\frac{b}{\sin\Theta}\left|\frac{db}{d\Theta}\right|\ }
$$

(el valor absoluto porque $b$ decrece al aumentar $\Theta$). Tiene dimensiones de área, $[\sigma]=\text{m}^2/\text{sr}$, y la **sección eficaz total** es $\sigma_{\text{tot}}=\int\sigma\,d\Omega$. Una unidad natural en física nuclear es el **barn**, $1\,\text{b}=10^{-28}\,\text{m}^2=100\,\text{fm}^2$.
Para contar: si una lámina tiene $n_{\text{blanco}}$ núcleos por área, el número de partículas dispersadas en $d\Omega$ es $dN=I\,n_{\text{blanco}}\,\sigma\,d\Omega$ por unidad de tiempo.

**Ejemplo: esfera dura de radio $R$.** La partícula rebota especularmente. Si llega con parámetro $b$, la normal en el punto de choque forma un ángulo $\alpha$ con la dirección de llegada con $\sin\alpha=\frac bR$, y sale desviada
$\Theta=\pi-2\alpha$, es decir $b=R\cos\frac\Theta2$. Entonces

$$
\sigma=\frac{R\cos\frac\Theta2}{\sin\Theta}\cdot\frac R2\sin\frac\Theta2=\frac{R^2}4,\qquad\sigma_{\text{tot}}=\frac{R^2}4\cdot4\pi=\pi R^2 .
$$

La dispersión es **isótropa** y el total es el área geométrica de la esfera: una conclusión que se espera de una pelota. Con un potencial blando, el total puede ser infinito (sección 3).

## 2. El ángulo de deflexión por cuadratura · 🟢 NÚCLEO

De la [U11](u11-fuerza-central.ipynb), sección 6, el ángulo barrido de $r=\infty$ a $r_{\min}$ y de nuevo a $\infty$ es $2\int_{r_{\min}}^\infty\frac{\ell\,dr/(\mu r^2)}{\sqrt{\frac2\mu[E-V_{\text{ef}}]}}$. Una partícula sin fuerza barre exactamente $\pi$ en el plano
(pasa de un lado a otro), así que la desviación es $\pi$ menos el barrido:

$$
\boxed{\ \Theta(b)=\pi-2\int_{r_{\min}}^\infty\frac{b\,dr}{r^2\sqrt{1-\frac{V(r)}{E}-\frac{b^2}{r^2}}}\ }
$$

con $r_{\min}$ la mayor raíz de $1-\frac{V}{E}-\frac{b^2}{r^2}=0$. Con $u=\frac1r$ se vuelve $\int_0^{u_{\max}}\frac{b\,du}{\sqrt{1-V/E-b^2u^2}}$. Para $V=0$, $u_{\max}=\frac1b$ y la integral vale $\frac\pi2$:
$\Theta=0$. Dado $V(r)$, se calcula $\Theta(b)$ (a mano o numéricamente), se invierte a $b(\Theta)$ y se obtiene $\sigma$.

## 3. Dispersión de Rutherford · 🟢 NÚCLEO

Para el potencial de Coulomb **repulsivo**, $V=\frac kr$ con $k=\frac{Z_1Z_2e^2}{4\pi\varepsilon_0}>0$, la trayectoria es una hipérbola (la [U12](u12-kepler.ipynb) con $E>0$ y $k\to-k$). La excentricidad es

$$
e=\sqrt{1+\frac{2E\ell^2}{\mu k^2}}=\sqrt{1+\left(\frac{2Eb}{k}\right)^2}
$$

(usando $\ell^2=2\mu Eb^2$). La órbita $r=\frac{p}{e\cos\varphi-1}$, con $p=\frac{\ell^2}{\mu k}$, existe para $|\varphi|<\varphi_\infty$ con $\cos\varphi_\infty=\frac1e$. La partícula barre $2\varphi_\infty$, así que $\Theta=\pi-2\varphi_\infty$ y

$$
\tan\frac\Theta2=\cot\varphi_\infty=\frac{1}{\sqrt{e^2-1}}=\frac{k}{2Eb}\qquad\Longleftrightarrow\qquad\boxed{\ b=\frac{k}{2E}\cot\frac\Theta2\ }
$$

Aplicando la definición de $\sigma$ (se comprueba con SymPy):

$$
\boxed{\ \sigma(\Theta)=\left(\frac{k}{4E}\right)^2\frac{1}{\sin^4\frac\Theta2}=\left(\frac{Z_1Z_2e^2}{16\pi\varepsilon_0E}\right)^2\frac{1}{\sin^4\frac\Theta2}\ }
$$

Es la **fórmula de Rutherford**. Propiedades:

- **Proporcional a $Z_1^2Z_2^2/E^2$.** Doble carga, cuádruple de partículas desviadas; doble energía, la cuarta parte.
- **Idéntica para fuerza atractiva.** Solo entra $k^2$. Cambia el sentido de giro (la partícula se desvía hacia el centro), no la distribución. Vale también para gravedad.
- **Diverge a ángulos pequeños** como $\Theta^{-4}$: el potencial de Coulomb es de alcance infinito, y hasta una partícula que pasa muy lejos se desvía un poquito. Por eso la sección eficaz **total** es infinita. En cambio, la parte con $\Theta>\Theta_0$ es finita: $\sigma(>\Theta_0)=\pi b(\Theta_0)^2=\pi\left(\frac k{2E}\right)^2\cot^2\frac{\Theta_0}2$. En la práctica los átomos apantallan la carga a distancias grandes y el total se vuelve finito.
- **Distancia de máximo acercamiento.** En un choque frontal ($b=0$) la energía cinética se agota donde $\frac kr=E$: $d=\frac kE$. Si $d$ es mayor que el tamaño del núcleo, la fuerza es puramente coulombiana y la fórmula vale. Cuando Geiger y Marsden vieron partículas rebotar hacia atrás (a $\Theta>90°$) en una lámina de oro, la fórmula de Rutherford ajustó los conteos con precisión y reveló
  un núcleo de tamaño $\lesssim d$, mucho menor que el átomo (ejercicios 2 y 8).

> 🔗 **Conexión con Electricidad y Magnetismo.** Con $k=\frac{Z_1Z_2e^2}{4\pi\varepsilon_0}$ todo viene de la [ley de Coulomb](../em/u01-coulomb-campo.ipynb). El potencial de Coulomb (alcance infinito) es la razón de que $\sigma_{\text{tot}}$ diverja; lo mismo ocurre con la
> gravedad. En un plasma o en un metal, el **apantallamiento** (potencial de Yukawa $\frac ke^{-r/\lambda}/r$) corta el alcance y devuelve una sección total finita.

> 🔗 **Conexión con Probabilidad y Estadística.** Contar partículas dispersadas en un detector es un proceso de **Poisson**: si en promedio llegan $N$ partículas, la fluctuación estadística es $\sqrt N$, y el error relativo de $\sigma$ medida es $\frac{1}{\sqrt N}$ (ver los
> [modelos discretos](../probabilidad/u06a-modelos-discretos.ipynb)). Para ver el $\sin^{-4}$ a $5\,\%$ hay que juntar $\gtrsim400$ cuentas por ángulo.

## 4. Simulación: haz de partículas contra un dispersor · 🟢 NÚCLEO

Un haz uniforme (los parámetros de impacto $b_j$ se reparten con espaciado fijo, arriba y abajo) incide desde la izquierda sobre el centro. En unidades $\mu=k=1$ (para el potencial de Coulomb); $E$ ajustable. Las trayectorias de Coulomb se dibujan
con la solución exacta (hipérbolas); los puntos de la derecha se calculan integrando numéricamente las ecuaciones de movimiento desde lejos, y la curva es la fórmula $\Theta(b)$ analítica. Con "esfera dura" se ve el caso isótropo.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

RAD = 1.5   # radio de la esfera dura

def hiperbola(b, E, signo, rmax=14.0):
    """Trayectoria de Coulomb (k = mu = 1) con incidencia por la izquierda, parámetro de impacto b > 0."""
    p = 2 * E * b**2
    e = np.sqrt(1 + (2 * E * b) ** 2)
    if signo > 0:   # repulsivo: r = p / (e cos φ − 1)
        phi_inf = np.arccos(1 / e); c0 = (p / rmax + 1) / e
    else:           # atractivo: r = p / (1 + e cos φ)
        phi_inf = np.arccos(-1 / e); c0 = (p / rmax - 1) / e
    phi_lim = np.arccos(c0)
    phi = np.linspace(-phi_lim, phi_lim, 500)
    r = p / (e * np.cos(phi) - 1) if signo > 0 else p / (1 + e * np.cos(phi))
    ang = phi + phi_inf - np.pi
    return r * np.cos(ang), -r * np.sin(ang)      # el signo menos pone la partícula entrante en y = +b

def deflexion_numerica(b, E, signo, X0=400.0):
    v = np.sqrt(2 * E)
    def rhs(t, y):
        x, yy, vx, vy = y
        r = np.hypot(x, yy)
        return [vx, vy, signo * x / r**3, signo * yy / r**3]
    ev = lambda t, y: np.hypot(y[0], y[1]) - X0
    ev.terminal = True; ev.direction = 1
    s = solve_ivp(rhs, [0, 1e5], [-X0, b, v, 0], events=ev, rtol=1e-10, atol=1e-12)
    return abs(np.degrees(np.arctan2(s.y[3, -1], s.y[2, -1])))

def dispersion(pot="repulsivo  V = +1/r", E=1.0):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.3, 1]})
    bs = np.linspace(0.2, 2.6, 11)
    coul = pot.startswith(("repulsivo", "atractivo"))
    signo = 1 if pot.startswith("repulsivo") else -1
    for b in bs:
        for s_ in (1, -1):
            if coul:
                x, y = hiperbola(b, E, signo)
            else:
                if b < RAD:
                    hx = -np.sqrt(RAD**2 - b**2); n = np.array([hx, b]) / RAD
                    w = np.array([1.0, 0]) - 2 * n[0] * n
                    x = np.array([-14, hx, hx + 20 * w[0]]); y = np.array([b, b, b + 20 * w[1]])
                else:
                    x = np.array([-14, 14.0]); y = np.array([b, b])
            a1.plot(x, s_ * y, color="C0", lw=1.0, alpha=0.9 if s_ == 1 else 0.5)
    if coul:
        a1.plot(0, 0, "o", color="C1" if signo > 0 else "C2", ms=10)
    else:
        a1.add_patch(plt.Circle((0, 0), RAD, color="C1", alpha=0.35))
    a1.set_xlim(-12, 12); a1.set_ylim(-4.5, 4.5); a1.set_aspect("equal")
    a1.set_xlabel("x"); a1.set_ylabel("y")
    a1.set_title(f"E = {E:.2f}   (V = ±1/r)" if coul else f"esfera dura, R = {RAD}", fontsize=10)
    bb = np.linspace(0.01, 3.2, 400)
    if coul:
        Th = np.degrees(2 * np.arctan(1 / (2 * E * bb)))
        a2.plot(bb, Th, "C0", lw=2, label=r"$\Theta=2\arctan\frac{k}{2Eb}$")
        num = [deflexion_numerica(b, E, signo) for b in bs]
        a2.plot(bs, num, "o", color="C3", ms=6, label="integración numérica")
        a2.set_title(f"b(90°) = k/2E = {1 / (2 * E):.2f},  σ(90°) = {1 / (2 * E)**2:.2f}  (unidades k = 1)", fontsize=10)
    else:
        Th = np.where(bb < RAD, 2 * np.degrees(np.arccos(np.clip(bb / RAD, -1, 1))), 0)
        a2.plot(bb, Th, "C0", lw=2, label=r"$\Theta=2\arccos(b/R)$")
        a2.set_title(f"σ = R²/4 = {RAD**2 / 4:.3f} (isótropa),  σ_total = πR² = {np.pi * RAD**2:.2f}", fontsize=10)
    a2.set_xlabel("parámetro de impacto b"); a2.set_ylabel("ángulo de dispersión Θ (grados)")
    a2.set_ylim(0, 185); a2.set_yticks(np.arange(0, 181, 30)); a2.legend(fontsize=8, loc="upper right")
    plt.tight_layout(); plt.show()

dispersion()
```

```{code-cell}
:tags: [interactivo]
interact(dispersion, pot=Dropdown(options=["repulsivo  V = +1/r", "atractivo  V = −1/r", "esfera dura"], value="repulsivo  V = +1/r", description="dispersor"),
         E=FloatSlider(min=0.3, max=4.0, step=0.1, value=1.0, description="E"));
```

**Para explorar:**

1. Con $V=+1/r$ y $E=1$: $b(90°)=0.5$. Las partículas con $b<0.5$ salen desviadas más de $90°$; con $b=0.2$, $\Theta=136°$. Los puntos rojos (numéricos) caen sobre la curva.
2. Sube $E$: las trayectorias se enderezan, porque la energía cinética gana a la repulsión; para el mismo $b$ el ángulo baja, y el $b$ que da un $\Theta$ dado es proporcional a $1/E$.
3. Cambia a atractivo: las trayectorias se curvan hacia el centro con el **mismo** $\Theta(b)$, pero en sentido contrario. Por eso Rutherford no distingue el signo de la carga.
4. Con la esfera dura, todas las $b<R$ rebotan y las demás pasan sin desviarse; la gráfica de $\Theta(b)$ es un arco de coseno.

## 5. Del centro de masa al laboratorio · 🟢 NÚCLEO

Los cálculos anteriores usan la partícula relativa de masa $\mu$ ([U11](u11-fuerza-central.ipynb)): el ángulo $\Theta$ es el del **sistema del centro de masa** (CM). En el laboratorio el blanco $m_2$ está en reposo y el proyectil $m_1$ llega con velocidad $v_0$; el CM
se mueve con $V_{\text{cm}}=\frac{m_1}{m_1+m_2}v_0$. En el CM, el proyectil tiene velocidad $\frac{m_2}{m_1+m_2}v_0$ antes y después (choque elástico: solo cambia la dirección). Sumando $V_{\text{cm}}$ a la velocidad de salida:

$$
\boxed{\ \tan\theta_{\text{lab}}=\frac{\sin\Theta}{\rho+\cos\Theta},\qquad\rho=\frac{m_1}{m_2}\ }
$$

Casos:

- **$\rho<1$** (proyectil ligero): $\theta_{\text{lab}}$ cubre todo el rango $0$ a $\pi$; hay rebote hacia atrás.
- **$\rho=1$** (masas iguales): $\tan\theta_{\text{lab}}=\tan\frac\Theta2$, es decir $\theta_{\text{lab}}=\frac\Theta2$ y **nunca más de $90°$**. Si el blanco está en reposo, las dos partículas salen a $90°$ una de otra.
- **$\rho>1$** (proyectil pesado): $\theta_{\text{lab}}$ no pasa de $\theta_{\max}=\arcsin\frac1\rho$. Un proyectil pesado nunca rebota hacia atrás contra uno liviano.

La energía que recibe el blanco es

$$
\frac{T_2}{T_0}=\frac{4m_1m_2}{(m_1+m_2)^2}\sin^2\frac\Theta2=\frac{4\rho}{(1+\rho)^2}\sin^2\frac\Theta2,
$$

con $T_0=\frac12m_1v_0^2$. Es máxima en el choque frontal ($\Theta=\pi$) y vale $1$ solo si $\rho=1$: **una bola de billar le entrega toda su energía a otra igual**. Con $\rho\ll1$ (un neutrón contra carbono, $\rho=\frac1{12}$) el máximo es $\frac{48}{169}\approx28\,\%$ por choque: por eso los moderadores de los reactores son materiales ligeros.

```{code-cell}
:tags: [hide-input]
def lab_cm(rho=1.0):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.5))
    Th = np.linspace(0.001, np.pi, 600)
    for r_, c in [(0.2, "0.7"), (1.0, "C2"), (3.0, "0.7")]:
        a1.plot(np.degrees(Th), np.degrees(np.arctan2(np.sin(Th), r_ + np.cos(Th))), color=c, lw=1.2, ls="--")
    th_lab = np.degrees(np.arctan2(np.sin(Th), rho + np.cos(Th)))
    a1.plot(np.degrees(Th), th_lab, "C0", lw=2.6, label=f"ρ = m₁/m₂ = {rho:.2f}")
    if rho > 1:
        tmax = np.degrees(np.arcsin(1 / rho))
        a1.axhline(tmax, color="C3", lw=1, ls=":"); a1.text(5, tmax + 3, f"θ_máx = {tmax:.1f}°", color="C3", fontsize=9)
    a1.set_xlim(0, 180); a1.set_ylim(0, 185); a1.set_xticks(np.arange(0, 181, 30)); a1.set_yticks(np.arange(0, 181, 30))
    a1.set_xlabel("Θ en el centro de masa (grados)"); a1.set_ylabel("θ en el laboratorio (grados)")
    a1.set_title("rayas: ρ = 0.2, 1 (θ = Θ/2) y 3", fontsize=10); a1.legend(fontsize=8, loc="lower right")
    a2.plot(np.degrees(Th), 4 * rho / (1 + rho) ** 2 * np.sin(Th / 2) ** 2, "C1", lw=2.4)
    a2.set_xlim(0, 180); a2.set_ylim(0, 1.05); a2.set_xticks(np.arange(0, 181, 30))
    a2.set_xlabel("Θ en el centro de masa (grados)"); a2.set_ylabel("T₂ / T₀  (energía que recibe el blanco)")
    a2.set_title(f"máximo = 4ρ/(1+ρ)² = {4 * rho / (1 + rho) ** 2:.3f}", fontsize=10)
    plt.tight_layout(); plt.show()

lab_cm()
```

```{code-cell}
:tags: [interactivo]
interact(lab_cm, rho=FloatSlider(min=0.1, max=4.0, step=0.1, value=1.0, description="ρ = m₁/m₂"));
```

## 6. Colisiones elásticas e inelásticas · 🟢 NÚCLEO

En una colisión **elástica** se conserva la energía cinética. En una **inelástica** parte se pierde (calor, deformación, excitación de un núcleo), pero siempre se conserva el momento total. Todo se ve mejor en el CM: las velocidades relativas antes y después son $u=v_1-v_2$ y $u'=-\varepsilon\,u$,
donde $\varepsilon$ es el **coeficiente de restitución** ($\varepsilon=1$ elástica, $\varepsilon=0$ perfectamente inelástica, los dos cuerpos quedan pegados). Entonces:

$$
\boxed{\ \Delta T=T_{\text{antes}}-T_{\text{después}}=\tfrac12\mu\,(1-\varepsilon^2)\,u^2\ }
$$

La energía cinética del CM, $\frac12MV_{\text{cm}}^2$, **nunca** se pierde; solo se disipa la energía relativa $\frac12\mu u^2$. En el caso perfectamente inelástico con el blanco en reposo, la fracción perdida es $\frac{\Delta T}{T_0}=\frac{m_2}{m_1+m_2}$: si el proyectil es muy ligero ($m_1\ll m_2$) se disipa casi todo, y si es muy pesado ($m_1\gg m_2$), casi nada.
El rango de la energía que se puede convertir en otras formas (un nuevo estado, una partícula) en un choque de partículas se llama **energía disponible en el CM** y es $\frac12\mu u^2$; por eso los colisionadores de partículas lanzan haces uno contra otro (CM en reposo) en lugar de contra un blanco fijo.

## 7. Dos aspectos más · 🔵 PROFUNDIZACIÓN

**Sección eficaz en el laboratorio.** El número de partículas es el mismo en un elemento de ángulo sólido $d\Omega_{\text{cm}}$ del CM y en su imagen $d\Omega_{\text{lab}}$: $\sigma_{\text{lab}}(\theta)\,d\Omega_{\text{lab}}=\sigma_{\text{cm}}(\Theta)\,d\Omega_{\text{cm}}$. Con masas iguales, $\Theta=2\theta$ y
$\sigma_{\text{lab}}(\theta)=4\cos\theta\;\sigma_{\text{cm}}(2\theta)$ (ejercicio 10). Para blancos mucho más pesados ($\rho\to0$) la diferencia es despreciable, que es lo que supone Rutherford con núcleos de oro.

**La partícula no siempre cae.** Para $V=-\frac{A}{r^2}$ (más atractivo que la barrera centrífuga si $A>\frac{\ell^2}{2\mu}$), una partícula con $b<b_c=\sqrt{\frac{A}{E}}$ no tiene punto de retorno y **cae al centro**: la sección eficaz de **captura** es $\pi b_c^2=\frac{\pi A}{E}$, finita aunque el potencial sea de alcance infinito.
Es un ejemplo en el que la sección eficaz de **captura** es finita aunque el potencial sea de alcance infinito.

## Ejercicios

**1 ★.** Comprueba que para la esfera dura $b=R\cos\frac\Theta2$ lleva a $\sigma=\frac{R^2}4$ y $\sigma_{\text{tot}}=\pi R^2$.

<details>
<summary>Solución completa</summary>

$\frac{db}{d\Theta}=-\frac R2\sin\frac\Theta2$. Entonces $\sigma=\frac{b}{\sin\Theta}\left|\frac{db}{d\Theta}\right|=\frac{R\cos\frac\Theta2}{2\sin\frac\Theta2\cos\frac\Theta2}\cdot\frac R2\sin\frac\Theta2=\frac{R^2}4$. Integrando sobre $4\pi$ sr: $\sigma_{\text{tot}}=\pi R^2$.

</details>

**2 ★.** Una partícula $\alpha$ ($Z_1=2$) de $5$ MeV contra un núcleo de oro ($Z_2=79$). Con $\frac{e^2}{4\pi\varepsilon_0}=1.44$ MeV·fm, calcula $k$, la distancia de máximo acercamiento en un choque frontal y el parámetro de impacto que da $\Theta=90°$.

<details>
<summary>Solución completa</summary>

$k=Z_1Z_2\frac{e^2}{4\pi\varepsilon_0}=158\cdot1.44=227.5$ MeV·fm. Máximo acercamiento: $d=\frac kE=\frac{227.5}5\approx45.5$ fm, mucho mayor que el radio del núcleo de oro ($\approx7$ fm): la fuerza es solo coulombiana. Para $90°$: $b=\frac{k}{2E}\cot45°=22.8$ fm.

</details>

**3 ★★.** Con la ecuación de Binet de la [U11](u11-fuerza-central.ipynb) (con $k\to-k$), deduce $\tan\frac\Theta2=\frac{k}{2Eb}$ para el potencial repulsivo $V=\frac kr$.

<details>
<summary>Pista 1</summary>

$u''+u=-\frac{\mu k}{\ell^2}$, con solución $u=-\frac{\mu k}{\ell^2}+A\cos\varphi$. La partícula llega desde $r=\infty$ ($u=0$) en $\varphi=-\varphi_\infty$ y sale en $+\varphi_\infty$.

</details>

<details>
<summary>Solución completa</summary>

$u=\frac{\mu k}{\ell^2}\left(e\cos\varphi-1\right)$ y $u=0$ en $\cos\varphi_\infty=\frac1e$. Se barre $2\varphi_\infty$ y $\Theta=\pi-2\varphi_\infty$, de donde $\tan\frac\Theta2=\cot\varphi_\infty=\frac1{\sqrt{e^2-1}}$. Con $e^2-1=\frac{2E\ell^2}{\mu k^2}$ y $\ell=\mu v_\infty b$, $E=\frac12\mu v_\infty^2$: $e^2-1=\frac{4E^2b^2}{k^2}$, y queda $\tan\frac\Theta2=\frac{k}{2Eb}$.

</details>

**4 ★★.** Deduce la fórmula de Rutherford a partir de $b(\Theta)=\frac k{2E}\cot\frac\Theta2$. Muestra que $\sigma_{\text{tot}}$ diverge y que la parte con $\Theta>\Theta_0$ vale $\pi b(\Theta_0)^2$.

<details>
<summary>Solución completa</summary>

$\frac{db}{d\Theta}=-\frac{k}{4E}\frac1{\sin^2\frac\Theta2}$. Entonces $\sigma=\frac{b}{\sin\Theta}\left|\frac{db}{d\Theta}\right|=\frac{\frac k{2E}\frac{\cos\frac\Theta2}{\sin\frac\Theta2}\cdot\frac{k}{4E\sin^2\frac\Theta2}}{2\sin\frac\Theta2\cos\frac\Theta2}=\left(\frac k{4E}\right)^2\frac1{\sin^4\frac\Theta2}$. Cerca de $\Theta=0$, $\sigma\sim\Theta^{-4}$ y $\int\sigma\,d\Omega\sim\int\Theta^{-3}d\Theta$ diverge. Para el resto: todas las partículas con $b<b(\Theta_0)$ se desvían más de $\Theta_0$, y son $\pi b(\Theta_0)^2$ de área del haz.

</details>

**5 ★★ ⏭️** *(es la fórmula de la sección 5)*. Deduce $\tan\theta_{\text{lab}}=\frac{\sin\Theta}{\rho+\cos\Theta}$ y comprueba que con masas iguales $\theta_{\text{lab}}=\frac\Theta2$.

<details>
<summary>Solución completa</summary>

En el CM el proyectil sale con $v'=\frac{m_2}{M}v_0$ a un ángulo $\Theta$, y el CM se mueve con $V_{\text{cm}}=\frac{m_1}Mv_0$. En el laboratorio: $v_x=V_{\text{cm}}+v'\cos\Theta$, $v_y=v'\sin\Theta$. Entonces $\tan\theta=\frac{m_2\sin\Theta}{m_1+m_2\cos\Theta}=\frac{\sin\Theta}{\rho+\cos\Theta}$. Con $\rho=1$: $\frac{\sin\Theta}{1+\cos\Theta}=\tan\frac\Theta2$.

</details>

**6 ★★.** Un neutrón ($m=1$ u) choca elásticamente de frente contra un núcleo de carbono-12 ($m=12$ u) en reposo, y luego contra uno de hidrógeno ($m=1$ u). ¿Qué fracción de su energía le entrega al blanco en cada caso? ¿Por qué se usa agua o grafito para frenar neutrones?

<details>
<summary>Solución completa</summary>

Choque frontal ($\Theta=\pi$): $\frac{T_2}{T_0}=\frac{4\rho}{(1+\rho)^2}$. Carbono: $\rho=\frac1{12}$, $\frac{4/12}{(13/12)^2}=\frac{48}{169}\approx0.284$. Hidrógeno: $\rho=1$, $\frac{T_2}{T_0}=1$. Los núcleos más ligeros frenan más rápido, por eso los moderadores son agua (hidrógeno) o grafito (carbono): hace falta menos choques para llevar el neutrón a velocidades térmicas.

</details>

**7 ★★.** Un bloque de $m_1$ choca con otro de $m_2$ en reposo, con coeficiente de restitución $\varepsilon$. Demuestra $\Delta T=\frac12\mu(1-\varepsilon^2)u^2$ y que en el choque perfectamente inelástico la fracción perdida es $\frac{m_2}{m_1+m_2}$.

<details>
<summary>Solución completa</summary>

Sea $u=v_1-v_2$ la velocidad relativa antes. El momento total se conserva, así que $V_{\text{cm}}$ no cambia. Después, $v_1'=V_{\text{cm}}-\varepsilon\frac{m_2}Mu$ y $v_2'=V_{\text{cm}}+\varepsilon\frac{m_1}Mu$ (y antes, con $\varepsilon\to-1$). La energía en el CM, $\frac12\mu u^2$, pasa a $\frac12\mu\varepsilon^2u^2$, así que $\Delta T=\frac12\mu(1-\varepsilon^2)u^2$. Con $\varepsilon=0$ y blanco en reposo ($u=v_0$): $\Delta T=\frac12\mu v_0^2=\frac{m_2}{m_1+m_2}\cdot\frac12m_1v_0^2$.

</details>

**8 ★★** *(con números de Geiger-Marsden)*. Con la fórmula de Rutherford, ¿cuántas veces más partículas llegan a un detector a $15°$ que a uno a $90°$ (mismo ángulo sólido, misma lámina)? ¿Y cuánto vale la sección eficaz a $90°$ para el caso del ejercicio 2?

<details>
<summary>Solución completa</summary>

Cociente: $\frac{\sigma(15°)}{\sigma(90°)}=\frac{\sin^4(90°/2)}{\sin^4(15°/2)}=\frac{\sin^4 45°}{\sin^4 7.5°}=\frac{0.25}{2.90\times10^{-4}}\approx860$. A $90°$: $\sigma=\left(\frac{k}{4E}\right)^2\frac1{\sin^4 45°}=4\left(\frac{227.5}{20}\right)^2\approx518$ fm²/sr $=5.2$ barn/sr. Coincide con $b(90°)^2$: en $90°$, $\sigma=b^2$.

</details>

**9 ★★★.** Para $V=\frac kr$ con $k=E=1$ y $b=1$, calcula $\Theta$ con la integral de la sección 2 y compárala con $2\arctan\frac{k}{2Eb}$.

<details>
<summary>Pista 1</summary>

Con $u=1/r$: $\Theta=\pi-2\int_0^{u_{\max}}\frac{b\,du}{\sqrt{1-ku/E-b^2u^2}}$, con $u_{\max}$ la raíz positiva de $1-ku/E-b^2u^2=0$.

</details>

<details>
<summary>Solución completa</summary>

Con $k=E=b=1$ la raíz sale de $u^2+u-1=0$: $u_{\max}=\frac{\sqrt5-1}2=0.618$. La integral numérica da $\int_0^{0.618}\frac{du}{\sqrt{1-u-u^2}}=1.107$, así que $\Theta=\pi-2(1.107)=0.927$ rad $=53.13°$. La fórmula da $2\arctan\frac12=0.927$ rad. Coinciden.

</details>

**10 ★★★.** Con masas iguales, $\Theta=2\theta$. Muestra que $\sigma_{\text{lab}}(\theta)=4\cos\theta\;\sigma_{\text{cm}}(2\theta)$, y úsalo para dar $\sigma_{\text{lab}}$ de un haz de protones contra hidrógeno en reposo (Coulomb, ignorando efectos de identidad cuántica).

<details>
<summary>Solución completa</summary>

$\sigma_{\text{lab}}\,d\Omega_{\text{lab}}=\sigma_{\text{cm}}\,d\Omega_{\text{cm}}$ con $d\Omega_{\text{lab}}=2\pi\sin\theta\,d\theta$ y $d\Omega_{\text{cm}}=2\pi\sin2\theta\cdot2\,d\theta$: el cociente $\frac{d\Omega_{\text{cm}}}{d\Omega_{\text{lab}}}=\frac{2\sin2\theta}{\sin\theta}=4\cos\theta$. Con Rutherford, $E_{\text{cm}}=\frac12\mu v_0^2=\frac14m v_0^2$ y $\sigma_{\text{cm}}(2\theta)=\left(\frac k{4E_{\text{cm}}}\right)^2\frac1{\sin^4\theta}$, así que $\sigma_{\text{lab}}=4\cos\theta\left(\frac{k}{4E_{\text{cm}}}\right)^2\frac{1}{\sin^4\theta}$. (Si los dos protones son idénticos se suman las amplitudes de $\theta$ y $\frac\pi2-\theta$: eso es la dispersión de Mott, ya cuántica.)

</details>

## Errores comunes

- **Olvidar que $\Theta$ es del CM.** Los ángulos medidos en el laboratorio son $\theta$; solo coinciden si el blanco es mucho más pesado que el proyectil.
- **Usar $m_1$ en vez de $\mu$.** La energía que entra en $\tan\frac\Theta2=\frac k{2Eb}$ es la del CM, $E=\frac12\mu v_\infty^2$, no la del laboratorio $T_0=\frac12m_1v_0^2$ (que difiere por el factor $\frac{m_2}{m_1+m_2}$).
- **Pensar que la sección eficaz depende del haz.** $\sigma$ es una propiedad del dispersor y de la energía; la intensidad $I$ y la densidad del blanco aparecen aparte en el conteo.
- **Aplicar la fórmula de Rutherford a $\Theta\to0$ o cuando $d$ alcanza el tamaño del núcleo.** A ángulos muy pequeños el apantallamiento de los electrones la corta; a energías altas ($d\lesssim R_{\text{núcleo}}$) aparecen desviaciones por la fuerza nuclear.
- **Confundir $b$ creciente con $\Theta$ creciente.** Es al revés: cuanto más cerca pasa la partícula, más se desvía.

## Quiz

```{quiz} U13 · Dispersión y sección eficaz
? La sección eficaz diferencial $\sigma(\Theta)$ en función del parámetro de impacto es
- [x] $\frac{b}{\sin\Theta}\left|\frac{db}{d\Theta}\right|$
- [ ] $b\,\frac{d\Theta}{db}$ :: Falta dividir por $\sin\Theta$ y las derivadas van al revés.
- [ ] $\pi b^2$ :: Esa es la sección total de una esfera dura de radio $b$.
> Viene de $I\,2\pi b\,db=I\,\sigma\,2\pi\sin\Theta\,d\Theta$.

? Para una esfera dura de radio $R$, la sección eficaz diferencial es
- [x] $R^2/4$, igual en todos los ángulos
- [ ] $R^2\sin^{-4}(\Theta/2)$ :: Esa es la forma de Rutherford (sin las constantes).
- [ ] $\pi R^2$ :: Esa es la sección eficaz total.
> La dispersión es isótropa.

? La fórmula de Rutherford depende del ángulo como
- [x] $\sin^{-4}(\Theta/2)$
- [ ] $\sin^{-2}(\Theta/2)$ :: La potencia es cuarta.
- [ ] $\cos(\Theta/2)$ :: Eso es la esfera dura en $b(\Theta)$.
> $\sigma=(k/4E)^2/\sin^4(\Theta/2)$.

? La sección eficaz de Rutherford para fuerza **atractiva** respecto a la repulsiva
- [x] es la misma
- [ ] es la mitad :: No cambia por el signo.
- [ ] diverge :: No: es finita para $\Theta>0$.
> Solo entra $k^2$.

? Con $k=227.5$ MeV·fm y $E=5$ MeV, ¿cuál es la distancia de máximo acercamiento en un choque frontal, en fm?
= 45.5 ~ 0.1
> $d=k/E=227.5/5=45.5$.

? ¿Por qué diverge la sección eficaz total de Rutherford?
- [x] Porque el potencial de Coulomb tiene alcance infinito y hay desviaciones a ángulos arbitrariamente pequeños
- [ ] Porque las partículas pueden caer en el centro :: Con $\ell\neq0$ la barrera centrífuga lo impide.
- [ ] Porque $E>0$ :: Eso es lo que define la dispersión.
> $\sigma\sim\Theta^{-4}$ y $\int\Theta^{-3}d\Theta$ diverge.

? Un proyectil choca con un blanco de igual masa en reposo. Si en el CM se desvía $\Theta=60°$, ¿cuál es el ángulo en el laboratorio?
= 30 ~ 0.1
> $\theta_{\text{lab}}=\Theta/2$ para masas iguales.

? En un choque perfectamente inelástico de un proyectil $m_1$ contra un blanco $m_2$ en reposo, la fracción de energía cinética perdida es
- [x] $\frac{m_2}{m_1+m_2}$
- [ ] $1$ :: Se conserva la energía del movimiento del CM.
- [ ] $\frac{m_1}{m_1+m_2}$ :: Es el cociente al revés.
> $\Delta T=\frac12\mu v_0^2$ y $T_0=\frac12m_1v_0^2$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Sección eficaz</summary>

$\sigma(\Theta)=\frac{b}{\sin\Theta}\left|\frac{db}{d\Theta}\right|$, $dN=I\,n\,\sigma\,d\Omega$. Esfera dura: $b=R\cos\frac\Theta2$, $\sigma=\frac{R^2}4$, $\sigma_{\text{tot}}=\pi R^2$. Unidad: barn $=100$ fm².

</details>

<details>
<summary>🃏 Ángulo de deflexión</summary>

$\Theta(b)=\pi-2\int_{r_{\min}}^\infty\frac{b\,dr}{r^2\sqrt{1-V/E-b^2/r^2}}$, con $\ell=b\sqrt{2\mu E}$ y $E$ en el CM.

</details>

<details>
<summary>🃏 Rutherford</summary>

$b=\frac k{2E}\cot\frac\Theta2$, $\sigma=\left(\frac k{4E}\right)^2\sin^{-4}\frac\Theta2$, $k=\frac{Z_1Z_2e^2}{4\pi\varepsilon_0}$. Igual para atractivo y repulsivo. $\sigma_{\text{tot}}=\infty$. Acercamiento frontal $d=k/E$. $\sigma(90°)=b(90°)^2$.

</details>

<details>
<summary>🃏 Laboratorio y CM</summary>

$\tan\theta_{\text{lab}}=\frac{\sin\Theta}{\rho+\cos\Theta}$, $\rho=\frac{m_1}{m_2}$. $\rho=1$: $\theta=\Theta/2$. $\rho>1$: $\theta_{\max}=\arcsin\frac1\rho$. Energía al blanco: $\frac{4\rho}{(1+\rho)^2}\sin^2\frac\Theta2$ (máx. $1$ si $\rho=1$).

</details>

<details>
<summary>🃏 Colisiones</summary>

Momento siempre se conserva. $\Delta T=\frac12\mu(1-\varepsilon^2)u^2$ ($u$ = velocidad relativa). Perfectamente inelástica con blanco en reposo: se pierde la fracción $\frac{m_2}{m_1+m_2}$. La energía del CM no se pierde.

</details>

## Para leer más

- **Goldstein** (en el Drive): el capítulo de fuerzas centrales, en las secciones de la **dispersión en un campo de fuerzas centrales**, la **sección eficaz de Rutherford** y la **transformación al sistema de laboratorio**.
- **Marion y Hand-Finch**: el capítulo de movimiento en un campo central, en las secciones de **dispersión** y **sección eficaz**; el capítulo de colisiones, en las secciones de **colisiones elásticas e inelásticas** y **sistema de laboratorio frente a centro de masa**.
- **Kleppner-Kolenkow**: el capítulo de colisiones, en las secciones del **centro de masa en una colisión** y de las **colisiones inelásticas**.
