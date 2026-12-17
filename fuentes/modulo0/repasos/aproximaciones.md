# Mini-repaso: aproximaciones lineales y de orden 2

**Por qué importa este semestre.** La física vive de aproximaciones controladas. "Para ángulos pequeños,
$\sin\theta\approx\theta$" convierte el péndulo en un oscilador armónico (Oscilaciones U01); "lejos del dipolo, $r\gg d$" convierte una
resta de dos campos en una fórmula sencilla (E&M U01 y U03). Aquí se ven **sin series**, solo con la recta tangente de
Diferencial y un término más. La versión con series de Taylor está en la
[U5B de Integral](../../integral/u5b-potencias-taylor.ipynb). Este repaso toma unos 25 minutos.

## Ideas clave

- **Aproximación lineal** (la recta tangente): cerca de $x=a$, $f(x)\approx f(a)+f'(a)(x-a)$. Con $a=0$ y $x$ pequeño:
  $f(x)\approx f(0)+f'(0)\,x$.
- **De orden 2** (la parábola que mejor pega): $f(x)\approx f(0)+f'(0)\,x+\frac12f''(0)\,x^2$.
- **Las que hay que saber de memoria** ($x$ pequeño, en radianes cuando es un ángulo):

| Función | Lineal | Orden 2 |
|---|---|---|
| $\sin x$ | $x$ | $x$ (el término $x^2$ es cero) |
| $\cos x$ | $1$ | $1-\frac{x^2}{2}$ |
| $\tan x$ | $x$ | $x$ |
| $e^x$ | $1+x$ | $1+x+\frac{x^2}{2}$ |
| $\ln(1+x)$ | $x$ | $x-\frac{x^2}{2}$ |
| $(1+x)^n$ | $1+nx$ | $1+nx+\frac{n(n-1)}{2}x^2$ |

- La última sirve para cualquier $n$, también negativo o fraccionario: $\frac1{1+x}\approx1-x$, $\sqrt{1+x}\approx1+\frac x2$, $\frac1{(1+x)^2}\approx1-2x$.
- **¿Qué tan pequeño es "pequeño"?** El error de la lineal es del orden del siguiente término. Para $\sin\theta\approx\theta$, el error
  relativo es $\approx\frac{\theta^2}{6}$: menos del 1 % hasta $\theta\approx14°$ ($0.24$ rad).

## Ejemplos

**Ejemplo 1** (péndulo). La energía potencial es $U=mgL(1-\cos\theta)$. Con $\cos\theta\approx1-\frac{\theta^2}2$: $U\approx\frac12mgL\,\theta^2$, la energía de un
resorte con "constante" $mgL$. De ahí sale el movimiento armónico con $\omega=\sqrt{g/L}$.

**Ejemplo 2** (campo lejano de un dipolo). Cargas $+q$ y $-q$ separadas $d$; en el eje, a distancia $z$ del centro:

$$
E=kq\left[\frac{1}{(z-\frac d2)^2}-\frac{1}{(z+\frac d2)^2}\right]=\frac{kq}{z^2}\left[\left(1-\tfrac{d}{2z}\right)^{-2}-\left(1+\tfrac{d}{2z}\right)^{-2}\right]\approx\frac{kq}{z^2}\left[\left(1+\tfrac dz\right)-\left(1-\tfrac dz\right)\right]=\frac{2kqd}{z^3}.
$$

La resta de dos cosas casi iguales se vuelve un término limpio: el dipolo cae como $1/z^3$.

**Ejemplo 3** (relatividad, para ver la idea). $\gamma=\frac1{\sqrt{1-v^2/c^2}}\approx1+\frac{v^2}{2c^2}$, así que $(\gamma-1)mc^2\approx\frac12mv^2$: la energía cinética de
Newton es la aproximación de orden 2.

## Visualización: la función y sus aproximaciones

La función (negro), su aproximación lineal (azul) y la de orden 2 (rojo) alrededor de $x=0$. Abajo, el error relativo:
la banda gris marca el 1 %.

