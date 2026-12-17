# Mini-repaso: sistemas lineales y valores propios

**Por qué importa este semestre.** En Oscilaciones, los **modos normales** de osciladores
acoplados son los vectores propios de una matriz, y las frecuencias salen de sus valores propios
(el "determinante secular" es el polinomio característico). En Vectorial, el jacobiano es un
determinante y la hessiana se clasifica con valores propios.

## Ideas clave

- Un sistema $A\mathbf x=\mathbf b$ se resuelve por **eliminación de Gauss**. Si $\det A\neq0$
  hay solución única $\mathbf x=A^{-1}\mathbf b$.
- **Determinante 2×2:** $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$. Es el factor por el que
  la matriz multiplica áreas (con signo).
- $\det A=0$ $\iff$ columnas dependientes $\iff$ $A\mathbf x=\mathbf0$ tiene soluciones no
  triviales $\iff$ $A$ no es invertible.
- **Valor y vector propio:** $A\mathbf v=\lambda\mathbf v$ con $\mathbf v\neq\mathbf 0$. La
  matriz solo **estira** a $\mathbf v$ (no lo gira).
- Se encuentran con el **polinomio característico** $\det(A-\lambda I)=0$; después, para cada
  $\lambda$, se resuelve $(A-\lambda I)\mathbf v=\mathbf 0$.
- Para 2×2: $\lambda_1+\lambda_2=\mathrm{tr}\,A$ y $\lambda_1\lambda_2=\det A$.
- **Matrices simétricas** (las de Oscilaciones): valores propios reales y vectores propios
  **ortogonales**. Se diagonalizan: $A=PDP^{T}$.

## Ejemplos

**Ejemplo 1.** $A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$:
$\det(A-\lambda I)=(3-\lambda)^2-1=0\Rightarrow\lambda=2,4$.
Para $\lambda=2$: $(A-2I)\mathbf v=\begin{pmatrix}1&1\\1&1\end{pmatrix}\mathbf v=0\Rightarrow\mathbf v=(1,-1)$.
Para $\lambda=4$: $\mathbf v=(1,1)$. Son ortogonales ✓.

**Ejemplo 2 (adelanto de Oscilaciones).** Dos masas iguales unidas entre sí y a paredes por
resortes iguales cumplen $\ddot{\mathbf x}=-\frac km\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\mathbf x$.
Los valores propios de la matriz son 1 y 3, con vectores $(1,1)$ (las masas se mueven juntas,
$\omega=\sqrt{k/m}$) y $(1,-1)$ (en oposición, $\omega=\sqrt{3k/m}$).

## Visualización: qué hace una matriz a los vectores

Cada flecha gris es un vector unitario $\mathbf u$ y la de color es $A\mathbf u$. En las
direcciones propias (líneas punteadas) las dos flechas son paralelas.

```{code-cell}
:tags: [hide-input]
def dibujar_matriz(a=3.0, b=1.0, d=3.0):
    A = np.array([[a, b], [b, d]])
    th = np.linspace(0, 2*np.pi, 24, endpoint=False)
    U = np.vstack([np.cos(th), np.sin(th)])
    AU = A @ U
    fig, ax = plt.subplots(figsize=(5.5, 5.5))
    ax.quiver(np.zeros(24), np.zeros(24), U[0], U[1], angles="xy", scale_units="xy", scale=1, color="0.6")
    ax.quiver(U[0], U[1], AU[0] - U[0], AU[1] - U[1], angles="xy", scale_units="xy", scale=1,
              color="C0", width=0.004)
    lam, V = np.linalg.eigh(A)
    for l, v in zip(lam, V.T):
        ax.plot([-6*v[0], 6*v[0]], [-6*v[1], 6*v[1]], "--", color="C3", lw=1)
    ax.set_xlim(-5, 5); ax.set_ylim(-5, 5); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.set_title(f"valores propios: {lam[0]:.2f} y {lam[1]:.2f}")
    plt.show()

dibujar_matriz()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_matriz, a=(-3.0, 4.0, 0.25), b=(-2.0, 2.0, 0.25), d=(-3.0, 4.0, 0.25));
```

Con numpy: `np.linalg.eigh(A)` da valores y vectores propios de una matriz simétrica.

```{code-cell}
A = np.array([[2, -1], [-1, 2]])
valores, vectores = np.linalg.eigh(A)
print("valores propios:", valores)
print("vectores propios (columnas):\n", vectores)
```

## Ejercicios

**1 ★.** Resuelve $2x+y=5$, $x+3y=5$.

<details>
<summary>Solución completa</summary>

De la primera $y=5-2x$; en la segunda $x+15-6x=5\Rightarrow x=2$, $y=1$.

</details>

**2 ★★.** Valores y vectores propios de $\begin{pmatrix}4&2\\2&1\end{pmatrix}$.

<details>
<summary>Pista 1</summary>

Traza 5 y determinante 0: uno de los valores propios es 0.

</details>

<details>
<summary>Solución completa</summary>

$\lambda=0$ con $\mathbf v=(1,-2)$ y $\lambda=5$ con $\mathbf v=(2,1)$.

</details>

**3 ★★★.** ¿Para qué valores de $k$ el sistema $x+ky=1$, $kx+y=1$ no tiene solución única?

<details>
<summary>Pista 1</summary>

Mira cuándo el determinante de la matriz de coeficientes es cero.

</details>

<details>
<summary>Pista 2</summary>

$1-k^2=0$. Revisa por separado $k=1$ y $k=-1$.

</details>

<details>
<summary>Solución completa</summary>

Para $k=1$ las dos ecuaciones son la misma: infinitas soluciones. Para $k=-1$ queda
$x-y=1$ y $-x+y=1$, que se contradicen: no hay solución.

</details>

## Quiz de control

```{quiz} Sistemas lineales y valores propios
? ¿Cuánto vale $\det\begin{pmatrix}2&3\\1&4\end{pmatrix}$?
= 5
> $8-3=5$.

? Si una matriz 2×2 tiene traza 7 y determinante 10, sus valores propios son:
- [x] $2$ y $5$
- [ ] $3$ y $4$ :: Suman 7 pero su producto es 12.
- [ ] $1$ y $10$
> Raíces de $\lambda^2-7\lambda+10=0$.

? Los vectores propios de una matriz simétrica real con valores propios distintos son:
- [x] ortogonales entre sí.
- [ ] siempre $(1,0)$ y $(0,1)$.
- [ ] paralelos.
> Es el teorema espectral: por eso los modos normales son independientes.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
