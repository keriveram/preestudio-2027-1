# U03 · Máximos, mínimos y multiplicadores de Lagrange

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U02](u02-gradiente-cadena.ipynb) y el
[repaso de sistemas y valores propios](../modulo0/repasos/sistemas-valores-propios.ipynb).
**Al terminar podrás:** encontrar y clasificar los puntos críticos de una función de dos
variables, hallar sus extremos absolutos en una región cerrada y acotada, y resolver problemas de
optimización con restricciones usando multiplicadores de Lagrange.

## La idea · 🟢 NÚCLEO

En la cima de una montaña el terreno es plano en todas las direcciones: $\nabla f=\mathbf 0$. Pero
el terreno también es plano en el fondo de un valle y en un **paso de montaña** (un punto de
silla), donde se sube en una dirección y se baja en otra. Para distinguirlos hay que mirar la
**curvatura**, es decir, las segundas derivadas. Ordenadas en una matriz, la **hessiana**, la
respuesta la dan sus valores propios: es álgebra lineal pura.

El segundo problema de la unidad es optimizar **con restricciones**: la caja de mayor volumen con
cierta cantidad de material, el punto de una superficie más cercano a otro, el camino más rápido
de la luz entre dos medios. La idea geométrica de Lagrange es que, en el óptimo, la curva de
nivel de la función es **tangente** a la restricción, así que sus gradientes son paralelos.

En física, los puntos críticos de la energía potencial son las **posiciones de equilibrio**: los
mínimos son estables, los máximos y las sillas no.

## 1. Puntos críticos · 🟢 NÚCLEO

Si $f$ tiene un máximo o mínimo **local** en un punto interior donde es diferenciable, ahí
$\nabla f=\mathbf 0$ (si no, habría una dirección para subir o bajar). Los puntos con $\nabla f=\mathbf 0$
o donde $\nabla f$ no existe se llaman **puntos críticos**. Ser crítico es necesario, no suficiente.

### Ejemplo 1

$f(x,y)=x^2+y^2-2x-6y+14$. $\nabla f=(2x-2,\ 2y-6)=\mathbf 0$ en $(1,3)$. Completando cuadrados,
$f=(x-1)^2+(y-3)^2+4\ge4$: es un mínimo (absoluto) con valor 4.

## 2. Criterio de la segunda derivada · 🟢 NÚCLEO

En un punto crítico $\mathbf a$, Taylor de segundo orden dice que

$$
f(\mathbf a+\mathbf h)\approx f(\mathbf a)+\frac12\,\mathbf h^{T}H\,\mathbf h,\qquad
H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}\quad\text{(la hessiana)}.
$$

$H$ es simétrica, así que tiene dos valores propios reales $\lambda_1,\lambda_2$ con vectores
propios perpendiculares: en esas dos direcciones la superficie se curva como
$\frac12\lambda_i t^2$. Por eso:

- $\lambda_1,\lambda_2>0$: sube en todas las direcciones → **mínimo local**;
- $\lambda_1,\lambda_2<0$: **máximo local**;
- signos opuestos: **punto de silla**.

Sin calcular valores propios: $D=\det H=f_{xx}f_{yy}-f_{xy}^2=\lambda_1\lambda_2$ y $f_{xx}$ tiene el
signo de los $\lambda$ cuando $D>0$.

| $D=f_{xx}f_{yy}-f_{xy}^2$ | $f_{xx}$ | Conclusión |
|---|---|---|
| $>0$ | $>0$ | mínimo local |
| $>0$ | $<0$ | máximo local |
| $<0$ | cualquiera | punto de silla |
| $=0$ | — | el criterio no decide |

### Ejemplo 2

$f(x,y)=x^3-3x+y^2$: $\nabla f=(3x^2-3,\ 2y)=\mathbf 0$ en $(\pm1,0)$. Con $f_{xx}=6x$, $f_{yy}=2$,
$f_{xy}=0$:

- en $(1,0)$: $D=12>0$, $f_{xx}=6>0$ → mínimo local, $f=-2$;
- en $(-1,0)$: $D=-12<0$ → punto de silla.

No hay mínimo absoluto: $f\to-\infty$ cuando $x\to-\infty$.

