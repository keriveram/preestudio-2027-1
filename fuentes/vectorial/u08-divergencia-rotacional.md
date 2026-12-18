# U08 · Divergencia y rotacional

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U07](u07-green.ipynb) (las dos formas de Green)
y el gradiente de la [U02](u02-gradiente-cadena.ipynb).
**Al terminar podrás:** calcular la divergencia, el rotacional y el laplaciano de un campo,
interpretarlos como densidad de fuentes y de giro, usar las identidades
$\nabla\times\nabla f=\mathbf 0$ y $\nabla\cdot(\nabla\times\mathbf F)=0$, decidir si un campo de
$\mathbb R^3$ es conservativo y leer las ecuaciones de Maxwell en forma diferencial.

## La idea · Esencial

En la U07 aparecieron dos "derivadas" de un campo plano: $P_x+Q_y$ (cuánto **brota** por unidad
de área) y $Q_x-P_y$ (cuánto **gira** por unidad de área). En el espacio son:

- la **divergencia** $\nabla\cdot\mathbf F$, un número en cada punto: el flujo que sale de una
  cajita alrededor del punto, por unidad de volumen. Positiva = fuente; negativa = sumidero;
  cero = lo que entra sale.
- el **rotacional** $\nabla\times\mathbf F$, un vector en cada punto: su dirección es el eje
  alrededor del cual giraría una ruedita con aspas puesta ahí, y su tamaño, qué tan rápido.

Con ellas las leyes del electromagnetismo se escriben punto por punto:

$$
\nabla\cdot\mathbf E=\frac{\rho}{\varepsilon_0},\qquad\nabla\cdot\mathbf B=0,\qquad
\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t},\qquad\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\frac{\partial\mathbf E}{\partial t}.
$$

"Las cargas son fuentes de $\mathbf E$", "no hay fuentes de $\mathbf B$" (no existen monopolos
magnéticos), "un $\mathbf B$ variable hace girar a $\mathbf E$", "las corrientes hacen girar a
$\mathbf B$". Esta unidad es para que esas frases tengan significado.

## 1. El operador nabla y las definiciones · Esencial

Con $\nabla=\left(\frac{\partial}{\partial x},\frac{\partial}{\partial y},\frac{\partial}{\partial z}\right)$ y
$\mathbf F=(P,Q,R)$:

$$
\operatorname{div}\mathbf F=\nabla\cdot\mathbf F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z},
\qquad
\operatorname{rot}\mathbf F=\nabla\times\mathbf F=\det\begin{pmatrix}\mathbf i&\mathbf j&\mathbf k\\\partial_x&\partial_y&\partial_z\\P&Q&R\end{pmatrix}
=\left(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y\right).
$$

La tercera componente del rotacional es la $Q_x-P_y$ de Green. Y el **laplaciano** de una función
es la divergencia de su gradiente: $\nabla^2f=\nabla\cdot\nabla f=f_{xx}+f_{yy}+f_{zz}$.

### Ejemplo 1

| Campo | $\nabla\cdot\mathbf F$ | $\nabla\times\mathbf F$ | Qué es |
|---|---|---|---|
| $(x,y,z)$ | $3$ | $\mathbf 0$ | expansión uniforme |
| $(-y,x,0)$ | $0$ | $(0,0,2)$ | rotación rígida alrededor de $z$ |
| $(y,0,0)$ | $0$ | $(0,0,-1)$ | cizalla: capas que se deslizan |
| $\boldsymbol\omega\times\mathbf r$ ($\boldsymbol\omega$ constante) | $0$ | $2\boldsymbol\omega$ | cuerpo rígido que gira con velocidad angular $\boldsymbol\omega$ |

El último dice qué mide el rotacional: **el doble de la velocidad angular local**.

## 2. Qué significan · Esencial

**Divergencia como flujo por unidad de volumen.** Para una cajita de lados $\Delta x,\Delta y,\Delta z$,
el flujo neto por las caras $x=$ constante es
$\left[P(x+\Delta x)-P(x)\right]\Delta y\,\Delta z\approx P_x\,\Delta V$. Sumando las tres direcciones:

$$
\nabla\cdot\mathbf F(\mathbf p)=\lim_{V\to0}\frac{1}{V}\oiint_{\partial V}\mathbf F\cdot\mathbf n\,dS .
$$

**Rotacional como circulación por unidad de área.** Con la forma tangencial de Green aplicada a un
cuadradito perpendicular a $\mathbf n$:

$$
(\nabla\times\mathbf F)\cdot\mathbf n=\lim_{A\to0}\frac{1}{A}\oint_{\partial A}\mathbf F\cdot d\mathbf r .
$$

Dos sorpresas que vale la pena entender bien (las verás en la simulación):

- **Un campo con líneas rectas puede tener rotacional.** En la cizalla $(y,0,0)$ las líneas son
  horizontales, pero el fluido de arriba va más rápido que el de abajo y una ruedita gira.
- **Un campo con líneas circulares puede no tenerlo.** El vórtice $\frac{(-y,x,0)}{x^2+y^2}$ gira
  alrededor del eje, pero fuera del eje su rotacional es $\mathbf 0$: la velocidad disminuye hacia
  afuera exactamente lo necesario para que una ruedita no gire (todo el "giro" está concentrado
  en el eje, como el campo magnético de un alambre).

Y una tercera, la más importante para E&M: el campo de Coulomb $\frac{\mathbf r}{r^3}$ tiene
**divergencia cero fuera del origen**. Las líneas se separan, pero el campo se debilita como
$\frac{1}{r^2}$, justo lo que se necesita para que por cada cascarón esférico pase el mismo flujo.
Toda la "fuente" está en el origen, donde está la carga.

## Simulación: dónde brota y dónde gira un campo

Las líneas de corriente del campo (más gruesas donde el campo es más intenso) sobre dos mapas de color: a la izquierda, la divergencia; a la
derecha, la componente $z$ del rotacional. Rojo es positivo, azul negativo, blanco cero. Compara
el giro rígido con el vórtice, y la fuente uniforme con el campo tipo Coulomb.

```{code-cell}
:tags: [hide-input]
def _r2(x, y):
    return np.maximum(x**2 + y**2, 0.04)

CAMPOS_DR = {
    "fuente (x, y)": (lambda x, y: (x, y), lambda x, y: 2 + 0 * x, lambda x, y: 0 * x),
    "giro rígido (−y, x)": (lambda x, y: (-y, x), lambda x, y: 0 * x, lambda x, y: 2 + 0 * x),
    "cizalla (y, 0)": (lambda x, y: (y, 0 * x), lambda x, y: 0 * x, lambda x, y: -1 + 0 * x),
    "silla (x, −y)": (lambda x, y: (x, -y), lambda x, y: 0 * x, lambda x, y: 0 * x),
    "vórtice (−y, x)/r²": (lambda x, y: (-y / _r2(x, y), x / _r2(x, y)), lambda x, y: 0 * x, lambda x, y: 0 * x),
    "tipo Coulomb (x, y)/r² (2D)": (lambda x, y: (x / _r2(x, y), y / _r2(x, y)), lambda x, y: 0 * x, lambda x, y: 0 * x),
    "(x², xy)": (lambda x, y: (x**2, x * y), lambda x, y: 3 * x, lambda x, y: y),
}

def dibujar_div_rot(campo="cizalla (y, 0)"):
    F, div, rot = CAMPOS_DR[campo]
    g = np.linspace(-2, 2, 161)
    X, Y = np.meshgrid(g, g)
    U, V = F(X, Y)
    fig, ejes = plt.subplots(1, 2, figsize=(11, 4.8))
    for eje, (nombre, h) in zip(ejes, [("divergencia ∇·F", div), ("rotacional (∇×F)·k", rot)]):
        D = h(X, Y)
        lim = max(1.0, np.max(np.abs(D)))
        im = eje.imshow(D, extent=[-2, 2, -2, 2], origin="lower", cmap="RdBu_r", vmin=-lim, vmax=lim, alpha=0.55)
        rapidez = np.hypot(U, V)
        grosor = 0.3 + 2.2 * rapidez / np.max(rapidez)   # grosor proporcional a la rapidez
        eje.streamplot(g, g, U, V, color="k", density=1.1, linewidth=grosor, arrowsize=1)
        plt.colorbar(im, ax=eje, fraction=0.046)
        eje.set_aspect("equal"); eje.set_xlim(-2, 2); eje.set_ylim(-2, 2)
        eje.set_xlabel("x"); eje.set_ylabel("y"); eje.set_title(f"{campo}: {nombre}", fontsize=10)
    if "r²" in campo:
        for eje in ejes:
            eje.plot(0, 0, "o", color="C3", ms=9)
            eje.text(0.12, -0.35, "singular", color="C3", fontsize=9)
    plt.tight_layout(); plt.show()

dibujar_div_rot()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_div_rot, campo=Dropdown(options=list(CAMPOS_DR)));
```

