# P1 · Pre-módulo: números complejos y fasores

**Tiempo estimado:** 2 h · **Prerrequisitos:** [mini-repaso de complejos](../modulo0/repasos/complejos.ipynb) y la sección de complejos de
[Antes de empezar](nivelacion.ipynb).
**Al terminar podrás:** pasar un complejo entre forma binómica y polar, usar la fórmula de Euler para manipular senos y cosenos,
representar una oscilación con un fasor y sumar oscilaciones de la misma frecuencia sumando números complejos.

## La idea · 🟢 NÚCLEO

Sumar $3\cos(\omega t)+4\cos(\omega t+60°)$ con identidades trigonométricas es una pesadilla. Con complejos es una suma de dos flechas.
La idea es que una oscilación $A\cos(\omega t+\varphi)$ es la **sombra** (la proyección sobre el eje real) de un vector de largo $A$ que gira con
velocidad angular $\omega$ en el plano complejo:

$$
A\cos(\omega t+\varphi)=\operatorname{Re}\left(Ae^{i(\omega t+\varphi)}\right)=\operatorname{Re}\left(\tilde A\,e^{i\omega t}\right),\qquad\tilde A=Ae^{i\varphi}.
$$

El número complejo $\tilde A$ se llama **fasor**: guarda la amplitud (su módulo) y la fase (su argumento). Como todas las oscilaciones de la misma
frecuencia giran juntas, sumarlas es sumar sus fasores. Y como derivar $e^{i\omega t}$ es multiplicar por $i\omega$, las ecuaciones diferenciales
de este curso se vuelven álgebra (P2). Es la herramienta que más vas a usar en el semestre.

## 1. Formas de un complejo · 🟢 NÚCLEO

$$
z=a+bi=r(\cos\theta+i\sin\theta)=re^{i\theta},\qquad r=|z|=\sqrt{a^2+b^2},\quad\theta=\arg z,\quad a=r\cos\theta,\ b=r\sin\theta.
$$

Para hallar $\theta$, **no** basta con $\arctan(b/a)$: hay que mirar el cuadrante. $-1-i$ tiene $\arctan1=45°$, pero está en el tercer cuadrante:
$\theta=-135°$ (o $225°$). En Python, `np.angle(z)` lo hace bien.

**Operaciones.** Sumar: en binómica, componente a componente. Multiplicar: en polar, **se multiplican los módulos y se suman los
ángulos**. Conjugado: $\bar z=a-bi=re^{-i\theta}$, y $z\bar z=|z|^2$. Dividir: $\frac{z_1}{z_2}=\frac{r_1}{r_2}e^{i(\theta_1-\theta_2)}$.

**Euler en las dos direcciones.**

$$
e^{i\theta}=\cos\theta+i\sin\theta,\qquad\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}{2},\qquad\sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}.
$$

> 🔗 **Conexión con Cálculo Integral.** La fórmula de Euler no es una definición caída del cielo: sale de sumar las series de Taylor de
> $e^x$, $\cos x$ y $\sin x$ con $x=i\theta$, como se hace en la [U5B de Integral](../integral/u5b-potencias-taylor.ipynb).

### Ejemplo 1 (identidades gratis)

$e^{i(a+b)}=e^{ia}e^{ib}$. Desarrollando las dos partes y comparando reales e imaginarias:
$\cos(a+b)=\cos a\cos b-\sin a\sin b$ y $\sin(a+b)=\sin a\cos b+\cos a\sin b$. Ya no hay que memorizarlas.

### Ejemplo 2 (potencias)

$(1+i)^8=(\sqrt2e^{i\pi/4})^8=16e^{2\pi i}=16$. En binómica serían ocho multiplicaciones.

## 2. Fasores · 🟢 NÚCLEO

**Receta.** Para trabajar con oscilaciones de frecuencia $\omega$:

1. Escribe cada una como $A\cos(\omega t+\varphi)$ (un seno es un coseno atrasado $90°$: $\sin x=\cos(x-\frac\pi2)$).
2. Su fasor es $\tilde A=Ae^{i\varphi}$.
3. Opera con los fasores (sumar, multiplicar por constantes, derivar = multiplicar por $i\omega$).
4. El resultado es $\operatorname{Re}(\tilde Re^{i\omega t})=|\tilde R|\cos(\omega t+\arg\tilde R)$.

**Por qué funciona.** Tomar la parte real es **lineal**: $\operatorname{Re}(z_1)+\operatorname{Re}(z_2)=\operatorname{Re}(z_1+z_2)$ y $\operatorname{Re}(cz)=c\operatorname{Re}(z)$ si $c$ es real. Y la derivada también:
$\frac{d}{dt}\operatorname{Re}(\tilde Ae^{i\omega t})=\operatorname{Re}(i\omega\tilde Ae^{i\omega t})$. Lo que **no** se puede hacer es multiplicar dos oscilaciones con fasores:
$\operatorname{Re}(z_1)\operatorname{Re}(z_2)\neq\operatorname{Re}(z_1z_2)$ (ejercicio 6).

### Ejemplo 3 (suma de dos oscilaciones)

$x=3\cos(\omega t)+4\cos(\omega t+\frac\pi2)$. Fasores: $3$ y $4i$. Suma: $3+4i=5e^{i\,0.927}$. Resultado: $x=5\cos(\omega t+53.1°)$. Las dos
oscilaciones están desfasadas un cuarto de período, y la amplitud de la suma es $\sqrt{3^2+4^2}$, no $3+4$.

### Ejemplo 4 (derivar)

Si $x=2\cos(5t+0.3)$, la velocidad tiene fasor $i\omega\tilde A=5i\cdot2e^{0.3i}=10e^{i(0.3+\pi/2)}$: $v=10\cos(5t+0.3+\frac\pi2)=-10\sin(5t+0.3)$ ✓. **La
velocidad va adelantada un cuarto de período** respecto a la posición; la aceleración, medio período (opuesta).

### Ejemplo 5 (interferencia de dos fuentes)

Dos ondas de igual amplitud $A$ llegan a un punto con un desfase $\delta$: fasores $A$ y $Ae^{i\delta}$. Suma: $A(1+e^{i\delta})=Ae^{i\delta/2}\cdot2\cos\frac\delta2$.
Amplitud $2A|\cos\frac\delta2|$: el doble si están en fase ($\delta=0$), cero si están en oposición ($\delta=\pi$). Es la base de la interferencia de la
[U10](u10-ondas-em.ipynb).

> 🔗 **Conexión con Electricidad y Magnetismo.** Los circuitos de corriente alterna se analizan exactamente así: el voltaje
> y la corriente son fasores y cada elemento tiene una **impedancia** compleja ($R$, $i\omega L$, $\frac{1}{i\omega C}$). Lo usa la
> [U10 de E&M](../em/u10-circuitos-rl-lc-rlc.ipynb).

## Simulación: sumar fasores

Dos oscilaciones de la misma frecuencia ($\omega=1$), con amplitudes y fases que puedes cambiar. A la izquierda, los fasores en el plano complejo
(rojo, azul) y su suma (negro), en el instante $t$; a la derecha, las oscilaciones en el tiempo. La suma de las sombras es la sombra de la suma.

