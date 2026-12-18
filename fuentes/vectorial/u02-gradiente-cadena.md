# U02 · Gradiente, derivada direccional y regla de la cadena

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U01](u01-derivadas-parciales.ipynb) y el
[repaso de vectores](../modulo0/repasos/vectores.ipynb) (producto punto).
**Al terminar podrás:** calcular la derivada de una función en cualquier dirección, usar el
gradiente para encontrar la dirección de máximo crecimiento y los planos tangentes a superficies
de nivel, aplicar la regla de la cadena en varias variables (con diagramas de árbol y con
matrices) y escribir la matriz jacobiana de una transformación.

## La idea · Esencial

Estás en la ladera de una montaña con niebla y solo sientes la inclinación bajo tus pies. ¿Hacia
dónde subir más rápido? Las parciales dan la pendiente hacia el este ($f_x$) y hacia el norte
($f_y$). Juntándolas en un vector,

$$
\nabla f=\left(\frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y}\right),
$$

se obtiene el **gradiente**, que responde todo de una vez:

- **apunta hacia donde $f$ crece más rápido**, y su longitud es esa rapidez máxima;
- es **perpendicular a las curvas de nivel** (caminar por una curva de nivel no cambia $f$);
- la pendiente en cualquier dirección $\mathbf u$ es $\nabla f\cdot\mathbf u$.

En física el gradiente aparece cada vez que algo "baja por la pendiente" de un potencial: la
fuerza conservativa es $\mathbf F=-\nabla U$, el campo eléctrico es $\mathbf E=-\nabla V$ y el calor
fluye en la dirección $-\nabla T$.

## 1. Derivada direccional · Esencial

La pendiente de $f$ en el punto $\mathbf a$ al moverse en la dirección del **vector unitario**
$\mathbf u$ es

$$
D_{\mathbf u}f(\mathbf a)=\lim_{h\to0}\frac{f(\mathbf a+h\mathbf u)-f(\mathbf a)}{h}=\nabla f(\mathbf a)\cdot\mathbf u .
$$

La segunda igualdad es la regla de la cadena (sección 3) aplicada a $g(h)=f(\mathbf a+h\mathbf u)$,
y vale si $f$ es diferenciable. Con $\mathbf u=\mathbf i$ sale $f_x$; con $\mathbf u=\mathbf j$, $f_y$.

### Ejemplo 1

$f(x,y)=x^2y+y^3$ en $(1,2)$ en la dirección de $(3,4)$. Primero el vector **unitario**:
$\mathbf u=\left(\frac35,\frac45\right)$. Luego $\nabla f=(2xy,\ x^2+3y^2)=(4,13)$ en $(1,2)$, y

$$
D_{\mathbf u}f=4\cdot\tfrac35+13\cdot\tfrac45=\tfrac{64}{5}=12.8 .
$$

## 2. El gradiente · Esencial

Si $\theta$ es el ángulo entre $\nabla f$ y $\mathbf u$:

$$
D_{\mathbf u}f=|\nabla f|\,|\mathbf u|\cos\theta=|\nabla f|\cos\theta .
$$

De ahí salen las tres propiedades:

1. **Máximo crecimiento** cuando $\theta=0$: en la dirección de $\nabla f$, con rapidez $|\nabla f|$.
2. **Máximo decrecimiento** en la dirección de $-\nabla f$, con rapidez $-|\nabla f|$.
3. **Cero** cuando $\theta=90°$: las direcciones perpendiculares a $\nabla f$ son las de las curvas
   de nivel. Por eso **$\nabla f$ es perpendicular a las curvas de nivel**.

En tres variables, $\nabla F=(F_x,F_y,F_z)$ es perpendicular a las **superficies de nivel**
$F(x,y,z)=c$, y eso da el plano tangente a cualquier superficie definida implícitamente:

$$
\nabla F(P)\cdot(X-P)=0,\qquad\text{o sea}\qquad F_x(x-x_0)+F_y(y-y_0)+F_z(z-z_0)=0 .
$$

### Ejemplo 2

