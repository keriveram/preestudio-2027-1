# U05 · Integrales triples y cambio de variables

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U04](u04-integrales-dobles.ipynb) y la matriz
jacobiana de la [U02](u02-gradiente-cadena.ipynb).
**Al terminar podrás:** plantear integrales triples sobre sólidos generales, usar coordenadas
cilíndricas y esféricas con sus elementos de volumen, y hacer cambios de variables generales con
el jacobiano. Con eso calcularás volúmenes, masas, cargas y momentos de inercia de cuerpos con
simetría.

## La idea · Esencial

Una integral triple suma una densidad sobre pedacitos de **volumen**:
$\iiint_Ef\,dV\approx\sum f\,\Delta V$. Con $f=1$ da el volumen; con la densidad de masa da la
masa; con la densidad de carga $\rho(x,y,z)$ (C/m³) da la carga total, que es exactamente lo que
pide la ley de Gauss.

Se calcula igual que la doble: rebanando, ahora con tres integrales anidadas. Lo nuevo es la
importancia de **elegir bien las coordenadas**. Un cable tiene simetría alrededor de un eje
(coordenadas **cilíndricas**); una estrella, un átomo o una carga puntual tienen simetría
alrededor de un punto (coordenadas **esféricas**). En cada sistema el pedacito de volumen tiene
otra forma, y su tamaño lo da el **jacobiano**: el determinante que mide cuánto estira volúmenes
un cambio de coordenadas.

## 1. Integrales triples · Esencial

En una caja $[a,b]\times[c,d]\times[p,q]$, Fubini permite integrar en cualquiera de los seis
órdenes. Para un sólido $E$ que está entre dos superficies $z=u_1(x,y)$ y $z=u_2(x,y)$ sobre una
región $D$ del plano (su "sombra"):

$$
\iiint_Ef\,dV=\iint_D\left(\int_{u_1(x,y)}^{u_2(x,y)}f\,dz\right)dA .
$$

La receta: integra primero en $z$ "del piso al techo" y luego haz una integral doble sobre la
sombra, como en la U04.

### Ejemplo 1 (tetraedro)

$E$: $x,y,z\ge0$ y $x+y+z\le1$. Techo $z=1-x-y$, sombra el triángulo $x,y\ge0$, $x+y\le1$:

$$
V=\int_0^1\int_0^{1-x}\int_0^{1-x-y}dz\,dy\,dx=\int_0^1\int_0^{1-x}(1-x-y)\,dy\,dx=\int_0^1\frac{(1-x)^2}{2}\,dx=\frac16 .
$$

## 2. Coordenadas cilíndricas · Esencial

Son polares en el plano $xy$ más la altura $z$:

$$
x=r\cos\theta,\quad y=r\sin\theta,\quad z=z;\qquad dV=r\,dr\,d\theta\,dz .
$$

El pedacito es un "rectángulo polar" de área $r\,dr\,d\theta$ con espesor $dz$.

### Ejemplo 2 (cilindro no homogéneo)

Un cilindro de radio $R$ y altura $h$ tiene densidad $\delta=\delta_0\left(1+\frac rR\right)$ (más
denso en el borde). Su masa:

$$
M=\int_0^h\int_0^{2\pi}\int_0^R\delta_0\left(1+\frac rR\right)r\,dr\,d\theta\,dz=2\pi h\,\delta_0\left(\frac{R^2}2+\frac{R^2}3\right)=\frac53\pi\delta_0R^2h .
$$

## 3. Coordenadas esféricas · Esencial

Un punto se ubica por su distancia $\rho$ al origen, el ángulo $\phi$ que forma con el eje $z$
(de $0$ a $\pi$) y el ángulo $\theta$ de su sombra en el plano $xy$ (de $0$ a $2\pi$):

$$
x=\rho\sin\phi\cos\theta,\quad y=\rho\sin\phi\sin\theta,\quad z=\rho\cos\phi;\qquad
dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta .
$$

El pedacito es casi una caja de lados $d\rho$ (radial), $\rho\,d\phi$ (por un meridiano) y
$\rho\sin\phi\,d\theta$ (por un paralelo, cuyo radio es $\rho\sin\phi$).

**Cuidado con la notación.** Los libros de matemáticas y los de física usan los nombres al revés:

| | Stewart, Marsden-Tromba (este curso) | Física (Purcell, Griffiths; E&M y Oscilaciones) |
|---|---|---|
| distancia al origen | $\rho$ | $r$ |
| ángulo con el eje $z$ (polar) | $\phi$ | $\theta$ |
| ángulo en el plano $xy$ (azimutal) | $\theta$ | $\phi$ |
| elemento de volumen | $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ | $r^2\sin\theta\,dr\,d\theta\,d\phi$ |

En los dos casos el seno es **del ángulo polar** (el que se mide desde el eje $z$). Aquí, para
no chocar con la $\rho$ de la coordenada, la densidad se llama $\delta$.

### Ejemplo 3 (volumen de la esfera)

$$
V=\int_0^{2\pi}\int_0^{\pi}\int_0^R\rho^2\sin\phi\,d\rho\,d\phi\,d\theta=\frac{R^3}{3}\cdot2\cdot2\pi=\frac43\pi R^3 .
$$

**Atajo para funciones radiales.** Si $f$ solo depende de $\rho$, las integrales angulares dan
$4\pi$ y queda $\iiint f\,dV=\int_0^R f(\rho)\,4\pi\rho^2\,d\rho$: se suman cascarones esféricos de
área $4\pi\rho^2$ y espesor $d\rho$.

### Ejemplo 4 (esfera cargada no uniforme)

Una esfera de radio $R$ tiene densidad de carga $\rho_q=\rho_0\left(1-\frac{r}{R}\right)$ (máxima en el
centro, cero en la superficie). Su carga total es

$$
Q=\int_0^R\rho_0\left(1-\frac rR\right)4\pi r^2\,dr=4\pi\rho_0\left(\frac{R^3}{3}-\frac{R^3}{4}\right)=\frac{\pi\rho_0R^3}{3}.
$$

> **Conexión con Electricidad y Magnetismo.** La ley de Gauss pide la carga encerrada,
> $Q_{\text{enc}}=\iiint\rho\,dV$. Con simetría esférica o cilíndrica, la integral triple se reduce
> a una sola integral en el radio con $4\pi r^2\,dr$ o $2\pi rL\,dr$. Es el cálculo central de la
> [U02 de E&M](../em/u02-gauss.ipynb).

## 4. Cambio de variables y el jacobiano · Esencial

Si $(x,y)=\mathbf T(u,v)$, un rectangulito $du\times dv$ del plano $uv$ se transforma en un casi
paralelogramo de lados $\mathbf T_u\,du$ y $\mathbf T_v\,dv$. Su área es el valor absoluto de un
determinante (álgebra lineal: el determinante mide cuánto estira áreas una transformación lineal):

$$
dA=\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv,\qquad
\frac{\partial(x,y)}{\partial(u,v)}=\det\begin{pmatrix}x_u&x_v\\y_u&y_v\end{pmatrix},
$$

y

$$
\iint_Df(x,y)\,dA=\iint_S f\big(\mathbf T(u,v)\big)\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv .
$$

En tres variables es igual con un determinante $3\times3$. Las polares ($J=r$), las cilíndricas
($J=r$) y las esféricas ($J=\rho^2\sin\phi$) son casos particulares.

### Ejemplo 5 (área de una elipse)

$x=au$, $y=bv$ lleva el disco unitario $u^2+v^2\le1$ a la elipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}\le1$.
$J=\det\begin{pmatrix}a&0\\0&b\end{pmatrix}=ab$, así que el área es $ab\cdot\pi$.

### Ejemplo 6 (un cuadrado girado)

$\iint_D(x+y)^2\,dA$ sobre el cuadrado $|x|+|y|\le1$. Con $u=x+y$, $v=x-y$ el cuadrado se vuelve
$[-1,1]\times[-1,1]$. Despejando, $x=\frac{u+v}2$, $y=\frac{u-v}2$ y

$$
\frac{\partial(x,y)}{\partial(u,v)}=\det\begin{pmatrix}\frac12&\frac12\\\frac12&-\frac12\end{pmatrix}=-\frac12,
\qquad
\iint_D(x+y)^2\,dA=\int_{-1}^1\int_{-1}^1u^2\cdot\frac12\,du\,dv=\frac12\cdot\frac23\cdot2=\frac23 .
$$

