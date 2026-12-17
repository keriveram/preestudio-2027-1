# U04 · Multiplicadores de Lagrange y fuerzas no conservativas

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U03](u03-euler-lagrange.ipynb) (ecuaciones de Lagrange con $Q_j$ y con $L=T-V$), la [U01](u01-configuracion-ligaduras.ipynb) (ligaduras
holónomas y no holónomas) y los multiplicadores de la [U03 de Cálculo Vectorial](../vectorial/u03-maximos-lagrange.ipynb).
**Al terminar podrás:** calcular fuerzas de ligadura con multiplicadores de Lagrange (cuándo se despega una partícula de una superficie, la tensión de
una cuerda), incluir fricción y arrastre en las ecuaciones de Lagrange con la fuerza generalizada o la función de disipación de Rayleigh, y escribir las
ecuaciones de un sistema no holónomo como la moneda que rueda.

## La idea · 🟢 NÚCLEO

La [U03](u03-euler-lagrange.ipynb) eliminó de entrada las fuerzas de ligadura y todo lo que no sale de un potencial. Eso es una ventaja hasta que se
necesita justo lo que se eliminó: **¿en qué punto se despega un esquiador de una loma?** (la normal se anula), **¿cuánta tensión aguanta la cuerda?**, **¿cómo
se frena un péndulo con aire?**, **¿cómo se mueve una moneda que rueda sin deslizar?** (una ligadura que no deja eliminar coordenadas).

Las tres primeras tienen la misma salida: no eliminar la ligadura y dejar que el formalismo calcule la fuerza que la impone. La herramienta es el
**multiplicador de Lagrange** de Cálculo Vectorial. Allá, en un extremo con restricción, $\nabla f=\lambda\nabla g$: el gradiente de la restricción es perpendicular
a la superficie $g=c$. Aquí, la fuerza de ligadura es $\lambda\nabla g$: perpendicular a la superficie, con la magnitud que haga falta. Y la fricción, que no
viene de ningún potencial, entra como fuerza generalizada en el lado derecho.

## 1. Fuerzas de ligadura con multiplicadores · 🟢 NÚCLEO

Usa **más** coordenadas de las necesarias, $q_1,\dots,q_n$, sujetas a $k$ ligaduras holónomas $f_a(q,t)=0$. Las $\delta q_j$ ya no son independientes:
cumplen $\sum_j\frac{\partial f_a}{\partial q_j}\delta q_j=0$ para cada $a$. Multiplicando cada una de estas relaciones por un número $\lambda_a$ y sumándolas a D'Alembert, se pueden elegir las
$\lambda_a$ de modo que cada coeficiente se anule por separado. El resultado son las **ecuaciones de Lagrange con multiplicadores**:

$$
\boxed{\ \frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=\sum_{a=1}^k\lambda_a\frac{\partial f_a}{\partial q_j},\qquad f_a(q,t)=0\ }
$$

Son $n+k$ ecuaciones para $n+k$ incógnitas (las $q_j$ y las $\lambda_a$). El lado derecho es la **fuerza generalizada de ligadura**: si $q_j$ es cartesiana y $f$ es una
superficie, $\lambda\nabla f$ es la normal. Con una sola $f$ normalizada ($|\nabla f|=1$, como $f=r-R$), $\lambda$ es directamente la magnitud de la fuerza, con signo.

> 🔗 **Conexión con Cálculo Vectorial.** Es el mismo $\lambda$ de la [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb). Allá $\nabla f=\lambda\nabla g$ decía que en el óptimo el gradiente
> de la función apunta perpendicular a la restricción; aquí, en cada instante, lo que la dinámica "quiere" ($\frac d{dt}\frac{\partial L}{\partial\dot q}-\frac{\partial L}{\partial q}$) y no cabe en la
> restricción lo absorbe una fuerza $\lambda\nabla f$ perpendicular a ella. Y la lectura de la sección 6 de esa unidad ($\lambda=\frac{df^*}{dc}$, cuánto cuesta la restricción) tiene
> aquí su versión física: $\lambda$ es la fuerza que hay que hacer para sostenerla.

### Ejemplo 1 (partícula que resbala desde la cima de una esfera)

Una partícula resbala sin fricción sobre una esfera de radio $R$, partiendo casi del reposo en la cima. ¿Dónde se despega? Con polares $(r,\theta)$ en el
plano del movimiento ($\theta$ desde la vertical) y la ligadura $f=r-R=0$:

$$
L=\tfrac12m\left(\dot r^2+r^2\dot\theta^2\right)-mgr\cos\theta .
$$