Plano tangente a la esfera $x^2+y^2+z^2=14$ en $(1,2,3)$: $\nabla F=(2x,2y,2z)=(2,4,6)$, así que
$2(x-1)+4(y-2)+6(z-3)=0$, es decir, $x+2y+3z=14$. (El gradiente apunta radialmente, como debe ser
para una esfera.)

### Ejemplo 3 (campo de una carga puntual)

$V=\frac{kq}{r}$ con $r=\sqrt{x^2+y^2+z^2}$. Como $\frac{\partial r}{\partial x}=\frac xr$,
$\frac{\partial V}{\partial x}=-\frac{kq}{r^2}\frac xr$, y lo mismo con $y$ y $z$:

$$
\mathbf E=-\nabla V=\frac{kq}{r^3}(x,y,z)=\frac{kq}{r^2}\,\hat{\mathbf r}.
$$

Es la ley de Coulomb. Las superficies equipotenciales son esferas y el campo las cruza
perpendicularmente.

> **Conexión con Electricidad y Magnetismo.** $\mathbf E=-\nabla V$ es la relación central de la
> [U03 de E&M](../em/u03-potencial.ipynb): el campo apunta hacia donde el potencial baja más rápido
> y es perpendicular a las equipotenciales. Calcular $V$ (un escalar) y luego derivar suele ser
> mucho más fácil que sumar vectores de campo.

## Simulación: gradiente, curvas de nivel y derivada direccional

A la izquierda, curvas de nivel de $f$ y el campo de gradientes (flechas grises). En el punto
$(a,b)$ se dibujan $\nabla f$ (negro) y la dirección $\mathbf u$ que eliges con el ángulo
$\varphi$ (roja). A la derecha, $D_{\mathbf u}f$ para todos los ángulos: es una cosenoidal cuyo
máximo, $|\nabla f|$, cae justo en la dirección del gradiente, y que vale cero en las dos
direcciones tangentes a la curva de nivel.

```{code-cell}
:tags: [hide-input]
CAMPOS = {
    "colina 3e^(-(x²+2y²)/2)": (lambda x, y: 3 * np.exp(-(x**2 + 2 * y**2) / 2),
                                lambda x, y: (-x * 3 * np.exp(-(x**2 + 2 * y**2) / 2),
                                              -2 * y * 3 * np.exp(-(x**2 + 2 * y**2) / 2))),
    "silla x² - y²": (lambda x, y: x**2 - y**2, lambda x, y: (2 * x, -2 * y)),
    "x²y + y³ (ejemplo 1)": (lambda x, y: x**2 * y + y**3, lambda x, y: (2 * x * y, x**2 + 3 * y**2)),
}

def dibujar_gradiente(funcion="colina 3e^(-(x²+2y²)/2)", a=1.0, b=0.5, phi=30):
    f, grad = CAMPOS[funcion]
    g = np.linspace(-2.5, 2.5, 201)
    X, Y = np.meshgrid(g, g)
    gq = np.linspace(-2.5, 2.5, 13)
    XQ, YQ = np.meshgrid(gq, gq)
    GX, GY = grad(XQ, YQ)
    gx, gy = grad(a, b)
    norma = np.hypot(gx, gy)
    u = np.array([np.cos(np.radians(phi)), np.sin(np.radians(phi))])
    Du = gx * u[0] + gy * u[1]
    fig, (izq, der) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={"width_ratios": [1.1, 1]})
    cs = izq.contour(X, Y, f(X, Y), levels=14, cmap="viridis")
    izq.clabel(cs, fontsize=7, fmt="%.1f")
    escala = np.max(np.hypot(GX, GY)) + 1e-12
    izq.quiver(XQ, YQ, GX / escala, GY / escala, color="0.6", scale=12, width=0.004)
    largo = 0.9 / max(norma, 1e-12)
    izq.annotate("", xy=(a + gx * largo, b + gy * largo), xytext=(a, b),
                 arrowprops=dict(arrowstyle="-|>", color="k", lw=2.2))
    izq.annotate("", xy=(a + 0.9 * u[0], b + 0.9 * u[1]), xytext=(a, b),
                 arrowprops=dict(arrowstyle="-|>", color="C3", lw=2.2))
    izq.plot(a, b, "ko")
    izq.set_xlim(-2.5, 2.5); izq.set_ylim(-2.5, 2.5); izq.set_aspect("equal")
    izq.set_xlabel("x"); izq.set_ylabel("y")
    izq.set_title(f"∇f({a:.1f}, {b:.1f}) = ({gx:.2f}, {gy:.2f}),  |∇f| = {norma:.2f}", fontsize=10)
    ang = np.linspace(0, 360, 361)
    der.plot(ang, gx * np.cos(np.radians(ang)) + gy * np.sin(np.radians(ang)), "C0", lw=2)
    der.axhline(0, color="gray", lw=0.8)
    der.axhline(norma, color="k", ls=":", lw=1, label="|∇f| (máximo)")
    der.plot(phi, Du, "o", color="C3", ms=8, label=f"D_u f = {Du:.2f} en φ = {phi}°")
    der.set_xlabel("dirección φ (grados)"); der.set_ylabel("derivada direccional")
    der.set_xticks(range(0, 361, 60))
    der.set_ylim(-1.25 * norma - 0.05, 1.6 * norma + 0.05)
    der.legend(fontsize=8, loc="upper center", ncol=2)
    der.set_title("D_u f = ∇f · u = |∇f| cos θ", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_gradiente()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_gradiente, funcion=Dropdown(options=list(CAMPOS)),
         a=FloatSlider(value=1.0, min=-2, max=2, step=0.1),
         b=FloatSlider(value=0.5, min=-2, max=2, step=0.1),
         phi=IntSlider(value=30, min=0, max=360, step=5));
```

