# U10 · Ecuaciones de Hamilton y espacio de fases

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U09](u09-hamilton-legendre.ipynb) (momentos canónicos, transformada de Legendre, $H$), [U07](u07-calculo-variacional.ipynb) (ecuación de Euler) y
[U06](u06-simetrias-noether.ipynb) (coordenadas cíclicas).
**Al terminar podrás:** escribir las ecuaciones de Hamilton de un sistema y deducirlas desde Euler-Lagrange y desde el principio de Hamilton modificado, dibujar e interpretar el
retrato de fase (oscilador, péndulo y su separatriz), usar el teorema de Liouville y, si te sobra tiempo, los corchetes de Poisson y la ecuación de Hamilton-Jacobi.

## La idea · Esencial

En la [U09](u09-hamilton-legendre.ipynb) cambiamos de variables $(q,\dot q)\to(q,p)$ y construimos $H(q,p,t)$. Ahora se cosecha: las $n$ ecuaciones de segundo orden de Lagrange se vuelven
$2n$ ecuaciones de **primer orden** con una simetría casi estética,

$$
\dot q_j=\frac{\partial H}{\partial p_j},\qquad \dot p_j=-\frac{\partial H}{\partial q_j}.
$$

Todo el estado del sistema es un **punto** $(q_1,\dots,q_n,p_1,\dots,p_n)$ del **espacio de fases**, y el movimiento es el flujo de ese punto: una curva que sigue la "corriente" que dibuja
$H$. Esa imagen geométrica es la ganancia. No hace más fácil resolver el péndulo, pero deja *ver* todos los movimientos posibles a la vez (oscilar, dar vueltas, quedarse en equilibrio) y
conecta con la mecánica estadística (teorema de Liouville) y con la cuántica (donde $q$ y $p$ pasan a ser operadores).

## 1. Las ecuaciones de Hamilton · Esencial

**Deducción desde Lagrange.** Con $H=\sum_jp_j\dot q_j-L$, la diferencial total es

$$
dH=\sum_j\left(\dot q_j\,dp_j+p_j\,d\dot q_j-\frac{\partial L}{\partial q_j}dq_j-\frac{\partial L}{\partial\dot q_j}d\dot q_j\right)-\frac{\partial L}{\partial t}dt
=\sum_j\left(\dot q_j\,dp_j-\frac{\partial L}{\partial q_j}dq_j\right)-\frac{\partial L}{\partial t}dt,
$$

porque $p_j=\partial L/\partial\dot q_j$ cancela los términos en $d\dot q_j$. Si ahora $H=H(q,p,t)$, también $dH=\sum_j\left(\frac{\partial H}{\partial q_j}dq_j+\frac{\partial H}{\partial p_j}dp_j\right)+\frac{\partial H}{\partial t}dt$. Comparando
coeficientes (las diferenciales son independientes) y usando Euler-Lagrange, $\dot p_j=\frac{\partial L}{\partial q_j}$:

$$
\boxed{\ \dot q_j=\frac{\partial H}{\partial p_j},\qquad \dot p_j=-\frac{\partial H}{\partial q_j},\qquad \frac{\partial H}{\partial t}=-\frac{\partial L}{\partial t}\ }
$$

La primera ecuación es simplemente la definición de $p_j$ al revés; la segunda es Euler-Lagrange. Y el cambio total de $H$ a lo largo del movimiento es

$$
\frac{dH}{dt}=\sum_j\left(\frac{\partial H}{\partial q_j}\dot q_j+\frac{\partial H}{\partial p_j}\dot p_j\right)+\frac{\partial H}{\partial t}=\frac{\partial H}{\partial t}
$$

porque los dos primeros términos se cancelan: lo mismo de la [U06](u06-simetrias-noether.ipynb), ahora en tres líneas.

**Receta.** (1) Escribe $L$. (2) Calcula $p_j=\partial L/\partial\dot q_j$ y despeja $\dot q_j(q,p)$. (3) Arma $H=\sum p\dot q-L$ **en función de $(q,p)$**. (4) Deriva.

**Ejemplos.**

| Sistema | $H$ | Ecuaciones de Hamilton |
|---|---|---|
| Oscilador | $\frac{p^2}{2m}+\frac12kx^2$ | $\dot x=\frac pm,\ \ \dot p=-kx$ |
| Péndulo | $\frac{p_\theta^2}{2m\ell^2}-mg\ell\cos\theta$ | $\dot\theta=\frac{p_\theta}{m\ell^2},\ \ \dot p_\theta=-mg\ell\sin\theta$ |
| Libre en polares | $\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}$ | $\dot r=\frac{p_r}m,\ \ \dot\varphi=\frac{p_\varphi}{mr^2},\ \ \dot p_r=\frac{p_\varphi^2}{mr^3},\ \ \dot p_\varphi=0$ |