Ecuación de $r$: $m\ddot r-mr\dot\theta^2+mg\cos\theta=\lambda\cdot1$. Con $r=R$ fijo ($\ddot r=0$):

$$
\lambda=mg\cos\theta-mR\dot\theta^2 .
$$

Es la **normal** $N$ (positiva hacia afuera): el peso radial menos lo que se gasta en la aceleración centrípeta. La ecuación de $\theta$ (o la energía,
$\frac12mR^2\dot\theta^2=mgR(1-\cos\theta)$) da $R\dot\theta^2=2g(1-\cos\theta)$, así que

$$
N=mg\,(3\cos\theta-2) .
$$

La partícula se despega cuando $N=0$: $\cos\theta=\frac23$, $\theta\approx48.2°$, a una altura $\frac23R$ sobre el centro de la esfera. Si sale de la cima con rapidez $v_0$, la energía cambia a $R\dot\theta^2=2g(1-\cos\theta)+\frac{v_0^2}R$ y $\cos\theta_{\text{sale}}=\frac13\left(2+\frac{v_0^2}{gR}\right)$.

### Ejemplo 2 (Atwood con dos coordenadas)

Con las dos alturas bajadas $x_1$, $x_2$ y la cuerda $f=x_1+x_2-c=0$: $m_1\ddot x_1-m_1g=\lambda$ y $m_2\ddot x_2-m_2g=\lambda$. Igualando los dos lados izquierdos, con $\ddot x_2=-\ddot x_1$,
sale $\ddot x_1=\frac{m_1-m_2}{m_1+m_2}g$, y de cualquiera de las dos, $\lambda=-\frac{2m_1m_2}{m_1+m_2}g$. El multiplicador es **menos la tensión** (la cuerda tira hacia arriba, contra $x$ creciente):
$T=\frac{2m_1m_2g}{m_1+m_2}$, que en la U02 hubo que sacar aparte con Newton.

## 2. Fuerzas que no vienen de un potencial · 🟢 NÚCLEO

Si alguna fuerza aplicada no sale de un potencial (fricción, arrastre del aire, una fuerza que alguien hace a mano), se deja $L=T-V$ con lo que sí lo
tiene y el resto va al lado derecho como fuerza generalizada:

$$
\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=Q_j^{(\text{nc})},\qquad Q_j^{(\text{nc})}=\sum_i\mathbf F_i^{(\text{nc})}\cdot\frac{\partial\mathbf r_i}{\partial q_j}.
$$

Lanczos llama **monógenas** a las fuerzas que salen de una sola función escalar (el potencial) y **poligénicas** a las demás, como la fricción.

**Función de disipación de Rayleigh.** Si las fuerzas disipativas son proporcionales a la velocidad, $\mathbf F_i=-b_i\mathbf v_i$, se puede escribir
$\mathcal F=\frac12\sum_ib_iv_i^2$ y entonces

$$
Q_j^{(\text{nc})}=-\frac{\partial\mathcal F}{\partial\dot q_j},\qquad\frac{dE}{dt}=-2\mathcal F
$$

(la segunda vale si $T$ es cuadrática en las $\dot q$ y nada depende explícitamente del tiempo). $\mathcal F$ es la mitad de la potencia que se disipa en calor.

### Ejemplo 3 (péndulo con arrastre)

El aire frena la masa con $-b\mathbf v$. Con $v=\ell\dot\theta$, $\mathcal F=\frac12b\ell^2\dot\theta^2$ y $Q_\theta=-b\ell^2\dot\theta$:

$$
m\ell^2\ddot\theta+mg\ell\sin\theta=-b\ell^2\dot\theta\qquad\Longrightarrow\qquad\ddot\theta+\gamma\dot\theta+\frac g\ell\sin\theta=0,\quad\gamma=\frac bm .
$$

Para ángulos pequeños es el oscilador amortiguado de la [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb), con la misma $\gamma$.

### Ejemplo 4 (fricción seca)

Un bloque sobre una mesa unido a un resorte, con fricción de Coulomb: $Q_x=-\mu mg\,\operatorname{sgn}\dot x$. La ecuación $m\ddot x+kx=-\mu mg\,\operatorname{sgn}\dot x$ no tiene función de
Rayleigh (la fuerza no es proporcional a la velocidad) y su comportamiento es distinto: la amplitud baja una cantidad **fija**, $\frac{2\mu mg}k$, en cada medio ciclo,
en lugar de decaer exponencialmente (ejercicio 6).

## 3. Simulación: la normal es un multiplicador · 🟢 NÚCLEO

