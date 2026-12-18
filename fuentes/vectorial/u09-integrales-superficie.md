# U09 · Superficies paramétricas e integrales de superficie

**Tiempo estimado:** 3 h · **Prerrequisitos:** coordenadas cilíndricas y esféricas de la
[U05](u05-triples-cambio-variables.ipynb), curvas parametrizadas de la
[U06](u06-campos-integrales-linea.ipynb) y el producto cruz.
**Al terminar podrás:** describir una superficie con dos parámetros, calcular su vector normal y su
elemento de área, hallar áreas de superficies curvas, integrar una densidad sobre una superficie y
calcular el **flujo** de un campo vectorial a través de una superficie orientada.

## La idea · Esencial

Una curva se recorre con **un** parámetro, $\mathbf r(t)$; una superficie es una hoja que se describe
con **dos**, $\mathbf r(u,v)$, como un mapa: la latitud y la longitud ubican cualquier punto de la
Tierra. Con esa descripción se pueden hacer tres cosas:

1. **medir el área** de una superficie curva (un casquete, un cono, una antena parabólica);
2. **sumar una densidad** sobre ella: la masa de una cáscara, la carga de un conductor;
3. medir el **flujo** de un campo a través de ella: cuánto fluido la atraviesa por segundo, o
   cuántas "líneas de campo eléctrico" la cruzan.

El tercero es el importante para la física. La ley de Gauss dice que el flujo eléctrico a través de
**cualquier** superficie cerrada es la carga encerrada sobre $\varepsilon_0$; para entenderla hay que
saber calcular flujos, y eso es esta unidad.

La pieza clave es un vector: $\mathbf r_u\times\mathbf r_v$. Su **dirección** es la normal a la
superficie y su **tamaño** es el factor que convierte $du\,dv$ en área. Es lo mismo que el $|J|$ de la
U05, pero para una hoja doblada dentro del espacio.

## 1. Superficies parametrizadas · Esencial

Una **superficie parametrizada** es una función $\mathbf r:D\subset\mathbb R^2\to\mathbb R^3$,

$$
\mathbf r(u,v)=\big(x(u,v),\ y(u,v),\ z(u,v)\big),\qquad (u,v)\in D .
$$

Si se fija $v$ y se mueve $u$ se obtiene una curva sobre la superficie; lo mismo al revés. Esas
**curvas de la retícula** (meridianos y paralelos en la esfera) son la malla que dibuja el computador.

Las parametrizaciones que más vas a usar:

| Superficie | Parametrización | Parámetros |
|---|---|---|
| gráfica $z=f(x,y)$ | $(x,\ y,\ f(x,y))$ | $(x,y)$ en la sombra $D$ |
| esfera de radio $a$ | $(a\sin\phi\cos\theta,\ a\sin\phi\sin\theta,\ a\cos\phi)$ | $0\le\phi\le\pi$, $0\le\theta\le2\pi$ |
| cilindro $x^2+y^2=a^2$ | $(a\cos\theta,\ a\sin\theta,\ z)$ | $0\le\theta\le2\pi$, $z$ en un intervalo |
| cono $z=\sqrt{x^2+y^2}$ | $(s\cos\theta,\ s\sin\theta,\ s)$ | $s\ge0$, $0\le\theta\le2\pi$ |
| plano por $\mathbf p_0$ con direcciones $\mathbf a,\mathbf b$ | $\mathbf p_0+u\,\mathbf a+v\,\mathbf b$ | $(u,v)\in D$ |

En la esfera, $\phi$ es el ángulo desde el polo norte y $\theta$ el azimut, como en Stewart (en E&M
los nombres se intercambian; la tabla de la [U05](u05-triples-cambio-variables.ipynb) compara las dos
convenciones). Es la parametrización esférica de la U05 con $\rho=a$ fijo: **se congela una coordenada**
y las otras dos recorren la superficie. Igual con el cilindro ($r=a$ fijo).

> **Conexión con Mecánica Analítica I.** Una partícula obligada a moverse sobre una superficie tiene exactamente dos grados
> de libertad, y los parámetros $(u,v)$ de una parametrización son sus **coordenadas generalizadas** (la
> [U01 de Analítica](../analitica/u01-configuracion-ligaduras.ipynb)). Su rapidez sale con los mismos vectores $\mathbf r_u$ y $\mathbf r_v$ de la
> sección 2: $v^2=|\mathbf r_u|^2\dot u^2+2\,\mathbf r_u\cdot\mathbf r_v\,\dot u\dot v+|\mathbf r_v|^2\dot v^2$.

### Ejemplo 1

Parametriza la parte del paraboloide $z=4-x^2-y^2$ que está sobre el plano $xy$.

Como gráfica: $\mathbf r(x,y)=(x,\ y,\ 4-x^2-y^2)$ con $x^2+y^2\le4$. La sombra es un disco, así que es
más cómodo usar polares para los parámetros: $\mathbf r(s,\theta)=(s\cos\theta,\ s\sin\theta,\ 4-s^2)$
con $0\le s\le2$, $0\le\theta\le2\pi$. Una misma superficie admite muchas parametrizaciones; se escoge la
que haga rectangular el dominio.

## 2. Vector normal y elemento de área · Esencial

Los vectores

$$
\mathbf r_u=\frac{\partial\mathbf r}{\partial u},\qquad \mathbf r_v=\frac{\partial\mathbf r}{\partial v}
$$

son tangentes a las dos curvas de la retícula que pasan por un punto. Un rectangulito
$\Delta u\times\Delta v$ del dominio se convierte, sobre la superficie, en (casi) un paralelogramo de
lados $\mathbf r_u\,\Delta u$ y $\mathbf r_v\,\Delta v$. Por el significado del producto cruz:

$$
\boxed{\ \mathbf N=\mathbf r_u\times\mathbf r_v\ \text{ es normal a la superficie},\qquad
dS=|\mathbf r_u\times\mathbf r_v|\,du\,dv\ }
$$

es el **elemento de área**. Si $\mathbf N\neq\mathbf 0$ en un punto, la superficie es **suave** ahí y
tiene plano tangente: $\mathbf N\cdot(\mathbf x-\mathbf r(u_0,v_0))=0$.

### Ejemplo 2 (la esfera)

Con $\mathbf r(\phi,\theta)=(a\sin\phi\cos\theta,\ a\sin\phi\sin\theta,\ a\cos\phi)$:

$$
\mathbf r_\phi=(a\cos\phi\cos\theta,\ a\cos\phi\sin\theta,\ -a\sin\phi),\qquad
\mathbf r_\theta=(-a\sin\phi\sin\theta,\ a\sin\phi\cos\theta,\ 0),
$$

$$
\mathbf r_\phi\times\mathbf r_\theta=a^2\sin\phi\,(\sin\phi\cos\theta,\ \sin\phi\sin\theta,\ \cos\phi)=a\sin\phi\;\mathbf r .
$$

La normal apunta **hacia afuera** (es un múltiplo positivo de $\mathbf r$) y $dS=a^2\sin\phi\,d\phi\,d\theta$.
Compáralo con el elemento de volumen $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ de la U05: es lo mismo con
$\rho=a$ y sin el espesor $d\rho$.

Los tres elementos de área que conviene saber de memoria:

| Superficie | $\mathbf r_u\times\mathbf r_v$ | $dS$ |
|---|---|---|
| gráfica $z=f(x,y)$, parámetros $(x,y)$ | $(-f_x,\ -f_y,\ 1)$ (hacia arriba) | $\sqrt{1+f_x^2+f_y^2}\;dx\,dy$ |
| esfera de radio $a$, parámetros $(\phi,\theta)$ | $a^2\sin\phi\;\hat{\mathbf r}$ (hacia afuera) | $a^2\sin\phi\;d\phi\,d\theta$ |
| cilindro de radio $a$, parámetros $(\theta,z)$ | $a\,(\cos\theta,\ \sin\theta,\ 0)$ (hacia afuera) | $a\;d\theta\,dz$ |

El de la gráfica sale de $\mathbf r_x=(1,0,f_x)$ y $\mathbf r_y=(0,1,f_y)$. El factor $\sqrt{1+f_x^2+f_y^2}$
dice cuánto más grande es un trozo inclinado que su sombra: es $1/\cos\gamma$, donde $\gamma$ es el ángulo
entre la normal y el eje $z$.

## 3. Área de superficie · Esencial

$$
A(S)=\iint_S dS=\iint_D|\mathbf r_u\times\mathbf r_v|\,du\,dv .
$$

### Ejemplo 3 (área de la esfera)

$A=\int_0^{2\pi}\!\int_0^{\pi}a^2\sin\phi\,d\phi\,d\theta=a^2\cdot2\pi\cdot2=4\pi a^2$.

### Ejemplo 4 (una antena parabólica)

El área del paraboloide $z=x^2+y^2$ con $z\le1$. Con $f_x=2x$, $f_y=2y$ y polares en la sombra
(el disco unitario):

$$
A=\iint_D\sqrt{1+4x^2+4y^2}\,dA=\int_0^{2\pi}\!\int_0^1\sqrt{1+4r^2}\,r\,dr\,d\theta
=2\pi\cdot\frac{1}{12}\Big[(1+4r^2)^{3/2}\Big]_0^1=\frac{\pi}{6}\left(5\sqrt5-1\right)\approx5.33 .
$$

La sombra tiene área $\pi\approx3.14$; la superficie curva es un 70 % más grande.

### Ejemplo 5 (el teorema del sombrero de Arquímedes)

La franja de una esfera de radio $a$ comprendida entre los planos $z=c$ y $z=c+h$ (con
$-a\le c<c+h\le a$) tiene área

$$
A=\int_0^{2\pi}\!\int_{\phi_2}^{\phi_1}a^2\sin\phi\,d\phi\,d\theta=2\pi a^2(\cos\phi_2-\cos\phi_1)=2\pi a^2\cdot\frac{h}{a}=2\pi a h,
$$

porque $z=a\cos\phi$. No depende de dónde esté la franja, solo de su grosor $h$. Una franja junto al
ecuador y un casquete polar del mismo grosor tienen la misma área: el casquete es más angosto, pero
está más inclinado. Arquímedes lo dijo así: la esfera tiene la misma área que el cilindro que la
envuelve ($2\pi a\cdot2a=4\pi a^2$), franja por franja. Consecuencia física: una fuente que emite igual
en todas las direcciones manda la misma energía por cada franja de igual grosor.

## 4. Integral de superficie de un campo escalar · Esencial

Si $f$ es una densidad sobre la superficie (masa por unidad de área, carga por unidad de área
$\sigma$, temperatura…), la suma de $f\,\Delta S$ sobre los trocitos tiende a

$$
\iint_S f\,dS=\iint_D f\big(\mathbf r(u,v)\big)\,|\mathbf r_u\times\mathbf r_v|\,du\,dv .
$$

Con $f=1$ da el área. Con $f=\sigma$ da la carga total; con $f=$ densidad, la masa; y
$\bar z=\frac1M\iint_S z\,\sigma\,dS$ da el centro de masa, como en la U04 pero sobre una hoja curva.
Esta integral **no depende** de hacia qué lado se elija la normal: solo usa $|\mathbf N|$.

