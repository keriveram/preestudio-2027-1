# U16 · Ángulos de Euler, trompo simétrico y giroscopio

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U15](u15-cuerpo-rigido.ipynb) (tensor de inercia, ejes principales, ecuaciones de Euler), [U06](u06-simetrias-noether.ipynb) (coordenadas cíclicas),
[U11](u11-fuerza-central.ipynb) (el potencial efectivo, que aquí se usa otra vez) y las matrices de rotación de Álgebra Lineal.
**Al terminar podrás:** describir la orientación de un cuerpo con los tres ángulos de Euler, expresar $\boldsymbol\omega$ en función de ellos, escribir el lagrangiano del trompo simétrico con un punto fijo, hallar sus tres cantidades conservadas,
reducirlo a un problema unidimensional en $\theta$ (nutación), calcular la precesión estacionaria y la del giroscopio, y explicar por qué un trompo rápido "se duerme".

## Convenciones de esta unidad (léelas primero)

Los ángulos de Euler tienen **muchas** convenciones y de ellas depende cada signo. Esta unidad usa la **convención $z\!-\!x\!-\!z$** (la de Goldstein, Landau y Marion); si otro libro usa $z\!-\!y\!-\!z$ o ángulos de navegación (alabeo, cabeceo y guiñada), los resultados serán equivalentes pero no idénticos.

| Elemento | Definición |
|---|---|
| Ejes del espacio | $(\hat{\mathbf X},\hat{\mathbf Y},\hat{\mathbf Z})$, inerciales; $\hat{\mathbf Z}$ apunta **hacia arriba**. |
| Ejes del cuerpo | $(\hat{\mathbf e}_1,\hat{\mathbf e}_2,\hat{\mathbf e}_3)$, pegados al cuerpo, **principales** con origen en el punto fijo (o en el centro de masa). Trompo simétrico: $I_1=I_2$, y $\hat{\mathbf e}_3$ es el eje de simetría. |
| Matriz de orientación | $\mathbf r_S=R\,\mathbf r_{\rm cuerpo}$ con $R=R_Z(\phi)\,R_X(\theta)\,R_Z(\psi)$, donde $R_Z(\alpha)=\begin{pmatrix}\cos\alpha&-\sin\alpha&0\\\sin\alpha&\cos\alpha&0\\0&0&1\end{pmatrix}$ y $R_X(\alpha)=\begin{pmatrix}1&0&0\\0&\cos\alpha&-\sin\alpha\\0&\sin\alpha&\cos\alpha\end{pmatrix}$ son rotaciones **antihorarias** (activas). |
| Cómo se lee | Partiendo de los ejes del cuerpo alineados con los del espacio: **(1)** gira $\psi$ alrededor de $\hat{\mathbf Z}$ (= $\hat{\mathbf e}_3$); **(2)** gira $\theta$ alrededor de $\hat{\mathbf X}$; **(3)** gira $\phi$ alrededor de $\hat{\mathbf Z}$ (rotaciones alrededor de ejes **fijos**, en ese orden). Es lo mismo que, con ejes que se arrastran: $\phi$ alrededor de $\hat{\mathbf Z}$, luego $\theta$ alrededor del nuevo eje $x$ (la *línea de nodos*), luego $\psi$ alrededor del nuevo eje $z$. |
| Significado | $\phi$ = **precesión** (giro del eje $\hat{\mathbf e}_3$ alrededor de $\hat{\mathbf Z}$), $\theta$ = **nutación** (ángulo entre $\hat{\mathbf Z}$ y $\hat{\mathbf e}_3$, de $0$ a $\pi$), $\psi$ = **espín** (giro propio alrededor de $\hat{\mathbf e}_3$). |
| Línea de nodos | $\hat{\mathbf N}=R_Z(\phi)\hat{\mathbf X}=(\cos\phi,\sin\phi,0)$, la intersección del plano $XY$ con el plano $e_1e_2$. |
| Rango | $\phi,\psi\in[0,2\pi)$, $\theta\in[0,\pi]$. Goldstein escribe la matriz *pasiva* (la traspuesta); los ángulos son los mismos. |

Con esta convención, $\hat{\mathbf e}_3$ visto desde el espacio es $\hat{\mathbf e}_3=(\sin\theta\sin\phi,\ -\sin\theta\cos\phi,\ \cos\theta)$ y el momento angular $L_Z$ vale $p_\phi$ (ver abajo). $\boldsymbol\omega$ siempre es la velocidad angular **del cuerpo respecto al espacio**, igual que en la [U15](u15-cuerpo-rigido.ipynb).

## La idea · Esencial

La [U15](u15-cuerpo-rigido.ipynb) dio $\boldsymbol\omega(t)$ en los ejes del cuerpo, pero eso **no dice cómo está orientado** el cuerpo: faltan tres coordenadas generalizadas, y de eso se trata esta unidad. Con ellas se escribe un lagrangiano y se aplica todo el aparato de las unidades anteriores:
al aparecer coordenadas **cíclicas** ($\phi$ y $\psi$), el movimiento de un trompo pesado se reduce a un problema **unidimensional** en $\theta$, como la fuerza central de la [U11](u11-fuerza-central.ipynb). Con ese problema se explica casi todo lo que hace un trompo:
¿por qué no se cae mientras gira? ¿por qué da vueltas lentas alrededor de la vertical (precesión)? ¿por qué cabecea un poco (nutación)? ¿y por qué, si gira rápido y está casi vertical, parece dormido? El mismo cálculo da la precesión de los equinoccios de la Tierra ($26\,000$ años) y el funcionamiento de los giroscopios.

## 1. Los ángulos de Euler y la velocidad angular · Esencial

La rotación total es el producto de tres rotaciones elementales, así que la velocidad angular es la **suma** de tres velocidades angulares, cada una alrededor de un eje distinto:

$$
\boldsymbol\omega=\dot\phi\,\hat{\mathbf Z}+\dot\theta\,\hat{\mathbf N}+\dot\psi\,\hat{\mathbf e}_3 .
$$

Los tres ejes ($\hat{\mathbf Z}$, la línea de nodos y $\hat{\mathbf e}_3$) **no** son perpendiculares entre sí; por eso hay que proyectarlos. En los ejes del cuerpo, $\hat{\mathbf Z}=(\sin\theta\sin\psi,\ \sin\theta\cos\psi,\ \cos\theta)$ y $\hat{\mathbf N}=(\cos\psi,-\sin\psi,0)$. Entonces

$$
\boxed{\ \begin{aligned}
\omega_1&=\dot\phi\sin\theta\sin\psi+\dot\theta\cos\psi\\
\omega_2&=\dot\phi\sin\theta\cos\psi-\dot\theta\sin\psi\\
\omega_3&=\dot\phi\cos\theta+\dot\psi
\end{aligned}\ }\qquad\text{(componentes en el cuerpo)}
$$

y en los ejes del espacio

$$
\omega_X=\dot\theta\cos\phi+\dot\psi\sin\theta\sin\phi,\qquad
\omega_Y=\dot\theta\sin\phi-\dot\psi\sin\theta\cos\phi,\qquad
\omega_Z=\dot\phi+\dot\psi\cos\theta .
$$

(SymPy comprueba las dos listas calculando $R^{T}\dot R$ y $\dot RR^{T}$, que son las matrices antisimétricas de $\boldsymbol\omega$ en cada base, ejercicio 2.) Una forma fácil de recordar el resultado: $\omega_3$ es el espín $\dot\psi$ más la parte de la precesión que gira en torno a $\hat{\mathbf e}_3$,
$\dot\phi\cos\theta$; y $\omega_1^2+\omega_2^2=\dot\theta^2+\dot\phi^2\sin^2\theta$ (los ejes $e_1,e_2$ solo "sienten" la nutación y la precesión).