La partícula sobre la esfera de radio $R=1$ m, que ahora sale de la cima con rapidez $v_0$ y puede tener fricción de coeficiente $\mu$. La fricción depende de la
normal, $\mu N$, y la normal es el multiplicador $\lambda=mg\cos\theta-mR\dot\theta^2$: el multiplicador entra en la ecuación de movimiento. Mientras $N>0$,
$mR\ddot\theta=mg\sin\theta-\mu N\operatorname{sgn}\dot\theta$; cuando $N$ llega a cero la partícula se despega y sigue una parábola hasta el suelo, que está a la altura del centro.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

def dibujar_esfera(v0=0.5, mu=0.0):
    g, R = 9.8, 1.0
    def f(t, y):
        th, w = y
        N = g * np.cos(th) - R * w**2
        return [w, (g * np.sin(th) - mu * max(N, 0) * np.sign(w)) / R]
    sale = lambda t, y: g * np.cos(y[0]) - R * y[1]**2
    sale.terminal, sale.direction = True, -1
    para = lambda t, y: y[1]
    para.terminal, para.direction = True, -1
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1.15, 1]})
    fi = np.linspace(0, np.pi, 200)
    a1.fill_between(np.cos(fi), 0, np.sin(fi), color="0.88"); a1.plot(np.cos(fi), np.sin(fi), "0.4", lw=1.5)
    a1.axhline(0, color="k", lw=1.5)
    if v0**2 >= g * R:
        th_s, w_s, ths, Ns, resultado = 0.0, v0 / R, np.array([0.0]), np.array([1 - v0**2 / (g * R)]), "se despega en la cima"
    else:
        s = solve_ivp(f, (0, 30), [0.0, v0 / R], events=[sale, para], max_step=0.002, rtol=1e-10, atol=1e-10)
        ths, ws = s.y
        Ns = np.cos(ths) - R * ws**2 / g
        th_s, w_s = ths[-1], ws[-1]
        if s.t_events[0].size:
            resultado = f"se despega en θ = {np.degrees(th_s):.1f}°"
        else:
            resultado = f"se detiene en θ = {np.degrees(th_s):.1f}° (la fricción la sostiene)"
            w_s = None
    a1.plot(R * np.sin(ths), R * np.cos(ths), "C0", lw=3, label="sobre la esfera (N > 0)")
    if w_s is not None:
        x0, y0 = R * np.sin(th_s), R * np.cos(th_s)
        vx, vy = R * w_s * np.cos(th_s), -R * w_s * np.sin(th_s)
        tc = (vy + np.sqrt(vy**2 + 2 * g * y0)) / g
        tt = np.linspace(0, tc, 100)
        a1.plot(x0 + vx * tt, y0 + vy * tt - g * tt**2 / 2, "C1--", lw=2, label=f"en el aire: cae en x = {x0 + vx*tc:.2f} m")
        a1.plot(x0, y0, "o", color="C3", ms=8, label="punto de despegue")
        a1.plot([0, x0], [0, y0], "C3:", lw=1)
    a1.set_xlim(-1.1, 1.9); a1.set_ylim(-0.05, 1.35); a1.set_aspect("equal")
    a1.set_xlabel("x (m)"); a1.set_ylabel("y (m)"); a1.legend(fontsize=8, loc="upper right")
    a1.set_title(f"v₀ = {v0:.2f} m/s, μ = {mu:.2f}: {resultado}", fontsize=10)
    t2 = np.linspace(0, np.pi / 2, 300)
    a2.plot(np.degrees(t2), 3 * np.cos(t2) - 2 - v0**2 / (g * R), "0.55", ls="--", lw=1.5, label="sin fricción: 3 cos θ − 2 − v₀²/gR")
    a2.plot(np.degrees(ths), Ns, "C0", lw=2.5, marker="o" if len(ths) == 1 else None, label="N / mg = λ / mg en esta simulación")
    a2.axhline(0, color="k", lw=1)
    a2.set_xlim(0, 90); a2.set_ylim(-1.2, 1.2); a2.set_xlabel("θ (grados desde la cima)"); a2.set_ylabel("N / (m g)")
    a2.set_title("la normal (el multiplicador) a lo largo del camino", fontsize=10); a2.legend(fontsize=8, loc="lower left")
    plt.tight_layout(); plt.show()

dibujar_esfera()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_esfera, v0=FloatSlider(min=0.05, max=3.5, step=0.05, value=0.5, description="v₀ (m/s)"),
         mu=FloatSlider(min=0, max=0.6, step=0.01, value=0, description="μ"));
