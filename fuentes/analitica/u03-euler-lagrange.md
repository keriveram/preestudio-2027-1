# U03 · Ecuaciones de Euler-Lagrange

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U02](u02-trabajo-virtual.ipynb) (fuerza generalizada y principio de D'Alembert) y las secciones 2.2 y 2.3 de
[Antes de empezar](nivelacion.ipynb) (la notación $\partial L/\partial\dot q$ y la velocidad en coordenadas curvilíneas).
**Al terminar podrás:** deducir las ecuaciones de Lagrange desde D'Alembert, escribir el lagrangiano $L=T-V$ de un sistema holónomo en las coordenadas
que más convengan, sacar de él las ecuaciones de movimiento a mano y con SymPy, integrarlas numéricamente y estudiar equilibrios y oscilaciones
pequeñas con el potencial efectivo.

## La idea · 🟢 NÚCLEO

Con Newton, cada partícula lleva una ecuación **vectorial** con todas sus fuerzas, incluidas las de ligadura, que no se conocen. Con Lagrange basta **un
solo escalar**, el lagrangiano $L=T-V$, escrito en las coordenadas generalizadas que uno quiera, y una receta que da una ecuación por cada grado de
libertad:

$$
\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=0 .
$$

Las fuerzas de ligadura no aparecen (ya se cancelaron en D'Alembert) y no hay que proyectar aceleraciones: todo el trabajo está en escribir bien la
**velocidad** para armar $T$. Lo demás son derivadas, tan mecánicas que un computador las hace. Por eso esta unidad termina con un flujo de trabajo en
SymPy que vas a reutilizar en todo el curso: **del lagrangiano a la simulación**.

## 1. De D'Alembert a Lagrange · 🟢 NÚCLEO

En la [U02](u02-trabajo-virtual.ipynb) quedó pendiente una cuenta. D'Alembert en coordenadas generalizadas dice
$\sum_j\left(Q_j-\sum_im_i\mathbf a_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}\right)\delta q_j=0$, y como las $\delta q_j$ son independientes, cada paréntesis vale cero. El término de inercia se
reescribe con dos identidades. Si $\mathbf r_i=\mathbf r_i(q_1,\dots,q_n,t)$, la regla de la cadena da

$$
\mathbf v_i=\sum_k\frac{\partial\mathbf r_i}{\partial q_k}\dot q_k+\frac{\partial\mathbf r_i}{\partial t}
\qquad\Longrightarrow\qquad
\frac{\partial\mathbf v_i}{\partial\dot q_j}=\frac{\partial\mathbf r_i}{\partial q_j}
$$

("se cancelan los puntos"), y como las derivadas parciales conmutan, $\frac{d}{dt}\frac{\partial\mathbf r_i}{\partial q_j}=\frac{\partial\mathbf v_i}{\partial q_j}$. Entonces

$$
m_i\mathbf a_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}
=\frac{d}{dt}\left(m_i\mathbf v_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}\right)-m_i\mathbf v_i\cdot\frac{d}{dt}\frac{\partial\mathbf r_i}{\partial q_j}
=\frac{d}{dt}\left(m_i\mathbf v_i\cdot\frac{\partial\mathbf v_i}{\partial\dot q_j}\right)-m_i\mathbf v_i\cdot\frac{\partial\mathbf v_i}{\partial q_j} ,
$$

y sumando sobre $i$, con $T=\sum_i\frac12m_iv_i^2$:

$$
\boxed{\ \frac{d}{dt}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j}=Q_j\ }\qquad(j=1,\dots,n).
$$

Si las fuerzas aplicadas vienen de un potencial $V(q,t)$ que no depende de las velocidades, $Q_j=-\frac{\partial V}{\partial q_j}$ y $\frac{\partial V}{\partial\dot q_j}=0$, así que todo cabe en una sola
función, el **lagrangiano** $L=T-V$:

$$
\boxed{\ \frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=0\ }
$$

Un sistema con ligaduras **holónomas** (para que las $\delta q_j$ sean independientes) y fuerzas que vienen de un potencial se llama **holónomo monógeno**, y
es el caso de esta unidad. Lo que queda por fuera tiene su unidad: las ligaduras no holónomas y la fricción, la [U04](u04-multiplicadores-disipacion.ipynb); los
potenciales que dependen de la velocidad, como el de una carga en un campo magnético, la [U05](u05-lagrangiano-em.ipynb).

Dos nombres que se usan todo el tiempo: $p_j=\frac{\partial L}{\partial\dot q_j}$ es el **momento generalizado** (o canónico) de $q_j$, y la ecuación dice $\dot p_j=\frac{\partial L}{\partial q_j}$. Si $L$ no
depende de $q_j$, esa coordenada es **cíclica** y $p_j$ se conserva; es el tema de la [U06](u06-simetrias-noether.ipynb).

## 2. La receta y tres ejemplos · 🟢 NÚCLEO

1. Elige coordenadas generalizadas, tantas como grados de libertad.
2. Escribe la posición de cada masa en función de ellas (y del tiempo, si hay ligaduras que se mueven) y **deriva** para obtener la velocidad. Arma $T$.
3. Escribe $V$.
4. Forma $L=T-V$ y aplica la ecuación de Euler-Lagrange a cada coordenada.

### Ejemplo 1 (péndulo)

Con $\theta$ desde la vertical, la masa está en $(\ell\sin\theta,-\ell\cos\theta)$ y su rapidez es $\ell\dot\theta$:

$$
L=\tfrac12m\ell^2\dot\theta^2+mg\ell\cos\theta,\qquad\frac{\partial L}{\partial\dot\theta}=m\ell^2\dot\theta,\qquad\frac{\partial L}{\partial\theta}=-mg\ell\sin\theta
\qquad\Longrightarrow\qquad\ddot\theta=-\frac g\ell\sin\theta .
$$