```{code-cell}
:tags: [hide-input]
def dibujar_fasores(A1=3.0, fase1=0.0, A2=4.0, fase2=90.0, t=0.0):
    z1 = A1 * np.exp(1j * np.radians(fase1)); z2 = A2 * np.exp(1j * np.radians(fase2))
    giro = np.exp(1j * t); w1, w2 = z1 * giro, z2 * giro; s = w1 + w2
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 5), gridspec_kw={"width_ratios": [1, 1.5]})
    R = A1 + A2 + 0.5
    a1.annotate("", xy=(w1.real, w1.imag), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="C3", lw=2.5))
    a1.annotate("", xy=(s.real, s.imag), xytext=(w1.real, w1.imag), arrowprops=dict(arrowstyle="->", color="C0", lw=2.5))
    a1.annotate("", xy=(s.real, s.imag), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="k", lw=3))
    a1.plot([s.real, s.real], [0, s.imag], "k:", lw=1); a1.plot(s.real, 0, "ko")
    a1.add_patch(plt.Circle((0, 0), abs(s), fill=False, color="0.7", ls="--"))
    a1.set_xlim(-R, R); a1.set_ylim(-R, R); a1.set_aspect("equal")
    a1.axhline(0, color="0.5", lw=0.8); a1.axvline(0, color="0.5", lw=0.8)
    a1.set_xlabel("Re"); a1.set_ylabel("Im")
    a1.set_title(f"suma: |A| = {abs(s):.2f}, fase = {np.degrees(np.angle(z1 + z2)):.1f}°", fontsize=10)
    tt = np.linspace(0, 4 * np.pi, 800)
    a2.plot(tt, (z1 * np.exp(1j * tt)).real, "C3", lw=1.5, label=f"{A1:.1f} cos(t + {fase1:.0f}°)")
    a2.plot(tt, (z2 * np.exp(1j * tt)).real, "C0", lw=1.5, label=f"{A2:.1f} cos(t + {fase2:.0f}°)")
    a2.plot(tt, ((z1 + z2) * np.exp(1j * tt)).real, "k", lw=2.5, label="suma")
    a2.axvline(t, color="C2", ls="--"); a2.axhline(0, color="0.5", lw=0.8)
    a2.set_xlabel("t (s), con ω = 1 rad/s"); a2.set_ylabel("x"); a2.legend(fontsize=8, loc="upper right")
    plt.tight_layout(); plt.show()

dibujar_fasores()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_fasores, A1=FloatSlider(min=0, max=5, step=0.5, value=3, description="A₁"),
         fase1=FloatSlider(min=-180, max=180, step=15, value=0, description="φ₁ (°)"),
         A2=FloatSlider(min=0, max=5, step=0.5, value=4, description="A₂"),
         fase2=FloatSlider(min=-180, max=180, step=15, value=90, description="φ₂ (°)"),
         t=FloatSlider(min=0, max=4 * np.pi, step=0.1, value=0, description="t"));
```

**Para explorar:**

1. Con $\varphi_2=\varphi_1$ las amplitudes se suman ($7$); con $\varphi_2=\varphi_1+180°$ se restan ($1$). Interferencia constructiva y destructiva.
2. Mueve $t$: las tres flechas giran juntas como un bloque rígido. Por eso basta con mirar los fasores en $t=0$.
3. La proyección del punto negro sobre el eje real es la altura de la curva negra en el instante $t$.

## 3. Impedancia compleja · 🔵 PROFUNDIZACIÓN

En un circuito con fuente $\mathcal E_0\cos\omega t$, cada elemento relaciona fasores de voltaje y corriente con un número complejo, su impedancia:
$\tilde V=Z\tilde I$. Una resistencia, $Z=R$ (en fase); una bobina, $V=L\frac{dI}{dt}$, así que $Z=i\omega L$ (el voltaje adelanta $90°$); un condensador,
$I=C\frac{dV}{dt}$, así que $Z=\frac{1}{i\omega C}$ (el voltaje atrasa $90°$). En serie se suman, en paralelo se suman los inversos, como resistencias. La
"ley de Ohm compleja" convierte un circuito de alterna en uno de corriente continua con números complejos. En mecánica pasa lo mismo:
la **impedancia mecánica** $\tilde F/\tilde v$ de un oscilador aparece en la [U02](u02-forzado-resonancia.ipynb) y, para cuerdas, en la
[U09](u09-sonido.ipynb).

## Ejercicios

**1 ★.** Escribe en forma polar $z_1=-2+2i$ y $z_2=-\sqrt3-i$. Calcula $z_1z_2$ y $\frac{z_1}{z_2}$ en polar.

