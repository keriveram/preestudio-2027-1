# Antes de empezar · Mecánica Analítica I

**Tiempo estimado:** 2-3 h según el [diagnóstico](diagnostico.ipynb). **Para qué sirve esta página:** llegar a la [U01](u01-configuracion-ligaduras.ipynb) con
lo que el curso da por sabido de Mecánica Newtoniana, Cálculo Vectorial, Álgebra Lineal, Ecuaciones Diferenciales y E&M, y con el vocabulario y la
notación de las primeras clases. Si estás viendo Ecuaciones Diferenciales al mismo tiempo, la sección 2.5 trae lo mínimo para no quedarte atrás.

## 1. Qué vas a ver y por qué · Esencial

En Newtoniana, el camino era siempre el mismo: dibujar las fuerzas, escribir $\mathbf F=m\mathbf a$ en componentes y resolver. Funciona, pero
se complica rápido. En un péndulo doble hay que lidiar con dos tensiones que no se conocen; en una cuenta que resbala por un aro que gira,
con la normal del aro en tres dimensiones. Esas **fuerzas de ligadura** no interesan: solo están ahí para mantener la cuenta sobre el aro.

La mecánica analítica las evita. Primero cuenta cuántos números hacen falta para decir dónde está todo (los **grados de libertad**) y escoge
esos números con libertad: ángulos, distancias sobre un riel, lo que convenga (las **coordenadas generalizadas** $q_j$). Luego escribe la
energía cinética $T$ y la potencial $V$ en esas coordenadas, forma el **lagrangiano** $L=T-V$, y una sola receta, las **ecuaciones de
Euler-Lagrange**, da las ecuaciones de movimiento. Las fuerzas de ligadura no aparecen nunca.

Detrás de la receta hay una idea más profunda, que es el corazón del Capítulo 2: entre todos los caminos posibles de un sistema, el real
es el que hace estacionaria una integral, la **acción** $S=\int L\,dt$. Es la misma clase de problema que "¿cuál es la curva más corta entre dos
puntos?" o "¿por qué rampa baja más rápido una bolita?". De ahí salen las leyes de conservación (cada simetría da una cantidad conservada:
el teorema de Noether), la formulación de Hamilton, que es el punto de partida de la mecánica cuántica y de la estadística, y, en el
Capítulo 3-4, una manera ordenada de tratar las órbitas de los planetas, la dispersión de partículas y el movimiento de un trompo.

## 2. Lo que necesitas saber · Esencial

<a id="nivel-newton"></a>

### 2.1 Energía, momento angular y cuerpo rígido (de Newtoniana)

- **Energía.** Si las fuerzas son conservativas, $\mathbf F=-\nabla V$, la energía $E=T+V$ se conserva. El trabajo de una fuerza perpendicular
  al movimiento (una normal, una tensión sobre un péndulo) es cero.
- **Momento angular.** $\mathbf L=\mathbf r\times\mathbf p$ y $\frac{d\mathbf L}{dt}=\boldsymbol\tau$. Con una fuerza central ($\mathbf F\parallel\mathbf r$) el torque es cero y $\mathbf L$ se conserva.
- **Cuerpo rígido en un eje fijo.** $T=\frac12I\omega^2$, $L_z=I\omega$ y $\tau_z=I\dot\omega$, con $I=\sum m_ir_i^2$ (distancia al eje). Steiner: $I=I_{\text{cm}}+Md^2$.
  Si el cuerpo rueda, $T=\frac12Mv_{\text{cm}}^2+\frac12I_{\text{cm}}\omega^2$.

**Ejemplo.** Una varilla de masa $M$ y longitud $\ell$ cuelga de un extremo y oscila. Su energía es
$E=\frac12\left(\frac13M\ell^2\right)\dot\theta^2-Mg\frac\ell2\cos\theta$. Derivando respecto al tiempo y pidiendo $\dot E=0$: $\frac13M\ell^2\ddot\theta=-Mg\frac\ell2\sin\theta$, y para ángulos pequeños
$\omega_0=\sqrt{\frac{3g}{2\ell}}$. Sin dibujar la fuerza del pivote: esa es la idea del curso.