### Ejemplo 6 (centroide de una cáscara hemisférica)

Para el hemisferio superior de radio $a$ ($0\le\phi\le\pi/2$), con densidad uniforme:

$$
\iint_S z\,dS=\int_0^{2\pi}\!\int_0^{\pi/2}(a\cos\phi)\,a^2\sin\phi\,d\phi\,d\theta=a^3\cdot2\pi\cdot\frac12=\pi a^3 .
$$

Como el área es $2\pi a^2$, el centroide está en $\bar z=\frac{\pi a^3}{2\pi a^2}=\frac a2$. Para la
**semiesfera maciza** es $\frac{3a}{8}$ (una integral triple como las de la U05): la cáscara tiene su masa más lejos del plano base.

## 5. Orientación y flujo · Esencial

**El problema físico.** Un fluido de densidad uniforme se mueve con velocidad $\mathbf v$. ¿Cuánto
volumen atraviesa por segundo una ventanita plana de área $\Delta S$ con normal unitaria $\mathbf n$?
En un tiempo $\Delta t$ pasa el prisma de base $\Delta S$ y altura $(\mathbf v\cdot\mathbf n)\,\Delta t$:
el caudal es $\mathbf v\cdot\mathbf n\,\Delta S$. Solo cuenta la componente **perpendicular** a la ventana;
lo que corre paralelo a ella no la atraviesa. Sumando sobre una superficie curva:

$$
\boxed{\ \Phi=\iint_S\mathbf F\cdot\mathbf n\,dS=\iint_D\mathbf F\big(\mathbf r(u,v)\big)\cdot(\mathbf r_u\times\mathbf r_v)\,du\,dv\ }
$$

Es el **flujo** de $\mathbf F$ a través de $S$. Observa que en la segunda forma
$\mathbf n\,dS=\frac{\mathbf N}{|\mathbf N|}\,|\mathbf N|\,du\,dv=\mathbf N\,du\,dv$: **no hace falta normalizar**.
Stewart lo escribe $\iint_S\mathbf F\cdot d\mathbf S$, con $d\mathbf S=\mathbf n\,dS$; en física se usa
$d\mathbf a$ o $d\mathbf A$ para ese "vector área".

**Orientación.** En cada punto hay dos normales unitarias, $\mathbf n$ y $-\mathbf n$. **Orientar** la
superficie es escoger una de manera continua (en una superficie cerrada, por convención, la que apunta
**hacia afuera**). Si $\mathbf r_u\times\mathbf r_v$ apunta al lado contrario del pedido, se cambia el signo
(o se intercambia el orden de $u$ y $v$). Cambiar la orientación cambia el signo del flujo. Hay
superficies en las que no se puede escoger: la **banda de Möbius** tiene una sola cara, y sobre ella el
flujo no tiene sentido.

**Para una gráfica** $z=f(x,y)$ con normal hacia arriba y $\mathbf F=(P,Q,R)$:

$$
\iint_S\mathbf F\cdot d\mathbf S=\iint_D\big(-P\,f_x-Q\,f_y+R\big)\,dA .
$$

### Ejemplo 7 (campo radial por una esfera)

$\mathbf F=(x,y,z)=\mathbf r$ a través de la esfera de radio $a$, hacia afuera. Con el Ejemplo 2,
$\mathbf F\cdot\mathbf N=\mathbf r\cdot(a\sin\phi\,\mathbf r)=a^3\sin\phi$, y

$$
\Phi=\int_0^{2\pi}\!\int_0^\pi a^3\sin\phi\,d\phi\,d\theta=4\pi a^3 .
$$

Sin integrar: en la esfera $\mathbf F\cdot\mathbf n=\mathbf r\cdot\hat{\mathbf r}=a$ es constante, así que
$\Phi=a\cdot(\text{área})=a\cdot4\pi a^2$. **Busca siempre esta simetría antes de parametrizar.**

### Ejemplo 8 (el campo de Coulomb)

$\mathbf F=\dfrac{\mathbf r}{|\mathbf r|^3}=\dfrac{\hat{\mathbf r}}{r^2}$ a través de la esfera de radio $a$, hacia
afuera. En la esfera, $\mathbf F\cdot\mathbf n=\frac{1}{a^2}$ constante:

$$
\Phi=\frac{1}{a^2}\cdot4\pi a^2=4\pi,\qquad\text{sin importar el radio.}
$$

El campo se debilita como $1/r^2$ y el área crece como $r^2$: se compensan exactamente. Es la razón
geométrica de la ley de Gauss, y de que en la U08 la divergencia de este campo sea cero fuera del
origen: entre dos esferas no se crea ni se pierde flujo.

> **Conexión con Electricidad y Magnetismo.** El **flujo eléctrico** a través de una superficie es
> $\Phi_E=\iint_S\mathbf E\cdot d\mathbf a$. Para una carga puntual,
> $\mathbf E=\frac{q}{4\pi\varepsilon_0}\frac{\hat{\mathbf r}}{r^2}$, y el Ejemplo 8 da $\Phi_E=\frac{q}{4\pi\varepsilon_0}\cdot4\pi=\frac{q}{\varepsilon_0}$
> por cualquier esfera centrada en la carga: es la **ley de Gauss**. En E&M lo verás en el
> [kit K1: flujo](../em/kit1-flujo.ipynb) y se usa en la [U02: ley de Gauss](../em/u02-gauss.ipynb);
> la [U10](u10-stokes-gauss.ipynb) de este curso explica por qué vale para *cualquier* superficie cerrada.

### Ejemplo 9 (una gráfica)