<details>
<summary>Solución completa</summary>

$z_1=2\sqrt2e^{i\,3\pi/4}$, $z_2=2e^{-i\,5\pi/6}$. $z_1z_2=4\sqrt2e^{-i\pi/12}$; $\frac{z_1}{z_2}=\sqrt2e^{i\,19\pi/12}=\sqrt2e^{-i\,5\pi/12}$.

</details>

**2 ★.** ¿Cuál es el fasor de $x(t)=5\sin(2t)$? ¿Y el de su aceleración?

<details>
<summary>Solución completa</summary>

$5\sin2t=5\cos(2t-\frac\pi2)$: fasor $-5i$. Aceleración: $(i\omega)^2\tilde A=-4\cdot(-5i)=20i$, es decir $a=20\cos(2t+\frac\pi2)=-20\sin2t$ ✓.

</details>

**3 ★★.** Suma $x=2\cos(\omega t)+2\cos(\omega t+120°)+2\cos(\omega t+240°)$ con fasores. ¿Qué significa el resultado? (Piensa en la red trifásica.)

<details>
<summary>Pista 1</summary>

Los tres fasores tienen el mismo módulo y están separados $120°$: dibújalos.

</details>

<details>
<summary>Solución completa</summary>

$2(1+e^{2\pi i/3}+e^{4\pi i/3})=0$ (son las raíces cúbicas de la unidad, que suman cero). Por eso en la red trifásica el cable neutro casi no lleva
corriente cuando las tres fases están balanceadas.

</details>

**4 ★★ ⏭️** *(repite el Ejemplo 3).* Escribe $\cos(\omega t)+\sqrt3\sin(\omega t)$ como $A\cos(\omega t+\varphi)$.

<details>
<summary>Solución completa</summary>

Fasores $1$ y $-\sqrt3i$; suma $1-\sqrt3i=2e^{-i\pi/3}$: $2\cos(\omega t-60°)$.

</details>

**5 ★★.** Usa Euler para escribir $\cos^3\theta$ en términos de $\cos\theta$ y $\cos3\theta$.

<details>
<summary>Pista 1</summary>

$\cos^3\theta=\left(\frac{e^{i\theta}+e^{-i\theta}}{2}\right)^3$; desarrolla con el binomio.

</details>

<details>
<summary>Solución completa</summary>

$\frac18(e^{3i\theta}+3e^{i\theta}+3e^{-i\theta}+e^{-3i\theta})=\frac14\cos3\theta+\frac34\cos\theta$. Este tipo de identidad aparece al estudiar el péndulo con
amplitud no tan pequeña: el término $\theta^3$ genera un armónico de frecuencia $3\omega$.

</details>

**6 ★★★.** La potencia en una resistencia es $P(t)=V(t)I(t)$ con $V=V_0\cos(\omega t)$, $I=I_0\cos(\omega t-\phi)$. (a) Muestra que $P\neq\operatorname{Re}(\tilde V\tilde Ie^{2i\omega t})$
en general. (b) Muestra que el **promedio** en un período es $\langle P\rangle=\frac12\operatorname{Re}(\tilde V\bar{\tilde I})=\frac12V_0I_0\cos\phi$.

<details>
<summary>Pista 1</summary>

Usa $\operatorname{Re}z=\frac{z+\bar z}{2}$ para cada factor y multiplica. Los términos con $e^{\pm2i\omega t}$ promedian cero.

</details>

<details>
<summary>Solución completa</summary>

$VI=\frac14(\tilde Ve^{i\omega t}+\bar{\tilde V}e^{-i\omega t})(\tilde Ie^{i\omega t}+\bar{\tilde I}e^{-i\omega t})=\frac12\operatorname{Re}(\tilde V\tilde Ie^{2i\omega t})+\frac12\operatorname{Re}(\tilde V\bar{\tilde I})$. El primer término oscila (no es todo
$P$, por eso (a)); su promedio es cero. Queda $\frac12\operatorname{Re}(V_0I_0e^{i\phi})=\frac12V_0I_0\cos\phi$. El $\cos\phi$ es el "factor de potencia": si la corriente
va desfasada $90°$, no se entrega potencia en promedio.