**Truco útil:** si es más fácil calcular $\frac{\partial(u,v)}{\partial(x,y)}$, el jacobiano que se
necesita es su inverso: $\frac{\partial(x,y)}{\partial(u,v)}=1\Big/\frac{\partial(u,v)}{\partial(x,y)}$.

## Simulación: cómo se deforma un cuadrito

A la izquierda, una cuadrícula en el plano $(u,v)$ con un cuadrito resaltado. A la derecha, su
imagen por la transformación. El título compara el área de la imagen (medida con el polígono) con
la predicción $|J|\,\Delta u\,\Delta v$. Con la cuadrícula fina coinciden; con la gruesa se nota que
$|J|$ es una aproximación local. En polares, los cuadritos cerca de $r=0$ se encogen: ese es el
$r$ de $dA=r\,dr\,d\theta$.

```{code-cell}
:tags: [hide-input]
TRANSFORMACIONES = {
    "polares: (r, θ) → (r cos θ, r sin θ)":
        (lambda u, v: (u * np.cos(v), u * np.sin(v)), lambda u, v: u, (0.1, 2.0), (0.0, np.pi / 2)),
    "lineal: (u, v) → (2u + v, u + v)":
        (lambda u, v: (2 * u + v, u + v), lambda u, v: 1.0, (0.0, 1.0), (0.0, 1.0)),
    "cuadrado complejo: (u, v) → (u² − v², 2uv)":
        (lambda u, v: (u**2 - v**2, 2 * u * v), lambda u, v: 4 * (u**2 + v**2), (0.0, 1.2), (0.0, 1.2)),
}

def dibujar_cambio(transformacion="polares: (r, θ) → (r cos θ, r sin θ)", n=8, i=6, j=3):
    T, J, (u0, u1), (v0, v1) = TRANSFORMACIONES[transformacion]
    i, j = min(i, n - 1), min(j, n - 1)
    du, dv = (u1 - u0) / n, (v1 - v0) / n
    fig, (izq, der) = plt.subplots(1, 2, figsize=(11, 4.8))
    s = np.linspace(0, 1, 60)
    for k in range(n + 1):
        uu, vv = u0 + k * du, v0 + k * dv
        izq.plot([uu, uu], [v0, v1], color="0.75", lw=0.8)
        izq.plot([u0, u1], [vv, vv], color="0.75", lw=0.8)
        der.plot(*T(np.full_like(s, uu), v0 + s * (v1 - v0)), color="0.75", lw=0.8)
        der.plot(*T(u0 + s * (u1 - u0), np.full_like(s, vv)), color="0.75", lw=0.8)
    ua, ub, va, vb = u0 + i * du, u0 + (i + 1) * du, v0 + j * dv, v0 + (j + 1) * dv
    bu = np.r_[ua + s * du, np.full_like(s, ub), ub - s * du, np.full_like(s, ua)]
    bv = np.r_[np.full_like(s, va), va + s * dv, np.full_like(s, vb), vb - s * dv]
    izq.fill(bu, bv, color="C1", alpha=0.8)
    x, y = T(bu, bv)
    der.fill(x, y, color="C1", alpha=0.8)
    area = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
    prediccion = abs(J(ua + du / 2, va + dv / 2)) * du * dv
    izq.set_xlabel("u"); izq.set_ylabel("v"); izq.set_title(f"cuadrito: Δu·Δv = {du * dv:.4f}")
    der.set_xlabel("x"); der.set_ylabel("y"); der.set_aspect("equal")
    der.set_title(f"área de la imagen = {area:.4f}   |J|·Δu·Δv = {prediccion:.4f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_cambio()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_cambio, transformacion=Dropdown(options=list(TRANSFORMACIONES)),
         n=IntSlider(value=8, min=2, max=24), i=IntSlider(value=6, min=0, max=23),
         j=IntSlider(value=3, min=0, max=23));
```

## 5. Transformaciones menos comunes · Para profundizar

El cambio de variables sirve para regiones limitadas por curvas "raras" si se escogen $u$ y $v$
constantes sobre esas curvas.

### Ejemplo 7

Área de la región del primer cuadrante entre las hipérbolas $xy=1$, $xy=2$ y las rectas $y=x$,
$y=2x$. Con $u=xy$ y $v=\frac yx$ la región es el cuadrado $1\le u\le2$, $1\le v\le2$, y

