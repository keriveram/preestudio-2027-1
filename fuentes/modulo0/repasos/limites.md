# Mini-repaso: límites

**Por qué importa este semestre.** La integral definida *es* un límite (de sumas de Riemann),
las integrales impropias son límites, y la convergencia de una serie es el límite de sus sumas
parciales. En Vectorial aparecen límites en varias variables.

## Ideas clave

- $\lim_{x\to a} f(x) = L$ significa: puedo hacer $f(x)$ tan cerca de $L$ como quiera tomando
  $x$ suficientemente cerca de $a$ (pero $x\neq a$). **El valor $f(a)$ no importa.**
- El límite existe si y solo si los **laterales** existen y coinciden:
  $\lim_{x\to a^-}f = \lim_{x\to a^+}f$.
- **Formas indeterminadas**: $\frac00$, $\frac\infty\infty$, $0\cdot\infty$, $\infty-\infty$,
  $1^\infty$, $0^0$, $\infty^0$. No tienen valor fijo: hay que transformar la expresión
  (factorizar, racionalizar, dividir por la potencia mayor, L'Hôpital).
- Límites que hay que saber de memoria:

$$
\lim_{x\to0}\frac{\sin x}{x}=1,\qquad \lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12,\qquad
\lim_{x\to0}\frac{e^x-1}{x}=1,\qquad \lim_{n\to\infty}\left(1+\frac{1}{n}\right)^n=e .
$$

- Al infinito, **manda la potencia mayor**: $\lim_{x\to\infty}\frac{3x^2+x}{x^2-5}=3$. Y la
  jerarquía de crecimiento es $\ln x \ll x^p \ll e^x \ll x!$ (para $p>0$).
- $f$ es **continua** en $a$ si $\lim_{x\to a}f(x)=f(a)$.

## Ejemplos

**Ejemplo 1** (factorizar). $\displaystyle\lim_{x\to3}\frac{x^2-9}{x-3}
=\lim_{x\to3}\frac{(x-3)(x+3)}{x-3}=\lim_{x\to3}(x+3)=6.$

**Ejemplo 2** (racionalizar). $\displaystyle\lim_{x\to0}\frac{\sqrt{1+x}-1}{x}
=\lim_{x\to0}\frac{(1+x)-1}{x(\sqrt{1+x}+1)}=\lim_{x\to0}\frac{1}{\sqrt{1+x}+1}=\frac12.$

**Ejemplo 3** (manda la potencia mayor). $\displaystyle\lim_{x\to\infty}\frac{5x^3-x}{2x^3+7}
=\lim_{x\to\infty}\frac{5-1/x^2}{2+7/x^3}=\frac52.$

## Visualización: $\frac{\sin x}{x}$ cerca de 0

La función no está definida en $x=0$, pero se acerca a 1 desde los dos lados.

```{code-cell}
:tags: [hide-input]
def dibujar_limite(ventana=3.0):
    x = np.linspace(-ventana, ventana, 801)
    x = x[x != 0]
    plt.plot(x, np.sin(x)/x, label=r"$\sin x / x$")
    plt.plot([0], [1], "o", mfc="white", mec="C3", ms=8, label="hueco en x = 0")
    plt.axhline(1, color="C3", ls="--", lw=0.8)
    plt.xlabel("x"); plt.ylabel("f(x)")
    plt.title(f"Ventana [-{ventana:.2f}, {ventana:.2f}]")
    plt.legend(); plt.show()

dibujar_limite()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_limite, ventana=FloatSlider(min=0.05, max=10, step=0.05, value=3));
```

Achica la ventana: la curva se vuelve casi plana en $y=1$. Eso es "tender a 1".

## Ejercicios

**1 ★.** Calcula $\displaystyle\lim_{x\to -2}\frac{x^2+5x+6}{x+2}$.

<details>
<summary>Pista 1</summary>

Factoriza el numerador: busca dos números que sumen 5 y multipliquen 6.

</details>

<details>
<summary>Solución completa</summary>

$x^2+5x+6=(x+2)(x+3)$, así que el límite es $\lim_{x\to-2}(x+3)=1$.

</details>

**2 ★★.** Calcula $\displaystyle\lim_{x\to0}\frac{\tan(2x)}{x}$.

<details>
<summary>Pista 1</summary>

$\tan(2x)=\frac{\sin 2x}{\cos 2x}$.

</details>

<details>
<summary>Pista 2</summary>

Escribe $\frac{\sin 2x}{x} = 2\,\frac{\sin 2x}{2x}$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{\tan 2x}{x}=2\cdot\frac{\sin 2x}{2x}\cdot\frac{1}{\cos 2x}\to 2\cdot1\cdot1=2.$

</details>

**3 ★★.** ¿Para qué valor de $c$ es continua $f(x)=\begin{cases}cx+1 & x<1\\ x^2+c & x\ge1\end{cases}$?

<details>
<summary>Pista 1</summary>

Iguala los límites laterales en $x=1$.

</details>

<details>
<summary>Solución completa</summary>

Por la izquierda: $c+1$. Por la derecha (y $f(1)$): $1+c$. Son iguales para **todo** $c$: la
función es continua siempre. (Pregunta trampa: comprobar antes de despejar.)

</details>

## Quiz de control

```{quiz} Límites
? $\displaystyle\lim_{x\to\infty}\frac{\ln x}{x}$ vale:
- [x] $0$
- [ ] $1$
- [ ] $\infty$ :: El logaritmo crece mucho más despacio que $x$.
> En la jerarquía de crecimiento, $\ln x \ll x$.

? Calcula $\displaystyle\lim_{x\to 0}\frac{1-\cos x}{x^2}$.
= 1/2
> Multiplica arriba y abajo por $1+\cos x$: queda $\frac{\sin^2 x}{x^2(1+\cos x)}\to\frac12$.

? Si $f(2)=5$ pero $\lim_{x\to2}f(x)=3$, entonces:
- [x] $f$ no es continua en 2.
- [ ] El límite está mal calculado: debe dar 5. :: El valor en el punto no afecta el límite.
- [ ] $f$ es continua en 2.
> Continuidad exige $\lim_{x\to a}f(x)=f(a)$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
