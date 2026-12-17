# U02 · Trabajo virtual y principio de D'Alembert

**Tiempo estimado:** 2 h · **Prerrequisitos:** [U01](u01-configuracion-ligaduras.ipynb) (coordenadas generalizadas y tipos de ligaduras) y la sección 2.3 de
[Antes de empezar](nivelacion.ipynb) (velocidad en coordenadas curvilíneas).
**Al terminar podrás:** distinguir fuerzas aplicadas de fuerzas de ligadura, escribir un desplazamiento virtual y diferenciarlo de uno real, hallar
condiciones de equilibrio con el principio del trabajo virtual sin calcular reacciones, definir la fuerza generalizada $Q_j$ y escribir ecuaciones de
movimiento con el principio de D'Alembert (la fuerza de inercia $-m\mathbf a$).

## La idea · 🟢 NÚCLEO

Las fuerzas de ligadura (la normal de un riel, la tensión de un hilo, las fuerzas internas de un sólido) tienen una propiedad que las delata: **no hacen
trabajo** en los movimientos que la ligadura permite. La normal de una superficie lisa es perpendicular a ella; la tensión de un hilo tira igual de
los dos extremos, que se mueven lo mismo. Así que si se suma el trabajo de **todas** las fuerzas en un movimiento compatible con las ligaduras, las de
ligadura se cancelan solas y quedan solo las **aplicadas** (pesos, resortes, fuerzas externas), que son las que se conocen.

Para la estática, eso da el **principio del trabajo virtual**: un sistema está en equilibrio si el trabajo de las fuerzas aplicadas es cero en todo
desplazamiento compatible. D'Alembert dio el paso a la dinámica con un truco: pasar $m\mathbf a$ al otro lado como una fuerza más, la **fuerza de
inercia** $-m\mathbf a$. Con ella, el movimiento se vuelve un problema de "equilibrio" y vale el mismo principio. De ahí salen las ecuaciones de Lagrange
en la [U03](u03-euler-lagrange.ipynb).

## 1. Fuerzas aplicadas y fuerzas de ligadura · 🟢 NÚCLEO

Sobre cada partícula $i$ actúan dos clases de fuerzas: $\mathbf F_i=\mathbf F_i^{(a)}+\mathbf f_i$, las **aplicadas** $\mathbf F_i^{(a)}$, que se conocen de antemano (el peso, un resorte, una fuerza
eléctrica), y las **de ligadura** $\mathbf f_i$, que valen lo que haga falta para que se cumplan las ligaduras y que no se conocen hasta resolver el problema.
Las ligaduras **ideales** son aquellas cuyas fuerzas no hacen trabajo en ningún desplazamiento virtual (sección 2):

$$
\sum_i\mathbf f_i\cdot\delta\mathbf r_i=0 .
$$

| Ligadura | ¿Ideal? | Por qué |
|---|---|---|
| superficie o riel lisos (aunque se muevan) | sí | la normal es perpendicular a la superficie en cada instante |
| hilo o varilla inextensible | sí | la tensión empuja igual y en sentido contrario a los dos extremos, que se mueven igual a lo largo del hilo |
| cuerpo rígido | sí | las fuerzas internas vienen en pares a lo largo de la línea que une las partículas, cuya distancia no cambia |
| rodar sin deslizar | sí | el punto de contacto está quieto: la fricción estática no hace trabajo |
| superficie con fricción de deslizamiento | **no** | la fricción tiene componente a lo largo del movimiento; se trata como fuerza aplicada |

## 2. Desplazamientos virtuales · 🟢 NÚCLEO

Un **desplazamiento virtual** $\delta\mathbf r_i$ es un cambio imaginario e infinitesimal de la configuración, **con el tiempo congelado**, compatible con las ligaduras tal
como están en ese instante. En coordenadas generalizadas,

$$
\delta\mathbf r_i=\sum_{j=1}^n\frac{\partial\mathbf r_i}{\partial q_j}\,\delta q_j ,
$$