Flujo de $\mathbf F=(y,\ x,\ z)$ hacia arriba por el paraboloide $z=1-x^2-y^2$, $z\ge0$. Con
$f_x=-2x$, $f_y=-2y$:

$$
-P f_x-Q f_y+R=2xy+2xy+(1-x^2-y^2)=4xy+1-x^2-y^2 .
$$

Sobre el disco unitario el término $4xy$ integra cero (es impar en $x$), y en polares

$$
\Phi=\int_0^{2\pi}\!\int_0^1(1-r^2)\,r\,dr\,d\theta=2\pi\left(\frac12-\frac14\right)=\frac{\pi}{2}.
$$

Guarda este número: en la U10 lo obtendremos sin parametrizar nada.

## Simulación: el flujo a través de una superficie

Escoge una superficie, un campo y (para el disco) el ángulo de inclinación $\alpha$. A la izquierda,
la superficie coloreada según la densidad de flujo $\mathbf F\cdot\mathbf n$ (rojo: el campo la atraviesa
en el sentido de la normal; azul: en contra), con las normales en negro y el campo en rojo oscuro. A la
derecha, el integrando $\mathbf F\cdot(\mathbf r_u\times\mathbf r_v)$ en el **dominio de los parámetros**: el
flujo es su integral doble, y esa cuenta es la que hace el computador.

```{code-cell}
:tags: [hide-input]
from matplotlib import colormaps
from matplotlib.colors import Normalize

def _disco(s, t, alfa):
    a = np.radians(alfa)
    return (s * np.cos(t), s * np.sin(t) * np.cos(a), 1 + s * np.sin(t) * np.sin(a))

SUPERFICIES = {   # r(u, v, alfa), intervalo de u, intervalo de v, nombres de los parámetros
    "disco inclinado (centro (0,0,1), radio 1)": (_disco, (0, 1), (0, 2 * np.pi), ("s", "t (rad)")),
    "hemisferio superior (radio 1)": (lambda p, t, alfa: (np.sin(p) * np.cos(t), np.sin(p) * np.sin(t), np.cos(p)),
                                      (0, np.pi / 2), (0, 2 * np.pi), ("φ (rad)", "θ (rad)")),
    "paraboloide z = 1 − x² − y²": (lambda s, t, alfa: (s * np.cos(t), s * np.sin(t), 1 - s**2),
                                     (0, 1), (0, 2 * np.pi), ("s", "t (rad)")),
    "cilindro lateral (radio 1, 0 ≤ z ≤ 1)": (lambda t, z, alfa: (np.cos(t), np.sin(t), z),
                                              (0, 2 * np.pi), (0, 1), ("θ (rad)", "z")),
}

def _r3(x, y, z):
    return (x**2 + y**2 + z**2) ** 1.5

CAMPOS_FLUJO = {
    "uniforme (0, 0, 1)": lambda x, y, z: (0 * x, 0 * x, 1 + 0 * x),
    "radial (x, y, z)": lambda x, y, z: (x, y, z),
    "Coulomb r/|r|³": lambda x, y, z: (x / _r3(x, y, z), y / _r3(x, y, z), z / _r3(x, y, z)),
    "giro (−y, x, 0)": lambda x, y, z: (-y, x, 0 * x),
}

def _normal(r, U, V, alfa, h=1e-6):
    ru = (np.array(r(U + h, V, alfa)) - np.array(r(U - h, V, alfa))) / (2 * h)
    rv = (np.array(r(U, V + h, alfa)) - np.array(r(U, V - h, alfa))) / (2 * h)
    return np.cross(ru, rv, axis=0)

def dibujar_flujo(superficie="disco inclinado (centro (0,0,1), radio 1)", campo="uniforme (0, 0, 1)", alfa=30):
    r, (u0, u1), (v0, v1), (nu, nv) = SUPERFICIES[superficie]
    F = CAMPOS_FLUJO[campo]
    # integral con la regla del punto medio en el dominio de los parámetros
    n = 240
    du, dv = (u1 - u0) / n, (v1 - v0) / n
    U, V = np.meshgrid(u0 + (np.arange(n) + 0.5) * du, v0 + (np.arange(n) + 0.5) * dv, indexing="ij")
    N = _normal(r, U, V, alfa)
    integrando = np.sum(np.array(F(*r(U, V, alfa))) * N, axis=0)
    flujo = integrando.sum() * du * dv
    area = np.linalg.norm(N, axis=0).sum() * du * dv

    fig = plt.figure(figsize=(12, 5.2))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    # superficie coloreada por F·n
    Uc, Vc = np.meshgrid(np.linspace(u0 + 1e-3, u1, 41), np.linspace(v0, v1, 41), indexing="ij")
    X, Y, Z = r(Uc, Vc, alfa)
    Nc = _normal(r, Uc, Vc, alfa)
    nhat = Nc / np.linalg.norm(Nc, axis=0)
    dens = np.sum(np.array(F(X, Y, Z)) * nhat, axis=0)
    lim = np.max(np.abs(dens))
    lim = lim if lim > 1e-6 else 1.0   # campo tangente: todo blanco, sin amplificar ruido
    norma = Normalize(-lim, lim)
    ax.plot_surface(X, Y, Z, facecolors=colormaps["RdBu_r"](norma(dens)), shade=False,
                    rstride=1, cstride=1, linewidth=0.15, edgecolor="0.6", alpha=0.9)
    # normales y campo en algunos puntos
    if "cilindro" in superficie:   # 8 ángulos por 3 alturas
        ua, va = np.linspace(u0, u1, 9)[:-1], np.linspace(v0, v1, 4)[1:]
    else:                          # 3 radios (o latitudes) por 8 ángulos
        ua, va = np.linspace(u0, u1, 4)[1:], np.linspace(v0, v1, 9)[:-1]
    Ua, Va = np.meshgrid(ua, va, indexing="ij")
    Xa, Ya, Za = r(Ua, Va, alfa)
    Na = _normal(r, Ua, Va, alfa); Na = Na / np.linalg.norm(Na, axis=0)
    Fa = np.array(F(Xa, Ya, Za)); mF = np.max(np.linalg.norm(Fa, axis=0))
    ax.quiver(Xa, Ya, Za, *Na, length=0.3, color="k", linewidth=1)
    if mF > 1e-9:
        Fa = 0.4 * Fa / mF
        ax.quiver(Xa, Ya, Za, *Fa, length=1, color="darkred", linewidth=1.2)
    ax.scatter([0], [0], [0], color="k", s=25, label="origen (donde está la carga de Coulomb)")
    ax.legend(loc="upper left", fontsize=8)
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_zlim(-0.3, 2.1)
    ax.set_box_aspect((2.6, 2.6, 2.4))
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_title(f"{superficie}\ncampo {campo}:  área ≈ {area:.3f},  flujo ≈ {flujo:.3f}", fontsize=10)
    m = plt.cm.ScalarMappable(norm=norma, cmap="RdBu_r")
    plt.colorbar(m, ax=ax, fraction=0.035, pad=0.08, label="F·n")

    ax2 = fig.add_subplot(1, 2, 2)
    limi = np.max(np.abs(integrando))
    limi = limi if limi > 1e-6 else 1.0
    im = ax2.imshow(integrando.T, origin="lower", extent=[u0, u1, v0, v1], aspect="auto",
                    cmap="RdBu_r", vmin=-limi, vmax=limi)
    plt.colorbar(im, ax=ax2, label="F·(r_u × r_v)")
    ax2.set_xlabel(nu); ax2.set_ylabel(nv)
    ax2.set_title(f"integrando en el dominio de los parámetros\nΦ = ∬ F·(r_u × r_v) du dv ≈ {flujo:.4f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_flujo()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_flujo, superficie=Dropdown(options=list(SUPERFICIES)),
         campo=Dropdown(options=list(CAMPOS_FLUJO)),
         alfa=IntSlider(min=0, max=180, step=15, value=30, description="α (disco, °)"));
```

