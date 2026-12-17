# Mini-repaso: conjuntos y conteo básico

**Por qué importa este semestre.** En Probabilidad, un **evento** es un conjunto ("sale par", "el péndulo dura más de 2 s"),
y combinar eventos es unir, intersecar y complementar conjuntos. Y en espacios equiprobables, calcular una probabilidad es
**contar**: casos favorables sobre casos posibles. Este repaso toma unos 30 minutos y prepara la
[U04 de Probabilidad](../../probabilidad/u04-probabilidad-bayes.ipynb).

## Ideas clave

**Conjuntos.** Con $A$ y $B$ dentro de un universo $\Omega$:

| Operación | Símbolo | Se lee | Contiene |
|---|---|---|---|
| unión | $A\cup B$ | "$A$ o $B$" | lo que está en al menos uno |
| intersección | $A\cap B$ | "$A$ y $B$" | lo que está en los dos |
| complemento | $A^c$ | "no $A$" | lo que no está en $A$ |
| diferencia | $A\setminus B$ | "$A$ pero no $B$" | $A\cap B^c$ |

- **Disjuntos:** $A\cap B=\varnothing$ (no pueden pasar a la vez).
- **Leyes de De Morgan:** $(A\cup B)^c=A^c\cap B^c$ y $(A\cap B)^c=A^c\cup B^c$. ("No (A o B)" es "ni A ni B".)
- **Inclusión-exclusión:** $|A\cup B|=|A|+|B|-|A\cap B|$ (lo de la intersección se contó dos veces).

**Conteo.**

- **Principio multiplicativo:** si una tarea tiene $k$ etapas con $n_1,n_2,\dots,n_k$ opciones, hay $n_1n_2\cdots n_k$ maneras.
- **Factorial:** $n!=n(n-1)\cdots1$ formas de **ordenar** $n$ objetos distintos ($0!=1$).
- **Ordenaciones de $k$ entre $n$** (importa el orden): $\frac{n!}{(n-k)!}$.
- **Combinaciones** (no importa el orden): $\binom nk=\frac{n!}{k!\,(n-k)!}$, "$n$ en $k$". Es el número de subconjuntos de $k$ elementos.
- Propiedades útiles: $\binom nk=\binom n{n-k}$; $\binom n0=\binom nn=1$; $\sum_k\binom nk=2^n$.

## Ejemplos

**Ejemplo 1.** De 40 estudiantes, 25 ven Integral, 18 ven E&M y 10 ven las dos. ¿Cuántos ven al menos una? $25+18-10=33$. ¿Ninguna? $40-33=7$.

**Ejemplo 2.** Una placa de carro en Colombia tiene 3 letras (de 26) y 3 dígitos: $26^3\cdot10^3=17\,576\,000$ placas.

**Ejemplo 3.** ¿De cuántas formas se escogen 3 resistencias de una caja con 10 distintas? Sin importar el orden: $\binom{10}{3}=\frac{10\cdot9\cdot8}{3!}=120$.
Si importa el orden (cuál va primero en el circuito): $10\cdot9\cdot8=720$.

## Visualización: combinaciones y el triángulo de Pascal

Las barras muestran $\binom nk$ para $k=0,\dots,n$. Con $n$ grande, la forma se parece a una campana: es el origen de la
distribución binomial y, en el límite, de la normal (U06 y U07 de Probabilidad).

```{code-cell}
:tags: [hide-input]
from math import comb

def dibujar_combinaciones(n=10):
    k = np.arange(n + 1)
    c = np.array([comb(n, int(j)) for j in k], dtype=float)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.bar(k, c, color="C0", alpha=0.7)
    ax.set_xlabel("k"); ax.set_ylabel("C(n, k)")
    ax.set_title(f"n = {n}:  suma de todas = 2^{n} = {2**n:,}".replace(",", " "), fontsize=10)
    if n <= 12:
        for j, v in zip(k, c):
            ax.text(j, v, f"{int(v)}", ha="center", va="bottom", fontsize=8)
    plt.show()

dibujar_combinaciones()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_combinaciones, n=IntSlider(min=1, max=40, step=1, value=10, description="n"));
```

## Ejercicios

**1 ★.** Con $\Omega=\{1,\dots,10\}$, $A=$ pares y $B=$ múltiplos de 3, halla $A\cup B$, $A\cap B$ y $(A\cup B)^c$.

<details>
<summary>Solución completa</summary>

$A\cup B=\{2,3,4,6,8,9,10\}$, $A\cap B=\{6\}$, $(A\cup B)^c=\{1,5,7\}$. Comprobación: $5+3-1=7$ ✓.

</details>

**2 ★★.** ¿Cuántas manos de 5 cartas se pueden sacar de una baraja de 52? ¿Cuántas tienen exactamente 2 ases?

<details>
<summary>Pista 1</summary>

Para la segunda: escoge 2 de los 4 ases y 3 de las 48 cartas que no son ases (principio multiplicativo).

</details>

<details>
<summary>Solución completa</summary>

$\binom{52}{5}=2\,598\,960$. Con 2 ases: $\binom42\binom{48}{3}=6\cdot17\,296=103\,776$ (un $4\ \%$ de las manos).

</details>

**3 ★★.** Un laboratorio tiene 6 osciloscopios y 4 generadores. ¿De cuántas formas se arma un puesto con 2 osciloscopios y 1 generador?
¿Y si se arman dos puestos así, distintos entre sí, sin repetir equipos?

<details>
<summary>Solución completa</summary>

Un puesto: $\binom62\cdot4=60$. Dos puestos distinguibles (puesto 1 y puesto 2): $\binom62\cdot4\cdot\binom42\cdot3=15\cdot4\cdot6\cdot3=1080$.

</details>

## Quiz de control

```{quiz} Conjuntos y conteo
? Según De Morgan, $(A\cap B)^c$ es igual a:
- [x] $A^c\cup B^c$
- [ ] $A^c\cap B^c$ :: Ese es el complemento de la unión.
- [ ] $A\cup B$ :: Falta complementar.
> "No (A y B)" = "no A o no B".

? ¿Cuánto vale $\binom{6}{2}$?
= 15
> $\frac{6\cdot5}{2}$.

? ¿De cuántas formas se ordenan 4 libros distintos en un estante?
= 24
> $4!=24$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