```

**Para explorar:**

1. Con $\mu=0$ y $v_0$ pequeña, el despegue está en $48.2°$ ($\cos\theta=\frac23$). Al subir $v_0$, la partícula se despega antes; con $v_0\geq\sqrt{gR}\approx3.13$ m/s, ya en la cima.
2. Con $v_0=0.5$ m/s, sube $\mu$ despacio: primero el despegue se **retrasa** (la fricción le quita rapidez, y con menos rapidez hace falta menos centrípeta),
   y con $\mu\approx0.3$ la partícula se queda pegada cerca de la cima.
3. La curva azul coincide con la gris cuando $\mu=0$: el multiplicador calculado numéricamente es la normal de la fórmula.

## 4. Ligaduras no holónomas: la moneda que rueda · 🟢 NÚCLEO

Una ligadura no holónoma relaciona velocidades sin poder integrarse ([U01](u01-configuracion-ligaduras.ipynb)): $\sum_ja_{aj}(q)\,\dot q_j+a_{at}(q)=0$. No permite eliminar coordenadas,
pero sí restringe los desplazamientos virtuales ($\sum_ja_{aj}\delta q_j=0$), y el mismo argumento de la sección 1 da

$$
\boxed{\ \frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=\sum_a\lambda_a\,a_{aj}\ }
$$

(las ecuaciones de **Lagrange-D'Alembert**), junto con las ligaduras mismas. Para una ligadura holónoma $a_{aj}=\frac{\partial f_a}{\partial q_j}$ y se recupera la sección 1.

### Ejemplo 5 (moneda vertical que rueda sin deslizar)

La moneda de la U01: punto de contacto $(x,y)$, rumbo $\theta$, ángulo girado $\varphi$; ligaduras $\dot x-R\dot\varphi\cos\theta=0$ y $\dot y-R\dot\varphi\sin\theta=0$. La moneda se mantiene
vertical (la sostiene algo, o va muy rápido), así que la gravedad no hace nada y

$$
L=\tfrac12m(\dot x^2+\dot y^2)+\tfrac12I\dot\varphi^2+\tfrac12J\dot\theta^2 ,
$$

con $I$ el momento de inercia respecto al eje de la moneda y $J$ respecto a un diámetro vertical. Los coeficientes de las ligaduras en $(x,y,\theta,\varphi)$ son
$(1,0,0,-R\cos\theta)$ y $(0,1,0,-R\sin\theta)$, así que

$$
m\ddot x=\lambda_1,\qquad m\ddot y=\lambda_2,\qquad J\ddot\theta=0,\qquad I\ddot\varphi=-R\left(\lambda_1\cos\theta+\lambda_2\sin\theta\right).
$$

La tercera da $\theta=\theta_0+\Omega t$. Derivando las ligaduras, $\ddot x\cos\theta+\ddot y\sin\theta=R\ddot\varphi$, así que la cuarta queda $I\ddot\varphi=-mR^2\ddot\varphi$: $\ddot\varphi=0$. La moneda rueda con
rapidez constante $v=R\dot\varphi$ y gira con $\Omega$ constante: recorre un **círculo** de radio $\rho=\frac v\Omega$. Los multiplicadores son la fuerza de fricción estática de la mesa:
$(\lambda_1,\lambda_2)=mv\Omega\,(-\sin\theta,\cos\theta)$, perpendicular al rumbo y de magnitud $mv\Omega=\frac{mv^2}\rho$. Es la fuerza centrípeta, y no hace trabajo.

## 5. Multiplicadores en SymPy · 🔵 PROFUNDIZACIÓN

¿Y si se quiere integrar numéricamente con multiplicadores? Las ecuaciones de la sección 1 tienen las $\ddot q$ y las $\lambda$, pero la ligadura $f=0$ no tiene
ninguna de ellas. El truco es **derivarla dos veces**: $\ddot f=0$ es lineal en las $\ddot q$, y con ella el sistema se despeja. El péndulo en cartesianas, con
$f=\frac12(x^2+y^2-\ell^2)$, usando las funciones del flujo de la [U03](u03-euler-lagrange.ipynb):

```{code-cell}
import sympy as sp
from sympy.physics.vector import dynamicsymbols, init_vprinting
init_vprinting(use_latex="mathjax")
t = sp.symbols("t")

def ecuaciones_de_lagrange(L, qs):
    return [sp.simplify(sp.diff(L.diff(q.diff(t)), t) - L.diff(q)) for q in qs]

def a_numpy(expr, qs):
    n = len(qs)
    Q, W = sp.symbols(f"q0:{n}"), sp.symbols(f"w0:{n}")
    cambio = lambda e: sp.sympify(e).subs({q.diff(t): w for q, w in zip(qs, W)}).subs(dict(zip(qs, Q)))
    expr = [cambio(e) for e in expr] if isinstance(expr, list) else cambio(expr)
    return sp.lambdify((t, *Q, *W), expr, "numpy")