## 3. Regla de la cadena · Esencial

**Caso 1: una curva.** Si $z=f(x,y)$ y te mueves por una curva $x(t)$, $y(t)$:

$$
\frac{dz}{dt}=\frac{\partial f}{\partial x}\frac{dx}{dt}+\frac{\partial f}{\partial y}\frac{dy}{dt}=\nabla f\cdot\mathbf r'(t).
$$

Cada variable intermedia aporta "su parcial por su rapidez". Es la diferencial
$df=f_xdx+f_ydy$ dividida entre $dt$.

**Caso 2: varias variables independientes.** Si $x=x(s,t)$ y $y=y(s,t)$:

$$
\frac{\partial z}{\partial s}=\frac{\partial f}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial f}{\partial y}\frac{\partial y}{\partial s},\qquad
\frac{\partial z}{\partial t}=\frac{\partial f}{\partial x}\frac{\partial x}{\partial t}+\frac{\partial f}{\partial y}\frac{\partial y}{\partial t}.
$$

**Diagrama de árbol.** Dibuja $z$ arriba, sus variables ($x$, $y$) debajo y las de ellas ($s$,
$t$) al final. Para $\frac{\partial z}{\partial s}$, recorre **todos los caminos** de $z$ a $s$,
multiplica las derivadas de cada camino y suma los caminos.

### Ejemplo 4

$z=x^2+y^2$ por el círculo $x=\cos t$, $y=\sin t$: $\frac{dz}{dt}=2x(-\sin t)+2y\cos t=0$. Claro:
el círculo es una curva de nivel de $z$, y $\mathbf r'$ es tangente a ella, perpendicular a $\nabla z$.

### Ejemplo 5 (derivadas en polares)

Con $x=r\cos\theta$, $y=r\sin\theta$:

$$
\frac{\partial f}{\partial r}=f_x\cos\theta+f_y\sin\theta,\qquad
\frac{\partial f}{\partial\theta}=-f_x\,r\sin\theta+f_y\,r\cos\theta .
$$

$\frac{\partial f}{\partial r}$ es la derivada direccional en la dirección radial
$(\cos\theta,\sin\theta)$: un ejemplo de que la regla de la cadena y el gradiente son la misma idea.

### Ejemplo 6 (un termómetro que se mueve)

Un globo meteorológico se mueve con velocidad $\mathbf v$ por una región donde la temperatura es
$T(x,y,z,t)$. Lo que mide su termómetro cambia por dos razones: porque el aire se calienta en
cada punto y porque el globo cambia de lugar:

$$
\frac{dT}{dt}=\frac{\partial T}{\partial t}+\mathbf v\cdot\nabla T .
$$

Es la **derivada material** de la mecánica de fluidos, y es solo la regla de la cadena.

## 4. Campos vectoriales y matriz jacobiana · Esencial

Una función $\mathbf F:\mathbb R^n\to\mathbb R^m$ tiene $m$ componentes, cada una con $n$ parciales.
Ordenadas en una matriz $m\times n$ forman la **matriz jacobiana** (la derivada de $\mathbf F$):

$$
D\mathbf F=\begin{pmatrix}\frac{\partial F_1}{\partial x_1}&\cdots&\frac{\partial F_1}{\partial x_n}\\\vdots&&\vdots\\\frac{\partial F_m}{\partial x_1}&\cdots&\frac{\partial F_m}{\partial x_n}\end{pmatrix},
\qquad
\mathbf F(\mathbf a+\mathbf h)\approx\mathbf F(\mathbf a)+D\mathbf F(\mathbf a)\,\mathbf h .
$$

La fila $i$ es el gradiente de $F_i$. Cerca de un punto, $\mathbf F$ se comporta como la
transformación **lineal** $D\mathbf F(\mathbf a)$: aquí se juntan cálculo y álgebra lineal. Y la
regla de la cadena general es un producto de matrices:

$$
D(\mathbf F\circ\mathbf G)(\mathbf a)=D\mathbf F(\mathbf G(\mathbf a))\;D\mathbf G(\mathbf a).
$$

Los casos 1 y 2 de la sección 3 son esta fórmula con matrices pequeñas.

### Ejemplo 7 (la transformación polar)

$\mathbf T(r,\theta)=(r\cos\theta,\ r\sin\theta)$:

$$
D\mathbf T=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix},\qquad\det D\mathbf T=r .
$$

Ese determinante dice cuánto estira áreas la transformación: un rectangulito $dr\,d\theta$ se
convierte en un pedazo de área $r\,dr\,d\theta$. Es el origen del $r$ en $dA=r\,dr\,d\theta$
([U04](u04-integrales-dobles.ipynb)) y del jacobiano en el cambio de variables
([U05](u05-triples-cambio-variables.ipynb)).

## 5. Derivación implícita · Para profundizar

Si $F(x,y)=0$ define $y$ como función de $x$, derivar con la regla de la cadena da
$F_x+F_y\frac{dy}{dx}=0$:

$$
\frac{dy}{dx}=-\frac{F_x}{F_y},\qquad\text{y si }F(x,y,z)=0:\quad\frac{\partial z}{\partial x}=-\frac{F_x}{F_z},\quad\frac{\partial z}{\partial y}=-\frac{F_y}{F_z}
$$

(siempre que el denominador no sea 0; esa es la condición del **teorema de la función
implícita**). La "regla cíclica" del gas ideal ([U01](u01-derivadas-parciales.ipynb),
ejercicio 10) sale de aquí para cualquier ecuación de estado $F(P,V,T)=0$.

> **Conexión con otras materias.** El gradiente y las curvas de nivel son la base del [kit K3 de E&M](../em/kit3-integral-linea.ipynb) (campo y potencial), y la regla de la cadena con $u=x-vt$ es la que prueba que cualquier $f(x-vt)$ resuelve la ecuación de onda en la [U07 de Oscilaciones](../oscilaciones/u07-limite-continuo.ipynb).

## Ejercicios

**1 ★.** Gradiente de (a) $f=xe^y+\cos(xy)$; (b) $g=x^2+y^2+z^2$; (c) $h=\ln r$ con $r=\sqrt{x^2+y^2}$.

<details>
<summary>Solución completa</summary>

(a) $\left(e^y-y\sin(xy),\ xe^y-x\sin(xy)\right)$. (b) $(2x,2y,2z)=2\mathbf r$.
(c) $\left(\frac{x}{r^2},\frac{y}{r^2}\right)=\frac{\hat{\mathbf r}}{r}$.