**Ejercicio N1 ★.** Un disco uniforme ($I_{\text{cm}}=\frac12MR^2$) rueda sin deslizar por una rampa desde $1.5$ m de altura. ¿Con qué rapidez llega abajo?

<details>
<summary>Pista 1</summary>

$Mgh=\frac12Mv^2+\frac12I_{\text{cm}}\omega^2$ con $\omega=v/R$. La fuerza de fricción estática no hace trabajo (el punto de contacto está quieto).

</details>

<details>
<summary>Solución completa</summary>

$Mgh=\frac12Mv^2+\frac14Mv^2=\frac34Mv^2$, así que $v=\sqrt{\frac43gh}=\sqrt{\frac43\cdot9.8\cdot1.5}\approx4.43$ m/s, menos que los $5.42$ m/s de un bloque sin fricción: parte de la
energía se va en girar.

</details>

**Ejercicio N2 ★★.** Una masa de $0.2$ kg gira sobre una mesa sin fricción atada a una cuerda que pasa por un agujero en el centro. Con radio $0.5$ m va a
$2$ m/s. Se tira de la cuerda hasta que el radio es $0.25$ m. (a) ¿Qué rapidez tiene? (b) ¿Se conservó la energía cinética? ¿De dónde salió la diferencia?

<details>
<summary>Pista 1</summary>

La cuerda tira hacia el agujero: la fuerza es central.

</details>

<details>
<summary>Solución completa</summary>

(a) $L=mvr$ se conserva: $v=2\cdot\frac{0.5}{0.25}=4$ m/s. (b) No: $T$ pasa de $0.4$ J a $1.6$ J. La diferencia, $1.2$ J, es el trabajo de la mano que tiró de la cuerda
(la fuerza es central, así que no cambia $L$, pero sí tiene componente a lo largo del movimiento radial). Es el mismo cálculo del potencial efectivo de la U11.

</details>

Repaso de energía y trabajo: [mini-repaso de Newton y energía](../modulo0/repasos/newton-energia.ipynb).

<a id="nivel-parciales"></a>

### 2.2 Derivadas parciales, regla de la cadena y la notación $\partial L/\partial\dot q$

Una función de varias variables, $f(x,y)$, tiene una derivada parcial por cada variable: $\frac{\partial f}{\partial x}$ deja $y$ quieta. Si las variables dependen del tiempo,
la **regla de la cadena** dice

$$
\frac{d}{dt}f\big(x(t),y(t),t\big)=\frac{\partial f}{\partial x}\dot x+\frac{\partial f}{\partial y}\dot y+\frac{\partial f}{\partial t}.
$$

El último término es la dependencia **explícita** en $t$; los otros son la dependencia a través de $x$ y $y$. En mecánica analítica, el lagrangiano es una
función $L(q,\dot q,t)$ de **tres variables independientes**: la posición, la velocidad y el tiempo. Al derivar parcialmente, $q$ y $\dot q$ se tratan como si
no tuvieran nada que ver. Solo después, al derivar respecto al tiempo, se usa que $\dot q$ es la derivada de $q$.

**Ejemplo (tu primera ecuación de Euler-Lagrange).** Para un proyectil, $L=\frac12m(\dot x^2+\dot y^2)-mgy$. Entonces $\frac{\partial L}{\partial\dot x}=m\dot x$, $\frac{\partial L}{\partial x}=0$, $\frac{\partial L}{\partial\dot y}=m\dot y$,
$\frac{\partial L}{\partial y}=-mg$. La receta de la U03, $\frac{d}{dt}\frac{\partial L}{\partial\dot q}-\frac{\partial L}{\partial q}=0$, da $m\ddot x=0$ y $m\ddot y+mg=0$: el tiro parabólico.

**Ejercicio P1 ★★.** Con $L=\frac12m\dot x^2-\frac12kx^2+a\,x\dot x$ ($a$ constante), calcula $\frac{d}{dt}\frac{\partial L}{\partial\dot x}-\frac{\partial L}{\partial x}$. ¿Qué le pasó al término con $a$?

<details>
<summary>Pista 1</summary>