## 3. Identidades · Esencial

Con Clairaut ($f_{xy}=f_{yx}$, etc.) se prueban dos identidades que se usan todo el tiempo:

$$
\boxed{\nabla\times(\nabla f)=\mathbf 0}\qquad\qquad\boxed{\nabla\cdot(\nabla\times\mathbf F)=0}
$$

"Los gradientes no giran" y "los rotacionales no tienen fuentes". Y sus recíprocas, válidas en
regiones sin problemas topológicos (todo $\mathbb R^3$, por ejemplo):

- si $\nabla\times\mathbf F=\mathbf 0$, entonces $\mathbf F=\nabla f$ (**prueba de campo conservativo en
  3D**);
- si $\nabla\cdot\mathbf B=0$, entonces $\mathbf B=\nabla\times\mathbf A$ para algún $\mathbf A$ (el
  **potencial vector**).

Otras que aparecerán en E&M y en Oscilaciones (ondas electromagnéticas):

$$
\nabla\cdot(f\mathbf F)=f\,\nabla\cdot\mathbf F+\mathbf F\cdot\nabla f,\qquad
\nabla\times(\nabla\times\mathbf F)=\nabla(\nabla\cdot\mathbf F)-\nabla^2\mathbf F .
$$

### Ejemplo 2 (prueba en 3D)

$\mathbf F=(2xy+z^3,\ x^2,\ 3xz^2)$: $\nabla\times\mathbf F=(0-0,\ 3z^2-3z^2,\ 2x-2x)=\mathbf 0$. Es
conservativo; integrando: $f=x^2y+xz^3$.

### Ejemplo 3 (ecuación de continuidad)

Si $\rho$ es la densidad de carga y $\mathbf J$ la densidad de corriente, la carga que sale de una
cajita por unidad de tiempo ($\nabla\cdot\mathbf J\,\Delta V$) es lo que pierde la cajita
($-\frac{\partial\rho}{\partial t}\Delta V$):

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf J=0 .
$$

Es la conservación de la carga escrita punto por punto. La misma ecuación, con la masa, describe
un fluido; si el fluido es incompresible, $\nabla\cdot\mathbf v=0$.

> **Conexión con Electricidad y Magnetismo.** Las cuatro ecuaciones de Maxwell en forma
> diferencial son afirmaciones sobre divergencias y rotacionales. La ley de Gauss
> $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ llega con el [kit K2](../em/kit2-divergencia.ipynb); la
> electrostática $\nabla\times\mathbf E=\mathbf 0$ es la razón de que exista $V$ con $\mathbf E=-\nabla V$;
> la ley de Ampère $\nabla\times\mathbf B=\mu_0\mathbf J$ llega con el [kit K4](../em/kit4-rotacional.ipynb);
> y todo se junta en la [U12 de E&M](../em/u12-maxwell.ipynb). Las identidades de esta sección
> son las que usarás para deducir de ahí la ecuación de onda de la luz.

## 4. En coordenadas cilíndricas y esféricas · Para profundizar

Con simetría, las fórmulas cartesianas son incómodas. En **esféricas** (notación de física: $r$,
$\theta$ polar, $\phi$ azimutal; ver la tabla de la [U05](u05-triples-cambio-variables.ipynb)) y
para un campo $\mathbf F=F_r\hat{\mathbf r}+F_\theta\hat{\boldsymbol\theta}+F_\phi\hat{\boldsymbol\phi}$:

$$
\nabla\cdot\mathbf F=\frac{1}{r^2}\frac{\partial(r^2F_r)}{\partial r}+\frac{1}{r\sin\theta}\frac{\partial(\sin\theta\,F_\theta)}{\partial\theta}+\frac{1}{r\sin\theta}\frac{\partial F_\phi}{\partial\phi},
\qquad
\nabla^2f=\frac1{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right)+\cdots
$$

En **cilíndricas** ($s$ o $r$ = distancia al eje):
$\nabla\cdot\mathbf F=\frac1s\frac{\partial(sF_s)}{\partial s}+\frac1s\frac{\partial F_\phi}{\partial\phi}+\frac{\partial F_z}{\partial z}$.

Para campos radiales basta el primer término, y entonces se lee de inmediato: $\frac{\hat{\mathbf r}}{r^2}$
tiene $\nabla\cdot=\frac1{r^2}\frac{d}{dr}(1)=0$, y $\frac{\hat{\mathbf s}}{s}$ (el campo de un hilo
cargado) también tiene divergencia 0 fuera del eje. Las fórmulas completas, con el rotacional, están
en cualquier tabla de E&M; no hace falta memorizarlas.

> **Conexión con otras materias.** El laplaciano (divergencia del gradiente) es el operador de la ecuación de onda circular y de Bessel en la [U09 de Oscilaciones](../oscilaciones/u09-sonido.ipynb) y de la ecuación de Laplace del potencial; la ley de Ampère en forma diferencial es un cálculo de rotacional ([U08 de E&M](../em/u08-biot-savart-ampere.ipynb)); y para un cuerpo que rota, $\nabla\times\mathbf v=2\boldsymbol\omega$ ([U14 de Analítica](../analitica/u14-sistemas-rotantes.ipynb)).

## Ejercicios

**1 ★.** Divergencia y rotacional de $\mathbf F=(xy,\ yz,\ zx)$.

<details>
<summary>Solución completa</summary>

$\nabla\cdot\mathbf F=y+z+x$. $\nabla\times\mathbf F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)=(0-y,\ 0-z,\ 0-x)=(-y,-z,-x)$.

</details>

**2 ★ · opcional** *(salta si el 1 te salió sin dudar).* Lo mismo para $\mathbf F=(x^2,y^2,z^2)$ y para
$\mathbf G=(y,z,x)$.

<details>
<summary>Solución completa</summary>

$\mathbf F$: $\nabla\cdot=2(x+y+z)$, $\nabla\times=\mathbf 0$. $\mathbf G$: $\nabla\cdot=0$, $\nabla\times=(0-1,0-1,0-1)=(-1,-1,-1)$.

</details>

**3 ★★.** Con $\boldsymbol\omega=(0,0,\omega)$ y $\mathbf r=(x,y,z)$, calcula $\mathbf v=\boldsymbol\omega\times\mathbf r$ y
comprueba que $\nabla\cdot\mathbf v=0$ y $\nabla\times\mathbf v=2\boldsymbol\omega$.

<details>
<summary>Solución completa</summary>

$\mathbf v=(-\omega y,\ \omega x,\ 0)$: $\nabla\cdot\mathbf v=0$ y $\nabla\times\mathbf v=(0,0,\omega+\omega)=2\boldsymbol\omega$.

</details>

**4 ★★.** Demuestra $\nabla\times(\nabla f)=\mathbf 0$ para cualquier $f$ con segundas derivadas
continuas.

<details>
<summary>Solución completa</summary>

$\nabla f=(f_x,f_y,f_z)$; $\nabla\times\nabla f=(f_{zy}-f_{yz},\ f_{xz}-f_{zx},\ f_{yx}-f_{xy})=\mathbf 0$ por Clairaut.

</details>

**5 ★★.** ¿Es conservativo $\mathbf F=(y^2z,\ 2xyz,\ xy^2+1)$? Si lo es, halla un potencial.

<details>
<summary>Solución completa</summary>

$\nabla\times\mathbf F=(2xy-2xy,\ y^2-y^2,\ 2yz-2yz)=\mathbf 0$. $f=xy^2z+z$ (comprueba derivando).

</details>

**6 ★★.** Calcula $\nabla^2(x^2+y^2+z^2)$ y, para $r\ne0$, $\nabla^2\frac1r$.

