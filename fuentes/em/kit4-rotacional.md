# K4 · Kit justo a tiempo: rotacional y circulación

**Tiempo estimado:** 45 min · **Prerrequisitos:** la integral de línea del [kit K3](kit3-integral-linea.ipynb), la
divergencia del [kit K2](kit2-divergencia.ipynb) y el producto cruz
([mini-repaso de vectores](../modulo0/repasos/vectores.ipynb)).
**Al terminar podrás:** calcular la circulación de un campo alrededor de una curva cerrada, calcular el rotacional
e interpretarlo como "remolino por unidad de área", y usar el teorema de Stokes en su forma intuitiva.

Esta página es un **resumen para usar ya** en la [U08](u08-biot-savart-ampere.ipynb) (ley de Ampère). La versión completa
está en la [U07](../vectorial/u07-green.ipynb) (teorema de Green), la [U08](../vectorial/u08-divergencia-rotacional.ipynb) (rotacional) y la
[U10](../vectorial/u10-stokes-gauss.ipynb) (teorema de Stokes) de Cálculo Vectorial.

## La idea · 🟢 NÚCLEO

El campo eléctrico estático tiene **circulación cero**: el trabajo alrededor de cualquier camino cerrado es nulo
(K3). El campo magnético no: alrededor de un alambre con corriente, las líneas de $\mathbf B$ son círculos, y si uno
recorre uno de esos círculos, $\mathbf B$ apunta todo el tiempo a favor. La **circulación**

$$
\Gamma=\oint_C\mathbf B\cdot d\mathbf l
$$

mide cuánto "gira" el campo alrededor de la curva $C$. La ley de Ampère (U08) dirá que es $\mu_0$ por la corriente
que atraviesa la curva. Y, como con el flujo y la divergencia, si se encoge la curva alrededor de un punto y se
divide por el área que encierra, se obtiene una cantidad **local**: el **rotacional**.

$$
(\nabla\times\mathbf B)\cdot\hat{\mathbf n}\,(P)=\lim_{C\to P}\frac{\oint_C\mathbf B\cdot d\mathbf l}{\text{área encerrada por }C}.
$$

Imagina una ruedita de paletas puesta en el punto $P$, con el eje en la dirección $\hat{\mathbf n}$, en un río cuya velocidad
es el campo. Si la ruedita gira, el campo tiene rotacional en esa dirección. El rotacional es un **vector**: su
dirección es el eje en que la ruedita gira más rápido (regla de la mano derecha) y su magnitud, cuánto.

## 1. Cómo se calcula · 🟢 NÚCLEO

En cartesianas, con $\mathbf F=(F_x,F_y,F_z)$, se calcula como un determinante "formal":

$$
\nabla\times\mathbf F=\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\ \partial_x&\partial_y&\partial_z\\ F_x&F_y&F_z\end{vmatrix}
=\left(\partial_yF_z-\partial_zF_y,\ \ \partial_zF_x-\partial_xF_z,\ \ \partial_xF_y-\partial_yF_x\right).
$$

Para un campo en el plano, $\mathbf F=(F_x(x,y),F_y(x,y),0)$, solo queda la componente $z$: $\partial_xF_y-\partial_yF_x$ (el integrando del teorema
de Green).

### Ejemplo 1 (cuatro campos)

| Campo | Qué parece | $\nabla\times\mathbf F$ |
|---|---|---|
| $(-y,\ x,\ 0)$ | rotación rígida (un disco que gira) | $(0,0,2)$: gira en todas partes |
| $(y,\ 0,\ 0)$ | cizalla (un río más rápido en una orilla) | $(0,0,-1)$: ¡gira, aunque las líneas sean rectas! |
| $\frac{(-y,\ x,\ 0)}{x^2+y^2}$ | remolino que se debilita como $1/s$ | $\mathbf 0$ fuera del eje: las líneas son círculos, pero no gira |
| $(x,\ y,\ z)$ | radial (fuente) | $\mathbf 0$ |

Los casos 2 y 3 son las dos sorpresas: **"las líneas son círculos" no es lo mismo que "tiene rotacional"**. En el
remolino $1/s$, una ruedita puesta fuera del eje recibe más empuje del lado cercano al centro (que va en un
sentido) y menos del lado lejano, y las dos cosas se cancelan exactamente: la ruedita viaja en círculo **sin
girar sobre sí misma**. Ese es justamente el campo magnético de un alambre recto (U08): rotacional cero en todas
partes **menos en el alambre**, donde está la corriente.

