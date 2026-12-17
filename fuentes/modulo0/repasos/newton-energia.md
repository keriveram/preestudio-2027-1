# Mini-repaso: Newton y energía

**Por qué importa este semestre.** E&M empieza con *fuerzas* (Coulomb, Lorentz) y sigue con
*energía* (potencial eléctrico = energía por unidad de carga). Oscilaciones empieza con
$m\ddot x=-kx$ y analiza todo con la energía del oscilador.

## Ideas clave

- **Segunda ley:** $\sum\mathbf F=m\mathbf a$. Siempre empezar por el **diagrama de cuerpo
  libre** y elegir ejes.
- **Ley de Hooke:** $F=-kx$ (fuerza restauradora proporcional al desplazamiento).
- **Trabajo** de una fuerza a lo largo de un camino: $W=\int\mathbf F\cdot d\mathbf r$. Si la
  fuerza es constante: $W=\mathbf F\cdot\Delta\mathbf r$.
- **Teorema trabajo-energía:** $W_{\text{neto}}=\Delta K$, con $K=\frac12mv^2$.
- **Fuerzas conservativas** (gravedad, resorte, electrostática): el trabajo no depende del
  camino y existe una energía potencial con $F=-\frac{dU}{dx}$. Gravedad cerca de la Tierra:
  $U=mgh$. Resorte: $U=\frac12kx^2$.
- **Conservación:** si solo hacen trabajo fuerzas conservativas, $E=K+U$ es constante. Con
  fricción, $\Delta E=W_{\text{no cons}}$.
- **Potencia:** $P=\frac{dW}{dt}=\mathbf F\cdot\mathbf v$.
- **Gráficas de energía:** en un pozo de $U(x)$ la partícula oscila entre los *puntos de
  retorno*, donde $E=U(x)$ y $K=0$.

## Ejemplos

**Ejemplo 1** (masa-resorte). Masa $m=0.5$ kg, $k=50$ N/m, se suelta desde $x_0=0.1$ m. En
$x=0$: $\frac12kx_0^2=\frac12mv^2\Rightarrow v=x_0\sqrt{k/m}=0.1\cdot10=1$ m/s.

**Ejemplo 2** (de $U$ a $F$). Si $U(x)=\frac12kx^2-\frac13bx^3$, entonces $F=-U'=-kx+bx^2$. Para
$x$ pequeño domina $-kx$: cerca del mínimo **todo pozo es un resorte**. Esa es la razón de que
el oscilador armónico esté en todas partes.

## Visualización: pozo de potencial y puntos de retorno

```{code-cell}
:tags: [hide-input]
def dibujar_pozo(E=0.6, b=0.6):
    x = np.linspace(-1.6, 2.2, 500)
    U = 0.5*x**2 - b*x**3/3
    plt.plot(x, U, label="U(x) = x²/2 − b x³/3")
    plt.plot(x, 0.5*x**2, ":", color="0.5", label="aprox. armónica x²/2")
    plt.axhline(E, color="C3", label=f"energía E = {E:.2f}")
    dentro = U <= E
    plt.fill_between(x, U, E, where=dentro & (x < 1/b if b > 0 else True), color="C3", alpha=0.15,
                     label="región permitida")
    plt.ylim(-0.5, 2); plt.xlabel("x"); plt.ylabel("energía")
    plt.legend(loc="upper left", fontsize=9); plt.show()

dibujar_pozo()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_pozo, E=(0.05, 1.5, 0.05), b=(0.0, 1.0, 0.05));
```

Si la energía supera la "barrera" de la derecha, la partícula escapa. Para energías pequeñas
el pozo se parece a la parábola punteada: oscilación armónica.

## Ejercicios

**1 ★.** Un bloque de 3 kg se empuja con 12 N sobre una superficie con fricción cinética de 3 N.
¿Aceleración?

<details>
<summary>Solución completa</summary>

$a=(12-3)/3=3$ m/s².

</details>

**2 ★★.** Un péndulo de longitud 1 m se suelta desde 60° con la vertical. Rapidez en el punto
más bajo ($g=9.8$ m/s²).

<details>
<summary>Pista 1</summary>

La altura que baja es $h=L(1-\cos60°)$.

</details>

<details>
<summary>Solución completa</summary>

$h=0.5$ m, $v=\sqrt{2gh}=\sqrt{9.8}\approx3.13$ m/s.

</details>

**3 ★★.** ¿Cuánto trabajo hace falta para estirar un resorte ($k=400$ N/m) de 0.1 m a 0.2 m?

<details>
<summary>Pista 1</summary>

$W=\int_{0.1}^{0.2}kx\,dx$ (o diferencia de energías potenciales).

</details>

<details>
<summary>Solución completa</summary>

$W=\frac12k(0.2^2-0.1^2)=200(0.03)=6$ J.

</details>

## Quiz de control

```{quiz} Newton y energía
? Si $U(x)=3x^2$ (en J, con $x$ en m), ¿cuál es la fuerza en $x=2$ m, en N?
= -12
> $F=-dU/dx=-6x=-12$ N.

? Una masa en un resorte tiene energía total $E$. En el punto de máximo estiramiento:
- [x] $K=0$ y $U=E$.
- [ ] $K=E$ y $U=0$. :: Eso pasa en el punto de equilibrio.
- [ ] $K=U=E/2$.
> En los puntos de retorno la velocidad es cero.

? Un motor sube 100 kg a 10 m de altura en 20 s a velocidad constante ($g=9.8$). Potencia media en W:
= 490
> $P=mgh/t=9800/20=490$ W.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