El momento generalizado $m\ell^2\dot\theta$ es el **momento angular** respecto al soporte, y $\frac{\partial L}{\partial\theta}$ es el torque del peso: si $q$ es un ángulo, Lagrange da
"torque = derivada del momento angular" sin que nadie lo pida.

### Ejemplo 2 (máquina de Atwood con polea de masa)

La polea tiene momento de inercia $I$ y radio $R$, y la cuerda no resbala. Si $m_1$ baja $x$, $m_2$ sube $x$ y la polea gira $x/R$:

$$
L=\tfrac12\left(m_1+m_2+\frac I{R^2}\right)\dot x^2+m_1gx-m_2gx
\qquad\Longrightarrow\qquad\ddot x=\frac{m_1-m_2}{m_1+m_2+I/R^2}\,g .
$$

Con Newton habría que plantear tres ecuaciones (dos masas y la polea) con dos tensiones distintas. Aquí la polea solo aporta su energía cinética.

### Ejemplo 3 (fuerza central en polares)

Una partícula en un plano con $V(r)$. En polares, $v^2=\dot r^2+r^2\dot\phi^2$, así que

$$
L=\tfrac12m\left(\dot r^2+r^2\dot\phi^2\right)-V(r) .
$$

Para $r$: $m\ddot r-mr\dot\phi^2=-V'(r)$, con la aceleración centrípeta incluida sin pensar en ella. Para $\phi$: $L$ no depende de $\phi$, así que
$\frac{d}{dt}\left(mr^2\dot\phi\right)=0$: la **conservación del momento angular** sale gratis. Este lagrangiano es el punto de partida de la [U11](u11-fuerza-central.ipynb).

## 3. La cuenta en el aro que gira: potencial efectivo y bifurcación · 🟢 NÚCLEO

El aro de las unidades anteriores (radio $R$, gira con $\omega$ constante alrededor de su diámetro vertical). La ligadura es reónoma, pero $\theta$ basta:
$v^2=R^2\dot\theta^2+R^2\omega^2\sin^2\theta$ (la sección 2.3 de [Antes de empezar](nivelacion.ipynb)) y

$$
L=\tfrac12mR^2\dot\theta^2+\tfrac12mR^2\omega^2\sin^2\theta+mgR\cos\theta
\qquad\Longrightarrow\qquad
\ddot\theta=\sin\theta\left(\omega^2\cos\theta-\frac gR\right).
$$

Es la ecuación que en la U02 costó una página de D'Alembert. Como en la [U01](u01-configuracion-ligaduras.ipynb), el término $T_0=\frac12mR^2\omega^2\sin^2\theta$ no tiene $\dot\theta$, así que se puede
pasar al lado de la energía potencial: el movimiento de $\theta$ es el de una partícula en el **potencial efectivo**

$$
V_{\text{ef}}(\theta)=-mgR\cos\theta-\tfrac12mR^2\omega^2\sin^2\theta ,\qquad mR^2\ddot\theta=-V_{\text{ef}}'(\theta).
$$

Los equilibrios son los puntos críticos de $V_{\text{ef}}$, y son estables si allí hay un mínimo. Con $V_{\text{ef}}''(\theta)=mgR\cos\theta-mR^2\omega^2\cos2\theta$:

- **El fondo**, $\theta=0$: $V_{\text{ef}}''(0)=mR^2\left(\frac gR-\omega^2\right)$. Estable si $\omega<\omega_c=\sqrt{g/R}$, con oscilaciones pequeñas de frecuencia $\Omega_0=\sqrt{\frac gR-\omega^2}$.
- **Los dos puntos laterales**, $\cos\theta_e=\frac g{\omega^2R}$, que existen solo si $\omega>\omega_c$. Allí $V_{\text{ef}}''=mR^2\omega^2\sin^2\theta_e>0$: estables, con $\Omega_e=\omega\sin\theta_e$.

Al pasar $\omega$ por $\omega_c$, el fondo se vuelve inestable y nacen dos equilibrios estables, uno a cada lado: una **bifurcación de horquilla**. Es la
partición del equilibrio que se anunció en la nivelación.

```{code-cell}
:tags: [hide-input]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.3))
wc = 1.0
w = np.linspace(0, 2.5, 400)
a1.plot(w[w <= wc], 0 * w[w <= wc], "C0", lw=2.5, label="estable")
a1.plot(w[w >= wc], 0 * w[w >= wc], "C0--", lw=1.8, label="inestable")
wa = w[w >= wc]; te = np.degrees(np.arccos((wc / wa)**2))
a1.plot(wa, te, "C0", lw=2.5); a1.plot(wa, -te, "C0", lw=2.5)
a1.axvline(wc, color="0.6", ls=":", lw=1); a1.text(wc + 0.03, -80, "ω = ω_c", color="0.4", fontsize=9)
a1.set_xlabel("ω / ω_c"); a1.set_ylabel("θ de equilibrio (grados)"); a1.set_ylim(-90, 90)
a1.set_title("diagrama de bifurcación de la cuenta en el aro", fontsize=10); a1.legend(fontsize=8, loc="upper left")
th = np.linspace(-np.pi, np.pi, 500)
for r, c in [(0.0, "C2"), (0.8, "C1"), (1.0, "k"), (1.5, "C3"), (2.0, "C4")]:
    a2.plot(np.degrees(th), -np.cos(th) - 0.5 * r**2 * np.sin(th)**2, color=c, lw=1.8, label=f"ω/ω_c = {r}")
a2.set_xlabel("θ (grados)"); a2.set_ylabel("V_ef / (m g R)"); a2.set_xlim(-180, 180); a2.set_xticks(range(-180, 181, 60))
a2.set_title("potencial efectivo: el fondo se vuelve un máximo", fontsize=10); a2.legend(fontsize=8, loc="lower center", ncol=2)
plt.tight_layout(); plt.show()
```