**Cuando falla: el bloqueo de cardán (gimbal lock).** En $\theta=0$ (y $\theta=\pi$) $\omega_Z=\dot\phi+\dot\psi$: solo importa la **suma**, y $\phi$ y $\psi$ no se pueden separar. El determinante de la transformación $(\dot\phi,\dot\theta,\dot\psi)\mapsto\boldsymbol\omega$ es $\mp\sin\theta$ (ejercicio 3), que se anula ahí. Un trompo que pasa justo por la vertical no es raro (es el trompo "dormido"), así que hay que tener cuidado con las ecuaciones que dividen por $\sin\theta$, y por eso en robótica y aviación se prefieren los cuaterniones.

La siguiente figura dibuja los tres ejes del cuerpo (con un disco en el plano $e_1e_2$ y una marca en $\hat{\mathbf e}_1$ que muestra el espín), la línea de nodos y los ejes del espacio. Mueve los tres deslizadores y comprueba que $\phi$ lleva $\hat{\mathbf N}$ alrededor de $\hat{\mathbf Z}$, $\theta$ inclina $\hat{\mathbf e}_3$ alrededor de $\hat{\mathbf N}$ y $\psi$ gira el disco alrededor de $\hat{\mathbf e}_3$.

```{code-cell}
:tags: [hide-input]
def Rz(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])

def Rx(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[1.0, 0, 0], [0, c, -s], [0, s, c]])

def euler3d(phi=40, theta=50, psi=30, elev=22, azim=-55):
    f, t_, p = np.radians([phi, theta, psi])
    R = Rz(f) @ Rx(t_) @ Rz(p)                       # cuerpo -> espacio
    e1, e2, e3 = R[:, 0], R[:, 1], R[:, 2]
    N = np.array([np.cos(f), np.sin(f), 0.0])        # línea de nodos
    fig = plt.figure(figsize=(7.2, 6.4))
    ax = fig.add_subplot(111, projection="3d")
    for v, c, nom in ((np.eye(3)[0], "0.55", "X"), (np.eye(3)[1], "0.55", "Y"), (np.eye(3)[2], "0.55", "Z")):
        ax.plot([0, 1.35 * v[0]], [0, 1.35 * v[1]], [0, 1.35 * v[2]], color=c, lw=1.2, ls="--")
        ax.text(*(1.45 * v), nom, color="0.35", fontsize=11)
    for v, c, nom in ((e1, "C3", "e₁"), (e2, "C2", "e₂"), (e3, "C0", "e₃")):
        ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color=c, lw=3)
        ax.text(*(1.12 * v), nom, color=c, fontsize=12)
    ax.plot([-N[0], N[0]], [-N[1], N[1]], [0, 0], color="C1", lw=2, ls=":")
    ax.text(*(1.12 * N), "N (nodos)", color="C1", fontsize=9)
    a_ = np.linspace(0, 2 * np.pi, 120)
    disco = 0.6 * (np.outer(np.cos(a_), e1) + np.outer(np.sin(a_), e2))
    ax.plot(disco[:, 0], disco[:, 1], disco[:, 2], color="0.3", lw=1)
    ax.plot([0, 0.6 * e1[0]], [0, 0.6 * e1[1]], [0, 0.6 * e1[2]], color="C3", lw=1.2)
    # arcos: φ en el plano XY, θ entre Z y e3
    s_ = np.linspace(0, f, 40)
    ax.plot(0.35 * np.cos(s_), 0.35 * np.sin(s_), 0 * s_, color="C1", lw=2)
    ax.text(0.42 * np.cos(f / 2), 0.42 * np.sin(f / 2), 0, "φ", color="C1", fontsize=12)
    s_ = np.linspace(0, t_, 40)
    Zh = np.array([0, 0, 1.0])
    w_ = (e3 - np.cos(t_) * Zh) / max(np.sin(t_), 1e-9)          # perpendicular a Z en el plano (Z, e3)
    arc = 0.5 * (np.outer(np.cos(s_), Zh) + np.outer(np.sin(s_), w_))
    ax.plot(arc[:, 0], arc[:, 1], arc[:, 2], color="C0", lw=2)
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_zlim(-1.3, 1.3)
    ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1]); ax.set_zticks([-1, 0, 1])
    ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Z")
    ax.view_init(elev=elev, azim=azim)
    ax.set_title(f"φ = {phi:.0f}°,  θ = {theta:.0f}°,  ψ = {psi:.0f}°\ne₃ = ({e3[0]:.2f}, {e3[1]:.2f}, {e3[2]:.2f}) = (sinθ sinφ, −sinθ cosφ, cosθ)", fontsize=10)
    plt.tight_layout(); plt.show()

euler3d()
```

```{code-cell}
:tags: [interactivo]
interact(euler3d, phi=FloatSlider(min=0, max=360, step=5, value=40, description="φ"),
         theta=FloatSlider(min=0, max=180, step=5, value=50, description="θ"),
         psi=FloatSlider(min=0, max=360, step=5, value=30, description="ψ"),
         elev=fixed(22), azim=FloatSlider(min=-180, max=180, step=5, value=-55, description="vista"));
```

**Para explorar:**

1. Con $\theta=0$: $\hat{\mathbf e}_3=\hat{\mathbf Z}$ y cambiar $\phi$ o $\psi$ hace **lo mismo** (gira el disco alrededor de $Z$): es el bloqueo de cardán.
2. Con $\psi=0$, la marca roja $\hat{\mathbf e}_1$ coincide con la línea de nodos, tal como se definió $R$.
3. Con $\theta=90^\circ$, $\hat{\mathbf e}_3$ queda horizontal, en la dirección $(\sin\phi,-\cos\phi,0)$.

## 2. Lagrangiano del trompo simétrico · Esencial

Un **trompo simétrico pesado** es un cuerpo con $I_1=I_2$ y punto fijo $O$ (su punta apoyada), con el centro de masa en $\hat{\mathbf e}_3$ a una distancia $\ell$ de $O$ y la gravedad en $-\hat{\mathbf Z}$. Aquí $I_1$ e $I_3$ son los momentos principales **respecto a $O$** (Steiner: $I_1=I_1^{\rm cm}+M\ell^2$).
La energía cinética es solo rotacional, $T=\frac12I_1(\omega_1^2+\omega_2^2)+\frac12I_3\omega_3^2$, y con las fórmulas de la sección 1:

$$
T=\tfrac12I_1\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\tfrac12I_3\left(\dot\psi+\dot\phi\cos\theta\right)^2,\qquad V=Mg\ell\cos\theta,
$$

$$
\boxed{\ L=\tfrac12I_1\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\tfrac12I_3\left(\dot\psi+\dot\phi\cos\theta\right)^2-Mg\ell\cos\theta\ }
$$

(SymPy comprueba que $\frac12I_1(\omega_1^2+\omega_2^2)$ se reduce a la primera suma, ejercicio 4.) $L$ **no depende de $\phi$ ni de $\psi$**: ambas son cíclicas ([U06](u06-simetrias-noether.ipynb)), y por tanto sus momentos canónicos se conservan. Con $\omega_3=\dot\psi+\dot\phi\cos\theta$:

$$
p_\psi=I_3\,\omega_3,\qquad p_\phi=I_1\dot\phi\sin^2\theta+I_3\,\omega_3\cos\theta .
$$

Tienen un significado físico limpio (y SymPy confirma ambas identidades): $p_\psi=\mathbf L\cdot\hat{\mathbf e}_3$ y $p_\phi=L_Z$, porque el torque del peso es perpendicular a $\hat{\mathbf Z}$ (el peso y $\hat{\mathbf Z}$ son paralelos) y también a $\hat{\mathbf e}_3$ (el peso aplicado en un punto sobre $\hat{\mathbf e}_3$ da un torque $\perp\hat{\mathbf e}_3$). Además, $L$ no depende de $t$, así que $E$ se conserva:

$$
E=\tfrac12I_1\left(\dot\theta^2+\dot\phi^2\sin^2\theta\right)+\tfrac12I_3\,\omega_3^2+Mg\ell\cos\theta .
$$

**Tres cantidades conservadas ($p_\phi$, $p_\psi$, $E$) para tres grados de libertad**: el problema es integrable.

> **Conexión con las ecuaciones de Euler.** Las ecuaciones de Euler de la [U15](u15-cuerpo-rigido.ipynb) con el torque del peso, $\mathbf N=Mg\ell\,(\sin\theta\cos\psi,\,-\sin\theta\sin\psi,\,0)$ en los ejes del cuerpo, dan **las mismas** ecuaciones de movimiento. Se comprobó numéricamente integrando las de Lagrange y sustituyendo $\omega_i(t)$ en las de Euler: coinciden hasta $10^{-8}$.
> La ventaja del camino lagrangiano es que entrega **directamente** las integrales primeras.

## 3. Reducción a un problema en $\theta$ y nutación · Esencial

Se despejan las velocidades de $p_\phi$ y $p_\psi$ (constantes), en términos de $\theta$:

$$
\dot\phi=\frac{p_\phi-p_\psi\cos\theta}{I_1\sin^2\theta},\qquad
\dot\psi=\frac{p_\psi}{I_3}-\dot\phi\cos\theta .
$$

