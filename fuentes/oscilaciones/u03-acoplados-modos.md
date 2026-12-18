# U03 · Dos osciladores acoplados: modos normales

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U01](u01-osciladores-libres.ipynb), valores y vectores propios (sección 2.5 de
[Antes de empezar](nivelacion.ipynb) y el [mini-repaso de sistemas lineales](../modulo0/repasos/sistemas-valores-propios.ipynb)) y la identidad de suma a
producto (sección 2.4 de Antes de empezar).
**Al terminar podrás:** plantear las ecuaciones de dos osciladores acoplados, encontrar sus modos normales por simetría y con el método matricial
(el determinante secular), escribir cualquier movimiento como superposición de modos a partir de las condiciones iniciales, y explicar las
pulsaciones y el intercambio de energía.

## La idea · 🟢 NÚCLEO

Cuelga dos péndulos iguales y únelos con un resorte suave. Aparta uno y suéltalo: oscila, pero poco a poco se va quedando quieto mientras el otro
empieza a oscilar; luego la energía regresa. El movimiento de cada péndulo parece complicado. Sin embargo, hay dos formas muy simples de mover el
sistema: los dos péndulos **juntos**, en fase (el resorte no se estira, cada péndulo oscila como si estuviera solo), o en **oposición** (el resorte se estira
y comprime, y la oscilación es más rápida). Esos son los **modos normales**: movimientos en los que todo oscila a una sola frecuencia. Cualquier otro
movimiento es una **suma** de los dos modos, y lo que se ve como intercambio de energía son las pulsaciones entre dos frecuencias cercanas.

Encontrar los modos es un problema de **valores y vectores propios**. El curso real dedica a esto dos clases: la primera con el sistema concreto y la
segunda con el método matricial, que es el que sirve para tres, diez o mil osciladores.

## 1. Las ecuaciones de movimiento · 🟢 NÚCLEO

Dos masas $m$ entre dos paredes, unidas por tres resortes: $k$ a la izquierda, $\kappa$ en el medio (el **acople**) y $k$ a la derecha. Con $x_1$, $x_2$ los
desplazamientos desde el equilibrio, el resorte del medio se estira $x_2-x_1$:

$$
m\ddot x_1=-kx_1+\kappa(x_2-x_1),\qquad m\ddot x_2=-kx_2-\kappa(x_2-x_1).
$$

Cada ecuación tiene la otra coordenada: están **acopladas**. Dos péndulos de largo $L$ unidos por un resorte dan exactamente las mismas ecuaciones, con
$k$ reemplazada por $mg/L$ (para ángulos pequeños). Y dos circuitos LC que comparten un condensador, también (ejercicio 5).

```{code-cell}
:tags: [hide-input]
def resorte(ax, x0, x1, y=0.0, vueltas=7, alto=0.12, **kw):
    xs = np.linspace(x0, x1, 2 * vueltas + 3); ys = np.full_like(xs, y)
    ys[1:-1:2] += alto; ys[2:-1:2] -= alto; ys[1] = ys[-2] = y
    ax.plot(xs, ys, **kw)

fig, axs = plt.subplots(1, 2, figsize=(12.5, 2.6))
for ax, (s, titulo) in zip(axs, [(+1, "modo 1 (en fase): ω₁ = √(k/m)"), (-1, "modo 2 (en oposición): ω₂ = √((k+2κ)/m)")]):
    d = 0.35; p1, p2 = 1.5 + d, 3.5 + s * d
    ax.fill_between([-0.15, 0], -0.5, 0.5, color="0.6"); ax.fill_between([5, 5.15], -0.5, 0.5, color="0.6")
    resorte(ax, 0, p1 - 0.25, color="k", lw=1.3); resorte(ax, p1 + 0.25, p2 - 0.25, color="C3", lw=1.6)
    resorte(ax, p2 + 0.25, 5, color="k", lw=1.3)
    for p in (p1, p2):
        ax.add_patch(plt.Rectangle((p - 0.25, -0.25), 0.5, 0.5, color="C0"))
    for p0, p in ((1.5, p1), (3.5, p2)):
        ax.plot([p0, p0], [-0.45, 0.45], "k:", lw=1)
        ax.annotate("", xy=(p, 0.4), xytext=(p0, 0.4), arrowprops=dict(arrowstyle="->", color="C2", lw=2))
    ax.text(2.6, -0.45, "κ", color="C3", ha="center"); ax.text(0.7, -0.45, "k", ha="center"); ax.text(4.35, -0.45, "k", ha="center")
    ax.set_xlim(-0.3, 5.3); ax.set_ylim(-0.6, 0.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(titulo, fontsize=10)
plt.tight_layout(); plt.show()
```

Líneas punteadas: posiciones de equilibrio; flechas verdes: desplazamientos en un instante. En el modo 1 el resorte del medio (rojo) no cambia de
largo; en el modo 2 se estira el doble de lo que se mueve cada masa.