> 🔗 **Conexión con Oscilaciones y Ondas.** Lo que se hizo con $V_{\text{ef}}$ (expandir alrededor de un mínimo) es el método general de las **oscilaciones
> pequeñas**. Con $n$ grados de libertad y cerca de un equilibrio, $T\approx\frac12\dot{\mathbf q}^TM\dot{\mathbf q}$ y $V\approx V_0+\frac12\mathbf q^TK\mathbf q$, donde $K$ es la hessiana de $V$; Lagrange da
> directamente $M\ddot{\mathbf q}=-K\mathbf q$, el problema de valores propios de los modos normales de la [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb). El ejercicio 8
> obtiene así los dos péndulos acoplados por un resorte y el ejercicio 10, los modos del péndulo doble.

## 4. Del lagrangiano a la simulación con SymPy · 🟢 NÚCLEO

Las derivadas de Euler-Lagrange son mecánicas pero largas, y es fácil equivocarse en un signo. SymPy las hace en forma simbólica, y con `lambdify`
el resultado se vuelve una función de NumPy que `solve_ivp` puede integrar. Este flujo se usa en el resto del curso, así que las celdas de esta sección
están a la vista: ábrelas con «▶ Abrir interactivo aquí» (o en Colab) y cámbiales el sistema.

**Paso 0. Herramientas.** `dynamicsymbols` crea funciones del tiempo, e `init_vprinting` muestra sus derivadas con puntos, como en el papel. Las
tres funciones de abajo son todo el flujo: las ecuaciones de Lagrange, el paso a NumPy y el sistema de primer orden para `solve_ivp`.

```{code-cell}
import sympy as sp
from sympy.physics.vector import dynamicsymbols, init_vprinting
from scipy.integrate import solve_ivp
init_vprinting(use_latex="mathjax")
t = sp.symbols("t")

def ecuaciones_de_lagrange(L, qs):
    """Lista de d/dt(∂L/∂q̇) − ∂L/∂q para cada coordenada q; cada una debe valer 0."""
    return [sp.simplify(sp.diff(L.diff(q.diff(t)), t) - L.diff(q)) for q in qs]

def a_numpy(expr, qs):
    """Convierte una expresión (o lista) en q, q̇ y t en una función f(t, q1..qn, q̇1..q̇n) de NumPy."""
    n = len(qs)
    Q, W = sp.symbols(f"q0:{n}"), sp.symbols(f"w0:{n}")
    cambio = lambda e: sp.sympify(e).subs({q.diff(t): w for q, w in zip(qs, W)}).subs(dict(zip(qs, Q)))
    expr = [cambio(e) for e in expr] if isinstance(expr, list) else cambio(expr)
    return sp.lambdify((t, *Q, *W), expr, "numpy")

def sistema_de_primer_orden(L, qs):
    """Despeja las q̈ y devuelve f(t, y) para solve_ivp, con y = (q1..qn, q̇1..q̇n)."""
    qpp = [q.diff(t, 2) for q in qs]
    despeje = sp.solve(ecuaciones_de_lagrange(L, qs), qpp, dict=True)[0]
    acel = a_numpy([despeje[a] for a in qpp], qs)
    n = len(qs)
    return lambda tt, y: [*y[n:], *acel(tt, *y)]
```

**Paso 1. Coordenadas, posiciones y lagrangiano.** El péndulo doble con masas y longitudes cualesquiera. Solo se escriben las posiciones: las
velocidades las deriva SymPy.

```{code-cell}
m1, m2, l1, l2, g = sp.symbols("m_1 m_2 ell_1 ell_2 g", positive=True)
th1, th2 = dynamicsymbols("theta_1 theta_2")

x1, y1 = l1 * sp.sin(th1), -l1 * sp.cos(th1)
x2, y2 = x1 + l2 * sp.sin(th2), y1 - l2 * sp.cos(th2)

T = sp.simplify(m1 / 2 * (x1.diff(t)**2 + y1.diff(t)**2) + m2 / 2 * (x2.diff(t)**2 + y2.diff(t)**2))
V = m1 * g * y1 + m2 * g * y2
L = sp.expand(T - V)
L
```

El término con $\cos(\theta_1-\theta_2)$ es el que se pierde cuando uno arma $T$ a mano sumando "$\frac12m(\ell\dot\theta)^2$" por cada masa: la velocidad de la masa 2 es
la **suma vectorial** de dos velocidades que no son paralelas.

**Paso 2. Las ecuaciones de Euler-Lagrange.**

```{code-cell}
ecs = ecuaciones_de_lagrange(L, [th1, th2])
for e in ecs:
    display(sp.Eq(e, 0))
```

Son dos ecuaciones acopladas: cada una tiene las dos aceleraciones. SymPy trae su propia versión, `euler_equations` (en `sympy.calculus.euler`),
que da lo mismo con el signo cambiado ($\frac{\partial L}{\partial q}-\frac d{dt}\frac{\partial L}{\partial\dot q}=0$). Con $m_1=m_2$ y $\ell_1=\ell_2$ se recuperan las ecuaciones que se usaron sin
deducir en la [U01](u01-configuracion-ligaduras.ipynb).

**Paso 3. Números e integración.** Se reemplazan los parámetros, se despejan $\ddot\theta_1$ y $\ddot\theta_2$ (es un sistema lineal en ellas) y se integra. Como $L$ no
depende del tiempo, la energía $T+V$ debe conservarse: es la prueba de que todo salió bien.