Se resta de $E$ la parte de espín ($E'=E-\frac{p_\psi^2}{2I_3}$, también constante) y queda una "energía" de una sola variable, igual que en la [U11](u11-fuerza-central.ipynb):

$$
E'=\tfrac12I_1\dot\theta^2+U_{\rm ef}(\theta),\qquad
\boxed{\ U_{\rm ef}(\theta)=\frac{\left(p_\phi-p_\psi\cos\theta\right)^2}{2I_1\sin^2\theta}+Mg\ell\cos\theta\ }
$$

($E'$ se verifica con SymPy, ejercicio 4.) El primer término crece sin límite cuando $\theta\to0$ o $\pi$ (salvo que $p_\phi=\pm p_\psi$), de modo que el eje del trompo no pasa por la vertical: $\theta$ oscila entre dos **puntos de retorno** $\theta_1<\theta_2$, donde $E'=U_{\rm ef}$. Ese vaivén es la **nutación**.
Con $u=\cos\theta$, $\alpha=2E'/I_1$, $\beta=2Mg\ell/I_1$, $b_\phi=p_\phi/I_1$, $b_\psi=p_\psi/I_1$:

$$
\dot u^2=f(u)=(1-u^2)(\alpha-\beta u)-(b_\phi-b_\psi u)^2 ,
$$

una **cúbica** en $u$ cuyas raíces entre $-1$ y $1$ son los puntos de retorno ($\cos\theta_{1}$, $\cos\theta_2$). Resolver la cuadratura da $\theta(t)$ con funciones elípticas; sin hacerlo, el comportamiento se lee en la forma de $\dot\phi=\frac{b_\phi-b_\psi u}{1-u^2}$. Sea $u^*=b_\phi/b_\psi$, el valor de $\cos\theta$ en que $\dot\phi$ cambia de signo:

| Posición de $u^*$ | Camino del eje $(\phi(t),\theta(t))$ |
|---|---|
| fuera del intervalo $[\cos\theta_2,\cos\theta_1]$ | **ondulado**: $\dot\phi$ nunca cambia de signo |
| en un extremo del intervalo (p. ej. soltar el trompo desde el reposo, $\dot\phi_0=0$) | con **cúspides**: $\dot\phi=0$ en el punto de retorno |
| dentro del intervalo | con **lazos**: $\dot\phi$ cambia de signo durante la nutación |

## 4. Simulación: nutación, cúspides y lazos · Esencial

La simulación integra las ecuaciones de Lagrange del trompo, con $\ddot\theta=\left[I_1\dot\phi^2\sin\theta\cos\theta-I_3\omega_3\dot\phi\sin\theta+Mg\ell\sin\theta\right]/I_1$ y $\dot\phi$ de la expresión de arriba (unidades en que $I_1=1$, $I_3=0.5$, $Mg\ell=1$). Parte de $\theta_0$ con $\dot\theta_0=0$ y la velocidad de precesión inicial $\dot\phi_0$ que escojas.
Panel izquierdo: el camino del eje en el plano $(\phi,\theta)$ (el eje $\theta$ crece hacia abajo: arriba es la vertical). Centro: $\theta(t)$ con los puntos de retorno obtenidos de las raíces de la **cúbica** (líneas punteadas). Derecha: $U_{\rm ef}(\theta)$ con la línea $E'$.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

I1, I3, MGL = 1.0, 0.5, 1.0

def trompo(w3=20.0, theta0=40.0, phid0=0.0, tmax=12.0):
    th0 = np.radians(theta0)
    p_psi = I3 * w3
    p_phi = I1 * phid0 * np.sin(th0) ** 2 + p_psi * np.cos(th0)
    def phid(th):
        return (p_phi - p_psi * np.cos(th)) / (I1 * np.sin(th) ** 2)
    def rhs(t, y):
        th, thd, ph = y
        pd = phid(th)
        om3 = p_psi / I3
        thdd = (I1 * pd**2 * np.sin(th) * np.cos(th) - I3 * om3 * pd * np.sin(th) + MGL * np.sin(th)) / I1
        return [thd, thdd, pd]
    sol = solve_ivp(rhs, [0, tmax], [th0, 0.0, 0.0], rtol=1e-11, atol=1e-13, dense_output=True)
    t = np.linspace(0, tmax, 4000)
    th, thd, ph = sol.sol(t)
    # integrales primeras: p_phi y E' (E' = ½I1 θ̇² + U_ef) deben quedar constantes
    Uef = lambda x: (p_phi - p_psi * np.cos(x)) ** 2 / (2 * I1 * np.sin(x) ** 2) + MGL * np.cos(x)
    Ep = Uef(th0)
    drift = np.ptp(0.5 * I1 * thd**2 + Uef(th)) / max(abs(Ep), 1e-9)
    # puntos de retorno desde la cúbica f(u) = (1-u²)(α-βu) - (bφ - bψ u)²
    alpha, beta = 2 * Ep / I1, 2 * MGL / I1
    bph, bps = p_phi / I1, p_psi / I1
    P = np.polysub(np.polymul([-1, 0, 1], [-beta, alpha]), np.polymul([-bps, bph], [-bps, bph]))
    r = np.roots(P)
    u_r = np.sort([x.real for x in r if abs(x.imag) < 1e-7 and -1 <= x.real <= 1])
    th_r = np.degrees(np.arccos(u_r))
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(14, 4.6), gridspec_kw={"width_ratios": [1.25, 1.1, 1]})
    a1.plot(np.degrees(ph), np.degrees(th), "C0", lw=1.4)
    a1.plot(0, theta0, "o", color="C3", ms=6, label="inicio")
    for x in th_r:
        a1.axhline(x, color="0.6", ls=":", lw=1)
    a1.invert_yaxis(); a1.set_xlabel("φ  (grados)"); a1.set_ylabel("θ  (grados)")
    a1.legend(fontsize=8, loc="lower right")
    th_star = np.degrees(np.arccos(np.clip(bph / bps, -1, 1)))           # ángulo donde φ̇ cambia de signo
    if min(abs(th_star - th_r.min()), abs(th_star - th_r.max())) < 1e-3:
        tipo = "cúspides"
    elif th_r.min() < th_star < th_r.max():
        tipo = "lazos"
    else:
        tipo = "ondulado"
    a1.set_title(f"camino del eje del trompo: {tipo}", fontsize=10)
    a2.plot(t, np.degrees(th), "C0", lw=1.4)
    for x in th_r:
        a2.axhline(x, color="C3", ls=":", lw=1)
    a2.set_xlabel("t"); a2.set_ylabel("θ  (grados)")
    a2.set_title("θ(t) y puntos de retorno (raíces de la cúbica):\n" + "  ·  ".join(f"{x:.2f}°" for x in th_r) + f"      (ω₃ = {w3:.0f})", fontsize=9)
    thg = np.radians(np.linspace(8, 172, 600))
    a3.plot(np.degrees(thg), Uef(thg), "C0", lw=1.6)
    a3.axhline(Ep, color="C3", lw=1.4, label="E′")
    a3.plot([theta0], [Ep], "o", color="C3", ms=6)
    umin = np.min(Uef(thg))
    ytop = umin + max(6.0, 3 * (Ep - umin))
    a3.set_ylim(umin - 0.5, ytop)
    dentro = np.degrees(thg)[Uef(thg) < ytop]
    a3.set_xlim(max(0, dentro.min() - 5), min(180, dentro.max() + 5))
    a3.set_xlabel("θ  (grados)"); a3.set_ylabel("U_ef(θ)")
    a3.legend(fontsize=8, loc="upper right")
    a3.set_title(f"potencial efectivo; deriva de E′ = {drift:.0e}", fontsize=10)
    plt.tight_layout(); plt.show()

trompo()
```

```{code-cell}
:tags: [interactivo]
interact(trompo, w3=FloatSlider(min=3, max=40, step=1, value=20, description="ω₃"),
         theta0=FloatSlider(min=10, max=80, step=1, value=40, description="θ₀"),
         phid0=FloatSlider(min=-3, max=2, step=0.05, value=0.0, description="φ̇₀"),
         tmax=FloatSlider(min=4, max=60, step=1, value=12, description="t máx"));
```

**Para explorar:**

1. Con $\omega_3=20$, $\theta_0=40^\circ$ y $\dot\phi_0=0$ el eje parte del reposo, **cae un poco** ($\theta$ crece de $40^\circ$ a $40.75^\circ$) y vuelve: cúspides. Mientras cae, el torque del peso hace girar $\mathbf L$ y el eje empieza a precesar: no cae porque el peso, en vez de inclinarlo, lo hace precesar.
2. Con $\dot\phi_0=-1$ o $0.5$: **lazos**. Con $\dot\phi_0=0.1$: **ondulado**. En $\dot\phi_0=0$ y en $\dot\phi_0=0.2$ hay **cúspides** (el extremo del intervalo en que $\dot\phi$ se anula es el punto de partida en el primer caso y el otro punto de retorno en el segundo). La frontera es exactamente $u^*=b_\phi/b_\psi$ frente al intervalo de la nutación, como dice la tabla.
3. Sube $\omega_3$: la amplitud de la nutación **disminuye** como $1/\omega_3^2$ (fórmula del ejercicio 8) y su frecuencia **aumenta**, $\approx I_3\omega_3/I_1$ (con $\omega_3=20$: $10$ rad/s; medido $9.85$). Es la imagen de un trompo rápido: casi sin cabeceo y con una precesión suave.
4. Con $\theta_0=10^\circ$ y $\dot\phi_0=0$: para $\omega_3=6$ el eje solo llega a $13^\circ$; para $\omega_3=3.5$ (por debajo del umbral $\omega_c=2\sqrt{I_1Mg\ell}/I_3=4$ del trompo dormido) **cae hasta $61^\circ$**, y con $\omega_3=3$ hasta $84^\circ$.
5. En el panel derecho, $E'$ corta a $U_{\rm ef}$ en los dos puntos de retorno; la línea no puede quedar por debajo del mínimo. Si $E'$ **toca** el mínimo, el movimiento es la precesión estacionaria de la próxima sección.

## 5. Precesión estacionaria, trompo rápido y giroscopio · Esencial

**Precesión estacionaria.** El caso sin nutación es $\theta=\theta_0$ constante con $\dot\phi$ y $\dot\psi$ constantes: el eje gira alrededor de la vertical a $\theta$ fijo. Con $\ddot\theta=0$ y $\theta\ne0$ en la ecuación de $\theta$ (usando $\omega_3=\dot\psi+\dot\phi\cos\theta$):

$$
\boxed{\ I_1\cos\theta\,\dot\phi^2-I_3\,\omega_3\,\dot\phi+Mg\ell=0\ }
$$

(SymPy lo comprueba, ejercicio 6.) Es una ecuación cuadrática en $\dot\phi$, con soluciones reales solo si $\omega_3^2\ge\frac{4I_1Mg\ell\cos\theta}{I_3^2}$: si el espín es lento no hay precesión estacionaria. Cuando existen, hay **dos** precesiones, una lenta y una rápida:

$$
\dot\phi_{\rm lenta}\approx\frac{Mg\ell}{I_3\,\omega_3},\qquad
\dot\phi_{\rm rápida}\approx\frac{I_3\,\omega_3}{I_1\cos\theta}\qquad(\omega_3\ \text{grande}).
$$

Con $\omega_3=20$ y $\theta=40^\circ$ (unidades de la simulación) la cuadrática da $0.1008$ y $12.95$ rad/s, frente a las aproximaciones $0.1$ y $13.05$; al partir de ellas la integración numérica mantiene $\theta=40^\circ$ constante hasta $10^{-10}$ rad. La precesión **lenta** es la que se ve en un trompo real; la rápida es otro movimiento.

**Giroscopio y la imagen vectorial.** Con espín rápido, $\mathbf L\approx I_3\omega_3\hat{\mathbf e}_3$ y el único torque es el del peso, $\mathbf N=\ell\,\hat{\mathbf e}_3\times(-Mg\hat{\mathbf Z})$, perpendicular a $\hat{\mathbf e}_3$ y a $\hat{\mathbf Z}$. Si el eje precesa con $\boldsymbol\Omega_p=\Omega_p\hat{\mathbf Z}$, entonces $\mathbf L$ gira con él y $\dot{\mathbf L}=\boldsymbol\Omega_p\times\mathbf L$. Igualando:

$$
\Omega_pI_3\omega_3\,\hat{\mathbf Z}\times\hat{\mathbf e}_3=Mg\ell\,\hat{\mathbf Z}\times\hat{\mathbf e}_3\ \Longrightarrow\ \Omega_p=\frac{Mg\ell}{I_3\omega_3}
$$

(de nuevo la precesión lenta, ahora **sin** lagrangiano). Dos rasgos que desconciertan: el eje **no se cae** hacia donde empuja la gravedad, sino que se mueve en la dirección del torque, perpendicular; y la precesión es **más lenta cuanto más rápido gira** el rotor ($\Omega_p\propto1/\omega_3$). Con $\theta=90^\circ$ ($\cos\theta=0$) la cuadrática se vuelve lineal y la fórmula $\Omega_p=\frac{Mg\ell}{I_3\omega_3}$ es **exacta**
(ejercicio 10: una rueda de bicicleta con eje horizontal). Se usa el mismo razonamiento en el giroscopio de navegación y en el compás giroscópico, que apunta al norte porque el torque lo obliga a precesar hasta alinear su eje con el eje de la Tierra.

**El trompo dormido.** Un trompo con $\theta=0$ exacto cumple $p_\phi=p_\psi$ y $E'=Mg\ell$, y la cúbica factoriza en $f(u)=(1-u)^2\left[\beta(1+u)-b_\psi^2\right]$. Cerca de la vertical ($u\to1$) el corchete vale $2\beta-b_\psi^2$: el movimiento vertical es **estable** si $b_\psi^2>2\beta$, es decir

$$
\boxed{\ \omega_3^2>\frac{4\,I_1\,Mg\ell}{I_3^2}\ }
$$

(ejercicio 7). Con una pequeña perturbación, un trompo por debajo de ese espín se cae y por encima "duerme" (queda casi vertical con $\theta$ pequeño). En la simulación de unidades con $\omega_c=4$: con $\omega_3=3.6$ el eje sale de $1.1^\circ$ a $52^\circ$; con $\omega_3=4.4$ no pasa de $2.7^\circ$. El rozamiento de la punta va frenando el espín; cuando baja del umbral, el trompo se despierta y comienza a bambolearse hasta caer.

La última simulación muestra las dos ramas de precesión estacionaria en función del espín. A la izquierda del umbral no existe ninguna.

```{code-cell}
:tags: [hide-input]
def ramas(theta=40.0, I3r=0.5, I1r=1.0, Mglr=1.0):
    th = np.radians(theta)
    wmin = 2 * np.sqrt(I1r * Mglr * np.cos(th)) / I3r
    w = np.linspace(wmin, 60, 800)
    a = I1r * np.cos(th)
    disc = (I3r * w) ** 2 - 4 * a * Mglr
    lenta = (I3r * w - np.sqrt(disc)) / (2 * a)
    rapida = (I3r * w + np.sqrt(disc)) / (2 * a)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6))
    wp = np.linspace(wmin, 60, 400)
    a1.plot(w, lenta, "C0", lw=2, label="precesión lenta (exacta)")
    a1.plot(wp, Mglr / (I3r * wp), "C0", ls=":", lw=1.3, label=r"$Mg\ell/(I_3\omega_3)$")
    a1.axvline(wmin, color="C3", lw=1.2, label=f"umbral ω₃ = {wmin:.2f}")
    a1.set_xlabel("espín ω₃"); a1.set_ylabel("φ̇ de la precesión lenta")
    a1.set_ylim(0, 1.2 * lenta.max()); a1.legend(fontsize=8)
    a1.set_title("la precesión lenta es más lenta cuanto más rápido gira", fontsize=10)
    a2.plot(w, rapida, "C1", lw=2, label="precesión rápida (exacta)")
    a2.plot(wp, I3r * wp / (I1r * np.cos(th)), "C1", ls=":", lw=1.3, label=r"$I_3\omega_3/(I_1\cos\theta)$")
    a2.axvline(wmin, color="C3", lw=1.2)
    a2.set_xlabel("espín ω₃"); a2.set_ylabel("φ̇ de la precesión rápida"); a2.legend(fontsize=8)
    a2.set_title(f"θ = {theta:.0f}°: las dos ramas se juntan en el umbral", fontsize=10)
    plt.tight_layout(); plt.show()