## 2. Los modos por simetría · 🟢 NÚCLEO

Suma y resta las dos ecuaciones:

$$
m(\ddot x_1+\ddot x_2)=-k(x_1+x_2),\qquad m(\ddot x_1-\ddot x_2)=-(k+2\kappa)(x_1-x_2).
$$

Las combinaciones $q_1=\frac{x_1+x_2}2$ y $q_2=\frac{x_1-x_2}2$ cumplen ecuaciones **desacopladas**, cada una de un oscilador simple:

$$
\ddot q_1=-\omega_1^2q_1,\quad\omega_1=\sqrt{\frac km};\qquad\ddot q_2=-\omega_2^2q_2,\quad\omega_2=\sqrt{\frac{k+2\kappa}{m}} .
$$

$q_1$ y $q_2$ son las **coordenadas normales**. Deshaciendo el cambio ($x_1=q_1+q_2$, $x_2=q_1-q_2$), el movimiento general es

$$
\begin{pmatrix}x_1\\x_2\end{pmatrix}=C_1\begin{pmatrix}1\\1\end{pmatrix}\cos(\omega_1t+\varphi_1)+C_2\begin{pmatrix}1\\-1\end{pmatrix}\cos(\omega_2t+\varphi_2).
$$

Cuatro constantes, que salen de las cuatro condiciones iniciales ($x_1,x_2,\dot x_1,\dot x_2$ en $t=0$). Un **modo normal** es lo que pasa si solo una de las $C$ es distinta
de cero: todas las coordenadas oscilan con la **misma frecuencia**, en fase o en oposición, con una razón de amplitudes fija (aquí $1:1$ y $1:-1$).

## 3. El método matricial · 🟢 NÚCLEO

La simetría no siempre se ve. El método general escribe el sistema con matrices:

$$
M\ddot{\mathbf x}=-K\mathbf x,\qquad M=\begin{pmatrix}m&0\\0&m\end{pmatrix},\qquad K=\begin{pmatrix}k+\kappa&-\kappa\\-\kappa&k+\kappa\end{pmatrix}.
$$

$M$ es la **matriz de masas** y $K$ la **matriz de rigidez** (simétrica: el resorte del medio jala a cada masa con la misma fuerza). Un modo normal es una
solución $\mathbf x=\mathbf a\cos(\omega t+\varphi)$ con un vector fijo $\mathbf a$. Sustituyendo, $-\omega^2M\mathbf a=-K\mathbf a$:

$$
(K-\omega^2M)\,\mathbf a=\mathbf 0 .
$$

Un sistema homogéneo tiene soluciones $\mathbf a\neq\mathbf0$ solo si su matriz es singular:

$$
\det(K-\omega^2M)=0\qquad\text{(determinante secular)}.
$$

Es un polinomio en $\omega^2$ de grado igual al número de osciladores. Sus raíces son las **frecuencias normales** al cuadrado y, para cada una, los
vectores $\mathbf a$ del núcleo son las **formas de los modos**. Con masas iguales es exactamente el problema de valores propios de $K/m$.

### Ejemplo 1 (el sistema simétrico, ahora con matrices)

$\det\begin{pmatrix}k+\kappa-m\omega^2&-\kappa\\-\kappa&k+\kappa-m\omega^2\end{pmatrix}=(k+\kappa-m\omega^2)^2-\kappa^2=0$, así que $k+\kappa-m\omega^2=\pm\kappa$: $m\omega^2=k$ o $m\omega^2=k+2\kappa$. Para $m\omega_1^2=k$, la
primera fila de $(K-\omega^2M)\mathbf a=0$ es $\kappa a_1-\kappa a_2=0$: $\mathbf a=(1,1)$. Para $m\omega_2^2=k+2\kappa$: $-\kappa a_1-\kappa a_2=0$, $\mathbf a=(1,-1)$. Lo mismo que por simetría.

### Ejemplo 2 (masas distintas: aquí la simetría no ayuda)

Masas $m$ y $2m$, tres resortes iguales $k$. $K=\begin{pmatrix}2k&-k\\-k&2k\end{pmatrix}$, $M=\begin{pmatrix}m&0\\0&2m\end{pmatrix}$. Con $u=m\omega^2/k$:

$$
\det\begin{pmatrix}2-u&-1\\-1&2-2u\end{pmatrix}=(2-u)(2-2u)-1=2u^2-6u+3=0\quad\Longrightarrow\quad u=\frac{3\mp\sqrt3}{2}=0.634,\ 2.366 .
$$

De la primera fila, $a_2=(2-u)a_1$: el modo lento es $\mathbf a_1=(1,\ 1.366)$ (en fase, la masa pesada se mueve más) y el rápido $\mathbf a_2=(1,\ -0.366)$ (en
oposición, la liviana se mueve más). Los dos vectores **no** son perpendiculares en el sentido usual, pero sí con el "peso" de las masas:
$\mathbf a_1^TM\mathbf a_2=m(1)(1)+2m(1.366)(-0.366)=0$.