<details>
<summary>Pista 1</summary>

Para $\frac1r$, usa la fórmula radial: $\nabla^2f=\frac1{r^2}\frac{d}{dr}\left(r^2f'\right)$.

</details>

<details>
<summary>Solución completa</summary>

$\nabla^2(r^2)=2+2+2=6$. $\nabla^2\frac1r=\frac1{r^2}\frac{d}{dr}\left(r^2\cdot\left(-\frac1{r^2}\right)\right)=0$. El potencial de
una carga puntual cumple la ecuación de Laplace fuera de la carga.

</details>

**7 ★★.** ¿Es incompresible el flujo $\mathbf v=(x,-y,0)$? ¿Es irrotacional?

<details>
<summary>Solución completa</summary>

$\nabla\cdot\mathbf v=1-1=0$: incompresible. $\nabla\times\mathbf v=\mathbf 0$: irrotacional. (Es el flujo cerca de
una esquina o de un punto de estancamiento.)

</details>

**8 ★★★.** (a) ¿Puede $\mathbf F=(x,y,z)$ ser el rotacional de algún campo? (b) Encuentra $\mathbf A$
con $\nabla\times\mathbf A=(y,z,x)$.

<details>
<summary>Pista 1</summary>

(a) Calcula $\nabla\cdot\mathbf F$. (b) Prueba con $\mathbf A=(0,A_2,A_3)$: debe cumplirse
$\partial_yA_3-\partial_zA_2=y$, $-\partial_xA_3=z$ y $\partial_xA_2=x$.

</details>

<details>
<summary>Solución completa</summary>

(a) No: $\nabla\cdot\mathbf F=3\ne0$, y todo rotacional tiene divergencia 0. (b) $A_2=\frac{x^2}2$,
$A_3=-xz+h(y,z)$ y la primera ecuación pide $h_y=y$: $\mathbf A=\left(0,\ \frac{x^2}{2},\ -xz+\frac{y^2}2\right)$.
(No es único: se le puede sumar cualquier gradiente.)

</details>

**9 ★★.** Usa $\nabla\cdot(f\mathbf F)=f\,\nabla\cdot\mathbf F+\mathbf F\cdot\nabla f$ con $f=r^{-3}$ y $\mathbf F=\mathbf r$ para
mostrar que $\nabla\cdot\frac{\mathbf r}{r^3}=0$ si $r\ne0$.

<details>
<summary>Solución completa</summary>

$\nabla r^{-3}=-3r^{-4}\frac{\mathbf r}r=-3r^{-5}\mathbf r$. Entonces $r^{-3}\cdot3+\mathbf r\cdot(-3r^{-5}\mathbf r)=3r^{-3}-3r^{-3}=0$.

</details>

**10 ★★★ · para profundizar.** Dentro de una esfera con carga uniforme $\rho$, el campo es $\mathbf E=\frac{\rho}{3\varepsilon_0}\mathbf r$;
fuera, $\mathbf E=\frac{Q}{4\pi\varepsilon_0}\frac{\hat{\mathbf r}}{r^2}$. Calcula $\nabla\cdot\mathbf E$ en los dos casos y
comprueba la ley de Gauss en forma diferencial.

<details>
<summary>Solución completa</summary>

Dentro: $\nabla\cdot\mathbf E=\frac{\rho}{3\varepsilon_0}\nabla\cdot\mathbf r=\frac{\rho}{3\varepsilon_0}\cdot3=\frac{\rho}{\varepsilon_0}$ ✓.
Fuera: $\nabla\cdot\frac{\hat{\mathbf r}}{r^2}=0$, y ahí $\rho=0$ ✓.

</details>

## Errores comunes

- **Confundir cuál es escalar y cuál vector:** $\nabla\cdot\mathbf F$ es un número; $\nabla\times\mathbf F$ es
  un vector; $\nabla f$ es un vector; $\nabla\cdot f$ y $\nabla\times f$ (con $f$ escalar) **no tienen sentido**.
- **Signos del rotacional.** La componente del medio es $P_z-R_x$ (no $R_x-P_z$). Escribir el
  determinante evita el error.
- **Leer el rotacional en las líneas de campo:** líneas curvas no implican rotacional, ni líneas
  rectas su ausencia (vórtice y cizalla).
- **Olvidar la condición topológica:** $\nabla\times\mathbf F=\mathbf 0$ implica conservativo solo en
  regiones sin "agujeros que se puedan rodear" (el vórtice es el contraejemplo).

## Quiz

```{quiz} U08 · Divergencia y rotacional
? $\nabla\cdot(x,y,z)$ vale:
= 3
> $1+1+1$.

? $\nabla\times(-y,\ x,\ 0)$ es:
- [x] $(0,0,2)$
- [ ] $(0,0,0)$ :: Es una rotación rígida: sí gira.
- [ ] $(0,0,-2)$ :: Revisa el signo: $Q_x-P_y=1-(-1)$.
> Doble de la velocidad angular, que es 1.

? Para cualquier función $f$ suave, $\nabla\times(\nabla f)$ es:
- [x] el vector cero
- [ ] $\nabla^2f$ :: Ese es $\nabla\cdot(\nabla f)$.
- [ ] depende de $f$
> Por la igualdad de las derivadas cruzadas.

? $\nabla\cdot\mathbf B=0$ en todas partes significa que el campo magnético:
- [x] no tiene fuentes ni sumideros: no hay "cargas magnéticas"
- [ ] es conservativo :: Eso lo diría $\nabla\times\mathbf B=\mathbf 0$, que no se cumple donde hay corrientes.
- [ ] es constante
> Las líneas de $\mathbf B$ no empiezan ni terminan.

? El rotacional del flujo de cizalla $(y,0,0)$ es:
- [x] $(0,0,-1)$
- [ ] $(0,0,0)$, porque las líneas de corriente son rectas :: Una ruedita gira: arriba el fluido va más rápido.
- [ ] $(0,0,1)$
> $Q_x-P_y=0-1$.
```

## Tarjetas de repaso

<details>
<summary>Definiciones</summary>

$\nabla\cdot\mathbf F=P_x+Q_y+R_z$; $\nabla\times\mathbf F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)$; $\nabla^2f=f_{xx}+f_{yy}+f_{zz}$.

