# U05 · Lagrangiano electromagnético y fuerzas impulsivas

**Tiempo estimado:** 2 h · **Prerrequisitos:** [U03](u03-euler-lagrange.ipynb) (ecuaciones de Lagrange y momento generalizado), la sección 2.6 de
[Antes de empezar](nivelacion.ipynb) (fuerza de Lorentz y potenciales) y el rotacional de [Cálculo Vectorial](../vectorial/u08-divergencia-rotacional.ipynb).
**Al terminar podrás:** escribir el lagrangiano de una carga en campos eléctricos y magnéticos y comprobar que da la fuerza de Lorentz, distinguir el
momento canónico $m\mathbf v+q\mathbf A$ del cinético $m\mathbf v$, usar una coordenada cíclica en un campo magnético y resolver golpes (fuerzas impulsivas) con el
impulso generalizado.

## La idea · 🟢 NÚCLEO

La fuerza magnética $q\mathbf v\times\mathbf B$ depende de la velocidad, así que no sale de ninguna energía potencial $V(\mathbf r)$. Parecería que el método de Lagrange no la
puede tratar. Sí puede, con un **potencial generalizado** que depende de la velocidad: el lagrangiano de una carga es

$$
L=\tfrac12mv^2-q\phi+q\,\mathbf v\cdot\mathbf A ,
$$

con los potenciales $\phi$ y $\mathbf A$ de E&M. El precio es interesante: el momento que se conserva cuando una coordenada es cíclica ya no es $m\mathbf v$, sino
$m\mathbf v+q\mathbf A$. Esa diferencia es la puerta a la mecánica cuántica de partículas cargadas.

La segunda mitad de la unidad trata otro caso en el que las fuerzas no se conocen en detalle: un **golpe**. Lo único que importa es el impulso total, y
Lagrange da directamente las velocidades justo después, sin calcular nada durante el golpe.

## 1. Los potenciales $\phi$ y $\mathbf A$ · 🟢 NÚCLEO

Como $\nabla\cdot\mathbf B=0$, el campo magnético es un rotacional: $\mathbf B=\nabla\times\mathbf A$ (el **potencial vectorial** de la sección 5 de la
[U08 de E&M](../em/u08-biot-savart-ampere.ipynb)). Si los campos cambian en el tiempo, la ley de Faraday, $\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}$, dice que
$\nabla\times\left(\mathbf E+\frac{\partial\mathbf A}{\partial t}\right)=\mathbf 0$, así que ese campo es un gradiente:

$$
\mathbf B=\nabla\times\mathbf A,\qquad\mathbf E=-\nabla\phi-\frac{\partial\mathbf A}{\partial t}.
$$

En electrostática $\mathbf A$ no cambia y $\phi$ es el potencial $V$ de la [U03 de E&M](../em/u03-potencial.ipynb). Dos ejemplos que se usan en toda la unidad:

- Campo eléctrico uniforme $E\hat{\mathbf x}$: $\phi=-Ex$, $\mathbf A=\mathbf 0$.
- Campo magnético uniforme $B\hat{\mathbf z}$: $\mathbf A=\frac B2(-y,\ x,\ 0)$ (el **gauge simétrico**) o $\mathbf A=(0,\ Bx,\ 0)$ (el **gauge de Landau**). Los dos dan el mismo $\mathbf B$ y difieren
  en un gradiente.

## 2. Potenciales que dependen de la velocidad · 🟢 NÚCLEO

Si existe una función $U(q,\dot q,t)$ tal que las fuerzas generalizadas son

$$
Q_j=-\frac{\partial U}{\partial q_j}+\frac{d}{dt}\frac{\partial U}{\partial\dot q_j},
$$

entonces las ecuaciones de Lagrange con $Q_j$ ([U03](u03-euler-lagrange.ipynb), sección 1) se escriben como $\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=0$ con $L=T-U$. Es la misma forma de
siempre; solo cambió que $U$ puede tener velocidades. El sistema sigue siendo **monógeno**: sus fuerzas salen de una sola función escalar. La fricción no
admite un $U$ así; la fuerza de Lorentz sí, con

$$
U=q\phi-q\,\mathbf v\cdot\mathbf A .
$$

## 3. El lagrangiano de una carga da la fuerza de Lorentz · 🟢 NÚCLEO

Con $L=\frac12m(\dot x^2+\dot y^2+\dot z^2)-q\phi+q(\dot xA_x+\dot yA_y+\dot zA_z)$, la componente $x$:

$$
\frac{\partial L}{\partial\dot x}=m\dot x+qA_x,\qquad\frac{d}{dt}\frac{\partial L}{\partial\dot x}=m\ddot x+q\left(\frac{\partial A_x}{\partial t}+\mathbf v\cdot\nabla A_x\right),
\qquad\frac{\partial L}{\partial x}=-q\frac{\partial\phi}{\partial x}+q\,\mathbf v\cdot\frac{\partial\mathbf A}{\partial x}.
$$

La derivada total de $A_x$ tiene dos partes: cómo cambia $\mathbf A$ en un punto fijo y cómo cambia porque la carga se mueve a otro punto. Igualando,

$$
m\ddot x=q\left(-\frac{\partial\phi}{\partial x}-\frac{\partial A_x}{\partial t}\right)+q\left(\mathbf v\cdot\frac{\partial\mathbf A}{\partial x}-\mathbf v\cdot\nabla A_x\right)=qE_x+q\,(\mathbf v\times\mathbf B)_x ,
$$

donde el último paso es la identidad $(\mathbf v\times(\nabla\times\mathbf A))_x=\mathbf v\cdot\frac{\partial\mathbf A}{\partial x}-(\mathbf v\cdot\nabla)A_x$ (escríbela para ver que los dos lados tienen los mismos cuatro
términos). Las otras componentes son iguales. SymPy lo comprueba con $\phi$ y $\mathbf A$ **cualesquiera**: la derivada total se arma a mano con la regla de la cadena.

```{code-cell}
import sympy as sp
t, q, m = sp.symbols("t q m")
X, V, Ac = sp.symbols("x y z"), sp.symbols("v_x v_y v_z"), sp.symbols("a_x a_y a_z")
phi = sp.Function("phi")(*X, t)
A = [sp.Function(f"A_{c}")(*X, t) for c in "xyz"]
L = m / 2 * sum(v**2 for v in V) - q * phi + q * sum(v * a for v, a in zip(V, A))

def d_dt(F):
    """Derivada total en el tiempo a lo largo del movimiento (regla de la cadena)."""
    return F.diff(t) + sum(F.diff(xi) * vi for xi, vi in zip(X, V)) + sum(F.diff(vi) * ai for vi, ai in zip(V, Ac))

euler_lagrange = [d_dt(L.diff(v)) - L.diff(x) for x, v in zip(X, V)]
E = [-phi.diff(x) - a.diff(t) for x, a in zip(X, A)]
B = [A[2].diff(X[1]) - A[1].diff(X[2]), A[0].diff(X[2]) - A[2].diff(X[0]), A[1].diff(X[0]) - A[0].diff(X[1])]
vxB = [V[1] * B[2] - V[2] * B[1], V[2] * B[0] - V[0] * B[2], V[0] * B[1] - V[1] * B[0]]
print("Euler-Lagrange − (m a − q(E + v×B)) =", [sp.simplify(euler_lagrange[i] - (m * Ac[i] - q * (E[i] + vxB[i]))) for i in range(3)])
```

> 🔗 **Conexión con Electricidad y Magnetismo.** La fuerza de Lorentz de la [U07 de E&M](../em/u07-campo-magnetico-lorentz.ipynb) y el potencial vectorial de la
> [U08 de E&M](../em/u08-biot-savart-ampere.ipynb) se juntan aquí en una sola función. Allá $\mathbf A$ parecía un truco de cálculo (y era 🔵); aquí es inevitable: la fuerza
> magnética no se puede escribir con $\mathbf B$ dentro de un lagrangiano, solo con $\mathbf A$. La carga atada a un resorte en un campo magnético de la sección 6 de la U07
> es la simulación de abajo.

## 4. Momento canónico y momento cinético · 🟢 NÚCLEO

El momento generalizado de $x$ es $p_x=m\dot x+qA_x$. En vectores,

$$
\mathbf p=m\mathbf v+q\mathbf A\qquad(\text{canónico}),\qquad m\mathbf v\qquad(\text{cinético}).
$$

Cuando una coordenada es cíclica, lo que se conserva es el **canónico**. En un campo uniforme $B\hat{\mathbf z}$ con el gauge simétrico, en cilíndricas
$\mathbf v\cdot\mathbf A=\frac B2(x\dot y-y\dot x)=\frac B2r^2\dot\varphi$, así que

$$
L=\tfrac12m\left(\dot r^2+r^2\dot\varphi^2+\dot z^2\right)+\tfrac12qBr^2\dot\varphi .
$$