**Cuando $D=0$** hay que mirar de otra forma: $x^4+y^4$ (mínimo), $-x^4-y^4$ (máximo) y $x^4-y^4$
(silla) tienen las tres $D=0$ en el origen.

```{code-cell}
:tags: [hide-input]
g = np.linspace(-1.5, 1.5, 61)
X, Y = np.meshgrid(g, g)
casos = [("mínimo: x² + y²", X**2 + Y**2), ("máximo: −x² − y²", -X**2 - Y**2),
         ("silla: x² − y²", X**2 - Y**2)]
fig = plt.figure(figsize=(12, 3.8))
for i, (nombre, Z) in enumerate(casos):
    eje = fig.add_subplot(1, 3, i + 1, projection="3d")
    eje.plot_surface(X, Y, Z, cmap="viridis", linewidth=0, alpha=0.85)
    eje.contour(X, Y, Z, levels=10, zdir="z", offset=Z.min() - 0.5, cmap="viridis")
    eje.scatter([0], [0], [0], color="C3", s=40)
    eje.set_title(nombre); eje.set_xlabel("x"); eje.set_ylabel("y"); eje.set_zlabel("z")
    eje.set_zlim(Z.min() - 0.5, Z.max())
plt.tight_layout(); plt.show()
```

> 🔗 **Conexión con Oscilaciones y Ondas.** Cerca de un mínimo de la energía potencial
> $U(x_1,x_2)$, Taylor da $U\approx U_0+\frac12\mathbf x^TK\mathbf x$, donde $K$ es la hessiana de $U$:
> la **matriz de rigidez**. Que el equilibrio sea estable es que $K$ tenga valores propios
> positivos, y esos valores propios (con las masas) dan las frecuencias de los **modos normales**
> de la [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb).

## 3. Extremos absolutos en regiones cerradas y acotadas · 🟢 NÚCLEO

> **Teorema del valor extremo.** Una función continua en una región **cerrada y acotada**
> alcanza un máximo y un mínimo absolutos.

**Método:**

1. Evalúa $f$ en los puntos críticos del **interior**.
2. Busca los extremos de $f$ sobre la **frontera** (parametrizándola, y entonces es un problema
   de una variable, o con Lagrange).
3. Incluye las **esquinas** de la frontera.
4. El mayor de todos los valores es el máximo; el menor, el mínimo.

### Ejemplo 3

$f=x^2-xy+y^2-x-y$ en el cuadrado $[0,2]\times[0,2]$.

- *Interior:* $f_x=2x-y-1=0$ y $f_y=-x+2y-1=0$ dan $(1,1)$, con $f=-1$.
- *Lado $y=0$:* $f=x^2-x$, mínimo $-\frac14$ en $x=\frac12$. Por simetría, en $x=0$ igual.
- *Lado $x=2$:* $f=y^2-3y+2$, mínimo $-\frac14$ en $y=\frac32$. Por simetría, en $y=2$ igual.
- *Esquinas:* $f(0,0)=0$, $f(2,0)=f(0,2)=2$, $f(2,2)=0$.

Máximo absoluto $2$ en $(2,0)$ y $(0,2)$; mínimo absoluto $-1$ en $(1,1)$.

## 4. Multiplicadores de Lagrange · 🟢 NÚCLEO

Problema: extremos de $f(x,y)$ **sobre la curva** $g(x,y)=c$.

Camina por la restricción mirando las curvas de nivel de $f$. Mientras las **cruces**, $f$ sigue
subiendo o bajando. En un extremo, la curva de nivel de $f$ **toca** la restricción sin
cruzarla: son tangentes, y sus gradientes (perpendiculares a cada curva) son paralelos:

$$
\boxed{\;\nabla f=\lambda\,\nabla g,\qquad g(x,y)=c\;}
$$

Son tres ecuaciones (cuatro en 3D) para $x$, $y$, $\lambda$. Se resuelven, se evalúa $f$ en todas
las soluciones y se comparan. (Hay que revisar aparte los puntos donde $\nabla g=\mathbf 0$.)

### Ejemplo 4

Extremos de $f=xy$ sobre el círculo $x^2+y^2=8$:

$$
y=2\lambda x,\qquad x=2\lambda y,\qquad x^2+y^2=8 .
$$