En Python, el problema $K\mathbf a=\omega^2M\mathbf a$ lo resuelve `scipy.linalg.eigh(K, M)` (la `h` es por "hermítica": aprovecha que $K$ y $M$ son simétricas).

```{code-cell}
from scipy.linalg import eigh

m, k = 1.0, 1.0
K = np.array([[2 * k, -k], [-k, 2 * k]])
M = np.array([[m, 0], [0, 2 * m]])
w2, A = eigh(K, M)                       # valores propios ω² y vectores propios (columnas)
for i in range(2):
    a = A[:, i] / A[0, i]                # normalizado con a₁ = 1
    print(f"modo {i+1}: ω = {np.sqrt(w2[i]):.4f} √(k/m),  forma a = ({a[0]:.3f}, {a[1]:.3f})")
print("a₁ᵀ M a₂ =", round(A[:, 0] @ M @ A[:, 1], 12))
```

### Las condiciones iniciales

El movimiento general es $\mathbf x(t)=\sum_nC_n\mathbf a_n\cos(\omega_nt+\varphi_n)$. Si el sistema parte del reposo, $\varphi_n=0$ y $\mathbf x(0)=\sum_nC_n\mathbf a_n$: hay que escribir el
desplazamiento inicial en la **base de los modos**. Con la ortogonalidad con peso $M$ eso es inmediato:

$$
C_n=\frac{\mathbf a_n^TM\,\mathbf x(0)}{\mathbf a_n^TM\,\mathbf a_n}.
$$

Es la misma idea que calcular los coeficientes de Fourier de la cuerda pulsada en la [U08A](u08a-series-fourier.ipynb): proyectar la condición inicial sobre
los modos.

> 🔗 **Conexión con Álgebra Lineal.** Modos normales = vectores propios; frecuencias al cuadrado = valores propios; determinante secular =
> polinomio característico. Como $K$ y $M$ son simétricas (y $M$ es definida positiva), el **teorema espectral** garantiza que los $\omega^2$ son reales y
> que hay una base de modos ortogonales (con peso $M$). La matriz de corrientes de malla de un circuito resistivo
> ([U06 de E&M](../em/u06-corriente-circuitos-dc.ipynb)) tiene la misma estructura: simétrica y definida positiva.

> 🔗 **Conexión con Cálculo Vectorial.** $K$ es la **hessiana** de la energía potencial: cerca de un mínimo, $U\approx U_0+\frac12\mathbf x^TK\mathbf x$, que es la
> aproximación de Taylor de segundo orden de la [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb). El criterio de la segunda derivada en
> varias variables (hessiana definida positiva, es decir, valores propios positivos) es la condición de que el equilibrio sea estable y de que todas
> las $\omega_n^2$ sean positivas. Un valor propio negativo daría una $\omega$ imaginaria: un modo que crece en vez de oscilar.

> 🔗 **Conexión con Mecánica Analítica I.** En la [U03 de Analítica](../analitica/u03-euler-lagrange.ipynb) estas ecuaciones salen de un solo escalar, el
> lagrangiano $L=T-U$: cerca de un equilibrio, $T\approx\frac12\dot{\mathbf x}^TM\dot{\mathbf x}$ y $U\approx U_0+\frac12\mathbf x^TK\mathbf x$, y las ecuaciones de Euler-Lagrange dan
> directamente $M\ddot{\mathbf x}=-K\mathbf x$, sin dibujar una sola fuerza. Allí se obtienen así los péndulos acoplados por un resorte y los modos del péndulo doble.
> Y la [U06 de Analítica](../analitica/u06-simetrias-noether.ipynb) explica los modos por simetría de la sección 2: el lagrangiano no cambia al intercambiar
> $x_1\leftrightarrow x_2$, así que los modos son simétricos o antisimétricos.

## 4. Pulsaciones e intercambio de energía · 🟢 NÚCLEO

Vuelve al sistema simétrico, suelta la masa 1 desde $x_1=A$ con la masa 2 quieta en $x_2=0$. Entonces $C_1=C_2=\frac A2$:

$$
x_1=\frac A2(\cos\omega_1t+\cos\omega_2t)=A\cos\left(\frac{\Delta\omega}2t\right)\cos\bar\omega t,\qquad x_2=\frac A2(\cos\omega_1t-\cos\omega_2t)=A\sin\left(\frac{\Delta\omega}2t\right)\sin\bar\omega t,
$$