</details>

**2 ★.** Derivada direccional de $f=x^2-y^2$ en $(1,1)$ en la dirección que va hacia el punto $(2,3)$.

<details>
<summary>Solución completa</summary>

Dirección $(1,2)$, unitario $\frac{(1,2)}{\sqrt5}$. $\nabla f(1,1)=(2,-2)$: $D_{\mathbf u}f=\frac{2-4}{\sqrt5}=-\frac{2}{\sqrt5}\approx-0.894$.

</details>

**3 ★ · opcional** *(salta si el 2 te salió sin dudar).* Derivada direccional de $f=xyz$ en $(1,2,3)$ en
la dirección de $(1,1,1)$.

<details>
<summary>Solución completa</summary>

$\nabla f=(yz,xz,xy)=(6,3,2)$, $\mathbf u=\frac{(1,1,1)}{\sqrt3}$: $D_{\mathbf u}f=\frac{11}{\sqrt3}\approx6.35$.

</details>

**4 ★★.** La altura de un cerro es $h=1000-0.001x^2-0.002y^2$ (metros, con $x$ al este e $y$ al
norte). Estás en $(300,200)$. (a) ¿En qué dirección subes más rápido y con qué pendiente?
(b) Si sueltas una pelota, ¿hacia dónde empieza a rodar? (c) ¿En qué direcciones caminas sin
subir ni bajar?

<details>
<summary>Solución completa</summary>

$\nabla h=(-0.002x,-0.004y)=(-0.6,-0.8)$, con $|\nabla h|=1$.
(a) Hacia $(-0.6,-0.8)$ (suroeste, hacia la cima en el origen), con pendiente 1 (45°).
(b) Hacia $-\nabla h=(0.6,0.8)$. (c) Perpendicular al gradiente: $\pm(0.8,-0.6)$.

</details>

**5 ★★.** Plano tangente a la superficie $xy+yz+zx=11$ en $(1,2,3)$.

<details>
<summary>Solución completa</summary>

$\nabla F=(y+z,\,x+z,\,x+y)=(5,4,3)$: $5(x-1)+4(y-2)+3(z-3)=0$, o sea $5x+4y+3z=22$.

</details>

**6 ★★.** Cerca del centro de cuatro cargas dispuestas en cuadrado, el potencial es
$V=V_0(x^2-y^2)$. Calcula $\mathbf E=-\nabla V$ y describe las equipotenciales y las líneas de campo.

<details>
<summary>Solución completa</summary>

$\mathbf E=-2V_0(x,-y)$. Equipotenciales: hipérbolas $x^2-y^2=c$. El campo es perpendicular a
ellas; sus líneas son las hipérbolas $xy=c$. En el origen $\mathbf E=0$, pero es un punto de silla
del potencial.

</details>

**7 ★★.** $z=x^2y$ con $x=\cos t$, $y=\sin t$. Calcula $\frac{dz}{dt}$ con la regla de la cadena y
compruébalo sustituyendo antes de derivar.

<details>
<summary>Solución completa</summary>

$2xy(-\sin t)+x^2\cos t=-2\cos t\sin^2t+\cos^3t$. Directo: $z=\cos^2t\sin t$,
$z'=-2\cos t\sin^2t+\cos^3t$ ✓.

</details>

**8 ★★.** $z=e^x\sin y$ con $x=st^2$, $y=s^2t$. Calcula $\frac{\partial z}{\partial s}$ y $\frac{\partial z}{\partial t}$.

<details>
<summary>Pista 1</summary>

Árbol: $z\to x,y$; $x\to s,t$; $y\to s,t$. Para $s$ hay dos caminos: $z\to x\to s$ y $z\to y\to s$.

</details>

<details>
<summary>Solución completa</summary>

$z_s=e^x\sin y\cdot t^2+e^x\cos y\cdot2st$, $z_t=e^x\sin y\cdot2st+e^x\cos y\cdot s^2$, con
$x=st^2$, $y=s^2t$.

</details>