```{code-cell}
valores = {m1: 1.0, m2: 1.0, l1: 1.0, l2: 1.0, g: 9.8}
Ln = L.subs(valores)
f = sistema_de_primer_orden(Ln, [th1, th2])
energia = a_numpy((T + V).subs(valores), [th1, th2])

y0 = [np.radians(120), np.radians(-10), 0.0, 0.0]   # θ1, θ2, θ̇1, θ̇2
sol = solve_ivp(f, (0, 20), y0, max_step=0.01, rtol=1e-10, atol=1e-10)
E = energia(0, *sol.y)
print(f"{len(sol.t)} pasos; la energía cambió como máximo {np.max(np.abs(E - E[0])):.1e} J (E inicial = {E[0]:.3f} J)")
```

**Paso 4. Ver el movimiento.** El deslizador de tiempo es una animación hecha a mano: muestra la configuración en el instante elegido y la
estela de la masa 2 en el último segundo.

```{code-cell}
:tags: [hide-input]
def dibujar_instante(tiempo=6.0):
    k = np.searchsorted(sol.t, tiempo)
    a, b = sol.y[0], sol.y[1]
    X1, Y1 = np.sin(a), -np.cos(a)
    X2, Y2 = X1 + np.sin(b), Y1 - np.cos(b)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1, 1.6]})
    k0 = np.searchsorted(sol.t, tiempo - 1.0)
    a1.plot(X2[k0:k + 1], Y2[k0:k + 1], color="C1", lw=1.2, alpha=0.8, label="estela de la masa 2 (1 s)")
    a1.plot([0, X1[k], X2[k]], [0, Y1[k], Y2[k]], "-o", color="0.25", lw=2.5, ms=9, mfc="C0")
    a1.plot(0, 0, "ks", ms=6)
    a1.set_xlim(-2.2, 2.2); a1.set_ylim(-2.2, 2.2); a1.set_aspect("equal"); a1.grid(alpha=0.3)
    a1.set_xlabel("x (m)"); a1.set_ylabel("y (m)"); a1.legend(fontsize=8, loc="upper right")
    a1.set_title(f"t = {sol.t[k]:.2f} s", fontsize=10)
    a2.plot(sol.t, np.degrees(a), "C0", lw=1.2, label="θ₁")
    a2.plot(sol.t, np.degrees(b), "C3", lw=1.2, label="θ₂")
    a2.axvline(sol.t[k], color="k", lw=1, ls=":")
    a2.set_xlabel("t (s)"); a2.set_ylabel("ángulo (grados)"); a2.legend(fontsize=8, loc="upper left")
    a2.set_title("θ₁(t) y θ₂(t) con θ₁(0) = 120°, θ₂(0) = −10°", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_instante()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_instante, tiempo=FloatSlider(min=1, max=20, step=0.05, value=6, description="t (s)"));
```

Cuando $\theta_2$ pasa de $180°$ (o baja de $-180°$), la masa 2 dio la vuelta por encima del soporte; las curvas no se recortan a $\pm180°$ para que esas vueltas se
vean. Para otro sistema, solo cambian el paso 1 (coordenadas, posiciones, $T$ y $V$) y los valores del paso 3. Si prefieres una animación de verdad,
`matplotlib.animation.FuncAnimation` con `HTML(anim.to_jshtml())` la produce en el modo interactivo o en Colab a partir de `sol`.

## 5. Soportes que se mueven · 🟢 NÚCLEO

### Ejemplo 4 (péndulo con soporte de movimiento dado)

El soporte se mueve con una ley conocida $(x_s(t),y_s(t))$; la coordenada sigue siendo $\theta$, pero la ligadura es reónoma. La masa está en
$(x_s+\ell\sin\theta,\ y_s-\ell\cos\theta)$, así que

$$
L=\tfrac12m\left[(\dot x_s+\ell\dot\theta\cos\theta)^2+(\dot y_s+\ell\dot\theta\sin\theta)^2\right]-mg\,(y_s-\ell\cos\theta).
$$

Al derivar, los términos que solo dependen del tiempo se caen y queda

$$
\ell\ddot\theta=-(g+\ddot y_s)\sin\theta-\ddot x_s\cos\theta .
$$

Es un péndulo en una **gravedad efectiva** $\mathbf g-\mathbf a_s$: el soporte que acelera hacia arriba aumenta la gravedad, y uno que acelera de lado inclina
el péndulo (con $\ddot x_s=A$ constante sale el ejercicio 9 de la U02). El flujo de SymPy lo confirma sin cambiar nada más que las posiciones; nota que
ahora $L$ depende de $t$, y el flujo no se entera:

```{code-cell}
ell, a_s, Om = sp.symbols("ell a Omega", positive=True)
m = sp.symbols("m", positive=True)
th = dynamicsymbols("theta")
ys = a_s * sp.cos(Om * t)                                      # el soporte sube y baja
xm, ym = ell * sp.sin(th), ys - ell * sp.cos(th)
L_kapitza = m / 2 * (xm.diff(t)**2 + ym.diff(t)**2) - m * g * ym
sp.Eq(th.diff(t, 2), sp.solve(ecuaciones_de_lagrange(L_kapitza, [th])[0], th.diff(t, 2))[0])
```

### Simulación: el péndulo invertido que no se cae

Con el soporte vibrando verticalmente, $y_s=a\cos\Omega t$, la ecuación es $\ell\ddot\theta=-\left(g-a\Omega^2\cos\Omega t\right)\sin\theta$. Para $\Omega$ pequeña no pasa nada notable. Pero si el
soporte vibra **muy rápido**, la posición invertida ($\theta=180°$) se vuelve **estable**: es el **péndulo de Kapitza**. La condición, que se explica en la
sección 6, es $a\Omega>\sqrt{2g\ell}$. Con $\ell=20$ cm y $a=1$ cm, $\Omega_c=\sqrt{2g\ell}/a\approx198$ rad/s (unas 32 vibraciones por segundo).

