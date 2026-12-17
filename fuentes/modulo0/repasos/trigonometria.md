# Mini-repaso: trigonometría

**Por qué importa este semestre.** Las integrales trigonométricas y la sustitución
trigonométrica de Cálculo Integral son pura identidad. En Oscilaciones todo es seno y coseno, y
sumar oscilaciones es usar fórmulas de suma de ángulos.

## Ideas clave

- **Radianes:** un ángulo de $\theta$ radianes subtiende un arco de longitud $\theta$ en el
  círculo de radio 1. $180°=\pi$. En cálculo **siempre** radianes.
- **Círculo unitario:** el punto a ángulo $\theta$ es $(\cos\theta,\sin\theta)$. Valores clave:

| $\theta$ | $0$ | $\pi/6$ | $\pi/4$ | $\pi/3$ | $\pi/2$ | $\pi$ |
|---|---|---|---|---|---|---|
| $\sin\theta$ | $0$ | $1/2$ | $\sqrt2/2$ | $\sqrt3/2$ | $1$ | $0$ |
| $\cos\theta$ | $1$ | $\sqrt3/2$ | $\sqrt2/2$ | $1/2$ | $0$ | $-1$ |

- **Identidades que se usan todo el semestre:**

$$
\sin^2\theta+\cos^2\theta=1,\qquad 1+\tan^2\theta=\sec^2\theta,
$$

$$
\sin 2\theta=2\sin\theta\cos\theta,\qquad \cos2\theta=\cos^2\theta-\sin^2\theta,
$$

$$
\sin^2\theta=\frac{1-\cos2\theta}{2},\qquad \cos^2\theta=\frac{1+\cos2\theta}{2},
$$

$$
\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b,\qquad \cos(a\pm b)=\cos a\cos b\mp\sin a\sin b .
$$

- **Producto a suma** (clave para Fourier):
  $\sin a\sin b=\tfrac12[\cos(a-b)-\cos(a+b)]$, $\cos a\cos b=\tfrac12[\cos(a-b)+\cos(a+b)]$,
  $\sin a\cos b=\tfrac12[\sin(a-b)+\sin(a+b)]$.
- **Oscilaciones:** $A\sin(\omega t+\varphi)$ tiene amplitud $A$, frecuencia angular $\omega$,
  periodo $T=2\pi/\omega$, frecuencia $f=1/T$ y fase $\varphi$.
- **Inversas:** $\arcsin:[-1,1]\to[-\frac\pi2,\frac\pi2]$, $\arctan:\mathbb R\to(-\frac\pi2,\frac\pi2)$.

## Ejemplos

**Ejemplo 1.** Escribir $3\cos t+4\sin t$ como $A\cos(t-\varphi)$: $A\cos(t-\varphi)
=A\cos\varphi\cos t+A\sin\varphi\sin t$, así que $A\cos\varphi=3$, $A\sin\varphi=4$:
$A=5$, $\varphi=\arctan(4/3)\approx0.927$ rad.

**Ejemplo 2.** Si $\sin\theta = x/3$ (con $\theta$ en el primer cuadrante), dibujando el
triángulo: cateto opuesto $x$, hipotenusa 3, adyacente $\sqrt{9-x^2}$. Entonces
$\cos\theta=\frac{\sqrt{9-x^2}}{3}$ y $\tan\theta=\frac{x}{\sqrt{9-x^2}}$. (Esto es la
sustitución trigonométrica.)

## Visualización: suma de seno y coseno

$a\cos t+b\sin t$ siempre es **una sola** sinusoide de amplitud $\sqrt{a^2+b^2}$.

```{code-cell}
:tags: [hide-input]
def dibujar_suma(a=3.0, b=4.0):
    t = np.linspace(0, 4*np.pi, 500)
    A, fi = np.hypot(a, b), np.arctan2(b, a)
    plt.plot(t, a*np.cos(t), alpha=0.5, label=f"{a:.1f} cos t")
    plt.plot(t, b*np.sin(t), alpha=0.5, label=f"{b:.1f} sin t")
    plt.plot(t, a*np.cos(t) + b*np.sin(t), lw=2.5, label=f"suma = {A:.2f} cos(t − {fi:.2f})")
    plt.xlabel("t (rad)"); plt.ylabel("valor"); plt.ylim(-7, 7)
    plt.legend(loc="upper right", fontsize=9); plt.show()

dibujar_suma()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_suma, a=(-5.0, 5.0, 0.1), b=(-5.0, 5.0, 0.1));
```

## Ejercicios

**1 ★.** Calcula $\cos(\pi/12)$ usando $\pi/12=\pi/3-\pi/4$.

<details>
<summary>Pista 1</summary>

$\cos(a-b)=\cos a\cos b+\sin a\sin b$.

</details>

<details>
<summary>Solución completa</summary>

$\frac12\cdot\frac{\sqrt2}{2}+\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}=\frac{\sqrt2+\sqrt6}{4}\approx0.966$.

</details>

**2 ★★.** Reescribe $\sin^4 x$ sin potencias (solo cosenos de múltiplos de $x$).

<details>
<summary>Pista 1</summary>

$\sin^4x=(\sin^2x)^2$ y usa $\sin^2 x=\frac{1-\cos2x}{2}$.

</details>

<details>
<summary>Pista 2</summary>

Aparece $\cos^2 2x$: vuelve a usar la fórmula de ángulo doble con $4x$.

</details>

<details>
<summary>Solución completa</summary>

$\sin^4x=\frac{1-2\cos2x+\cos^22x}{4}=\frac14-\frac12\cos2x+\frac18(1+\cos4x)
=\frac38-\frac12\cos2x+\frac18\cos4x.$

</details>

**3 ★★.** Si $x=2\tan\theta$, expresa $\sqrt{4+x^2}$ y $\sin\theta$ en términos de $x$.

<details>
<summary>Pista 1</summary>

$4+4\tan^2\theta=4\sec^2\theta$. Para $\sin\theta$ dibuja el triángulo con opuesto $x$ y
adyacente 2.

</details>

<details>
<summary>Solución completa</summary>

$\sqrt{4+x^2}=2\sec\theta$ y $\sin\theta=\dfrac{x}{\sqrt{4+x^2}}$.

</details>

## Quiz de control

```{quiz} Trigonometría
? ¿Cuál es el periodo de $\cos(2\pi t/5)$?
= 5
> $T=2\pi/\omega$ con $\omega=2\pi/5$.

? $\sin a \sin b$ es igual a:
- [x] $\tfrac12[\cos(a-b)-\cos(a+b)]$
- [ ] $\tfrac12[\cos(a+b)-\cos(a-b)]$ :: Revisa el signo con $a=b$: $\sin^2a\ge0$.
- [ ] $\sin(ab)$
> Sale de restar $\cos(a+b)$ a $\cos(a-b)$.

? ¿Cuánto vale $\arctan(1)$ (en radianes)?
= pi/4 | π/4
> $\tan(\pi/4)=1$ y $\pi/4\in(-\pi/2,\pi/2)$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
