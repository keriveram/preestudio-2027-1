# Mini-repaso: álgebra

**Por qué importa este semestre.** La mitad de los errores en Cálculo Integral son de álgebra:
fracciones parciales, completar cuadrados antes de una sustitución trigonométrica, simplificar
exponentes. En Probabilidad se manipulan sumas y logaritmos todo el tiempo.

## Ideas clave

- **Productos notables:** $(a\pm b)^2=a^2\pm2ab+b^2$, $a^2-b^2=(a-b)(a+b)$,
  $a^3\pm b^3=(a\pm b)(a^2\mp ab+b^2)$.
- **Completar el cuadrado:** $x^2+bx+c=\left(x+\frac b2\right)^2+c-\frac{b^2}{4}$.
- **Fracciones:** $\frac ab\pm\frac cd=\frac{ad\pm bc}{bd}$. Nunca $\frac{a}{b+c}=\frac ab+\frac ac$.
- **Exponentes:** $a^ma^n=a^{m+n}$, $(a^m)^n=a^{mn}$, $a^{-n}=1/a^n$, $a^{1/n}=\sqrt[n]a$.
- **Logaritmos:** $\ln(ab)=\ln a+\ln b$, $\ln(a/b)=\ln a-\ln b$, $\ln(a^p)=p\ln a$,
  $e^{\ln x}=x$, $\ln(e^x)=x$. Nunca $\ln(a+b)=\ln a+\ln b$.
- **División de polinomios:** si el grado del numerador es $\ge$ que el del denominador,
  primero se divide: $\frac{x^2+1}{x-1}=x+1+\frac{2}{x-1}$.
- **Desigualdades:** al multiplicar por un negativo se invierte el sentido; $|x-a|<r$ significa
  $a-r<x<a+r$.

## Ejemplos

**Ejemplo 1** (completar el cuadrado). $2x^2-8x+11=2(x^2-4x)+11=2[(x-2)^2-4]+11=2(x-2)^2+3.$

**Ejemplo 2** (fracciones parciales, adelanto). Buscar $A,B$ con
$\frac{1}{x(x+1)}=\frac Ax+\frac{B}{x+1}$: multiplicando, $1=A(x+1)+Bx$. Con $x=0$: $A=1$; con
$x=-1$: $B=-1$. Así $\frac{1}{x(x+1)}=\frac1x-\frac1{x+1}$.

**Ejemplo 3** (despejar con logaritmos). Decaimiento: $N=N_0e^{-t/\tau}$. ¿Cuándo queda la
mitad? $\frac12=e^{-t/\tau}\Rightarrow t=\tau\ln2$ (la vida media).

## Visualización: completar el cuadrado mueve la parábola

```{code-cell}
:tags: [hide-input]
def dibujar_parabola(b=-4.0, c=7.0):
    x = np.linspace(-8, 8, 400)
    h, k = -b/2, c - b**2/4
    plt.plot(x, x**2 + b*x + c, label=f"x² + ({b:.1f})x + {c:.1f}")
    plt.plot([h], [k], "o", color="C3", label=f"vértice ({h:.2f}, {k:.2f})")
    plt.axhline(0, color="k", lw=0.8)
    plt.ylim(-10, 30); plt.xlabel("x"); plt.ylabel("y")
    plt.title(f"= (x − {h:.2f})² + {k:.2f}")
    plt.legend(); plt.show()

dibujar_parabola()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_parabola, b=(-8.0, 8.0, 0.5), c=(-5.0, 15.0, 0.5));
```

Si el vértice queda por encima del eje $x$ ($k>0$), el polinomio no tiene raíces reales: es un
**cuadrático irreducible** (importante en fracciones parciales).

## Ejercicios

**1 ★.** Simplifica $\dfrac{x^2-1}{x^2+2x+1}$.

<details>
<summary>Solución completa</summary>

$\frac{(x-1)(x+1)}{(x+1)^2}=\frac{x-1}{x+1}$ (para $x\neq-1$).

</details>

**2 ★★.** Escribe $\dfrac{3x+5}{(x-1)(x+3)}$ como suma de fracciones simples.

<details>
<summary>Pista 1</summary>

$\frac{A}{x-1}+\frac{B}{x+3}$; multiplica todo por $(x-1)(x+3)$.

</details>

<details>
<summary>Pista 2</summary>

Evalúa en $x=1$ y en $x=-3$.

</details>

<details>
<summary>Solución completa</summary>

$3x+5=A(x+3)+B(x-1)$. Con $x=1$: $8=4A$, $A=2$. Con $x=-3$: $-4=-4B$, $B=1$.
Resultado: $\frac{2}{x-1}+\frac{1}{x+3}$.

</details>

**3 ★★.** Resuelve $\ln(x)+\ln(x-2)=\ln 3$.

<details>
<summary>Pista 1</summary>

Junta los logaritmos de la izquierda en uno solo. Cuidado con el dominio.

</details>

<details>
<summary>Solución completa</summary>

$\ln[x(x-2)]=\ln3\Rightarrow x^2-2x-3=0\Rightarrow x=3$ o $x=-1$. Solo $x=3$ está en el dominio
($x>2$).

</details>

## Quiz de control

```{quiz} Álgebra
? Si $\ln y = 2\ln x - \ln 3$, entonces $y$ es:
- [x] $x^2/3$
- [ ] $2x-3$ :: Los logaritmos no se "cancelan" así: usa las leyes de los logaritmos.
- [ ] $x^2-3$
> $2\ln x-\ln3=\ln(x^2/3)$.

? ¿Cuál es el valor mínimo de $x^2-6x+10$?
= 1
> $(x-3)^2+1$, mínimo en $x=3$.

? $\dfrac{x^3+1}{x+1}$ es igual a (para $x\neq-1$):
- [x] $x^2-x+1$
- [ ] $x^2+1$
- [ ] $x^2+x+1$ :: Revisa la fórmula de la suma de cubos.
> $a^3+b^3=(a+b)(a^2-ab+b^2)$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