Multiplicando las dos primeras, $xy=4\lambda^2xy$; si $xy\ne0$, $\lambda=\pm\frac12$ y $y=\pm x$, así que
$x^2=4$. Puntos: $(2,2)$ y $(-2,-2)$ con $f=4$ (máximos); $(2,-2)$ y $(-2,2)$ con $f=-4$ (mínimos).
(Los puntos con $xy=0$ dan $x=y=0$, que no está en el círculo.)

### Ejemplo 5 (la lata óptima)

¿Qué forma tiene una lata cilíndrica de volumen $V$ que usa la menor cantidad de lámina? Minimiza
$A=2\pi r^2+2\pi rh$ con $\pi r^2h=V$:

$$
(4\pi r+2\pi h,\ 2\pi r)=\lambda\,(2\pi rh,\ \pi r^2).
$$

De la segunda, $\lambda=\frac2r$; en la primera, $4\pi r+2\pi h=4\pi h$, o sea $h=2r$: **la altura
igual al diámetro**. (Las latas reales son más altas porque las tapas son más gruesas y el
corte de las láminas tiene otras restricciones.)

## Simulación: gradientes paralelos en el óptimo

La curva roja es la restricción $\frac{x^2}{4}+y^2=1$ y las curvas de colores son las de nivel de
$f$. Mueve el punto por la elipse con el parámetro $t$. Las flechas son $\nabla f$ (negra) y
$\nabla g$ (roja). A la derecha, el valor de $f$ a lo largo de la elipse: en sus máximos y
mínimos las dos flechas quedan alineadas (paralelas o antiparalelas) y la curva de nivel toca la
elipse sin cruzarla.

```{code-cell}
:tags: [hide-input]
OBJETIVOS = {
    "f = xy": (lambda x, y: x * y, lambda x, y: (y, x)),
    "f = x + 2y": (lambda x, y: x + 2 * y, lambda x, y: (np.ones_like(x), 2 * np.ones_like(x))),
}

def dibujar_lagrange(objetivo="f = xy", t=20):
    f, grad = OBJETIVOS[objetivo]
    g = np.linspace(-2.6, 2.6, 201)
    X, Y = np.meshgrid(g, g)
    tt = np.radians(np.arange(0, 361))
    xe, ye = 2 * np.cos(tt), np.sin(tt)
    a, b = 2 * np.cos(np.radians(t)), np.sin(np.radians(t))
    gf = np.array(grad(np.array(a), np.array(b)), dtype=float)
    gg = np.array([a / 2, 2 * b])
    cosang = gf @ gg / (np.linalg.norm(gf) * np.linalg.norm(gg))
    fig, (izq, der) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1.2, 1]})
    cs = izq.contour(X, Y, f(X, Y), levels=16, cmap="viridis", linewidths=1)
    izq.clabel(cs, fontsize=7, fmt="%.1f")
    izq.contour(X, Y, f(X, Y), levels=[float(f(a, b))], colors="k", linewidths=2, linestyles="--")
    izq.plot(xe, ye, color="C3", lw=2.5)
    for v, color in [(gf, "k"), (gg, "C3")]:
        v = 0.8 * v / np.linalg.norm(v)
        izq.annotate("", xy=(a + v[0], b + v[1]), xytext=(a, b),
                     arrowprops=dict(arrowstyle="-|>", color=color, lw=2))
    izq.plot(a, b, "ko")
    izq.set_aspect("equal"); izq.set_xlim(-2.6, 2.6); izq.set_ylim(-1.8, 1.8)
    izq.set_xlabel("x"); izq.set_ylabel("y")
    izq.set_title(f"cos(ángulo entre ∇f y ∇g) = {cosang:+.3f}", fontsize=10)
    der.plot(np.degrees(tt), f(xe, ye), "C0", lw=2)
    der.plot(t, f(a, b), "o", color="C3", ms=8)
    der.set_xlabel("t (grados): punto (2cos t, sin t)"); der.set_ylabel("f sobre la elipse")
    der.set_xticks(range(0, 361, 60))
    der.set_title(f"f = {float(f(a, b)):.3f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_lagrange()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_lagrange, objetivo=Dropdown(options=list(OBJETIVOS)),
         t=IntSlider(value=20, min=0, max=360, step=1));
```

## 5. Dos restricciones y el significado de λ · 🔵 PROFUNDIZACIÓN

