# U01 · Espacio de configuración, grados de libertad y ligaduras

**Tiempo estimado:** 2 h · **Prerrequisitos:** las secciones 2.1 (energía y cuerpo rígido) y 2.3 (velocidad en coordenadas curvilíneas) de
[Antes de empezar](nivelacion.ipynb).
**Al terminar podrás:** contar los grados de libertad de un sistema, escoger coordenadas generalizadas y escribir las posiciones en función de
ellas, describir el espacio de configuración (y reconocer cuándo es un círculo, una esfera o un toro), clasificar ligaduras (holónomas, no
holónomas, esclerónomas, reónomas, isoperimétricas) y escribir la energía cinética en coordenadas generalizadas.

## La idea · 🟢 NÚCLEO

Para decir dónde está un péndulo no hacen falta las tres coordenadas $x$, $y$, $z$ de la masa: basta **un ángulo**. El hilo obliga a que la masa
esté a distancia $\ell$ del soporte y el plano de oscilación la obliga a quedarse en un plano. Esas condiciones son **ligaduras**, y cada una
"gasta" una coordenada. Lo que queda, el número mínimo de datos que fijan la configuración, son los **grados de libertad**.

Esta unidad es el primer paso de cualquier problema de mecánica analítica: contar, escoger las coordenadas y reconocer qué tipo de ligaduras
hay, porque de eso depende qué método sirve. Con ligaduras "buenas" (las holónomas), las coordenadas generalizadas las cumplen
automáticamente y las fuerzas que las imponen desaparecen del problema. Con las "malas" (no holónomas), como la de una moneda que rueda sobre
una mesa, hará falta otra herramienta: los multiplicadores de Lagrange de la [U04](u04-multiplicadores-disipacion.ipynb).

## 1. Grados de libertad y coordenadas generalizadas · 🟢 NÚCLEO

Un sistema de $N$ partículas en el espacio necesita $3N$ coordenadas cartesianas. Si hay $k$ ligaduras independientes de la forma
$f(\mathbf r_1,\dots,\mathbf r_N,t)=0$, cada una permite despejar una coordenada en función de las otras, y quedan

$$
n=3N-k\quad\text{grados de libertad.}
$$

(En el plano, $2N-k$.) Se escogen entonces $n$ números $q_1,\dots,q_n$, las **coordenadas generalizadas**, tales que todas las posiciones se escriben
en función de ellos y, si hace falta, del tiempo:

$$
\mathbf r_i=\mathbf r_i(q_1,\dots,q_n,t),\qquad i=1,\dots,N .
$$

Las $q_j$ no tienen que ser longitudes ni componentes de un vector: pueden ser ángulos, una distancia medida sobre un riel o una coordenada
de un modo normal. Lo único que se pide es que sean independientes y que cada configuración permitida corresponda a valores de las $q_j$.

| Sistema | Cuenta | Grados de libertad | Coordenadas naturales |
|---|---|---|---|
| partícula sobre una superficie | $3-1$ | 2 | las de la superficie: $(\theta,\phi)$ en una esfera |
| péndulo plano | $2-1$ | 1 | $\theta$ |
| péndulo esférico | $3-1$ | 2 | $(\theta,\phi)$ |
| péndulo doble plano | $4-2$ | 2 | $(\theta_1,\theta_2)$ |
| pesa (dos masas y una varilla) en el espacio | $6-1$ | 5 | centro de masa y dos ángulos |
| cuerpo rígido libre | ver el ejemplo 1 | 6 | centro de masa y tres ángulos |
| máquina de Atwood | $2-1$ | 1 | la altura de una de las masas |

### Ejemplo 1 (el cuerpo rígido tiene 6 grados de libertad)

Un cuerpo rígido tiene muchísimas partículas, pero la distancia entre cada par está fija. Basta seguir **tres** puntos que no estén en línea recta:
conocidos esos tres, el resto queda determinado. Tres puntos son $9$ coordenadas, y las tres distancias entre ellos son $3$ ligaduras: $9-3=6$. Se
suelen escoger como las tres coordenadas del centro de masa y tres ángulos que dan la orientación (los ángulos de Euler de la [U16](u16-trompo.ipynb)).
Si el cuerpo tiene un punto fijo (un trompo con la punta quieta), quedan solo los $3$ ángulos.

### Ejemplo 2 (el péndulo doble)

Dos masas, dos varillas de longitudes $\ell_1$ y $\ell_2$, en un plano vertical. Con los ángulos $\theta_1$ y $\theta_2$ medidos desde la vertical,

