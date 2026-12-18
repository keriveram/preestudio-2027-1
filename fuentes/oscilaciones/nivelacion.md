# Antes de empezar · Oscilaciones y Ondas

**Tiempo estimado:** 2-3 h según el [mini-diagnóstico](diagnostico.ipynb). **Para qué sirve esta página:** llegar a los pre-módulos
[P1](p1-complejos-fasores.ipynb) y [P2](p2-edo-segundo-orden.ipynb) con lo que el curso da por sabido de Mecánica, Diferencial y Álgebra Lineal, y
con el vocabulario y la notación de las primeras clases.

## 1. Qué vas a ver y por qué · Esencial

Mueve cualquier sistema un poquito de su equilibrio estable y suéltalo: oscila. Un péndulo, un puente, una molécula, el aire dentro de
una guitarra, el voltaje de un circuito. La razón es matemática: cerca de un mínimo, **toda energía potencial parece una parábola**,
$U\approx\frac12kx^2$, y una parábola da un oscilador armónico. Por eso el oscilador es el modelo más usado de toda la física.

El curso construye todo a partir de él. Primero **un** oscilador: libre, con fricción, y forzado (resonancia). Luego **dos** acoplados,
que intercambian energía y tienen "modos normales". Luego **N**, y en el límite de infinitos osciladores, una cuerda continua: aparece la
**ecuación de onda**. Con ella llegan Fourier (toda forma es suma de modos), el sonido y, al final, la luz. Un físico usa esto en
mecánica cuántica (el átomo es un oscilador), en óptica, en materia condensada (fonones) y en cualquier laboratorio con señales.

## 2. Lo que necesitas saber · Esencial

<a id="nivel-mas"></a>

### 2.1 El movimiento armónico simple de Newtoniana

Una masa $m$ en un resorte $k$: $m\ddot x=-kx$. La solución es

$$
x(t)=A\cos(\omega t+\varphi),\qquad\omega=\sqrt{\frac km},\qquad T=\frac{2\pi}{\omega},\qquad f=\frac{1}{T}.
$$

$A$ (amplitud) y $\varphi$ (fase) salen de las condiciones iniciales $x(0)$ y $v(0)$; $\omega$ solo depende del sistema. La **energía** total
$E=\frac12mv^2+\frac12kx^2=\frac12kA^2$ es constante y pasa de potencial (en los extremos) a cinética (en el equilibrio). Su promedio en un período:
**mitad cinética y mitad potencial**, $\langle K\rangle=\langle U\rangle=\frac14kA^2$.

**Ejemplo.** $m=0.2$ kg, $k=20$ N/m, se suelta desde $x=5$ cm: $\omega=10$ rad/s, $T=0.63$ s, $A=0.05$ m, $\varphi=0$, $E=0.025$ J, $v_{\max}=\omega A=0.5$ m/s.

**Ejercicio N1 ★★.** La misma masa parte de $x(0)=0$ con $v(0)=0.3$ m/s. Halla $A$, $\varphi$ y escribe $x(t)$.

<details>
<summary>Pista 1</summary>

$x(0)=A\cos\varphi=0$ y $v(0)=-A\omega\sin\varphi=0.3$.

</details>

<details>
<summary>Solución completa</summary>

$\cos\varphi=0$ y $\sin\varphi<0$: $\varphi=-\frac\pi2$; $A=\frac{0.3}{10}=0.03$ m. $x(t)=0.03\cos(10t-\frac\pi2)=0.03\sin(10t)$. Comprobación por energía:
$\frac12mv_0^2=\frac12kA^2$ ✓.

</details>

Repaso de Hooke y energía: [mini-repaso de Newton y energía](../modulo0/repasos/newton-energia.ipynb).

<a id="nivel-aprox"></a>

### 2.2 Ángulos pequeños

El péndulo cumple $\ddot\theta=-\frac gL\sin\theta$, que **no** es la ecuación del oscilador. Para $\theta$ pequeño (en radianes), $\sin\theta\approx\theta$ y queda
$\ddot\theta=-\frac gL\theta$: armónico con $\omega=\sqrt{g/L}$. En términos de energía, $U=mgL(1-\cos\theta)\approx\frac12mgL\,\theta^2$: la parábola. El curso real
dibuja $U(\theta)$ y marca la "región de pequeñas oscilaciones" donde la parábola es buena aproximación. Todo esto, con gráficas de error,
en el [mini-repaso de aproximaciones](../modulo0/repasos/aproximaciones.ipynb).

**Ejercicio N2 ★.** ¿Qué longitud debe tener un péndulo para que su período sea $2$ s en Bogotá ($g=9.77$ m/s²)?