Con dos restricciones $g=c_1$, $h=c_2$ (una curva en el espacio), el gradiente de $f$ tiene que
estar en el plano de $\nabla g$ y $\nabla h$:

$$
\nabla f=\lambda\nabla g+\mu\nabla h,\qquad g=c_1,\quad h=c_2 .
$$

**Qué significa λ.** Si $f^*(c)$ es el valor óptimo con la restricción $g=c$, entonces
$\lambda=\frac{df^*}{dc}$: el multiplicador dice cuánto mejora el óptimo si se afloja la
restricción. En el ejemplo 4, $f^*(c)=\frac c2$ y $\lambda=\frac12$ ✓. En mecánica, $\lambda\nabla g$
es la **fuerza de ligadura** (la normal que mantiene una cuenta sobre un alambre), y en física
estadística el inverso de la temperatura aparece como el multiplicador de la restricción de
energía.

## Ejercicios

**1 ★.** Encuentra y clasifica los puntos críticos de $f=x^2+xy+y^2-3y$.

<details>
<summary>Solución completa</summary>

$2x+y=0$ y $x+2y-3=0$: $(-1,2)$. $D=2\cdot2-1=3>0$, $f_{xx}=2>0$: mínimo local, $f=-3$.

</details>

**2 ★★.** Puntos críticos de $f=x^3+y^3-3xy$ y su clasificación.

<details>
<summary>Pista 1</summary>

$x^2=y$ y $y^2=x$, así que $x^4=x$.

</details>

<details>
<summary>Solución completa</summary>

$(0,0)$ y $(1,1)$. $f_{xx}=6x$, $f_{yy}=6y$, $f_{xy}=-3$. En $(0,0)$: $D=-9$, silla. En
$(1,1)$: $D=27>0$, $f_{xx}>0$, mínimo local con $f=-1$.

</details>

**3 ★ ⏭️** *(salta si el 1 te salió sin dudar).* Clasifica el punto crítico de $f=xy-x^2-y^2$.

<details>
<summary>Solución completa</summary>

$(0,0)$; $f_{xx}=f_{yy}=-2$, $f_{xy}=1$: $D=3>0$, $f_{xx}<0$: máximo local.

</details>

**4 ★★.** Puntos críticos de $f=x^4+y^4-4xy+1$.

<details>
<summary>Solución completa</summary>

$x^3=y$, $y^3=x$ ⇒ $x^9=x$: $(0,0)$, $(1,1)$, $(-1,-1)$. $f_{xx}=12x^2$, $f_{yy}=12y^2$,
$f_{xy}=-4$. En el origen $D=-16$ (silla); en $(1,1)$ y $(-1,-1)$, $D=128>0$ y $f_{xx}>0$: mínimos con
$f=-1$.

</details>

**5 ★★.** Extremos absolutos de $f=x^2+y^2-2x$ en el disco $x^2+y^2\le4$.

<details>
<summary>Pista 1</summary>

En la frontera, $x^2+y^2=4$, así que $f=4-2x$ con $-2\le x\le2$.

</details>

<details>
<summary>Solución completa</summary>

Interior: $(1,0)$ con $f=-1$. Frontera: $4-2x$ va de $0$ (en $x=2$) a $8$ (en $x=-2$). Máximo
$8$ en $(-2,0)$; mínimo $-1$ en $(1,0)$.

</details>

**6 ★★.** Con Lagrange: extremos de $f=x+2y$ sobre $x^2+y^2=5$.

<details>
<summary>Solución completa</summary>

$1=2\lambda x$, $2=2\lambda y$ ⇒ $y=2x$ ⇒ $5x^2=5$: $(1,2)$ con $f=5$ (máximo) y $(-1,-2)$ con
$f=-5$ (mínimo).

</details>

**7 ★★.** El punto del plano $x+2y+2z=9$ más cercano al origen y su distancia.

<details>
<summary>Pista 1</summary>

Minimiza el cuadrado de la distancia, $x^2+y^2+z^2$: es más fácil y tiene el mismo mínimo.

</details>

<details>
<summary>Solución completa</summary>

$(2x,2y,2z)=\lambda(1,2,2)$ ⇒ el punto es múltiplo de $(1,2,2)$: $(t,2t,2t)$ con $9t=9$. Punto
$(1,2,2)$, distancia 3 (coincide con la fórmula $\frac{|9|}{\sqrt{1+4+4}}$).