$$
\mathbf r_1=(\ell_1\sin\theta_1,\ -\ell_1\cos\theta_1),\qquad\mathbf r_2=\mathbf r_1+(\ell_2\sin\theta_2,\ -\ell_2\cos\theta_2).
$$

Las dos ligaduras ($|\mathbf r_1|=\ell_1$ y $|\mathbf r_2-\mathbf r_1|=\ell_2$) se cumplen solas, para cualquier valor de los ángulos. Esa es la gracia de las coordenadas
generalizadas: **ya no hay que imponer las ligaduras**, y las tensiones de las varillas, que solo sirven para imponerlas, no van a hacer falta.

## 2. El espacio de configuración · 🟢 NÚCLEO

Si una configuración del sistema es una lista $(q_1,\dots,q_n)$, se puede pensar como **un punto** en un espacio de $n$ dimensiones: el **espacio de
configuración**. Todo el movimiento del sistema, por complicado que sea, es **una curva** en ese espacio. No es el espacio físico: el péndulo doble se
mueve en un plano, pero su espacio de configuración es el de los pares de ángulos.

La forma de ese espacio importa. Un ángulo que da la vuelta completa regresa al mismo punto, así que:

- el péndulo plano vive en un **círculo** (el ángulo $\theta$, con $\theta$ y $\theta+2\pi$ iguales);
- el péndulo esférico, en una **esfera** (los ángulos $(\theta,\phi)$ de la dirección del hilo);
- el péndulo doble, en un **toro**: un cuadrado de lado $2\pi$ en el que los bordes opuestos se pegan (salir por la derecha es entrar por la izquierda).

## Simulación: el péndulo doble en el espacio real y en el de configuración

Dos masas iguales y dos varillas de $1$ m ($g=9.8$ m/s²), soltadas desde el reposo con los ángulos que escojas, durante $20$ s. A la izquierda, el
camino de la segunda masa en el plano, con el péndulo dibujado al principio (gris) y al final (negro). A la derecha, la **misma** historia como una curva
en el espacio de configuración $(\theta_1,\theta_2)$, que es un toro: cuando la curva sale por un borde, vuelve a entrar por el opuesto. Las ecuaciones de
movimiento se deducen en la [U03](u03-euler-lagrange.ipynb); aquí solo se usan.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

def pendulo_doble(t, y, g=9.8, L=1.0):
    a, b, wa, wb = y                       # masas y longitudes iguales
    d = a - b
    den = 3 - np.cos(2 * d)
    aa = (-3 * g * np.sin(a) - g * np.sin(a - 2 * b) - 2 * np.sin(d) * (wb**2 * L + wa**2 * L * np.cos(d))) / (L * den)
    bb = 2 * np.sin(d) * (2 * wa**2 * L + 2 * g * np.cos(a) + wb**2 * L * np.cos(d)) / (L * den)
    return [wa, wb, aa, bb]

def dibujar_configuracion(theta1=30, theta2=30):
    y0 = [np.radians(theta1), np.radians(theta2), 0, 0]
    s = solve_ivp(pendulo_doble, (0, 20), y0, max_step=0.01, rtol=1e-9, atol=1e-9)
    a, b = s.y[0], s.y[1]
    x1, y1 = np.sin(a), -np.cos(a)
    x2, y2 = x1 + np.sin(b), y1 - np.cos(b)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 5.2))
    a1.plot(x2, y2, color="C0", lw=0.6, alpha=0.7, label="camino de la masa 2")
    for k, col in [(0, "0.6"), (-1, "k")]:
        a1.plot([0, x1[k], x2[k]], [0, y1[k], y2[k]], "-o", color=col, lw=2, ms=7)
    a1.plot(0, 0, "ks", ms=8)
    a1.set_xlim(-2.2, 2.2); a1.set_ylim(-2.2, 2.2); a1.set_aspect("equal")
    a1.set_xlabel("x (m)"); a1.set_ylabel("y (m)"); a1.legend(fontsize=8, loc="upper right")
    a1.set_title("espacio físico: el plano de oscilación", fontsize=10)
    A = np.degrees((a + np.pi) % (2 * np.pi) - np.pi)
    B = np.degrees((b + np.pi) % (2 * np.pi) - np.pi)
    salto = np.where((np.abs(np.diff(A)) > 180) | (np.abs(np.diff(B)) > 180))[0] + 1
    for seg_A, seg_B in zip(np.split(A, salto), np.split(B, salto)):
        a2.plot(seg_A, seg_B, color="C3", lw=0.7)
    a2.plot(A[0], B[0], "o", color="0.5", ms=8, label="inicio"); a2.plot(A[-1], B[-1], "ko", ms=8, label="final (t = 20 s)")
    a2.set_xlim(-180, 180); a2.set_ylim(-180, 180); a2.set_aspect("equal")
    a2.set_xticks(range(-180, 181, 60)); a2.set_yticks(range(-180, 181, 60))
    a2.set_xlabel("θ₁ (grados)"); a2.set_ylabel("θ₂ (grados)"); a2.legend(fontsize=8, loc="upper right")
    vueltas = len(salto)
    a2.set_title(f"espacio de configuración (toro): la curva cruzó un borde {vueltas} veces", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_configuracion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_configuracion,
         theta1=FloatSlider(min=-180, max=180, step=1, value=30, description="θ₁(0) (°)"),
         theta2=FloatSlider(min=-180, max=180, step=1, value=30, description="θ₂(0) (°)"));