## 2. El teorema de Stokes, sin demostración · 🟢 NÚCLEO

Si se parte una superficie $S$ en muchas celdas pequeñas y se suma la circulación de cada una, los lados
interiores se recorren dos veces en sentidos opuestos y se cancelan. Solo sobrevive el borde. Como la circulación
de cada celda es (rotacional)·(área), sale

$$
\boxed{\ \oint_{C}\mathbf F\cdot d\mathbf l=\iint_S(\nabla\times\mathbf F)\cdot d\mathbf a\ }
$$

para **cualquier** superficie $S$ cuyo borde sea $C$ (con la orientación de la mano derecha: los dedos siguen a $C$ y el
pulgar señala $d\mathbf a$). Es el primo del teorema de la divergencia (K2): allí, flujo por una superficie cerrada =
integral de la divergencia en el volumen; aquí, circulación por una curva cerrada = flujo del rotacional por la
superficie.

**Dos consecuencias que se usan en E&M:**

- Si $\nabla\times\mathbf F=\mathbf 0$ en una región sin agujeros, la circulación es cero en cualquier curva y $\mathbf F$ es conservativo
  ($\mathbf F=-\nabla V$). Así se ve que $\nabla\times\mathbf E=\mathbf 0$ en electrostática.
- La ley de Ampère en forma integral ($\oint\mathbf B\cdot d\mathbf l=\mu_0I$) y en forma diferencial ($\nabla\times\mathbf B=\mu_0\mathbf J$) son la misma
  cosa, por Stokes, porque $I=\iint\mathbf J\cdot d\mathbf a$.

### Ejemplo 2

$\mathbf F=(-y,x,0)$ y $C$ el círculo de radio $R$ en el plano $xy$. Directo: en el círculo, $\mathbf F$ es tangente con magnitud $R$, así
que $\oint=R\cdot2\pi R=2\pi R^2$. Con Stokes: $\nabla\times\mathbf F=(0,0,2)$ por el área $\pi R^2$ da $2\pi R^2$ ✓.

> 🔗 **Conexión con Cálculo Vectorial.** En el plano, Stokes es el teorema de Green de la
> [U07 de Vectorial](../vectorial/u07-green.ipynb): $\oint P\,dx+Q\,dy=\iint(Q_x-P_y)\,dA$. La versión en el espacio, con
> superficies curvas y orientaciones, está en la [U10](../vectorial/u10-stokes-gauss.ipynb). Allá se demuestra; aquí basta con
> la idea de las celdas que se cancelan.

## Simulación: la ruedita de paletas

Escoge un campo y la posición $(x_0,y_0)$ de un círculo pequeño de radio $a$. Se calcula numéricamente la circulación
alrededor del círculo y se divide por el área $\pi a^2$; se compara con el rotacional en el centro. Las flechas
rojas son el campo sobre el círculo: mira de qué lado empuja más.

```{code-cell}
:tags: [hide-input]
CAMPOS_ROT = {
    "rotación rígida (−y, x)": (lambda x, y: (-y, x), lambda x, y: 2.0 + 0 * x),
    "cizalla (y, 0)": (lambda x, y: (y, 0 * x), lambda x, y: -1.0 + 0 * x),
    "remolino 1/s: (−y, x)/s²  (como B de un alambre)": (
        lambda x, y: (-y / (x**2 + y**2 + 1e-12), x / (x**2 + y**2 + 1e-12)), lambda x, y: 0 * x),
    "radial (x, y)": (lambda x, y: (x, y), lambda x, y: 0 * x),
    "(−y, x)·e^(−s²) (remolino de núcleo suave)": (
        lambda x, y: (-y * np.exp(-(x**2 + y**2)), x * np.exp(-(x**2 + y**2))),
        lambda x, y: (2 - 2 * (x**2 + y**2)) * np.exp(-(x**2 + y**2))),
}

def dibujar_ruedita(campo="cizalla (y, 0)", x0=1.0, y0=0.5, a=0.4):
    F, rot = CAMPOS_ROT[campo]
    g = np.linspace(-2.5, 2.5, 21)
    X, Y = np.meshgrid(g, g)
    U, V = F(X, Y)
    M = np.hypot(U, V); Mx = np.percentile(M, 90) or 1
    fig, ax = plt.subplots(figsize=(6.8, 6))
    ax.quiver(X, Y, U / Mx, V / Mx, color="0.6", scale=25, width=0.004)
    t = np.linspace(0, 2 * np.pi, 2001)
    cx, cy = x0 + a * np.cos(t), y0 + a * np.sin(t)
    Fx, Fy = F(cx, cy)
    dx, dy = -a * np.sin(t), a * np.cos(t)
    integrando = Fx * dx + Fy * dy
    circ = np.sum((integrando[1:] + integrando[:-1]) / 2 * np.diff(t))
    k = np.arange(0, 2000, 125)
    ax.quiver(cx[k], cy[k], Fx[k] / Mx, Fy[k] / Mx, color="C3", scale=5, width=0.007)
    ax.plot(cx, cy, "C0", lw=2.5)
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-2.5, 2.5); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.set_title(f"circulación/área = {circ / (np.pi * a**2):.3f}    rotacional en el centro = {float(rot(x0, y0)):.3f}", fontsize=10)
    plt.show()

dibujar_ruedita()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_ruedita, campo=Dropdown(options=list(CAMPOS_ROT)),
         x0=FloatSlider(min=-2, max=2, step=0.1, value=1.0, description="x₀"),
         y0=FloatSlider(min=-2, max=2, step=0.1, value=0.5, description="y₀"),
         a=FloatSlider(min=0.05, max=1.0, step=0.05, value=0.4, description="radio a"));
```