En la tercera fila, de $\dot p_r=\frac{p_\varphi^2}{mr^3}$ y $p_r=m\dot r$ sale $m\ddot r=\frac{p_\varphi^2}{mr^3}=mr\dot\varphi^2$: la aceleración "centrífuga" de la
[U03](u03-euler-lagrange.ipynb), y con el signo correcto. Una coordenada cíclica ($\varphi$) deja $\dot p_\varphi=0$ de inmediato.

## 2. Espacio de fases y retratos de fase · Esencial

Con un grado de libertad, el espacio de fases es el plano $(q,p)$. Cuando $H$ **no depende de $t$**, se conserva y cada trayectoria vive en una curva de nivel $H(q,p)=E$. Por eso un retrato de fase
es, básicamente, el mapa de curvas de nivel de $H$ con flechas. Reglas que se usan siempre:

- **Las trayectorias no se cruzan.** Por cada punto pasa una sola, porque las ecuaciones son de primer orden y el estado $(q,p)$ determina todo el futuro (y el pasado).
- **Puntos de equilibrio** ($\dot q=\dot p=0$): son puntos donde $\nabla H=0$. Mínimos de $H$ son estables (curvas cerradas alrededor), máximos o puntos de silla son inestables.
- **Libración y rotación.** Para el péndulo, $\theta$ es un ángulo, así que el espacio de fases es en realidad un *cilindro*: $\theta$ y $\theta+2\pi$ son el mismo punto. Las curvas cerradas
  alrededor de $\theta=0$ son oscilaciones (libración); las curvas abiertas, arriba y abajo, son rotaciones completas.
- **Separatriz.** La curva que pasa por el punto de silla $(\theta,p)=(\pi,0)$ separa los dos tipos de movimiento. Con $H=\frac{p^2}{2m\ell^2}-mg\ell\cos\theta$, su energía es $E_{\text{sep}}=mg\ell$ y su ecuación es

$$
p_\theta=\pm\,2m\ell\sqrt{g\ell}\;\cos\frac\theta2 .
$$

  Sobre la separatriz el péndulo tarda un tiempo **infinito** en llegar arriba: el período de las oscilaciones crece sin límite cuando $E\to mg\ell$ por abajo.

El oscilador lineal da elipses concéntricas de área $A=\frac{2\pi E}{\omega}$ (ejercicio 1). En el péndulo las curvas se deforman: más estiradas y "cuadradas" al subir $E$.

## 3. Simulación: el retrato de fase del péndulo · Esencial

En unidades $m=\ell=g=1$: $H=\frac{p^2}{2}-\cos\theta$, $\dot\theta=p$, $\dot p=-\sin\theta$. Elige una condición inicial $(\theta_0,p_0)$: la figura dibuja las curvas de nivel de $H$, la
separatriz (línea punteada $E=1$) y la trayectoria que se integra numéricamente con `solve_ivp`. A la derecha, el mismo movimiento en el tiempo.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp
from scipy.special import ellipk

def retrato_pendulo(theta0=1.0, p0=0.0, tmax=25.0):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1.5, 1]})
    TH, P = np.meshgrid(np.linspace(-2 * np.pi, 2 * np.pi, 300), np.linspace(-3, 3, 200))
    Hm = P**2 / 2 - np.cos(TH)
    a1.contour(TH, P, Hm, levels=np.arange(-0.8, 4.6, 0.4), colors="0.65", linewidths=0.8)
    s = np.linspace(-2 * np.pi, 2 * np.pi, 400)
    a1.plot(s, 2 * np.cos(s / 2), "C3", ls="--", lw=1.4, label="separatriz $E=1$")
    a1.plot(s, -2 * np.cos(s / 2), "C3", ls="--", lw=1.4)
    sol = solve_ivp(lambda t, y: [y[1], -np.sin(y[0])], [0, tmax], [theta0, p0], rtol=1e-10, atol=1e-12,
                    dense_output=True)
    t = np.linspace(0, tmax, 1500)
    th, p = sol.sol(t)
    E = p0**2 / 2 - np.cos(theta0)
    a1.plot(th, p, "C0", lw=2, label="trayectoria")
    a1.plot(theta0, p0, "o", color="C0", mec="k", ms=8)
    a1.plot([0, np.pi, -np.pi], [0, 0, 0], "k+", ms=9, mew=1.6)
    a1.set_xlim(-2 * np.pi, 2 * np.pi); a1.set_ylim(-3, 3)
    a1.set_xticks(np.arange(-2, 3) * np.pi); a1.set_xticklabels(["−2π", "−π", "0", "π", "2π"])
    a1.set_xlabel("θ (rad)"); a1.set_ylabel("p = ℓ²mθ̇  (unidades $m=\\ell=g=1$)"); a1.legend(loc="upper right", fontsize=8)
    if E < 1 - 1e-6:
        tipo = f"libración, E = {E:.3f}, período = {4 * ellipk((1 + E) / 2):.3f}"
    elif abs(E - 1) <= 1e-6:
        tipo = "sobre la separatriz: período infinito"
    else:
        tipo = f"rotación, E = {E:.3f}"
    a1.set_title(tipo, fontsize=10)
    a2.plot(t, th, "C0", lw=1.8, label="θ(t)"); a2.plot(t, p, "C1", lw=1.8, label="p(t)")
    a2.axhline(0, color="0.5", lw=0.8)
    a2.set_xlabel("t (unidades de $\\sqrt{\\ell/g}$)"); a2.set_ylabel("θ (rad), p"); a2.legend(fontsize=8, loc="upper right")
    a2.set_title("el mismo movimiento en el tiempo", fontsize=10)
    plt.tight_layout(); plt.show()