```

**Para explorar:**

1. Con ángulos pequeños e iguales ($10°$ y $10°$), la curva de la derecha llena una región en forma de paralelogramo: es la suma de dos modos normales
   (la [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb)). Prueba $10°$ y $14°$ ($\theta_2\approx\sqrt2\,\theta_1$): casi un solo modo, y la curva se vuelve casi un segmento.
2. Con $120°$ y $0°$ el movimiento se vuelve caótico y la curva cruza los bordes del cuadrado: el péndulo da vueltas completas.
3. Cambia $\theta_1(0)$ en un grado con ángulos grandes y compara el final: es la sensibilidad a las condiciones iniciales.

## 3. Clasificación de las ligaduras · 🟢 NÚCLEO

| Tipo | Forma | Ejemplo |
|---|---|---|
| **holónoma** | una ecuación entre posiciones (y quizá el tiempo): $f(\mathbf r_1,\dots,\mathbf r_N,t)=0$ | el hilo de un péndulo: $x^2+y^2-\ell^2=0$ |
| **esclerónoma** | holónoma sin $t$ explícito | una cuenta en un aro quieto |
| **reónoma** | depende explícitamente de $t$ | una cuenta en un aro que gira: $\phi-\omega t=0$ |
| **no holónoma (desigualdad)** | $f(\mathbf r,t)\ge0$ | una partícula sobre una esfera que puede despegarse: $r\ge R$; un gas en una caja |
| **no holónoma (de velocidades)** | relación entre velocidades que **no** se puede integrar | una moneda que rueda sin deslizar sobre una mesa |
| **isoperimétrica** | condición sobre una integral de la curva | una cadena de longitud fija: $\int ds=\ell$ (U07, U08) |

Las holónomas son las cómodas: cada una elimina una coordenada, y las $q_j$ que quedan son independientes. Las otras no reducen el número de
coordenadas necesarias, y hay que tratarlas con multiplicadores de Lagrange ([U04](u04-multiplicadores-disipacion.ipynb)) o, las de desigualdad, revisando en cada
momento si la ligadura sigue activa (la partícula sobre la esfera se despega cuando la normal se anula).

### Ejemplo 3 (una rueda sobre una recta: holónoma aunque no lo parezca)

Una rueda de radio $R$ rueda sin deslizar sobre una recta. Las coordenadas candidatas son la posición del centro, $x$, y el ángulo girado, $\varphi$. Rodar sin
deslizar dice $\dot x=R\dot\varphi$: una relación entre **velocidades**. Pero se integra: $x-R\varphi=$ constante, que es una relación entre posiciones. La ligadura es
holónoma y la rueda tiene **un** grado de libertad.

### Ejemplo 4 (una moneda sobre una mesa: no holónoma)

Una moneda vertical de radio $R$ rueda sin deslizar sobre un plano y puede girar alrededor de la vertical. Su configuración se describe con cuatro números:
el punto de contacto $(x,y)$, el rumbo $\theta$ (hacia dónde apunta la moneda) y el ángulo girado $\varphi$. Rodar sin deslizar dice

$$
\dot x=R\dot\varphi\cos\theta,\qquad\dot y=R\dot\varphi\sin\theta .
$$

Estas relaciones **no** se pueden integrar a relaciones entre $x$, $y$, $\theta$ y $\varphi$: dependen de $\theta$, que cambia. La prueba más clara es física. Si las
ligaduras fueran holónomas, reducirían el espacio de configuración a dos dimensiones, y habría configuraciones imposibles de alcanzar. Pero con una
maniobra de estacionamiento se llega a **cualquier** $(x,y,\theta,\varphi)$: gira la moneda $90°$ sobre su punto de contacto, ruédala hacia adelante una
distancia $d$, gírala de regreso a $\theta=0$ y ruédala hacia atrás la misma distancia. Al final $\theta$ y $\varphi$ son los del principio, pero el punto de contacto se movió
$(-d,\ d)$. Las ligaduras restringen **cómo** moverse en cada instante, no **adónde** se puede llegar. Por eso un carro, que tiene la misma ligadura, se
puede estacionar de lado.

```{code-cell}
:tags: [hide-input]
fig, ax = plt.subplots(figsize=(8.5, 4.8))
pasos = [((0, 0), (0, 0), "inicio: rumbo θ = 0°"),
         ((0, 0), (0, 1), "1. gira a θ = 90° y rueda d hacia adelante (φ aumenta d/R)"),
         ((0, 1), (-1, 1), "2. gira a θ = 0° y rueda d hacia atrás (φ vuelve a su valor)")]