con $\bar\omega=\frac{\omega_1+\omega_2}2$ y $\Delta\omega=\omega_2-\omega_1$ (identidades de suma a producto). Si el acople es **débil** ($\kappa\ll k$), $\Delta\omega$ es pequeña: cada masa oscila
rápido, a $\bar\omega$, dentro de una **envolvente** lenta. Cuando la envolvente de $x_1$ pasa por cero, la de $x_2$ es máxima: **toda la energía pasó a la
masa 2**. Las energías de cada oscilador van como $E_1\approx E\cos^2\frac{\Delta\omega t}2$ y $E_2\approx E\sin^2\frac{\Delta\omega t}2$, y el tiempo de transferencia completa es

$$
T_{\text{transf}}=\frac{\pi}{\Delta\omega},\qquad\Delta\omega\approx\omega_1\frac{\kappa}{k}\ \text{ (acople débil)}.
$$

(La aproximación sale de $\omega_2=\omega_1\sqrt{1+2\kappa/k}\approx\omega_1(1+\kappa/k)$.) Cuanto más débil el acople, más lenta la transferencia, pero **siempre es completa** si los
dos osciladores son idénticos. Si no lo son (masas o largos distintos), la transferencia queda incompleta: así se puede detectar si dos péndulos están
"afinados".

## Simulación: dos osciladores acoplados

Masas $m=1$ kg, resortes $k=1$ N/m ($\omega_1=1$ rad/s) y acople $\kappa$. Arriba a la izquierda, $x_1$ y $x_2$; abajo a la izquierda, la energía de cada oscilador
($\frac12m\dot x_i^2+\frac12kx_i^2$) y la del resorte del medio. Arriba a la derecha, las coordenadas normales $q_1$ y $q_2$, que oscilan cada una con **una sola**
frecuencia; abajo a la derecha, la trayectoria en el plano $(x_1,x_2)$ con las direcciones de los dos modos.

```{code-cell}
:tags: [hide-input]
def dibujar_acoplados(acople=0.1, x10=1.0, x20=0.0):
    m, k, kap = 1.0, 1.0, acople
    w1, w2 = np.sqrt(k / m), np.sqrt((k + 2 * kap) / m)
    tmax = min(max(100, 2.2 * np.pi / (w2 - w1)), 400)
    t = np.linspace(0, tmax, 16000)
    q1 = (x10 + x20) / 2 * np.cos(w1 * t); q2 = (x10 - x20) / 2 * np.cos(w2 * t)
    x1, x2 = q1 + q2, q1 - q2
    v1 = -(x10 + x20) / 2 * w1 * np.sin(w1 * t) - (x10 - x20) / 2 * w2 * np.sin(w2 * t)
    v2 = -(x10 + x20) / 2 * w1 * np.sin(w1 * t) + (x10 - x20) / 2 * w2 * np.sin(w2 * t)
    E1 = 0.5 * m * v1**2 + 0.5 * k * x1**2; E2 = 0.5 * m * v2**2 + 0.5 * k * x2**2; Ec = 0.5 * kap * (x2 - x1)**2
    R0 = max(np.max(np.abs(x1)), np.max(np.abs(x2)), 0.1)
    fig = plt.figure(figsize=(14, 6.6))
    g = fig.add_gridspec(2, 2, width_ratios=[2.2, 1])
    a1 = fig.add_subplot(g[0, 0]); a2 = fig.add_subplot(g[1, 0], sharex=a1)
    a3 = fig.add_subplot(g[0, 1]); a4 = fig.add_subplot(g[1, 1])
    a1.plot(t, x1, "C0", lw=1, label="x₁"); a1.plot(t, x2, "C3", lw=1, label="x₂")
    a1.set_ylim(-1.35 * R0, 1.35 * R0); a1.set_ylabel("x (m)"); a1.legend(fontsize=8, loc="upper right", ncol=2)
    Td = np.pi / (w2 - w1)
    a1.set_title(f"κ/k = {kap:.2f}:  ω₁ = {w1:.3f}, ω₂ = {w2:.3f} rad/s;  transferencia completa en π/Δω = {Td:.1f} s", fontsize=10)
    a2.plot(t, E1, "C0", lw=1.2, label="E₁"); a2.plot(t, E2, "C3", lw=1.2, label="E₂")
    a2.plot(t, Ec, "C2", lw=1, label="resorte del medio"); a2.plot(t, E1 + E2 + Ec, "k", lw=1.5, label="total")
    a2.set_ylim(0, 1.3 * np.max(E1 + E2 + Ec))
    a2.set_xlabel("t (s)"); a2.set_ylabel("energía (J)"); a2.legend(fontsize=8, loc="upper right", ncol=4)
    a3.plot(t, q1, "C1", lw=1, label="q₁ = (x₁+x₂)/2"); a3.plot(t, q2, "C4", lw=1, label="q₂ = (x₁−x₂)/2")
    Rq = max(np.max(np.abs(q1)), np.max(np.abs(q2)), 0.05); a3.set_ylim(-1.2 * Rq, 1.7 * Rq)
    a3.set_xlim(0, 30); a3.set_xlabel("t (s)"); a3.set_ylabel("q (m)"); a3.legend(fontsize=8, loc="upper right", ncol=2)
    a3.set_title("coordenadas normales (primeros 30 s)", fontsize=10)
    R = 1.1 * max(abs(x10) + abs(x20), 0.1)
    a4.plot(x1, x2, "k", lw=0.4)
    for d, c, n in [((1, 1), "C1", "modo 1"), ((1, -1), "C4", "modo 2")]:
        a4.plot([-R * d[0], R * d[0]], [-R * d[1], R * d[1]], c, lw=2, alpha=0.7, label=n)
    a4.set_xlim(-R, R); a4.set_ylim(-R, R); a4.set_aspect("equal")
    a4.set_xlabel("x₁ (m)"); a4.set_ylabel("x₂ (m)"); a4.legend(fontsize=8, loc="upper left")
    plt.tight_layout(); plt.show()

dibujar_acoplados()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_acoplados, acople=FloatSlider(min=0.02, max=1.0, step=0.01, value=0.1, description="κ/k"),
         x10=FloatSlider(min=-1, max=1, step=0.1, value=1, description="x₁(0) (m)"),
         x20=FloatSlider(min=-1, max=1, step=0.1, value=0, description="x₂(0) (m)"));
```