<details>
<summary>Solución completa</summary>

$L=g\left(\frac{T}{2\pi}\right)^2=9.77\cdot0.1013=0.99$ m. (Es el "péndulo de segundos": cada media oscilación dura 1 s.)

</details>

<a id="nivel-complejos"></a>

### 2.3 Complejos, Euler y derivar $e^{i\omega t}$

La herramienta del curso: $e^{i\theta}=\cos\theta+i\sin\theta$. Un número $e^{i\omega t}$ es un punto que gira en el plano complejo, y su parte real es
$\cos\omega t$. La gracia: **derivar es multiplicar**,

$$
\frac{d}{dt}e^{i\omega t}=i\omega\,e^{i\omega t},\qquad\frac{d^2}{dt^2}e^{i\omega t}=-\omega^2e^{i\omega t},
$$

así que $\ddot x+\omega^2x=0$ se cumple sola con $x=e^{i\omega t}$. Una oscilación $A\cos(\omega t+\varphi)$ se escribe $\operatorname{Re}(\tilde Ae^{i\omega t})$ con la **amplitud
compleja** $\tilde A=Ae^{i\varphi}$, que guarda amplitud y fase en un solo número. Repaso: [mini-repaso de complejos](../modulo0/repasos/complejos.ipynb);
lo demás, en el [P1](p1-complejos-fasores.ipynb).

**Ejercicio N3 ★★.** Escribe $3\cos(\omega t)-4\sin(\omega t)$ como $A\cos(\omega t+\varphi)$ usando $\tilde A=3+4i$.

<details>
<summary>Solución completa</summary>

$\operatorname{Re}[(3+4i)(\cos\omega t+i\sin\omega t)]=3\cos\omega t-4\sin\omega t$ ✓. $A=|3+4i|=5$ y $\varphi=\arctan\frac43=53.1°$: $5\cos(\omega t+53.1°)$.

</details>

<a id="nivel-trig"></a>

### 2.4 Identidades: suma de ángulos y suma a producto

$\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b$ y $\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b$. Y la que explica las **pulsaciones** (batidos):

$$
\cos a+\cos b=2\cos\frac{a-b}{2}\cos\frac{a+b}{2}.
$$

Con $a=\omega_1t$ y $b=\omega_2t$ casi iguales: una oscilación rápida a la frecuencia promedio, con una amplitud que sube y baja lentamente a la
frecuencia $\frac{\omega_1-\omega_2}{2}$. Se oye como un "uá-uá" cuando dos guitarras están casi afinadas. Es lo que ves en la simulación de abajo y
lo que hacen dos péndulos acoplados (U03). Repaso: [mini-repaso de trigonometría](../modulo0/repasos/trigonometria.ipynb).

<a id="nivel-propios"></a>

### 2.5 Valores y vectores propios

Dos masas acopladas cumplen $\ddot{\mathbf x}=-M\mathbf x$ con una matriz $M$. Si se busca una solución donde todo oscile a la misma frecuencia,
$\mathbf x=\mathbf a\cos\omega t$, queda $M\mathbf a=\omega^2\mathbf a$: **un problema de valores propios**. Los $\omega^2$ son los valores propios y los $\mathbf a$, los "modos
normales". El "determinante secular" del curso es $\det(M-\omega^2I)=0$, el polinomio característico de Álgebra Lineal.

**Ejercicio N4 ★★.** Halla valores y vectores propios de $M=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$. Interpreta.

<details>
<summary>Solución completa</summary>

$(2-\lambda)^2-1=0\Rightarrow\lambda=1,3$. Para $\lambda=1$: $(1,1)$ (las dos masas se mueven juntas); para $\lambda=3$: $(1,-1)$ (en oposición). Con $\omega_0=1$, los
modos tienen $\omega=1$ y $\omega=\sqrt3$: el modo en oposición estira el resorte del medio y es más rápido. Repaso:
[mini-repaso de sistemas lineales](../modulo0/repasos/sistemas-valores-propios.ipynb).

</details>

<a id="nivel-ortogonal"></a>

### 2.6 Integrales de productos de senos y cosenos

Fourier (U08A) se apoya en un solo hecho: para enteros $m,n\ge1$,

$$
\int_0^{2\pi}\sin(mx)\sin(nx)\,dx=\begin{cases}\pi&m=n\\0&m\neq n\end{cases},\qquad\int_0^{2\pi}\sin(mx)\cos(nx)\,dx=0,
$$