ax.annotate("", xy=(0, 1), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="C0", lw=2.5))
ax.annotate("", xy=(-1, 1), xytext=(0, 1), arrowprops=dict(arrowstyle="-|>", color="C3", lw=2.5))
for (x, y), th, col in [((0, 0), 0, "0.5"), ((0, 0), 90, "C0"), ((0, 1), 90, "C0"), ((0, 1), 0, "C3"), ((-1, 1), 0, "k")]:
    u = np.array([np.cos(np.radians(th)), np.sin(np.radians(th))]) * 0.18
    ax.plot([x - u[0], x + u[0]], [y - u[1], y + u[1]], color=col, lw=6, solid_capstyle="round", alpha=0.85)
ax.text(0.08, 0.5, "1. rumbo 90°: rueda d hacia adelante\n   (φ aumenta d/R)", color="C0", fontsize=9, va="center")
ax.text(-0.5, 1.12, "2. rumbo 0°: rueda d hacia atrás\n   (φ vuelve a su valor)", color="C3", fontsize=9, ha="center")
ax.text(0.05, -0.12, "inicio: (x, y) = (0, 0), θ = 0°, φ = φ₀", fontsize=9)
ax.text(-1.05, 0.82, "final: (x, y) = (−d, d)\nθ = 0°, φ = φ₀", fontsize=9, ha="left")
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-0.35, 1.45); ax.set_aspect("equal")
ax.set_xlabel("x (en unidades de d)"); ax.set_ylabel("y (en unidades de d)")
ax.set_title("maniobra de estacionamiento: θ y φ regresan, pero la moneda se corrió de lado", fontsize=10)
plt.tight_layout(); plt.show()
```

## 4. Velocidades y energía cinética en coordenadas generalizadas · 🟢 NÚCLEO

Derivando $\mathbf r_i(q_1,\dots,q_n,t)$ con la regla de la cadena,

$$
\mathbf v_i=\sum_{j=1}^n\frac{\partial\mathbf r_i}{\partial q_j}\dot q_j+\frac{\partial\mathbf r_i}{\partial t}.
$$

Al elevar al cuadrado y sumar, la energía cinética $T=\sum\frac12m_iv_i^2$ queda dividida en tres partes según la potencia de las velocidades:

$$
T=\underbrace{\tfrac12\sum_{j,k}M_{jk}(q,t)\,\dot q_j\dot q_k}_{T_2}+\underbrace{\sum_j b_j(q,t)\,\dot q_j}_{T_1}+\underbrace{T_0(q,t)}_{T_0},
\qquad M_{jk}=\sum_im_i\frac{\partial\mathbf r_i}{\partial q_j}\cdot\frac{\partial\mathbf r_i}{\partial q_k}.
$$

Si las ligaduras son **esclerónomas** ($\partial\mathbf r_i/\partial t=0$), $T_1=T_0=0$ y la energía cinética es una forma **cuadrática** en las velocidades, con una "matriz de masas"
$M_{jk}$ que puede depender de las coordenadas. Esta separación decide en la [U09](u09-hamilton-legendre.ipynb) cuándo el hamiltoniano es la energía.

**Ejemplo 5 (cuenta en un aro que gira).** Un aro de radio $R$ gira con $\omega$ constante alrededor de su diámetro vertical; una cuenta resbala sin fricción por
él. Con $\theta$ el ángulo desde el punto más bajo, la posición es $\mathbf r=R(\sin\theta\cos\omega t,\ \sin\theta\sin\omega t,\ -\cos\theta)$: una ligadura reónoma y un grado de
libertad. Derivando, $v^2=R^2\dot\theta^2+R^2\omega^2\sin^2\theta$, así que

$$
T=\underbrace{\tfrac12mR^2\dot\theta^2}_{T_2}+\underbrace{\tfrac12mR^2\omega^2\sin^2\theta}_{T_0}.
$$

$T_0$ no depende de $\dot\theta$ y se comporta como una energía potencial más (es la "centrífuga"); en la U03 ese término parte en dos el equilibrio de abajo.

> 🔗 **Conexión con Cálculo Vectorial.** Una partícula obligada a moverse sobre una superficie tiene como coordenadas generalizadas los **parámetros**
> $(u,v)$ de una parametrización $\mathbf r(u,v)$, exactamente las superficies parametrizadas de la [U09 de Vectorial](../vectorial/u09-integrales-superficie.ipynb). La matriz de masas
> es $m$ por la **primera forma fundamental**: $v^2=|\mathbf r_u|^2\dot u^2+2\,\mathbf r_u\cdot\mathbf r_v\,\dot u\dot v+|\mathbf r_v|^2\dot v^2$, con los mismos vectores $\mathbf r_u$ y $\mathbf r_v$ que dan el elemento de área allá.

## 5. ¿Cuándo se integra una ligadura de velocidades? · 🔵 PROFUNDIZACIÓN

Una ligadura lineal en las velocidades se escribe como una forma diferencial, $\sum_ja_j(q)\,dq_j=0$. Es holónoma si existe una función $f$ y un factor $\mu(q)$ con
$\mu\sum a_j\,dq_j=df$: entonces la ligadura dice $f=$ constante. Con dos coordenadas siempre existe ese factor integrante. Con tres coordenadas $(x,y,z)$ y el
vector $\mathbf a=(a_x,a_y,a_z)$, la condición (de Frobenius) es

$$
\mathbf a\cdot(\nabla\times\mathbf a)=0 .
$$

Si $\mathbf a$ es un gradiente ($\nabla\times\mathbf a=\mathbf 0$), se cumple sin factor; si $\mathbf a\cdot(\nabla\times\mathbf a)\ne0$, ningún factor sirve y la ligadura es no holónoma. La moneda del
ejemplo 4 tiene dos ligaduras en cuatro coordenadas, y la versión para varias ligaduras de esta condición falla: por eso la maniobra de
estacionamiento funciona. En teoría de control, eso es decir que el carro es **controlable**.

## Ejercicios

**1 ★.** ¿Cuántos grados de libertad tiene cada sistema? (a) Una partícula obligada a moverse sobre la superficie de una esfera. (b) Dos partículas unidas por
una varilla rígida, en el espacio. (c) Un péndulo doble que se mueve en el espacio (no en un plano). (d) Un cuerpo rígido con un punto fijo. (e) Un disco
que rueda sin deslizar sobre una recta, en un plano vertical.

<details>
<summary>Pista 1</summary>

Cuenta coordenadas cartesianas y resta una por cada ligadura holónoma. En (e) recuerda el ejemplo 3.

</details>

<details>
<summary>Solución completa</summary>

(a) $3-1=2$. (b) $6-1=5$. (c) $6-2=4$: dos ángulos por cada varilla. (d) $3$: los tres ángulos de orientación. (e) $1$: la posición del centro; el ángulo girado queda
fijado por $x=R\varphi+$ constante.

</details>

**2 ★.** Clasifica cada ligadura: (a) una cuenta en un alambre recto fijo; (b) una cuenta en un alambre recto que gira en un plano horizontal con $\omega$ constante;
(c) una partícula que resbala por fuera de una esfera y puede despegarse; (d) un péndulo cuyo hilo se recoge, $\ell=\ell_0-ct$; (e) un patín de hielo, que solo
puede avanzar en la dirección de su cuchilla; (f) una cadena de longitud fija colgada entre dos clavos.

<details>
<summary>Solución completa</summary>

(a) Holónoma y esclerónoma. (b) Holónoma y reónoma (la recta cambia con el tiempo). (c) No holónoma, de desigualdad ($r\ge R$). (d) Holónoma y reónoma.
(e) No holónoma, de velocidades: $\dot y\cos\theta-\dot x\sin\theta=0$, la misma estructura de la moneda. (f) Isoperimétrica: la forma $y(x)$ debe cumplir $\int\sqrt{1+y'^2}\,dx=\ell$.

</details>

**3 ★★.** El soporte de un péndulo plano de longitud $\ell$ se mueve sobre un círculo **vertical** de radio $a$ con velocidad angular constante $\omega$. (a) ¿Cuántos grados de
libertad hay y qué tipo de ligadura? (b) Escribe la posición de la masa y $v^2$. (c) Separa $T$ en $T_2$, $T_1$ y $T_0$.

<details>
<summary>Pista 1</summary>

El soporte está en $(a\cos\omega t,\ a\sin\omega t)$, y la masa en el soporte más $(\ell\sin\theta,\ -\ell\cos\theta)$.

</details>

<details>
<summary>Pista 2</summary>

Al sumar los cuadrados aparece $-\sin\omega t\cos\theta+\cos\omega t\sin\theta=\sin(\theta-\omega t)$.

</details>

<details>
<summary>Solución completa</summary>

(a) Uno ($\theta$), con ligadura holónoma reónoma. (b) $\mathbf r=(a\cos\omega t+\ell\sin\theta,\ a\sin\omega t-\ell\cos\theta)$, así que $\dot x=-a\omega\sin\omega t+\ell\dot\theta\cos\theta$,
$\dot y=a\omega\cos\omega t+\ell\dot\theta\sin\theta$ y $v^2=a^2\omega^2+\ell^2\dot\theta^2+2a\omega\ell\,\dot\theta\sin(\theta-\omega t)$. (c) $T_2=\frac12m\ell^2\dot\theta^2$, $T_1=ma\omega\ell\,\dot\theta\sin(\theta-\omega t)$, $T_0=\frac12ma^2\omega^2$.

</details>

**4 ★★ ⏭️** *(repite el ejercicio 1).* ¿Cuántos grados de libertad tiene (a) una molécula de agua rígida, (b) una molécula de CO₂ rígida (lineal), (c) la cadena
de 10 masas de la [U05 de Oscilaciones](../oscilaciones/u05-n-osciladores.ipynb), si cada masa solo se mueve en una dirección?

<details>
<summary>Solución completa</summary>

(a) $9-3=6$: tres átomos no alineados forman un cuerpo rígido. (b) $5$: la posición del centro (3) y la dirección del eje (2). Contar ligaduras
engaña aquí: las tres distancias dan $9-3=6$, pero cuando los átomos están alineados esas tres condiciones no son independientes, y el "sexto grado",
girar alrededor del eje de la molécula, no mueve ningún átomo. (c) $10$.

</details>

**5 ★★.** Una rueda de radio $R=0.3$ m rueda sin deslizar sobre una recta. (a) Integra la ligadura y escribe $\varphi$ en función de $x$ si $\varphi=0$ cuando $x=0$. (b) Si la
rueda pudiera deslizar, ¿cuántos grados de libertad tendría?

<details>
<summary>Solución completa</summary>

(a) $\dot x=R\dot\varphi$ da $x=R\varphi$, es decir $\varphi=x/0.3$ (rad, con $x$ en metros). (b) Dos: $x$ y $\varphi$ independientes.

</details>

**6 ★★.** ¿Qué forma tiene el espacio de configuración de: (a) una partícula en un plano; (b) una cuenta en un alambre recto de longitud $\ell$; (c) un péndulo
esférico; (d) un péndulo doble plano; (e) un rotor plano (una varilla que gira en un plano alrededor de su centro) que además se desliza por un riel recto?

<details>
<summary>Solución completa</summary>

(a) El plano. (b) Un segmento de longitud $\ell$. (c) Una esfera. (d) Un toro. (e) Un cilindro: una recta (la posición en el riel) por un círculo (el ángulo).

</details>

**7 ★★.** En una máquina de Atwood **doble**, una polea fija sostiene la masa $m_1$ y, del otro lado, una segunda polea con las masas $m_2$ y $m_3$. ¿Cuántos grados de
libertad hay? Escoge coordenadas generalizadas.

<details>
<summary>Pista 1</summary>

Cada cuerda tiene longitud fija: dos ligaduras holónomas para cuatro alturas (cuenta también la polea móvil).

</details>

<details>
<summary>Solución completa</summary>

Cuatro alturas (las tres masas y la polea móvil) y dos cuerdas de longitud fija: $4-2=2$. Con $x$ = lo que baja $m_1$ y $y$ = lo que baja $m_2$ respecto
a la polea móvil, las alturas (medidas hacia abajo, salvo constantes) son $x$ para $m_1$, $-x$ para la polea móvil, $-x+y$ para $m_2$ y $-x-y$ para $m_3$.

</details>

**8 ★★★.** Escribe la energía cinética del péndulo doble del ejemplo 2 (masas $m_1$ y $m_2$) en función de $\theta_1$, $\theta_2$ y sus velocidades. ¿Cuál es su matriz de masas?

<details>
<summary>Pista 1</summary>

$\dot{\mathbf r}_1=\ell_1\dot\theta_1(\cos\theta_1,\sin\theta_1)$ y $\dot{\mathbf r}_2=\dot{\mathbf r}_1+\ell_2\dot\theta_2(\cos\theta_2,\sin\theta_2)$.

</details>

<details>
<summary>Pista 2</summary>

El producto punto de $(\cos\theta_1,\sin\theta_1)$ y $(\cos\theta_2,\sin\theta_2)$ es $\cos(\theta_1-\theta_2)$.

</details>

<details>
<summary>Solución completa</summary>

$$
T=\tfrac12(m_1+m_2)\ell_1^2\dot\theta_1^2+\tfrac12m_2\ell_2^2\dot\theta_2^2+m_2\ell_1\ell_2\cos(\theta_1-\theta_2)\,\dot\theta_1\dot\theta_2 ,
\qquad
M=\begin{pmatrix}(m_1+m_2)\ell_1^2&m_2\ell_1\ell_2\cos(\theta_1-\theta_2)\\ m_2\ell_1\ell_2\cos(\theta_1-\theta_2)&m_2\ell_2^2\end{pmatrix}.
$$

Las ligaduras son esclerónomas, así que $T=T_2$. La matriz depende de las coordenadas: es la razón de que las ecuaciones del péndulo doble sean tan enredadas.

</details>

**9 ★★★.** Una moneda de radio $R=1$ cm hace esta maniobra: gira a rumbo $90°$, rueda $5$ cm hacia adelante, gira a rumbo $0°$ y rueda $5$ cm hacia atrás.
(a) ¿Cuánto cambió $\varphi$ en total? (b) ¿Dónde terminó el punto de contacto? (c) ¿Por qué esto muestra que las ligaduras no son holónomas?

<details>
<summary>Solución completa</summary>

(a) $+5$ rad y luego $-5$ rad: cero. (b) En $(-5,\ 5)$ cm. (c) Si las dos ligaduras fueran holónomas, definirían dos funciones $f_1(x,y,\theta,\varphi)$ y $f_2$ constantes en todo
movimiento permitido, y la configuración final tendría que estar en la misma "superficie" $f_1=c_1$, $f_2=c_2$ que la inicial. Con maniobras así se llega a
cualquier $(x,y)$ con los mismos $\theta$ y $\varphi$, así que esas funciones no pueden existir.

</details>

**10 ★★ (🔵).** Usa la condición de Frobenius para decidir si estas ligaduras son holónomas: (a) $dz-y\,dx=0$; (b) $dz-y\,dx-x\,dy=0$.

<details>
<summary>Pista 1</summary>

En (a), $\mathbf a=(-y,\ 0,\ 1)$. Calcula $\nabla\times\mathbf a$ y luego $\mathbf a\cdot(\nabla\times\mathbf a)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\nabla\times\mathbf a=(0,\ 0,\ 0-(-1))=(0,0,1)$ y $\mathbf a\cdot(\nabla\times\mathbf a)=1\ne0$: no holónoma. (b) $\mathbf a=(-y,-x,1)$, $\nabla\times\mathbf a=(0,0,-1+1)=\mathbf 0$: holónoma; de hecho es
$d(z-xy)=0$, así que $z-xy=$ constante.

</details>

**11 ★★.** Una partícula resbala sin fricción por fuera de una esfera de radio $R$, partiendo del reposo en la cima. Mientras está en contacto, ¿cuántos grados de libertad
tiene? Con lo que sabes de Newtoniana, ¿a qué ángulo se despega, y qué le pasa entonces a la ligadura?

<details>
<summary>Pista 1</summary>

Si se mueve en un plano vertical, mientras toca la esfera basta el ángulo $\theta$ desde la cima. Se despega cuando la normal se anula: $mg\cos\theta=\frac{mv^2}R$, con $v^2$ de la energía.

</details>

<details>
<summary>Solución completa</summary>

Uno (en el plano), con la ligadura $r=R$ activa. La energía da $v^2=2gR(1-\cos\theta)$ y la normal se anula cuando $\cos\theta=2(1-\cos\theta)$, es decir $\cos\theta=\frac23$,
$\theta\approx48.2°$. Desde ahí la ligadura (de desigualdad, $r\ge R$) deja de estar activa: la partícula vuela con dos grados de libertad.

</details>

## Errores comunes

- **Contar mal las ligaduras.** Dos condiciones que dicen lo mismo cuentan una sola vez (en el CO₂ lineal, o en un cuerpo rígido con muchas partículas:
  no son $3N-\binom N2$ grados, son 6).
- **Creer que toda relación entre velocidades es no holónoma.** La rueda sobre una recta tiene una ligadura de velocidades que se integra; hay que intentar
  integrarla antes de clasificarla.
- **Confundir el espacio de configuración con el espacio físico.** El péndulo doble se mueve en un plano, pero su configuración es un punto de un toro.
- **Olvidar la parte de $\partial\mathbf r/\partial t$.** Con ligaduras reónomas, $T$ tiene términos lineales y constantes en las velocidades que no salen si se escribe
  "a ojo" $\frac12m(\text{velocidad relativa})^2$.

## Quiz

```{quiz} U01 · Configuración y ligaduras
? ¿Cuántos grados de libertad tiene un cuerpo rígido libre en el espacio?
= 6
> Tres de posición del centro de masa y tres de orientación.