$\frac{\partial L}{\partial\dot x}=m\dot x+ax$ y $\frac{\partial L}{\partial x}=-kx+a\dot x$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{d}{dt}(m\dot x+ax)-(-kx+a\dot x)=m\ddot x+a\dot x+kx-a\dot x=m\ddot x+kx$. El término con $a$ desaparece: $a\,x\dot x=\frac{d}{dt}\left(\frac a2x^2\right)$ es una derivada total, y sumar a $L$
una derivada total no cambia las ecuaciones de movimiento. Es la idea de la invariancia **gauge** de la U06.

</details>

**Ejercicio P2 ★.** Con $f(q,\dot q,t)=q^2\dot q\,t$, escribe $\frac{df}{dt}$.

<details>
<summary>Solución completa</summary>

$\frac{df}{dt}=\frac{\partial f}{\partial q}\dot q+\frac{\partial f}{\partial\dot q}\ddot q+\frac{\partial f}{\partial t}=2q\dot q^2t+q^2t\,\ddot q+q^2\dot q$.

</details>

Más práctica: la [U02 de Vectorial](../vectorial/u02-gradiente-cadena.ipynb) (regla de la cadena en varias variables).

<a id="nivel-coordenadas"></a>

### 2.3 La velocidad en coordenadas curvilíneas

Casi todo el trabajo de una unidad de este curso es escribir $T=\frac12mv^2$ en las coordenadas generalizadas. La forma segura: escribir $x$, $y$, $z$ en
función de las coordenadas, derivar con la regla de la cadena y sumar los cuadrados. En polares, $x=r\cos\theta$, $y=r\sin\theta$:

$$
\dot x=\dot r\cos\theta-r\dot\theta\sin\theta,\qquad\dot y=\dot r\sin\theta+r\dot\theta\cos\theta\qquad\Longrightarrow\qquad v^2=\dot r^2+r^2\dot\theta^2 .
$$

| Coordenadas | $v^2$ |
|---|---|
| polares $(r,\theta)$ | $\dot r^2+r^2\dot\theta^2$ |
| cilíndricas $(\rho,\phi,z)$ | $\dot\rho^2+\rho^2\dot\phi^2+\dot z^2$ |
| esféricas $(r,\theta,\phi)$, $\theta$ polar | $\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2$ |

Aquí se usa la convención de física: en esféricas, $\theta$ es el ángulo **polar** (desde el eje $z$) y $\phi$ el azimutal. Cálculo Vectorial usa la de Stewart, al
revés; la [U05 de Vectorial](../vectorial/u05-triples-cambio-variables.ipynb) trae una tabla que compara las dos.

**Ejemplo (péndulo con soporte que se mueve).** El soporte se mueve en horizontal según $x_s(t)$, y la masa cuelga de un hilo de longitud $\ell$. Su
posición es $(x_s+\ell\sin\theta,\ -\ell\cos\theta)$, y derivando,

$$
v^2=\dot x_s^2+2\ell\,\dot x_s\dot\theta\cos\theta+\ell^2\dot\theta^2 .
$$

El término cruzado es el que se pierde si se suman "a ojo" la velocidad del soporte y la del péndulo: no son perpendiculares.

**Ejercicio C1 ★★.** Una cuenta se mueve sin fricción por un aro de radio $R$ que gira con velocidad angular constante $\omega$ alrededor de su diámetro
vertical. Con $\theta$ el ángulo medido desde el punto más bajo del aro (desde el eje vertical), escribe $v^2$.

<details>
<summary>Pista 1</summary>

Es un punto en esféricas con $r=R$ fijo, $\theta$ libre y $\phi=\omega t$.

</details>

<details>
<summary>Solución completa</summary>

$v^2=R^2\dot\theta^2+R^2\omega^2\sin^2\theta$. Es el sistema de un ejemplo de la U03, donde aparece un equilibrio que se parte en dos cuando $\omega$ supera $\sqrt{g/R}$.

</details>

**Ejercicio C2 ★★ · opcional** *(repite el ejemplo).* El soporte de un péndulo sube y baja según $y_s(t)$. Escribe $v^2$.

<details>
<summary>Solución completa</summary>

Posición $(\ell\sin\theta,\ y_s-\ell\cos\theta)$: $v^2=\ell^2\dot\theta^2+\dot y_s^2+2\ell\,\dot y_s\dot\theta\sin\theta$.

