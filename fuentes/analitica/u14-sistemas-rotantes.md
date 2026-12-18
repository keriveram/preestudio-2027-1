# U14 · Sistemas rotantes y fuerzas ficticias

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U03](u03-euler-lagrange.ipynb) (la cuenta en el aro que gira), [U09](u09-hamilton-legendre.ipynb) ($H=T_2-T_0+V$ y por qué $H\neq E$), el producto vectorial
y, para el ejemplo del péndulo, [Oscilaciones U01](../oscilaciones/u01-osciladores-libres.ipynb).
**Al terminar podrás:** relacionar derivadas temporales en un sistema inercial y en uno que rota, deducir las fuerzas centrífuga, de Coriolis y de Euler, escribir el lagrangiano y el hamiltoniano en un sistema rotante, explicar con ellos
el péndulo de Foucault y la desviación de los cuerpos que caen en la Tierra y, si te sobra tiempo, el teorema de Larmor y los puntos de Lagrange.

## La idea · Esencial

Todo laboratorio terrestre es un sistema de referencia que **gira** (una vez por día). Los ejes fijos a un trompo, una lámina o una nave también giran. Las leyes de Newton valen en un sistema inercial; en uno rotante hay que agregar a la ecuación
términos que *parecen fuerzas* (nada las ejerce, y no hay "reacción") pero que cambian el movimiento observado: la fuerza centrífuga que te empuja hacia afuera en una curva, la de Coriolis que hace girar los huracanes, la de Euler cuando la rotación se acelera.
En Mecánica Analítica hay una ventaja: no hace falta memorizarlas, porque el lagrangiano de la [U03](u03-euler-lagrange.ipynb) las produce solo, y el hamiltoniano de la [U09](u09-hamilton-legendre.ipynb) explica por qué en un sistema rotante $H$ se conserva pero **no es** la energía.
Esta unidad es también el puente al cuerpo rígido: los ejes fijos al cuerpo de la [U15](u15-cuerpo-rigido.ipynb) son un sistema rotante.

## 1. Velocidad angular y ejes fijos al cuerpo · Esencial

Sean $S$ un sistema inercial y $S'$ otro, con el mismo origen, que rota respecto a $S$. Una rotación infinitesimal alrededor del eje $\hat{\mathbf n}$ por un ángulo $d\theta$ lleva cada punto $\mathbf r$ a $\mathbf r+d\theta\,\hat{\mathbf n}\times\mathbf r$.
Definimos el **vector velocidad angular** $\boldsymbol\omega=\dot\theta\,\hat{\mathbf n}$ (dirección: el eje; módulo: la rapidez de giro; sentido: la regla de la mano derecha). Un vector $\mathbf A$ fijo en $S'$ cambia en $S$ solo por la rotación: $\left(\frac{d\mathbf A}{dt}\right)_S=\boldsymbol\omega\times\mathbf A$.
Si además $\mathbf A$ se mueve respecto a $S'$ se suman los dos efectos:

$$
\boxed{\ \left(\frac{d\mathbf A}{dt}\right)_{S}=\left(\frac{d\mathbf A}{dt}\right)_{S'}+\boldsymbol\omega\times\mathbf A\ }
$$

Es la identidad central de la unidad. Se puede ver con matrices: si $R(t)$ lleva coordenadas de $S'$ a $S$, entonces $\dot RR^T$ es antisimétrica y es la matriz del producto vectorial con $\boldsymbol\omega$ (ejercicio 3 comprueba la rotación alrededor de $z$; para un eje cualquiera sale igual).
Hay que distinguir siempre **qué base se usa para escribir las componentes**: el vector $\boldsymbol\omega$ puede describirse en los ejes del laboratorio o en los del cuerpo, y la fórmula vale en cualquiera de los dos mientras se sea consistente. Los ejes fijos al cuerpo serán el lenguaje de las ecuaciones de Euler de la [U15](u15-cuerpo-rigido.ipynb).

> **Conexión con Cálculo Vectorial.** Para un cuerpo que rota, $\mathbf v=\boldsymbol\omega\times\mathbf r$ y su **rotacional** es $\nabla\times\mathbf v=2\boldsymbol\omega$: el rotacional de un campo de velocidades mide el doble de la velocidad angular local. Es la razón por la que un corcho en un fluido gira
> si el rotacional es distinto de cero (ver [divergencia y rotacional](../vectorial/u08-divergencia-rotacional.ipynb)).

## 2. Las fuerzas ficticias · Esencial

Sea $\mathbf r$ la posición medida desde un origen común y $\boldsymbol\omega(t)$ la velocidad angular de $S'$. Aplicando la identidad dos veces, con $\mathbf v'$ y $\mathbf a'$ la velocidad y la aceleración medidas en $S'$:

$$
\mathbf v_S=\mathbf v'+\boldsymbol\omega\times\mathbf r,\qquad
\boxed{\ \mathbf a_S=\mathbf a'+2\,\boldsymbol\omega\times\mathbf v'+\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)+\dot{\boldsymbol\omega}\times\mathbf r\ }
$$

(se comprueba con SymPy, ejercicio 3). En $S$ vale $m\mathbf a_S=\mathbf F$; pasando los términos extra al lado derecho, la ecuación **en el sistema rotante** es

$$
m\mathbf a'=\mathbf F\;\underbrace{-\,2m\,\boldsymbol\omega\times\mathbf v'}_{\text{Coriolis}}\;\underbrace{-\,m\,\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)}_{\text{centrífuga}}\;\underbrace{-\,m\,\dot{\boldsymbol\omega}\times\mathbf r}_{\text{Euler}} .
$$