? Tres partículas unidas de a pares por varillas rígidas (un triángulo) en el espacio: ¿cuántos grados de libertad?
= 6
> $9-3=6$: es un cuerpo rígido.

? Una cuenta en un aro que gira con velocidad angular **constante** impuesta: la ligadura es
- [x] holónoma y reónoma
- [ ] holónoma y esclerónoma :: La posición del aro depende explícitamente del tiempo.
- [ ] no holónoma :: Se escribe como una ecuación entre posiciones y tiempo.
> $\phi=\omega t$ es una ecuación con $t$ explícito.

? El espacio de configuración de un péndulo doble plano es
- [x] un toro
- [ ] una esfera :: La esfera es la del péndulo esférico (dos ángulos de una sola dirección).
- [ ] un plano :: Los ángulos dan la vuelta: $\theta$ y $\theta+2\pi$ son el mismo punto.
> Dos ángulos independientes, cada uno en un círculo: círculo por círculo.

? ¿Por qué la ligadura de una moneda que rueda sobre una mesa es no holónoma?
- [x] Porque relaciona velocidades y no se puede integrar a una relación entre posiciones
- [ ] Porque depende del tiempo :: No depende explícitamente del tiempo.
- [ ] Porque es una desigualdad :: Es una igualdad entre velocidades.
> Con maniobras se llega a cualquier configuración: no hay funciones de las posiciones que se conserven.

