# U06 · Campos vectoriales e integrales de línea

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U02](u02-gradiente-cadena.ipynb) (gradiente) y
longitud de arco ([U3B de Integral](../integral/u3b-arco-masa-trabajo-edo.ipynb)).
**Al terminar podrás:** parametrizar curvas y calcular su longitud, dibujar e interpretar campos
vectoriales, calcular integrales de línea de campos escalares (masa de un alambre) y vectoriales
(trabajo, circulación), reconocer un campo conservativo, encontrar su función potencial y usar
el teorema fundamental de las integrales de línea.

## La idea · Esencial

Un **campo vectorial** pone una flecha en cada punto: la velocidad del viento en un mapa del
clima, la del agua en un río, la fuerza de gravedad alrededor de la Tierra, el campo eléctrico
alrededor de una carga.

En Mecánica, el trabajo de una fuerza constante en un desplazamiento recto es
$W=\mathbf F\cdot\Delta\mathbf r$. Si la fuerza cambia de punto a punto y el camino es curvo, se
parte el camino en pedacitos casi rectos $d\mathbf r$ y se suman los $\mathbf F\cdot d\mathbf r$:

$$
W=\int_C\mathbf F\cdot d\mathbf r .
$$

Esa es la **integral de línea**. Solo cuenta la componente de la fuerza **a lo largo** del
camino. La pregunta central de la unidad es cuándo el resultado depende solo de dónde empiezas y
dónde terminas, y no del camino. Esos campos se llaman **conservativos**, y para ellos existe una
energía potencial: es la razón matemática de la conservación de la energía.

## 1. Curvas parametrizadas · Esencial

Una curva es el recorrido de un punto móvil, $\mathbf r(t)=(x(t),y(t),z(t))$ con $a\le t\le b$.

- **Velocidad:** $\mathbf r'(t)$, tangente a la curva. **Rapidez:** $|\mathbf r'(t)|$.
- **Longitud de arco:** $L=\int_a^b|\mathbf r'(t)|\,dt$, y el elemento de longitud es $ds=|\mathbf r'(t)|\,dt$.

Tres parametrizaciones que se usan todo el tiempo:

| Curva | Parametrización |
|---|---|
| segmento de $A$ a $B$ | $\mathbf r(t)=A+t(B-A)$, $0\le t\le1$ |
| circunferencia de radio $R$ centrada en $(x_0,y_0)$, antihoraria | $(x_0+R\cos t,\ y_0+R\sin t)$, $0\le t\le2\pi$ |
| gráfica $y=g(x)$ | $(t,\ g(t))$ |

### Ejemplo 1 (hélice)

$\mathbf r(t)=(\cos t,\sin t,ct)$ sube mientras gira. $\mathbf r'=(-\sin t,\cos t,c)$,
$|\mathbf r'|=\sqrt{1+c^2}$ y una vuelta mide $2\pi\sqrt{1+c^2}$. Es la trayectoria de una carga
en un campo magnético uniforme cuando tiene velocidad a lo largo del campo.

> **Conexión con Cálculo Integral.** Las curvas planas parametrizadas, con sus tangentes
> $\frac{dy}{dx}=\frac{y'}{x'}$, el área $\int y\,x'\,dt$ y la longitud de la cicloide, están
> en la [U4B de Integral](../integral/u4b-parametricas.ipynb). Aquí se usa lo mismo en forma
> vectorial y en tres dimensiones.

## 2. Campos vectoriales · Esencial

Un campo vectorial en el plano es $\mathbf F(x,y)=(P(x,y),\,Q(x,y))$. Se dibuja con flechas en una
cuadrícula y con **líneas de campo**, curvas tangentes al campo en cada punto (en un fluido, las
trayectorias de las partículas).

| Campo | Cómo se ve |
|---|---|
| $(x,y)$ | flechas radiales hacia afuera, más largas lejos del origen |
| $(-y,x)$ | giro antihorario alrededor del origen (rotación rígida) |
| $-\frac{k\,\mathbf r}{\lvert\mathbf r\rvert^3}$ | atracción hacia el origen que cae como $\frac{1}{r^2}$ (gravedad) |
| $\nabla f$ | perpendicular a las curvas de nivel de $f$ (campo gradiente) |

