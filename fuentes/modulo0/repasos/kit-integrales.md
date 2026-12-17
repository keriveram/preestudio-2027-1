# Mini-repaso: kit mínimo de integrales para empezar

**Por qué importa este semestre.** E&M calcula campos de varillas y discos en la semana 2, Vectorial integra sobre
regiones desde la mitad del semestre y Probabilidad usa densidades como $\lambda e^{-\lambda x}$ en cuanto llega a variables
continuas. Mientras tanto, Cálculo Integral apenas está definiendo la integral. Este kit es el equivalente, para integrales,
del "kit de cálculo vectorial justo a tiempo" de E&M: lo mínimo para no quedarse atrás. La versión completa está en las
unidades [U1A](../../integral/u1a-primitivas-riemann.ipynb), [U1B](../../integral/u1b-tfc-numerica.ipynb) y
[U2A](../../integral/u2a-sustitucion-partes.ipynb) de Integral. Este repaso toma unos 40 minutos.

## Ideas clave

**1. Una integral es una suma de pedacitos.** Si una cantidad total $Q$ se reparte a lo largo de $[a,b]$ con una densidad
$\lambda(x)$ (cantidad por unidad de largo), el pedacito entre $x$ y $x+dx$ tiene $dQ=\lambda(x)\,dx$, y el total es la suma de todos:

$$
Q=\int_a^b\lambda(x)\,dx.
$$

Lo mismo con masa ($dm=\rho\,dV$), carga ($dq=\sigma\,dA$), trabajo ($dW=F\,dx$) o probabilidad ($dP=f(x)\,dx$). **Plantear** es escribir el $d(\text{algo})$
correcto; **calcular** es el paso fácil (si se conoce la tabla).

**2. Calcular: el teorema fundamental.** Si $F'=f$, entonces $\int_a^bf(x)\,dx=F(b)-F(a)$. Hay que buscar una función cuya derivada sea el
integrando. La tabla mínima:

| $f(x)$ | $\int f\,dx$ |
|---|---|
| $x^n$ ($n\neq-1$) | $\frac{x^{n+1}}{n+1}$ |
| $\frac1x$ | $\ln\lvert x\rvert$ |
| $e^{ax}$ | $\frac1ae^{ax}$ |
| $\sin(ax)$ | $-\frac1a\cos(ax)$ |
| $\cos(ax)$ | $\frac1a\sin(ax)$ |
| $\frac{1}{1+x^2}$ | $\arctan x$ |

(más una constante $C$ en las indefinidas).

**3. Sustitución simple.** Si aparece una función y su derivada, se cambia de variable: con $u=g(x)$, $du=g'(x)\,dx$. Ejemplo típico de E&M:
$\int\frac{x\,dx}{(x^2+a^2)^{3/2}}$ con $u=x^2+a^2$, $du=2x\,dx$: $=\frac12\int u^{-3/2}du=-\frac{1}{\sqrt{x^2+a^2}}$.

**4. Simetría primero.** La integral de una función **impar** en un intervalo simétrico $[-a,a]$ es cero. En E&M, eso es "las componentes
horizontales se cancelan".

## Ejemplos

**Ejemplo 1** (carga de una varilla). Una varilla de $0$ a $L$ tiene densidad $\lambda(x)=\lambda_0\frac xL$. Su carga es
$Q=\int_0^L\lambda_0\frac xL\,dx=\frac{\lambda_0L}{2}$.

**Ejemplo 2** (masa de un disco). Un disco de radio $R$ con densidad superficial $\sigma(r)=\sigma_0\left(1-\frac rR\right)$. Se parte en **anillos** de radio $r$
y ancho $dr$, de área $dA=2\pi r\,dr$: $M=\int_0^R\sigma_0\left(1-\frac rR\right)2\pi r\,dr=2\pi\sigma_0\left(\frac{R^2}{2}-\frac{R^2}{3}\right)=\frac{\pi\sigma_0R^2}{3}$.

**Ejemplo 3** (probabilidad). El tiempo de vida de un núcleo tiene densidad $f(t)=\lambda e^{-\lambda t}$ ($t\ge0$). La probabilidad de que dure
más de $T$ es $\int_T^\infty\lambda e^{-\lambda t}dt=\left[-e^{-\lambda t}\right]_T^\infty=e^{-\lambda T}$.