? Si todas las ligaduras son esclerónomas, la energía cinética en coordenadas generalizadas es
- [x] una forma cuadrática en las velocidades $\dot q_j$
- [ ] lineal en las $\dot q_j$ :: Las velocidades aparecen al cuadrado.
- [ ] independiente de las $q_j$ :: La matriz de masas puede depender de las coordenadas (el péndulo doble).
> $T=\frac12\sum M_{jk}(q)\dot q_j\dot q_k$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Grados de libertad</summary>

$n=3N-k$ ($2N-k$ en el plano), con $k$ ligaduras holónomas independientes. Cuerpo rígido libre: 6; con un punto fijo: 3.

</details>

<details>
<summary>🃏 Coordenadas generalizadas</summary>

$n$ números independientes con $\mathbf r_i=\mathbf r_i(q_1,\dots,q_n,t)$. Cumplen las ligaduras holónomas automáticamente: las fuerzas de ligadura desaparecen del problema.

</details>

<details>
<summary>🃏 Tipos de ligaduras</summary>

Holónoma $f(\mathbf r,t)=0$ (esclerónoma sin $t$, reónoma con $t$); no holónoma: desigualdad o velocidades no integrables (moneda, patín); isoperimétrica: condición
sobre una integral.

</details>

<details>
<summary>🃏 Espacio de configuración</summary>