$\varphi$ es cíclica y se conserva $p_\varphi=mr^2\dot\varphi+\frac12qBr^2$, que **no** es el momento angular $mr^2\dot\varphi$. La ecuación de $r$, $m\ddot r=mr\dot\varphi^2+qBr\dot\varphi$, tiene órbitas circulares
centradas en el origen con $\dot\varphi=-\frac{qB}m=-\omega_c$: el movimiento de ciclotrón (en sentido horario si $q>0$).

**Cambio de gauge.** Si $\mathbf A\to\mathbf A+\nabla\chi$ y $\phi\to\phi-\frac{\partial\chi}{\partial t}$, los campos no cambian y el lagrangiano cambia en
$q\left(\mathbf v\cdot\nabla\chi+\frac{\partial\chi}{\partial t}\right)=q\frac{d\chi}{dt}$, una **derivada total**, que no altera las ecuaciones de movimiento ([U06](u06-simetrias-noether.ipynb)). Pero $\mathbf p$ sí cambia, en $q\nabla\chi$: el
momento canónico depende del gauge, y por eso qué coordenada es cíclica también. Con el gauge de Landau, $\mathbf A=(0,Bx,0)$, la cíclica es $y$ (ejercicio 3).

## 5. Simulación: una carga atada a un resorte en un campo magnético · 🟢 NÚCLEO

Una carga $q>0$ de masa $m$ atada al origen por un resorte de frecuencia $\omega_0$, en el plano, con $\mathbf B=B\hat{\mathbf z}$ uniforme. En cilíndricas, el lagrangiano de la sección
4 más $-\frac12m\omega_0^2r^2$: $\varphi$ sigue siendo cíclica. A la derecha, el momento canónico $p_\varphi$ (constante) y el angular $mr^2\dot\varphi$ (que cambia), en unidades
de $mr_0^2\omega_0$, con $r_0$ la distancia inicial. La carga empieza en $(r_0,0)$ con la velocidad que elijas.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

def dibujar_carga(wc=1.0, vx0=0.0, vy0=0.5):
    f = lambda t, s: [s[2], s[3], -s[0] + wc * s[3], -s[1] - wc * s[2]]
    sol = solve_ivp(f, (0, 30), [1.0, 0.0, vx0, vy0], max_step=0.01, rtol=1e-10, atol=1e-10)
    x, y, vx, vy = sol.y
    Lmec = x * vy - y * vx
    p_phi = Lmec + 0.5 * wc * (x**2 + y**2)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1, 1.4]})
    a1.plot(x, y, "C0", lw=0.9); a1.plot(1, 0, "o", color="C3", ms=7, label="inicio")
    a1.plot(0, 0, "k+", ms=10, mew=2, label="origen (resorte)")
    R = 1.08 * np.max(np.hypot(x, y))
    a1.set_xlim(-R, R); a1.set_ylim(-R, R); a1.set_aspect("equal"); a1.grid(alpha=0.3)
    a1.set_xlabel("x / r₀"); a1.set_ylabel("y / r₀"); a1.legend(fontsize=8, loc="upper right")
    wp, wm = -wc / 2 + np.sqrt(1 + wc**2 / 4), -wc / 2 - np.sqrt(1 + wc**2 / 4)
    a1.set_title(f"ω_c/ω₀ = {wc:.2f}: modos circulares ω₊ = {wp:.2f} ω₀ y ω₋ = {wm:.2f} ω₀", fontsize=10)
    a2.plot(sol.t, p_phi, "C2", lw=2.2, label="p_φ = m r² φ̇ + ½ q B r²  (canónico: constante)")
    a2.plot(sol.t, Lmec, "C1", lw=1.4, label="m r² φ̇  (momento angular: cambia)")
    a2.axhline(0, color="k", lw=0.8)
    a2.set_xlabel("t · ω₀"); a2.set_ylabel("momento / (m r₀² ω₀)"); a2.legend(fontsize=8, loc="upper right")
    lo, hi = min(p_phi.min(), Lmec.min()), max(p_phi.max(), Lmec.max())
    a2.set_ylim(lo - 0.15 * (hi - lo + 0.1), hi + 0.45 * (hi - lo + 0.1))
    a2.set_title("lo que se conserva es el momento canónico", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_carga()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_carga, wc=FloatSlider(min=0, max=4, step=0.05, value=1, description="ω_c / ω₀"),
         vx0=FloatSlider(min=-1.5, max=1.5, step=0.05, value=0, description="v_x(0)"),
         vy0=FloatSlider(min=-1.5, max=1.5, step=0.05, value=0.5, description="v_y(0)"));