```{code-cell}
:tags: [hide-input]
APROX = {
    "sen x": (np.sin, lambda x: x, lambda x: x),
    "cos x": (np.cos, lambda x: 1 + 0 * x, lambda x: 1 - x**2 / 2),
    "e^x": (np.exp, lambda x: 1 + x, lambda x: 1 + x + x**2 / 2),
    "ln(1+x)": (np.log1p, lambda x: x, lambda x: x - x**2 / 2),
    "1/√(1+x)": (lambda x: (1 + x) ** -0.5, lambda x: 1 - x / 2, lambda x: 1 - x / 2 + 3 * x**2 / 8),
}

def dibujar_aprox(funcion="cos x", rango=1.5):
    f, l1, l2 = APROX[funcion]
    x = np.linspace(-rango, rango, 801)
    x = x[x > -0.99] if funcion in ("ln(1+x)", "1/√(1+x)") else x
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 6), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
    a1.plot(x, f(x), "k", lw=2.5, label=funcion)
    a1.plot(x, l1(x), "C0--", lw=2, label="lineal")
    a1.plot(x, l2(x), "C3:", lw=2.5, label="orden 2")
    a1.set_ylabel("y"); a1.legend(fontsize=9)
    with np.errstate(divide="ignore", invalid="ignore"):
        e1 = np.abs(l1(x) - f(x)) / np.abs(f(x)); e2 = np.abs(l2(x) - f(x)) / np.abs(f(x))
    a2.semilogy(x, e1 * 100, "C0--", lw=2); a2.semilogy(x, e2 * 100, "C3:", lw=2.5)
    a2.axhspan(1e-4, 1, color="0.85"); a2.set_ylim(1e-4, 100)
    a2.set_xlabel("x"); a2.set_ylabel("error relativo (%)")
    plt.tight_layout(); plt.show()

dibujar_aprox()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_aprox, funcion=Dropdown(options=list(APROX)),
         rango=FloatSlider(min=0.2, max=3, step=0.1, value=1.5, description="rango"));
```

## Ejercicios

**1 ★.** Estima sin calculadora $\sqrt{1.02}$ y $\frac{1}{0.97}$.

<details>
<summary>Solución completa</summary>

$\sqrt{1+0.02}\approx1.01$; $\frac{1}{1-0.03}\approx1.03$. (Valores exactos: $1.00995$ y $1.0309$.)

</details>

**2 ★★.** Un péndulo de $1$ m se suelta desde $10°$. ¿Qué error se comete al usar $\sin\theta\approx\theta$ en ese ángulo?

<details>
<summary>Pista 1</summary>

Pasa a radianes: $10°=0.1745$ rad. El error relativo es $\approx\theta^2/6$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{0.1745^2}{6}=0.0051$: un $0.5\ \%$ en la fuerza. (El período real es un $0.2\ \%$ mayor que $2\pi\sqrt{L/g}$; se ve en la U01 de Oscilaciones.)

</details>

**3 ★★.** La gravedad a altura $h$ sobre la Tierra es $g(h)=\frac{GM}{(R+h)^2}$. Muestra que $g(h)\approx g_0\left(1-\frac{2h}{R}\right)$ y estima cuánto menos pesa algo
en la cima del Everest ($h=8.8$ km, $R=6370$ km) que a nivel del mar.

<details>
<summary>Solución completa</summary>

$g=\frac{GM}{R^2}\left(1+\frac hR\right)^{-2}\approx g_0\left(1-\frac{2h}R\right)$. $\frac{2h}{R}=\frac{17.6}{6370}=0.0028$: un $0.28\ \%$ menos.

</details>

## Quiz de control

```{quiz} Aproximaciones
? Para $x$ pequeño, $\cos x\approx$:
- [x] $1-\frac{x^2}{2}$
- [ ] $1-x$ :: El coseno es par: no tiene término lineal.
- [ ] $x$ :: Esa es la del seno.
> Parábola tangente en $x=0$.

? Usa $(1+x)^n\approx1+nx$ para estimar $(1.01)^{10}$.
= 1.1 ~ 0.005
> $1+10\cdot0.01=1.1$ (el valor exacto es $1.1046$).

? Lejos de un dipolo, su campo cae como:
- [x] $1/r^3$
- [ ] $1/r^2$ :: Eso es una carga neta. En el dipolo, el término $1/r^2$ se cancela.
- [ ] $1/r$ :: Ese es el potencial de una carga puntual.
> La resta de los dos campos deja un término de orden $d/r$ más.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