$$
\frac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}y&x\\-\frac{y}{x^2}&\frac1x\end{pmatrix}=\frac{2y}{x}=2v,
\qquad A=\int_1^2\int_1^2\frac{1}{2v}\,dv\,du=\frac{\ln2}{2}\approx0.347 .
$$

> **Conexión con Mecánica Analítica I.** Los momentos de inercia $I_{ij}=\int\rho\,(r^2\delta_{ij}-x_ix_j)\,dV$ se calculan con estas integrales triples en cilíndricas y esféricas ([U15 de Analítica](../analitica/u15-cuerpo-rigido.ipynb)).

## Ejercicios

**1 ★.** $\displaystyle\iiint_Bxyz\,dV$ con $B=[0,1]\times[0,2]\times[0,3]$.

<details>
<summary>Solución completa</summary>

Se separa: $\frac12\cdot2\cdot\frac92=\frac92$.

</details>

**2 ★★.** Para el tetraedro del ejemplo 1, calcula $\iiint_Ez\,dV$ y la altura $\bar z$ de su
centroide.

<details>
<summary>Solución completa</summary>

$\int_0^1\int_0^{1-x}\frac{(1-x-y)^2}2\,dy\,dx=\int_0^1\frac{(1-x)^3}{6}\,dx=\frac1{24}$; $\bar z=\frac{1/24}{1/6}=\frac14$.

</details>

**3 ★★.** Volumen del sólido dentro de la esfera $x^2+y^2+z^2\le4$ y del cilindro $x^2+y^2\le1$.

<details>
<summary>Pista 1</summary>

En cilíndricas, para cada $(r,\theta)$ con $r\le1$, $z$ va de $-\sqrt{4-r^2}$ a $\sqrt{4-r^2}$.

</details>

<details>
<summary>Solución completa</summary>

$\int_0^{2\pi}\int_0^12\sqrt{4-r^2}\,r\,dr\,d\theta=4\pi\left[-\frac13(4-r^2)^{3/2}\right]_0^1=\frac{4\pi}{3}\left(8-3\sqrt3\right)\approx11.74$.

</details>

**4 ★★.** Momento de inercia de un cilindro sólido uniforme (masa $M$, radio $R$, altura $h$)
respecto a su eje.

<details>
<summary>Solución completa</summary>

$\delta=\frac{M}{\pi R^2h}$: $I=\int_0^h\int_0^{2\pi}\int_0^Rr^2\,\delta\,r\,dr\,d\theta\,dz=\delta\,h\,2\pi\frac{R^4}4=\frac12MR^2$.

</details>

**5 ★ · opcional** *(salta si el 3 te salió bien).* Volumen de un cono circular recto de radio $R$ y altura
$h$ con cilíndricas.

<details>
<summary>Solución completa</summary>

Con el vértice abajo: $\frac{h}{R}r\le z\le h$. $V=\int_0^{2\pi}\int_0^R\left(h-\frac hRr\right)r\,dr\,d\theta=2\pi h\left(\frac{R^2}2-\frac{R^2}3\right)=\frac{\pi R^2h}{3}$.

</details>

**6 ★★.** Momento de inercia de una esfera sólida uniforme (masa $M$, radio $R$) respecto a un
diámetro.

<details>
<summary>Pista 1</summary>

La distancia al eje $z$ al cuadrado es $x^2+y^2=\rho^2\sin^2\phi$. Necesitarás
$\int_0^\pi\sin^3\phi\,d\phi=\frac43$.

</details>

<details>
<summary>Solución completa</summary>

$I=\delta\int_0^{2\pi}\int_0^\pi\int_0^R\rho^2\sin^2\phi\,\rho^2\sin\phi\,d\rho\,d\phi\,d\theta=\delta\cdot\frac{R^5}5\cdot\frac43\cdot2\pi$,
y con $\delta=\frac{3M}{4\pi R^3}$: $I=\frac25MR^2$.

</details>

**7 ★★.** Una esfera de radio $R$ tiene densidad de carga $\rho_q=kr^2$. ¿Cuál es su carga total?

<details>
<summary>Solución completa</summary>

$Q=\int_0^Rkr^2\cdot4\pi r^2\,dr=\frac{4\pi kR^5}{5}$.

</details>