m, g, l = sp.symbols("m g ell", positive=True)
lam = sp.symbols("lambda")
x, y = dynamicsymbols("x y")
L = m / 2 * (x.diff(t)**2 + y.diff(t)**2) - m * g * y
f = (x**2 + y**2 - l**2) / 2
ecs = [e - lam * f.diff(q) for e, q in zip(ecuaciones_de_lagrange(L, [x, y]), [x, y])] + [f.diff(t, 2)]
sol = sp.solve(ecs, [x.diff(t, 2), y.diff(t, 2), lam], dict=True)[0]
sp.Eq(lam, sp.simplify(sol[lam]))
```

SymPy no sabe que $x^2+y^2=\ell^2$ (solo se le dio $\ddot f=0$) y deja $x^2+y^2$ en el denominador. Con $x^2+y^2=\ell^2$, $y=-\ell\cos\theta$ y $v=\ell\dot\theta$, $\lambda=-\frac m\ell\left(g\cos\theta+\frac{v^2}\ell\right)$, y la tensión es $T=-\lambda\ell=mg\cos\theta+\frac{mv^2}\ell$, la de Newtoniana. Al integrar aparece
un problema práctico: como solo se impuso $\ddot f=0$, los errores numéricos hacen que $f$ se aleje de cero poco a poco (la **deriva** de la ligadura).

```{code-cell}
valores = {m: 1.0, g: 9.8, l: 1.0}
acel = a_numpy([sol[x.diff(t, 2)].subs(valores), sol[y.diff(t, 2)].subs(valores)], [x, y])
F = lambda tt, Y: [Y[2], Y[3], *acel(tt, *Y)]
Y0 = [np.sin(1.0), -np.cos(1.0), 0.0, 0.0]          # suelto desde θ = 1 rad
for tol in (1e-4, 1e-8):
    s = solve_ivp(F, (0, 50), Y0, rtol=tol, atol=tol)
    deriva = np.sqrt(s.y[0]**2 + s.y[1]**2) - 1
    print(f"rtol = {tol:.0e}: después de 50 s, la longitud del péndulo cambió {deriva[-1]:+.1e} m")