**9 ★★.** Un globo se mueve con velocidad $(30,40)$ km/h por una región donde la temperatura no
cambia con el tiempo y vale $T=20+0.5x-0.2y$ (°C, con $x,y$ en km). ¿Qué ritmo de cambio marca
su termómetro?

<details>
<summary>Solución completa</summary>

$\frac{dT}{dt}=\nabla T\cdot\mathbf v=(0.5)(30)+(-0.2)(40)=7$ °C/h.

</details>

**10 ★★.** Matriz jacobiana de $\mathbf F(x,y)=(x^2-y^2,\ 2xy)$ en $(1,1)$ y su determinante. Usa la
aproximación lineal para estimar $\mathbf F(1.1,\,0.9)$.

<details>
<summary>Solución completa</summary>

$D\mathbf F=\begin{pmatrix}2x&-2y\\2y&2x\end{pmatrix}=\begin{pmatrix}2&-2\\2&2\end{pmatrix}$, $\det=8$.
$\mathbf F(1.1,0.9)\approx(0,2)+D\mathbf F\,(0.1,-0.1)=(0,2)+(0.4,0)=(0.4,2)$. Exacto: $(0.40,1.98)$.
(Es $z\mapsto z^2$ en complejos: el determinante $4|z|^2$ dice que amplía áreas por 8 cerca de
$1+i$.)

</details>

**11 ★★★.** Demuestra que $f_x^2+f_y^2=f_r^2+\frac1{r^2}f_\theta^2$ (la norma del gradiente en polares).

<details>
<summary>Pista 1</summary>

Usa el ejemplo 5 y calcula $f_r^2+\frac{1}{r^2}f_\theta^2$; los términos cruzados se cancelan.

</details>

<details>
<summary>Solución completa</summary>

$f_r^2=f_x^2\cos^2\theta+2f_xf_y\sin\theta\cos\theta+f_y^2\sin^2\theta$ y
$\frac{1}{r^2}f_\theta^2=f_x^2\sin^2\theta-2f_xf_y\sin\theta\cos\theta+f_y^2\cos^2\theta$. Suman
$f_x^2+f_y^2$. Por eso en polares $\nabla f=f_r\hat{\mathbf r}+\frac1rf_\theta\hat{\boldsymbol\theta}$.

</details>

**12 ★★★.** **Dipolo.** El potencial de un dipolo $p$ en el origen, orientado según $z$, es
$V=\frac{kpz}{r^3}$. Calcula $E_z$ y $E_x$, y evalúa $\mathbf E$ sobre el eje $z$.

<details>
<summary>Pista 1</summary>

$\frac{\partial}{\partial z}r^{-3}=-3r^{-4}\frac zr=-\frac{3z}{r^5}$.

</details>

<details>
<summary>Solución completa</summary>

$E_z=-\frac{\partial V}{\partial z}=-kp\left(\frac1{r^3}-\frac{3z^2}{r^5}\right)=kp\frac{3z^2-r^2}{r^5}$,
$E_x=-\frac{\partial V}{\partial x}=\frac{3kpxz}{r^5}$. Sobre el eje ($x=y=0$, $r=|z|$):
$\mathbf E=\frac{2kp}{|z|^3}\mathbf k$.

</details>

**13 ★★ · para profundizar.** Si $x^2+y^2+z^2=3$, calcula $\frac{\partial z}{\partial x}$ en $(1,1,1)$ sin despejar $z$.

<details>
<summary>Solución completa</summary>

$\frac{\partial z}{\partial x}=-\frac{F_x}{F_z}=-\frac{2x}{2z}=-1$.

</details>

## Errores comunes

- **Usar un vector no unitario** en $D_{\mathbf u}f=\nabla f\cdot\mathbf u$. Si la dirección viene
  dada por $\mathbf v$, usa $\frac{\mathbf v}{|\mathbf v|}$.
- **Confundir el gradiente de $f(x,y)$ con un vector en el espacio.** $\nabla f$ vive en el plano
  $xy$ (apunta en el mapa), no sobre la superficie.
- **Olvidar caminos en el árbol** de la regla de la cadena: hay que sumar **todos** los caminos
  de la variable de arriba a la de abajo.