retrato_pendulo()
```

```{code-cell}
:tags: [interactivo]
interact(retrato_pendulo, theta0=FloatSlider(min=-3.1, max=3.1, step=0.05, value=1.0, description="θ₀"),
         p0=FloatSlider(min=-3, max=3, step=0.05, value=0.0, description="p₀"), tmax=fixed(25.0));
```

**Para explorar:**

1. Con $p_0=0$ y $\theta_0$ pequeño, la elipse es casi la del oscilador y el período es cercano a $2\pi\approx6.283$. Sube $\theta_0$ hasta $3.1$: la curva se acerca a la separatriz y el período se dispara (con $\theta_0=3.1$ ya pasa de $20$).
2. Con $\theta_0=0$, ¿qué $p_0$ separa oscilar de dar vueltas? $E=\frac{p_0^2}2-1=1$ da $p_0=2$. Pruébalo: en $p_0=2$ el péndulo llega arriba y se queda; en $2.05$ gira.
3. Cerca de $(\pm\pi,0)$ las curvas tienen forma de hipérbola: es el punto de silla (equilibrio inestable). Cerca de $(0,0)$, de elipse (estable).

> **Conexión con Oscilaciones y Ondas.** El oscilador amortiguado de la [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb) en el plano $(x,p)$ no es una curva cerrada sino una **espiral** que
> cae al origen: la pérdida de energía hace que el área encerrada se encoja (sección siguiente). El factor de calidad $Q$ cuenta cuántas vueltas da la espiral antes de apagarse.

## 4. Teorema de Liouville: el fluido de fases es incompresible · Esencial

Imagina no un punto sino una nube de condiciones iniciales cercanas, cada una evolucionando con las ecuaciones de Hamilton. El campo de velocidades en el espacio de fases es
$\mathbf v=(\dot q,\dot p)=\left(\frac{\partial H}{\partial p},-\frac{\partial H}{\partial q}\right)$, y su divergencia es

$$
\nabla\cdot\mathbf v=\frac{\partial}{\partial q}\frac{\partial H}{\partial p}+\frac{\partial}{\partial p}\left(-\frac{\partial H}{\partial q}\right)=0 .
$$

Como la divergencia da la tasa de cambio relativa del volumen de un elemento de fluido (el kit de [divergencia](../vectorial/u08-divergencia-rotacional.ipynb) de Vectorial), el área de la nube **se conserva** (con $n$ grados de libertad, el volumen $2n$-dimensional):

$$
\boxed{\ \frac{d}{dt}\,\text{Área}(t)=0\ }
$$

La nube se deforma (se alarga y se enrolla), pero no cambia de área. Con fuerzas disipativas la divergencia es negativa, y el área se contrae: para $\ddot x+2\gamma\dot x+\omega_0^2x=0$,
$\nabla\cdot\mathbf v=-2\gamma$ y el área decae como $e^{-2\gamma t}$ (ejercicio 6). Esto distingue la mecánica hamiltoniana de la disipativa y es la base de la mecánica estadística:
una colección de sistemas ocupa en el espacio de fases un volumen que no cambia al evolucionar.

A continuación, una nube circular de condiciones iniciales de un oscilador ($m=k=1$) se evoluciona con la solución exacta, con amortiguamiento $\gamma$ ajustable. Con $\gamma=0$ la nube rota
sin cambiar de área; con $\gamma>0$ se encoge.

```{code-cell}
:tags: [hide-input]
def area_poligono(x, y):
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))