```{code-cell}
:tags: [hide-input]
def dibujar_kapitza(Omega=300.0, theta0=170.0, a_cm=1.0):
    gg, l, a = 9.8, 0.2, a_cm / 100
    f = lambda tt, y: [y[1], -(gg - a * Omega**2 * np.cos(Omega * tt)) * np.sin(y[0]) / l]
    s = solve_ivp(f, (0, 3), [np.radians(theta0), 0.0], max_step=min(0.002, 0.05 / max(Omega, 1)), rtol=1e-9, atol=1e-9)
    Oc = np.sqrt(2 * gg * l) / a
    kap = a**2 * Omega**2 / (4 * gg * l)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.4))
    a1.plot(s.t, np.degrees(s.y[0]), "C0", lw=1)
    for v, txt in ((180, "invertido"), (-180, "invertido"), (0, "abajo")):
        a1.axhline(v, color="0.5", ls=":", lw=1); a1.text(2.98, v + 6, txt, ha="right", fontsize=8, color="0.4")
    a1.set_xlabel("t (s)"); a1.set_ylabel("θ (grados, desde abajo)"); a1.set_ylim(-200, 380); a1.set_yticks(range(-180, 361, 90))
    estado = "el invertido es estable" if Omega > Oc else "el invertido es inestable"
    a1.set_title(f"Ω = {Omega:.0f} rad/s, a = {a_cm:.1f} cm (Ω_c = {Oc:.0f} rad/s: {estado})", fontsize=10)
    tt = np.linspace(0, 2 * np.pi, 600)
    a2.plot(np.degrees(tt), -np.cos(tt), "0.6", lw=1.5, ls="--", label="sin vibración: −cos θ")
    a2.plot(np.degrees(tt), -np.cos(tt) + kap * np.sin(tt)**2, "C3", lw=2, label="promediado: −cos θ + (a²Ω²/4gℓ) sin²θ")
    th0 = np.radians(theta0)
    a2.plot(theta0, -np.cos(th0) + kap * np.sin(th0)**2, "o", color="C0", ms=8, label="θ(0)")
    a2.set_xlabel("θ (grados)"); a2.set_ylabel("potencial efectivo / (m g ℓ)"); a2.set_xticks(range(0, 361, 60)); a2.set_xlim(0, 360)
    a2.set_title("potencial efectivo del movimiento lento (sección 6)", fontsize=10); a2.legend(fontsize=8, loc="lower center")
    plt.tight_layout(); plt.show()

dibujar_kapitza()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_kapitza, Omega=FloatSlider(min=0, max=500, step=5, value=300, description="Ω (rad/s)"),
         theta0=FloatSlider(min=0, max=180, step=1, value=170, description="θ(0) (°)"),
         a_cm=FloatSlider(min=0.5, max=2, step=0.1, value=1, description="a (cm)"));
```

**Para explorar:**

1. Con $\Omega=0$ y $\theta(0)=170°$, el péndulo cae y oscila con amplitud grande: es el péndulo normal.
2. Sube $\Omega$ de 150 a 250 rad/s: alrededor de $\Omega_c\approx198$ rad/s el péndulo deja de caer y oscila lentamente alrededor de $180°$ (con un temblor
   rápido encima, de amplitud pequeña).
3. Con $\Omega=300$ rad/s, prueba $\theta(0)=120°$ y $\theta(0)=110°$: el pozo del invertido tiene bordes (los máximos de la curva roja, en $\cos\theta=-\frac{2g\ell}{a^2\Omega^2}$).
4. Duplica $a$: el umbral baja a la mitad, porque lo que importa es la velocidad máxima del soporte, $a\Omega$.

## 6. Por qué se sostiene el péndulo invertido · 🔵 PROFUNDIZACIÓN

El movimiento tiene dos escalas: una lenta, $\theta$ que cambia en décimas de segundo, y una rápida, un temblor de período $2\pi/\Omega$ y amplitud del orden de $a/\ell$.
Promediando sobre el temblor (el método de Kapitza, que en el fondo es una expansión en $1/\Omega$), el movimiento lento obedece un lagrangiano con un
potencial efectivo extra:

$$
V_{\text{ef}}(\theta)=-mg\ell\cos\theta+\frac{ma^2\Omega^2}{4}\sin^2\theta .
$$

El término nuevo es la energía cinética media del temblor, que es mínima donde la vibración del soporte no mueve la masa de lado, es decir, con el
péndulo vertical, arriba o abajo. Con $V_{\text{ef}}''(\pi)=-mg\ell+\frac{ma^2\Omega^2}2$, el invertido es estable si $a^2\Omega^2>2g\ell$, y oscila lentamente con

$$
\omega_{\text{lento}}^2=\frac{a^2\Omega^2}{2\ell^2}-\frac g\ell .
$$

Con $\Omega=300$ rad/s, $a=1$ cm y $\ell=20$ cm, $\omega_{\text{lento}}\approx8$ rad/s: un período de $0.8$ s, que se lee en la simulación. La misma idea (un campo que oscila rápido
crea un pozo efectivo) es la de las **trampas de Paul**, que atrapan iones con campos eléctricos alternos.

## Ejercicios

**1 ★.** Un bloque resbala sin fricción por un plano inclinado de ángulo $\alpha$. Con $s$ la distancia recorrida a lo largo del plano, escribe $L$ y obtén la ecuación de movimiento.

<details>
<summary>Solución completa</summary>

$L=\frac12m\dot s^2+mgs\sin\alpha$ (baja una altura $s\sin\alpha$), así que $\ddot s=g\sin\alpha$. La normal no apareció.

</details>

**2 ★.** Una masa $m$ cuelga de un resorte vertical de constante $k$. Con $y$ el alargamiento, escribe $L$, obtén la ecuación y muestra que la gravedad solo cambia el
punto de equilibrio.

<details>
<summary>Solución completa</summary>

$L=\frac12m\dot y^2-\frac12ky^2+mgy$: $m\ddot y=-ky+mg$. Con $u=y-\frac{mg}k$, $m\ddot u=-ku$: el mismo oscilador, centrado en el nuevo equilibrio.