| Fuerza | Fórmula | Dirección y rasgos |
|---|---|---|
| **Centrífuga** | $m\omega^2\boldsymbol\rho$ (con $\boldsymbol\rho$ la distancia perpendicular al eje) | hacia afuera del eje, crece con $\rho$, existe aunque la partícula esté quieta en $S'$; deriva del potencial $-\frac12m\omega^2\rho^2$ |
| **Coriolis** | $-2m\,\boldsymbol\omega\times\mathbf v'$ | perpendicular a $\mathbf v'$ y a $\boldsymbol\omega$; solo actúa si la partícula se mueve en $S'$; **no hace trabajo** ($\perp\mathbf v'$); en el hemisferio norte desvía hacia la derecha |
| **Euler** | $-m\,\dot{\boldsymbol\omega}\times\mathbf r$ | solo si la rotación se acelera; es transversal (tangencial) |

Son *ficticias* porque no las ejerce ningún objeto y no tienen reacción; pero son tan *reales* como la gravedad para quien está dentro (como la gravedad, son proporcionales a $m$, así que la aceleración que producen es independiente de la masa).
Cuando el origen del sistema rotante se acelera, se suma un cuarto término, $-m\mathbf A_0$, el de una nave que arranca.

## 3. Lagrangiano y hamiltoniano en un sistema rotante · Esencial

En vez de recordar las tres fuerzas, se usa el método de siempre: se escribe la energía cinética con la velocidad **inercial** $\mathbf v_S=\mathbf v'+\boldsymbol\omega\times\mathbf r$ y se expresa todo en las coordenadas del sistema rotante:

$$
L=\tfrac12m\left|\mathbf v'+\boldsymbol\omega\times\mathbf r\right|^2-V(\mathbf r)=\underbrace{\tfrac12mv'^2}_{T_2}+\underbrace{m\,\mathbf v'\cdot(\boldsymbol\omega\times\mathbf r)}_{T_1}+\underbrace{\tfrac12m\left|\boldsymbol\omega\times\mathbf r\right|^2}_{T_0}-V .
$$

Es la descomposición $T=T_2+T_1+T_0$ de la [U01](u01-configuracion-ligaduras.ipynb): la ligadura "el sistema gira" es reónoma, así que aparecen $T_1$ y $T_0$. Las ecuaciones de Lagrange en las coordenadas cartesianas $\mathbf r$ del sistema rotante dan exactamente la ecuación de la sección 2 (ejercicio 5): $T_0$ produce la centrífuga, $T_1$ el Coriolis (y el Euler si $\boldsymbol\omega$ depende del tiempo).
El momento canónico y el hamiltoniano son

$$
\mathbf p=m(\mathbf v'+\boldsymbol\omega\times\mathbf r),\qquad
\boxed{\ H=\frac{p^2}{2m}-\boldsymbol\omega\cdot(\mathbf r\times\mathbf p)+V=\tfrac12mv'^2-\tfrac12m\left|\boldsymbol\omega\times\mathbf r\right|^2+V\ }
$$

(la segunda forma es $T_2-T_0+V$ de la [U09](u09-hamilton-legendre.ipynb)). Tres lecturas útiles:

- **$\mathbf p$ es el momento *inercial*.** Aunque las coordenadas son las del sistema rotante, $\mathbf p=m\mathbf v_S$: las magnitudes canónicas "recuerdan" el movimiento visto desde afuera.
- **$H=H_{S}-\boldsymbol\omega\cdot\mathbf L$.** El hamiltoniano en el sistema rotante es la energía inercial menos $\boldsymbol\omega\cdot\mathbf L$: por eso $H\neq E$.
- **Constante de Jacobi.** Si $\boldsymbol\omega$ es constante y $V$ no depende del tiempo en $S'$, $H$ se conserva: $\frac12mv'^2+V-\frac12m\omega^2\rho^2=\text{constante}$. La energía *del sistema rotante* $\frac12mv'^2+V$ **no** se conserva; la centrífuga hace trabajo.
  La [U03](u03-euler-lagrange.ipynb) ya lo vio con la cuenta en el aro que gira.

## 4. Simulación: lo que se ve desde un carrusel · Esencial

Una plataforma gira con velocidad angular $\omega$ (positiva: sentido antihorario). Desde un punto a distancia $r_0$ del centro se lanza una bolita sin fricción **hacia el borde, con velocidad $v$ medida desde la plataforma**. A la izquierda, el movimiento visto desde afuera
(sistema inercial): una **recta**, porque no hay fuerzas. A la derecha, el mismo movimiento visto desde la plataforma: una curva, que hacia donde curva la explican Coriolis y centrífuga. Los puntos marcan los mismos instantes en las dos vistas.

```{code-cell}
:tags: [hide-input]
def carrusel(omega=0.8, v=1.0, r0=1.0):
    RP = 4.0                                         # radio de la plataforma
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 5.0))
    # inercial: posición (r0 + v t, omega r0 t)   (la velocidad inercial es v + omega x r)
    A, B, C = v**2 + (omega * r0) ** 2, 2 * r0 * v, r0**2 - RP**2
    tf = (-B + np.sqrt(B**2 - 4 * A * C)) / (2 * A)
    t = np.linspace(0, tf, 400)
    x, y = r0 + v * t, omega * r0 * t
    xr = np.cos(omega * t) * x + np.sin(omega * t) * y          # coordenadas en la plataforma: R(−ωt)
    yr = -np.sin(omega * t) * x + np.cos(omega * t) * y
    marcas = np.linspace(0, tf, 7)
    xm, ym = r0 + v * marcas, omega * r0 * marcas
    xrm = np.cos(omega * marcas) * xm + np.sin(omega * marcas) * ym
    yrm = -np.sin(omega * marcas) * xm + np.cos(omega * marcas) * ym
    ang = np.linspace(0, 2 * np.pi, 200)
    for ax in (a1, a2):
        ax.plot(RP * np.cos(ang), RP * np.sin(ang), "0.6", lw=1.2)
        ax.plot(0, 0, "k+", ms=10); ax.set_aspect("equal"); ax.set_xlim(-4.6, 4.6); ax.set_ylim(-4.6, 4.6)
        ax.set_xlabel("x"); ax.set_ylabel("y")
    a1.plot(x, y, "C0", lw=2); a1.plot(xm, ym, "o", color="C3", ms=6)
    for k_, (xx, yy) in enumerate(zip(xm, ym)):
        a1.text(xx + 0.1, yy + 0.15, str(k_), fontsize=8)
        a1.plot([0, RP * np.cos(omega * marcas[k_])], [0, RP * np.sin(omega * marcas[k_])], color="C1", lw=0.8, alpha=0.5)
    a1.set_title("sistema inercial: la bolita va en línea recta\n(las rayas naranja son una marca fija de la plataforma)", fontsize=9)
    a2.plot(xr, yr, "C0", lw=2); a2.plot(xrm, yrm, "o", color="C3", ms=6)
    for k_, (xx, yy) in enumerate(zip(xrm, yrm)):
        a2.text(xx + 0.1, yy + 0.15, str(k_), fontsize=8)
    cor = 2 * omega * v; cen = omega**2 * r0
    a2.set_title(f"sistema de la plataforma: a(t=0): Coriolis = {cor:.2f} (lateral), centrífuga = {cen:.2f} (radial)", fontsize=9)
    plt.tight_layout(); plt.show()

carrusel()
```

```{code-cell}
:tags: [interactivo]
interact(carrusel, omega=FloatSlider(min=-1.5, max=1.5, step=0.1, value=0.8, description="ω"),
         v=FloatSlider(min=0.3, max=3.0, step=0.1, value=1.0, description="v"),
         r0=FloatSlider(min=0.0, max=3.0, step=0.1, value=1.0, description="r₀"));
```

**Para explorar:**

1. Con $\omega>0$ (antihorario) y la bolita lanzada hacia afuera, la curva en la plataforma se desvía hacia la **derecha** de la dirección de movimiento (en la vista de la plataforma, hacia abajo). Con $\omega<0$ se desvía hacia la izquierda: es la regla "derecha en el hemisferio norte, izquierda en el sur".
2. Pon $r_0=0$: parte del centro, sin centrífuga al inicio, y la curva se abre en espiral: primero domina Coriolis y, al alejarse, crece la centrífuga.
3. Con $v$ pequeño: la bolita casi solo conserva su velocidad inercial $\omega r_0$, perpendicular al radio, y se aleja del centro en la plataforma. En la plataforma su distancia al centro crece como $r_0\sqrt{1+\omega^2t^2}$ (ejercicio 4).

## 5. La Tierra como sistema rotante · Esencial

La Tierra gira con $\omega=7.292\times10^{-5}$ rad/s (una vuelta cada día sideral, $23$ h $56$ min). Sus efectos son pequeños, pero medibles.

**Centrífuga y gravedad aparente.** Un objeto en reposo en la superficie siente $\mathbf g_{\text{ef}}=\mathbf g-\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf R)$. En el ecuador, $\omega^2R_T=0.0339$ m/s² $=0.35\,\%$ de $g$. Con esa corrección
(y el achatamiento, que aumenta $R$) $g$ en el ecuador vale $\approx9.78$ y en los polos $\approx9.83$ m/s². Si la Tierra girara con período $2\pi\sqrt{R_T/g}=84.4$ min, los objetos en el ecuador flotarían.

**Coriolis y huracanes.** La componente de $\boldsymbol\omega$ vertical a la latitud $\lambda$ es $\omega\sin\lambda$: un objeto que se mueve horizontalmente se desvía hacia la **derecha** en el hemisferio norte (izquierda en el sur) con una aceleración lateral $2\omega v\sin\lambda$. El aire que entra hacia un centro de baja presión se desvía y forma
remolinos antihorarios en el hemisferio norte (horarios en el sur). No existe en el ecuador, de ahí que los ciclones no nazcan a menos de $\sim5°$ de él.

**Un proyectil.** Un obús lanzado con $v=800$ m/s que vuela $40$ s a latitud $45°$ se desvía lateralmente $\omega\sin\lambda\,v\,t^2=66$ m: lo que los artilleros del siglo XX tuvieron que corregir.

**Caída libre.** Sea $x$ el este, $y$ el norte y $z$ la vertical local, con $\boldsymbol\omega=\omega(0,\cos\lambda,\sin\lambda)$. En una caída desde el reposo, a primer orden en $\omega$, $\mathbf v\approx-gt\,\hat{\mathbf z}$ y la aceleración de Coriolis es $-2\boldsymbol\omega\times\mathbf v=2g\,t\,\omega\cos\lambda\,\hat{\mathbf x}$.
Integrando dos veces: desviación hacia el **este**

$$
\Delta x=\frac13\,\omega g\cos\lambda\;t^3,\qquad t=\sqrt{2h/g}
$$

Desde una torre de $h=100$ m en Bogotá ($\lambda\approx4.65°$) la desviación es de $2.2$ cm hacia el este; a $45°$, de $1.6$ cm (ejercicio 2). Fue una de las primeras pruebas directas de la rotación de la Tierra (Guglielmini, Reich), aunque la desviación es tan pequeña que costó medirla.

## 6. El péndulo de Foucault · Esencial

Un péndulo largo que oscila con ángulos pequeños en el plano horizontal $(x,y)$ de un laboratorio terrestre ve, además de la restitución de la gravedad, la fuerza de Coriolis. Solo importa la componente vertical de $\boldsymbol\omega$ (la horizontal produce una fuerza vertical que la tensión absorbe a primer orden): $\omega_z=\omega\sin\lambda$. Las ecuaciones de movimiento en el plano son

$$
\ddot x=-\Omega_0^2x+2\omega_z\dot y,\qquad \ddot y=-\Omega_0^2y-2\omega_z\dot x,\qquad\Omega_0^2=\frac g\ell .
$$

Con $z=x+iy$ se vuelven una sola ecuación, $\ddot z+2i\omega_z\dot z+\Omega_0^2z=0$, y la sustitución $z=e^{-i\omega_zt}f(t)$ la lleva a $\ddot f+\left(\Omega_0^2+\omega_z^2\right)f=0$. La solución que parte de $x=x_0$ en reposo es

$$
\boxed{\ z(t)=x_0\,e^{-i\omega_zt}\cos\Omega t,\qquad\Omega=\sqrt{\Omega_0^2+\omega_z^2}\approx\Omega_0\ }
$$

Es una oscilación **en una línea** (el $\cos\Omega t$) cuya dirección gira a la velocidad angular $-\omega_z$, es decir, en sentido **horario** en el hemisferio norte, con período

$$
T_F=\frac{2\pi}{\omega\sin\lambda}=\frac{23.93\ \text{h}}{\sin\lambda}
$$

| Lugar | Latitud | $T_F$ |
|---|---|---|
| Polo Norte | $90°$ | $23.9$ h |
| París | $48.9°$ | $31.8$ h |
| Bogotá | $4.65°$ | $295$ h $\approx12.3$ días |
| Ecuador | $0°$ | no gira |

Es independiente de $\ell$ y de la amplitud. Los modos son oscilaciones circulares con frecuencias $\Omega_0\pm\omega_z$: la rotación de la Tierra **separa** (desdobla) los dos modos circulares, y la suma de las dos es la oscilación lineal que gira, como si fuera un par de osciladores acoplados con pulsaciones.

> **Conexión con Oscilaciones y Ondas.** El plano de Foucault que gira es el **batido** entre dos modos circulares de frecuencias $\Omega_0\pm\omega_z$ (superposición de dos osciladores con frecuencias cercanas, la [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb)). La velocidad con que rota el plano
> es la mitad de la diferencia de frecuencias entre los modos.

El proyecto de Foucault de Newtoniana es el ejemplo ideal: se mide $T_F$ y se obtiene $\sin\lambda$, es decir, la latitud, **sin mirar el cielo**. Para ver el efecto en pocas oscilaciones la simulación exagera la rotación: $\varepsilon=\omega_z/\Omega_0$.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp
from scipy.signal import argrelmax

def foucault(eps=0.08):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1, 1.1]})
    w = eps                                        # Ω0 = 1, x0 = 1
    tmax = np.pi / eps                             # la línea gira 180°
    def rhs(t, y):
        x, yy, vx, vy = y
        return [vx, vy, -x + 2 * w * vy, -yy - 2 * w * vx]
    sol = solve_ivp(rhs, [0, tmax], [1, 0, 0, 0], rtol=1e-10, atol=1e-12, dense_output=True)
    t = np.linspace(0, tmax, 20000)
    x, y, _, _ = sol.sol(t)
    Om = np.sqrt(1 + w**2)
    za = np.exp(-1j * w * t) * np.cos(Om * t)
    a1.plot(x, y, "C0", lw=0.6, label="integración numérica")
    a1.plot(za.real, za.imag, "C3", lw=0.5, ls=":", label=r"$e^{-i\omega_zt}\cos\Omega t$")
    a1.plot(0, 0, "k+", ms=8); a1.set_aspect("equal"); a1.set_xlim(-1.15, 1.15); a1.set_ylim(-1.15, 1.15)
    a1.set_xlabel("x"); a1.set_ylabel("y"); a1.legend(fontsize=8, loc="upper right")
    a1.set_title(f"trayectoria de la lenteja, ε = ω_z/Ω₀ = {eps:.2f}", fontsize=10)
    r = np.hypot(x, y)
    idx = argrelmax(r, order=20)[0]
    ang0 = np.arctan2(y[idx], x[idx])
    ang0 = ang0 - np.pi * np.round(ang0 / np.pi)      # la recta no tiene sentido: ángulo módulo π
    ang = 0.5 * np.unwrap(2 * ang0)
    a2.plot(t[idx], np.degrees(ang), "o", color="C0", ms=5, label="plano de oscilación (medido)")
    a2.plot(t, -np.degrees(w * t), "C3", lw=1.6, ls="--", label=r"$-\omega_z\,t$")
    a2.set_xlabel("t  (unidades de 1/Ω₀)"); a2.set_ylabel("ángulo del plano (grados)")
    a2.set_ylim(-190, 20); a2.set_yticks(np.arange(-180, 1, 30)); a2.legend(fontsize=8, loc="upper right")
    a2.set_title(f"el plano gira a −ω_z: período de giro T_F = {2 * np.pi / eps:.0f} (= 2π/ω_z)", fontsize=10)
    plt.tight_layout(); plt.show()