```

**Para explorar:**

1. Con $\omega_c=0$ las dos curvas coinciden: sin campo, el momento canónico es el angular, y la órbita es una elipse.
2. Con $\omega_c=1$, $v_x(0)=0.5$ y $v_y(0)=0$, la carga sale radialmente sin momento angular, pero $p_\varphi=\frac12\omega_c$: el campo la obliga a girar.
3. Pon $v_y(0)=\omega_+$ (con $\omega_c=1$, $\omega_+=0.62\,\omega_0$): la carga recorre un círculo en el modo lento, y $m r^2\dot\varphi$ también queda constante. Los dos
   modos son los $\omega_\pm=-\frac{\omega_c}2\pm\sqrt{\omega_0^2+\frac{\omega_c^2}4}$ de la U07 de E&M (ejercicio 10): $\omega_+>0$ gira en sentido antihorario y $\omega_-<0$, en sentido horario.
4. Con $\omega_c=4$ el campo domina: la carga describe círculos pequeños de ciclotrón mientras su centro gira despacio (el modo $\omega_+$, el de **magnetrón**).

## 6. Fuerzas impulsivas · 🟢 NÚCLEO

Un martillazo, un choque, una patada: fuerzas enormes que actúan un tiempo $\tau$ muy corto. Integrando las ecuaciones de Lagrange de $t$ a $t+\tau$,

$$
\Delta\!\left(\frac{\partial L}{\partial\dot q_j}\right)=\int_t^{t+\tau}\frac{\partial L}{\partial q_j}\,dt+\int_t^{t+\tau}Q_j\,dt .
$$

Cuando $\tau\to0$, la primera integral se anula (su integrando es finito: depende de posiciones y velocidades, que no se disparan), las posiciones no
alcanzan a cambiar, y solo queda el **impulso generalizado**:

$$
\boxed{\ \Delta p_j=\hat P_j,\qquad\hat P_j=\sum_i\hat{\mathbf J}_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}\ }
$$

donde $\hat{\mathbf J}_i=\int\mathbf F_i\,dt$ es el impulso sobre la partícula $i$. Si $T=\frac12\dot{\mathbf q}^TM(q)\dot{\mathbf q}$, esto es un sistema lineal: $M\,\Delta\dot{\mathbf q}=\hat{\mathbf P}$, con $M$ evaluada en la
configuración del golpe.

### Ejemplo 1 (una varilla libre golpeada en un extremo)

Una varilla de masa $m$ y longitud $\ell$ está en reposo sobre una mesa lisa, a lo largo del eje $x$. Se golpea un extremo con un impulso $\hat J$ en dirección $y$.
Coordenadas: el centro $(x,y)$ y el ángulo $\theta$. El extremo golpeado está en $\left(x+\frac\ell2\cos\theta,\ y+\frac\ell2\sin\theta\right)$; en $\theta=0$, $\frac{\partial\mathbf r}{\partial y}=(0,1)$ y $\frac{\partial\mathbf r}{\partial\theta}=\left(0,\frac\ell2\right)$, así que
$\hat P_y=\hat J$ y $\hat P_\theta=\frac{\hat J\ell}2$. Con $T=\frac12m(\dot x^2+\dot y^2)+\frac12\frac{m\ell^2}{12}\dot\theta^2$:

$$
m\dot y=\hat J,\qquad\frac{m\ell^2}{12}\dot\theta=\frac{\hat J\ell}2\qquad\Longrightarrow\qquad\dot y=\frac{\hat J}m,\quad\dot\theta=\frac{6\hat J}{m\ell}.
$$

Un punto a distancia $s$ del centro se mueve con $\dot y+s\dot\theta$, que se anula en $s=-\frac\ell6$: el punto a $\frac23\ell$ del extremo golpeado **no se mueve** justo después del golpe. Es el
**centro de percusión**: si ahí estuvieran tus manos, no sentirías el golpe (ejercicio 9).

### Ejemplo 2 (péndulo doble golpeado abajo)

Un péndulo doble con masas y longitudes iguales cuelga en reposo y la masa de abajo recibe un impulso horizontal $\hat J$. En $\theta_1=\theta_2=0$, la masa 2 se mueve en
$x$ con $\ell\dot\theta_1+\ell\dot\theta_2$, así que $\hat P_1=\hat P_2=\hat J\ell$. La matriz de masas es la del ejercicio 10 de la U03:

$$
m\ell^2\begin{pmatrix}2&1\\1&1\end{pmatrix}\begin{pmatrix}\dot\theta_1\\\dot\theta_2\end{pmatrix}=\hat J\ell\begin{pmatrix}1\\1\end{pmatrix}\qquad\Longrightarrow\qquad\dot\theta_1=0,\quad\dot\theta_2=\frac{\hat J}{m\ell}.
$$

La varilla de arriba **no se entera** del golpe: arranca quieta y solo se mueve después, cuando la tensión de abajo deja de ser vertical.

## 7. El lagrangiano relativista · 🔵 PROFUNDIZACIÓN

A velocidades cercanas a la de la luz, el término cinético cambia y el de interacción no:

$$
L=-mc^2\sqrt{1-\frac{v^2}{c^2}}-q\phi+q\,\mathbf v\cdot\mathbf A .
$$

Para $v\ll c$, $-mc^2\sqrt{1-v^2/c^2}\approx-mc^2+\frac12mv^2$, y la constante no afecta las ecuaciones. El momento canónico es $\mathbf p=\gamma m\mathbf v+q\mathbf A$, con $\gamma=(1-v^2/c^2)^{-1/2}$, y las ecuaciones de Lagrange dan
$\frac{d}{dt}(\gamma m\mathbf v)=q(\mathbf E+\mathbf v\times\mathbf B)$, la forma que se usa en los aceleradores. Que la parte de interacción no cambie es una pista de que $(\phi/c,\mathbf A)$ forman un cuadrivector
y de que $q(\phi-\mathbf v\cdot\mathbf A)\,dt$ es un invariante.

## Ejercicios

**1 ★.** Una carga en un campo eléctrico uniforme $E\hat{\mathbf x}$. Escribe $L$ con $\phi=-Ex$ y obtén las ecuaciones de movimiento. ¿Qué coordenadas son cíclicas?

<details>
<summary>Solución completa</summary>

$L=\frac12m(\dot x^2+\dot y^2+\dot z^2)+qEx$: $m\ddot x=qE$, $m\ddot y=m\ddot z=0$. Son cíclicas $y$ y $z$: se conservan $m\dot y$ y $m\dot z$.

</details>

**2 ★ ⏭️** *(es el ejercicio L1 de la nivelación).* Comprueba que $\mathbf A=\frac B2(-y,x,0)$ y $\mathbf A'=(0,Bx,0)$ dan el mismo $\mathbf B$ y que difieren en $\nabla\left(\frac B2xy\right)$.

<details>
<summary>Solución completa</summary>

Los dos rotacionales dan $(0,0,B)$, y $\nabla\left(\frac B2xy\right)=\frac B2(y,x,0)$, que sumado a $\mathbf A$ da $(0,Bx,0)$.

</details>

**3 ★★.** **Gauge de Landau.** Con $\mathbf A=(0,Bx,0)$ escribe $L$ en el plano. (a) ¿Qué coordenada es cíclica y qué se conserva? (b) Muestra que esa cantidad, dividida
por $qB$, es la coordenada $x$ del centro de la órbita circular.

<details>
<summary>Pista 1</summary>

En la órbita de ciclotrón, la velocidad $\dot y$ es proporcional a la distancia horizontal al centro: $m\dot y=-qB(x-X)$.

</details>

<details>
<summary>Solución completa</summary>

$L=\frac12m(\dot x^2+\dot y^2)+qBx\dot y$. (a) $y$ es cíclica: $p_y=m\dot y+qBx$ se conserva. (b) La ecuación de $x$ es $m\ddot x=qB\dot y$; con $m\dot y=-qB(x-X)$ (componente $y$ de la fuerza de
Lorentz integrada), $p_y=-qB(x-X)+qBx=qBX$. Así que $X=\frac{p_y}{qB}$: en este gauge, el momento conservado dice **dónde** está el centro de la órbita.

</details>

**4 ★★.** Con el lagrangiano en cilíndricas de la sección 4, muestra que además de $\dot\varphi=-\omega_c$ no hay otras órbitas circulares centradas en el origen con $\dot\varphi\neq0$, y que
la frecuencia no depende del radio.

<details>
<summary>Solución completa</summary>

Con $r$ constante y no nula, la ecuación de $r$ da $0=mr\dot\varphi^2+qBr\dot\varphi=r\dot\varphi\,(m\dot\varphi+qB)$, así que $\dot\varphi=0$ o $\dot\varphi=-\frac{qB}m$. La frecuencia $\frac{qB}m$ no depende de $r$: por eso funciona el ciclotrón,
que acelera partículas con un voltaje de frecuencia fija.

</details>

**5 ★★.** Muestra que con $\mathbf A'=\mathbf A+\nabla\chi$ y $\phi'=\phi-\frac{\partial\chi}{\partial t}$ el lagrangiano cambia en $q\frac{d\chi}{dt}$, y que el momento canónico cambia en $q\nabla\chi$.

<details>
<summary>Solución completa</summary>

$L'-L=-q(\phi'-\phi)+q\mathbf v\cdot(\mathbf A'-\mathbf A)=q\frac{\partial\chi}{\partial t}+q\mathbf v\cdot\nabla\chi=q\frac{d\chi}{dt}$, por la regla de la cadena con $\chi(\mathbf r(t),t)$. Y $\mathbf p'=m\mathbf v+q\mathbf A'=\mathbf p+q\nabla\chi$.

</details>

**6 ★★.** **Campos cruzados.** $\mathbf E=E\hat{\mathbf y}$ y $\mathbf B=B\hat{\mathbf z}$. Con $\phi=-Ey$ y $\mathbf A=(-By,0,0)$: (a) comprueba que dan esos campos; (b) escribe $L$ y halla la cantidad
conservada; (c) muestra que la velocidad media en $x$ es $\frac EB$ (la deriva de la [U07 de E&M](../em/u07-campo-magnetico-lorentz.ipynb)).

<details>
<summary>Pista 1</summary>

Para (c): de la cantidad conservada, $\dot x$ es una función lineal de $y$; métela en la ecuación de $y$, que queda como un oscilador armónico con un término constante.

</details>

<details>
<summary>Solución completa</summary>

(a) $\nabla\times\mathbf A=(0,0,-\partial_y(-By))=(0,0,B)$ y $-\nabla\phi=(0,E,0)$. (b) $L=\frac12m(\dot x^2+\dot y^2)-qBy\dot x+qEy$; $x$ es cíclica, $p_x=m\dot x-qBy$. (c) Con
$\dot x=\frac{p_x+qBy}m$, la ecuación de $y$, $m\ddot y=-qB\dot x+qE$, queda $\ddot y=-\omega_c^2\left(y-y_0\right)$ con $y_0=\frac{mE}{qB^2}-\frac{p_x}{qB}$: oscila alrededor de $y_0$. En promedio $y=y_0$, así que
$\langle\dot x\rangle=\frac{p_x+qBy_0}m=\frac EB$.

</details>

**7 ★★.** En el ejemplo 1, ¿con qué velocidad sale el extremo **no** golpeado? ¿Y qué energía cinética recibe la varilla, comparada con la de una partícula de masa $m$ que
recibiera el mismo impulso?

<details>
<summary>Solución completa</summary>

$\dot y-\frac\ell2\dot\theta=\frac{\hat J}m-\frac{3\hat J}m=-\frac{2\hat J}m$: hacia atrás, al doble de la rapidez del centro. $T=\frac{\hat J^2}{2m}+\frac12\frac{m\ell^2}{12}\frac{36\hat J^2}{m^2\ell^2}=\frac{\hat J^2}{2m}+\frac{3\hat J^2}{2m}=4\cdot\frac{\hat J^2}{2m}$: cuatro veces
más, porque golpear el extremo también la pone a girar.

</details>

**8 ★★.** El péndulo doble del ejemplo 2 recibe ahora el impulso horizontal $\hat J$ en la masa de **arriba**. Halla $\dot\theta_1$ y $\dot\theta_2$ justo después.

<details>
<summary>Solución completa</summary>

Ahora $\hat P_1=\hat J\ell$ y $\hat P_2=0$ (la masa 1 no depende de $\theta_2$). $2\dot\theta_1+\dot\theta_2=\frac{\hat J}{m\ell}$ y $\dot\theta_1+\dot\theta_2=0$: $\dot\theta_1=\frac{\hat J}{m\ell}$, $\dot\theta_2=-\frac{\hat J}{m\ell}$. La masa de abajo arranca en reposo
($\ell\dot\theta_1+\ell\dot\theta_2=0$): la varilla de abajo gira hacia atrás para quedarse donde estaba.

</details>

**9 ★★★.** **El punto dulce del bate.** Una varilla de longitud $\ell$ gira alrededor de un pivote fijo en un extremo (tus manos). Se golpea perpendicularmente a una distancia $s$
del pivote. Con las coordenadas del centro y el ángulo, y la ligadura de pivote fijo impuesta con multiplicadores **impulsivos**, halla el impulso de reacción del
pivote y muestra que se anula si $s=\frac23\ell$.

<details>
<summary>Pista 1</summary>

Con un solo grado de libertad: $\frac{m\ell^2}3\dot\theta=\hat Js$ (alrededor del pivote). La velocidad del centro es $\frac\ell2\dot\theta$, y el momento lineal total, $m\frac\ell2\dot\theta$, lo dan el golpe y la
reacción juntos.

</details>

<details>
<summary>Solución completa</summary>

$\dot\theta=\frac{3\hat Js}{m\ell^2}$, así que $m\frac\ell2\dot\theta=\frac{3\hat Js}{2\ell}$. La reacción del pivote es $\hat R=\frac{3\hat Js}{2\ell}-\hat J=\hat J\left(\frac{3s}{2\ell}-1\right)$, que se anula en $s=\frac23\ell$: el centro de percusión
del ejemplo 1, visto desde el otro extremo. Con multiplicadores, $\hat R$ es el $\hat\lambda$ de la ligadura "el extremo no se mueve".

</details>

**10 ★★★.** Para la carga con resorte en un campo magnético (sección 5), busca soluciones circulares $r=r_c$, $\dot\varphi=\Omega$ constantes de la ecuación de $r$ y muestra que
$\Omega=-\frac{\omega_c}2\pm\sqrt{\omega_0^2+\frac{\omega_c^2}4}$. Compara con la sección 6 de la [U07 de E&M](../em/u07-campo-magnetico-lorentz.ipynb).

<details>
<summary>Solución completa</summary>

La ecuación de $r$ es $m\ddot r=mr\dot\varphi^2+qBr\dot\varphi-m\omega_0^2r$. Con $r$ constante: $\Omega^2+\omega_c\Omega-\omega_0^2=0$, así que $\Omega=-\frac{\omega_c}2\pm\sqrt{\omega_0^2+\frac{\omega_c^2}4}$. Son los $\omega_\pm$ de la U07 de E&M, que allá salieron con la variable compleja
$x+iy$: $\omega_+>0$ es el modo lento, que gira en sentido antihorario, y $\omega_-<0$ el rápido, en sentido horario. Aquí salieron de una sola ecuación, la de $r$,
porque $\varphi$ es cíclica.

</details>

## Errores comunes

- **Poner $\mathbf B$ en el lagrangiano.** El término es $q\mathbf v\cdot\mathbf A$; no existe una forma de escribir la fuerza magnética con $\mathbf B$ dentro de $L$.
- **Confundir $\mathbf p$ con $m\mathbf v$.** En un campo magnético, el momento conjugado de una coordenada cíclica es el canónico, $m\mathbf v+q\mathbf A$. El que se conserva
  cuando $\varphi$ es cíclica no es el momento angular.
- **Olvidar la parte convectiva en $\frac{d\mathbf A}{dt}$.** $\frac{dA_x}{dt}=\frac{\partial A_x}{\partial t}+\mathbf v\cdot\nabla A_x$: aunque el campo sea estático, la carga lo ve cambiar porque se mueve.
- **En un golpe, dejar que cambien las posiciones o contar las fuerzas finitas.** Durante el impulso la configuración es la de antes; el peso y los resortes no
  aportan impulso.
- **Usar la $M$ equivocada.** La matriz de masas se evalúa en la configuración en que ocurre el golpe.

## Quiz

```{quiz} U05 · Lagrangiano electromagnético y fuerzas impulsivas
? El lagrangiano de una carga en campos $\mathbf E$ y $\mathbf B$ es
- [x] $\frac12mv^2-q\phi+q\mathbf v\cdot\mathbf A$
- [ ] $\frac12mv^2-q\phi+q\mathbf v\cdot\mathbf B$ :: $\mathbf B$ no entra directamente; entra $\mathbf A$, con $\mathbf B=\nabla\times\mathbf A$.
- [ ] $\frac12mv^2+q\phi-q\mathbf v\cdot\mathbf A$ :: Ese es $T+U$; el lagrangiano es $T-U$ con $U=q\phi-q\mathbf v\cdot\mathbf A$.
> El potencial generalizado es $U=q\phi-q\mathbf v\cdot\mathbf A$.