sin el término $\frac{\partial\mathbf r_i}{\partial t}dt$ que tiene el desplazamiento real $d\mathbf r_i$. Con ligaduras esclerónomas no hay diferencia. Con reónomas, sí, y es justamente lo que hace
útil el concepto: una cuenta en un aro que gira se mueve **de verdad** en la dirección del giro, y la normal del aro (que la empuja en esa dirección) hace
trabajo **real**; pero un desplazamiento virtual va solo a lo largo del aro congelado, perpendicular a la normal, y el trabajo **virtual** de la normal es cero.
La simulación de la sección 5 lo muestra con números.

## 3. El principio del trabajo virtual · 🟢 NÚCLEO

En equilibrio, cada partícula tiene fuerza total cero, así que $\sum_i\mathbf F_i\cdot\delta\mathbf r_i=0$. Si las ligaduras son ideales, su parte se cae y queda

$$
\boxed{\ \sum_i\mathbf F_i^{(a)}\cdot\delta\mathbf r_i=0\quad\text{para todo desplazamiento virtual}\ }
$$

(y al revés: si esto se cumple y el sistema parte del reposo, se queda quieto). Reemplazando $\delta\mathbf r_i$ con las coordenadas generalizadas,

$$
\sum_i\mathbf F_i^{(a)}\cdot\delta\mathbf r_i=\sum_jQ_j\,\delta q_j,\qquad Q_j=\sum_i\mathbf F_i^{(a)}\cdot\frac{\partial\mathbf r_i}{\partial q_j}.
$$

$Q_j$ es la **fuerza generalizada** asociada a $q_j$: si $q_j$ es una longitud, $Q_j$ es una fuerza; si es un ángulo, un torque. Como las $\delta q_j$ son **independientes**
(eso es lo que ganamos con ligaduras holónomas), el equilibrio exige $Q_j=0$ para cada $j$. Si las fuerzas aplicadas vienen de un potencial,
$Q_j=-\frac{\partial V}{\partial q_j}$, y el equilibrio es un punto crítico de $V(q_1,\dots,q_n)$.

### Ejemplo 1 (gato de tijera)

Un gato de carro tiene forma de rombo con cuatro barras de longitud $\ell$; el tornillo horizontal acerca los dos vértices laterales y el de arriba sostiene
un peso $W$. Con $\theta$ el ángulo de las barras con la horizontal, la distancia horizontal entre vértices es $x=2\ell\cos\theta$ y la altura es $y=2\ell\sin\theta$. El
tornillo tira de los dos vértices con fuerza $F$, así que su trabajo virtual es $-F\,\delta x$ (hace trabajo positivo cuando $x$ disminuye). El peso hace $-W\,\delta y$. Las
fuerzas en las articulaciones y la del suelo no aparecen. Con $\delta x=-2\ell\sin\theta\,\delta\theta$ y $\delta y=2\ell\cos\theta\,\delta\theta$:

$$
2F\ell\sin\theta\,\delta\theta-2W\ell\cos\theta\,\delta\theta=0\qquad\Longrightarrow\qquad F=W\cot\theta .
$$

Con el gato casi plano ($\theta$ pequeño) la fuerza es enorme; por eso cuesta tanto empezar a subir un carro y después se vuelve fácil.