Valores exactos para comparar con la simulación:

| | uniforme $(0,0,1)$ | radial $\mathbf r$ | Coulomb $\mathbf r/r^3$ | giro $(-y,x,0)$ |
|---|---|---|---|---|
| disco inclinado | $\pi\cos\alpha$ | $\pi\cos\alpha$ | $2\pi\left(1-\frac1{\sqrt2}\right)\approx1.840$ si $\alpha=0$ | $0$ |
| hemisferio | $\pi$ | $2\pi$ | $2\pi$ | $0$ |
| paraboloide | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ | $0$ |
| cilindro lateral | $0$ | $2\pi$ | $\sqrt2\,\pi\approx4.443$ | $0$ |

**Para explorar:**

1. Disco con campo uniforme: mueve $\alpha$ de $0°$ a $180°$. El flujo es $\pi\cos\alpha$: máximo de
   frente, cero de canto (el campo corre paralelo al disco) y negativo cuando la normal se voltea. Es el
   $\Phi=EA\cos\alpha$ de los textos de física.
2. Campo uniforme por el hemisferio, el paraboloide y el disco de frente: los tres dan $\pi$, aunque las
   superficies son muy distintas. El campo uniforme no tiene fuentes, así que lo que entra por el disco
   unitario del plano $xy$ tiene que salir por cualquier "tapa" con el mismo borde (en el cilindro
   lateral, en cambio, el campo es tangente: cero).
3. Campo de Coulomb: el hemisferio y el paraboloide dan los dos $2\pi$, la mitad de $4\pi$. Desde la carga
   en el origen, ambas superficies "se ven" igual (cubren medio cielo): el flujo de Coulomb solo depende
   del **ángulo sólido** que ocupa la superficie vista desde la carga.
4. El giro da cero en todo: es tangente a las cuatro superficies (en el disco inclinado, los aportes
   positivos y negativos se cancelan). Mira el panel derecho.

## 6. Superficies a trozos y superficies cerradas · Para profundizar

Un cubo, un cilindro con tapas o un cono con su base son **superficies suaves a trozos**: varias caras
suaves pegadas por aristas. Las integrales se suman cara por cara, cada una con su parametrización y,
para el flujo, cada una orientada **hacia afuera**. Las aristas no aportan (tienen área cero).

### Ejemplo 10 (cilindro con tapas)

Flujo de $\mathbf F=(x,y,z)$ hacia afuera del cilindro cerrado $x^2+y^2\le a^2$, $0\le z\le h$:

- **pared:** $\mathbf n=(\cos\theta,\sin\theta,0)$, $\mathbf F\cdot\mathbf n=a$, área $2\pi a h$: aporta $2\pi a^2h$;
- **tapa superior** $z=h$: $\mathbf n=\mathbf k$, $\mathbf F\cdot\mathbf n=h$, área $\pi a^2$: aporta $\pi a^2h$;
- **tapa inferior** $z=0$: $\mathbf n=-\mathbf k$, $\mathbf F\cdot\mathbf n=-z=0$: aporta $0$.

Total: $3\pi a^2h$, que es $3\times$ el volumen. Como $\nabla\cdot\mathbf F=3$, ese "3 por el volumen" no es
casualidad: es el teorema de la divergencia de la [U10](u10-stokes-gauss.ipynb).

### Ejemplo 11 (Coulomb por un cubo)