? El momento conjugado de $x$ para una carga en un campo magnético es
- [x] $m\dot x+qA_x$
- [ ] $m\dot x$ :: Ese es el cinético; el canónico incluye $qA_x$.
- [ ] $m\dot x+qB_x$ :: Revisa: $\partial(q\mathbf v\cdot\mathbf A)/\partial\dot x=qA_x$.
> $p_x=\partial L/\partial\dot x$.

? Un electrón ($q/m=1.76\times10^{11}$ C/kg en valor absoluto) en un campo de $0.01$ T. ¿Cuál es su frecuencia angular de ciclotrón, en unidades de $10^9$ rad/s?
= 1.76 ~ 0.02
> $\omega_c=\frac{|q|B}m=1.76\times10^{11}\cdot0.01=1.76\times10^9$ rad/s.

? Si se cambia $\mathbf A\to\mathbf A+\nabla\chi$ (con $\chi$ independiente del tiempo), el lagrangiano
- [x] cambia en una derivada total, $q\,d\chi/dt$, y las ecuaciones no cambian
- [ ] no cambia :: Sí cambia, en $q\mathbf v\cdot\nabla\chi$.
- [ ] cambia y las ecuaciones también :: Una derivada total no altera las ecuaciones de Euler-Lagrange.
> Es la invariancia gauge del lagrangiano, que se estudia en la U06.