```{code-cell}
:tags: [hide-input]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.3), gridspec_kw={"width_ratios": [1, 1.3]})
th = np.radians(30); l = 1.0
P = np.array([[0, 0], [l*np.cos(th), l*np.sin(th)], [0, 2*l*np.sin(th)], [-l*np.cos(th), l*np.sin(th)], [0, 0]])
a1.plot(P[:, 0], P[:, 1], "-o", color="0.3", lw=3, ms=8)
a1.plot([-l*np.cos(th), l*np.cos(th)], [l*np.sin(th)]*2, color="C1", lw=2, ls="--", label="tornillo")
a1.annotate("", xy=(0, 2*l*np.sin(th) - 0.02), xytext=(0, 2*l*np.sin(th) + 0.45), arrowprops=dict(arrowstyle="-|>", color="C3", lw=2.5))
a1.text(0.06, 2*l*np.sin(th) + 0.3, "W", color="C3", fontsize=12)
for sgn in (1, -1):
    a1.annotate("", xy=(sgn*(l*np.cos(th) - 0.3), l*np.sin(th) + 0.08), xytext=(sgn*l*np.cos(th), l*np.sin(th) + 0.08),
                arrowprops=dict(arrowstyle="-|>", color="C0", lw=2.5))
a1.text(l*np.cos(th) - 0.2, l*np.sin(th) + 0.18, "F", color="C0", fontsize=12)
a1.text(-l*np.cos(th) + 0.12, l*np.sin(th) + 0.18, "F", color="C0", fontsize=12)
a1.annotate("θ", xy=(0.27, 0.06), fontsize=12)
a1.set_xlim(-1.2, 1.2); a1.set_ylim(-0.15, 1.6); a1.set_aspect("equal"); a1.set_xlabel("x (en unidades de ℓ)"); a1.set_ylabel("y (en unidades de ℓ)")
a1.legend(fontsize=8, loc="upper left"); a1.set_title("gato de tijera con θ = 30°", fontsize=10)
t = np.linspace(4, 80, 300)
a2.plot(t, 1 / np.tan(np.radians(t)), "C0", lw=2)
for tt in (10, 30, 60):
    a2.plot(tt, 1 / np.tan(np.radians(tt)), "o", color="C3"); a2.text(tt + 1.5, 1 / np.tan(np.radians(tt)) + 0.3, f"{1/np.tan(np.radians(tt)):.2f}", fontsize=9)
a2.set_ylim(0, 12); a2.set_xlabel("ángulo de las barras θ (grados)"); a2.set_ylabel("F / W")
a2.set_title("fuerza del tornillo por unidad de peso: F/W = cot θ", fontsize=10)
plt.tight_layout(); plt.show()
```

### Ejemplo 2 (equilibrio con potencial)

Una cuenta de masa $m$ resbala sin fricción por un alambre con forma de parábola $y=\frac{x^2}{2a}$ y está unida al origen por un resorte de constante $k$ y longitud natural
cero. Con $x$ como coordenada generalizada, $V(x)=mg\frac{x^2}{2a}+\frac12k\left(x^2+\frac{x^4}{4a^2}\right)$. Entonces $V'(x)=x\left(\frac{mg}a+k+\frac{kx^2}{2a^2}\right)$, que solo se anula en $x=0$: el
único equilibrio es el fondo, y es estable porque $V''(0)>0$. Ni la normal del alambre ni su dirección hicieron falta.

## 4. El principio de D'Alembert · 🟢 NÚCLEO

Fuera del equilibrio, $\mathbf F_i^{(a)}+\mathbf f_i-m_i\mathbf a_i=\mathbf 0$. D'Alembert lee esto como un equilibrio en el que se agregó una fuerza más, la **fuerza de inercia**
$-m_i\mathbf a_i$. Aplicando el mismo argumento (las ligaduras ideales no hacen trabajo virtual):

$$
\boxed{\ \sum_i\big(\mathbf F_i^{(a)}-m_i\mathbf a_i\big)\cdot\delta\mathbf r_i=0\ }
$$

para todo desplazamiento virtual. Es la ecuación de movimiento **sin fuerzas de ligadura**. En coordenadas generalizadas, con $\delta q_j$ independientes, da
una ecuación por cada grado de libertad.

### Ejemplo 3 (máquina de Atwood)

Dos masas $m_1$ y $m_2$ cuelgan de una polea sin masa. Si $m_1$ baja $x$, $m_2$ sube $x$. Con $\delta x$ virtual: $(m_1g-m_1\ddot x)\,\delta x+(-m_2g-m_2\ddot x)\,\delta x=0$, así que

$$
\ddot x=\frac{m_1-m_2}{m_1+m_2}\,g .
$$