</details>

<details>
<summary>Significado</summary>

Divergencia = flujo saliente por unidad de volumen (fuentes). Rotacional = circulación por unidad
de área; vale el doble de la velocidad angular local.

</details>

<details>
<summary>Identidades</summary>

$\nabla\times\nabla f=\mathbf 0$; $\nabla\cdot(\nabla\times\mathbf F)=0$. Recíprocas (sin agujeros): rotacional 0 ⇒
gradiente; divergencia 0 ⇒ rotacional.

</details>

<details>
<summary>Coulomb y vórtice</summary>

$\frac{\mathbf r}{r^3}$: divergencia 0 fuera del origen. $\frac{(-y,x,0)}{x^2+y^2}$: rotacional 0 fuera del eje.
Toda la fuente (o el giro) está en la singularidad.

</details>

<details>
<summary>Maxwell</summary>

$\nabla\cdot\mathbf E=\frac\rho{\varepsilon_0}$, $\nabla\cdot\mathbf B=0$, $\nabla\times\mathbf E=-\partial_t\mathbf B$,
$\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\partial_t\mathbf E$. Continuidad: $\partial_t\rho+\nabla\cdot\mathbf J=0$.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **cálculo vectorial**, la
  sección **"Rotacional y divergencia"** (con la interpretación como rotación de un fluido, las
  identidades y las formas vectoriales del teorema de Green).
- **Marsden-Tromba**: en el capítulo de **funciones con valores vectoriales**, la sección de
  **divergencia y rotacional** (con la ruedita con aspas, el flujo de un fluido y las identidades
  del cálculo vectorial); en el de teoremas integrales, los campos conservativos y la ecuación de
  continuidad.
- **Apostol**, vol. 2: en el capítulo de **integrales de superficie**, el **rotacional y la
  divergencia** de un campo vectorial y sus propiedades.
- **Kleppner-Kolenkow**: en el capítulo de **energía**, el **rotacional** como prueba de que una
  fuerza es conservativa (con la idea del teorema de Stokes).
