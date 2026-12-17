# Mini-repaso: derivadas

**Por qué importa este semestre.** Integrar es "derivar al revés": cada regla de integración
sale de una regla de derivación (sustitución ← cadena, partes ← producto). En Vectorial las
derivadas parciales son derivadas normales con las demás variables quietas. En Oscilaciones
todo es $\ddot x$.

## Ideas clave

- **Definición:** $f'(x)=\displaystyle\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$: pendiente de la
  tangente, rapidez de cambio.
- **Reglas:** $(u\pm v)'=u'\pm v'$, $(cu)'=cu'$, $(uv)'=u'v+uv'$,
  $\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$, **cadena** $\big(f(g(x))\big)'=f'(g(x))\,g'(x)$.
- **Tabla mínima:**

| $f(x)$ | $f'(x)$ | $f(x)$ | $f'(x)$ |
|---|---|---|---|
| $x^n$ | $nx^{n-1}$ | $\ln x$ | $1/x$ |
| $e^{x}$ | $e^{x}$ | $a^x$ | $a^x\ln a$ |
| $\sin x$ | $\cos x$ | $\cos x$ | $-\sin x$ |
| $\tan x$ | $\sec^2 x$ | $\sec x$ | $\sec x\tan x$ |
| $\arctan x$ | $\frac{1}{1+x^2}$ | $\arcsin x$ | $\frac{1}{\sqrt{1-x^2}}$ |

- **Derivación implícita:** derivar los dos lados respecto a $x$ tratando $y$ como $y(x)$.
- **Aproximación lineal:** $f(a+\Delta x)\approx f(a)+f'(a)\,\Delta x$.
- **L'Hôpital:** si $\frac{f}{g}$ da $\frac00$ o $\frac\infty\infty$, entonces
  $\lim\frac fg=\lim\frac{f'}{g'}$ (si este último existe).

## Ejemplos

**Ejemplo 1** (cadena dos veces). $\frac{d}{dx}\sin^2(3x) = 2\sin(3x)\cdot\cos(3x)\cdot3
= 3\sin(6x)$.

**Ejemplo 2** (implícita). En el círculo $x^2+y^2=25$: $2x+2y\,y'=0$, así que $y'=-x/y$. En el
punto $(3,4)$ la pendiente es $-3/4$.

**Ejemplo 3** (aproximación lineal en física). Periodo del péndulo $T=2\pi\sqrt{L/g}$. Si $L$
aumenta 2 %, $\frac{\Delta T}{T}\approx\frac12\frac{\Delta L}{L}=1\%$.

## Visualización: la recta tangente

```{code-cell}
:tags: [hide-input]
def dibujar_tangente(a=1.0):
    f = lambda x: np.sin(x) + 0.3*x**2
    df = lambda x: np.cos(x) + 0.6*x
    x = np.linspace(-3, 3, 400)
    plt.plot(x, f(x), label="f(x) = sin x + 0.3 x²")
    plt.plot(x, f(a) + df(a)*(x - a), "--", label=f"tangente en a = {a:.2f}, pendiente {df(a):.2f}")
    plt.plot([a], [f(a)], "o", color="C3")
    plt.ylim(-2, 4); plt.xlabel("x"); plt.ylabel("y")
    plt.legend(loc="upper left"); plt.show()

dibujar_tangente()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_tangente, a=FloatSlider(min=-2.5, max=2.5, step=0.05, value=1.0));
```

## Ejercicios

**1 ★.** Deriva $f(x)=\dfrac{x^2}{1+x}$.

<details>
<summary>Pista 1</summary>

Regla del cociente con $u=x^2$, $v=1+x$.

</details>

<details>
<summary>Solución completa</summary>

$f'(x)=\dfrac{2x(1+x)-x^2}{(1+x)^2}=\dfrac{x^2+2x}{(1+x)^2}$.

</details>

**2 ★★.** Deriva $g(t)=e^{-t/2}\cos(3t)$ (aparece en el oscilador amortiguado).

<details>
<summary>Pista 1</summary>

Regla del producto; cada factor necesita la regla de la cadena.

</details>

<details>
<summary>Solución completa</summary>

$g'(t)=-\tfrac12e^{-t/2}\cos 3t-3e^{-t/2}\sin3t=-e^{-t/2}\left(\tfrac12\cos3t+3\sin3t\right)$.

</details>

**3 ★★.** Calcula $\displaystyle\lim_{x\to0}\frac{e^{x}-1-x}{x^2}$.

<details>
<summary>Pista 1</summary>

Es $\frac00$: aplica L'Hôpital.

</details>

<details>
<summary>Pista 2</summary>

Después de una vez sigue siendo $\frac00$; aplícalo otra vez.

</details>

<details>
<summary>Solución completa</summary>

$\lim\frac{e^x-1}{2x}=\lim\frac{e^x}{2}=\frac12$. (Con Taylor: $e^x=1+x+\frac{x^2}{2}+\dots$)

</details>

## Quiz de control

```{quiz} Derivadas
? $\dfrac{d}{dx}\arctan(2x)$ es:
- [x] $\dfrac{2}{1+4x^2}$
- [ ] $\dfrac{1}{1+4x^2}$ :: Falta el factor 2 de la regla de la cadena.
- [ ] $\dfrac{2}{1+2x^2}$
> $\frac{1}{1+(2x)^2}\cdot2$.

? Si $y=x^x$ (con $x>0$), ¿cuánto vale $y'$ en $x=1$?
= 1
> $\ln y = x\ln x\Rightarrow \frac{y'}{y}=\ln x+1$. En $x=1$: $y'=1\cdot(0+1)=1$.

? Si $x^2+xy+y^2=7$, ¿cuál es $y'$ en el punto $(1,2)$?
= -4/5
> $2x+y+xy'+2yy'=0\Rightarrow y'=-\frac{2x+y}{x+2y}=-\frac{4}{5}$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