La tensión no apareció: se canceló por ser una fuerza de ligadura ideal.

### Ejemplo 4 (cuenta en un aro que gira)

El aro de la U01 (radio $R$, gira con $\omega$ constante alrededor del diámetro vertical). En cilíndricas, la cuenta está en $\rho=R\sin\theta$, $z=-R\cos\theta$, $\phi=\omega t$. Un
desplazamiento virtual mueve $\theta$ con el aro congelado: $\delta\rho=R\cos\theta\,\delta\theta$, $\delta z=R\sin\theta\,\delta\theta$, sin componente en $\phi$. La aceleración en cilíndricas tiene
$a_\rho=\ddot\rho-\rho\omega^2$ y $a_z=\ddot z$ (la componente $a_\phi$ no importa, porque $\delta\phi=0$). D'Alembert, con el peso como única fuerza aplicada:

$$
-mg\,\delta z-m(a_\rho\,\delta\rho+a_z\,\delta z)=0 .
$$

Derivando $\rho$ y $z$ y simplificando ($\cos^2+\sin^2=1$), $a_\rho\,\delta\rho+a_z\,\delta z=R^2\left(\ddot\theta-\omega^2\sin\theta\cos\theta\right)\delta\theta$, y queda

$$
\ddot\theta=\omega^2\sin\theta\cos\theta-\frac gR\sin\theta .
$$

Los equilibrios ($\ddot\theta=0$ con $\dot\theta=0$) son $\theta=0$ y, si $\omega^2>g/R$, $\cos\theta=\frac{g}{\omega^2R}$: al girar rápido, la cuenta sube a un lado. La normal, que tiene
componentes en $\rho$, $z$ **y** $\phi$, nunca hizo falta.

## 5. Simulación: trabajo real y trabajo virtual de la normal · 🟢 NÚCLEO

La cuenta del ejemplo 4 con $R=0.2$ m, $g=9.8$ m/s² y $\dot\theta(0)=0$. Por encima de $\omega_c=\sqrt{g/R}=7$ rad/s aparece el equilibrio fuera del fondo. A la derecha, dos
cantidades por unidad de $mgR$: la **energía** $E=T+V$, que **cambia**, porque la normal empuja la cuenta en la dirección del giro y hace trabajo real (el
motor que mantiene $\omega$ constante pone o quita esa energía), y la combinación $h=E-mR^2\omega^2\sin^2\theta$, que se conserva. Esa $h$ es el hamiltoniano de la
[U09](u09-hamilton-legendre.ipynb): no siempre es la energía.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

def dibujar_aro(omega=10.0, theta0=30.0):
    R, g = 0.2, 9.8
    f = lambda t, y: [y[1], omega**2 * np.sin(y[0]) * np.cos(y[0]) - g / R * np.sin(y[0])]
    s = solve_ivp(f, (0, 4), [np.radians(theta0), 0.0], max_step=0.002, rtol=1e-10, atol=1e-10)
    th, om = s.y
    E = (0.5 * R**2 * (om**2 + omega**2 * np.sin(th)**2) - g * R * np.cos(th)) / (g * R)
    h = (0.5 * R**2 * om**2 - 0.5 * R**2 * omega**2 * np.sin(th)**2 - g * R * np.cos(th)) / (g * R)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.4))
    a1.plot(s.t, np.degrees(th), "C0", lw=1.5, label="θ(t)")
    a1.axhline(0, color="k", lw=1, ls=":", label="equilibrio θ = 0")
    if omega**2 * R > g:
        te = np.degrees(np.arccos(g / (omega**2 * R)))
        a1.axhline(te, color="C3", lw=1.2, ls="--", label=f"equilibrio cos θ = g/ω²R ({te:.1f}°)")
        a1.axhline(-te, color="C3", lw=1.2, ls="--")
    a1.set_xlabel("t (s)"); a1.set_ylabel("θ (grados)"); a1.set_ylim(-100, 100); a1.legend(fontsize=8, loc="lower right")
    a1.set_title(f"ω = {omega:.1f} rad/s  (ω_c = {np.sqrt(g/R):.1f} rad/s)", fontsize=10)
    a2.plot(s.t, E, "C1", lw=1.8, label="E = T + V  (cambia: la normal hace trabajo real)")
    a2.plot(s.t, h, "C2", lw=1.8, label="h = E − mR²ω² sin²θ  (constante)")
    a2.set_xlabel("t (s)"); a2.set_ylabel("energía / (m g R)")
    lo, hi = min(E.min(), h.min()), max(E.max(), h.max())
    a2.set_ylim(lo - 0.25 * (hi - lo + 0.2), hi + 0.6 * (hi - lo + 0.2)); a2.legend(fontsize=8, loc="upper right")
    a2.set_title(f"trabajo real de la normal hasta ahora: {E[-1] - E[0]:+.3f} mgR (su trabajo virtual es 0)", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_aro()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_aro, omega=FloatSlider(min=0, max=15, step=0.1, value=10, description="ω (rad/s)"),
         theta0=FloatSlider(min=-90, max=90, step=1, value=30, description="θ(0) (°)"));