El flujo de $\mathbf r/r^3$ hacia afuera del cubo $[-1,1]^3$ es $4\pi$, igual que por una esfera (lo
demostraremos en la U10). Como las seis caras son equivalentes por simetría, por cada una pasa
$\frac{4\pi}{6}=\frac{2\pi}{3}$. Cálculo directo de la cara $z=1$, con $\mathbf n=\mathbf k$:

$$
\iint_{[-1,1]^2}\frac{dx\,dy}{(x^2+y^2+1)^{3/2}}=\frac{2\pi}{3}\approx2.094 ,
$$

una integral que no es fácil a mano pero que cualquier computador confirma.

## Ejercicios

**1 ★.** Parametriza: (a) la parte del plano $x+y+z=1$ en el primer octante; (b) el cilindro
$x^2+z^2=4$ con $0\le y\le3$; (c) el cono $z=\sqrt{x^2+y^2}$ con $z\le2$.

<details>
<summary>Pista 1</summary>

(a) Es una gráfica $z=1-x-y$; la sombra es un triángulo. (b) El eje del cilindro es el eje $y$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\mathbf r(x,y)=(x,\ y,\ 1-x-y)$ con $x\ge0$, $y\ge0$, $x+y\le1$.
(b) $\mathbf r(\theta,y)=(2\cos\theta,\ y,\ 2\sin\theta)$ con $0\le\theta\le2\pi$, $0\le y\le3$.
(c) $\mathbf r(s,\theta)=(s\cos\theta,\ s\sin\theta,\ s)$ con $0\le s\le2$, $0\le\theta\le2\pi$.

</details>

**2 ★.** Halla el plano tangente a la superficie $\mathbf r(u,v)=(u+v,\ u-v,\ uv)$ en el punto
$(2,0,1)$.

<details>
<summary>Pista 1</summary>

Primero encuentra $(u,v)$: $u+v=2$, $u-v=0$.

</details>

<details>
<summary>Solución completa</summary>

$(u,v)=(1,1)$. $\mathbf r_u=(1,1,v)=(1,1,1)$, $\mathbf r_v=(1,-1,u)=(1,-1,1)$,
$\mathbf r_u\times\mathbf r_v=(1\cdot1-1\cdot(-1),\ 1\cdot1-1\cdot1,\ 1\cdot(-1)-1\cdot1)=(2,0,-2)$.
Plano: $2(x-2)-2(z-1)=0$, es decir $x-z=1$.

</details>

**3 ★.** Área de la parte del plano $z=2x+2y$ que está sobre el disco $x^2+y^2\le1$.

<details>
<summary>Solución completa</summary>

$\sqrt{1+f_x^2+f_y^2}=\sqrt{1+4+4}=3$ constante: $A=3\cdot\pi=3\pi$. Un plano inclinado
multiplica el área de su sombra por $1/\cos\gamma$, y aquí $\cos\gamma=1/3$.

</details>

**4 ★★ · opcional** *(salta si el 3 te salió sin dudar).* Área lateral del cono $z=\sqrt{x^2+y^2}$, $0\le z\le h$.
Compárala con la fórmula de geometría $\pi rL$ ($r$ el radio de la base, $L$ la generatriz).

<details>
<summary>Pista 1</summary>

Con $\mathbf r(s,\theta)=(s\cos\theta,\ s\sin\theta,\ s)$, calcula $|\mathbf r_s\times\mathbf r_\theta|$.

</details>

<details>
<summary>Solución completa</summary>

$\mathbf r_s=(\cos\theta,\sin\theta,1)$, $\mathbf r_\theta=(-s\sin\theta,\ s\cos\theta,\ 0)$,
$\mathbf r_s\times\mathbf r_\theta=(-s\cos\theta,\ -s\sin\theta,\ s)$, de norma $\sqrt2\,s$.
$A=\int_0^{2\pi}\!\int_0^h\sqrt2\,s\,ds\,d\theta=\sqrt2\,\pi h^2$. Con $r=h$ y $L=\sqrt2\,h$: $\pi rL=\sqrt2\,\pi h^2$ ✓.

</details>

**5 ★★.** Una cáscara hemisférica ($z\ge0$) de radio $a$ tiene densidad superficial
$\sigma=\sigma_0\,z/a$ (más densa arriba). Halla su masa y la altura de su centro de masa.

<details>
<summary>Pista 1</summary>

$dS=a^2\sin\phi\,d\phi\,d\theta$ y $z=a\cos\phi$. Necesitas $\iint z\,dS$ y $\iint z^2\,dS$.

</details>

<details>
<summary>Solución completa</summary>

$M=\frac{\sigma_0}{a}\iint z\,dS=\frac{\sigma_0}{a}\pi a^3=\pi\sigma_0a^2$ (Ejemplo 6).
$\iint z^2\,dS=\int_0^{2\pi}\!\int_0^{\pi/2}a^2\cos^2\phi\,a^2\sin\phi\,d\phi\,d\theta=\frac{2\pi a^4}{3}$, así que
$\bar z=\frac{1}{M}\cdot\frac{\sigma_0}{a}\cdot\frac{2\pi a^4}{3}=\frac{2a}{3}$. Más arriba que el $\frac a2$ de la cáscara uniforme, como debía ser.

</details>

**6 ★★.** Flujo de $\mathbf F=(0,0,z)$ hacia afuera de la esfera de radio $a$.

<details>
<summary>Pista 1</summary>

En la esfera, $\mathbf n=\mathbf r/a$, así que $\mathbf F\cdot\mathbf n=z^2/a$. Por simetría,
$\iint x^2\,dS=\iint y^2\,dS=\iint z^2\,dS$, y su suma es $\iint a^2\,dS$.