</details>

**3 ★★.** En la Atwood con polea de masa, $m_1=3$ kg, $m_2=2$ kg y la polea es un disco uniforme de masa $2$ kg ($I=\frac12MR^2$). ¿Cuánto vale la aceleración? Compárala con la de la
polea sin masa.

<details>
<summary>Solución completa</summary>

$I/R^2=1$ kg, así que $\ddot x=\frac{1}{3+2+1}\,9.8\approx1.63$ m/s², contra $1.96$ m/s² sin masa (ejercicio 7 de la U02). El disco "suma" la mitad de su masa a la inercia.

</details>

**4 ★★.** **Péndulo esférico.** Una masa en el extremo de una varilla de longitud $\ell$ que se puede mover en cualquier dirección. Con los ángulos esféricos $\theta$ (desde abajo) y $\phi$,
(a) escribe $L$; (b) obtén las dos ecuaciones; (c) halla la condición para que la masa dé vueltas en un círculo horizontal con $\theta$ constante (el péndulo cónico).

<details>
<summary>Pista 1</summary>

$v^2=\ell^2\dot\theta^2+\ell^2\sin^2\theta\,\dot\phi^2$ (la velocidad en esféricas con $r$ fijo) y la altura es $-\ell\cos\theta$.

</details>

<details>
<summary>Solución completa</summary>

(a) $L=\frac12m\ell^2\left(\dot\theta^2+\sin^2\theta\,\dot\phi^2\right)+mg\ell\cos\theta$. (b) $\ell\ddot\theta=\ell\sin\theta\cos\theta\,\dot\phi^2-g\sin\theta$ y $\frac{d}{dt}\left(m\ell^2\sin^2\theta\,\dot\phi\right)=0$ ($\phi$ es cíclica: se conserva la
componente vertical del momento angular). (c) Con $\ddot\theta=0$ y $\theta\neq0$: $\dot\phi^2=\frac{g}{\ell\cos\theta}$, la fórmula del péndulo cónico de Newtoniana.

</details>

**5 ★★.** Para la cuenta en el aro con $R=0.2$ m: (a) con $\omega=10$ rad/s, halla $\theta_e$ y la frecuencia de las oscilaciones pequeñas a su alrededor; (b) con $\omega=5$ rad/s, la
frecuencia alrededor del fondo. Comprueba (a) con la simulación de la U02.

<details>
<summary>Solución completa</summary>

$\omega_c=7$ rad/s. (a) $\cos\theta_e=\frac{9.8}{100\cdot0.2}=0.49$, $\theta_e=60.7°$ y $\Omega_e=\omega\sin\theta_e=10\cdot0.872=8.72$ rad/s (período $0.72$ s). (b) $\Omega_0=\sqrt{49-25}=4.90$ rad/s (período $1.28$ s).

</details>

**6 ★★ ⏭️** *(es el ejemplo 4 con números).* El soporte de un péndulo de $\ell=0.5$ m sube con aceleración constante $2$ m/s². ¿Cuál es el período de las oscilaciones pequeñas?

<details>
<summary>Solución completa</summary>

$g+\ddot y_s=11.8$ m/s², así que $T=2\pi\sqrt{0.5/11.8}\approx1.29$ s (contra $1.42$ s con el soporte quieto).

</details>

**7 ★★.** Un péndulo cuyo hilo se recoge: la longitud es una función dada $\ell(t)$. Escribe $L$ y muestra que $\ell\ddot\theta+2\dot\ell\dot\theta+g\sin\theta=0$. ¿Qué hace el término $2\dot\ell\dot\theta$ cuando el hilo se acorta?

<details>
<summary>Pista 1</summary>

En polares con $r=\ell(t)$ impuesto: $v^2=\dot\ell^2+\ell^2\dot\theta^2$. El término $\frac12m\dot\ell^2$ solo depende de $t$ y no aporta a la ecuación.

</details>

<details>
<summary>Solución completa</summary>

$L=\frac12m(\dot\ell^2+\ell^2\dot\theta^2)+mg\ell\cos\theta$. Con $\frac{d}{dt}(m\ell^2\dot\theta)=2m\ell\dot\ell\dot\theta+m\ell^2\ddot\theta$ y $\frac{\partial L}{\partial\theta}=-mg\ell\sin\theta$, dividiendo por $m\ell$ sale la ecuación. Si $\dot\ell<0$ (se recoge), el término
$2\dot\ell\dot\theta$ va en contra de la fricción: la amplitud angular **crece**, como en un columpio en el que uno se pone de pie en el punto más bajo.

</details>

**8 ★★★.** Dos péndulos iguales (masa $m$, longitud $\ell$) cuelgan uno al lado del otro y sus masas están unidas por un resorte de constante $k$, sin estirar cuando los dos cuelgan
verticales. Para ángulos pequeños, (a) escribe $T$ y $V$ en la forma $\frac12\dot{\boldsymbol\theta}^TM\dot{\boldsymbol\theta}$ y $\frac12\boldsymbol\theta^TK\boldsymbol\theta$; (b) obtén las ecuaciones; (c) halla las frecuencias de los modos.

<details>
<summary>Pista 1</summary>

Para ángulos pequeños el resorte se estira $\ell(\theta_2-\theta_1)$ y $-mg\ell\cos\theta\approx-mg\ell+\frac12mg\ell\theta^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $T=\frac12m\ell^2(\dot\theta_1^2+\dot\theta_2^2)$, así que $M=m\ell^2I$; $V=\frac12mg\ell(\theta_1^2+\theta_2^2)+\frac12k\ell^2(\theta_2-\theta_1)^2$, así que
$K=\begin{pmatrix}mg\ell+k\ell^2&-k\ell^2\\-k\ell^2&mg\ell+k\ell^2\end{pmatrix}$. (b) $m\ell^2\ddot\theta_1=-mg\ell\theta_1+k\ell^2(\theta_2-\theta_1)$ y la simétrica. (c) $\det(K-\omega^2M)=0$: $\omega_1^2=\frac g\ell$ (en fase) y
$\omega_2^2=\frac g\ell+\frac{2k}m$ (en oposición). Son los péndulos acoplados de la [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb), ahora deducidos de un escalar.