```

**Para explorar:**

1. Con $\omega=0$ el aro está quieto: $E=h$ y las dos son constantes. Es el péndulo.
2. Con $\omega=5$ rad/s (menor que $\omega_c$), la cuenta oscila alrededor del fondo; con $\omega=10$ rad/s, alrededor de $\pm60.7°$.
3. Pon $\theta(0)$ justo en el equilibrio ($61°$ con $\omega=10$): la cuenta casi no se mueve y $E$ casi no cambia.

## 6. Hacia las ecuaciones de Lagrange · 🔵 PROFUNDIZACIÓN

En coordenadas generalizadas, el término de inercia de D'Alembert se puede escribir **solo con la energía cinética**. Con
$\delta\mathbf r_i=\sum_j\frac{\partial\mathbf r_i}{\partial q_j}\delta q_j$, hace falta $\sum_im_i\mathbf a_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}$, y dos identidades de la regla de la cadena,

$$
\frac{\partial\mathbf v_i}{\partial\dot q_j}=\frac{\partial\mathbf r_i}{\partial q_j},\qquad\frac{d}{dt}\frac{\partial\mathbf r_i}{\partial q_j}=\frac{\partial\mathbf v_i}{\partial q_j},
$$

dan (la cuenta completa está en la U03)

$$
\sum_im_i\mathbf a_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}=\frac{d}{dt}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j}.
$$

Así, D'Alembert se vuelve $\frac{d}{dt}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j}=Q_j$ para cada $j$: las **ecuaciones de Lagrange** con fuerzas generalizadas. Puedes comprobarlo con el
ejemplo 4: $T=\frac12mR^2(\dot\theta^2+\omega^2\sin^2\theta)$ y $Q_\theta=-mgR\sin\theta$ dan la misma ecuación.

## Ejercicios

**1 ★.** Usa el trabajo virtual para deducir la ley de la palanca: una barra rígida con apoyo en un punto, una fuerza $F_1$ a distancia $a$ y una fuerza $F_2$ a distancia $b$ del
otro lado, ambas perpendiculares a la barra.

<details>
<summary>Solución completa</summary>

Si la barra gira $\delta\theta$, los puntos de aplicación se mueven $a\,\delta\theta$ y $b\,\delta\theta$ en sentidos opuestos: $F_1a\,\delta\theta-F_2b\,\delta\theta=0$, así que $F_1a=F_2b$. La reacción del apoyo
no hace trabajo virtual porque su punto no se mueve.

</details>

**2 ★.** Un polipasto tiene $n$ tramos de cuerda que sostienen la polea de abajo, de la que cuelga un peso $W$. ¿Qué fuerza hay que hacer en el extremo libre?

<details>
<summary>Pista 1</summary>

Si el peso sube $\delta y$, cada uno de los $n$ tramos se acorta $\delta y$, así que el extremo libre recorre $n\,\delta y$.

</details>

<details>
<summary>Solución completa</summary>

$F\cdot n\,\delta y-W\,\delta y=0$: $F=W/n$. Se gana fuerza a costa de recorrido.

</details>

**3 ★★.** Un gato de tijera sostiene $W=5000$ N. ¿Qué fuerza hace el tornillo con $\theta=15°$ y con $\theta=45°$?

<details>
<summary>Solución completa</summary>

$F=W\cot\theta$: $18\,660$ N con $15°$ y $5000$ N con $45°$.

</details>

**4 ★★.** Una escalera de longitud $\ell$ y peso $W$ (en su centro) se apoya en un suelo y una pared lisos, formando un ángulo $\alpha$ con el suelo. Una cuerda horizontal une su pie
con la pared. Halla la tensión de la cuerda con el trabajo virtual.

<details>
<summary>Pista 1</summary>

Con $\alpha$ como coordenada: el pie está a $x=\ell\cos\alpha$ de la pared y el centro a una altura $y=\frac\ell2\sin\alpha$. Las normales no hacen trabajo virtual; la cuerda tira del pie
hacia la pared con fuerza $T$.

</details>

<details>
<summary>Solución completa</summary>

$-W\,\delta y-T\,\delta x=0$ con $\delta y=\frac\ell2\cos\alpha\,\delta\alpha$ y $\delta x=-\ell\sin\alpha\,\delta\alpha$: $-\frac{W\ell}2\cos\alpha+T\ell\sin\alpha=0$, así que $T=\frac W2\cot\alpha$. Por Newton habría que plantear
tres ecuaciones con las dos normales.

</details>

**5 ★★ ⏭️** *(repite el ejemplo de la nivelación).* Dos bloques de $3$ kg y $m_2$ están en planos inclinados de $30°$ y $60°$ unidos por una cuerda sobre la cumbre. ¿Qué $m_2$
los deja en equilibrio?

<details>
<summary>Solución completa</summary>

$m_1\sin30°=m_2\sin60°$: $m_2=3\cdot\frac{0.5}{0.866}\approx1.73$ kg.

</details>

**6 ★★.** Un péndulo de longitud $\ell$ y masa $m$ recibe en la masa una fuerza horizontal constante $F$. (a) Halla la fuerza generalizada $Q_\theta$. (b) Halla el ángulo de
equilibrio. ¿Es un torque?

<details>
<summary>Solución completa</summary>

(a) Con $\mathbf r=(\ell\sin\theta,-\ell\cos\theta)$, $\frac{\partial\mathbf r}{\partial\theta}=\ell(\cos\theta,\sin\theta)$ y $\mathbf F^{(a)}=(F,-mg)$: $Q_\theta=F\ell\cos\theta-mg\ell\sin\theta$. Sí: es el torque total respecto al
soporte. (b) $Q_\theta=0$: $\tan\theta=F/(mg)$.

</details>

**7 ★★.** Con el principio de D'Alembert, halla la aceleración de una máquina de Atwood con $m_1=3$ kg y $m_2=2$ kg, y luego la tensión (esta sí, con Newton para una sola masa).

<details>
<summary>Solución completa</summary>

$\ddot x=\frac{1}{5}g=1.96$ m/s². Para $m_2$: $T-m_2g=m_2\ddot x$, así que $T=2(9.8+1.96)=23.5$ N. El método analítico da el movimiento; las fuerzas de ligadura se calculan
después, si hacen falta.

</details>

**8 ★★.** Con D'Alembert, halla la ecuación de una cuenta que resbala sin fricción por una varilla **horizontal** que gira con $\omega$ constante alrededor de un eje vertical
que pasa por un extremo. Resuélvela si parte del reposo relativo en $r_0$.

<details>
<summary>Pista 1</summary>

En polares, $a_r=\ddot r-r\omega^2$, y el desplazamiento virtual es $\delta r$ a lo largo de la varilla congelada. El peso es vertical: no hace trabajo virtual.

</details>

<details>
<summary>Solución completa</summary>

$-m(\ddot r-r\omega^2)\,\delta r=0$: $\ddot r=\omega^2r$, con solución $r=r_0\cosh\omega t$. La varilla empuja la cuenta en la dirección del giro (la normal tiene componente $\phi$) y hace trabajo
real, aunque su trabajo virtual sea cero: la energía cinética de la cuenta crece sin límite.

</details>

**9 ★★★.** El soporte de un péndulo tiene aceleración horizontal constante $A$. Con D'Alembert, (a) halla la ecuación de $\theta$; (b) el ángulo de equilibrio; (c) la
frecuencia de las oscilaciones pequeñas alrededor de él.

<details>
<summary>Pista 1</summary>

La aceleración de la masa es la del soporte, $(A,0)$, más la del péndulo. El término $-m(A,0)\cdot\delta\mathbf r$ actúa como una "gravedad horizontal".

</details>

<details>
<summary>Pista 2</summary>

Junta el peso y la fuerza de inercia del soporte en una gravedad efectiva $\mathbf g_{\text{ef}}=(-A,-g)$, de magnitud $\sqrt{g^2+A^2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\ell\ddot\theta=-g\sin\theta-A\cos\theta$. (b) $\tan\theta_e=-A/g$: el péndulo se inclina hacia atrás. (c) Es un péndulo en la gravedad efectiva: $\omega=\sqrt{\frac{\sqrt{g^2+A^2}}{\ell}}$. Es lo que
le pasa a un adorno colgado del espejo de un carro que acelera.

</details>

**10 ★★★.** En el ejemplo 4, la normal tiene una componente en la dirección $\phi$, $N_\phi=m(\rho\ddot\phi+2\dot\rho\dot\phi)=2m\omega\dot\rho$. (a) Muestra que su potencia es $\frac{d}{dt}\left(m\omega^2\rho^2\right)$.
(b) Explica con eso por qué $h=E-mR^2\omega^2\sin^2\theta$ se conserva.

<details>
<summary>Solución completa</summary>

(a) La velocidad en $\phi$ es $\rho\omega$, así que $P=N_\phi\rho\omega=2m\omega^2\rho\dot\rho=\frac{d}{dt}(m\omega^2\rho^2)$ (las componentes en $\rho$ y $z$ de la normal son perpendiculares al aro y a la velocidad
relativa, y no contribuyen). (b) $\frac{dE}{dt}=P=\frac{d}{dt}(mR^2\omega^2\sin^2\theta)$, así que $E-mR^2\omega^2\sin^2\theta$ es constante. Es la curva verde de la simulación.

</details>

## Errores comunes

- **Incluir la normal o la tensión en el trabajo virtual.** Si la ligadura es ideal, su trabajo virtual es cero; meterla solo agrega incógnitas.
- **Confundir trabajo virtual con trabajo real.** Con ligaduras reónomas (un aro que gira), la normal sí hace trabajo real y la energía no se conserva.
- **Olvidar que las $\delta q_j$ deben ser independientes.** Si se usan coordenadas que no lo son (por ejemplo, las dos alturas de la Atwood), hay que
  relacionar primero sus variaciones con la ligadura.
- **Meter la fricción como ligadura ideal.** La fricción de deslizamiento hace trabajo: va con las fuerzas aplicadas.

## Quiz

```{quiz} U02 · Trabajo virtual y D'Alembert
? Un desplazamiento virtual se diferencia de uno real en que
- [x] se hace con el tiempo congelado
- [ ] es más grande :: Ambos son infinitesimales.
- [ ] viola las ligaduras :: Las respeta, tal como están en ese instante.
> $\delta\mathbf r=\sum\frac{\partial\mathbf r}{\partial q_j}\delta q_j$, sin el término $\frac{\partial\mathbf r}{\partial t}dt$.