```

Por eso, cuando las ligaduras son holónomas, se integra en las coordenadas que las cumplen solas (el ángulo $\theta$) y el multiplicador se calcula
**después**, con la fórmula, si hace falta. Los paquetes de simulación de sistemas grandes corrigen la deriva con técnicas de estabilización.

## Ejercicios

**1 ★.** Un bloque de masa $m$ resbala por un plano inclinado liso de ángulo $\alpha$. Usa coordenadas $(x,y)$ con la ligadura $f=y+x\tan\alpha=0$ (plano que baja hacia la derecha)
para hallar la aceleración y la normal.

<details>
<summary>Pista 1</summary>

Normaliza la ligadura para que $\lambda$ sea la normal: $f=x\sin\alpha+y\cos\alpha=0$, con $\nabla f=(\sin\alpha,\cos\alpha)$ unitario.

</details>

<details>
<summary>Solución completa</summary>

$m\ddot x=\lambda\sin\alpha$, $m\ddot y+mg=\lambda\cos\alpha$, y $\ddot x\sin\alpha+\ddot y\cos\alpha=0$. Multiplicando la primera por $\sin\alpha$ y la segunda por $\cos\alpha$ y sumando, $mg\cos\alpha=\lambda$: la normal
es $mg\cos\alpha$. La aceleración a lo largo del plano es $g\sin\alpha$.

</details>

**2 ★.** Una partícula sale de la cima de una esfera lisa de radio $1$ m con $v_0=1$ m/s. ¿En qué ángulo se despega? Compruébalo con la simulación.

<details>
<summary>Solución completa</summary>

$\cos\theta=\frac13\left(2+\frac{1}{9.8}\right)=0.701$, $\theta\approx45.5°$.

</details>

**3 ★★.** Un cilindro macizo de masa $m$ y radio $R$ rueda sin deslizar por un plano inclinado de ángulo $\alpha$. Con la distancia $x$ a lo largo del plano y el ángulo $\phi$ girado,
y la ligadura $x-R\phi=0$, halla la aceleración y la fuerza de fricción. ¿Qué $\mu$ mínimo hace falta para que no deslice?

<details>
<summary>Solución completa</summary>

$L=\frac12m\dot x^2+\frac14mR^2\dot\phi^2+mgx\sin\alpha$. Ecuaciones: $m\ddot x-mg\sin\alpha=\lambda$ y $\frac12mR^2\ddot\phi=-\lambda R$. Con $\ddot\phi=\ddot x/R$: $\lambda=-\frac12m\ddot x$ y $\ddot x=\frac23g\sin\alpha$. La
fricción vale $|\lambda|=\frac13mg\sin\alpha$, hacia arriba del plano. No desliza si $\frac13mg\sin\alpha\leq\mu mg\cos\alpha$: $\mu\geq\frac13\tan\alpha$.

</details>

**4 ★★.** Un péndulo de masa $m$ y longitud $\ell$ se suelta desde la horizontal. Con multiplicadores (coordenadas $r,\theta$ y $f=r-\ell$), halla la tensión en el punto más bajo.

<details>
<summary>Solución completa</summary>

Como en el ejemplo 1 pero con el péndulo colgando: $\lambda=-mg\cos\theta-m\ell\dot\theta^2$ (con $\theta$ desde abajo), y la tensión es $T=-\lambda$. Abajo, $\ell\dot\theta^2=2g$, así que $T=mg+2mg=3mg$.

</details>

**5 ★★.** Un oscilador de masa $m$, resorte $k$ y arrastre $-b\dot x$. Escribe $L$ y $\mathcal F$, obtén la ecuación y muestra que $\frac{dE}{dt}=-b\dot x^2$.

<details>
<summary>Solución completa</summary>

$L=\frac12m\dot x^2-\frac12kx^2$, $\mathcal F=\frac12b\dot x^2$: $m\ddot x+kx=-b\dot x$. Multiplicando por $\dot x$: $\frac d{dt}\left(\frac12m\dot x^2+\frac12kx^2\right)=-b\dot x^2=-2\mathcal F$.

</details>

**6 ★★.** **Fricción seca.** Para $m\ddot x+kx=-\mu mg\,\operatorname{sgn}\dot x$, muestra que en cada medio ciclo el movimiento es un oscilador armónico centrado en $x=\mp\frac{\mu mg}k$ y que la
amplitud baja $\frac{2\mu mg}k$ cada medio ciclo. ¿Cuándo se detiene?

<details>
<summary>Pista 1</summary>

Mientras $\dot x<0$, la ecuación es $m\ddot x+k\left(x-\frac{\mu mg}k\right)=0$: oscilación alrededor de $x_+=\frac{\mu mg}k$, que lleva el bloque desde $A$ hasta el simétrico respecto a $x_+$.

</details>

<details>
<summary>Solución completa</summary>

Desde $x=A$ en reposo, el bloque llega a $2x_+-A=-(A-2x_+)$: la amplitud bajó $2x_+=\frac{2\mu mg}k$. En el medio ciclo siguiente pasa lo mismo alrededor de $-x_+$. La amplitud baja
**linealmente** (no exponencialmente, como con arrastre viscoso) y el bloque se detiene cuando, en un punto de reposo, $|x|\leq\frac{\mu mg}k$: el resorte ya no vence la
fricción estática.

</details>

**7 ★★ ⏭️** *(es la sección 4 con números).* Una moneda de $R=1$ cm rueda a $0.5$ m/s y su rumbo gira a $2$ rad/s. ¿De qué radio es el círculo que recorre y qué aceleración
centrípeta tiene?

<details>
<summary>Solución completa</summary>

$\rho=v/\Omega=0.25$ m y $a=v\Omega=1$ m/s². La fricción estática debe dar $m\cdot1$ m/s², así que hace falta $\mu\geq0.1$.

</details>

**8 ★★★.** **La escalera que resbala.** Una escalera uniforme de longitud $\ell$ y masa $m$ se apoya en una pared y un suelo lisos, y se suelta en reposo formando un ángulo $\theta_0$ con el
suelo. Con las coordenadas del centro $(x,y)$ y el ángulo $\theta$, y las ligaduras $x-\frac\ell2\cos\theta=0$ (toca la pared en $x=0$) y $y-\frac\ell2\sin\theta=0$ (toca el suelo), (a) muestra
que $\lambda_1$ es la normal de la pared; (b) con la energía, halla $\dot\theta^2(\theta)$; (c) muestra que la escalera se despega de la pared cuando su extremo de arriba ha bajado a
$\frac23$ de su altura inicial.

<details>
<summary>Pista 1</summary>

$T=\frac12m(\dot x^2+\dot y^2)+\frac12\cdot\frac{m\ell^2}{12}\dot\theta^2$, y con las ligaduras $T=\frac{m\ell^2}6\dot\theta^2$. La ecuación de $x$ es $m\ddot x=\lambda_1$: $\lambda_1$ es la fuerza horizontal sobre la
escalera, que solo puede darla la pared.

</details>

<details>
<summary>Pista 2</summary>

De la energía, $\dot\theta^2=\frac{3g}\ell(\sin\theta_0-\sin\theta)$ y $\ddot\theta=-\frac{3g}{2\ell}\cos\theta$. Calcula $\ddot x=\frac{d^2}{dt^2}\left(\frac\ell2\cos\theta\right)$.

</details>

<details>
<summary>Solución completa</summary>

$\ddot x=-\frac\ell2\left(\cos\theta\,\dot\theta^2+\sin\theta\,\ddot\theta\right)=-\frac{3g}2\cos\theta\left(\sin\theta_0-\frac32\sin\theta\right)$. La normal de la pared, $\lambda_1=m\ddot x$, es positiva (empuja la escalera hacia afuera)
mientras $\frac32\sin\theta>\sin\theta_0$, y se anula en $\sin\theta=\frac23\sin\theta_0$. La altura del extremo de arriba es $\ell\sin\theta$: se despega cuando ha bajado a $\frac23$ de la inicial.
Después, la ecuación con $\lambda_1=0$ ya no es válida y la escalera sigue con otra dinámica.

</details>

**9 ★★★.** En la simulación, con $v_0=0.5$ m/s y $\mu=0.1$, la partícula se despega **más tarde** que sin fricción ($50.5°$ contra $47.5°$). Explica por qué con la fórmula de la normal.

<details>
<summary>Solución completa</summary>

$N=mg\cos\theta-\frac{mv^2}R$. La fricción hace que, en cada ángulo, $v$ sea menor que sin fricción, así que la parte centrípeta es menor y $N$ se mantiene positiva hasta un $\theta$
mayor. La partícula se despega cuando $v^2=gR\cos\theta$, y con menos rapidez esa igualdad llega más abajo.

</details>

**10 ★★★.** En la moneda que rueda, ¿qué pasa si no se impone la ligadura con multiplicadores sino que se **reemplaza** dentro de $L$ (poniendo $\dot x=R\dot\varphi\cos\theta$, $\dot y=R\dot\varphi\sin\theta$)?
Compara las ecuaciones que salen. ¿Coinciden en este caso?

<details>
<summary>Solución completa</summary>

Reemplazando, $L=\frac12(mR^2+I)\dot\varphi^2+\frac12J\dot\theta^2$, que da $\ddot\varphi=0$ y $\ddot\theta=0$: **aquí** coincide con el resultado correcto, por la simetría de la moneda. Pero el procedimiento está
mal en general: en un sistema no holónomo, reemplazar la ligadura en $L$ y luego aplicar Euler-Lagrange da ecuaciones distintas de las de Lagrange-D'Alembert
(el ejemplo típico es un patín o un trineo con una cuchilla). Con ligaduras holónomas sí se puede, porque se están cambiando coordenadas, no velocidades.

</details>

## Errores comunes

- **No normalizar la ligadura y leer $\lambda$ como la fuerza.** Con $f=x^2+y^2-\ell^2$, la fuerza es $\lambda\nabla f=2\lambda(x,y)$, no $\lambda$. Lo seguro es leer la fuerza en $\lambda\nabla f$.
- **Seguir usando la ecuación después del despegue.** La ecuación con multiplicador vale mientras la ligadura actúa ($N>0$). Si $\lambda$ cambia de signo en
  una ligadura unilateral (un apoyo, una cuerda), el cuerpo se separa y hay que cambiar de modelo.
- **Meter la fricción en $V$.** No hay potencial cuyo gradiente dé una fuerza que depende del sentido de la velocidad: va en $Q_j$.
- **Reemplazar una ligadura no holónoma dentro de $L$.** Da, en general, ecuaciones equivocadas (ejercicio 10). Se impone con multiplicadores.
- **Olvidar que $\frac{dE}{dt}=-2\mathcal F$ supone $T$ cuadrática y nada dependiente de $t$.** Con un aro que gira, la energía cambia también por el motor ([U02](u02-trabajo-virtual.ipynb)).

## Quiz

```{quiz} U04 · Multiplicadores y fuerzas no conservativas
? Una partícula parte del reposo en la cima de una esfera lisa. ¿Cuánto vale $\cos\theta$ en el punto donde se despega?
= 0.6667 ~ 0.005 | 2/3
> $N=mg(3\cos\theta-2)=0$.