ramas()
```

```{code-cell}
:tags: [interactivo]
interact(ramas, theta=FloatSlider(min=5, max=85, step=5, value=40, description="θ"),
         I3r=FloatSlider(min=0.2, max=1.0, step=0.05, value=0.5, description="I₃"),
         I1r=fixed(1.0), Mglr=fixed(1.0));
```

**Para explorar:**

1. Aumenta $\theta$ hacia $85^\circ$: el umbral baja (la raíz tiene $\cos\theta$) y la rama lenta se acerca a $\frac{Mg\ell}{I_3\omega_3}$ incluso a espines pequeños; para $90^\circ$ es exacta.
2. Aumenta $I_3$ (un volante más "gordo"): para el mismo espín la precesión se vuelve más lenta; así funciona el volante de un giroscopio de estabilización.

> **Conexión con E&M.** Un momento magnético $\boldsymbol\mu=\gamma\mathbf L$ en un campo $\mathbf B$ obedece $\dot{\mathbf L}=\boldsymbol\mu\times\mathbf B$, la misma estructura que el trompo: precesa alrededor de $\mathbf B$ con la frecuencia de **Larmor** $\omega_L=\gamma B$ sin cambiar su ángulo (ver [E&M U07](../em/u07-campo-magnetico-lorentz.ipynb), torque sobre una espira). Es el mismo fenómeno que el $\Omega_p$ del giroscopio, con el momento magnético en el papel del peso.

## 6. Precesión de los equinoccios · Para profundizar

La Tierra es un trompo achatado: su bulto ecuatorial ($\frac{I_3-I_1}{I_3}=0.003273$) está inclinado $\epsilon=23.44^\circ$ respecto a la eclíptica, y el Sol y la Luna ejercen sobre él un torque que trata de enderezarlo. Como la Tierra gira, el torque **no la voltea**: su eje precesa alrededor del polo de la eclíptica, en sentido **contrario** a la rotación (retrógrado), a una velocidad que, promediada sobre la órbita del astro, es

$$
\dot\phi=-\frac{3}{2}\,\frac{GM}{a^3}\,\frac{I_3-I_1}{I_3}\,\frac{\cos\epsilon}{\omega}
$$

para cada astro de masa $M$ a distancia $a$. Con $GM_\odot/a^3=3.96\times10^{-14}$ s$^{-2}$ y $GM_{\rm Luna}/a^3=8.64\times10^{-14}$ s$^{-2}$ salen $15.9''$ y $34.7''$ por año; en total $\approx50.6''$ por año, unos $25\,600$ años por vuelta
(valor observado, $50.3''/$año, $\approx25\,800$ años: ejercicio 9). Es la razón por la que la estrella polar cambia: hoy es Polaris; hace 5000 años, Thuban; dentro de 12 000 años, Vega. El mismo trompo tiene además una **nutación** de $\approx18.6$ años, que viene de que el plano de la órbita lunar precesa.

## Ejercicios

**1 ★.** Calcula $R=R_Z(\phi)R_X(\theta)R_Z(\psi)$ y comprueba que es ortogonal. ¿Dónde apuntan $\hat{\mathbf e}_3$ y $\hat{\mathbf e}_1$ (cuando $\psi=0$) en los ejes del espacio?

<details>
<summary>Pista 1</summary>

$R\hat{\mathbf e}_3=R_Z(\phi)R_X(\theta)\hat{\mathbf z}$ porque $R_Z(\psi)\hat{\mathbf z}=\hat{\mathbf z}$.

</details>

<details>
<summary>Solución completa</summary>

$R_X(\theta)\hat{\mathbf z}=(0,-\sin\theta,\cos\theta)$, y girar $\phi$ alrededor de $Z$ da $\hat{\mathbf e}_3=(\sin\theta\sin\phi,\,-\sin\theta\cos\phi,\,\cos\theta)$. Con $\psi=0$: $R_X(\theta)\hat{\mathbf x}=\hat{\mathbf x}$, así que $\hat{\mathbf e}_1=(\cos\phi,\sin\phi,0)$, la línea de nodos. $R$ es producto de matrices ortogonales, luego ortogonal; SymPy lo comprueba ($R^TR=\mathbb 1$).

</details>

**2 ★★.** Deduce las tres componentes de $\boldsymbol\omega$ en los ejes del cuerpo a partir de $\boldsymbol\omega=\dot\phi\hat{\mathbf Z}+\dot\theta\hat{\mathbf N}+\dot\psi\hat{\mathbf e}_3$, y comprueba con SymPy que coinciden con las de $R^{T}\dot R$.

<details>
<summary>Pista 1</summary>

$\hat{\mathbf Z}$ en los ejes del cuerpo es la tercera fila de $R$: $(\sin\theta\sin\psi,\sin\theta\cos\psi,\cos\theta)$; $\hat{\mathbf N}$ en el cuerpo es $R_Z(\psi)^T\hat{\mathbf x}=(\cos\psi,-\sin\psi,0)$.

</details>

<details>
<summary>Solución completa</summary>

Sumando $\dot\phi(\sin\theta\sin\psi,\sin\theta\cos\psi,\cos\theta)+\dot\theta(\cos\psi,-\sin\psi,0)+\dot\psi(0,0,1)$ se obtienen $\omega_1,\omega_2,\omega_3$ de la sección 1. La matriz $R^T\dot R$ es antisimétrica y sus elementos $(3,2)$, $(1,3)$, $(2,1)$ dan las componentes del vector; SymPy confirma que coinciden con las de arriba y que $R\,\boldsymbol\omega_{\rm cuerpo}=\boldsymbol\omega_{\rm espacio}$ con las componentes $\omega_X,\omega_Y,\omega_Z$.

</details>

**3 ★★.** Calcula el determinante de la transformación $(\dot\phi,\dot\theta,\dot\psi)\mapsto(\omega_1,\omega_2,\omega_3)$. ¿Qué pasa cuando se anula? Para $\theta=0$ describe qué movimientos distintos dan la misma $\boldsymbol\omega$.

<details>
<summary>Solución completa</summary>

La matriz es $\begin{pmatrix}\sin\theta\sin\psi&\cos\psi&0\\\sin\theta\cos\psi&-\sin\psi&0\\\cos\theta&0&1\end{pmatrix}$ con determinante $-\sin\theta$ (SymPy lo confirma). En $\theta=0$ o $\pi$ se anula y la transformación no se invierte: $\boldsymbol\omega=(\dot\phi+\dot\psi)\hat{\mathbf Z}$ solo depende de la suma, y toda pareja $(\dot\phi,\dot\psi)$ con la misma suma da la misma rotación. Es el bloqueo de cardán; dado $\boldsymbol\omega$ no se pueden recuperar $\dot\phi,\dot\psi$ por separado.

</details>

**4 ★★.** (a) Escribe $T=\frac12I_1(\omega_1^2+\omega_2^2)+\frac12I_3\omega_3^2$ en ángulos de Euler. (b) Obtén $p_\phi,p_\psi$ y comprueba que son $L_Z$ y $\mathbf L\cdot\hat{\mathbf e}_3$. (c) Comprueba que $E'=\frac12I_1\dot\theta^2+U_{\rm ef}$ con $E'=E-\frac{p_\psi^2}{2I_3}$.

<details>
<summary>Pista 1</summary>

$\omega_1^2+\omega_2^2=\dot\theta^2+\dot\phi^2\sin^2\theta$ (los términos cruzados con $\sin\psi\cos\psi$ se cancelan).

</details>

<details>
<summary>Solución completa</summary>

(a) $T=\frac12I_1(\dot\theta^2+\dot\phi^2\sin^2\theta)+\frac12I_3(\dot\psi+\dot\phi\cos\theta)^2$. (b) $p_\psi=I_3\omega_3=L_3$ y $p_\phi=I_1\dot\phi\sin^2\theta+I_3\omega_3\cos\theta$. Para $L_Z$: $\hat{\mathbf Z}$ en el cuerpo es $(\sin\theta\sin\psi,\sin\theta\cos\psi,\cos\theta)$ y $L_Z=\hat{\mathbf Z}\cdot\mathbf L=I_1(\omega_1\sin\theta\sin\psi+\omega_2\sin\theta\cos\psi)+I_3\omega_3\cos\theta=I_1\dot\phi\sin^2\theta+I_3\omega_3\cos\theta=p_\phi$ ✓. (c) Sustituye $\dot\phi,\dot\psi$ de la sección 3 en $E$ y resta $\frac{p_\psi^2}{2I_3}$: queda $\frac12I_1\dot\theta^2+U_{\rm ef}(\theta)$ (verificado con SymPy).

</details>

**5 ★★ · opcional** *(aplica la solución del trompo libre)*. Un cuerpo simétrico libre ($Mg\ell\to0$) con $I_3=2I_1$ gira con $\omega_3=10$ rad/s y $\theta=5^\circ$ (ángulo entre $\mathbf L$, que se toma como $\hat{\mathbf Z}$, y $\hat{\mathbf e}_3$). Halla $\dot\phi$ y $\dot\psi$. Compara con la frecuencia $\Omega_b$ de la [U15](u15-cuerpo-rigido.ipynb).

<details>
<summary>Pista 1</summary>

Sin torque, $\mathbf L=L\hat{\mathbf Z}$ es constante: $p_\phi=L$, $p_\psi=L\cos\theta$, $\theta$ constante.

</details>

<details>
<summary>Solución completa</summary>

$p_\psi=I_3\omega_3=L\cos\theta$, luego $L=\frac{I_3\omega_3}{\cos\theta}$. De la expresión de $\dot\phi$ con $p_\phi=L$ y $p_\psi=L\cos\theta$: $\dot\phi=\frac{L(1-\cos^2\theta)}{I_1\sin^2\theta}=\frac L{I_1}=\frac{2\cdot10}{\cos5^\circ}=20.08$ rad/s. Y $\dot\psi=\omega_3-\dot\phi\cos\theta=10-20=-10$ rad/s $=-\Omega_b$ con $\Omega_b=\frac{I_3-I_1}{I_1}\omega_3=10$. Así que $\boldsymbol\omega$ visto desde el cuerpo gira con $+\Omega_b$ (porque $\omega_1+i\omega_2\propto e^{-i\psi}$) y el eje del cuerpo da vueltas alrededor de $\mathbf L$ al doble del espín, como en la [U15](u15-cuerpo-rigido.ipynb). SymPy confirma que estas tres derivadas reproducen $\omega_i=L_i/I_i$.

</details>

**6 ★★.** (a) Deduce la ecuación de la precesión estacionaria $I_1\cos\theta\,\dot\phi^2-I_3\omega_3\dot\phi+Mg\ell=0$. (b) Un trompo con $M=0.1$ kg, $\ell=3$ cm, $I_3=3\times10^{-5}$ kg m$^2$ y $I_1=5\times10^{-5}$ kg m$^2$ gira a $\omega_3=300$ rad/s con $\theta=30^\circ$: halla las dos precesiones y compara la lenta con $\frac{Mg\ell}{I_3\omega_3}$. (c) ¿Cuál es el espín mínimo para que exista precesión estacionaria a $30^\circ$?

<details>
<summary>Solución completa</summary>

(a) Con $\ddot\theta=0$, la ecuación de $\theta$ es $0=I_1\dot\phi^2\sin\theta\cos\theta-I_3\omega_3\dot\phi\sin\theta+Mg\ell\sin\theta$; se divide por $\sin\theta$. (b) $a=I_1\cos\theta=4.33\times10^{-5}$, $I_3\omega_3=9\times10^{-3}$, $Mg\ell=0.02943$ J: $\dot\phi=3.32$ rad/s (lenta) y $204.5$ rad/s (rápida). La aproximación $\frac{Mg\ell}{I_3\omega_3}=3.27$ rad/s está a $1.6\,\%$. (c) $\omega_{3,\min}=\frac{2\sqrt{I_1Mg\ell\cos\theta}}{I_3}=75.3$ rad/s $=719$ rpm.

</details>

**7 ★★★.** Demuestra el criterio del trompo dormido: para $\theta=0$ la cúbica es $f(u)=(1-u)^2\left[\beta(1+u)-b_\psi^2\right]$, y la estabilidad exige $\omega_3^2>\frac{4I_1Mg\ell}{I_3^2}$. Calcula el espín crítico del trompo del ejercicio 6.

<details>
<summary>Pista 1</summary>

Con $\theta=0$ exacto, $p_\phi=p_\psi$ (porque $L_Z=L_3$) y $E'=Mg\ell\cdot1$, así que $\alpha=\beta$ y $b_\phi=b_\psi$.

</details>

<details>
<summary>Solución completa</summary>

$f=(1-u^2)\beta(1-u)-b_\psi^2(1-u)^2=(1-u)^2\left[\beta(1+u)-b_\psi^2\right]$, con $b_\psi=p_\psi/I_1=I_3\omega_3/I_1$. Una perturbación hace $E'$ y $p_\phi$ ligeramente distintos y las raíces dobles en $u=1$ se separan; si $\beta(1+u)-b_\psi^2<0$ en $u\approx1$ (es decir $2\beta<b_\psi^2$), $f<0$ en torno de $u=1$ y el movimiento queda **confinado** cerca de la vertical; si $2\beta>b_\psi^2$ hay una región con $f>0$ que se extiende lejos y el trompo cae. La condición $2\beta<b_\psi^2$ equivale a $\frac{4Mg\ell}{I_1}<\frac{I_3^2\omega_3^2}{I_1^2}$, es decir $\omega_3^2>\frac{4I_1Mg\ell}{I_3^2}$. Para el trompo del 6: $\omega_c=\frac{2\sqrt{5\times10^{-5}\cdot0.02943}}{3\times10^{-5}}=80.9$ rad/s $=772$ rpm. La simulación numérica (unidades $\omega_c=4$) lo confirma: con $0.9\,\omega_c$ el trompo cae hasta $52^\circ$, con $1.1\,\omega_c$ no pasa de $2.7^\circ$.

</details>

**8 ★★★.** Un trompo rápido se suelta desde el reposo ($\dot\theta_0=0$, $\dot\phi_0=0$) en $\theta_0$. (a) Demuestra que $f(u)=(u_0-u)\left[\beta(1-u^2)-b_\psi^2(u_0-u)\right]$. (b) Halla la amplitud de nutación $\Delta u=u_0-u_1$ para espín grande y evalúala con las unidades de la simulación ($I_1=1$, $I_3=0.5$, $Mg\ell=1$, $\omega_3=20$, $\theta_0=40^\circ$).

<details>
<summary>Solución completa</summary>

(a) Con $\dot\phi_0=0$: $b_\phi=b_\psi u_0$, y como $\dot\theta_0=0$, $\alpha=\beta u_0$ (se evalúa $f(u_0)=0$). Entonces $f=(1-u^2)\beta(u_0-u)-b_\psi^2(u_0-u)^2$ y se factoriza. (b) La otra raíz cumple $\beta(1-u_1^2)=b_\psi^2(u_0-u_1)$, así que $\Delta u\approx\frac{\beta\sin^2\theta_0}{b_\psi^2}=\frac{2Mg\ell I_1\sin^2\theta_0}{(I_3\omega_3)^2}$ (para $b_\psi^2\gg\beta$). Con los números: $\frac{2\cdot0.413}{100}=0.0083$, y la raíz exacta de la cuadrática da $0.0085$ ($\theta_{\max}=40.754^\circ$), igual a la integración numérica. Disminuye como $1/\omega_3^2$.

</details>

**9 ★★★.** Calcula la precesión de los equinoccios debida al Sol y a la Luna con $\dot\phi=-\frac32\frac{GM}{a^3}\frac{I_3-I_1}{I_3}\frac{\cos\epsilon}{\omega}$, con $\frac{I_3-I_1}{I_3}=0.003273$, $\epsilon=23.44^\circ$, $\omega=7.292\times10^{-5}$ rad/s, $GM_\odot=1.327\times10^{20}$ m$^3$/s$^2$ ($a=1.496\times10^{11}$ m) y $GM_{\rm L}=4.903\times10^{12}$ m$^3$/s$^2$ ($a=3.844\times10^{8}$ m). ¿Cuántos años tarda en dar la vuelta?

<details>
<summary>Solución completa</summary>

Sol: $\frac{GM}{a^3}=3.96\times10^{-14}$ s$^{-2}$, con lo que $\dot\phi=\frac32\cdot3.96\times10^{-14}\cdot0.003273\cdot\frac{0.9175}{7.292\times10^{-5}}=2.45\times10^{-12}$ rad/s $=15.9''$/año. Luna: $\frac{GM}{a^3}=8.64\times10^{-14}$, $34.7''$/año. Suma: $50.6''$/año, es decir $\frac{360\cdot3600}{50.6}\approx25\,600$ años por vuelta (el valor observado $\approx25\,800$ años difiere por efectos de segundo orden y la elipticidad de las órbitas). El signo negativo indica movimiento retrógrado.

</details>

**10 ★★★.** Una rueda de bicicleta ($M=1.5$ kg el conjunto, $I_3=0.05$ kg m$^2$) se sostiene por un extremo del eje horizontal a una distancia $\ell=0.25$ m de su centro y gira a $600$ rpm. (a) ¿Con qué velocidad precesa? ¿cada cuánto da una vuelta? (b) ¿Qué pasa si se duplica el espín? ¿Y si el espín se invierte? (c) ¿Por qué la fórmula es exacta con el eje horizontal?

<details>
<summary>Pista 1</summary>

Pasa $600$ rpm a rad/s: $\omega_3=2\pi\cdot10$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\omega_3=62.8$ rad/s y $\Omega_p=\frac{Mg\ell}{I_3\omega_3}=\frac{1.5\cdot9.81\cdot0.25}{0.05\cdot62.8}=1.17$ rad/s, es decir una vuelta cada $5.4$ s. (b) Si se duplica el espín, $\Omega_p$ se **divide** por dos; si el espín se invierte ($\omega_3<0$) la precesión cambia de sentido (el torque es el mismo y $\mathbf L$ el opuesto). (c) Con $\theta=90^\circ$ el término cuadrático $I_1\cos\theta\,\dot\phi^2$ desaparece, y la ecuación de la precesión estacionaria queda lineal, $-I_3\omega_3\dot\phi+Mg\ell=0$.

</details>

## Errores comunes

- **Mezclar convenciones de ángulos.** $z\!-\!x\!-\!z$ frente a $z\!-\!y\!-\!z$, ángulos activos o pasivos, $\theta$ desde la vertical o desde la horizontal: cada cambio modifica los signos de $\omega_i$ (y del $\cos\theta$ en $p_\phi$). Declara la convención al inicio y no copies fórmulas entre libros sin compararla.
- **Confundir $\omega_3$ con $\dot\psi$.** $\omega_3=\dot\psi+\dot\phi\cos\theta$. $p_\psi=I_3\omega_3$, no $I_3\dot\psi$; solo coinciden si $\theta=90^\circ$ o $\dot\phi=0$.
- **Esperar que el trompo caiga "hacia el torque".** El torque del peso cambia $\mathbf L$ en la dirección del torque (perpendicular al eje y a la vertical): el eje precesa, no cae. La caída aparece como el pequeño cabeceo de la nutación.
- **Usar $I_1$ de CM en vez del que corresponde al punto fijo.** Con el punto fijo en la punta, $I_1=I_1^{\rm cm}+M\ell^2$ (Steiner).
- **Dividir por $\sin\theta$ sin pensarlo.** Las fórmulas de $\dot\phi,\dot\psi$ no valen en $\theta=0$ (bloqueo de cardán): el trompo dormido hay que tratarlo con la cúbica y $p_\phi=p_\psi$.

## Quiz

```{quiz} U16 · Ángulos de Euler, trompo y giroscopio
? En la convención $z\!-\!x\!-\!z$ de esta unidad, $\omega_3$ (componente de $\boldsymbol\omega$ sobre el eje de simetría) vale
- [x] $\dot\psi+\dot\phi\cos\theta$
- [ ] $\dot\psi$ :: Solo coincide con $\omega_3$ si $\dot\phi\cos\theta=0$; la precesión también gira en torno a $\hat{\mathbf e}_3$.
- [ ] $\dot\phi+\dot\psi\cos\theta$ :: Es la componente vertical, $\omega_Z$, no la de $\hat{\mathbf e}_3$.
> $\omega_3=\hat{\mathbf e}_3\cdot\boldsymbol\omega$.