## 3. Integral de línea de un campo escalar · Esencial

Si $f$ es una densidad por unidad de longitud (masa o carga de un alambre),

$$
\int_Cf\,ds=\int_a^bf(\mathbf r(t))\,|\mathbf r'(t)|\,dt .
$$

No depende de la parametrización ni del sentido en que se recorra la curva.

### Ejemplo 2

Un alambre con forma de semicircunferencia $x^2+y^2=R^2$, $y\ge0$, tiene densidad
$\lambda=\lambda_0\frac{y}{R}$ (más denso arriba). Con $\mathbf r=(R\cos t,R\sin t)$, $ds=R\,dt$:

$$
M=\int_0^\pi\lambda_0\sin t\cdot R\,dt=2\lambda_0R .
$$

## 4. Integral de línea de un campo vectorial · Esencial

$$
\int_C\mathbf F\cdot d\mathbf r=\int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt=\int_CP\,dx+Q\,dy\;(+R\,dz).
$$

- Es la integral de la componente tangencial: $\int_C\mathbf F\cdot\mathbf T\,ds$.
- **El sentido importa:** recorrer la curva al revés cambia el signo.
- Si $C$ es cerrada se escribe $\oint_C\mathbf F\cdot d\mathbf r$ y se llama **circulación**.

### Ejemplo 3

Circulación de $\mathbf F=(-y,x)$ por la circunferencia unitaria, en sentido antihorario: con
$\mathbf r=(\cos t,\sin t)$, $\mathbf F\cdot\mathbf r'=(-\sin t)(-\sin t)+\cos t\cos t=1$, así que

$$
\oint_C\mathbf F\cdot d\mathbf r=\int_0^{2\pi}1\,dt=2\pi .
$$

El campo empuja siempre a favor del movimiento. En cambio, para $\mathbf F=(x,y)$ (radial) el campo
es perpendicular a la circunferencia y la circulación es 0.

### Ejemplo 4 (dos caminos, dos respuestas)

$\mathbf F=(-y,x)$ de $(0,0)$ a $(1,1)$:

- por la recta $(t,t)$: $\int_0^1(-t+t)\,dt=0$;
- por la parábola $(t,t^2)$: $\int_0^1(-t^2,\,t)\cdot(1,2t)\,dt=\int_0^1t^2\,dt=\frac13$.

El trabajo **depende del camino**: este campo no es conservativo.

## Simulación: trabajo a lo largo de tres caminos

Tres caminos van de $(0,0)$ a $(1,1)$: la recta, la parábola $y=x^2$ y un cuarto de
circunferencia. A la izquierda, el campo y los caminos; a la derecha, el trabajo acumulado
$\int_0^t\mathbf F\cdot\mathbf r'\,dt$ a lo largo de cada uno. Con el campo conservativo las tres
curvas terminan en el mismo valor; con los otros, no.