**Para explorar:**

1. Cizalla: arriba del círculo el campo empuja hacia la derecha más fuerte que abajo: la ruedita gira en sentido
   horario (rotacional $-1$), aunque todas las flechas apunten hacia el mismo lado.
2. Remolino $1/s$: cualquier círculo que **no** contenga el origen tiene circulación cero. Ahora pon el centro en
   $(0,0)$: la circulación es $2\pi$ sin importar el radio, y el cociente explota al achicar $a$. Toda la "rotación" está
   concentrada en el eje, como la corriente en un alambre.
3. Rotación rígida: el cociente da $2$ en todas partes y para cualquier radio.
4. Núcleo suave: el rotacional es positivo cerca del centro y negativo afuera (cambia de signo en $s=1$). Es como un
   alambre grueso con corriente en un sentido, rodeado de corriente de vuelta.

> 🔗 **Conexión con Cálculo Vectorial (Maxwell).** Las ecuaciones de Maxwell en forma diferencial son afirmaciones sobre divergencias y rotacionales; la identidad de la [U08 de Vectorial](../vectorial/u08-divergencia-rotacional.ipynb) es la que permite deducir de ahí la ecuación de onda de la luz.

## Ejercicios

**1 ★.** Calcula el rotacional de $\mathbf F=(yz,\ xz,\ xy)$. ¿Es conservativo?

<details>
<summary>Solución completa</summary>

$(x-x,\ y-y,\ z-z)=\mathbf 0$. Sí: $\mathbf F=\nabla(xyz)$.

</details>

**2 ★.** Calcula el rotacional de $\mathbf F=(0,\ x^2,\ 0)$ y di en qué regiones una ruedita con eje $z$ giraría en sentido
antihorario.

<details>
<summary>Solución completa</summary>

$\nabla\times\mathbf F=(0,0,2x)$: antihorario donde $x>0$, horario donde $x<0$.

</details>

**3 ★★.** Comprueba Stokes para $\mathbf F=(y,0,0)$ y el cuadrado $[0,1]\times[0,1]$ recorrido en sentido antihorario.

<details>
<summary>Solución completa</summary>

Directo: solo aportan los lados horizontales. Abajo ($y=0$): $0$. Arriba ($y=1$, de $x=1$ a $x=0$): $\int_1^01\,dx=-1$. Total $-1$.
Con Stokes: rotacional $-1$ por área $1$ ✓.

</details>

**4 ★★.** Para el remolino $\mathbf B=\frac{c}{s}\hat{\boldsymbol\phi}$ (el campo de un alambre), calcula la circulación en un círculo de radio $R$
centrado en el eje. ¿Depende de $R$? ¿Qué dice Stokes sobre dónde está el rotacional?

<details>
<summary>Solución completa</summary>

$\oint=\frac cR\cdot2\pi R=2\pi c$, igual para todo $R$. Como el rotacional es cero fuera del eje y la circulación no lo es,
todo el flujo del rotacional tiene que estar en el eje: un "rotacional concentrado", como la carga puntual de la
divergencia (K2). Ahí está la corriente.

</details>

**5 ★★★ ⏭️.** Muestra que $\nabla\cdot(\nabla\times\mathbf F)=0$ para cualquier campo (con derivadas segundas continuas). Interprétalo:
¿qué dice sobre el flujo del rotacional por una superficie **cerrada**?