def liouville(gamma=0.0):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.5), gridspec_kw={"width_ratios": [1, 1.1]})
    ang = np.linspace(0, 2 * np.pi, 400)
    x0 = 1.0 + 0.5 * np.cos(ang); v0 = 0.5 * np.sin(ang)
    wd = np.sqrt(1 - gamma**2)
    def evolucion(t):
        e = np.exp(-gamma * t); c, s = np.cos(wd * t), np.sin(wd * t)
        x = e * (x0 * c + (v0 + gamma * x0) / wd * s)
        v = -gamma * x + e * (-x0 * wd * s + (v0 + gamma * x0) * c)
        return x, v
    tiempos = np.array([0, 0.8, 1.6, 2.4, 3.2])
    colores = plt.cm.viridis(np.linspace(0, 0.9, len(tiempos)))
    for tt, col in zip(tiempos, colores):
        x, v = evolucion(tt)
        a1.fill(x, v, color=col, alpha=0.45)
        a1.plot(x, v, color=col, lw=1.2, label=f"t = {tt:.1f},  área = {area_poligono(x, v):.3f}")
    a1.set_aspect("equal"); a1.set_xlim(-1.8, 1.8); a1.set_ylim(-1.8, 1.8)
    a1.set_xlabel("x"); a1.set_ylabel("p = m ẋ"); a1.legend(fontsize=8, loc="lower left")
    a1.set_title(f"nube de condiciones iniciales, γ = {gamma:.2f}", fontsize=10)
    tt = np.linspace(0, 6, 120)
    ar = np.array([area_poligono(*evolucion(t_)) for t_ in tt])
    a2.plot(tt, ar, "C0", lw=2, label="área medida numéricamente")
    a2.plot(tt, np.pi * 0.25 * np.exp(-2 * gamma * tt), "k--", lw=1.3, label=r"$\pi r^2\,e^{-2\gamma t}$")
    a2.set_ylim(0, 1.0); a2.set_xlabel("t"); a2.set_ylabel("área de la nube"); a2.legend(fontsize=8, loc="upper right")
    a2.set_title("conservación (γ = 0) y contracción (γ > 0) del área", fontsize=10)
    plt.tight_layout(); plt.show()