</details>

<details>
<summary>Solución completa</summary>

$\iint z^2\,dS=\frac13\iint(x^2+y^2+z^2)\,dS=\frac13a^2\cdot4\pi a^2$. Entonces
$\Phi=\frac1a\cdot\frac{4\pi a^4}{3}=\frac43\pi a^3$: el volumen de la bola. (Con $\nabla\cdot\mathbf F=1$, otra
vez el teorema de la divergencia asomándose.)

</details>

**7 ★★.** Flujo de $\mathbf F=(x,\ y,\ 0)$ hacia afuera de la pared del cilindro $x^2+y^2=a^2$,
$0\le z\le h$. ¿Cuánto aportan las tapas?

<details>
<summary>Solución completa</summary>

En la pared $\mathbf n=(x,y,0)/a$ y $\mathbf F\cdot\mathbf n=(x^2+y^2)/a=a$: $\Phi=a\cdot2\pi ah=2\pi a^2h$.
En las tapas $\mathbf n=\pm\mathbf k$ y $\mathbf F\cdot\mathbf k=0$: no aportan. (Es el campo de un hilo con
carga, salvo constantes y la dependencia $1/r$: compáralo con el ejercicio 8.)

</details>

**8 ★★.** El campo de un hilo infinito con carga sobre el eje $z$ es, salvo constantes,
$\mathbf E=\dfrac{(x,y,0)}{x^2+y^2}$. Calcula su flujo hacia afuera por la pared del cilindro de radio
$a$ y altura $h$. ¿Depende de $a$?

<details>
<summary>Solución completa</summary>

En la pared $\mathbf E\cdot\mathbf n=\frac{x^2+y^2}{a(x^2+y^2)}=\frac1a$: $\Phi=\frac1a\cdot2\pi ah=2\pi h$. No depende de
$a$: el campo decae como $1/r$ y el área de la pared crece como $r$. Es la ley de Gauss en simetría
cilíndrica (proporcional a la carga $\lambda h$ encerrada); la usarás en la
[U02 de E&M](../em/u02-gauss.ipynb).

</details>

**9 ★★★.** Flujo del campo de Coulomb $\mathbf r/r^3$ (carga en el origen) hacia arriba por el disco
$z=1$, $x^2+y^2\le R^2$. ¿Qué pasa cuando $R\to\infty$? Interprétalo.

<details>
<summary>Pista 1</summary>

En el disco, $\mathbf n=\mathbf k$ y $\mathbf F\cdot\mathbf k=\frac{1}{(x^2+y^2+1)^{3/2}}$. Usa polares.

</details>

<details>
<summary>Pista 2</summary>

$\int_0^R\frac{r\,dr}{(r^2+1)^{3/2}}=1-\frac{1}{\sqrt{R^2+1}}$.

</details>

<details>
<summary>Solución completa</summary>

$\Phi=2\pi\left(1-\frac{1}{\sqrt{1+R^2}}\right)$. Con $R=1$ da $1.840$ (el valor de la simulación). Cuando
$R\to\infty$, $\Phi\to2\pi$: **la mitad** del flujo total $4\pi$. Un plano infinito tapa medio cielo
visto desde la carga: la mitad de las "líneas de campo" lo atraviesan.

</details>

**10 ★★★ · opcional.** El toro: $\mathbf r(\theta,\psi)=\big((R+a\cos\psi)\cos\theta,\ (R+a\cos\psi)\sin\theta,\ a\sin\psi\big)$
con $0<a<R$ y los dos ángulos en $[0,2\pi]$. Muestra que $|\mathbf r_\theta\times\mathbf r_\psi|=a(R+a\cos\psi)$ y
calcula el área.

<details>
<summary>Pista 1</summary>

$\mathbf r_\theta=(R+a\cos\psi)(-\sin\theta,\cos\theta,0)$ y $\mathbf r_\psi=a(-\sin\psi\cos\theta,\ -\sin\psi\sin\theta,\ \cos\psi)$
son perpendiculares: la norma del producto cruz es el producto de las normas.

</details>

<details>
<summary>Solución completa</summary>

$|\mathbf r_\theta|=R+a\cos\psi$, $|\mathbf r_\psi|=a$ y son perpendiculares, así que
$|\mathbf r_\theta\times\mathbf r_\psi|=a(R+a\cos\psi)$.
$A=\int_0^{2\pi}\!\int_0^{2\pi}a(R+a\cos\psi)\,d\psi\,d\theta=4\pi^2Ra=(2\pi a)(2\pi R)$: la circunferencia del tubo
por el camino que recorre su centro (teorema de Pappus).

</details>

## Errores comunes

- **Olvidar el factor de área:** $\iint_S f\,dS$ **no** es $\iint_D f\,du\,dv$; falta $|\mathbf r_u\times\mathbf r_v|$.
  Y en la esfera es $a^2\sin\phi$, no el $\rho^2\sin\phi$ del volumen con $\rho$ variable.
- **No revisar la orientación:** $\mathbf r_u\times\mathbf r_v$ puede apuntar hacia adentro. Compruébalo en un
  punto fácil (por ejemplo, el polo norte) y, si sale al revés, cambia el signo del flujo.
- **Normalizar dos veces:** $\mathbf F\cdot\mathbf n\,dS=\mathbf F\cdot(\mathbf r_u\times\mathbf r_v)\,du\,dv$. Si ya usaste
  $\mathbf N$ sin normalizar, no multipliques además por $|\mathbf N|$.