**8 ★★★.** Una nube de carga tiene densidad $\rho_q=\rho_0e^{-r/a}$ en todo el espacio. Halla la
carga total y la fracción que está dentro de la esfera de radio $a$.

<details>
<summary>Pista 1</summary>

$\int_0^\infty r^2e^{-r/a}\,dr=2a^3$ (partes dos veces, o la función gamma). Para la esfera de radio
$a$ usa la primitiva $-a\,e^{-r/a}\left(r^2+2ar+2a^2\right)$.

</details>

<details>
<summary>Solución completa</summary>

$Q=4\pi\rho_0\cdot2a^3=8\pi\rho_0a^3$. Dentro de $r=a$: $4\pi\rho_0a^3\left(2-\frac5e\right)$, así que
la fracción es $1-\frac{5}{2e}\approx0.080$. Solo el 8 %: la mayor parte de la carga está lejos,
porque el volumen de los cascarones crece como $r^2$.

</details>

**9 ★★.** Calcula el jacobiano de las coordenadas esféricas y comprueba que es $\rho^2\sin\phi$.

<details>
<summary>Pista 1</summary>

Desarrolla el determinante de $\frac{\partial(x,y,z)}{\partial(\rho,\phi,\theta)}$ por la última fila,
$(\cos\phi,\ -\rho\sin\phi,\ 0)$.

</details>

<details>
<summary>Solución completa</summary>

Las columnas son $(\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi)$,
$(\rho\cos\phi\cos\theta,\rho\cos\phi\sin\theta,-\rho\sin\phi)$ y
$(-\rho\sin\phi\sin\theta,\rho\sin\phi\cos\theta,0)$. Por la última fila:
$\cos\phi\cdot\rho^2\sin\phi\cos\phi+\rho\sin\phi\cdot\rho\sin^2\phi=\rho^2\sin\phi(\cos^2\phi+\sin^2\phi)$.
(Con el orden $(\rho,\phi,\theta)$ sale positivo; con otro orden puede salir el signo contrario,
y por eso se usa el valor absoluto.)

</details>

**10 ★★.** Volumen del elipsoide $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}\le1$.

<details>
<summary>Solución completa</summary>

$x=au$, $y=bv$, $z=cw$ lo lleva a la bola unitaria con $J=abc$: $V=\frac43\pi abc$.

</details>

**11 ★★★.** $\displaystyle\iint_De^{(y-x)/(y+x)}\,dA$, donde $D$ es el triángulo de vértices
$(0,0)$, $(1,0)$, $(0,1)$.

<details>
<summary>Pista 1</summary>

$u=y-x$, $v=y+x$. El triángulo queda $0\le v\le1$, $-v\le u\le v$, y $|J|=\frac12$.

</details>

<details>
<summary>Solución completa</summary>

$\frac12\int_0^1\int_{-v}^ve^{u/v}\,du\,dv=\frac12\int_0^1v\left(e-e^{-1}\right)dv=\frac{e-e^{-1}}{4}\approx0.588$.

</details>

**12 ★★★ · para profundizar.** Área de la región del primer cuadrante limitada por $y=x^2$, $y=2x^2$, $x=y^2$ y
$x=3y^2$.

<details>
<summary>Pista 1</summary>

$u=\frac{y}{x^2}$ ($1\le u\le2$) y $v=\frac{x}{y^2}$ ($1\le v\le3$). Calcula $\frac{\partial(u,v)}{\partial(x,y)}$ y expresa
el resultado en $u$ y $v$ usando que $uv=\frac{1}{xy}$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}-\frac{2y}{x^3}&\frac1{x^2}\\\frac1{y^2}&-\frac{2x}{y^3}\end{pmatrix}=\frac{4}{x^2y^2}-\frac{1}{x^2y^2}=\frac{3}{x^2y^2}=3u^2v^2$.
Entonces $A=\int_1^2\int_1^3\frac{1}{3u^2v^2}\,dv\,du=\frac13\cdot\frac12\cdot\frac23=\frac19$.

</details>

## Errores comunes

- **Olvidar el jacobiano** ($r$ en cilíndricas, $\rho^2\sin\phi$ en esféricas). Sin él, el
  volumen de la esfera saldría $2\pi^2R$, que ni siquiera tiene unidades de volumen.
- **Mezclar convenciones de esféricas** entre el curso de matemáticas y E&M: el seno va siempre
  con el ángulo **polar**.
