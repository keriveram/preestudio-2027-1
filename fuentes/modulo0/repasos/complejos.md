# Mini-repaso: números complejos

**Por qué importa este semestre.** En Oscilaciones se escribe $x(t)=\mathrm{Re}\,(Ae^{i\omega t})$
porque derivar una exponencial es multiplicar por $i\omega$: las ecuaciones diferenciales se
vuelven álgebra. Lo mismo pasa con los circuitos de corriente alterna en E&M (impedancias).
Este repaso es corto; el pre-módulo [P1 de Oscilaciones](../../oscilaciones/p1-complejos-fasores.ipynb)
lo profundiza.

## Ideas clave

- $z=a+bi$ con $i^2=-1$. Parte real $a=\mathrm{Re}\,z$, imaginaria $b=\mathrm{Im}\,z$.
  Conjugado $\bar z=a-bi$. Módulo $|z|=\sqrt{a^2+b^2}=\sqrt{z\bar z}$.
- **Forma polar:** $z=r(\cos\theta+i\sin\theta)=re^{i\theta}$ con $r=|z|$ y
  $\theta=\arg z$ (ángulo con el eje real).
- **Fórmula de Euler:** $e^{i\theta}=\cos\theta+i\sin\theta$. De ahí
  $\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}{2}$ y $\sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}$.
- **Multiplicar** suma ángulos y multiplica módulos: $r_1e^{i\theta_1}\cdot r_2e^{i\theta_2}
  =r_1r_2e^{i(\theta_1+\theta_2)}$. Multiplicar por $i=e^{i\pi/2}$ es **rotar 90°**.
- **Dividir:** $\frac{1}{a+bi}=\frac{a-bi}{a^2+b^2}$.
- **Potencias y raíces:** $(re^{i\theta})^n=r^ne^{in\theta}$ (De Moivre). Las $n$ raíces de
  $z^n=1$ son $e^{2\pi ik/n}$, $k=0,\dots,n-1$.

## Ejemplos

**Ejemplo 1.** $\frac{2+i}{1-i}=\frac{(2+i)(1+i)}{(1-i)(1+i)}=\frac{2+3i+i^2}{2}=\frac{1+3i}{2}$.

**Ejemplo 2.** $z=-1+i\sqrt3$: $r=2$, $\theta=2\pi/3$. Entonces
$z^3=8e^{i2\pi}=8$.

**Ejemplo 3** (lo que se usa en Oscilaciones). Si $x=e^{i\omega t}$, entonces
$\dot x=i\omega x$ y $\ddot x=-\omega^2x$: la ecuación $\ddot x+\omega^2x=0$ se cumple sola.

## Visualización: $e^{i\omega t}$ es un punto que gira

La proyección sobre el eje real es $\cos\omega t$: una oscilación es la sombra de un giro.

```{code-cell}
:tags: [hide-input]
def dibujar_giro(t=1.0, w=1.0):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    th = np.linspace(0, 2*np.pi, 300)
    z = np.exp(1j*w*t)
    ax1.plot(np.cos(th), np.sin(th), color="0.7")
    ax1.quiver(0, 0, z.real, z.imag, angles="xy", scale_units="xy", scale=1, color="C3")
    ax1.plot([z.real, z.real], [0, z.imag], "k:", lw=1)
    ax1.plot(z.real, 0, "o", color="C0")
    ax1.set_xlim(-1.3, 1.3); ax1.set_ylim(-1.3, 1.3); ax1.set_aspect("equal")
    ax1.set_xlabel("Re"); ax1.set_ylabel("Im"); ax1.set_title(f"e^(i·{w:.1f}·{t:.2f})")
    ts = np.linspace(0, 10, 400)
    ax2.plot(ts, np.cos(w*ts), color="C0", label="Re = cos(ωt)")
    ax2.plot(t, np.cos(w*t), "o", color="C3")
    ax2.set_xlabel("t"); ax2.set_ylabel("Re z"); ax2.legend(loc="upper right")
    plt.show()

dibujar_giro()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_giro, t=(0.0, 10.0, 0.05), w=(0.2, 3.0, 0.1));
```

## Ejercicios

**1 ★.** Calcula $(3+2i)(1-4i)$ y $|3+2i|$.

<details>
<summary>Solución completa</summary>

$(3+2i)(1-4i)=3-12i+2i-8i^2=11-10i$. $|3+2i|=\sqrt{13}$.

</details>

**2 ★★.** Escribe $\sqrt3+i$ en forma polar y calcula $(\sqrt3+i)^6$.

<details>
<summary>Pista 1</summary>

$r=2$; el ángulo cumple $\tan\theta=1/\sqrt3$.

</details>

<details>
<summary>Solución completa</summary>

$\sqrt3+i=2e^{i\pi/6}$, así que $(\sqrt3+i)^6=64e^{i\pi}=-64$.

</details>

**3 ★★.** Usa Euler para demostrar que $\cos^2\theta=\frac{1+\cos2\theta}{2}$.

<details>
<summary>Pista 1</summary>

Eleva $\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}{2}$ al cuadrado.

</details>

<details>
<summary>Solución completa</summary>

$\cos^2\theta=\frac{e^{2i\theta}+2+e^{-2i\theta}}{4}=\frac{2\cos2\theta+2}{4}=\frac{1+\cos2\theta}{2}$.

</details>

## Quiz de control

```{quiz} Números complejos
? ¿Cuánto vale $i^{7}$?
- [x] $-i$
- [ ] $i$
- [ ] $-1$
> $i^7=i^4\cdot i^3=1\cdot(-i)$.

? ¿Cuál es el argumento de $-2i$ (en $(-\pi,\pi]$)?
= -pi/2 | −π/2
> El punto $(0,-2)$ está sobre el eje imaginario negativo.

? Multiplicar un complejo por $e^{i\pi/3}$:
- [x] lo rota 60° sin cambiar su módulo.
- [ ] duplica su módulo.
- [ ] lo refleja respecto al eje real. :: Eso hace el conjugado.
> $|e^{i\pi/3}|=1$ y su argumento es $\pi/3=60°$.
```

[← Volver al diagnóstico](../diagnostico-general.ipynb) · [Índice de repasos](index.md)