```{code-cell}
:tags: [hide-input]
_integrar = getattr(np, "trapezoid", None) or np.trapz

CAMPOS_LINEA = {
    "conservativo: F = (y, x)": lambda x, y: (y, x),
    "giro: F = (−y, x)": lambda x, y: (-y, x),
    "F = (x², xy)": lambda x, y: (x**2, x * y),
}
t = np.linspace(0, 1, 801)
CAMINOS = {
    "recta": ((t, t), (np.ones_like(t), np.ones_like(t))),
    "parábola y = x²": ((t, t**2), (np.ones_like(t), 2 * t)),
    "cuarto de circunferencia": ((1 - np.cos(np.pi * t / 2), np.sin(np.pi * t / 2)),
                                 (np.pi / 2 * np.sin(np.pi * t / 2), np.pi / 2 * np.cos(np.pi * t / 2))),
}

def dibujar_trabajo(campo="conservativo: F = (y, x)"):
    F = CAMPOS_LINEA[campo]
    fig, (izq, der) = plt.subplots(1, 2, figsize=(11, 4.6))
    g = np.linspace(-0.2, 1.4, 13)
    X, Y = np.meshgrid(g, g)
    U, V = F(X, Y)
    izq.quiver(X, Y, U, V, color="0.55", angles="xy")
    finales = []
    for k, (nombre, ((x, y), (dx, dy))) in enumerate(CAMINOS.items()):
        P, Q = F(x, y)
        integrando = P * dx + Q * dy
        acumulado = np.r_[0, np.cumsum((integrando[1:] + integrando[:-1]) / 2 * np.diff(t))]
        izq.plot(x, y, color=f"C{k}", lw=2.5, label=nombre)
        der.plot(t, acumulado, color=f"C{k}", lw=2.5, label=f"{nombre}: W = {acumulado[-1]:.4f}")
    izq.plot([0, 1], [0, 1], "ko", ms=5)
    izq.set_aspect("equal"); izq.set_xlim(-0.2, 1.4); izq.set_ylim(-0.2, 1.4)
    izq.set_xlabel("x"); izq.set_ylabel("y"); izq.set_title(campo); izq.legend(fontsize=8, loc="upper left")
    der.set_xlabel("parámetro t (de A = (0,0) a B = (1,1))"); der.set_ylabel("trabajo acumulado")
    der.legend(fontsize=8, loc="upper left"); der.set_title("∫ F · dr a lo largo de cada camino")
    plt.tight_layout(); plt.show()

dibujar_trabajo()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_trabajo, campo=Dropdown(options=list(CAMPOS_LINEA)));
```

## 5. Campos conservativos y el teorema fundamental · Esencial

> **Teorema fundamental de las integrales de línea.** Si $\mathbf F=\nabla f$ y $C$ va de $A$ a $B$:
> $$\int_C\nabla f\cdot d\mathbf r=f(B)-f(A).$$

Es el teorema fundamental del cálculo con la regla de la cadena:
$\frac{d}{dt}f(\mathbf r(t))=\nabla f\cdot\mathbf r'(t)$. Consecuencias equivalentes (en una región
abierta y conexa):

$$
\mathbf F=\nabla f\iff\int_C\mathbf F\cdot d\mathbf r\text{ no depende del camino}\iff\oint_C\mathbf F\cdot d\mathbf r=0\text{ en toda curva cerrada}.
$$

Un campo así se llama **conservativo** y $f$ es su **función potencial**. En física se define la
energía potencial con el signo contrario, $\mathbf F=-\nabla U$, de modo que
$W_{A\to B}=U(A)-U(B)$: el trabajo de la fuerza es lo que se pierde de energía potencial.

**Prueba práctica en el plano.** Si $\mathbf F=(P,Q)$ es conservativo, por Clairaut
$\frac{\partial P}{\partial y}=f_{xy}=f_{yx}=\frac{\partial Q}{\partial x}$. Al revés, si
$\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}$ en una región **sin huecos**
(simplemente conexa), el campo es conservativo.

**Cómo encontrar el potencial:** integra $P$ respecto a $x$ (la "constante" es una función
$g(y)$) y ajusta $g$ para que la derivada respecto a $y$ dé $Q$.

### Ejemplo 5

$\mathbf F=(2xy+y^2,\ x^2+2xy)$. $P_y=2x+2y=Q_x$ ✓. Integrando $P$ en $x$: $f=x^2y+xy^2+g(y)$, y
$f_y=x^2+2xy+g'(y)=Q$ obliga a $g'=0$. Potencial: $f=x^2y+xy^2$. El trabajo de $(0,0)$ a $(1,2)$
por **cualquier** camino es $f(1,2)-f(0,0)=2+4=6$.