? En el lagrangiano del trompo simétrico pesado las coordenadas cíclicas son
- [x] $\phi$ y $\psi$ (se conservan $p_\phi=L_Z$ y $p_\psi=L_3$)
- [ ] solo $\theta$ :: $\theta$ aparece en $T$ y en $V$; no es cíclica.
- [ ] ninguna: el peso rompe la simetría :: El peso solo rompe la simetría bajo rotaciones en $\theta$; $\phi$ y $\psi$ siguen siendo ignorables.
> $L$ no depende de $\phi$ ni de $\psi$.

? Un trompo rápido tiene precesión lenta $\Omega_p=\frac{Mg\ell}{I_3\omega_3}$. Si se duplica el espín $\omega_3$, la precesión
- [x] se reduce a la mitad
- [ ] se duplica :: Es inversamente proporcional al espín.
- [ ] no cambia :: Depende de $1/\omega_3$.
> $\dot{\mathbf L}=\boldsymbol\Omega_p\times\mathbf L$.

? Para $\theta$ pequeño el trompo "duerme" (no cae) si
- [x] $\omega_3^2>\dfrac{4I_1Mg\ell}{I_3^2}$
- [ ] $\omega_3^2<\dfrac{4I_1Mg\ell}{I_3^2}$ :: Es al revés: con espín lento cae.
- [ ] $\omega_3=0$ :: Sin espín es un péndulo invertido, inestable.
> La cúbica $f(u)=(1-u)^2[\beta(1+u)-b_\psi^2]$.