</details>

**9 ★★★.** **Péndulo sobre un carrito.** Un carrito de masa $M$ rueda sin fricción por un riel horizontal (coordenada $x$) y de él cuelga un péndulo de masa $m$ y longitud $\ell$. (a) Escribe
$L(x,\theta,\dot x,\dot\theta)$. (b) ¿Qué se conserva por ser $x$ cíclica? (c) Muestra que la frecuencia de las oscilaciones pequeñas es $\omega^2=\frac g\ell\,\frac{M+m}M$.

<details>
<summary>Pista 1</summary>

Usa el flujo de SymPy con posiciones $(x,0)$ para el carrito y $(x+\ell\sin\theta,-\ell\cos\theta)$ para la masa.

</details>

<details>
<summary>Pista 2</summary>

En (c), usa la cantidad conservada para eliminar $\ddot x$ de la ecuación de $\theta$ y linealiza.

</details>

<details>
<summary>Solución completa</summary>

(a) $L=\frac12(M+m)\dot x^2+m\ell\dot x\dot\theta\cos\theta+\frac12m\ell^2\dot\theta^2+mg\ell\cos\theta$. (b) $p_x=(M+m)\dot x+m\ell\dot\theta\cos\theta$, el momento lineal horizontal total. (c) Linealizando,
$(M+m)\ddot x+m\ell\ddot\theta=0$ y $\ell\ddot\theta+\ddot x+g\theta=0$. Con $\ddot x=-\frac{m\ell}{M+m}\ddot\theta$: $\ell\ddot\theta\left(1-\frac m{M+m}\right)=-g\theta$, es decir, $\ddot\theta=-\frac g\ell\frac{M+m}M\theta$. Si $M\to\infty$ es el péndulo normal; si
el carrito es liviano, oscila más rápido, porque el carrito retrocede y el centro de masa no se mueve en $x$.

</details>

**10 ★★★.** **Modos del péndulo doble.** Con $m_1=m_2=m$ y $\ell_1=\ell_2=\ell$, linealiza las ecuaciones del péndulo doble alrededor de $\theta_1=\theta_2=0$ y halla las dos frecuencias y la
forma de los modos. Compara con lo que viste en la simulación de la [U01](u01-configuracion-ligaduras.ipynb) con $\theta_2\approx\sqrt2\,\theta_1$.

<details>
<summary>Pista 1</summary>

En SymPy: `M = sp.hessian(T, [th1.diff(t), th2.diff(t)])` y `K = sp.hessian(V, [th1, th2])`, evaluadas en el equilibrio (ángulos y velocidades en cero).

</details>

<details>
<summary>Solución completa</summary>

$M=m\ell^2\begin{pmatrix}2&1\\1&1\end{pmatrix}$ y $K=mg\ell\begin{pmatrix}2&0\\0&1\end{pmatrix}$. Con $\lambda=\omega^2\ell/g$, $\det\begin{pmatrix}2-2\lambda&-\lambda\\-\lambda&1-\lambda\end{pmatrix}=\lambda^2-4\lambda+2=0$, así que $\omega^2=(2\mp\sqrt2)\frac g\ell$.
El modo lento ($\omega^2\approx0.586\,g/\ell$) tiene $\theta_2=\sqrt2\,\theta_1$ (en fase) y el rápido ($\omega^2\approx3.41\,g/\ell$), $\theta_2=-\sqrt2\,\theta_1$. Por eso, en la U01, $\theta_2\approx\sqrt2\,\theta_1$ dio casi un
solo modo.

</details>

**11 ★★★.** En el péndulo de Kapitza con $\ell=20$ cm: (a) halla el umbral $\Omega_c$ para $a=2$ cm; (b) con $a=1$ cm y $\Omega=400$ rad/s, predice el período de la oscilación lenta
alrededor del invertido y compáralo con la simulación.

<details>
<summary>Solución completa</summary>

(a) $\Omega_c=\frac{\sqrt{2\cdot9.8\cdot0.2}}{0.02}\approx99$ rad/s. (b) $\omega_{\text{lento}}^2=\frac{10^{-4}\cdot1.6\times10^5}{2\cdot0.04}-49=200-49=151$, así que $\omega_{\text{lento}}\approx12.3$ rad/s y el período es $\approx0.51$ s: unas seis
oscilaciones lentas en los 3 s de la simulación.

</details>

## Errores comunes

- **Olvidar el término cruzado en $T$.** Si la velocidad de una masa es la suma de dos (péndulo doble, soporte móvil, carrito), $v^2$ tiene un producto
  punto entre ellas. Escribe siempre las posiciones y deriva; no sumes rapideces al cuadrado.
- **$L=T+V$.** Es $T-V$. La suma es la energía, que es otra cosa (y no siempre se conserva: [U09](u09-hamilton-legendre.ipynb)).
- **Confundir la derivada total con la parcial.** En $\frac{d}{dt}\frac{\partial L}{\partial\dot q}$ la derivada es total: hay que derivar también lo que depende de $q$ a través del tiempo.
- **Reemplazar una cantidad conservada dentro de $L$ antes de derivar.** En el ejemplo 3, poner $\dot\phi=\ell_z/(mr^2)$ dentro de $L$ cambia el signo del término
  centrífugo y da una ecuación de $r$ equivocada. Se reemplaza en las **ecuaciones**, no en el lagrangiano (en la U11 se ve cómo hacerlo bien).