? ¿Cuál de estas fuerzas **no** es de una ligadura ideal?
- [x] La fricción de un bloque que desliza sobre una mesa
- [ ] La tensión de un hilo inextensible :: Su trabajo virtual total es cero.
- [ ] La normal de un riel liso :: Es perpendicular al desplazamiento virtual.
> La fricción de deslizamiento hace trabajo y va con las fuerzas aplicadas.

? Un polipasto con $4$ tramos de cuerda sostiene $800$ N. ¿Qué fuerza, en N, hay que hacer?
= 200
> $F=W/n$.

? En el principio de D'Alembert, la "fuerza de inercia" de la partícula $i$ es
- [x] $-m_i\mathbf a_i$
- [ ] $m_i\mathbf g$ :: Esa es el peso, una fuerza aplicada.
- [ ] la fuerza de ligadura :: Las fuerzas de ligadura ideales desaparecen del principio.
> $\sum(\mathbf F^{(a)}-m\mathbf a)\cdot\delta\mathbf r=0$.

? Si $q$ es un ángulo, la fuerza generalizada $Q$ tiene unidades de
- [x] torque (N·m)
- [ ] fuerza (N) :: $Q\,\delta q$ es un trabajo, y $\delta q$ no tiene unidades.
- [ ] energía por segundo :: Eso sería una potencia.
> $Q_j\,\delta q_j$ tiene unidades de trabajo.