? Una rueda con $I_3=0.05$ kg m$^2$, $M=1.5$ kg, $\ell=0.25$ m, con eje horizontal y $\omega_3=62.8$ rad/s precesa con $\Omega_p$ (en rad/s) igual a
= 1.17 ~ 0.02
> $\Omega_p=\frac{Mg\ell}{I_3\omega_3}=\frac{3.68}{3.14}$.

? Cuerpo simétrico libre con $I_3=2I_1$, $\omega_3=10$ rad/s y $\theta$ pequeño: $\dot\phi$ (rad/s) del eje del cuerpo alrededor de $\mathbf L$ vale aproximadamente
= 20 ~ 0.5
> $\dot\phi=L/I_1\approx\frac{I_3\omega_3}{I_1}=20$.
```

## Tarjetas de repaso

<details>
<summary>Ángulos de Euler (z–x–z)</summary>

$R=R_Z(\phi)R_X(\theta)R_Z(\psi)$ (cuerpo → espacio). $\phi$ precesión, $\theta$ nutación, $\psi$ espín. $\hat{\mathbf e}_3=(\sin\theta\sin\phi,-\sin\theta\cos\phi,\cos\theta)$. Falla en $\theta=0$ (determinante $-\sin\theta$).

</details>

<details>
<summary>Velocidad angular</summary>

$\omega_1=\dot\phi\sin\theta\sin\psi+\dot\theta\cos\psi$, $\omega_2=\dot\phi\sin\theta\cos\psi-\dot\theta\sin\psi$, $\omega_3=\dot\phi\cos\theta+\dot\psi$. $\omega_Z=\dot\phi+\dot\psi\cos\theta$.

</details>

<details>
<summary>Lagrangiano del trompo</summary>

$L=\frac12I_1(\dot\theta^2+\dot\phi^2\sin^2\theta)+\frac12I_3\omega_3^2-Mg\ell\cos\theta$. Se conservan $p_\psi=I_3\omega_3$, $p_\phi=I_1\dot\phi\sin^2\theta+I_3\omega_3\cos\theta=L_Z$ y $E$.

</details>

<details>
<summary>Potencial efectivo y nutación</summary>

$E'=\frac12I_1\dot\theta^2+U_{\rm ef}$, $U_{\rm ef}=\frac{(p_\phi-p_\psi\cos\theta)^2}{2I_1\sin^2\theta}+Mg\ell\cos\theta$. Cúbica $\dot u^2=(1-u^2)(\alpha-\beta u)-(b_\phi-b_\psi u)^2$. Ondulado, cúspides o lazos según $u^*=b_\phi/b_\psi$.

</details>

<details>
<summary>Precesión, giroscopio y trompo dormido · Para profundizar: Equinoccios</summary>

Estacionaria: $I_1\cos\theta\,\dot\phi^2-I_3\omega_3\dot\phi+Mg\ell=0$; lenta $\approx\frac{Mg\ell}{I_3\omega_3}$ (exacta si $\theta=90^\circ$). Dormido: $\omega_3^2>\frac{4I_1Mg\ell}{I_3^2}$. *Para profundizar:* Tierra: $50.6''$/año, $\approx25\,600$ años.

</details>

## Para leer más

- **Goldstein**: el capítulo de la cinemática del cuerpo rígido, en las secciones de los **ángulos de Euler** y la **velocidad angular en función de ellos**; y el de la dinámica, en las secciones del **trompo pesado simétrico con un punto fijo**, la **precesión** y el **trompo dormido**.
- **Marion y Hand-Finch**: el capítulo del movimiento de cuerpos rígidos, en la sección de los **ángulos de Euler** y la del **trompo simétrico pesado**.
- **Kleppner-Kolenkow**: el capítulo del movimiento de un cuerpo rígido, en la sección del **giroscopio y la precesión**.
- **French**, *Newtonian Mechanics*: el capítulo de rotación de cuerpos rígidos, en la sección del **giróscopo y la precesión**.