<details>
<summary>Solución completa</summary>

Al expandir aparecen pares como $\partial_x\partial_yF_z-\partial_y\partial_xF_z$, que se cancelan por Clairaut
([U01 de Vectorial](../vectorial/u01-derivadas-parciales.ipynb)). Por el teorema de la divergencia, el flujo del rotacional por una
superficie cerrada es cero; con Stokes se ve igual: una superficie cerrada no tiene borde. En E&M, esto obligará a
corregir la ley de Ampère (U12).

</details>

## Errores comunes

- **"Si las líneas de campo son círculos, el rotacional no es cero."** El remolino $1/s$ tiene rotacional cero fuera
  del eje. Y la cizalla, con líneas rectas, sí tiene rotacional.
- **Orientación en Stokes.** El sentido de $C$ y la normal de $S$ van con la mano derecha; si se invierte uno, cambia el
  signo.
- **Confundir rotacional con divergencia.** Divergencia: escalar, fuentes (flujo por volumen). Rotacional: vector,
  remolinos (circulación por área).

## Quiz

```{quiz} K4 · Rotacional y circulación
? El rotacional de $\mathbf F=(-y,\ x,\ 0)$ es:
- [x] $(0,0,2)$
- [ ] $(0,0,0)$ :: $\partial_xF_y-\partial_yF_x=1-(-1)$.
- [ ] $(0,0,1)$ :: Ojo con el signo de $\partial_yF_x=-1$.
> Una rotación rígida tiene rotacional igual al doble de la velocidad angular.

? Un campo con rotacional cero en todo el espacio (sin agujeros) es:
- [x] conservativo, gradiente de un potencial
- [ ] cero :: Puede ser cualquier gradiente, como $\mathbf E$ de una carga.
- [ ] sin divergencia :: El campo radial tiene rotacional cero y divergencia no nula.
> Por Stokes, la circulación es cero en toda curva cerrada.

? La circulación de $\mathbf F=(y,0,0)$ en el cuadrado unitario recorrido en sentido antihorario es:
= -1
> Rotacional $-1$ por área $1$.

? Según Stokes, la circulación alrededor de una curva cerrada $C$ es igual a:
- [x] el flujo del rotacional por cualquier superficie con borde $C$
- [ ] la integral de la divergencia en el volumen encerrado :: Ese es el teorema de la divergencia.
- [ ] el flujo del rotacional por una superficie cerrada :: Ese flujo siempre es cero.
> $\oint_C\mathbf F\cdot d\mathbf l=\iint_S(\nabla\times\mathbf F)\cdot d\mathbf a$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Circulación</summary>

$\Gamma=\oint_C\mathbf F\cdot d\mathbf l$: cuánto empuja el campo a lo largo de una vuelta. Para $\mathbf E$ estático, siempre $0$.

</details>

<details>
<summary>🃏 Rotacional</summary>

Circulación por unidad de área (ruedita de paletas). $\nabla\times\mathbf F=(\partial_yF_z-\partial_zF_y,\ \partial_zF_x-\partial_xF_z,\ \partial_xF_y-\partial_yF_x)$.

</details>

<details>
<summary>🃏 Stokes</summary>

$\oint_C\mathbf F\cdot d\mathbf l=\iint_S(\nabla\times\mathbf F)\cdot d\mathbf a$, cualquier $S$ con borde $C$, mano derecha.

</details>

<details>
<summary>🃏 Sorpresas</summary>

Cizalla $(y,0)$: rotacional $-1$. Remolino $\frac{1}{s}\hat{\boldsymbol\phi}$: rotacional $0$ fuera del eje, circulación $2\pi c$ alrededor del eje.

</details>

<details>
<summary>🃏 Identidades</summary>

$\nabla\times\nabla f=\mathbf 0$; $\nabla\cdot(\nabla\times\mathbf F)=0$. En E&M: $\nabla\times\mathbf E=\mathbf 0$ (estática), $\nabla\times\mathbf B=\mu_0\mathbf J$.

</details>

## Para leer más

- **Marsden-Tromba**: la sección de **rotacional y divergencia** (con la interpretación de la ruedita) y la del
  **teorema de Stokes**.
- **Stewart** (*Cálculo de varias variables*): las secciones **"Rotacional y divergencia"** y **"Teorema de Stokes"**.
- **Apostol**, vol. 2: el capítulo de **integrales de superficie**, con el teorema de Stokes y la interpretación
  física del rotacional como circulación.