**Para explorar:**

1. Pon $x_2(0)=x_1(0)$: solo se excita el modo 1. Las dos masas oscilan juntas, $q_2=0$, la energía del resorte del medio es cero y la trayectoria es un
   segmento sobre la diagonal.
2. Pon $x_2(0)=-x_1(0)$: solo el modo 2, más rápido. La trayectoria es la otra diagonal.
3. Con $x_2(0)=0$ y $\kappa/k=0.02$ la transferencia tarda unos $160$ s; con $\kappa/k=1$ ya no se ven pulsaciones claras: las dos frecuencias están demasiado separadas.
4. En el panel de energías, $E_1+E_2$ no es exactamente constante: la diferencia está guardada en el resorte del medio (verde).

## 5. Otros sistemas con dos modos · 🔵 PROFUNDIZACIÓN

- **El péndulo doble** (dos masas iguales colgadas una de la otra): la energía cinética mezcla $\dot\theta_1$ y $\dot\theta_2$, así que aquí la matriz $M$ **no** es diagonal.
  Aun así el método es el mismo: $\det(K-\omega^2M)=0$ da $\omega^2=(2\mp\sqrt2)\frac gL$ (ejercicio 7).
- **Modos de frecuencia cero.** Dos masas unidas por un resorte, sin paredes (una molécula diatómica que flota libre): $K=\kappa\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ tiene un
  valor propio $0$, con modo $(1,1)$: es la **traslación** del conjunto, que no oscila. El otro, $\omega^2=2\kappa/m$, es la vibración de la molécula.
- **Coordenadas normales como cambio de base.** Si $A$ es la matriz cuyas columnas son los modos, el cambio $\mathbf x=A\mathbf q$ diagonaliza a la vez $M$ y $K$, y la
  energía queda como suma de energías de osciladores independientes: $E=\sum_n\frac12\left(\mu_n\dot q_n^2+\mu_n\omega_n^2q_n^2\right)$. Por eso los modos no intercambian energía entre sí.

> 🔗 **Conexión con Mecánica Analítica I (más ejemplos).** Los mismos modos y batidos reaparecen en cuatro unidades de la sección extra: dos masas unidas por un resorte se reducen a una sola con la masa reducida y un modo de "respiración" ([U11](../analitica/u11-fuerza-central.ipynb)); una órbita casi circular son dos osciladores cuya razón de frecuencias decide si la figura de Lissajous se cierra ([U12](../analitica/u12-kepler.ipynb)); el giro del plano del péndulo de Foucault es un batido entre dos modos circulares ([U14](../analitica/u14-sistemas-rotantes.ipynb)); y los ejes principales del tensor de inercia ([U15](../analitica/u15-cuerpo-rigido.ipynb)) salen de la misma diagonalización de una matriz simétrica que da los modos normales.

## Ejercicios

**1 ★.** Dos péndulos de $1$ m y $0.5$ kg están unidos por un resorte de $0.5$ N/m. Halla las dos frecuencias normales y el tiempo que tarda la energía en
pasar por completo de un péndulo al otro.

<details>
<summary>Pista 1</summary>

Cada péndulo es un "resorte" de constante $mg/L$. $\omega_1=\sqrt{g/L}$, $\omega_2=\sqrt{g/L+2\kappa/m}$.

</details>

<details>
<summary>Solución completa</summary>

$\omega_1=\sqrt{9.8}=3.130$ rad/s, $\omega_2=\sqrt{9.8+2}=3.435$ rad/s. $T_{\text{transf}}=\frac{\pi}{0.305}=10.3$ s.

</details>

**2 ★.** Halla las frecuencias y los modos de $\ddot{\mathbf x}=-\begin{pmatrix}3&-1\\-1&3\end{pmatrix}\mathbf x$ (en rad²/s²).