> **Conexión con Electricidad y Magnetismo.** El campo electrostático es conservativo, y la
> diferencia de potencial se define con una integral de línea:
> $V(B)-V(A)=-\int_A^B\mathbf E\cdot d\mathbf r$. Que no dependa del camino es lo que permite hablar
> de "el voltaje entre dos puntos". En cambio, el campo eléctrico inducido por un flujo magnético
> variable **no** es conservativo, y su circulación $\oint\mathbf E\cdot d\mathbf r$ es la fem de la
> ley de Faraday. El [kit K3 de E&M](../em/kit3-integral-linea.ipynb) resume lo indispensable antes
> de la [U03 de E&M](../em/u03-potencial.ipynb).

## 6. Cuando la región tiene un hueco · Para profundizar

$\mathbf F=\dfrac{(-y,\ x)}{x^2+y^2}$ está definido en todo el plano menos el origen y cumple
$P_y=Q_x$ (compruébalo). Pero su circulación por la circunferencia unitaria es

$$
\oint\mathbf F\cdot d\mathbf r=\int_0^{2\pi}\frac{\sin^2t+\cos^2t}{1}\,dt=2\pi\neq0 .
$$

No es conservativo en el plano sin el origen: la condición $P_y=Q_x$ solo garantiza un potencial
en regiones **sin huecos**. (Localmente sí tiene potencial: el ángulo $\theta=\arctan\frac yx$,
que aumenta $2\pi$ en cada vuelta y por eso no es una función bien definida.) Este campo es,
salvo constantes, el **campo magnético de un alambre recto**, y esa circulación $\ne0$ es la ley de
Ampère: $\oint\mathbf B\cdot d\mathbf r=\mu_0I$ ([U08 de E&M](../em/u08-biot-savart-ampere.ipynb)).

> **Conexión con Electricidad y Magnetismo.** El campo magnético de un alambre es conservativo fuera de él pero tiene circulación no nula alrededor: el ejemplo clásico de un campo con rotacional cero en una región con agujero ([U08 de E&M](../em/u08-biot-savart-ampere.ipynb)). La ley de Faraday da el otro ejemplo, un campo con rotacional no nulo que **no** es un gradiente ([U09 de E&M](../em/u09-induccion.ipynb)).

## Ejercicios

**1 ★.** Parametriza (a) el segmento de $(1,2)$ a $(4,-1)$ y (b) la circunferencia de radio 3
centrada en $(1,0)$, recorrida en sentido **horario**.

<details>
<summary>Solución completa</summary>

(a) $(1+3t,\ 2-3t)$, $0\le t\le1$. (b) $(1+3\cos t,\ -3\sin t)$, $0\le t\le2\pi$ (el signo menos
invierte el sentido).

</details>

**2 ★.** Longitud de una vuelta de la hélice $(\cos t,\sin t,t)$.

<details>
<summary>Solución completa</summary>

$|\mathbf r'|=\sqrt2$: $L=2\pi\sqrt2\approx8.89$.

</details>

**3 ★ · opcional** *(salta si el ejemplo 2 te quedó claro).* $\int_Cy\,ds$ sobre la semicircunferencia
superior de radio 2 centrada en el origen.

<details>
<summary>Solución completa</summary>

$\mathbf r=(2\cos t,2\sin t)$, $ds=2\,dt$: $\int_0^\pi2\sin t\cdot2\,dt=8$.

</details>

**4 ★★.** Masa de un resorte con forma de hélice $(\cos t,\sin t,t)$, $0\le t\le2\pi$, con
densidad $\lambda=z$.

<details>
<summary>Solución completa</summary>

$\int_0^{2\pi}t\sqrt2\,dt=2\sqrt2\,\pi^2\approx27.9$.

</details>

**5 ★★.** Trabajo de $\mathbf F=(x^2,\ xy)$ de $(0,0)$ a $(1,1)$ (a) por la parábola $y=x^2$ y
(b) por la recta $y=x$. ¿Es conservativo?

<details>
<summary>Solución completa</summary>

(a) $\int_0^1(t^2,t^3)\cdot(1,2t)\,dt=\int_0^1(t^2+2t^4)\,dt=\frac13+\frac25=\frac{11}{15}$.
(b) $\int_0^1(t^2+t^2)\,dt=\frac23$. Dan distinto: no es conservativo ($P_y=0\ne Q_x=y$).

