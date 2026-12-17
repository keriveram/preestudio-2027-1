# Mini-repaso: vectores

**Por qué importa este semestre.** Cálculo Vectorial y E&M viven en $\mathbb R^3$: el campo
eléctrico es un vector en cada punto, el flujo usa producto punto y la fuerza magnética usa
producto cruz.

## Ideas clave

- Un vector $\mathbf a=(a_x,a_y,a_z)=a_x\hat{\mathbf x}+a_y\hat{\mathbf y}+a_z\hat{\mathbf z}$
  tiene **norma** $|\mathbf a|=\sqrt{a_x^2+a_y^2+a_z^2}$ y **dirección** $\hat{\mathbf a}=\mathbf a/|\mathbf a|$.
- **Producto punto** (da un número):

$$
\mathbf a\cdot\mathbf b=a_xb_x+a_yb_y+a_zb_z=|\mathbf a||\mathbf b|\cos\theta .
$$

  Es cero si y solo si son perpendiculares. Mide "cuánto de $\mathbf a$ va en la dirección de
  $\mathbf b$": la **proyección** escalar es $\mathbf a\cdot\hat{\mathbf b}$.
- **Producto cruz** (da un vector perpendicular a ambos, regla de la mano derecha):

$$
\mathbf a\times\mathbf b=\begin{vmatrix}\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\ a_x&a_y&a_z\\ b_x&b_y&b_z\end{vmatrix},
\qquad |\mathbf a\times\mathbf b|=|\mathbf a||\mathbf b|\sin\theta .
$$

  $|\mathbf a\times\mathbf b|$ es el área del paralelogramo. $\mathbf a\times\mathbf b=-\mathbf b\times\mathbf a$.
- **Física:** trabajo $W=\mathbf F\cdot\mathbf d$; torque $\boldsymbol\tau=\mathbf r\times\mathbf F$;
  fuerza magnética $\mathbf F=q\mathbf v\times\mathbf B$.
- **Recta** por $\mathbf r_0$ con dirección $\mathbf v$: $\mathbf r(t)=\mathbf r_0+t\mathbf v$.
  **Plano** por $\mathbf r_0$ con normal $\mathbf n$: $\mathbf n\cdot(\mathbf r-\mathbf r_0)=0$.

## Ejemplos

**Ejemplo 1.** $\mathbf a=(1,2,0)$, $\mathbf b=(3,-1,2)$:
$\mathbf a\cdot\mathbf b=3-2+0=1$ y
$\mathbf a\times\mathbf b=(2\cdot2-0\cdot(-1),\;0\cdot3-1\cdot2,\;1\cdot(-1)-2\cdot3)=(4,-2,-7)$.
Comprobación: $(4,-2,-7)\cdot(1,2,0)=0$ ✓.

**Ejemplo 2.** Plano que pasa por $(1,0,0)$, $(0,2,0)$, $(0,0,3)$: dos vectores en el plano son
$(-1,2,0)$ y $(-1,0,3)$; su cruz es $\mathbf n=(6,3,2)$. Plano: $6x+3y+2z=6$.

## Visualización: proyección y producto punto

```{code-cell}
:tags: [hide-input]
def dibujar_proyeccion(angulo_b=30.0, largo_b=2.0):
    a = np.array([3.0, 1.0])
    th = np.radians(angulo_b)
    b = largo_b*np.array([np.cos(th), np.sin(th)])
    proy = (a @ b) / (b @ b) * b
    fig, ax = plt.subplots(figsize=(5.5, 5))
    for v, c, n in [(a, "C0", "a"), (b, "C3", "b"), (proy, "C2", "proyección de a sobre b")]:
        ax.quiver(0, 0, v[0], v[1], angles="xy", scale_units="xy", scale=1, color=c, label=n)
    ax.plot([a[0], proy[0]], [a[1], proy[1]], "k:", lw=1)
    ax.set_xlim(-3.5, 3.5); ax.set_ylim(-3.5, 3.5); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.set_title(f"a·b = {a @ b:.2f}")
    ax.legend(loc="lower left", fontsize=9); plt.show()

dibujar_proyeccion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_proyeccion, angulo_b=(0.0, 360.0, 5.0), largo_b=(0.5, 3.0, 0.1));
```

Cuando $\mathbf b$ es perpendicular a $\mathbf a$, la proyección (y el producto punto) se anula;
cuando forman más de 90°, el producto punto es negativo.

## Ejercicios

**1 ★.** Encuentra el ángulo entre $(1,1,0)$ y $(1,0,1)$.

<details>
<summary>Solución completa</summary>

$\cos\theta=\frac{1}{\sqrt2\sqrt2}=\frac12$, así que $\theta=60°$.

</details>

**2 ★★.** Un protón ($q>0$) se mueve con $\mathbf v=v\hat{\mathbf x}$ en un campo
$\mathbf B=B\hat{\mathbf z}$. ¿Hacia dónde apunta la fuerza $q\mathbf v\times\mathbf B$?

<details>
<summary>Pista 1</summary>

Calcula $\hat{\mathbf x}\times\hat{\mathbf z}$ con la regla cíclica $x\to y\to z\to x$.

</details>

<details>
<summary>Solución completa</summary>

$\hat{\mathbf x}\times\hat{\mathbf z}=-\hat{\mathbf y}$, así que la fuerza apunta en $-\hat{\mathbf y}$.

</details>

**3 ★★.** Área del triángulo con vértices $(0,0,0)$, $(1,2,3)$, $(2,0,1)$.

<details>
<summary>Pista 1</summary>

El área del triángulo es la mitad del área del paralelogramo: $\frac12|\mathbf a\times\mathbf b|$.

</details>

<details>
<summary>Solución completa</summary>

$(1,2,3)\times(2,0,1)=(2,5,-4)$, norma $\sqrt{45}=3\sqrt5$. Área $=\frac{3\sqrt5}{2}\approx3.35$.

</details>

## Quiz de control

```{quiz} Vectores
? ¿Cuánto vale $(1,2,3)\cdot(4,-5,6)$?
= 12
> $4-10+18=12$.

? Si $\mathbf a\times\mathbf b=\mathbf 0$ con $\mathbf a,\mathbf b\neq\mathbf 0$, entonces:
- [x] $\mathbf a$ y $\mathbf b$ son paralelos.
- [ ] $\mathbf a$ y $\mathbf b$ son perpendiculares. :: Eso pasa cuando el producto *punto* es cero.
- [ ] $|\mathbf a|=|\mathbf b|$.
> $|\mathbf a\times\mathbf b|=|\mathbf a||\mathbf b|\sin\theta=0\Rightarrow\theta=0$ o $\pi$.

? Una fuerza $\mathbf F=(2,0,1)$ N desplaza un objeto $\mathbf d=(3,4,0)$ m. ¿Trabajo en J?
= 6
> $W=\mathbf F\cdot\mathbf d=6$ J.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