<details>
<summary>Solución completa</summary>

$(3-\lambda)^2=1$: $\lambda=2,4$. $\omega=\sqrt2$ rad/s con $(1,1)$ y $\omega=2$ rad/s con $(1,-1)$. Es el sistema simétrico con $k/m=2$ y $\kappa/m=1$.

</details>

**3 ★★.** Dos masas iguales $m$ con tres resortes: $2k$ a la izquierda, $k$ en el medio y $k$ a la derecha. Halla las frecuencias normales y las formas de los modos.
(La razón de amplitudes tiene un número famoso.)

<details>
<summary>Pista 1</summary>

$K=\begin{pmatrix}3k&-k\\-k&2k\end{pmatrix}$. Con $u=m\omega^2/k$, el determinante es $(3-u)(2-u)-1$.

</details>

<details>
<summary>Solución completa</summary>

$u^2-5u+5=0$: $u=\frac{5\mp\sqrt5}{2}=1.382,\ 3.618$, es decir $\omega=1.176$ y $1.902\,\sqrt{k/m}$. De la primera fila, $a_2=(3-u)a_1$: modo lento $(1,\ 1.618)$, modo rápido
$(1,\ -0.618)$. Las razones son $\phi=\frac{1+\sqrt5}2$ y $-1/\phi$: la razón áurea.

</details>

**4 ★★.** En el sistema simétrico, escribe $x_1(t)$ y $x_2(t)$ si parte del reposo con (a) $\mathbf x(0)=(A,A)$; (b) $\mathbf x(0)=(A,-A)$; (c) $\mathbf x(0)=(2A,0)$.

<details>
<summary>Solución completa</summary>

(a) Solo el modo 1: $x_1=x_2=A\cos\omega_1t$. (b) Solo el modo 2: $x_1=-x_2=A\cos\omega_2t$. (c) $C_1=C_2=A$: $x_1=A(\cos\omega_1t+\cos\omega_2t)$, $x_2=A(\cos\omega_1t-\cos\omega_2t)$: pulsaciones.

</details>

**5 ★★ (cruce con E&M).** Dos circuitos LC idénticos ($L$, $C$) comparten un condensador de acople $C_c$ en la rama común. Con las cargas $q_1$, $q_2$ de las mallas,
$L\ddot q_1+\frac{q_1}{C}+\frac{q_1-q_2}{C_c}=0$ y lo mismo intercambiando 1 y 2. Halla las frecuencias normales. ¿En cuál de los dos modos no circula corriente por $C_c$?

<details>
<summary>Solución completa</summary>

Es el sistema simétrico con $m\to L$, $k\to1/C$ y $\kappa\to1/C_c$. Modo en fase: $\omega_1=\frac1{\sqrt{LC}}$; por $C_c$ pasa $\dot q_1-\dot q_2=0$, nada. Modo en oposición:
$\omega_2=\sqrt{\frac1L\left(\frac1C+\frac2{C_c}\right)}$. Así funcionan los filtros de dos etapas sintonizadas en una radio: dos picos de resonancia cercanos.

</details>

**6 ★★ ⏭️** *(repite el ejercicio 1).* Con péndulos de $0.8$ m y $0.3$ kg y un resorte de $0.2$ N/m, ¿cuánto tarda la transferencia?

<details>
<summary>Solución completa</summary>

$\omega_1=\sqrt{12.25}=3.500$, $\omega_2=\sqrt{12.25+1.333}=3.686$ rad/s; $T_{\text{transf}}=\pi/0.186=16.9$ s.

</details>

**7 ★★★.** Péndulo doble: dos masas $m$, dos cuerdas de largo $L$, la segunda colgada de la primera. Para ángulos pequeños,
$K_{\text{cin}}=\frac12mL^2(2\dot\theta_1^2+2\dot\theta_1\dot\theta_2+\dot\theta_2^2)$ y $U=\frac12mgL(2\theta_1^2+\theta_2^2)$. Halla las frecuencias normales y la forma de cada modo.

<details>
<summary>Pista 1</summary>

$M=mL^2\begin{pmatrix}2&1\\1&1\end{pmatrix}$ (de la energía cinética, ojo con el término cruzado) y $K=mgL\begin{pmatrix}2&0\\0&1\end{pmatrix}$. Usa $u=\omega^2L/g$.

</details>

<details>
<summary>Solución completa</summary>

$\det\begin{pmatrix}2-2u&-u\\-u&1-u\end{pmatrix}=u^2-4u+2=0$: $u=2\mp\sqrt2$, así que $\omega=0.765\sqrt{g/L}$ y $1.848\sqrt{g/L}$. De la primera fila, $\frac{a_2}{a_1}=\frac{2-2u}{u}$: modo lento
$(1,\sqrt2)$ (en fase, la de abajo se abre más) y modo rápido $(1,-\sqrt2)$ (en oposición). Este sistema reaparece en Mecánica Analítica, deducido del lagrangiano.