## Visualización: la suma de pedacitos

La carga de una varilla con densidad $\lambda(x)$, sumada en $n$ pedacitos (barras) y comparada con la integral exacta.

```{code-cell}
:tags: [hide-input]
DENSIDADES = {"λ = λ₀ x/L (crece)": (lambda x: x, 0.5), "λ = λ₀ (1 − x/L)²": (lambda x: (1 - x)**2, 1 / 3),
              "λ = λ₀ e^(−3x/L)": (lambda x: np.exp(-3 * x), (1 - np.exp(-3)) / 3),
              "λ = λ₀ sen(πx/L)": (lambda x: np.sin(np.pi * x), 2 / np.pi)}

def dibujar_pedacitos(densidad="λ = λ₀ x/L (crece)", n=8):
    lam, exacto = DENSIDADES[densidad]
    x = np.linspace(0, 1, 400)
    bordes = np.linspace(0, 1, n + 1); medios = (bordes[:-1] + bordes[1:]) / 2; dx = 1 / n
    izq = bordes[:-1]                      # altura tomada en el borde izquierdo de cada pedacito
    suma = np.sum(lam(izq) * dx)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.bar(medios, lam(izq), width=dx, color="C0", alpha=0.35, edgecolor="C0", label="pedacitos dQ = λ(x)·dx")
    ax.plot(x, lam(x), "k", lw=2.5, label="λ(x)")
    ax.set_xlabel("x / L"); ax.set_ylabel("λ / λ₀"); ax.legend(fontsize=9)
    ax.set_title(f"suma con n = {n}: {suma:.4f}    integral exacta: {exacto:.4f}   (en unidades de λ₀L)", fontsize=10)
    plt.show()

dibujar_pedacitos()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_pedacitos, densidad=Dropdown(options=list(DENSIDADES)),
         n=IntSlider(min=1, max=60, step=1, value=8, description="pedacitos n"));
```

## Ejercicios

**1 ★.** Calcula $\int_0^2(3x^2-x)\,dx$ y $\int_0^{\pi}\sin x\,dx$.

<details>
<summary>Solución completa</summary>

$\left[x^3-\frac{x^2}2\right]_0^2=8-2=6$. $\left[-\cos x\right]_0^\pi=1+1=2$.

</details>

**2 ★★.** Una barra de $2$ m tiene densidad de masa $\rho(x)=3+x^2$ kg/m. Halla su masa y la posición de su centro de masa,
$\bar x=\frac1M\int x\,dm$.

<details>
<summary>Pista 1</summary>

$dm=\rho(x)\,dx$. Necesitas $\int_0^2(3+x^2)dx$ y $\int_0^2x(3+x^2)dx$.

</details>

<details>
<summary>Solución completa</summary>

$M=6+\frac83=\frac{26}{3}$ kg. $\int_0^2(3x+x^3)dx=6+4=10$, así que $\bar x=\frac{10}{26/3}=1.15$ m (más allá del centro: la barra es más densa al final).

</details>

**3 ★★.** Calcula $\int_0^a\frac{z\,dz}{(z^2+b^2)^{3/2}}$ (aparece en el campo de un disco cargado).

<details>
<summary>Pista 1</summary>

$u=z^2+b^2$, $du=2z\,dz$.

</details>

<details>
<summary>Solución completa</summary>

$\frac12\int_{b^2}^{a^2+b^2}u^{-3/2}du=\left[-u^{-1/2}\right]_{b^2}^{a^2+b^2}=\frac1b-\frac{1}{\sqrt{a^2+b^2}}$.

</details>

## Quiz de control

```{quiz} Kit de integrales
? ¿Cuánto vale $\int_1^e\frac{dx}{x}$?
= 1
> $\ln e-\ln1=1$.

? Para la carga de un disco con densidad $\sigma(r)$, el pedacito natural es:
- [x] un anillo de área $2\pi r\,dr$
- [ ] un cuadradito $dx\,dy$ :: Sirve, pero con simetría circular los anillos dejan una sola integral.
- [ ] un segmento $dr$ :: Falta multiplicar por la circunferencia del anillo.
> $dq=\sigma(r)\,2\pi r\,dr$.

? ¿Cuánto vale $\int_{-2}^{2}x^3\cos x\,dx$?
= 0 ~ 1e-9
> El integrando es impar y el intervalo es simétrico.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