? En la cuenta sobre el aro que gira (ejemplo 4), con $\omega^2R>g$, ¿cuánto vale $\cos\theta$ en el equilibrio fuera del fondo si $\omega^2R=2g$?
= 0.5
> $\cos\theta=\frac{g}{\omega^2R}=\frac12$: $\theta=60°$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Ligadura ideal</summary>

Sus fuerzas no hacen trabajo virtual: $\sum\mathbf f_i\cdot\delta\mathbf r_i=0$. Superficies lisas (aun móviles), hilos y varillas, cuerpo rígido, rodar sin deslizar. La fricción de
deslizamiento no.

</details>

<details>
<summary>🃏 Desplazamiento virtual</summary>

$\delta\mathbf r_i=\sum_j\frac{\partial\mathbf r_i}{\partial q_j}\delta q_j$, con $t$ congelado. Con ligaduras reónomas, distinto del real: la normal de un aro que gira hace trabajo real pero no virtual.

</details>

<details>
<summary>🃏 Trabajo virtual</summary>

Equilibrio $\iff\sum\mathbf F^{(a)}\cdot\delta\mathbf r=0\iff Q_j=0$, con $Q_j=\sum\mathbf F^{(a)}_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}$. Conservativo: $\partial V/\partial q_j=0$. Gato de tijera: $F=W\cot\theta$.