</details>

**8 ★★.** Una caja rectangular cerrada debe tener área total $S$. Demuestra que la de mayor
volumen es un cubo.

<details>
<summary>Solución completa</summary>

$\nabla(xyz)=\lambda\nabla(2xy+2yz+2zx)$: $yz=2\lambda(y+z)$, $xz=2\lambda(x+z)$, $xy=2\lambda(x+y)$.
Restando la primera multiplicada por $x$ de la segunda multiplicada por $y$: $2\lambda z(x-y)=0$,
así que $x=y$; igual $y=z$. Cubo de lado $\sqrt{S/6}$.

</details>

**9 ★★★.** **Ley de Snell.** La luz va de $A=(0,a)$ (medio 1, velocidad $v_1$) a $B=(d,-b)$
(medio 2, velocidad $v_2$), cruzando la frontera $y=0$. Si recorre $x_1$ horizontalmente arriba y
$x_2$ abajo, con $x_1+x_2=d$, el tiempo es $t=\frac{\sqrt{a^2+x_1^2}}{v_1}+\frac{\sqrt{b^2+x_2^2}}{v_2}$.
Minimízalo con Lagrange (principio de Fermat).

<details>
<summary>Pista 1</summary>

$\nabla t=\lambda(1,1)$. Fíjate en que $\frac{x_1}{\sqrt{a^2+x_1^2}}=\sin\theta_1$, el seno del ángulo con la normal.

</details>

<details>
<summary>Solución completa</summary>

$\frac{x_1}{v_1\sqrt{a^2+x_1^2}}=\lambda=\frac{x_2}{v_2\sqrt{b^2+x_2^2}}$, es decir,
$\frac{\sin\theta_1}{v_1}=\frac{\sin\theta_2}{v_2}$. Con $v=\frac cn$: $n_1\sin\theta_1=n_2\sin\theta_2$.
La refracción de ondas aparecerá otra vez en Oscilaciones y Ondas.

</details>

**10 ★★★.** **Mínimos cuadrados.** Ajusta la recta $y=mx+b$ a los datos $(0,1)$, $(1,3)$,
$(2,4)$, $(3,6)$ minimizando $S(m,b)=\sum_i(y_i-mx_i-b)^2$.

<details>
<summary>Pista 1</summary>

$S_m=-2\sum x_i(y_i-mx_i-b)=0$ y $S_b=-2\sum(y_i-mx_i-b)=0$. Calcula $\sum x_i=6$,
$\sum y_i=14$, $\sum x_i^2=14$, $\sum x_iy_i=29$.

</details>

<details>
<summary>Solución completa</summary>

$14m+6b=29$ y $6m+4b=14$: $m=1.6$, $b=1.1$. La hessiana es
$2\begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}$, con $D>0$: es un mínimo. Estas son las
"ecuaciones normales" de la regresión lineal de la
[U10 de Probabilidad](../probabilidad/u10-regresion.ipynb).

</details>

**11 ★★★ 🔵.** Valores máximo y mínimo de $z$ sobre la curva intersección del plano $x+y+z=1$
con el cilindro $x^2+y^2=1$.

<details>
<summary>Solución completa</summary>

$(0,0,1)=\lambda(1,1,1)+\mu(2x,2y,0)$: $\lambda=1$ y $1+2\mu x=1+2\mu y=0$, así que $x=y=\pm\frac1{\sqrt2}$.
$z=1-2x$: máximo $1+\sqrt2$ en $x=y=-\frac1{\sqrt2}$; mínimo $1-\sqrt2$ en $x=y=\frac1{\sqrt2}$.

</details>

**12 ★★ 🔵.** En el ejercicio 6, calcula $\lambda$ en el máximo y comprueba que
$\lambda\approx\frac{df^*}{dc}$ si la restricción es $x^2+y^2=c$.

<details>
<summary>Solución completa</summary>

$1=2\lambda x$ con $x=1$: $\lambda=\frac12$. El máximo de $x+2y$ en el círculo de radio $\sqrt c$ es
$\sqrt5\sqrt c$, y $\frac{d}{dc}\sqrt{5c}=\frac{\sqrt5}{2\sqrt c}=\frac12$ en $c=5$ ✓.