</details>

<a id="nivel-rotaciones"></a>

### 2.4 Rotaciones y valores propios (de Álgebra Lineal)

Una **rotación** es una matriz $R$ que conserva longitudes y orientación: $R^TR=I$ (ortogonal, así que $R^{-1}=R^T$) y $\det R=1$. Alrededor del eje $z$,

$$
R_z(\alpha)=\begin{pmatrix}\cos\alpha&-\sin\alpha&0\\ \sin\alpha&\cos\alpha&0\\ 0&0&1\end{pmatrix}.
$$

Dos hechos que el curso usa: (1) las rotaciones **no conmutan** (girar un libro $90°$ alrededor de $x$ y luego de $z$ no lo deja igual que en el orden
contrario); por eso la orientación de un cuerpo rígido necesita tres ángulos y un orden fijo (los ángulos de Euler de la U16). (2) Una matriz **simétrica**
real tiene valores propios reales y vectores propios ortogonales, así que se diagonaliza con una rotación: $A=PDP^T$. El tensor de inercia de la U15 es
simétrico, y sus vectores propios son los **ejes principales** del cuerpo.

**Ejercicio R1 ★★.** Aplica a $\hat{\mathbf x}$ primero $R_x(90°)$ y después $R_z(90°)$; luego, en el otro orden. ¿Da lo mismo?

<details>
<summary>Pista 1</summary>

$R_x(90°)$ deja quieto a $\hat{\mathbf x}$ y lleva $\hat{\mathbf y}$ a $\hat{\mathbf z}$; $R_z(90°)$ lleva $\hat{\mathbf x}$ a $\hat{\mathbf y}$.

</details>

<details>
<summary>Solución completa</summary>

Primero $x$ y luego $z$: $\hat{\mathbf x}\to\hat{\mathbf x}\to\hat{\mathbf y}$. Primero $z$ y luego $x$: $\hat{\mathbf x}\to\hat{\mathbf y}\to\hat{\mathbf z}$. Resultados distintos: $R_zR_x\ne R_xR_z$.

</details>

**Ejercicio R2 ★.** Halla los valores y vectores propios de $\begin{pmatrix}3&1\\1&3\end{pmatrix}$ y comprueba que los vectores son perpendiculares.

<details>
<summary>Solución completa</summary>

$(3-\lambda)^2=1$: $\lambda=2$ con $(1,-1)$ y $\lambda=4$ con $(1,1)$. Su producto punto es $0$.

</details>

Repaso: [mini-repaso de sistemas lineales y valores propios](../modulo0/repasos/sistemas-valores-propios.ipynb).

<a id="nivel-edo"></a>

### 2.5 Mini-kit de ecuaciones diferenciales

Las ecuaciones que salen de los lagrangianos de este curso son casi siempre de unos pocos tipos. Si estás viendo Ecuaciones Diferenciales al mismo tiempo,
esto basta para no quedarte atrás; para más, el [pre-módulo P2 de Oscilaciones](../oscilaciones/p2-edo-segundo-orden.ipynb).

| Ecuación | Solución general | Dónde aparece |
|---|---|---|
| $\ddot x=-\omega^2x$ | $A\cos(\omega t+\varphi)$ | pequeñas oscilaciones (U03) |
| $\ddot x=+\alpha^2x$ | $C_1e^{\alpha t}+C_2e^{-\alpha t}=A\cosh\alpha t+B\sinh\alpha t$ | equilibrio inestable; cuenta en una varilla que gira |
| $\ddot x=-g$ | $x_0+v_0t-\frac12gt^2$ | caída libre |
| $\ddot x+\gamma\dot x+\omega_0^2x=0$ | ver P2 | fricción viscosa (U04) |
| $\dot x=-kx$ | $x_0e^{-kt}$ | primer orden, separable |

**La integral de la energía (cuadraturas).** Con un solo grado de libertad y energía conservada, $\frac12m\dot x^2+V(x)=E$, se despeja $\dot x$ y se separa:

$$
dt=\frac{dx}{\sqrt{\frac2m\big(E-V(x)\big)}}\qquad\Longrightarrow\qquad t(x)=\int_{x_0}^{x}\frac{dx'}{\sqrt{\frac2m\big(E-V(x')\big)}} .
$$

El movimiento solo es posible donde $V(x)\le E$; los puntos con $V=E$ son los **puntos de retorno**, y el período de una oscilación entre $x_1$ y $x_2$ es
$T=2\int_{x_1}^{x_2}\frac{dx}{v(x)}$. "Resolver por cuadraturas" (U11) es exactamente esto.

**Cuando no hay fórmula**, se resuelve en el computador. La receta de toda la materia (la misma de la P2 de Oscilaciones):

```python
from scipy.integrate import solve_ivp
def derivadas(t, y):          # y = [θ, θ̇] para un péndulo con g/ℓ = 1
    th, w = y
    return [w, -np.sin(th)]
sol = solve_ivp(derivadas, (0, 20), [2.5, 0.0], max_step=0.01)   # sol.t, sol.y[0]
```

**Ejemplo.** Una cuenta en una varilla horizontal que gira con $\omega$ constante cumple $\ddot r=\omega^2r$ (lo verás en la U03). Si parte del reposo relativo
en $r_0$, $r(t)=r_0\cosh\omega t$: se aleja cada vez más rápido.

**Ejercicio E1 ★.** En el ejemplo, ¿cuánto tarda la cuenta en llegar a $2r_0$ si $\omega=3$ rad/s?

<details>
<summary>Solución completa</summary>

$\cosh\omega t=2$: $\omega t=\operatorname{arccosh}2=\ln(2+\sqrt3)\approx1.317$, así que $t\approx0.439$ s.

</details>

**Ejercicio E2 ★★.** Usa la integral de la energía con $V=\frac12kx^2$ y amplitud $A$ para mostrar que $T=2\pi\sqrt{m/k}$.

<details>
<summary>Pista 1</summary>

$E=\frac12kA^2$, así que $\frac2m(E-V)=\frac km(A^2-x^2)$. La integral $\int_{-A}^{A}\frac{dx}{\sqrt{A^2-x^2}}$ vale $\pi$ (sustitución $x=A\sin u$).

</details>

<details>
<summary>Solución completa</summary>

$T=2\sqrt{\frac mk}\int_{-A}^{A}\frac{dx}{\sqrt{A^2-x^2}}=2\sqrt{\frac mk}\,\pi$. No depende de $A$: es la marca del oscilador armónico. Con cualquier otro potencial, el período sí depende de la energía.

</details>

<a id="nivel-lorentz"></a>

### 2.6 Fuerza de Lorentz y potenciales (de E&M)

Una carga $q$ en campos $\mathbf E$ y $\mathbf B$ siente $\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B)$ ([U07 de E&M](../em/u07-campo-magnetico-lorentz.ipynb)). La parte magnética es perpendicular a $\mathbf v$
y no hace trabajo; en un campo uniforme, la carga gira con la frecuencia de ciclotrón $\omega_c=qB/m$. Los campos salen de dos **potenciales**: el
eléctrico de la [U03 de E&M](../em/u03-potencial.ipynb) y el vectorial de la sección 5 de la [U08 de E&M](../em/u08-biot-savart-ampere.ipynb) (el término $-\partial\mathbf A/\partial t$ lo exige la ley
de Faraday, como se ve en la U05):

$$
\mathbf E=-\nabla\phi-\frac{\partial\mathbf A}{\partial t},\qquad\mathbf B=\nabla\times\mathbf A .
$$

Para un campo uniforme $B\hat{\mathbf z}$ sirve $\mathbf A=\frac B2(-y,\ x,\ 0)$: su rotacional es $\left(0,0,\frac B2+\frac B2\right)$. Pero no es el único: sumarle el gradiente de cualquier función
$\chi$ no cambia $\mathbf B$, porque $\nabla\times\nabla\chi=0$. Esa libertad es la **invariancia gauge** que reaparece en el lagrangiano de la U05.

**Ejercicio L1 ★★.** Muestra que $\mathbf A'=(0,\ Bx,\ 0)$ también da $\mathbf B=B\hat{\mathbf z}$, y halla la función $\chi$ con $\mathbf A'=\mathbf A+\nabla\chi$.