</details>

**8 ★★★.** Muestra que con acople débil $\Delta\omega\approx\omega_1\kappa/k$. Dos péndulos de $1$ m unidos por un resorte con $\kappa=0.01\,mg/L$: ¿cuántas oscilaciones hace
el primer péndulo antes de quedarse quieto?

<details>
<summary>Solución completa</summary>

$\omega_2=\omega_1\sqrt{1+2\kappa/k}\approx\omega_1(1+\kappa/k)$. Con $\kappa/k=0.01$: $\Delta\omega=0.0313$ rad/s, $T_{\text{transf}}=100$ s, y en ese tiempo el péndulo (período $2.0$ s) hace unas
$50$ oscilaciones ($=\frac{k}{2\kappa}$, en general).

</details>

**9 ★★★ (tipo parcial: halle el parámetro).** Dos péndulos idénticos de $0.5$ m y $0.2$ kg se van a unir con un resorte. ¿Qué constante $\kappa$ debe tener para que
la energía pase por completo de un péndulo al otro en exactamente $20$ s?

<details>
<summary>Pista 1</summary>

$\Delta\omega=\pi/20$ y $\omega_2^2=\frac gL+\frac{2\kappa}m$. No hace falta la aproximación de acople débil.

</details>

<details>
<summary>Solución completa</summary>

$\omega_1=\sqrt{19.6}=4.427$ rad/s, $\omega_2=4.427+0.157=4.584$ rad/s. $\omega_2^2=21.01=19.6+10\kappa$: $\kappa=0.141$ N/m. (Con la aproximación, $\kappa=k\frac{\Delta\omega}{\omega_1}=3.92\times0.0355=0.139$ N/m:
casi lo mismo.)

</details>

**10 ★★★ (cruce con Vectorial).** Una partícula de masa $1$ kg se mueve en el plano con $U(x,y)=x^2+xy+y^2$ (en J, con $x,y$ en m). (a) Comprueba con la hessiana que el
origen es un mínimo. (b) Halla las frecuencias y las direcciones de los modos. (c) ¿Qué trayectoria hace si se suelta desde $(1,0)$?

<details>
<summary>Solución completa</summary>

(a) $K=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, con valores propios $1$ y $3$, ambos positivos: mínimo (hessiana definida positiva). (b) $\omega=1$ rad/s en la dirección $(1,-1)$ y
$\omega=\sqrt3$ rad/s en la dirección $(1,1)$. (c) $(1,0)=\frac12(1,1)+\frac12(1,-1)$: $\mathbf r(t)=\frac12(1,1)\cos\sqrt3t+\frac12(1,-1)\cos t$. Como $\sqrt3$ es irracional, la curva (una figura de
Lissajous) nunca se cierra y llena un rectángulo girado $45°$.

</details>

**11 ★★★ (🔵, en Python).** Tres masas iguales entre dos paredes, con cuatro resortes iguales $k$. Usa `eigh` para hallar las frecuencias y los modos. Compara
con la fórmula $\omega_n=2\sqrt{k/m}\,\sin\frac{n\pi}{8}$, que se deduce en la [U05](u05-n-osciladores.ipynb).

<details>
<summary>Solución completa</summary>

```python
K = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]], dtype=float)
w2, A = eigh(K)            # M = identidad
print(np.sqrt(w2), 2 * np.sin(np.arange(1, 4) * np.pi / 8))
print(A)
```

$\omega=0.765,\ 1.414,\ 1.848\,\sqrt{k/m}$, igual a la fórmula. Modos: $(1,\sqrt2,1)$, $(1,0,-1)$ y $(1,-\sqrt2,1)$: el del medio deja quieta la masa central.

</details>

## Errores comunes

- **Olvidar el signo del acople.** El resorte del medio se estira $x_2-x_1$; su fuerza sobre la masa 1 es $+\kappa(x_2-x_1)$, sobre la 2 es $-\kappa(x_2-x_1)$. Si las dos
  salen con el mismo signo, la matriz $K$ deja de ser simétrica: señal de error.
- **Llamar "modo" a cualquier solución.** Un modo tiene **una** frecuencia; el movimiento general es una suma de modos y no es periódico si las frecuencias no
  son conmensurables.
- **Usar ortogonalidad usual con masas distintas.** Los modos son ortogonales con peso $M$: $\mathbf a_1^TM\mathbf a_2=0$, no $\mathbf a_1\cdot\mathbf a_2=0$.
- **Confundir el período de las pulsaciones.** La envolvente $\cos\frac{\Delta\omega t}2$ tiene período $\frac{4\pi}{\Delta\omega}$, pero la energía (su cuadrado) va y vuelve en $\frac{2\pi}{\Delta\omega}$, y pasa
  de un oscilador al otro en $\frac\pi{\Delta\omega}$.