y lo mismo con dos cosenos. Se demuestran con las identidades de producto a suma, como $\sin a\sin b=\frac12[\cos(a-b)-\cos(a+b)]$: cada término
integra cero en un período salvo cuando $a-b=0$.

**Ejercicio N5 ★★.** Calcula $\int_0^\pi\sin(2x)\sin(3x)\,dx$ y $\int_0^\pi\sin^2(2x)\,dx$.

<details>
<summary>Solución completa</summary>

$\frac12\int_0^\pi[\cos x-\cos5x]\,dx=\frac12[\sin x-\frac15\sin5x]_0^\pi=0$. $\int_0^\pi\frac{1-\cos4x}{2}dx=\frac\pi2$. (Las funciones $\sin nx$ son ortogonales también en
$[0,\pi]$: esa es la base de los modos de una cuerda con extremos fijos.)

</details>

## Visualización: pulsaciones

La suma de dos oscilaciones de igual amplitud y frecuencias $f_1$ y $f_2$ (en Hz). La envolvente punteada es $2\cos\left(\pi(f_1-f_2)t\right)$. Acerca las
frecuencias: los batidos se vuelven lentos.

```{code-cell}
:tags: [hide-input]
def dibujar_pulsaciones(f1=10.0, f2=11.0):
    t = np.linspace(0, 3, 6000)
    x = np.cos(2 * np.pi * f1 * t) + np.cos(2 * np.pi * f2 * t)
    env = 2 * np.abs(np.cos(np.pi * (f1 - f2) * t))
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.plot(t, x, "C0", lw=0.8, label="cos(2π f₁ t) + cos(2π f₂ t)")
    ax.plot(t, env, "k--", lw=1.2, label="envolvente"); ax.plot(t, -env, "k--", lw=1.2)
    ax.set_xlabel("t (s)"); ax.set_ylabel("x"); ax.set_ylim(-2.4, 2.4); ax.legend(loc="upper right", fontsize=8)
    fb = abs(f1 - f2)
    ax.set_title(f"frecuencia promedio {(f1 + f2) / 2:.1f} Hz;  batidos cada {1 / fb:.2f} s (f₁ − f₂ = {fb:.1f} Hz)" if fb > 0 else "frecuencias iguales: sin batidos", fontsize=10)
    plt.show()

dibujar_pulsaciones()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_pulsaciones, f1=FloatSlider(min=5, max=15, step=0.1, value=10, description="f₁ (Hz)"),
         f2=FloatSlider(min=5, max=15, step=0.1, value=11, description="f₂ (Hz)"));
```

## 3. Glosario de las primeras semanas · Esencial

| Término | Qué significa | Ejemplo |
|---|---|---|
| **equilibrio estable** | mínimo de la energía potencial | el péndulo abajo |
| **oscilador armónico** | sistema con fuerza restauradora $\propto$ desplazamiento | masa y resorte |
| **amplitud** | máximo desplazamiento | $A$ en $A\cos(\omega t+\varphi)$ |
| **frecuencia angular** $\omega$ | rad/s; $\omega=2\pi f$ | $\sqrt{k/m}$ |
| **fase** $\varphi$ | dónde arranca el ciclo | $\varphi=-\pi/2$: arranca en el equilibrio |
| **período** | duración de un ciclo | $2\pi/\omega$ |
| **amortiguamiento** $\gamma$ | fricción proporcional a la velocidad | $m\ddot x=-kx-b\dot x$, $\gamma=b/m$ |
| **subamortiguado / crítico / sobreamortiguado** | oscila / vuelve sin oscilar lo más rápido / vuelve lento | amortiguador de un carro |
| **factor de calidad** $Q$ | cuántas oscilaciones hace antes de apagarse | $Q=\omega_0/\gamma$ |
| **oscilación forzada** | empujada por una fuerza periódica externa | un niño en un columpio |
| **transitorio / estacionario** | la parte que se apaga / la que queda | el RLC al encenderlo |
| **resonancia** | respuesta máxima cuando $\omega\approx\omega_0$ | la práctica 11 (RLC a 82.5 kHz) |
| **fasor** | número complejo que representa una oscilación | $\tilde A=Ae^{i\varphi}$ |
| **acoplamiento** | conexión que transfiere energía entre osciladores | resorte entre dos péndulos |
| **modo normal** | movimiento en que todo oscila a una sola frecuencia | las dos masas en fase |
| **pulsaciones (batidos)** | suma de dos frecuencias cercanas | dos guitarras casi afinadas |
| **relación de dispersión** | cómo depende $\omega$ del número de onda $k$ | $\omega=vk$ en una cuerda |

## 4. Notación que vas a ver · Esencial