- **Signo de $\mathbf E=-\nabla V$:** el campo apunta hacia donde el potencial **baja**.

## Quiz

```{quiz} U02 · Gradiente y regla de la cadena
? $\nabla(x^2y)$ en $(1,3)$ es:
- [x] $(6,1)$
- [ ] $(2,1)$ :: $f_x=2xy$ vale $6$ en $(1,3)$.
- [ ] $(6,3)$ :: $f_y=x^2$ vale $1$ en $(1,3)$.
> $\nabla f=(2xy,\ x^2)$.

? Si $\nabla f(\mathbf a)=(3,4)$, ¿cuál es la mayor derivada direccional posible en $\mathbf a$?
= 5
> Es $|\nabla f|=\sqrt{9+16}$, en la dirección $\frac{(3,4)}{5}$.

? Con $\nabla f(\mathbf a)=(3,4)$, ¿cuánto vale $D_{\mathbf u}f(\mathbf a)$ para $\mathbf u=(0,1)$?
= 4
> $\nabla f\cdot\mathbf u=4$: es $f_y$.

? El gradiente de $f$ en un punto es, respecto a la curva de nivel que pasa por él:
- [x] perpendicular
- [ ] tangente :: A lo largo de la curva de nivel $f$ no cambia: la derivada direccional ahí es 0.
- [ ] depende de la función
> $D_{\mathbf u}f=0$ en la dirección tangente, y eso pasa cuando $\mathbf u\perp\nabla f$.

? $z=xy$ con $x=t$, $y=t^2$. ¿Cuánto vale $\frac{dz}{dt}$ en $t=1$?
= 3
> $y\cdot1+x\cdot2t=1+2=3$ (comprueba: $z=t^3$, $z'=3t^2$).

? La matriz jacobiana de $\mathbf F:\mathbb R^3\to\mathbb R^2$ es de tamaño:
- [x] $2\times3$
- [ ] $3\times2$ :: Una fila por cada componente de $\mathbf F$, una columna por cada variable.
- [ ] $3\times3$
> 2 componentes (filas) y 3 variables (columnas).
```

## Tarjetas de repaso

<details>
<summary>Derivada direccional</summary>

$D_{\mathbf u}f=\nabla f\cdot\mathbf u$ con $|\mathbf u|=1$.

</details>

<details>
<summary>Tres propiedades del gradiente</summary>

Apunta hacia el máximo crecimiento; $|\nabla f|$ es esa rapidez; es perpendicular a las curvas
(superficies) de nivel.

</details>

<details>
<summary>Plano tangente a F(x, y, z) = c</summary>

$\nabla F(P)\cdot(X-P)=0$.

</details>

<details>
<summary>Regla de la cadena</summary>

$\frac{dz}{dt}=\nabla f\cdot\mathbf r'(t)$; con árbol: suma sobre todos los caminos. Forma general:
$D(\mathbf F\circ\mathbf G)=D\mathbf F\,D\mathbf G$.

</details>

<details>
<summary>Física</summary>

$\mathbf F=-\nabla U$, $\mathbf E=-\nabla V$. Termómetro en movimiento: $\frac{dT}{dt}=\partial_tT+\mathbf v\cdot\nabla T$.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **derivadas parciales**, las
  secciones **"La regla de la cadena"** (con diagramas de árbol y derivación implícita) y
  **"Derivadas direccionales y el vector gradiente"** (con planos tangentes a superficies de nivel).
- **Marsden-Tromba**: en el capítulo de **diferenciación**, **propiedades de la derivada** (la
  regla de la cadena como producto de matrices) y **gradientes y derivadas direccionales**; el
  teorema de la función implícita aparece en el capítulo de derivadas de orden superior.
- **Apostol**, vol. 2: en el **cálculo diferencial de campos escalares y vectoriales**, la regla
  de la cadena, el gradiente y los conjuntos de nivel, la **matriz jacobiana** y las
  **funciones implícitas**.
- **Kleppner-Kolenkow**: en el capítulo de **energía**, la fuerza como menos el gradiente de la
  energía potencial, y el operador gradiente en coordenadas cartesianas.