liouville(0.0)
```

```{code-cell}
:tags: [interactivo]
interact(liouville, gamma=FloatSlider(min=0, max=0.6, step=0.05, value=0.0, description="γ"));
```

## 5. El principio de Hamilton modificado · Esencial

Las ecuaciones de Hamilton también salen de un principio variacional en el **espacio de fases**: variando **$q$ y $p$ por separado** (independientes, con $\delta q=0$ en los extremos pero $\delta p$ libre),

$$
\delta\int_{t_1}^{t_2}\Big(\sum_jp_j\dot q_j-H(q,p,t)\Big)dt=0 .
$$

Esto es el principio de Hamilton de la [U09](u09-hamilton-legendre.ipynb) con $L=\sum p\dot q-H$. Las variaciones dan $\delta\int\left[\sum_j\left(\dot q_j-\frac{\partial H}{\partial p_j}\right)\delta p_j-\left(\dot p_j+\frac{\partial H}{\partial q_j}\right)\delta q_j\right]dt=0$
(después de integrar por partes el término $p\,\delta\dot q$), y como $\delta p_j$ y $\delta q_j$ son arbitrarios, cada paréntesis se anula: las dos ecuaciones de Hamilton. La ventaja de esta forma: se puede
variar $q$ y $p$ libremente, y esa libertad es el punto de partida de las transformaciones canónicas, que no entran en este curso (están en Goldstein).

## 6. Corchetes de Poisson · Para profundizar

Para cualquier función $F(q,p,t)$, a lo largo del movimiento

$$
\frac{dF}{dt}=\sum_j\left(\frac{\partial F}{\partial q_j}\frac{\partial H}{\partial p_j}-\frac{\partial F}{\partial p_j}\frac{\partial H}{\partial q_j}\right)+\frac{\partial F}{\partial t}=\{F,H\}+\frac{\partial F}{\partial t},
$$

donde $\{F,G\}=\sum_j\left(\frac{\partial F}{\partial q_j}\frac{\partial G}{\partial p_j}-\frac{\partial F}{\partial p_j}\frac{\partial G}{\partial q_j}\right)$ es el **corchete de Poisson**. Así $F$ es una constante del movimiento si $\{F,H\}=0$ (y no depende de $t$). Las relaciones fundamentales son

$$
\{q_i,p_j\}=\delta_{ij},\qquad \{q_i,q_j\}=\{p_i,p_j\}=0,
$$

y con las componentes del momento angular, $\{L_x,L_y\}=L_z$ (y permutaciones cíclicas). Para una fuerza central, $\{L_z,H\}=0$: se conserva (ejercicio 8). La mecánica cuántica
reemplaza $\{\ ,\ \}\to\frac1{i\hbar}[\ ,\ ]$: la estructura es la misma, y por eso este formalismo es tan útil para aprender cuántica.

## 7. Área, período y variable de acción · Para profundizar

Para un movimiento periódico de un grado de libertad, sea $A(E)=\oint p\,dq$ el área encerrada por la curva $H=E$ en el plano $(q,p)$. Entonces

$$
\boxed{\ T(E)=\frac{dA}{dE}\ }
$$

(ejercicio 9). Es una forma de obtener el período sin resolver la ecuación del movimiento: basta calcular un área. Para el oscilador, $A=\frac{2\pi E}\omega$ y $T=\frac{2\pi}\omega$ sale directo. La cantidad
$J=\frac{A}{2\pi}=\frac1{2\pi}\oint p\,dq$ es la **variable de acción**; la cuantización de Bohr-Sommerfeld pide $\oint p\,dq=nh$. Esta relación es la que conecta el área del retrato de fase con los niveles de energía.

## 8. La ecuación de Hamilton-Jacobi · Para profundizar

En el programa del curso esta sección es opcional. La idea: buscar una función $S(q,t)$, la acción como función de los extremos, tal que $p=\frac{\partial S}{\partial q}$. Sustituyendo en $H$ aparece

$$
\frac{\partial S}{\partial t}+H\!\left(q,\frac{\partial S}{\partial q},t\right)=0 .
$$

Si $H$ no depende de $t$, se prueba $S=W(q,E)-Et$ y queda $H\!\left(q,\frac{\partial W}{\partial q}\right)=E$. Para el oscilador, $\frac{\partial W}{\partial q}=\sqrt{2mE-mkq^2}$, y la trayectoria sale de
la condición $\frac{\partial S}{\partial E}=\beta$ (una constante): $\frac{\partial W}{\partial E}=\frac1\omega\arcsin\!\left(q\sqrt{\tfrac k{2E}}\right)=t+\beta$, es decir, $q(t)=\sqrt{\tfrac{2E}k}\,\sin\omega(t+\beta)$ (ejercicio 10).
Para la partícula libre, $S=\frac{m(x-x_0)^2}{2t}$ resuelve la ecuación. Hamilton-Jacobi convierte un problema de mecánica en una ecuación en derivadas parciales de **primer** orden, y es el puente
histórico a la ecuación de Schrödinger (con $\psi=e^{iS/\hbar}$, en el límite clásico $\hbar\to0$).

## Ejercicios

**1 ★.** Escribe las ecuaciones de Hamilton del oscilador $H=\frac{p^2}{2m}+\frac12kx^2$. Muestra que las trayectorias son elipses y que el área de la de energía $E$ es $\frac{2\pi E}{\omega}$.

<details>
<summary>Solución completa</summary>

$\dot x=\frac pm$, $\dot p=-kx$, que da $m\ddot x=-kx$. La curva $\frac{p^2}{2mE}+\frac{x^2}{2E/k}=1$ es una elipse de semiejes $a=\sqrt{2E/k}$ y $b=\sqrt{2mE}$, así que $A=\pi ab=2\pi E\sqrt{m/k}=\frac{2\pi E}\omega$.

</details>

**2 ★.** Para la partícula libre en polares, $H=\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}$, escribe las cuatro ecuaciones de Hamilton y elimina $p_r$ y $p_\varphi$ para obtener $\ddot r$.

<details>
<summary>Solución completa</summary>

$\dot r=\frac{p_r}m$, $\dot\varphi=\frac{p_\varphi}{mr^2}$, $\dot p_r=\frac{p_\varphi^2}{mr^3}$, $\dot p_\varphi=0$. Entonces $m\ddot r=\dot p_r=\frac{p_\varphi^2}{mr^3}$ y, con $p_\varphi=mr^2\dot\varphi$, $\ddot r=r\dot\varphi^2$.

</details>

**3 ★★.** Péndulo: halla los puntos de equilibrio en el espacio de fases, su estabilidad, la energía de la separatriz y la ecuación de la separatriz.

<details>
<summary>Pista 1</summary>

Equilibrio: $\dot\theta=0$ y $\dot p_\theta=0$.

</details>

<details>
<summary>Solución completa</summary>

$\dot\theta=\frac{p_\theta}{m\ell^2}$ y $\dot p_\theta=-mg\ell\sin\theta$, así que $p_\theta=0$ y $\theta=0$ o $\pi$. En $\theta=0$, $H$ tiene un mínimo ($E=-mg\ell$): estable. En $\theta=\pi$ es un punto de silla ($E=mg\ell$): inestable. La separatriz es $H=mg\ell$:
$p_\theta^2=2m^2\ell^2g\ell\,(1+\cos\theta)=4m^2\ell^3g\cos^2\frac\theta2$, es decir, $p_\theta=\pm2m\ell\sqrt{g\ell}\cos\frac\theta2$.

</details>

**4 ★★.** Una cuenta en un aro de radio $R$ que gira con $\omega$ constante (la [U03](u03-euler-lagrange.ipynb)) tiene $H=\frac{p_\theta^2}{2mR^2}-\frac12mR^2\omega^2\sin^2\theta-mgR\cos\theta$. Escribe las ecuaciones de Hamilton y halla los equilibrios. ¿Qué pasa cuando $\omega^2$ supera $g/R$?

<details>
<summary>Solución completa</summary>

$\dot\theta=\frac{p_\theta}{mR^2}$ y $\dot p_\theta=mR\sin\theta\,(R\omega^2\cos\theta-g)$. Equilibrios con $p_\theta=0$: $\sin\theta=0$ ($\theta=0,\pi$) o $\cos\theta=\frac{g}{R\omega^2}$. Esta última existe solo si $\omega^2>\frac gR$.
Para $\omega^2<g/R$, $\theta=0$ (abajo) es estable. Para $\omega^2>g/R$ se vuelve inestable y aparecen dos equilibrios nuevos simétricos en $\theta=\pm\arccos\frac{g}{R\omega^2}$: una bifurcación de horquilla.

</details>

**5 ★★.** Carga $q$ en $\mathbf B=B\hat{\mathbf z}$ uniforme con $\mathbf A=\frac B2(-y,x,0)$. Con $H=\frac{(\mathbf p-q\mathbf A)^2}{2m}$, escribe las ecuaciones de Hamilton y muestra que reproducen $m\ddot x=qB\dot y$, $m\ddot y=-qB\dot x$.

<details>
<summary>Solución completa</summary>

$H=\frac1{2m}\left[(p_x+\tfrac{qB}2y)^2+(p_y-\tfrac{qB}2x)^2+p_z^2\right]$. Entonces $\dot x=\frac{p_x+\frac{qB}2y}{m}$, $\dot y=\frac{p_y-\frac{qB}2x}{m}$, $\dot p_x=\frac{qB}{2m}(p_y-\tfrac{qB}2x)=\frac{qB}2\dot y$ y $\dot p_y=-\frac{qB}{2m}(p_x+\tfrac{qB}2y)=-\frac{qB}2\dot x$.
Derivando $m\dot x=p_x+\frac{qB}2y$: $m\ddot x=\dot p_x+\frac{qB}2\dot y=qB\dot y$. Igual para $y$: $m\ddot y=\dot p_y-\frac{qB}2\dot x=-qB\dot x$. Es $m\ddot{\mathbf r}=q\mathbf v\times\mathbf B$.

</details>

**6 ★★ · opcional** *(repite la idea de la sección 4)*. Para el oscilador, la solución es $x(t)=x_0\cos\omega t+\frac{p_0}{m\omega}\sin\omega t$, $p(t)=-m\omega x_0\sin\omega t+p_0\cos\omega t$. Calcula el jacobiano $\frac{\partial(x,p)}{\partial(x_0,p_0)}$. Para el amortiguado, $x(t)=e^{-\gamma t}\left[x_0\cos\omega_dt+\frac{p_0/m+\gamma x_0}{\omega_d}\sin\omega_dt\right]$ y $p=m\dot x$, ¿cuánto vale?

<details>
<summary>Solución completa</summary>

Sin amortiguamiento, $\det=\cos^2\omega t+\sin^2\omega t=1$: el mapa conserva el área. Con amortiguamiento, el cálculo da $\det=e^{-2\gamma t}$, que coincide con $\nabla\cdot\mathbf v=-2\gamma$ integrada en el tiempo.

</details>

**7 ★★.** Para $H=\frac{p^2}{2m}+V(q)$, deduce las ecuaciones de Hamilton del principio modificado de la sección 5.

<details>
<summary>Solución completa</summary>

$\delta\int(p\dot q-H)dt=\int\left[\delta p\,\dot q+p\,\delta\dot q-\frac pm\delta p-V'\delta q\right]dt$. Integrando por partes, $\int p\,\delta\dot q\,dt=-\int\dot p\,\delta q\,dt$ (los extremos fijos anulan el término de borde). Queda
$\int\left[\left(\dot q-\frac pm\right)\delta p-(\dot p+V')\delta q\right]dt=0$, de donde $\dot q=\frac pm$ y $\dot p=-V'(q)$.

</details>

**8 ★★★.** Con corchetes de Poisson: (a) verifica $\{x,p_x\}=1$; (b) muestra que $\{L_x,L_y\}=L_z$; (c) para $H=\frac{\mathbf p^2}{2m}+V(r)$ muestra $\{L_z,H\}=0$ y concluye.

<details>
<summary>Pista 1</summary>

$L_z=xp_y-yp_x$. Para (c) usa $\{L_z,\mathbf p^2\}$ y $\{L_z,V(r)\}$ por separado: $L_z$ es la generatriz de rotaciones alrededor de $z$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\{x,p_x\}=\frac{\partial x}{\partial x}\frac{\partial p_x}{\partial p_x}=1$. (b) Con $L_x=yp_z-zp_y$ y $L_y=zp_x-xp_z$, solo sobreviven los términos que acoplan $z$ con $p_z$ y $x$ con $p_x$:
$\{L_x,L_y\}=xp_y-yp_x=L_z$. (c) Explícitamente, $\{L_z,\mathbf p^2\}=p_y\cdot2p_x+(-p_x)\cdot2p_y=0$ y, con $V_x=V'\frac xr$, $V_y=V'\frac yr$,
$\{L_z,V\}=yV_x-xV_y=V'\frac{yx-xy}r=0$. Por tanto $\frac{dL_z}{dt}=\{L_z,H\}=0$: el momento angular se conserva.

</details>

**9 ★★★.** Demuestra $T(E)=\frac{dA}{dE}$ para un movimiento periódico de un grado de libertad. Úsalo para el oscilador y compruébalo numéricamente con el péndulo ($m=\ell=g=1$) a $E=0$, cuyo período es $T=4K\!\left(k=\tfrac1{\sqrt2}\right)\approx7.416$.

<details>
<summary>Pista 1</summary>

Escribe $p=p(q,E)$ en la curva $H=E$ y deriva $A=\oint p\,dq$ respecto de $E$. Sirve $\frac{\partial p}{\partial E}=\left(\frac{\partial H}{\partial p}\right)^{-1}$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{dA}{dE}=\oint\frac{\partial p}{\partial E}dq=\oint\frac{dq}{\partial H/\partial p}=\oint\frac{dq}{\dot q}=\oint dt=T$ (los puntos de retorno, donde $p=0$, no aportan términos de borde). Oscilador: $A=\frac{2\pi E}\omega\Rightarrow T=\frac{2\pi}\omega$.
Péndulo: calculando $A(E)=\oint p\,d\theta$ numéricamente y derivando en $E=0$ sale $7.4163$, que coincide con $4K(1/\sqrt2)$. Cerca del fondo, $A\approx2\pi(E+1)$, el área de la elipse del oscilador.

</details>

**10 ★★★.** Comprueba que $S(q,t)=W(q,E)-Et$ con $\frac{\partial W}{\partial q}=\sqrt{2mE-mkq^2}$ satisface Hamilton-Jacobi para el oscilador, y que $\frac{\partial S}{\partial E}=\beta$ da $q(t)=\sqrt{\frac{2E}k}\sin\omega(t+\beta)$.

<details>
<summary>Solución completa</summary>

$\frac{\partial S}{\partial t}=-E$ y $\frac1{2m}\left(\frac{\partial S}{\partial q}\right)^2+\frac12kq^2=\frac{2mE-mkq^2}{2m}+\frac12kq^2=E$; la suma es cero. Integrando, $W=\frac q2\sqrt{2mE-mkq^2}+\frac E\omega\arcsin\!\left(q\sqrt{\tfrac k{2E}}\right)$,
y $\frac{\partial W}{\partial E}=\frac1\omega\arcsin\!\left(q\sqrt{\tfrac k{2E}}\right)$ (los otros términos se cancelan). Igualando a $t+\beta$: $q=\sqrt{\frac{2E}k}\sin\omega(t+\beta)$.

</details>

## Errores comunes

- **Signos al revés.** Es $\dot q=+\partial H/\partial p$ y $\dot p=-\partial H/\partial q$. Un truco: $\dot p=-\partial H/\partial q$ es "la fuerza es menos el gradiente del potencial".
- **Dejar $\dot q$ dentro de $H$ antes de derivar.** $H$ debe ser función de $(q,p)$. Si derivas respecto de $q$ con $\dot q$ escondido, el resultado es incorrecto.
- **Pensar que dos trayectorias pueden cruzarse en el plano de fases.** Solo ocurre si $H$ depende explícitamente de $t$ (el retrato cambia con el tiempo) o si el espacio está mal elegido (si usas $(q,\dot q)$ con fuerzas que dependen del tiempo).
- **Creer que en un retrato de fase con $E$ constante el "tiempo" no importa.** La curva es el conjunto de estados visitados, pero la velocidad con que se recorre varía: es lenta cerca de los puntos de silla.
- **Olvidar que $\theta$ es periódico.** En el péndulo, los puntos $\theta$ y $\theta+2\pi$ del plano $(\theta,p)$ son el mismo estado físico.

## Quiz

```{quiz} U10 · Ecuaciones de Hamilton y espacio de fases
? Las ecuaciones de Hamilton para un grado de libertad son
- [x] $\dot q=\frac{\partial H}{\partial p}$, $\ \dot p=-\frac{\partial H}{\partial q}$
- [ ] $\dot q=-\frac{\partial H}{\partial p}$, $\ \dot p=\frac{\partial H}{\partial q}$ :: Los signos están al revés.
- [ ] $\dot q=\frac{\partial H}{\partial q}$, $\ \dot p=-\frac{\partial H}{\partial p}$ :: Las variables están cambiadas.
> $\dot q=\partial_pH$ es la definición de $p$; $\dot p=-\partial_qH$ es Euler-Lagrange.

