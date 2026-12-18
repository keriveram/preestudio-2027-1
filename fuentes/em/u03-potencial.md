# U03 · Potencial eléctrico

**Tiempo estimado:** 3 h · **Prerrequisitos:** el campo de la [U01](u01-coulomb-campo.ipynb), la ley de Gauss de
la [U02](u02-gauss.ipynb) y el [kit K3](kit3-integral-linea.ipynb) (integral de línea y gradiente).
**Al terminar podrás:** calcular diferencias de potencial a partir de $\mathbf E$ y el potencial de cargas
puntuales y distribuciones continuas, obtener $\mathbf E=-\nabla V$, dibujar equipotenciales e interpretar la
energía potencial de un sistema de cargas.

## La idea · Esencial

El campo eléctrico es un vector: para una distribución de cargas hay que sumar tres componentes y cuidar
direcciones. El **potencial** $V$ es un **escalar** que contiene la misma información. Como el campo
electrostático es conservativo (K3), el trabajo para llevar una carga de $A$ a $B$ no depende del camino, y se
puede definir una "altura eléctrica" en cada punto:

$$
\boxed{\ V(B)-V(A)=-\int_A^B\mathbf E\cdot d\mathbf l\ }
\qquad\qquad
\boxed{\ \mathbf E=-\nabla V\ }
$$

La analogía con la gravedad es exacta: $V$ es energía potencial **por unidad de carga** ($U=qV$), se mide en
voltios ($1\ \mathrm V=1\ \mathrm{J/C}$) y el campo apunta "cuesta abajo", hacia donde $V$ disminuye más rápido. Una
carga positiva suelta se mueve hacia potenciales menores; una negativa, hacia mayores. Lo que se mide con un
voltímetro es siempre una **diferencia** de potencial: el cero es una convención.

## 1. Del campo al potencial · Esencial

Se escoge un punto de referencia $\mathcal O$ donde $V=0$ y se define $V(P)=-\int_{\mathcal O}^P\mathbf E\cdot d\mathbf l$. Para
distribuciones **finitas** de carga se toma $\mathcal O$ en el infinito.

### Ejemplo 1 (carga puntual)

$\mathbf E=\frac{kq}{r^2}\hat{\mathbf r}$. Se integra por un camino radial desde el infinito hasta $r$ (cualquier otro
camino da lo mismo):