</details>

**6 ★★.** ¿Es conservativo $\mathbf F=(e^y,\ xe^y+2y)$? Si lo es, halla el potencial y el
trabajo de $(0,0)$ a $(2,1)$.

<details>
<summary>Solución completa</summary>

$P_y=e^y=Q_x$ ✓. $f=xe^y+g(y)$, $f_y=xe^y+g'=xe^y+2y$ ⇒ $g=y^2$. $f=xe^y+y^2$ y
$W=f(2,1)-f(0,0)=2e+1\approx6.44$.

</details>

**7 ★★.** El peso $\mathbf F=-mg\,\mathbf k$. Encuentra un potencial y muestra que el trabajo de
bajar de la altura $h_1$ a $h_2$ por cualquier camino es $mg(h_1-h_2)$.

<details>
<summary>Solución completa</summary>

$\mathbf F=\nabla f$ con $f=-mgz$ (o $U=mgz$ con $\mathbf F=-\nabla U$). $W=f(\text{fin})-f(\text{inicio})=-mgh_2+mgh_1$.

</details>

**8 ★★★.** **Gravedad.** $\mathbf F=-\frac{GMm\,\mathbf r}{|\mathbf r|^3}$. (a) Comprueba que
$f=\frac{GMm}{|\mathbf r|}$ es un potencial. (b) ¿Qué trabajo hace la gravedad sobre un cohete que
va de la superficie ($r=R$) al infinito? (c) Deduce la velocidad de escape.

<details>
<summary>Pista 1</summary>

(a) Es el ejemplo 3 de la U02 con el signo cambiado. (b) $W=f(\infty)-f(R)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\nabla\frac1r=-\frac{\mathbf r}{r^3}$ ✓. (b) $W=0-\frac{GMm}{R}=-\frac{GMm}{R}$. (c) La energía cinética
inicial debe compensarlo: $\frac12mv^2=\frac{GMm}{R}$, $v=\sqrt{\frac{2GM}{R}}\approx11.2$ km/s para la
Tierra.

</details>

**9 ★★.** Encuentra las líneas de campo de $\mathbf F=(-y,x)$ y de $\mathbf F=(x,y)$.

<details>
<summary>Pista 1</summary>

Una línea de campo cumple $\frac{dy}{dx}=\frac QP$. Es una EDO separable.

</details>

<details>
<summary>Solución completa</summary>

$(-y,x)$: $\frac{dy}{dx}=-\frac xy$ ⇒ $x^2+y^2=c$ (circunferencias). $(x,y)$: $\frac{dy}{dx}=\frac yx$ ⇒
$y=cx$ (rectas por el origen).

</details>

**10 ★★★ · para profundizar.** Para $\mathbf F=\frac{(-y,x)}{x^2+y^2}$: (a) comprueba que $P_y=Q_x$; (b) calcula la
circulación por la circunferencia de radio $R$ (¿depende de $R$?); (c) ¿cuánto vale la circulación
por una curva cerrada que **no** rodea el origen?

<details>
<summary>Solución completa</summary>

(a) $P_y=\frac{-(x^2+y^2)+2y^2}{(x^2+y^2)^2}=\frac{y^2-x^2}{(x^2+y^2)^2}$ y $Q_x$ da lo mismo. (b) $2\pi$
para todo $R$. (c) 0: dentro de una región sin el origen el campo sí tiene potencial
($\theta$ bien definido). La circulación solo "ve" cuántas veces la curva rodea el origen.

</details>

## Errores comunes

- **Olvidar $|\mathbf r'(t)|$** en $\int f\,ds$, o ponerlo en $\int\mathbf F\cdot d\mathbf r$ (ahí va $\mathbf r'$, sin norma).
- **Ignorar el sentido** de recorrido: cambia el signo de $\int\mathbf F\cdot d\mathbf r$ (pero no el de $\int f\,ds$).
- **Concluir "conservativo" con $P_y=Q_x$ en una región con un hueco.** Hace falta que la región
  sea simplemente conexa.