| Símbolo | Se lee | Significa |
|---|---|---|
| $\dot x$, $\ddot x$ | "equis punto", "equis dos puntos" | $dx/dt$, $d^2x/dt^2$ |
| $\omega_0$ | "omega cero" | frecuencia natural (sin fricción) |
| $\omega$ | "omega" | frecuencia de la fuerza externa (o de un modo) |
| $\gamma$ | "gamma" | constante de amortiguamiento ($b/m$, o $R/L$) |
| $Q$ | "factor Q" | $\omega_0/\gamma$; no confundir con la carga |
| $\tau$ | "tau" | tiempo de decaimiento |
| $\operatorname{Re}z$ | "parte real de zeta" | lo que se mide |
| $\tilde A$, $\hat A$ | "A tilde" | amplitud compleja (fasor) |
| $\langle E\rangle$ | "promedio de E" | promedio en un período |
| $k$ | "ka" | ¡dos usos! constante del resorte o número de onda $2\pi/\lambda$ |
| $\lambda$ | "lambda" | longitud de onda (en Álgebra Lineal, valor propio) |

**Convenciones que confunden:** algunos libros escriben $e^{-i\omega t}$ en vez de $e^{i\omega t}$ (cambia el signo de las fases, no la física). Crawford y
French usan $\Gamma$ o $\gamma$ para el amortiguamiento con definiciones que difieren en un factor 2; aquí $\gamma=b/m$ y la amplitud decae como $e^{-\gamma t/2}$.

## 5. Cómo se ven las dos primeras semanas · Esencial

**Temas** (orden del curso real): oscilaciones libres del péndulo y el resorte; energía potencial $U(\theta)=mgL(1-\cos\theta)$ y la región de
pequeñas oscilaciones; energía del oscilador y su promedio en un período; oscilador amortiguado y decaimiento de la energía. **Tipo de
ejercicio:** hallar $\omega$ de sistemas físicos variados (péndulos, resortes en serie, flotadores, circuitos), escribir $x(t)$ con condiciones
iniciales, calcular energías y factores $Q$.

**Ejercicio típico de primera semana, resuelto.** *Un bloque de madera de sección $A$ y masa $m$ flota en agua (densidad $\rho$). Se hunde un poco y
se suelta. Halla la frecuencia de oscilación.*

1. En equilibrio, el empuje iguala al peso. Si se hunde $y$ más, el empuje extra es $\rho gAy$ hacia arriba.
2. $m\ddot y=-\rho gA\,y$: es un oscilador con "constante" $k=\rho gA$.
3. $\omega=\sqrt{\frac{\rho gA}{m}}$. Con $A=0.01$ m², $m=0.5$ kg: $\omega=\sqrt{\frac{1000\cdot9.8\cdot0.01}{0.5}}=14$ rad/s, $T=0.45$ s.

## 6. Quiz de salida: ¿ya puedo empezar el P1?

```{quiz} Salida · ¿listo para Oscilaciones?
? Si se cuadruplica la masa en un resorte, el período:
- [x] se duplica
- [ ] se cuadruplica :: $T\propto\sqrt m$.
- [ ] se reduce a la mitad :: Más masa, más lento.
> $T=2\pi\sqrt{m/k}$.

? ¿Cuánto vale $\frac{d}{dt}e^{3it}$ en $t=0$?
- [x] $3i$
- [ ] $3$ :: Falta el factor $i$.
- [ ] $i$ :: Falta el factor 3.
> Derivar $e^{i\omega t}$ es multiplicar por $i\omega$.

? En un oscilador armónico de amplitud $A$, ¿qué fracción de la energía total es cinética cuando $x=A/2$?
= 3/4
> $U=\frac12k\frac{A^2}{4}=\frac14E$, así que $K=\frac34E$.

? Dos diapasones de $440$ Hz y $442$ Hz suenan juntos. ¿Cuántos batidos por segundo se oyen?
= 2
> La amplitud se anula dos veces por cada período de $\cos(\pi\Delta f\,t)$: $\Delta f=2$ batidos por segundo.

? Los modos normales de un sistema $\ddot{\mathbf x}=-M\mathbf x$ son:
- [x] los vectores propios de $M$
- [ ] las filas de $M$ :: No tienen por qué oscilar con una sola frecuencia.
- [ ] los valores propios de $M$ :: Esos dan las frecuencias al cuadrado.
> $M\mathbf a=\omega^2\mathbf a$.
```

Si respondiste bien 4 o 5, empieza el [P1](p1-complejos-fasores.ipynb). Si no, vuelve a la sección que falló.