$$
V(r)=-\int_\infty^r\frac{kq}{r'^2}\,dr'=\frac{kq}{r}=\frac{q}{4\pi\varepsilon_0r}.
$$

Para varias cargas, por superposición, **se suman escalares**: $V=\sum_i\frac{kq_i}{|\mathbf r-\mathbf r_i|}$. No hay
componentes ni ángulos.

### Ejemplo 2 (esfera uniforme, por dentro)

Con el campo de la U02 ($E=\frac{kQ}{r^2}$ afuera, $E=\frac{kQr}{R^3}$ adentro), para $r<R$ hay que integrar en dos tramos:

$$
V(r)=-\int_\infty^R\frac{kQ}{r'^2}dr'-\int_R^r\frac{kQr'}{R^3}dr'=\frac{kQ}{R}+\frac{kQ}{2R^3}(R^2-r^2)=\frac{kQ}{2R}\left(3-\frac{r^2}{R^2}\right).
$$

En el centro, $V=\frac{3kQ}{2R}$: es 1.5 veces el de la superficie. $V$ es **continuo** aunque $E$ cambie de fórmula.

### Ejemplo 3 (placas paralelas)

Entre dos placas con $\pm\sigma$ el campo es uniforme, $E=\sigma/\varepsilon_0$ (U02). Si están separadas $d$, la
diferencia de potencial es $\Delta V=Ed$. Esta relación $E=\Delta V/d$ es la que se usa en el laboratorio: entre dos
placas a 100 V separadas 1 cm hay $10^4$ V/m.

## 2. Del potencial al campo · Esencial

Si se conoce $V(x,y,z)$, el campo sale derivando: $\mathbf E=-\nabla V=-\left(\frac{\partial V}{\partial x},\frac{\partial V}{\partial y},\frac{\partial V}{\partial z}\right)$. Por eso
muchas veces conviene **calcular $V$ (un escalar) y derivar**, en vez de sumar vectores.

### Ejemplo 4 (el anillo, otra vez)

Anillo de radio $a$ y carga $Q$; punto en el eje a altura $z$. Todos los trozos de anillo están a la misma
distancia $\sqrt{a^2+z^2}$, así que

$$
V(z)=\frac{kQ}{\sqrt{a^2+z^2}}\quad\Longrightarrow\quad E_z=-\frac{dV}{dz}=\frac{kQz}{(a^2+z^2)^{3/2}},
$$

el resultado de la U01 **sin pensar en componentes**. (Cuidado: con $V$ en el eje solo se obtiene $E_z$ en el
eje; para $E_x$ habría que conocer $V$ fuera del eje.)

### Ejemplo 5 (disco)

Disco de radio $a$ con densidad $\sigma$. Se parte en anillos de radio $s$ y carga $dq=\sigma\,2\pi s\,ds$:

$$
V(z)=\int_0^a\frac{k\,\sigma\,2\pi s\,ds}{\sqrt{s^2+z^2}}=\frac{\sigma}{2\varepsilon_0}\left(\sqrt{a^2+z^2}-|z|\right).
$$

(Sustitución $u=s^2+z^2$, como en la [U2A de Integral](../integral/u2a-sustitucion-partes.ipynb).) Derivando con $z>0$:
$E_z=\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{a^2+z^2}}\right)$, otra vez el resultado de la U01.

### Ejemplo 6 (dipolo, lejos)

Cargas $+q$ en $z=d/2$ y $-q$ en $z=-d/2$. A distancia $r\gg d$, en la dirección de ángulo polar $\theta$:
$r_\pm\approx r\mp\frac d2\cos\theta$, y

$$
V\approx kq\left(\frac1{r_+}-\frac1{r_-}\right)\approx\frac{kp\cos\theta}{r^2},\qquad p=qd.
$$

Cae como $1/r^2$ (una carga puntual cae como $1/r$): de lejos, el dipolo es "casi neutro". El campo, con el
gradiente en esféricas ($E_r=-\partial_rV$, $E_\theta=-\frac1r\partial_\theta V$), es $\mathbf E=\frac{kp}{r^3}(2\cos\theta\,\hat{\mathbf r}+\sin\theta\,\hat{\boldsymbol\theta})$.

> **Conexión con Cálculo Vectorial.** $\mathbf E=-\nabla V$ es el gradiente de la
> [U02 de Vectorial](../vectorial/u02-gradiente-cadena.ipynb): $\mathbf E$ es perpendicular a las curvas de nivel de $V$
> (las equipotenciales) y apunta hacia donde $V$ decrece más rápido. Que $V$ exista es el teorema de los
> campos conservativos de la [U06](../vectorial/u06-campos-integrales-linea.ipynb): $\nabla\times\mathbf E=\mathbf 0$.

## 3. Equipotenciales · Esencial

Una **superficie equipotencial** es un conjunto de puntos con el mismo $V$ (en 2D, una curva de nivel). Tres
hechos que salen del gradiente:

1. $\mathbf E$ es **perpendicular** a las equipotenciales en cada punto.
2. Mover una carga **sobre** una equipotencial no cuesta trabajo.
3. Donde las equipotenciales (dibujadas con el mismo $\Delta V$) están **más juntas**, el campo es **más intenso**:
   $E\approx\Delta V/\Delta n$.

Para una carga puntual son esferas; para placas paralelas, planos paralelos a las placas; en un conductor en
equilibrio, todo el conductor es una equipotencial (U04).

> **En el laboratorio, práctica 3 (líneas equipotenciales).** En el mismo montaje de la práctica 2 se mapearon las equipotenciales de
> 2, 5, 10, 15 y 18 V con 100 puntos. Cerca del plano eran casi rectas y cerca del anillo se curvaban y lo rodeaban. Con
> $E\approx\Delta V/\Delta n$, el campo sobre el eje creció de $(72\pm1)$ V/m a $(132\pm4)$ V/m al acercarse al anillo, y el promedio
> (≈ 91 V/m) coincidió en un 4 % con los 94 V/m de la práctica 2, medidos trazando líneas de campo. Dos métodos independientes
> dieron el mismo campo: es $\mathbf E=-\nabla V$ con datos. El ejercicio 11 usa estos números.

## Simulación: equipotenciales y líneas de campo

Hasta tres cargas en el plano (unidades con $k=1$). Las curvas de colores son equipotenciales espaciadas el
mismo $\Delta V$; las líneas grises son líneas de campo. Mueve la tercera carga y cambia los valores. Abajo, el perfil
de $V$ a lo largo del eje $x$.

```{code-cell}
:tags: [hide-input]
def dibujar_equipotenciales(q1=1.0, q2=-1.0, q3=0.0, x3=0.0, y3=1.0):
    cargas = [(q1, -1.0, 0.0), (q2, 1.0, 0.0), (q3, x3, y3)]
    cargas = [c for c in cargas if abs(c[0]) > 1e-9]
    g = np.linspace(-3, 3, 401)
    X, Y = np.meshgrid(g, g)
    V = np.zeros_like(X); Ex = np.zeros_like(X); Ey = np.zeros_like(X)
    for q, xq, yq in cargas:
        R = np.sqrt((X - xq)**2 + (Y - yq)**2) + 1e-9
        V += q / R
        Ex += q * (X - xq) / R**3
        Ey += q * (Y - yq) / R**3
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 8.6), gridspec_kw={"height_ratios": [3, 1.2]})
    niveles = np.linspace(-3, 3, 25)
    cs = a1.contour(X, Y, np.clip(V, -4, 4), levels=niveles, cmap="coolwarm", linewidths=1.2)
    a1.streamplot(X, Y, Ex, Ey, color="0.55", density=1.1, linewidth=0.8, arrowsize=0.8)
    for q, xq, yq in cargas:
        a1.plot(xq, yq, "o", ms=8 + 4 * abs(q), color="C3" if q > 0 else "C0", mec="k")
    fig.colorbar(cs, ax=a1, label="V (k = 1)")
    a1.set_xlim(-3, 3); a1.set_ylim(-3, 3); a1.set_aspect("equal")
    a1.set_xlabel("x"); a1.set_ylabel("y"); a1.set_title("equipotenciales (color) y líneas de campo (gris)", fontsize=10)
    i0 = np.argmin(np.abs(g))
    a2.plot(g, np.clip(V[i0, :], -6, 6), "k", lw=2)
    a2.axhline(0, color="0.5", lw=0.8)
    a2.set_ylim(-6, 6); a2.set_xlabel("x (sobre y = 0)"); a2.set_ylabel("V(x, 0)")
    a2.set_title("perfil del potencial sobre el eje x", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_equipotenciales()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_equipotenciales,
         q1=FloatSlider(min=-2, max=2, step=0.5, value=1.0, description="q₁ en (−1,0)"),
         q2=FloatSlider(min=-2, max=2, step=0.5, value=-1.0, description="q₂ en (1,0)"),
         q3=FloatSlider(min=-2, max=2, step=0.5, value=0.0, description="q₃"),
         x3=FloatSlider(min=-2.5, max=2.5, step=0.25, value=0.0, description="x₃"),
         y3=FloatSlider(min=-2.5, max=2.5, step=0.25, value=1.0, description="y₃"));
```

**Para explorar:**

1. Dipolo ($q_1=1$, $q_2=-1$): la recta $x=0$ es la equipotencial $V=0$. Las líneas de campo cruzan cada curva
   de color en ángulo recto.
2. Dos cargas iguales ($q_1=q_2=1$): entre ellas aparece un **punto de silla** de $V$ en el origen, donde $\mathbf E=\mathbf 0$.
   Es el "punto de silla" de la [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb).
3. $q_1=2$, $q_2=-1$: lejos, las equipotenciales vuelven a ser casi círculos, como las de una sola carga de $+1$.
4. Mira el perfil: cerca de cada carga $V$ se dispara, y la pendiente del perfil es $-E_x$.

## 4. Energía potencial de un sistema de cargas · Esencial

Para traer una carga $q_2$ desde el infinito hasta distancia $r$ de $q_1$ hay que hacer un trabajo $W=q_2V_1=\frac{kq_1q_2}{r}$.
Esa es la **energía de la pareja**. Para un sistema, se suma sobre **cada pareja una sola vez**:

$$
\boxed{\ U=\sum_{i<j}\frac{kq_iq_j}{r_{ij}}=\frac12\sum_i q_iV_i\ }
$$

donde $V_i$ es el potencial en la posición de $q_i$ debido a **las demás**. $U>0$ significa que costó trabajo
armar el sistema (las cargas se repelen en promedio); $U<0$, que el sistema está "ligado".

### Ejemplo 7 (cuadrado de cargas)

Cuatro cargas $q$ en los vértices de un cuadrado de lado $a$: hay 4 parejas a distancia $a$ y 2 a distancia
$a\sqrt2$. $U=\frac{kq^2}{a}\left(4+\frac{2}{\sqrt2}\right)=\frac{kq^2}{a}(4+\sqrt2)\approx5.41\frac{kq^2}{a}$.

### Ejemplo 8 (el electronvoltio)

Un electrón acelerado desde el reposo por una diferencia de potencial de $1$ V gana una energía cinética
$e\cdot1\ \mathrm V=1.602\times10^{-19}$ J $=1$ eV. En un tubo con $\Delta V=2000$ V: $K=2000$ eV y
$v=\sqrt{2K/m}=\sqrt{2\cdot3.2\times10^{-16}/9.11\times10^{-31}}\approx2.65\times10^7$ m/s (todavía no relativista).

## 5. Energía en el campo y ecuaciones de Poisson y Laplace · Para profundizar

**Energía en el campo.** La energía de una distribución continua, $U=\frac12\int\rho V\,dV$, se puede reescribir
(con $\rho=\varepsilon_0\nabla\cdot\mathbf E$ y el teorema de la divergencia) como

$$
U=\frac{\varepsilon_0}{2}\int_{\text{todo el espacio}}E^2\,dV.
$$

Es decir, la energía se puede pensar como **guardada en el campo**, con densidad $u=\frac{\varepsilon_0}{2}E^2$. Para una
esfera conductora de radio $R$ con carga $Q$ (campo solo afuera): $U=\frac{\varepsilon_0}{2}\int_R^\infty\left(\frac{kQ}{r^2}\right)^24\pi r^2dr=\frac{kQ^2}{2R}$.
Una carga puntual ($R\to0$) tendría energía infinita: es uno de los problemas abiertos de la física clásica.

**Poisson y Laplace.** Combinando $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ con $\mathbf E=-\nabla V$:

$$
\nabla^2V=-\frac{\rho}{\varepsilon_0}\quad(\text{Poisson}),\qquad\nabla^2V=0\ \text{donde no hay carga}\quad(\text{Laplace}).
$$

Toda la electrostática cabe en una ecuación diferencial para un escalar. Las soluciones de Laplace no tienen
máximos ni mínimos locales en el interior (por eso no hay equilibrio estable para una carga en un campo
electrostático: **teorema de Earnshaw**), y el valor de $V$ en un punto es el promedio de $V$ sobre cualquier
esfera centrada en él. El método numérico más simple ("relajación": reemplazar cada punto por el promedio de sus
vecinos) sale de ahí (ejercicio 10).

> **Conexión con Cálculo Vectorial.** La hessiana del potencial de una carga tiene traza cero ($\nabla^2V=0$ en el vacío), de ahí que no haya mínimos y el teorema de Earnshaw: es el ejercicio 14 de la [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb).

## Ejercicios

**1 ★.** ¿Cuánto trabajo hace el campo sobre un protón que pasa de un punto a $+150$ V a otro a $+50$ V? ¿Gana o
pierde energía cinética?

<details>
<summary>Solución completa</summary>

$W=-\Delta U=-q\Delta V=-(1.602\times10^{-19})(50-150)=1.60\times10^{-17}$ J $=100$ eV. El campo hace trabajo positivo: el
protón "baja" y gana 100 eV de energía cinética.

</details>

**2 ★.** Una carga de $3$ nC está en el origen. ¿Cuál es la diferencia de potencial entre un punto a $10$ cm y
otro a $30$ cm? ¿Cuál está a mayor potencial?

<details>
<summary>Solución completa</summary>

$V(0.1)-V(0.3)=kq\left(\frac1{0.1}-\frac1{0.3}\right)=8.99\times10^9\cdot3\times10^{-9}\cdot6.67=180$ V. El más cercano está a mayor potencial.

</details>

**3 ★ · opcional** *(repite el Ejemplo 7).* Tres cargas $q$, $q$ y $-2q$ en los vértices de un triángulo equilátero de lado
$a$. Halla la energía del sistema.

<details>
<summary>Solución completa</summary>

Parejas: $q\cdot q$, $q(-2q)$, $q(-2q)$. $U=\frac{k}{a}(q^2-2q^2-2q^2)=-\frac{3kq^2}{a}$: el sistema está ligado.

</details>

**4 ★★.** El potencial en una región es $V(x,y,z)=3x^2y-yz^2$ (en voltios, con $x,y,z$ en metros). Halla $\mathbf E$ en
$(1,2,1)$. ¿Hay carga en esa región? ¿Cuánta densidad?

<details>
<summary>Pista 1</summary>

$\mathbf E=-\nabla V$. Para la densidad usa Poisson: $\rho=-\varepsilon_0\nabla^2V$.

</details>

<details>
<summary>Solución completa</summary>

$\nabla V=(6xy,\ 3x^2-z^2,\ -2yz)$, que en $(1,2,1)$ vale $(12,2,-4)$; así $\mathbf E=(-12,-2,4)$ V/m.
$\nabla^2V=6y-2y=4y$, así que $\rho=-4\varepsilon_0y$: sí hay carga, $\rho(1,2,1)=-8\varepsilon_0\approx-7.1\times10^{-11}$ C/m³.

</details>

**5 ★★.** Una varilla de largo $L$ con densidad uniforme $\lambda$ está sobre el eje $x$ entre $0$ y $L$. Halla el
potencial en el punto $(-d,0)$, a distancia $d$ de un extremo, sobre la prolongación de la varilla. Comprueba el
límite $d\gg L$.

<details>
<summary>Pista 1</summary>

$dV=\frac{k\lambda\,dx}{x+d}$, con $x$ de $0$ a $L$.

</details>

<details>
<summary>Solución completa</summary>

$V=k\lambda\ln\frac{L+d}{d}$. Si $d\gg L$: $\ln(1+L/d)\approx L/d$ (Taylor, [U5B de Integral](../integral/u5b-potencias-taylor.ipynb)), y
$V\approx\frac{k\lambda L}{d}=\frac{kQ}{d}$: una carga puntual ✓.

</details>

**6 ★★.** Halla la diferencia de potencial entre dos puntos a distancias $s_1$ y $s_2$ de un **hilo infinito** con
densidad $\lambda$. ¿Por qué no se puede tomar $V=0$ en el infinito?

<details>
<summary>Pista 1</summary>

Integra el campo de la U02, $E=\frac{\lambda}{2\pi\varepsilon_0s}$, en dirección radial.

</details>

<details>
<summary>Solución completa</summary>

$V(s_2)-V(s_1)=-\int_{s_1}^{s_2}\frac{\lambda}{2\pi\varepsilon_0s}ds=\frac{\lambda}{2\pi\varepsilon_0}\ln\frac{s_1}{s_2}$. Si $s_2\to\infty$, el logaritmo diverge: un hilo
infinito tiene carga infinita y la referencia en el infinito no sirve. Se toma $V=0$ a una distancia $s_0$
cualquiera: $V(s)=\frac{\lambda}{2\pi\varepsilon_0}\ln\frac{s_0}{s}$.

</details>

**7 ★★.** Un núcleo de oro ($Z=79$, radio $\approx7\times10^{-15}$ m) y una partícula alfa ($Z=2$) que llega de frente.
¿Qué energía cinética mínima (en MeV) necesita la alfa para tocar la superficie del núcleo? (Es el experimento
de Rutherford: las alfas de 5 MeV no llegaban.)

<details>
<summary>Solución completa</summary>

Conservación de energía: $K=\frac{k(2e)(79e)}{r}=\frac{8.99\times10^9\cdot158\cdot(1.602\times10^{-19})^2}{7\times10^{-15}}=5.2\times10^{-12}$ J $\approx32$ MeV.
Con 5 MeV la alfa se detiene a unos $45\times10^{-15}$ m: nunca toca el núcleo y solo siente la fuerza de Coulomb.

</details>

**8 ★★★.** Halla $V(r)$ dentro y fuera de una **cáscara esférica** de radio $R$ y carga $Q$, y dibújalo. ¿Por qué $V$
no es cero adentro si $E$ sí lo es?

<details>
<summary>Solución completa</summary>

Afuera: $V=\frac{kQ}{r}$. Adentro, $E=0$, así que $V$ es **constante** e igual a su valor en la superficie: $V=\frac{kQ}{R}$.
$E=0$ dice que $V$ no **cambia**, no que valga cero; como en un piso plano a 2600 m de altura: no hay pendiente,
pero la altura no es cero.

</details>

**9 ★★★ · opcional.** Comprueba el campo del dipolo: a partir de $V=\frac{kp\cos\theta}{r^2}$, halla $E_r$ y $E_\theta$. ¿Dónde es
horizontal el campo (perpendicular al eje del dipolo)?

<details>
<summary>Pista 1</summary>

$E_r=-\frac{\partial V}{\partial r}$, $E_\theta=-\frac1r\frac{\partial V}{\partial\theta}$. "Horizontal" significa $E_z=E_r\cos\theta-E_\theta\sin\theta=0$.

</details>

<details>
<summary>Solución completa</summary>

$E_r=\frac{2kp\cos\theta}{r^3}$, $E_\theta=\frac{kp\sin\theta}{r^3}$. $E_z\propto2\cos^2\theta-\sin^2\theta=0\Rightarrow\tan^2\theta=2$, es decir
$\theta\approx54.7°$ (y $125.3°$): en esos dos conos el campo del dipolo es perpendicular a su eje.

</details>

**10 ★★★ (Python).** Resuelve la ecuación de Laplace por **relajación** en un cuadrado de $50\times50$ puntos con
$V=1$ en el lado de arriba y $V=0$ en los otros tres. ¿Cuánto vale $V$ en el centro? (Respuesta exacta por
simetría: $1/4$.)

<details>
<summary>Pista 1</summary>

Repite muchas veces: `V[1:-1,1:-1] = 0.25*(V[2:,1:-1]+V[:-2,1:-1]+V[1:-1,2:]+V[1:-1,:-2])`, volviendo a
imponer los bordes.

</details>

<details>
<summary>Solución completa</summary>

Por superposición: si se suman las cuatro soluciones con $V=1$ en un lado distinto, se obtiene $V=1$ en todo el
borde, cuya solución es $V\equiv1$. Por simetría las cuatro valen lo mismo en el centro, así que cada una da $1/4$.
La relajación, con unos miles de iteraciones, llega a $0.250$ (ver la celda de abajo).

</details>

```{code-cell}
:tags: [hide-input]
# Ejercicio 10: relajación de Jacobi para la ecuación de Laplace
N = 51
V = np.zeros((N, N)); V[-1, :] = 1.0          # fila de arriba a 1 V
for _ in range(4000):
    V[1:-1, 1:-1] = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
fig, ax = plt.subplots(figsize=(5.2, 4.4))
im = ax.imshow(V, origin="lower", extent=[0, 1, 0, 1], cmap="viridis")
ax.contour(np.linspace(0, 1, N), np.linspace(0, 1, N), V, levels=np.linspace(0.1, 0.9, 9), colors="w", linewidths=0.8)
fig.colorbar(im, label="V (voltios)"); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
ax.set_title(f"Laplace por relajación: V(centro) = {V[N//2, N//2]:.3f}", fontsize=10)
plt.show()
```

**11 ★ (datos de la práctica 3).** Donde se midió $E=72$ V/m, ¿qué distancia separa dos equipotenciales que difieren en
$5$ V? ¿Y donde se midió $132$ V/m? ¿Cuántas veces más juntas quedan cerca del anillo?

<details>
<summary>Solución completa</summary>

$\Delta n\approx\frac{\Delta V}{E}$: $\frac{5}{72}=0.069$ m $\approx6.9$ cm y $\frac{5}{132}=0.038$ m $\approx3.8$ cm. Quedan
$\frac{132}{72}\approx1.8$ veces más juntas: en el mapa se ve como equipotenciales que se aprietan contra el anillo.

</details>

**12 ★★★ (tipo parcial: potencial con una cavidad).** Sigue con el cilindro con agujero del
[ejercicio 12 de la U02](u02-gauss.ipynb): radio $R$, densidad $\rho$, agujero de radio $a$ con su eje a distancia $d$ del eje
del cilindro, con $a<d$ y $d+a<R$. (a) Halla la diferencia de potencial entre el centro del agujero y el eje del cilindro.
(b) Comprueba que con $a\to0$ recuperas el cilindro lleno. (c) ¿Cuál de los dos puntos está a mayor potencial si $\rho>0$?

<details>
<summary>Pista 1</summary>

Superposición otra vez: cilindro lleno de densidad $\rho$ más cilindro de radio $a$ con densidad $-\rho$. Calcula la
diferencia de potencial que produce cada uno entre los dos puntos y súmalas.

</details>

<details>
<summary>Pista 2</summary>

Para el cilindro lleno, dentro, $E=\frac{\rho s}{2\varepsilon_0}$ y $V(d)-V(0)=-\frac{\rho d^2}{4\varepsilon_0}$. Para el cilindro del agujero, el eje
del cilindro grande queda **fuera** de él (porque $d>a$): integra su campo de adentro ($\propto s'$) de $0$ a $a$ y el de
afuera ($\propto\frac1{s'}$) de $a$ a $d$.

</details>

<details>
<summary>Solución completa</summary>

Cilindro lleno: $V_1(\text{agujero})-V_1(\text{eje})=-\frac{\rho d^2}{4\varepsilon_0}$.
Cilindro del agujero (densidad $-\rho$): adentro $E=-\frac{\rho s'}{2\varepsilon_0}$ y afuera $E=-\frac{\rho a^2}{2\varepsilon_0s'}$ (radiales). Entonces
$V_2(0)-V_2(d)=\int_0^aE\,ds'+\int_a^dE\,ds'=-\frac{\rho a^2}{4\varepsilon_0}-\frac{\rho a^2}{2\varepsilon_0}\ln\frac da$. Sumando:

$$
V(\text{centro del agujero})-V(\text{eje})=-\frac{\rho}{4\varepsilon_0}\left[d^2+a^2+2a^2\ln\frac da\right].
$$

(b) Con $a\to0$, $a^2\ln\frac da\to0$ y queda $-\frac{\rho d^2}{4\varepsilon_0}$, la del cilindro lleno.
(c) El corchete es positivo, así que con $\rho>0$ el eje está a mayor potencial: el campo apunta hacia afuera, del eje
hacia el agujero, como encontraste en la U02.

</details>

## Errores comunes

- **Sumar potenciales como vectores** (o, al revés, sumar campos como escalares). $V$ se suma con signo y sin
  ángulos; $\mathbf E$, por componentes.
- **Olvidar el signo menos.** $\Delta V=-\int\mathbf E\cdot d\mathbf l$: al avanzar **a favor** del campo, el potencial **baja**.
- **"Donde $E=0$, $V=0$"** (o al revés). En el centro de un dipolo $V=0$ pero $E\neq0$; dentro de una cáscara cargada
  $E=0$ pero $V\neq0$.
- **Contar dos veces cada pareja** en la energía de un sistema: $\sum_{i<j}$, o $\frac12\sum_i q_iV_i$ con el $\frac12$.

## Quiz

```{quiz} U03 · Potencial eléctrico
? Un electrón se suelta en reposo en una región con campo eléctrico. Se mueve hacia:
- [x] potenciales mayores
- [ ] potenciales menores :: Eso hace una carga positiva. Para el electrón, $U=-eV$ baja cuando $V$ sube.
- [ ] donde $V=0$ :: El cero de $V$ es una convención; no atrae nada.
> Las cargas negativas "suben" en potencial porque así baja su energía potencial $U=qV$.

? Las líneas de campo eléctrico cruzan las superficies equipotenciales:
- [x] perpendicularmente
- [ ] tangencialmente :: Entonces mover una carga sobre la equipotencial costaría trabajo.
- [ ] a 45° :: No hay un ángulo fijo distinto de 90°.
> $\mathbf E=-\nabla V$ y el gradiente es perpendicular a las curvas de nivel.

? Entre dos placas separadas 2 mm hay una diferencia de potencial de 12 V. ¿Cuánto vale el campo, en V/m?
= 6000
> $E=\Delta V/d=12/0.002$.

? Si $V(x)=5x^2$ (en V, con $x$ en m), ¿cuánto vale $E_x$ en $x=1$ m, en V/m?
= -10
> $E_x=-dV/dx=-10x$.

? En el punto medio entre dos cargas $+q$ y $-q$:
- [x] $V=0$ y $\mathbf E\neq\mathbf 0$
- [ ] $V=0$ y $\mathbf E=\mathbf 0$ :: Los dos campos apuntan hacia la carga negativa: se suman.
- [ ] $V\neq0$ y $\mathbf E=\mathbf 0$ :: Eso pasa entre dos cargas iguales.
> $V$ es escalar y se cancela; $\mathbf E$ es vector y se refuerza.

? Cuatro cargas iguales en los vértices de un cuadrado: ¿cuántas parejas hay que sumar para la energía?
= 6
> $\binom42=6$: cuatro lados y dos diagonales.
```

## Tarjetas de repaso

<details>
<summary>Definición</summary>

$V(B)-V(A)=-\int_A^B\mathbf E\cdot d\mathbf l$; $\mathbf E=-\nabla V$. $U=qV$. $1$ V $=1$ J/C; $1$ eV $=1.602\times10^{-19}$ J.

</details>

<details>
<summary>Potenciales clave</summary>

Puntual $\frac{kq}{r}$. Anillo en el eje $\frac{kQ}{\sqrt{a^2+z^2}}$. Disco $\frac{\sigma}{2\varepsilon_0}(\sqrt{a^2+z^2}-|z|)$. Dipolo $\frac{kp\cos\theta}{r^2}$. Placas $\Delta V=Ed$.

</details>

<details>
<summary>Equipotenciales</summary>

$\mathbf E\perp$ equipotenciales; moverse sobre ellas no cuesta trabajo; más juntas = campo más intenso.

</details>

<details>
<summary>Energía de un sistema</summary>

$U=\sum_{i<j}\frac{kq_iq_j}{r_{ij}}=\frac12\sum_iq_iV_i$. En el campo: $u=\frac{\varepsilon_0}{2}E^2$.

</details>

<details>
<summary>Poisson y Laplace</summary>

$\nabla^2V=-\rho/\varepsilon_0$; sin carga, $\nabla^2V=0$: sin máximos ni mínimos interiores, $V$ = promedio de sus vecinos.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: en el capítulo de **interacción eléctrica**, el **potencial eléctrico** y la relación
  entre campo y potencial; la **energía de un sistema de cargas** en el capítulo de campos estáticos.
- **Kleppner-Kolenkow**: el capítulo de **energía** (fuerzas conservativas y energía potencial) es la base mecánica
  del potencial.
- **Marsden-Tromba**: la sección de **campos gradiente** (campos conservativos e independencia del camino).
- Otras lecturas estándar: Purcell, el capítulo de potencial eléctrico; Griffiths, la sección sobre el
  potencial eléctrico y la ecuación de Laplace.