? En $\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=\lambda\frac{\partial f}{\partial q_j}$, el lado derecho es
- [x] la fuerza generalizada de ligadura
- [ ] la fuerza de fricción, siempre :: Solo si la ligadura es la de rodar sin deslizar.
- [ ] cero, si la ligadura es ideal :: Lo que es cero es su trabajo **virtual**, no la fuerza.
> Con una ligadura normalizada, $\lambda$ es la magnitud de la fuerza con su signo.

? Con la función de Rayleigh $\mathcal F=\frac12b\dot x^2$, la energía mecánica cambia como
- [x] $\frac{dE}{dt}=-b\dot x^2$
- [ ] $\frac{dE}{dt}=-\frac12b\dot x^2$ :: Es $-2\mathcal F$, no $-\mathcal F$.
- [ ] $\frac{dE}{dt}=0$ :: El arrastre disipa energía.
> $\frac{dE}{dt}=\sum Q_j\dot q_j=-2\mathcal F$.

? ¿Por qué no se pueden eliminar coordenadas con la ligadura de la moneda que rueda?
- [x] Porque relaciona velocidades y no se puede integrar a una relación entre coordenadas
- [ ] Porque depende del tiempo :: Eso la haría reónoma, no no holónoma.
- [ ] Porque la fricción hace trabajo :: La fricción estática de rodar no hace trabajo.
> Es no holónoma: con maniobras se llega a cualquier configuración, así que no hay ninguna relación fija entre $x$, $y$, $\theta$ y $\varphi$.