</details>

## Errores comunes

- **Concluir "mínimo" solo porque $\nabla f=\mathbf 0$.** Puede ser una silla: hay que usar el criterio.
- **Olvidar la frontera** (y las esquinas) al buscar extremos absolutos. Muchas veces el máximo
  está ahí.
- **Dividir entre una variable que puede ser 0** al resolver el sistema de Lagrange: perderás
  soluciones. Mejor factorizar.
- **Leer $D=0$ como "silla".** $D=0$ significa que el criterio no decide.

## Quiz

```{quiz} U03 · Extremos y Lagrange
? En un punto crítico, $f_{xx}=2$, $f_{yy}=3$ y $f_{xy}=1$. El punto es:
- [x] un mínimo local
- [ ] un máximo local :: $f_{xx}>0$: la superficie se curva hacia arriba.
- [ ] un punto de silla :: $D=2\cdot3-1=5>0$.
> $D=5>0$ y $f_{xx}>0$.

? Si $D=f_{xx}f_{yy}-f_{xy}^2<0$ en un punto crítico, es:
- [x] un punto de silla
- [ ] un máximo
- [ ] un mínimo
> $D=\lambda_1\lambda_2<0$: los valores propios de la hessiana tienen signos opuestos.

? Los valores propios de la hessiana en un punto crítico son $3$ y $-1$. El punto es:
- [x] un punto de silla
- [ ] un mínimo :: Para un mínimo los dos deben ser positivos.
- [ ] no se puede saber
> Sube en una dirección propia y baja en la otra.

? La condición de Lagrange para extremos de $f$ sobre $g=c$ es:
- [x] $\nabla f=\lambda\nabla g$
- [ ] $\nabla f=\mathbf 0$ :: Eso es para extremos sin restricción.
- [ ] $\nabla f\cdot\nabla g=0$ :: Los gradientes son paralelos, no perpendiculares.
> En el óptimo la curva de nivel de $f$ es tangente a la restricción.

? Máximo de $xy$ con $x+y=10$:
= 25
> $(y,x)=\lambda(1,1)$ ⇒ $x=y=5$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Puntos críticos</summary>

$\nabla f=\mathbf 0$ (o no existe). Necesario para un extremo local interior, no suficiente.

</details>

<details>
<summary>🃏 Criterio de la segunda derivada</summary>

$D=f_{xx}f_{yy}-f_{xy}^2$. $D>0$: mínimo si $f_{xx}>0$, máximo si $f_{xx}<0$. $D<0$: silla. $D=0$: no decide.

</details>

<details>
<summary>🃏 Hessiana y valores propios</summary>

$f\approx f(\mathbf a)+\frac12\mathbf h^TH\mathbf h$. Valores propios de $H$ positivos: mínimo; negativos:
máximo; mezclados: silla.

</details>

<details>
<summary>🃏 Extremos absolutos</summary>

Región cerrada y acotada: críticos interiores + extremos en la frontera + esquinas; comparar.

</details>

<details>
<summary>🃏 Lagrange</summary>

$\nabla f=\lambda\nabla g$, $g=c$. Gradientes paralelos = curva de nivel tangente a la restricción.
$\lambda=\frac{df^*}{dc}$.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **derivadas parciales**, las
  secciones **"Valores máximos y mínimos"** (criterio de la segunda derivada y valores extremos
  absolutos, con el método de mínimos cuadrados como ejercicio) y **"Multiplicadores de
  Lagrange"** (incluidas dos restricciones).
- **Marsden-Tromba**: en el capítulo de **derivadas de orden superior; máximos y mínimos**, el
  **teorema de Taylor** en varias variables, los **extremos** con la forma cuadrática de la
  hessiana, los **extremos restringidos y multiplicadores de Lagrange** (con su interpretación y
  aplicaciones a la física y la economía).
- **Apostol**, vol. 2: en el cálculo diferencial de campos escalares, **máximos, mínimos y puntos
  de ensilladura**, el criterio con la **matriz hessiana** y sus valores propios, y **extremos
  condicionados con multiplicadores de Lagrange**.
- **Kleppner-Kolenkow**: en el capítulo de **energía**, la **estabilidad del equilibrio** a partir
  de la forma de la energía potencial.