? En una fuerza impulsiva, durante el golpe
- [x] las posiciones no cambian y los momentos saltan en el impulso generalizado
- [ ] las velocidades no cambian :: Las velocidades son justo lo que cambia.
- [ ] el peso aporta un impulso grande :: Una fuerza finita en un tiempo $\tau\to0$ no aporta impulso.
> $\Delta p_j=\hat P_j$.

? Una varilla libre de longitud $\ell=0.9$ m se golpea perpendicularmente en un extremo. ¿A qué distancia de ese extremo, en m, está el punto que queda quieto justo después?
= 0.6 ~ 0.01
> Es el centro de percusión: $\frac23\ell$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Lagrangiano de una carga</summary>

$L=\frac12mv^2-q\phi+q\mathbf v\cdot\mathbf A$, con $\mathbf B=\nabla\times\mathbf A$ y $\mathbf E=-\nabla\phi-\partial_t\mathbf A$. Da $m\ddot{\mathbf r}=q(\mathbf E+\mathbf v\times\mathbf B)$, usando $\frac{dA_x}{dt}=\partial_tA_x+\mathbf v\cdot\nabla A_x$.

</details>

<details>
<summary>🃏 Potencial generalizado</summary>

$Q_j=-\frac{\partial U}{\partial q_j}+\frac d{dt}\frac{\partial U}{\partial\dot q_j}$; entonces $L=T-U$. Lorentz: $U=q\phi-q\mathbf v\cdot\mathbf A$. La fricción no tiene $U$.