foucault()
```

```{code-cell}
:tags: [interactivo]
interact(foucault, eps=FloatSlider(min=0.02, max=0.3, step=0.01, value=0.08, description="ε = ω_z/Ω₀"));
```

**Para explorar:**

1. Con $\varepsilon=0.08$ el plano gira $-180°$ en $t=\pi/\varepsilon\approx39$ unidades, unas $6$ oscilaciones. Los puntos medidos caen sobre la recta $-\omega_zt$ y la trayectoria numérica coincide con la fórmula analítica.
2. En el eje vertical hay un signo menos: horario (hemisferio norte). Para el sur, $\omega_z<0$ y el giro es antihorario.
3. Cambiar $\varepsilon$ cambia solo cuán rápido gira el plano, no la forma de la oscilación (siempre una línea que rota). Con Bogotá, $\varepsilon=\frac{\omega\sin\lambda}{\Omega_0}$; para un péndulo de $\ell=10$ m ($\Omega_0=0.99$ rad/s), $\varepsilon\approx6\times10^{-6}$.

## 7. Teorema de Larmor y puntos de Lagrange · Para profundizar

**Larmor.** Una carga $q$ en un campo magnético $\mathbf B$ siente $q\mathbf v\times\mathbf B$, que tiene la forma del Coriolis: en un sistema que rota con $\boldsymbol\Omega_L=-\frac{q}{2m}\mathbf B$ el término de Coriolis $-2m\boldsymbol\Omega_L\times\mathbf v'=-q\mathbf v'\times\mathbf B$ **cancela** la fuerza magnética, y solo queda la centrífuga
$O(B^2)$ (ejercicio 9). Es una forma de ver que, para campos débiles, el efecto de $\mathbf B$ sobre un átomo es una rotación del sistema a la frecuencia de Larmor $\omega_L=\frac{qB}{2m}$; la base clásica del efecto Zeeman.

**Puntos de Lagrange.** En el problema restringido de tres cuerpos (dos masas $m_1>m_2$ en órbita circular y una partícula de prueba), en el sistema que rota con las dos masas hay un potencial efectivo $V-\frac12m\omega^2\rho^2$ con **cinco puntos de equilibrio**: tres sobre la línea que une las masas
($L_1$, $L_2$, $L_3$, inestables) y dos ($L_4$, $L_5$) en los vértices de triángulos equiláteros. Estos últimos son estables, a pesar de ser máximos del potencial efectivo (¡el Coriolis los estabiliza!), si $\frac{m_1}{m_2}>24.96$.
Esto ocurre para Sol-Júpiter (los asteroides troyanos), Sol-Tierra y Tierra-Luna. Para el Sol y la Tierra, $L_1$ y $L_2$ están a $\approx1.5$ millones de km de la Tierra, cerca del radio de Hill $R\left(\frac{m_2}{3m_1}\right)^{1/3}$; en $L_2$ se coloca el telescopio James Webb (ejercicio 10).

## Ejercicios

**1 ★.** (a) ¿Cuánto vale la aceleración centrífuga en el ecuador terrestre y qué fracción de $g$ es? (b) ¿En cuánto tiempo debería girar la Tierra para que en el ecuador no hubiera peso? ($R_T=6.371\times10^6$ m, $g=9.81$ m/s²).

<details>
<summary>Solución completa</summary>

(a) $\omega^2R_T=(7.292\times10^{-5})^2\cdot6.371\times10^6=0.0339$ m/s², que es $0.35\,\%$ de $g$. (b) Sin peso cuando $\omega^2R_T=g$: $T=\frac{2\pi}\omega=2\pi\sqrt{\frac{R_T}g}\approx5060$ s $=84.4$ min (la misma que el período de una órbita rasante).

</details>

**2 ★.** Se suelta una piedra desde $100$ m en Bogotá ($\lambda=4.65°$ N). ¿Cuánto se desvía y hacia dónde? Repite a $45°$.

<details>
<summary>Solución completa</summary>

$t=\sqrt{2h/g}=4.52$ s y $\Delta x=\frac13\omega g\cos\lambda\,t^3=\frac13\cdot7.292\times10^{-5}\cdot9.81\cdot\cos\lambda\cdot92.1\approx0.0220\cos\lambda$ m. En Bogotá, $2.2$ cm; a $45°$, $1.6$ cm. Siempre hacia el **este**: la piedra parte con la velocidad tangencial de la cima, que es mayor que la de la base.

</details>

**3 ★★.** Con $\boldsymbol\omega=\dot\theta\,\hat{\mathbf z}$, escribe $\mathbf r_S=R_z(\theta)\mathbf r'$ y muestra que $\mathbf a_S=\mathbf a'+2\boldsymbol\omega\times\mathbf v'+\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r')+\dot{\boldsymbol\omega}\times\mathbf r'$ (con las componentes de $\mathbf a_S$ escritas en la base rotante).

<details>
<summary>Pista 1</summary>

Deriva dos veces $R_z(\theta(t))\,\mathbf r'(t)$ y usa $\dot R_zR_z^T\mathbf u=\dot\theta\,\hat{\mathbf z}\times\mathbf u$.

</details>

<details>
<summary>Solución completa</summary>

Una derivada: $\mathbf v_S=\dot R_z\mathbf r'+R_z\mathbf v'=R_z\left(\mathbf v'+\boldsymbol\omega\times\mathbf r'\right)$ porque $R_z^T\dot R_z$ aplicado a un vector es $\boldsymbol\omega\times$. Una segunda derivada, aplicando de nuevo la regla a $\mathbf v'+\boldsymbol\omega\times\mathbf r'$:
$\mathbf a_S=R_z\left[\left(\mathbf a'+\dot{\boldsymbol\omega}\times\mathbf r'+\boldsymbol\omega\times\mathbf v'\right)+\boldsymbol\omega\times\left(\mathbf v'+\boldsymbol\omega\times\mathbf r'\right)\right]$, que reordena a la fórmula. SymPy confirma la igualdad componente a componente.

</details>

**4 ★★.** En un carrusel que gira con $\omega$ constante, una bolita está quieta respecto al suelo (inercial) y es observada desde la plataforma, a distancia $r_0$ del centro con velocidad inercial $\omega r_0$ perpendicular al radio. Muestra que su distancia al centro, vista desde la plataforma, es $r(t)=r_0\sqrt{1+\omega^2t^2}$ y verifica que la trayectoria cumple $\mathbf a'=-2\boldsymbol\omega\times\mathbf v'-\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r')$.

<details>
<summary>Solución completa</summary>

En el sistema inercial la bolita sigue $\mathbf r_S=(r_0,\ \omega r_0t)$ (velocidad constante $\omega r_0\hat{\mathbf y}$) y $|\mathbf r_S|=r_0\sqrt{1+\omega^2t^2}$, que no cambia al rotar los ejes. Las coordenadas en la plataforma son $\mathbf r'=R_z(-\omega t)\mathbf r_S$. La verificación de la ecuación de movimiento (sin otras fuerzas) es un ejercicio de derivación que SymPy resuelve: $\mathbf a'+2\boldsymbol\omega\times\mathbf v'+\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r')=0$.

</details>

**5 ★★.** Escribe $L$ de una partícula libre ($V=0$) en un sistema que rota con $\boldsymbol\omega=\omega\hat{\mathbf z}$ constante, usando coordenadas cartesianas $(x,y,z)$ del sistema rotante. Obtén las ecuaciones de Lagrange, identifica cada término, y halla $H$.

<details>
<summary>Solución completa</summary>

$L=\frac m2\left[(\dot x-\omega y)^2+(\dot y+\omega x)^2+\dot z^2\right]$. $p_x=m(\dot x-\omega y)$, $p_y=m(\dot y+\omega x)$. $\frac{d}{dt}p_x=\frac{\partial L}{\partial x}$ da $m\ddot x-m\omega\dot y=m\omega(\dot y+\omega x)$, es decir $\ddot x=2\omega\dot y+\omega^2x$; análogamente $\ddot y=-2\omega\dot x+\omega^2y$ y $\ddot z=0$.
Los términos $\omega^2x$ y $\omega^2y$ son la centrífuga, y $\pm2\omega\dot y$, $\mp2\omega\dot x$, la de Coriolis. $H=\frac{p^2}{2m}-\omega(xp_y-yp_x)=\frac12m\dot r'^2-\frac12m\omega^2(x^2+y^2)$: se conserva y no es la energía en el sistema rotante.

</details>

**6 ★★.** Deduce el período de giro del plano del péndulo de Foucault, calcula el valor en Bogotá y en París, y explica por qué en el ecuador no gira.

<details>
<summary>Solución completa</summary>

De $z=x_0e^{-i\omega_zt}\cos\Omega t$, el plano gira a $-\omega_z$ con $\omega_z=\omega\sin\lambda$, así que $T_F=\frac{2\pi}{\omega\sin\lambda}=\frac{23.93\text{ h}}{\sin\lambda}$. Bogotá: $\frac{23.93}{\sin4.65°}=295$ h $=12.3$ días. París ($48.85°$): $31.8$ h. En el ecuador $\sin\lambda=0$: el eje de rotación es horizontal, la componente vertical de $\boldsymbol\omega$ es nula y el plano no gira.

</details>

**7 ★★ · opcional** *(aplica la misma fórmula a otro caso)*. Un proyectil con $v=800$ m/s vuela $40$ s en latitud $45°$ N. ¿Cuánto se desvía lateralmente por Coriolis? ¿Y si dispara hacia el sur?

<details>
<summary>Solución completa</summary>

La aceleración lateral es $2\omega v\sin\lambda$ (siempre a la derecha de la velocidad en el hemisferio norte), y a segundo orden la desviación es $\omega v\sin\lambda\,t^2=7.29\times10^{-5}\cdot800\cdot0.707\cdot1600=66$ m. Disparando al sur, la derecha es el oeste: se desvía hacia el oeste con el mismo valor. (Para el movimiento este-oeste aparece además un efecto vertical, el de Eötvös.)

</details>

**8 ★★.** Una cuenta de masa $m$ se desliza sin fricción en una varilla que gira con $\omega$ constante en un plano horizontal. Con $L=\frac12m(\dot r^2+\omega^2r^2)$, obtén la ecuación de movimiento, la solución desde el reposo en $r_0$ y el hamiltoniano. ¿Se conserva? ¿Es la energía?

<details>
<summary>Solución completa</summary>

$m\ddot r=m\omega^2r$ (la centrífuga). Con $r(0)=r_0$ y $\dot r(0)=0$: $r(t)=r_0\cosh\omega t$ (crece exponencialmente). $H=\frac12m\dot r^2-\frac12m\omega^2r^2$, que vale $-\frac12m\omega^2r_0^2$ en todo instante: se conserva, pero **no** es la energía inercial $\frac12m(\dot r^2+\omega^2r^2)$, que aumenta (la varilla le transfiere energía a la cuenta). Es el ejemplo de la tabla de la [U09](u09-hamilton-legendre.ipynb), "$H$ se conserva, $H\neq E$".

</details>

**9 ★★★.** Muestra que la fuerza magnética $q\mathbf v'\times\mathbf B$ se cancela con el término de Coriolis en un sistema que rota con $\boldsymbol\Omega=-\frac{q}{2m}\mathbf B$, y que lo que queda es de orden $B^2$. Calcula $\omega_L$ para un electrón en $B=1$ T.

<details>
<summary>Solución completa</summary>

La ecuación en el sistema rotante es $m\mathbf a'=q\mathbf v'\times\mathbf B-2m\boldsymbol\Omega\times\mathbf v'-m\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r')$. Con $\boldsymbol\Omega=-\frac q{2m}\mathbf B$: $-2m\boldsymbol\Omega\times\mathbf v'=q\mathbf B\times\mathbf v'=-q\mathbf v'\times\mathbf B$, que cancela el primer término. Queda $m\mathbf a'=-m\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r')$, proporcional a $B^2$. $\omega_L=\frac{eB}{2m_e}=\frac{1.602\times10^{-19}}{2\cdot9.109\times10^{-31}}=8.79\times10^{10}$ rad/s.

</details>

**10 ★★★.** (a) Para el sistema Sol-Tierra, calcula el radio de Hill $R\left(\frac{m_2}{3m_1}\right)^{1/3}$ con $R=1.496\times10^{8}$ km y $\frac{m_2}{m_1+m_2}=3.003\times10^{-6}$, y compáralo con la posición exacta de $L_1$ ($1.4916\times10^6$ km). (b) ¿Es estable $L_4$ en el sistema Tierra-Luna ($m_T/m_L=81.3$)?

<details>
<summary>Solución completa</summary>

(a) $R\left(\frac{3.003\times10^{-6}}{3}\right)^{1/3}=1.496\times10^8\cdot0.010004=1.4966\times10^6$ km, a $0.3\,\%$ del valor exacto de $L_1$ (resolver el equilibrio colineal numéricamente da $1.4916\times10^6$ km). $L_2$ está a $1.5015\times10^6$ km. (b) La condición de estabilidad es $27\mu(1-\mu)<1$ con $\mu=\frac{m_2}{m_1+m_2}$, es decir $\frac{m_1}{m_2}>24.96$. Con $81.3>24.96$, $L_4$ y $L_5$ del sistema Tierra-Luna son estables.

</details>

## Errores comunes

- **Tratar la centrífuga como "la reacción" a la centrípeta.** La centrípeta es una fuerza real (tensión, gravedad) en el sistema inercial; la centrífuga solo existe en el sistema rotante. Nunca se suman las dos en el mismo análisis.
- **Olvidar que Coriolis depende de la velocidad *relativa al sistema rotante*.** Un objeto quieto en la plataforma no siente Coriolis; si se mueve, sí.
- **Pensar que Coriolis hace trabajo.** Es perpendicular a $\mathbf v'$; no cambia $\frac12mv'^2$. La centrífuga sí puede hacerlo.
- **Aplicar $\boldsymbol\omega\times$ a un vector y olvidar el término $\dot{\boldsymbol\omega}\times\mathbf r$.** Con $\omega$ constante desaparece, pero un carrusel que arranca o frena tiene fuerza de Euler.
- **Creer que $H$ es la energía en el sistema rotante.** $H=T_2-T_0+V$: se conserva, pero no coincide con $E$ ni con la energía inercial.

## Quiz

```{quiz} U14 · Sistemas rotantes y fuerzas ficticias
? La relación entre las derivadas de un vector $\mathbf A$ en un sistema inercial $S$ y uno rotante $S'$ es
- [x] $(d\mathbf A/dt)_S=(d\mathbf A/dt)_{S'}+\boldsymbol\omega\times\mathbf A$
- [ ] $(d\mathbf A/dt)_S=(d\mathbf A/dt)_{S'}-\boldsymbol\omega\cdot\mathbf A$ :: Es un producto vectorial, no un producto punto.
- [ ] $(d\mathbf A/dt)_S=(d\mathbf A/dt)_{S'}$ :: Eso solo vale si $S'$ no rota.
> Un vector fijo en $S'$ cambia en $S$ por $\boldsymbol\omega\times\mathbf A$.

? La fuerza de Coriolis sobre una partícula de masa $m$ y velocidad $\mathbf v'$ en un sistema que rota con $\boldsymbol\omega$ es
- [x] $-2m\,\boldsymbol\omega\times\mathbf v'$
- [ ] $-m\,\boldsymbol\omega\times\mathbf r$ :: No tiene la velocidad ni el factor 2.
- [ ] $m\omega^2\boldsymbol\rho$ :: Esa es la centrífuga.
> Es perpendicular a $\mathbf v'$.

? ¿Cuál de las tres fuerzas ficticias no realiza trabajo en el sistema rotante?
- [x] La de Coriolis
- [ ] La centrífuga :: Deriva de un potencial y sí cambia la energía cinética.
- [ ] La de Euler :: Es tangencial y sí puede realizar trabajo.
> Es perpendicular a la velocidad.

? En un sistema que rota con $\boldsymbol\omega$ constante y un potencial $V$ estático, la cantidad que se conserva es
- [x] $H=\frac12mv'^2-\frac12m|\boldsymbol\omega\times\mathbf r|^2+V$
- [ ] $\frac12mv'^2+V$ :: La centrífuga hace trabajo y la cambia.
- [ ] $\mathbf p=m\mathbf v'$ :: En el sistema rotante el momento canónico es $m(\mathbf v'+\boldsymbol\omega\times\mathbf r)$.
> $H=T_2-T_0+V$ y $\partial_tL=0$.

? ¿En cuántos minutos debería dar una vuelta la Tierra para que un objeto en el ecuador no tuviera peso? ($R=6371$ km, $g=9.81$ m/s²)
= 84.4 ~ 0.5
> $T=2\pi\sqrt{R/g}=5063$ s $=84.4$ min.

? El plano de oscilación de un péndulo de Foucault en el hemisferio norte gira
- [x] en sentido horario, con período $23.93\,\text{h}/\sin\lambda$
- [ ] en sentido antihorario, con período $24\,\text{h}$ :: El período depende de la latitud y el giro es horario en el norte.
- [ ] no gira si es suficientemente largo :: La rotación es independiente de la longitud.
> $\omega_z=\omega\sin\lambda$.

? ¿Cuántas horas tarda el plano del péndulo de Foucault en dar una vuelta a latitud $30°$?
= 47.9 ~ 0.1
> $T_F=23.93/\sin30°=47.87$ h.

? Una piedra se suelta desde una torre en el hemisferio norte. La desviación por Coriolis es hacia
- [x] el este
- [ ] el oeste :: La piedra conserva la velocidad tangencial mayor de la cima.
- [ ] el norte :: Con la aceleración $2g\,t\,\omega\cos\lambda$ solo en la dirección este.
> $\Delta x=\frac13\omega g\cos\lambda\,t^3$.
```

## Tarjetas de repaso

<details>
<summary>Derivada en sistema rotante</summary>

$(d\mathbf A/dt)_S=(d\mathbf A/dt)_{S'}+\boldsymbol\omega\times\mathbf A$. $\mathbf v_S=\mathbf v'+\boldsymbol\omega\times\mathbf r$.

</details>

<details>
<summary>Fuerzas ficticias</summary>

$m\mathbf a'=\mathbf F-2m\boldsymbol\omega\times\mathbf v'-m\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)-m\dot{\boldsymbol\omega}\times\mathbf r$: Coriolis (no hace trabajo), centrífuga ($m\omega^2\rho$ hacia afuera), Euler (si $\omega$ cambia).

</details>

<details>
<summary>Lagrangiano rotante</summary>

$L=\frac12m|\mathbf v'+\boldsymbol\omega\times\mathbf r|^2-V$ ($T_2+T_1+T_0$). $\mathbf p=m(\mathbf v'+\boldsymbol\omega\times\mathbf r)$, $H=\frac{p^2}{2m}-\boldsymbol\omega\cdot\mathbf L+V=T_2-T_0+V$: se conserva, no es $E$.

</details>

<details>
<summary>La Tierra</summary>

$\omega=7.29\times10^{-5}$ rad/s. Centrífuga ecuatorial $0.034$ m/s² ($0.35\,\%$ de $g$). Caída libre: $\Delta x=\frac13\omega g\cos\lambda\,t^3$ al este. Lateral: $2\omega v\sin\lambda$ a la derecha (norte).

</details>

<details>
<summary>Péndulo de Foucault · Para profundizar: Larmor y Lagrange</summary>

$z=x_0e^{-i\omega\sin\lambda\,t}\cos\Omega t$: el plano gira $-\omega\sin\lambda$; $T_F=23.93\text{ h}/\sin\lambda$ (Bogotá $295$ h). *Para profundizar:* Larmor: $\boldsymbol\Omega_L=-\frac q{2m}\mathbf B$ anula la fuerza magnética a primer orden. $L_4,L_5$ estables si $m_1/m_2>24.96$.

</details>

## Para leer más

- **Goldstein**: el capítulo de los sistemas de coordenadas rotantes (la sección de **la fuerza de Coriolis y los efectos terrestres**, la **ecuación de movimiento en un sistema rotante** y el **péndulo de Foucault**); en el de las ecuaciones canónicas, el **teorema de Larmor**.
- **Marion y Hand-Finch**: el capítulo de sistemas de referencia no inerciales, en las secciones de la **velocidad y aceleración en sistemas rotantes**, **la fuerza de Coriolis**, **el péndulo de Foucault** y **los puntos de Lagrange** (restringido de tres cuerpos).
- **Kleppner-Kolenkow**: el capítulo de sistemas no inerciales y fuerzas ficticias, en las secciones de la **fuerza centrífuga**, la **fuerza de Coriolis** y los **efectos de la rotación terrestre**.
- **French**, *Newtonian Mechanics*: el capítulo de sistemas de referencia en rotación, en la sección del **péndulo de Foucault**.