</details>

<details>
<summary>🃏 D'Alembert</summary>

$\sum(\mathbf F_i^{(a)}-m_i\mathbf a_i)\cdot\delta\mathbf r_i=0$: dinámica sin fuerzas de ligadura. Atwood: $\ddot x=\frac{m_1-m_2}{m_1+m_2}g$.

</details>

<details>
<summary>🃏 Hacia Lagrange</summary>

$\sum m\mathbf a\cdot\frac{\partial\mathbf r}{\partial q_j}=\frac{d}{dt}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j}$, así que D'Alembert da $\frac{d}{dt}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j}=Q_j$.

</details>

## Para leer más

- **Goldstein** (en el Drive): el primer capítulo, en la sección del **principio de D'Alembert** y la deducción de las ecuaciones de Lagrange.
- **Kleppner-Kolenkow** y **French** (*Newtonian Mechanics*): los capítulos de sistemas no inerciales, para la fuerza de inercia del ejercicio 9.
- Lecturas estándar que no tienes: Lanczos, *The Variational Principles of Mechanics*, el capítulo del **principio de los trabajos virtuales** y el de D'Alembert (la
  exposición más clara de por qué la fuerza de inercia vuelve la dinámica un problema de equilibrio); Marion y Thornton, el capítulo de Lagrange y Hamilton.