Un punto por configuración; el movimiento es una curva. Péndulo: círculo; péndulo esférico: esfera; péndulo doble: toro.

</details>

<details>
<summary>🃏 Energía cinética</summary>

$\mathbf v_i=\sum\frac{\partial\mathbf r_i}{\partial q_j}\dot q_j+\frac{\partial\mathbf r_i}{\partial t}$; $T=T_2+T_1+T_0$. Esclerónomas: $T=\frac12\sum M_{jk}(q)\dot q_j\dot q_k$.

</details>

## Para leer más

- **Goldstein** (en el Drive): el primer capítulo, en las secciones de **ligaduras** y de coordenadas generalizadas, con la clasificación de este capítulo y el
  ejemplo del disco que rueda.
- **Marsden-Tromba**: los campos gradiente y el criterio del rotacional, que es el caso más simple de la condición de la sección 5.
- **Kleppner-Kolenkow**: el capítulo de cuerpo rígido, para el conteo de los grados de libertad de la orientación.
- Lecturas estándar que no tienes: Marion y Thornton, *Dinámica clásica de partículas y sistemas*, el capítulo de las ecuaciones de Lagrange y Hamilton (la parte
  de coordenadas generalizadas y ligaduras); Lanczos, *The Variational Principles of Mechanics*, el capítulo inicial, con la mejor discusión de ligaduras no
  holónomas.