</details>

## Errores comunes

- **Ángulo en el cuadrante equivocado** al usar $\arctan(b/a)$. Dibuja el punto.
- **Olvidar convertir el seno a coseno** antes de leer la fase: $\sin\omega t$ tiene fasor $-i$, no $1$.
- **Sumar amplitudes en vez de fasores:** $3\cos\omega t+4\sin\omega t$ tiene amplitud $5$, no $7$.
- **Multiplicar oscilaciones con fasores.** Solo las operaciones lineales (sumar, escalar, derivar, integrar) conmutan con $\operatorname{Re}$.

## Quiz

```{quiz} P1 · Complejos y fasores
? ¿Cuál es el argumento (en grados, entre −180 y 180) de $-1-i$?
= -135
> Tercer cuadrante: $-135°$.

? El fasor de $4\cos(\omega t-\frac\pi3)$ es:
- [x] $4e^{-i\pi/3}$
- [ ] $4e^{i\pi/3}$ :: Revisa el signo de la fase.
- [ ] $4$ :: Falta la fase.
> $\tilde A=Ae^{i\varphi}$ con $\varphi=-\pi/3$.

? ¿Cuál es la amplitud de $6\cos(\omega t)+8\sin(\omega t)$?
= 10
> Fasores $6$ y $-8i$: $|6-8i|=10$.

? Multiplicar un fasor por $i\omega$ corresponde a:
- [x] derivar la oscilación respecto al tiempo
- [ ] integrarla :: Integrar es dividir por $i\omega$.
- [ ] tomar su parte real :: Eso se hace al final.
> $\frac{d}{dt}e^{i\omega t}=i\omega e^{i\omega t}$.

? Dos ondas de igual amplitud $A$ con desfase $\delta=\pi$ se suman. La amplitud resultante es:
= 0 ~ 1e-9
> $A(1+e^{i\pi})=0$: interferencia destructiva.
```

## Tarjetas de repaso

<details>
<summary>🃏 Euler</summary>

$e^{i\theta}=\cos\theta+i\sin\theta$; $\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}{2}$; $\sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}$.

</details>

<details>
<summary>🃏 Polar</summary>

$z=re^{i\theta}$; multiplicar: módulos por, ángulos más. $\arg$: mirar el cuadrante.

</details>

<details>
<summary>🃏 Fasor</summary>

$A\cos(\omega t+\varphi)=\operatorname{Re}(\tilde Ae^{i\omega t})$, $\tilde A=Ae^{i\varphi}$. $\sin\to$ fasor $-i$.

</details>

<details>
<summary>🃏 Operar</summary>

Sumar oscilaciones = sumar fasores. Derivar = $\times i\omega$ (adelanta $90°$). No multiplicar oscilaciones con fasores.

</details>

<details>
<summary>🃏 Potencia media</summary>

$\langle P\rangle=\frac12\operatorname{Re}(\tilde V\bar{\tilde I})=\frac12V_0I_0\cos\phi$. Interferencia: $|A_1+A_2e^{i\delta}|$.

</details>

## Para leer más

- **Stewart** (*Cálculo de una variable*): el apéndice de **números complejos** (forma polar, De Moivre, fórmula de Euler).
- **Apostol**, vol. 1: el capítulo de **números complejos**, con la exponencial compleja definida con cuidado.
- **French** (*Newtonian Mechanics*): en el capítulo de **movimiento armónico simple**, la representación del MAS como proyección de un
  movimiento circular uniforme.
- Lecturas estándar que no tienes: Crawford, *Ondas* (Berkeley vol. 3), el apéndice sobre números complejos y el primer capítulo.