</details>

<details>
<summary>🃏 Momento canónico</summary>

$\mathbf p=m\mathbf v+q\mathbf A$. Campo uniforme, gauge simétrico: $p_\varphi=mr^2\dot\varphi+\frac12qBr^2$ se conserva. Gauge de Landau: $p_y=m\dot y+qBx=qX$ (centro de la órbita).

</details>

<details>
<summary>🃏 Gauge</summary>

$\mathbf A\to\mathbf A+\nabla\chi$, $\phi\to\phi-\partial_t\chi$: mismos campos, $L\to L+q\frac{d\chi}{dt}$, mismas ecuaciones, $\mathbf p\to\mathbf p+q\nabla\chi$.

</details>

<details>
<summary>🃏 Impulsos</summary>

$\Delta p_j=\hat P_j=\sum\hat{\mathbf J}_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}$, posiciones fijas; con $T=\frac12\dot q^TM\dot q$: $M\Delta\dot q=\hat P$. Varilla libre golpeada en un extremo: punto quieto a $\frac23\ell$ del golpe.

</details>

## Para leer más

- **Goldstein** (en el Drive): el primer capítulo, en la sección de **potenciales dependientes de la velocidad** (con el lagrangiano de una carga), y el
  capítulo de relatividad para el lagrangiano relativista.
- **Kleppner-Kolenkow**: el capítulo de cuerpo rígido, en los problemas del **centro de percusión** (con Newton, para comparar con los ejemplos 1 y 2).
- **Alonso-Finn**: el movimiento de cargas en campos magnéticos, para el ciclotrón y el magnetrón.
- Lecturas estándar que no tienes: Hand y Finch, el capítulo de lagrangianos, que trata con cuidado el momento canónico de una carga; Marion y Thornton,
  la sección de las ecuaciones de Lagrange con fuerzas impulsivas.