<details>
<summary>Pista 1</summary>

Prueba $\chi=c\,xy$.

</details>

<details>
<summary>Solución completa</summary>

$\nabla\times\mathbf A'=\left(0,0,\frac{\partial(Bx)}{\partial x}\right)=(0,0,B)$. Con $\chi=\frac B2xy$, $\nabla\chi=\frac B2(y,\ x,\ 0)$ y $\mathbf A+\nabla\chi=\frac B2(-y+y,\ x+x,\ 0)=(0,\ Bx,\ 0)$ ✓.

</details>

## Visualización: puntos de retorno y período

El potencial de doble pozo $V(x)=x^4-2x^2$ (unidades arbitrarias, $m=1$) con una energía $E$ que escoges. A la izquierda, la región permitida ($V\le E$) y los
puntos de retorno; a la derecha, la curva en el **espacio de fases** $(x,\ p=m\dot x)$, que es lo que dibujará la U10. El período se calcula con la integral de la
energía. Acerca $E$ a $0$ (la cima de la barrera): el período crece sin límite. Esa curva especial es una **separatriz**.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import quad

def V_doble(x):
    return x**4 - 2 * x**2

def dibujar_retorno(E=-0.5):
    s = np.sqrt(1 + E)
    if E < 0:
        x1, x2 = np.sqrt(1 - s), np.sqrt(1 + s)      # pozo de la derecha
    else:
        x1, x2 = -np.sqrt(1 + s), np.sqrt(1 + s)     # por encima de la barrera
    # T = 2 ∫ dx / sqrt(2(E - V)); E - V = (x - x1)(x2 - x)·g(x), se integra con el peso algebraico
    if E < 0:
        g = lambda x: (x + x1) * (x + x2)
    else:
        g = lambda x: x**2 + (s - 1)
    if abs(E) < 0.005:
        texto_T = "período infinito (separatriz)"
    else:
        T = 2 * quad(lambda x: 1 / np.sqrt(2 * g(x)), x1, x2, weight="alg", wvar=(-0.5, -0.5))[0]
        texto_T = f"período T = {T:.3f}"
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    x = np.linspace(-1.7, 1.7, 600)
    a1.plot(x, V_doble(x), "k", lw=2, label="V(x) = x⁴ − 2x²")
    a1.axhline(E, color="C3", lw=1.5, label=f"E = {E:.2f}")
    xs = np.linspace(x1, x2, 300)
    a1.fill_between(xs, V_doble(xs), E, color="C3", alpha=0.2, label="región permitida")
    a1.plot([x1, x2], [E, E], "o", color="C3", ms=8)
    a1.set_xlim(-1.7, 1.7); a1.set_ylim(-1.3, 2.3); a1.set_xlabel("x"); a1.set_ylabel("energía")
    a1.legend(fontsize=8, loc="upper center")
    lado = " (pozo derecho; el izquierdo es igual)" if E < 0 else ""
    a1.set_title(f"puntos de retorno: x = {x1:.3f} y x = {x2:.3f}" + lado, fontsize=10)
    p = np.sqrt(np.maximum(2 * (E - V_doble(xs)), 0))
    a2.plot(xs, p, "C0", lw=2); a2.plot(xs, -p, "C0", lw=2)
    xe = np.linspace(-np.sqrt(2), np.sqrt(2), 600); pe = np.sqrt(np.maximum(-2 * V_doble(xe), 0))
    a2.plot(xe, pe, "k:", lw=1, label="separatriz (E = 0)"); a2.plot(xe, -pe, "k:", lw=1)
    a2.set_xlim(-1.7, 1.7); a2.set_ylim(-2.6, 2.6); a2.set_xlabel("x"); a2.set_ylabel("p = m ẋ")
    a2.legend(fontsize=8, loc="upper right")
    a2.set_title(f"espacio de fases: {texto_T}  (oscilación pequeña: {2*np.pi/np.sqrt(8):.3f})", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_retorno()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_retorno, E=FloatSlider(min=-0.95, max=2.0, step=0.01, value=-0.5, description="E"));