- **Confundir las dos integrales:** $\iint_S f\,dS$ (masa, carga, área) no depende de la orientación; el flujo
  $\iint_S\mathbf F\cdot d\mathbf S$ sí, y puede ser negativo o cero aunque el campo sea grande.

## Quiz

```{quiz} U09 · Superficies e integrales de superficie
? En la esfera de radio $a$ parametrizada con $(\phi,\theta)$ (Stewart), el elemento de área es:
- [x] $a^2\sin\phi\,d\phi\,d\theta$
- [ ] $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ :: Ese es el de volumen; en la superficie $\rho=a$ está fijo y no hay $d\rho$.
- [ ] $a\,d\phi\,d\theta$ :: Falta el $\sin\phi$: los paralelos cerca del polo son más cortos.
> Es $|\mathbf r_\phi\times\mathbf r_\theta|$.

? Para la gráfica $z=f(x,y)$, $dS$ es:
- [x] $\sqrt{1+f_x^2+f_y^2}\,dx\,dy$
- [ ] $(1+f_x^2+f_y^2)\,dx\,dy$ :: Falta la raíz: es la norma de $(-f_x,-f_y,1)$.
- [ ] $dx\,dy$ :: Eso es el área de la sombra, no de la superficie.
> Norma de $\mathbf r_x\times\mathbf r_y=(-f_x,-f_y,1)$.

? Un campo uniforme $\mathbf E=2\,\mathbf k$ atraviesa un disco de radio 1 cuya normal forma $60°$ con el eje $z$. ¿Cuánto vale el flujo?
= pi ~ 1% | π ≈ 3.14
> $EA\cos\alpha=2\cdot\pi\cdot\frac12=\pi$.

? El flujo de $\mathbf r/r^3$ hacia afuera de la esfera de radio $5$ centrada en el origen es:
= 4*pi ~ 1% | 4π ≈ 12.57
> $\frac{1}{25}\cdot4\pi\cdot25=4\pi$: no depende del radio.

? Si se cambia la orientación de la superficie, el flujo:
- [x] cambia de signo
- [ ] no cambia :: Eso pasa con $\iint f\,dS$, no con el flujo.
- [ ] se vuelve cero
> $\mathbf n\to-\mathbf n$.

? El flujo de $(-y,\ x,\ 0)$ a través de cualquier esfera centrada en el origen es:
- [x] cero, porque el campo es tangente a la esfera
- [ ] positivo, porque el campo no es cero :: Lo que cuenta es la componente normal, y aquí es $(-y,x,0)\cdot(x,y,z)/a=0$.
- [ ] depende del radio
> $\mathbf F\cdot\mathbf n=0$ en todos los puntos.
```

## Tarjetas de repaso

<details>
<summary>Superficie parametrizada y normal</summary>

$\mathbf r(u,v)$; $\mathbf N=\mathbf r_u\times\mathbf r_v$ es normal y $dS=|\mathbf r_u\times\mathbf r_v|\,du\,dv$.
Gráfica: $\mathbf N=(-f_x,-f_y,1)$. Esfera: $\mathbf N=a^2\sin\phi\,\hat{\mathbf r}$. Cilindro: $\mathbf N=a(\cos\theta,\sin\theta,0)$.

</details>

<details>
<summary>Área e integral escalar</summary>

$A=\iint_D|\mathbf r_u\times\mathbf r_v|\,du\,dv$; $\iint_Sf\,dS=\iint_Df(\mathbf r)\,|\mathbf r_u\times\mathbf r_v|\,du\,dv$ (masa,
carga, centroide). Esfera: $4\pi a^2$; franja de grosor $h$: $2\pi ah$ (Arquímedes).

</details>

<details>
<summary>Flujo</summary>

$\Phi=\iint_S\mathbf F\cdot\mathbf n\,dS=\iint_D\mathbf F(\mathbf r)\cdot(\mathbf r_u\times\mathbf r_v)\,du\,dv$. Caudal: solo cuenta la
componente normal. Gráfica hacia arriba: $\iint(-Pf_x-Qf_y+R)\,dA$.

</details>

<details>
<summary>Orientación</summary>

Escoger $\mathbf n$ de forma continua; en superficies cerradas, hacia afuera. Invertirla cambia el signo
del flujo. La banda de Möbius no es orientable.

</details>

<details>
<summary>Coulomb y la ley de Gauss</summary>

Flujo de $\hat{\mathbf r}/r^2$ por una esfera centrada en el origen: $4\pi$, sin importar el radio. Con
$\mathbf E=\frac{q}{4\pi\varepsilon_0}\frac{\hat{\mathbf r}}{r^2}$: $\Phi_E=\frac q{\varepsilon_0}$. Por una superficie abierta: depende
solo del ángulo sólido.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **cálculo vectorial**, las secciones
  **"Superficies paramétricas y sus áreas"** (planos tangentes, área de una gráfica) e
  **"Integrales de superficie"** (superficies orientadas, flujo, y la aplicación al campo eléctrico
  y la ley de Gauss).
- **Marsden-Tromba**: en el capítulo de **integrales sobre trayectorias y superficies**, las secciones
  de **superficies parametrizadas**, **área de una superficie**, **integrales de funciones escalares
  sobre superficies** e **integrales de superficie de funciones vectoriales** (con la orientación y
  la banda de Möbius).
- **Apostol**, vol. 2: en el capítulo de **integrales de superficie**, la representación paramétrica
  de una superficie, el **producto vectorial fundamental** ($\mathbf r_u\times\mathbf r_v$), el área y
  las integrales de superficie con su independencia de la parametrización.
- **Alonso-Finn**, vol. II (campos y ondas): en el capítulo de **interacción eléctrica**, el **flujo del campo
  eléctrico** y la **ley de Gauss**.