? Una moneda rueda a $v=0.6$ m/s mientras su rumbo gira con $\Omega=3$ rad/s. ¿Cuál es el radio, en m, del círculo que recorre?
= 0.2 ~ 0.005
> $\rho=v/\Omega$.

? Atwood con multiplicadores, $m_1=3$ kg, $m_2=1$ kg y $g=9.8$ m/s². ¿Cuánto vale la tensión, en N?
= 14.7 ~ 0.1
> $T=\frac{2m_1m_2g}{m_1+m_2}=\frac{2\cdot3\cdot1\cdot9.8}{4}=14.7$ N.
```

## Tarjetas de repaso

<details>
<summary>🃏 Lagrange con multiplicadores</summary>

$\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=\sum_a\lambda_a\frac{\partial f_a}{\partial q_j}$, con $f_a=0$. $n+k$ ecuaciones, $n+k$ incógnitas. $\lambda\nabla f$ es la fuerza de ligadura.

</details>

<details>
<summary>🃏 Partícula sobre una esfera</summary>

$N=\lambda=mg\cos\theta-mR\dot\theta^2=mg(3\cos\theta-2)$ desde el reposo: se despega en $\cos\theta=\frac23$ ($48.2°$). Con $v_0$: $\cos\theta=\frac13\left(2+\frac{v_0^2}{gR}\right)$.

</details>

<details>
<summary>🃏 Fuerzas no conservativas</summary>

$\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=Q_j^{(\text{nc})}$. Rayleigh: $\mathcal F=\frac12\sum bv^2$, $Q_j=-\partial\mathcal F/\partial\dot q_j$, $\frac{dE}{dt}=-2\mathcal F$. Fricción seca: amplitud que baja $\frac{2\mu mg}k$ por medio ciclo.

</details>

<details>
<summary>🃏 No holónomas (Lagrange-D'Alembert)</summary>

Ligadura $\sum a_{aj}\dot q_j+a_{at}=0$: $\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=\sum\lambda_aa_{aj}$. No se reemplaza dentro de $L$.

</details>

<details>
<summary>🃏 Moneda que rueda</summary>

$\dot x=R\dot\varphi\cos\theta$, $\dot y=R\dot\varphi\sin\theta$. Resultado: $\dot\varphi$ y $\dot\theta=\Omega$ constantes, círculo de radio $v/\Omega$; los $\lambda$ son la fricción estática centrípeta $mv\Omega$.

</details>

## Para leer más

- **Goldstein** (en el Drive): el segundo capítulo, en la sección de **ligaduras y multiplicadores de Lagrange** (con el aro que rueda como ejemplo), y el
  primer capítulo para la **función de disipación de Rayleigh**.
- **Kleppner-Kolenkow** y **Alonso-Finn**: el problema de la partícula sobre la esfera y el del cilindro que rueda, resueltos con Newton, para comparar.
- **Marsden-Tromba** o **Apostol 2**: la sección de **multiplicadores de Lagrange**, para la geometría de $\lambda\nabla f$.
- Lecturas estándar que no tienes: Lanczos, *The Variational Principles of Mechanics*, donde están los nombres de fuerzas monógenas y poligénicas y la
  discusión de las ligaduras no holónomas; Marion y Thornton, el capítulo de Lagrange, en la sección de las fuerzas de ligadura.