```

## 3. Glosario de las primeras semanas · Esencial

| Término | Qué significa | Ejemplo |
|---|---|---|
| **grados de libertad** | cuántos números independientes fijan la configuración | péndulo plano: 1; péndulo doble: 2 |
| **coordenadas generalizadas** $q_j$ | esos números, escogidos como convenga | los ángulos $\theta_1$, $\theta_2$ |
| **espacio de configuración** | el conjunto de todas las configuraciones posibles | un círculo para el péndulo |
| **ligadura** | condición que restringe el movimiento | el hilo del péndulo: $x^2+y^2=\ell^2$ |
| **holónoma** | ligadura que se escribe como $f(q,t)=0$ | una cuenta en un aro |
| **no holónoma** | no se puede escribir así (involucra velocidades) | un disco que rueda sin deslizar en un plano |
| **esclerónoma / reónoma** | no depende / sí depende explícitamente del tiempo | aro quieto / aro que gira |
| **desplazamiento virtual** $\delta q$ | cambio imaginario, a tiempo congelado, compatible con las ligaduras | mover la cuenta sobre el aro sin dejar pasar el tiempo |
| **trabajo virtual** | trabajo de las fuerzas en un desplazamiento virtual | las normales hacen trabajo virtual cero |
| **fuerza generalizada** $Q_j$ | lo que multiplica a $\delta q_j$ en el trabajo virtual | un torque, si $q_j$ es un ángulo |
| **lagrangiano** $L$ | $T-V$ escrito en las $q_j$ y $\dot q_j$ | $\frac12m\ell^2\dot\theta^2+mg\ell\cos\theta$ |
| **ecuaciones de Euler-Lagrange** | $\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=0$ | dan $\ddot\theta=-\frac g\ell\sin\theta$ |
| **momento generalizado** $p_j$ | $\partial L/\partial\dot q_j$ | $m\ell^2\dot\theta$ es un momento angular |
| **coordenada cíclica** | no aparece en $L$; su momento se conserva | $\phi$ en una fuerza central |
| **funcional** | función de funciones: a cada curva le asigna un número | la longitud de una curva |
| **acción** $S$ | $\int L\,dt$ a lo largo de una trayectoria | estacionaria en la trayectoria real |
| **hamiltoniano** $H$ | $\sum p_j\dot q_j-L$, en función de $q$ y $p$ | casi siempre, la energía |
| **espacio de fases** | el plano (o espacio) de las $q$ y las $p$ | la curva de la visualización |

## 4. Notación que vas a ver · Esencial

| Símbolo | Se lee | Significa |
|---|---|---|
| $q_j$, $\dot q_j$ | "q jota", "q jota punto" | coordenada generalizada y su velocidad |
| $\frac{\partial L}{\partial\dot q_j}$ | "parcial de ele respecto a q punto jota" | derivada con $q$ y $t$ quietos |
| $\delta q$, $\delta\mathbf r$ | "delta q" | desplazamiento **virtual** (a tiempo congelado), distinto de $dq$ |
| $\delta S$, $\delta J$ | "variación de S" | cambio de un funcional al deformar la curva (Capítulo 2) |
| $Q_j$ | "q mayúscula jota" | fuerza generalizada |
| $\lambda$ | "lambda" | multiplicador de Lagrange (U04, U07) |
| $p_j$ | "p jota" | momento canónico, $\partial L/\partial\dot q_j$ |
| $H(q,p,t)$ | "hamiltoniano" | $\sum p\dot q-L$ |
| $\mu$ | "mu" | masa reducida $\frac{m_1m_2}{m_1+m_2}$ (U11) |
| $\ell$ | "ele" | ¡dos usos! longitud de un péndulo o momento angular por unidad de masa |
| $\mathbf I$, $I_{ij}$ | "tensor de inercia" | matriz $3\times3$ simétrica (U15) |
| $\boldsymbol\omega$ | "omega" | velocidad angular (vector) |
| $\varphi,\theta,\psi$ | "fi, theta, psi" | ángulos de Euler (U16) |

**Convenciones que confunden:** en esféricas, aquí $\theta$ es el ángulo polar (como en E&M y Oscilaciones; Vectorial usa la de Stewart). Algunos textos
llaman $\mathcal L$ al lagrangiano para no confundirlo con el momento angular $L$; aquí el momento angular es $\mathbf L$ en negrilla o $\ell$ por unidad de masa, y
se dice en cada caso. El signo del término magnético del lagrangiano depende de la convención de E&M; aquí, $L=\frac12mv^2-q\phi+q\,\mathbf v\cdot\mathbf A$ (SI).

## 5. Cómo se ven las dos primeras semanas · Esencial

**Temas** (orden del programa): espacio de configuración y grados de libertad; clasificación de ligaduras (holónomas, no holónomas, reónomas,
esclerónomas); desplazamientos virtuales y trabajo virtual; fuerza de inercia y principio de D'Alembert. **Tipo de ejercicio:** contar grados de libertad,
escoger coordenadas generalizadas, clasificar ligaduras y hallar condiciones de equilibrio con trabajo virtual, sin calcular reacciones.

**Ejercicio típico de primera semana, resuelto.** *Dos bloques de masas $m_1$ y $m_2$ están sobre dos planos inclinados sin fricción, de ángulos $\alpha_1$
y $\alpha_2$, que forman un techo. Una cuerda que pasa por una polea sin masa en la cumbre los une. ¿Cuándo están en equilibrio?*

1. **Grados de libertad:** cada bloque se mueve sobre una recta (1 coordenada cada uno) y la cuerda de longitud fija los liga: queda **uno**, la
   distancia $s$ que recorre el bloque 1 hacia abajo.
2. **Desplazamiento virtual:** si el bloque 1 baja $\delta s$, el bloque 2 sube $\delta s$ por su plano. Las normales son perpendiculares al
   movimiento y la tensión aparece dos veces con signos opuestos: su trabajo virtual total es cero.
3. **Trabajo virtual del peso:** el bloque 1 baja una altura $\delta s\sin\alpha_1$ y el 2 sube $\delta s\sin\alpha_2$:
   $\delta W=(m_1g\sin\alpha_1-m_2g\sin\alpha_2)\,\delta s$.
4. **Equilibrio:** $\delta W=0$ para todo $\delta s$, así que $m_1\sin\alpha_1=m_2\sin\alpha_2$. La tensión nunca apareció. Esa es la U02.

## 6. Quiz de salida: ¿ya puedo empezar la U01?

```{quiz} Salida · ¿listo para Mecánica Analítica?
? ¿Cuántos grados de libertad tiene un péndulo doble que se mueve en un plano (dos masas, dos varillas rígidas)?
= 2
> Cuatro coordenadas cartesianas menos dos ligaduras (las longitudes de las varillas): los dos ángulos.