- **Confundir el potencial matemático con la energía potencial:** $\mathbf F=\nabla f$ pero $\mathbf F=-\nabla U$.

## Quiz

```{quiz} U06 · Integrales de línea
? Si inviertes el sentido de recorrido de $C$, $\int_C\mathbf F\cdot d\mathbf r$:
- [x] cambia de signo
- [ ] no cambia :: Eso pasa con $\int_Cf\,ds$, no con la integral de un campo vectorial.
- [ ] se duplica
> $d\mathbf r$ apunta al revés en cada punto.

? Si $\mathbf F=\nabla f$ y $C$ va de $A$ a $B$, $\int_C\mathbf F\cdot d\mathbf r$ es:
- [x] $f(B)-f(A)$
- [ ] $f(A)-f(B)$
- [ ] depende de la forma de $C$ :: Para un campo gradiente solo importan los extremos.
> Teorema fundamental de las integrales de línea.

? ¿Es conservativo $\mathbf F=(y,x)$ en todo el plano?
- [x] Sí, con potencial $f=xy$
- [ ] No, porque gira alrededor del origen :: El que gira es $(-y,x)$.
- [ ] No se puede saber sin calcular una integral
> $P_y=1=Q_x$ y $\nabla(xy)=(y,x)$.

? Circulación de $\mathbf F=(-y,x)$ por la circunferencia unitaria, en sentido antihorario:
= 2*pi ~ 1% | 2π ≈ 6.283
> $\mathbf F\cdot\mathbf r'=1$ durante todo el recorrido de $t=0$ a $2\pi$.

? Longitud de $\mathbf r(t)=(3\cos t,3\sin t)$, $0\le t\le2\pi$:
= 6*pi ~ 1% | 6π ≈ 18.85
> $|\mathbf r'|=3$: circunferencia de radio 3.
```

## Tarjetas de repaso

<details>
<summary>Curvas</summary>

Segmento: $A+t(B-A)$. Circunferencia: $(x_0+R\cos t,y_0+R\sin t)$. $ds=|\mathbf r'|\,dt$, $L=\int|\mathbf r'|\,dt$.

</details>

<details>
<summary>Integral de línea escalar</summary>

$\int_Cf\,ds=\int f(\mathbf r(t))|\mathbf r'(t)|\,dt$: masa o carga de un alambre. No depende del sentido.

</details>

<details>
<summary>Integral de línea vectorial</summary>

$\int_C\mathbf F\cdot d\mathbf r=\int\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt=\int P\,dx+Q\,dy$: trabajo. Cambia de
signo con el sentido. Cerrada: circulación.

</details>

<details>
<summary>Teorema fundamental</summary>

$\int_C\nabla f\cdot d\mathbf r=f(B)-f(A)$. Conservativo ⇔ independiente del camino ⇔ circulación 0.

</details>

<details>
<summary>Prueba y potencial</summary>

$P_y=Q_x$ en región sin huecos ⇒ conservativo. Potencial: $\int P\,dx+g(y)$ y ajustar $g$ con $Q$.
Física: $\mathbf F=-\nabla U$.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **funciones vectoriales**,
  **"Longitud de arco y curvatura"**; y en el de **cálculo vectorial**, **"Campos vectoriales"**,
  **"Integrales de línea"** y **"Teorema fundamental de las integrales de línea"** (independencia
  de la trayectoria, conservación de la energía).
- **Marsden-Tromba**: en el capítulo de **funciones con valores vectoriales**, trayectorias,
  longitud de arco y campos vectoriales; y en el de **integrales sobre trayectorias y
  superficies**, las **integrales de trayectoria** y las **integrales de línea**; los **campos
  conservativos** aparecen en el capítulo de teoremas integrales.
- **Apostol**, vol. 2: el capítulo de **integrales de línea** (trabajo, independencia del camino,
  segundo teorema fundamental, condiciones para que un campo sea un gradiente).
- **Kleppner-Kolenkow**: en el capítulo de **energía**, el trabajo como integral de línea, las
  **fuerzas conservativas** y la energía potencial (con la prueba del rotacional).