## Quiz

```{quiz} U03 · Osciladores acoplados
? Un modo normal es un movimiento en el que:
- [x] todas las partes oscilan con la misma frecuencia y una razón de amplitudes fija
- [ ] solo una de las masas se mueve :: En los modos se mueven en general todas.
- [ ] la energía pasa de una masa a la otra :: Eso es una superposición de dos modos (pulsaciones).
> Cualquier movimiento es una suma de modos.

? Con $\omega_0=1$ rad/s, el sistema $\ddot{\mathbf x}=-\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\mathbf x$ tiene dos frecuencias normales. ¿Cuánto vale la mayor (en rad/s)?
= 1.732 ~ 1% | √3 ≈ 1.732
> Valores propios $1$ y $3$: $\omega=1$ y $\sqrt3$.

? Dos osciladores débilmente acoplados tienen $\omega_1=10.0$ rad/s y $\omega_2=10.2$ rad/s. ¿En cuántos segundos pasa toda la energía del primero al segundo?
= 15.7 ~ 2% | π/0.2 ≈ 15.7 s
> $T_{\text{transf}}=\pi/\Delta\omega$.

? En dos péndulos iguales unidos por un resorte, el modo en fase tiene frecuencia:
- [x] $\sqrt{g/L}$, la misma que sin resorte
- [ ] mayor que $\sqrt{g/L}$ :: Ese es el modo en oposición.
- [ ] menor que $\sqrt{g/L}$ :: El resorte no puede hacerlo más lento.
> En fase, el resorte del medio no se estira.

? La ecuación $\det(K-\omega^2M)=0$ es:
- [x] el polinomio característico del problema de valores propios $K\mathbf a=\omega^2M\mathbf a$
- [ ] la condición para que $K$ sea invertible :: Es justo lo contrario: $K-\omega^2M$ debe ser singular.
- [ ] la ecuación de las coordenadas normales :: Esas se obtienen después, con los vectores propios.
> Solo hay soluciones $\mathbf a\neq0$ si la matriz es singular.

? En el sistema simétrico, si las dos masas parten del reposo con $x_1(0)=x_2(0)$:
- [x] solo se excita el modo en fase y no hay pulsaciones
- [ ] se excitan los dos modos por igual :: Eso pasa con $x_2(0)=0$.
- [ ] solo se excita el modo en oposición :: Ese necesita $x_2(0)=-x_1(0)$.
> $\mathbf x(0)$ es proporcional a $(1,1)$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Modo normal</summary>

Todo oscila con una sola frecuencia, en fase o en oposición, con razón de amplitudes fija. Movimiento general = suma de modos.

</details>

<details>
<summary>🃏 Sistema simétrico</summary>

$k$-$\kappa$-$k$: $\omega_1=\sqrt{k/m}$ con $(1,1)$; $\omega_2=\sqrt{(k+2\kappa)/m}$ con $(1,-1)$. Coordenadas normales $q_{1,2}=\frac{x_1\pm x_2}2$.

</details>

<details>
<summary>🃏 Método matricial</summary>

$M\ddot{\mathbf x}=-K\mathbf x$; $\mathbf x=\mathbf a\cos\omega t$ → $(K-\omega^2M)\mathbf a=0$ → $\det(K-\omega^2M)=0$. En Python: `eigh(K, M)`.

</details>

<details>
<summary>🃏 Condiciones iniciales</summary>

$\mathbf x(0)=\sum C_n\mathbf a_n$; $C_n=\frac{\mathbf a_n^TM\mathbf x(0)}{\mathbf a_n^TM\mathbf a_n}$ (ortogonalidad con peso $M$).

</details>

<details>
<summary>🃏 Pulsaciones</summary>

$x_1=A\cos\frac{\Delta\omega t}{2}\cos\bar\omega t$, $x_2=A\sin\frac{\Delta\omega t}{2}\sin\bar\omega t$. Transferencia completa en $\pi/\Delta\omega$; acople débil: $\Delta\omega\approx\omega_1\kappa/k$.

</details>

## Para leer más

- **Apostol**, vol. 2: los capítulos de **valores y vectores propios** y de **operadores simétricos** (teorema espectral), y el de **sistemas de ecuaciones
  diferenciales** lineales.
- **Marsden-Tromba**: en el capítulo de máximos y mínimos, el **criterio de la segunda derivada** con la hessiana (la matriz $K$ de esta unidad).
- **Kleppner-Kolenkow**: en el capítulo del **oscilador armónico**, los osciladores acoplados y los modos normales.
- **Alonso-Finn**, vol. 1: en el capítulo de **movimiento oscilatorio**, la sección de osciladores acoplados.
- Lecturas estándar que no tienes: French, *Vibraciones y ondas*, el capítulo de osciladores acoplados y modos normales; Crawford, *Ondas*, el
  capítulo de sistemas con dos grados de libertad.