? Con $r=1$, $\dot r=0$ y $\dot\theta=2$ en polares, ¿cuánto vale $v^2$?
= 4
> $v^2=\dot r^2+r^2\dot\theta^2=0+1\cdot4$.

? ¿Cuánto vale $\frac{\partial}{\partial\dot q}\left(\frac12m\dot q^2\cos q\right)$?
- [x] $m\dot q\cos q$
- [ ] $-\frac12m\dot q^2\sin q$ :: Esa es la derivada respecto a $q$, no a $\dot q$.
- [ ] $m\ddot q\cos q$ :: La derivada parcial no deriva respecto al tiempo: $\dot q$ es la variable.
> Se trata $q$ como constante y se deriva $\frac12m\dot q^2$.

? La solución de $\ddot r=\omega^2r$ con $r(0)=r_0$ y $\dot r(0)=0$ es:
- [x] $r_0\cosh\omega t$
- [ ] $r_0\cos\omega t$ :: Esa es la de $\ddot r=-\omega^2r$; aquí el signo es positivo.
- [ ] $r_0e^{\omega t}$ :: Cumple la ecuación pero no $\dot r(0)=0$.
> $\cosh$ es la combinación de $e^{\omega t}$ y $e^{-\omega t}$ con derivada nula en $0$.

? Si $R$ es una matriz de rotación, su inversa es:
- [x] su transpuesta
- [ ] ella misma :: Solo si la rotación es de $180°$ (o la identidad).
- [ ] $-R$ :: Su determinante sería $-1$ en 3D.
> $R^TR=I$.
```