? Para $H=\frac{p^2}{2m}+V(q)$, la ecuación $\dot p=-\partial H/\partial q$ es
- [x] la segunda ley de Newton, $\dot p=-V'(q)$
- [ ] $\dot p=\frac pm$ :: Eso es $\dot q=p/m$.
- [ ] $\dot p=0$ :: Solo si $V$ es constante.
> La fuerza es $-V'(q)$.

? En el retrato de fase de un sistema con $H$ independiente del tiempo, dos trayectorias distintas
- [x] no pueden cruzarse
- [ ] se cruzan en los puntos de equilibrio :: En un equilibrio la trayectoria es un solo punto; no hay cruce.
- [ ] se cruzan en la separatriz :: Se acercan asintóticamente al punto de silla, pero no se cruzan.
> El estado $(q,p)$ determina todo el movimiento.

? Para el péndulo con $m=\ell=g=1$, ¿cuánto vale la energía de la separatriz?
= 1 ~ 0.01
> $E=H(\pi,0)=\frac{0}{2}-\cos\pi=1$.

? La divergencia del campo de velocidades en el espacio de fases, $\nabla\cdot(\dot q,\dot p)$, para un sistema hamiltoniano vale
- [x] cero, así que el área se conserva (Liouville)
- [ ] $-2\gamma$ siempre :: Eso es con amortiguamiento, no hamiltoniano.
- [ ] la energía :: Es un número, no una energía.
> $\partial_q\partial_pH-\partial_p\partial_qH=0$.

