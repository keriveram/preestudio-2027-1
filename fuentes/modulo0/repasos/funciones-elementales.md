# Mini-repaso: funciones elementales y sus gráficas

**Por qué importa este semestre.** En Cálculo Integral, integrar es "derivar al revés": hay que reconocer de un
vistazo que $\frac{1}{1+x^2}$ es la derivada de $\arctan x$ o que $\frac{1}{x}$ es la de $\ln|x|$. En Probabilidad, las densidades son
exponenciales, funciones a trozos y campanas que se corren y se estiran. Y en todas las materias, antes de calcular
conviene **dibujar**. Este repaso toma unos 30 minutos.

## Ideas clave

- **Exponencial y logaritmo.** $e^x>0$ siempre, crece más rápido que cualquier potencia; $\ln x$ solo existe para $x>0$,
  crece más lento que cualquier potencia, y son inversas: $\ln(e^x)=x$, $e^{\ln x}=x$. Reglas: $\ln(ab)=\ln a+\ln b$,
  $\ln(a^n)=n\ln a$, $a^x=e^{x\ln a}$. Derivadas: $(e^{ax})'=ae^{ax}$, $(\ln|x|)'=\frac1x$.
- **Decaimiento exponencial.** $e^{-t/\tau}$ baja a $e^{-1}\approx0.37$ en $t=\tau$ y a la mitad en $t=\tau\ln2$. Aparece en el circuito RC, en
  la desintegración radiactiva y en la distribución exponencial.
- **Trigonométricas inversas** (con sus rangos, que es donde están las trampas):

| Función | Dominio | Rango | Derivada |
|---|---|---|---|
| $\arcsin x$ | $[-1,1]$ | $[-\frac\pi2,\frac\pi2]$ | $\frac{1}{\sqrt{1-x^2}}$ |
| $\arccos x$ | $[-1,1]$ | $[0,\pi]$ | $-\frac{1}{\sqrt{1-x^2}}$ |
| $\arctan x$ | todo $\mathbb R$ | $(-\frac\pi2,\frac\pi2)$ | $\frac{1}{1+x^2}$ |

- **Valor absoluto y funciones a trozos.** $|x|=x$ si $x\ge0$ y $-x$ si $x<0$. Para integrar o derivar una función a trozos, se
  trabaja **trozo por trozo** y se revisan los puntos de empalme.
- **Transformaciones de gráficas.** A partir de $y=f(x)$:
  $f(x-c)$ corre la gráfica $c$ a la **derecha**; $f(x)+d$ la sube $d$; $a\,f(x)$ la estira verticalmente (y la refleja si $a<0$);
  $f(bx)$ la **comprime** horizontalmente por un factor $b$. Ejemplo clave: $e^{-(x-\mu)^2/(2\sigma^2)}$ es la campana $e^{-x^2/2}$ corrida a $\mu$ y
  ensanchada por $\sigma$ (la normal de Probabilidad).

## Ejemplos

**Ejemplo 1.** $\arcsin(\sin\frac{5\pi}{6})$ **no** es $\frac{5\pi}{6}$: $\sin\frac{5\pi}6=\frac12$ y $\arcsin\frac12=\frac\pi6$, porque el rango de $\arcsin$ es $[-\frac\pi2,\frac\pi2]$.

**Ejemplo 2.** Resolver $3e^{-2t}=1$: $e^{-2t}=\frac13\Rightarrow-2t=\ln\frac13=-\ln3\Rightarrow t=\frac{\ln3}{2}\approx0.55$.

**Ejemplo 3** (lo que se usa en Integral). $\int\frac{dx}{1+x^2}=\arctan x+C$ y $\int_0^1\frac{dx}{1+x^2}=\arctan1-\arctan0=\frac\pi4$. Reconocer la derivada es todo el
trabajo.

## Visualización: transformar una gráfica

Escoge una función base y aplica $y=a\,f\big(b(x-c)\big)+d$. La curva gris es la original.