- **Rangos de los ángulos:** el polar va de $0$ a $\pi$, no hasta $2\pi$ (si no, cuentas la esfera
  dos veces).
- **Usar el jacobiano sin valor absoluto** o invertido: se necesita
  $\left|\frac{\partial(x,y)}{\partial(u,v)}\right|$, es decir, cómo cambian $x,y$ con $u,v$.

## Quiz

```{quiz} U05 · Triples y cambio de variables
? El elemento de volumen en coordenadas cilíndricas es:
- [x] $r\,dr\,d\theta\,dz$
- [ ] $dr\,d\theta\,dz$ :: Falta el $r$ del rectángulo polar.
- [ ] $r^2\,dr\,d\theta\,dz$
> Es el $dA=r\,dr\,d\theta$ de polares con espesor $dz$.

? En coordenadas esféricas (notación del curso), $dV$ es:
- [x] $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$
- [ ] $\rho^2\sin\theta\,d\rho\,d\phi\,d\theta$ :: El seno es del ángulo polar, que en esta notación es $\phi$.
- [ ] $\rho\,d\rho\,d\phi\,d\theta$
> Caja de lados $d\rho$, $\rho\,d\phi$ y $\rho\sin\phi\,d\theta$.

? Volumen de la bola de radio 1:
= 4*pi/3 ~ 1% | 4π/3 ≈ 4.189
> $\int_0^14\pi\rho^2\,d\rho$.

? ¿Cuánto vale el jacobiano $\frac{\partial(x,y)}{\partial(u,v)}$ de $x=2u$, $y=3v$?
= 6
> $\det\begin{pmatrix}2&0\\0&3\end{pmatrix}=6$: cada cuadrito se vuelve un rectángulo 6 veces más grande.

? Para la carga de un cable cuya densidad depende de la distancia al eje del cable, conviene usar:
- [x] coordenadas cilíndricas
- [ ] coordenadas esféricas :: Las esféricas sirven cuando la simetría es alrededor de un punto, no de una recta.
- [ ] coordenadas cartesianas
> La densidad solo depende de $r$, la distancia al eje.
```

## Tarjetas de repaso

<details>
<summary>Integral triple</summary>

Primero $z$ del piso al techo, luego una doble sobre la sombra. Con $f=1$: volumen.

</details>

<details>
<summary>Cilíndricas</summary>

$x=r\cos\theta$, $y=r\sin\theta$, $z$; $dV=r\,dr\,d\theta\,dz$. Para ejes de simetría (cables, tubos).

</details>

<details>
<summary>Esféricas</summary>

$x=\rho\sin\phi\cos\theta$, $y=\rho\sin\phi\sin\theta$, $z=\rho\cos\phi$; $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$.
Función radial: $\int f(\rho)4\pi\rho^2\,d\rho$. En física los nombres de los ángulos se intercambian.

</details>

<details>
<summary>Jacobiano</summary>

$dA=\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv$ (determinante de la matriz jacobiana). Si es
más fácil, $\frac{\partial(x,y)}{\partial(u,v)}=1\Big/\frac{\partial(u,v)}{\partial(x,y)}$.

</details>

<details>
<summary>Tres momentos de inercia</summary>

Disco o cilindro: $\frac12MR^2$. Esfera sólida: $\frac25MR^2$. Placa $a\times b$ (eje perpendicular por el
centro): $\frac{M(a^2+b^2)}{12}$.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **integrales múltiples**, las
  secciones **"Integrales triples"**, **"Integrales triples en coordenadas cilíndricas"**,
  **"Integrales triples en coordenadas esféricas"** y **"Cambio de variables en integrales
  múltiples"**.
- **Marsden-Tromba**: el capítulo sobre **la fórmula de cambio de variables y aplicaciones de la
  integración** (la geometría de las funciones de $\mathbb R^2$ en $\mathbb R^2$, el teorema de cambio
  de variables, coordenadas cilíndricas y esféricas, centros de masa y potencial gravitacional).
- **Apostol**, vol. 2: en el capítulo de **integrales múltiples**, la **fórmula de transformación
  de integrales dobles** (y su extensión a $n$ dimensiones) con el jacobiano.
- **Kleppner-Kolenkow**: en el capítulo de **cuerpo rígido**, el cálculo de momentos de inercia
  de cilindros y esferas.