? Un oscilador con amortiguamiento $\gamma=0.5$ (con la forma $\ddot x+2\gamma\dot x+\omega_0^2x=0$): ¿en qué factor se reduce el área de una nube de fases después de $t=1$?
= 0.368 ~ 0.01
> $e^{-2\gamma t}=e^{-1}\approx0.368$.

? El área encerrada por la curva de energía $E$ de un oscilador con $\omega=2$ es $A=\pi E$. Su período, $T=dA/dE$, es
= 3.1416 ~ 0.01
> $T=\frac{2\pi}\omega=\pi$.
```

## Tarjetas de repaso

<details>
<summary>Ecuaciones de Hamilton</summary>

$\dot q_j=\partial H/\partial p_j$, $\dot p_j=-\partial H/\partial q_j$, $dH/dt=\partial H/\partial t$. $2n$ ecuaciones de primer orden, equivalentes a las $n$ de Lagrange. Receta: $p=\partial L/\partial\dot q$ → despejar $\dot q$ → $H=\sum p\dot q-L$ en $(q,p)$ → derivar.

</details>

<details>
<summary>Retrato de fase</summary>

Con $H$ sin $t$, las trayectorias son las curvas de nivel $H=E$, y no se cruzan. Mínimo de $H$: equilibrio estable; punto de silla: inestable. Péndulo: libración dentro de la separatriz $p=\pm2m\ell\sqrt{g\ell}\cos\frac\theta2$ ($E=mg\ell$), rotación fuera.

</details>

<details>
<summary>Liouville</summary>

$\nabla\cdot(\dot q,\dot p)=0$: el área (volumen) de fases se conserva. Con disipación $\ddot x+2\gamma\dot x+\dots=0$ el área decae como $e^{-2\gamma t}$.

</details>

<details>
<summary>Principio de Hamilton modificado</summary>

$\delta\int(\sum p\dot q-H)\,dt=0$ con $q$ y $p$ independientes da las dos ecuaciones de Hamilton. *Para profundizar:* Corchetes: $\dot F=\{F,H\}+\partial_tF$; $\{q_i,p_j\}=\delta_{ij}$.

</details>

<details>
<summary>Período desde el área · Hamilton-Jacobi</summary>

*Para profundizar:* $T=dA/dE$ con $A=\oint p\,dq$ (oscilador: $A=2\pi E/\omega$). Hamilton-Jacobi: $\partial_tS+H(q,\partial_qS,t)=0$; $S=W(q,E)-Et$, y $\partial S/\partial E=\beta$ da $q(t)$.

</details>

## Para leer más

- **Goldstein**: el capítulo de las ecuaciones canónicas, en las secciones de las **ecuaciones de Hamilton**, el **principio variacional de Hamilton modificado** y los **corchetes de Poisson**; el capítulo de Hamilton-Jacobi
  para la sección 8.
- **Marion y Hand-Finch**: el capítulo del formalismo hamiltoniano, en la sección del **espacio de fases y el teorema de Liouville**.
- **Kleppner-Kolenkow**: la discusión de energía potencial en una dimensión, en la sección de los **diagramas de energía** (los retratos de fase son su generalización a $(q,p)$).