- **Usar $L=T-V$ con fricción.** La fricción no viene de un potencial: va como $Q_j$ en el lado derecho ([U04](u04-multiplicadores-disipacion.ipynb)).

## Quiz

```{quiz} U03 · Ecuaciones de Euler-Lagrange
? Para el lagrangiano $L=\frac12m\dot x^2-\frac12kx^2$, la ecuación de Euler-Lagrange es
- [x] $m\ddot x=-kx$
- [ ] $m\ddot x=kx$ :: Revisa el signo: $\frac{\partial L}{\partial x}=-kx$.
- [ ] $m\dot x=-kx$ :: Falta la derivada temporal de $\frac{\partial L}{\partial\dot x}=m\dot x$.
> $\frac d{dt}(m\dot x)-(-kx)=0$.

? En polares, $L=\frac12m(\dot r^2+r^2\dot\phi^2)-V(r)$. ¿Qué cantidad se conserva porque $L$ no depende de $\phi$?
- [x] $mr^2\dot\phi$, el momento angular
- [ ] $\frac12m\dot r^2$ :: Esa no se conserva; cambia con la distancia.
- [ ] $r$ :: Solo en órbitas circulares.
> $\frac{\partial L}{\partial\phi}=0$ implica $\frac d{dt}\frac{\partial L}{\partial\dot\phi}=0$.

? Atwood con $m_1=4$ kg, $m_2=2$ kg y una polea con $I/R^2=2$ kg. ¿Cuánto vale la aceleración, en m/s² (con $g=9.8$)?
= 2.45 ~ 0.02
> $\ddot x=\frac{4-2}{4+2+2}\,9.8=2.45$ m/s².

? La cuenta en el aro que gira tiene un equilibrio estable fuera del fondo cuando
- [x] $\omega^2>g/R$
- [ ] $\omega^2<g/R$ :: En ese caso solo el fondo es estable.
- [ ] siempre :: Con el aro quieto la cuenta se queda abajo.
> Con $\omega>\omega_c=\sqrt{g/R}$ aparece $\cos\theta_e=g/(\omega^2R)$, y el fondo se vuelve inestable.

? En el flujo de SymPy, ¿qué hace `sp.solve(ecuaciones, [q1.diff(t, 2), q2.diff(t, 2)])`?
- [x] Despeja las aceleraciones, que entran de forma lineal en las ecuaciones
- [ ] Integra las ecuaciones de movimiento :: Eso lo hace `solve_ivp`, numéricamente.
- [ ] Calcula las derivadas de $L$ :: Eso lo hace `ecuaciones_de_lagrange`.
> Con las $\ddot q$ despejadas se arma el sistema de primer orden $\dot{\mathbf y}=f(t,\mathbf y)$.

? Un péndulo cuelga de un ascensor que acelera hacia arriba con $a=g$. ¿Por qué factor se multiplica su frecuencia de oscilaciones pequeñas?
= 1.414 ~ 0.01 | $\sqrt2\approx1.414$
> La gravedad efectiva es $g+a=2g$, y $\omega\propto\sqrt{g_{\text{ef}}}$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Ecuaciones de Lagrange</summary>

$\frac{d}{dt}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j}=Q_j$ (desde D'Alembert, con $\frac{\partial\mathbf v}{\partial\dot q}=\frac{\partial\mathbf r}{\partial q}$). Con $Q_j=-\partial V/\partial q_j$: $\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=0$, $L=T-V$.

</details>

<details>
<summary>🃏 La receta</summary>

Coordenadas → posiciones → derivar → $T$; $V$; $L=T-V$; una ecuación por coordenada. El error típico es el término cruzado de $v^2$.

</details>

<details>
<summary>🃏 Momento generalizado y coordenada cíclica</summary>

$p_j=\partial L/\partial\dot q_j$; la ecuación es $\dot p_j=\partial L/\partial q_j$. Si $L$ no tiene $q_j$, $p_j$ se conserva ($mr^2\dot\phi$ en fuerza central).

</details>

<details>
<summary>🃏 Cuenta en el aro y potencial efectivo</summary>

$V_{\text{ef}}=-mgR\cos\theta-\frac12mR^2\omega^2\sin^2\theta$. Si $\omega<\sqrt{g/R}$: fondo estable, $\Omega_0^2=\frac gR-\omega^2$. Si no: $\cos\theta_e=\frac g{\omega^2R}$, $\Omega_e=\omega\sin\theta_e$ (bifurcación de horquilla).

</details>

<details>
<summary>🃏 Flujo SymPy y soporte móvil</summary>

`dynamicsymbols` → posiciones → $L$ → `ecuaciones_de_lagrange` → `sp.solve` para las $\ddot q$ → `lambdify` → `solve_ivp` → revisar la energía. Soporte con aceleración
$\mathbf a_s$: péndulo en $\mathbf g-\mathbf a_s$. Kapitza: invertido estable si $a\Omega>\sqrt{2g\ell}$.

</details>

## Para leer más

- **Goldstein** (en el Drive): el primer capítulo, en la deducción de las **ecuaciones de Lagrange desde D'Alembert** y en las aplicaciones simples del
  formalismo lagrangiano (allí está la cuenta de la sección 1 con la misma notación).
- **Kleppner-Kolenkow**: el capítulo de sistemas no inerciales, para comparar el ejemplo 4 con el tratamiento newtoniano de la gravedad efectiva.
- Documentación de SymPy (en línea): la guía de `sympy.physics.mechanics`, que automatiza este mismo flujo para sistemas grandes.
- Lecturas estándar que no tienes: Marion y Thornton, el capítulo de la dinámica de Lagrange y Hamilton (muchos ejemplos resueltos, como el péndulo
  sobre el carrito); Landau y Lifshitz, *Mecánica*, la sección del **movimiento en un campo que oscila rápidamente**, donde se deduce el potencial
  efectivo de Kapitza.