```{code-cell}
:tags: [hide-input]
BASES = {"e^x": np.exp, "ln x": lambda x: np.log(np.where(x > 0, x, np.nan)), "arctan x": np.arctan,
         "|x|": np.abs, "e^(−x²/2)": lambda x: np.exp(-x**2 / 2), "sen x": np.sin}

def dibujar_transformacion(base="e^(−x²/2)", a=1.0, b=1.0, c=0.0, d=0.0):
    f = BASES[base]
    x = np.linspace(-6, 6, 1201)
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    with np.errstate(invalid="ignore", divide="ignore"):
        ax.plot(x, f(x), color="0.65", lw=2, label=f"y = {base}")
        ax.plot(x, a * f(b * (x - c)) + d, "C0", lw=2.5, label="y = a·f(b(x − c)) + d")
    ax.axhline(0, color="0.5", lw=0.8); ax.axvline(0, color="0.5", lw=0.8)
    ax.set_ylim(-4, 4); ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper left", fontsize=9)
    ax.set_title(f"a = {a:.1f}, b = {b:.1f}, c = {c:.1f}, d = {d:.1f}", fontsize=10)
    plt.show()

dibujar_transformacion(a=2.0, b=0.5, c=1.5)
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_transformacion, base=Dropdown(options=list(BASES)),
         a=FloatSlider(min=-3, max=3, step=0.1, value=1.0), b=FloatSlider(min=0.2, max=3, step=0.1, value=1.0),
         c=FloatSlider(min=-3, max=3, step=0.1, value=0.0), d=FloatSlider(min=-3, max=3, step=0.1, value=0.0));
```

## Ejercicios

**1 ★.** Simplifica $\ln(e^3\sqrt e)$ y $e^{2\ln5}$.

<details>
<summary>Solución completa</summary>

$\ln(e^{3.5})=3.5$; $e^{2\ln5}=e^{\ln25}=25$.

</details>

**2 ★★.** Un condensador se descarga como $V(t)=12e^{-t/0.5}$ (con $t$ en segundos). ¿En qué instante vale $3$ V? ¿Cuánto tarda en
bajar a la mitad?

<details>
<summary>Pista 1</summary>

Despeja la exponencial y toma logaritmo natural en ambos lados.

</details>

<details>
<summary>Solución completa</summary>

$e^{-2t}=\frac14\Rightarrow t=\frac{\ln4}{2}=0.69$ s. A la mitad: $t=0.5\ln2=0.35$ s (la "vida media" $\tau\ln2$).

</details>

**3 ★★.** Dibuja $f(x)=|x-2|-1$ y calcula $\int_0^4f(x)\,dx$ por áreas.

<details>
<summary>Pista 1</summary>

Es la "V" de $|x|$ corrida 2 a la derecha y 1 hacia abajo. Corta el eje en $x=1$ y $x=3$.

</details>

<details>
<summary>Solución completa</summary>

Entre $0$ y $1$: triángulo arriba de área $\frac12$. Entre $1$ y $3$: triángulo abajo de área $1$ (cuenta negativa). Entre $3$ y $4$: $\frac12$.
Total: $\frac12-1+\frac12=0$.

</details>

## Quiz de control

```{quiz} Funciones elementales
? ¿Cuánto vale $\arccos(-1)$?
= pi | π
> El rango de $\arccos$ es $[0,\pi]$ y $\cos\pi=-1$.

? La gráfica de $y=e^{-(x-3)}$ es la de $y=e^{-x}$:
- [x] corrida 3 unidades a la derecha
- [ ] corrida 3 unidades a la izquierda :: $f(x-c)$ con $c>0$ corre a la derecha.
- [ ] estirada por un factor 3 :: Un factor multiplicaría a $x$ o a $f$.
> Reemplazar $x$ por $x-3$ corre la gráfica a la derecha.

? ¿Cuál es la derivada de $\arctan(2x)$?
- [x] $\dfrac{2}{1+4x^2}$
- [ ] $\dfrac{1}{1+4x^2}$ :: Falta la regla de la cadena: multiplicar por 2.
- [ ] $\dfrac{2}{1+2x^2}$ :: $(2x)^2=4x^2$.
> $\frac{1}{1+(2x)^2}\cdot2$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
