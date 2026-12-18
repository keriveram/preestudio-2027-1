# P2 · Pre-módulo: EDO lineales de 2.º orden con coeficientes constantes

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [P1](p1-complejos-fasores.ipynb) (Euler y fasores), derivar exponenciales
([mini-repaso de derivadas](../modulo0/repasos/derivadas.ipynb)) y resolver sistemas $2\times2$.
**Al terminar podrás:** resolver $a\ddot x+b\dot x+cx=0$ con la ecuación característica en sus tres casos, ajustar la solución a las condiciones
iniciales, hallar la respuesta a una fuerza sinusoidal con exponenciales complejas, reconocer la resonancia y simular cualquier oscilador en
Python.

## La idea · Esencial

La segunda ley de Newton, $m\ddot x=F$, es una ecuación diferencial de **segundo orden**: dice cuánto vale la aceleración en cada instante. Si la
fuerza es lineal en $x$ y en $\dot x$ (un resorte, una fricción viscosa, una fuerza externa que solo depende de $t$), queda

$$
m\ddot x+b\dot x+kx=F(t),
$$

la ecuación de **todo** el curso. Ecuaciones Diferenciales es de 5.º semestre, pero esta clase concreta se resuelve con un solo truco:
**probar una exponencial**. Como $\frac{d}{dt}e^{st}=se^{st}$, derivar se vuelve multiplicar por $s$ y la ecuación diferencial se vuelve un
polinomio. Si $s$ sale complejo, P1 ya nos dijo qué significa: $e^{(\alpha+i\beta)t}$ es una oscilación que crece o decae. Toda la página es
desarrollar esa idea.

## 1. Linealidad y condiciones iniciales · Esencial

Escribe la ecuación como $L[x]=f(t)$ con el operador $L[x]=\ddot x+b\dot x+cx$ (dividimos por el coeficiente de $\ddot x$). $L$ es **lineal**:

$$
L[\alpha x_1+\beta x_2]=\alpha L[x_1]+\beta L[x_2].
$$

Dos consecuencias que se usan todo el semestre:

1. **Superposición.** Si $x_1$ y $x_2$ resuelven la ecuación homogénea $L[x]=0$, cualquier combinación $C_1x_1+C_2x_2$ también la resuelve.
2. **Dos datos bastan.** Conocer $x(0)$ y $\dot x(0)$ determina la solución (la ecuación da $\ddot x(0)$, y con eso se avanza un paso, y otro...).
   Por eso la solución general tiene **dos constantes** $C_1,C_2$, que salen de un sistema $2\times2$ con las condiciones iniciales.

> **Conexión con Álgebra Lineal.** Las soluciones de $L[x]=0$ forman el **núcleo** de un operador lineal, un espacio vectorial de dimensión 2.
> Dos soluciones que no son proporcionales son una **base**, y las condiciones iniciales dan las coordenadas en esa base. El sistema para
> $C_1,C_2$ tiene solución única si su determinante (el **wronskiano** $W=x_1\dot x_2-\dot x_1x_2$ en $t=0$) no es cero.

## 2. La ecuación característica · Esencial

Prueba $x=e^{st}$ en $\ddot x+b\dot x+cx=0$:

$$
(s^2+bs+c)\,e^{st}=0\quad\Longrightarrow\quad p(s)=s^2+bs+c=0,\qquad s_{1,2}=\frac{-b\pm\sqrt{b^2-4c}}{2}.
$$

El polinomio $p(s)$ se llama **polinomio característico**. Según el discriminante $b^2-4c$ hay tres casos:

| Raíces de $p(s)$ | Solución general | Cómo se ve |
|---|---|---|
| reales distintas $s_1\neq s_2$ | $x=C_1e^{s_1t}+C_2e^{s_2t}$ | suma de exponenciales, sin oscilar |
| doble $s_1=s_2=s_0$ | $x=(C_1+C_2t)\,e^{s_0t}$ | una exponencial "con un empujón" |
| complejas $\alpha\pm i\beta$ | $x=e^{\alpha t}(C_1\cos\beta t+C_2\sin\beta t)=Ae^{\alpha t}\cos(\beta t+\varphi)$ | oscila con frecuencia $\beta$; la amplitud decae si $\alpha<0$ |

### Ejemplo 1 (raíces reales distintas)

$\ddot x+5\dot x+4x=0$, $x(0)=1$, $\dot x(0)=0$. $p(s)=s^2+5s+4=(s+1)(s+4)$: $s=-1,-4$. Entonces $x=C_1e^{-t}+C_2e^{-4t}$ y

$$
C_1+C_2=1,\qquad -C_1-4C_2=0\quad\Longrightarrow\quad C_1=\tfrac43,\ C_2=-\tfrac13,\qquad x(t)=\tfrac13\left(4e^{-t}-e^{-4t}\right).
$$

Comprobación: $\dot x(0)=\frac13(-4+4)=0$ ✓. A tiempos largos manda la raíz más cercana a cero, $e^{-t}$: es la que decae más despacio.

### Ejemplo 2 (raíz doble: por qué aparece la $t$)

$\ddot x+4\dot x+4x=0$: $p(s)=(s+2)^2$, una sola raíz $s_0=-2$. Con $e^{-2t}$ solo hay **una** solución y hacen falta dos. La segunda es
$te^{s_0t}$. Comprobación general: si $x=te^{s_0t}$, entonces $\dot x=(1+s_0t)e^{s_0t}$, $\ddot x=(2s_0+s_0^2t)e^{s_0t}$ y

$$
L[te^{s_0t}]=e^{s_0t}\big[t\,p(s_0)+p'(s_0)\big]=0,
$$

porque una raíz doble cumple $p(s_0)=0$ **y** $p'(s_0)=0$. (Otra forma de verlo: cuando dos raíces se juntan, $\frac{e^{s_1t}-e^{s_2t}}{s_1-s_2}$ es solución y tiende
a la derivada respecto a $s$, que es $te^{s_0t}$.) Con $x(0)=1$, $\dot x(0)=0$: $C_1=1$ y $C_2-2C_1=0$, así que $x=(1+2t)e^{-2t}$.

### Ejemplo 3 (raíces complejas)

$\ddot x+2\dot x+10x=0$, $x(0)=1$, $\dot x(0)=0$. $s=\frac{-2\pm\sqrt{4-40}}{2}=-1\pm3i$. Las soluciones complejas $e^{(-1\pm3i)t}=e^{-t}(\cos3t\pm i\sin3t)$ tienen
parte real e imaginaria que **por separado** son soluciones reales (los coeficientes de la ecuación son reales, así que $L$ no mezcla parte real
con imaginaria). Por eso

$$
x=e^{-t}(C_1\cos3t+C_2\sin3t),\qquad C_1=1,\quad -C_1+3C_2=0\Rightarrow C_2=\tfrac13 .
$$

En forma de amplitud y fase (P1): $x=\frac{\sqrt{10}}{3}e^{-t}\cos(3t-18.4°)$. Oscila con frecuencia angular $3$ rad/s dentro de una "envolvente" $\pm1.05\,e^{-t}$.

### Dos casos que vas a ver mucho

- $\ddot x+\omega^2x=0$: $s=\pm i\omega$, $x=C_1\cos\omega t+C_2\sin\omega t$. El MAS de Newtoniana.
- $\ddot x-\kappa^2x=0$: $s=\pm\kappa$, $x=C_1e^{\kappa t}+C_2e^{-\kappa t}$, o bien $x=D_1\cosh\kappa t+D_2\sinh\kappa t$. Aparece en las **ondas evanescentes** de la
  [U06](u06-redes-forzadas.ipynb) y la [U07](u07-limite-continuo.ipynb) (con $x$ como variable espacial) y en los modos de una barra en voladizo de la
  [U09](u09-sonido.ipynb), que usan funciones hiperbólicas.

## 3. La forma física: $\ddot x+\gamma\dot x+\omega_0^2x=0$ · Esencial

Para una masa $m$ con resorte $k$ y fricción viscosa $-b\dot x$, dividiendo por $m$: $\gamma=b/m$ (amortiguamiento) y $\omega_0=\sqrt{k/m}$ (frecuencia
natural). Las raíces son

$$
s=-\frac\gamma2\pm\sqrt{\frac{\gamma^2}{4}-\omega_0^2}.
$$

- **Subamortiguado** ($\gamma<2\omega_0$): $s=-\frac\gamma2\pm i\omega_d$ con $\omega_d=\sqrt{\omega_0^2-\gamma^2/4}$. Oscila, y la amplitud decae como $e^{-\gamma t/2}$.
- **Crítico** ($\gamma=2\omega_0$): raíz doble $-\omega_0$. Vuelve al equilibrio lo más rápido posible sin oscilar.
- **Sobreamortiguado** ($\gamma>2\omega_0$): dos raíces reales negativas. Vuelve sin oscilar, y más despacio que el crítico, porque la raíz
  lenta $-\frac\gamma2+\sqrt{\frac{\gamma^2}4-\omega_0^2}$ se acerca a cero cuando $\gamma$ crece.

Las constantes con $x(0)=x_0$, $\dot x(0)=v_0$ en el caso subamortiguado: $x=e^{-\gamma t/2}\left(x_0\cos\omega_dt+\frac{v_0+\gamma x_0/2}{\omega_d}\sin\omega_dt\right)$.
La física de cada caso (energía, factor de calidad $Q=\omega_0/\gamma$) es el tema de la [U01](u01-osciladores-libres.ipynb); aquí basta con saber
de dónde salen las tres formas.

```{code-cell}
:tags: [hide-input]
def homogenea(gamma, w0, x0, v0, t):
    """Solución exacta de x'' + gamma x' + w0^2 x = 0 con x(0)=x0, x'(0)=v0."""
    disc = gamma**2 / 4 - w0**2
    if abs(disc) < 1e-9:                      # raíz doble
        s0 = -gamma / 2
        return (x0 + (v0 - s0 * x0) * t) * np.exp(s0 * t)
    r = np.sqrt(complex(disc))
    s1, s2 = -gamma / 2 + r, -gamma / 2 - r
    C1 = (v0 - s2 * x0) / (s1 - s2); C2 = (s1 * x0 - v0) / (s1 - s2)
    return (C1 * np.exp(s1 * t) + C2 * np.exp(s2 * t)).real

t = np.linspace(0, 6, 600)
fig, ax = plt.subplots(figsize=(9, 4))
for g, color, nombre in [(1.0, "C0", "subamortiguado, γ = 1"), (6.0, "C3", "crítico, γ = 6"), (15.0, "C2", "sobreamortiguado, γ = 15")]:
    ax.plot(t, homogenea(g, 3.0, 1.0, 0.0, t), color, lw=2, label=nombre)
ax.axhline(0, color="0.5", lw=0.8)
ax.set_xlabel("t (s)"); ax.set_ylabel("x (m)"); ax.set_title("ω₀ = 3 rad/s, x(0) = 1 m, v(0) = 0: los tres casos", fontsize=10)
ax.legend(); plt.tight_layout(); plt.show()
```

El crítico (rojo) llega primero cerca de cero sin cruzarlo. El sobreamortiguado (verde) tiene "demasiada fricción": se arrastra.

## Simulación: dónde viven las raíces

A la izquierda, las dos raíces de $p(s)=s^2+\gamma s+\omega_0^2$ en el plano complejo; a la derecha, $x(t)$. Sube $\gamma$ desde cero: las raíces bajan por la
**circunferencia de radio $\omega_0$** (la parte real $-\gamma/2$ es la tasa de decaimiento, la imaginaria $\pm\omega_d$ es la frecuencia), chocan en $-\omega_0$
cuando $\gamma=2\omega_0$ y luego se separan sobre el eje real, una hacia $0$ y otra hacia $-\infty$.

```{code-cell}
:tags: [hide-input]
def dibujar_raices(gamma=1.0, w0=3.0, x0=1.0, v0=0.0):
    disc = gamma**2 / 4 - w0**2
    r = np.sqrt(complex(disc)); s1, s2 = -gamma / 2 + r, -gamma / 2 - r
    if abs(disc) < 1e-9:
        caso = f"crítico: raíz doble s = {-gamma/2:.2f}"
    elif disc < 0:
        caso = f"subamortiguado: s = {-gamma/2:.2f} ± {abs(r.imag):.2f} i"
    else:
        caso = f"sobreamortiguado: s = {s1.real:.2f} y {s2.real:.2f}"
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1, 1.6]})
    fi = np.linspace(np.pi / 2, 3 * np.pi / 2, 200)
    a1.plot(w0 * np.cos(fi), w0 * np.sin(fi), "--", color="0.6", label=f"radio ω₀ = {w0:.1f}")
    a1.plot([s1.real, s2.real], [s1.imag, s2.imag], "o", color="C3", ms=11, label="raíces de p(s)")
    a1.axhline(0, color="0.5", lw=0.8); a1.axvline(0, color="0.5", lw=0.8)
    izq = -max(gamma, 2 * w0) - 1
    a1.set_xlim(izq, 1.5); a1.set_ylim(-w0 - 1.5, w0 + 1.5); a1.set_aspect("equal")
    a1.set_xlabel("Re s  (tasa de decaimiento, 1/s)"); a1.set_ylabel("Im s  (frecuencia, rad/s)")
    a1.legend(fontsize=8, loc="upper left"); a1.set_title(f"γ = {gamma:.1f};  γ crítico = 2ω₀ = {2*w0:.1f}", fontsize=10)
    t = np.linspace(0, 10, 1500)
    x = homogenea(gamma, w0, x0, v0, t)
    a2.plot(t, x, "k", lw=2, label="x(t)")
    if disc < -1e-9:
        wd = abs(r.imag); A = np.hypot(x0, (v0 + gamma * x0 / 2) / wd)
        a2.plot(t, A * np.exp(-gamma * t / 2), "C0--", lw=1, label="envolvente ±A e^(−γt/2)")
        a2.plot(t, -A * np.exp(-gamma * t / 2), "C0--", lw=1)
    a2.axhline(0, color="0.5", lw=0.8); m = max(1.2 * np.max(np.abs(x)), 0.1)
    a2.set_ylim(-m, m); a2.set_xlabel("t (s)"); a2.set_ylabel("x (m)")
    a2.set_title(caso, fontsize=10); a2.legend(fontsize=8, loc="upper right")
    plt.tight_layout(); plt.show()

dibujar_raices()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_raices, gamma=FloatSlider(min=0, max=12, step=0.1, value=1, description="γ (1/s)"),
         w0=FloatSlider(min=1, max=5, step=0.5, value=3, description="ω₀ (rad/s)"),
         x0=FloatSlider(min=-2, max=2, step=0.1, value=1, description="x₀ (m)"),
         v0=FloatSlider(min=-6, max=6, step=0.5, value=0, description="v₀ (m/s)"));
```

**Para explorar:**

1. Con $\gamma=0$ las raíces están en $\pm i\omega_0$ y la oscilación no decae: MAS.
2. Con $\omega_0=3$, pon $\gamma=6$ (crítico) y luego $\gamma=12$: la curva sobreamortiguada tarda más en volver aunque haya más fricción.
3. Con $\gamma=1$, la distancia de las raíces al origen es siempre $\omega_0$ ($|s|^2=\frac{\gamma^2}4+\omega_d^2=\omega_0^2$). La frecuencia $\omega_d$ es apenas menor que $\omega_0$
   cuando el amortiguamiento es débil.

## 4. Ecuación no homogénea: la respuesta a una fuerza · Esencial

Con una fuerza externa, $L[x]=f(t)$. Por linealidad, si $x_p$ es **una** solución particular, todas son

$$
x=x_h+x_p,
$$

donde $x_h$ es la solución general de la homogénea (con sus dos constantes). Prueba: $L[x-x_p]=f-f=0$. **Las condiciones iniciales se imponen a la
suma** $x_h+x_p$, al final.

**Receta "exponencial entra, exponencial sale".** Si $f(t)=Fe^{rt}$, prueba $x_p=Ke^{rt}$: $K\,p(r)\,e^{rt}=Fe^{rt}$, así que

$$
x_p=\frac{F}{p(r)}\,e^{rt}\qquad\text{si }p(r)\neq0.
$$

Sirve para una fuerza constante ($r=0$), exponencial ($r$ real) y, lo más importante, **sinusoidal**: $F\cos\omega t=\operatorname{Re}(Fe^{i\omega t})$, así que
$r=i\omega$ y se toma la parte real al final (P1).

### Ejemplo 4 (fuerza constante: el resorte vertical)

Una masa cuelga de un resorte; con $x$ medido hacia abajo desde la longitud natural, $m\ddot x=-kx+mg$, o sea $\ddot x+\omega_0^2x=g$. Con $r=0$:
$x_p=\frac{g}{p(0)}=\frac{g}{\omega_0^2}=\frac{mg}{k}$, la **nueva posición de equilibrio**. La solución general $x=\frac{mg}k+A\cos(\omega_0t+\varphi)$ dice que la gravedad
solo corre el equilibrio: la frecuencia no cambia.

### Ejemplo 5 (fuerza sinusoidal)

$\ddot x+2\dot x+10x=10\cos2t$. Con $r=2i$: $p(2i)=(2i)^2+2(2i)+10=6+4i=7.21\,e^{i\,33.7°}$. Entonces

$$
x_p=\operatorname{Re}\left(\frac{10}{6+4i}e^{2it}\right)=\frac{10}{7.21}\cos(2t-33.7°)=1.39\cos(2t-33.7°).
$$

La respuesta oscila **a la frecuencia de la fuerza** (2 rad/s, no la natural $\sqrt{10}$), con amplitud $10/|p(2i)|$ y **atrasada** $\arg p(2i)$. Si la masa
parte del reposo en $x=0$, la solución completa es $x=x_p+e^{-t}(C_1\cos3t+C_2\sin3t)$ con $C_1=-x_p(0)=-1.15$ y $C_2=-\frac{\dot x_p(0)-C_1}{3}=-0.90$. El término
$e^{-t}(\cdots)$, el **transitorio**, se apaga en unos pocos segundos; lo que queda, $x_p$, es el **estado estacionario**, que no recuerda las condiciones
iniciales.

**La fórmula general.** Para $\ddot x+\gamma\dot x+\omega_0^2x=\frac{F_0}m\cos\omega t$:

$$
x_p=\frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}}\cos(\omega t-\delta),\qquad\tan\delta=\frac{\gamma\omega}{\omega_0^2-\omega^2},\quad0\le\delta\le\pi.
$$

Todo sale de $p(i\omega)=\omega_0^2-\omega^2+i\gamma\omega$. Cuando $\omega\approx\omega_0$ el denominador es mínimo y la amplitud es grande: la **resonancia**, tema de la
[U02](u02-forzado-resonancia.ipynb).

### Ejemplo 6 (la receta falla: resonancia sin fricción)

$\ddot x+\omega_0^2x=F\cos\omega_0t$: ahora $p(i\omega_0)=0$ y no se puede dividir. Igual que con la raíz doble, se prueba $t\,e^{rt}$: como
$L[te^{rt}]=e^{rt}[t\,p(r)+p'(r)]$, si $p(r)=0$ queda $L[te^{rt}]=p'(r)e^{rt}$, y

$$
x_p=\frac{F}{p'(r)}\,t\,e^{rt}\quad\Longrightarrow\quad x_p=\operatorname{Re}\left(\frac{F}{2i\omega_0}te^{i\omega_0t}\right)=\frac{F}{2\omega_0}\,t\sin\omega_0t.
$$

La amplitud **crece linealmente** con el tiempo, sin límite. En la realidad siempre hay algo de fricción que la frena, y otra cosa que
crece sin límite (la aproximación lineal deja de valer o el sistema se rompe).

> **Conexión con Electricidad y Magnetismo.** Un circuito RLC en serie con una fuente cumple $L\ddot q+R\dot q+\frac qC=\mathcal E(t)$: es esta misma
> ecuación con $\gamma=R/L$ y $\omega_0=1/\sqrt{LC}$. La [U10 de E&M](../em/u10-circuitos-rl-lc-rlc.ipynb) usa los tres casos de la sección 3 para el RLC libre y la
> receta $1/p(i\omega)$, con el nombre de **impedancia**, para el RLC forzado.

## Simulación: transitorio y estado estacionario

La ecuación es $\ddot x+\gamma\dot x+9x=9\cos\omega t$ (frecuencia natural $\omega_0=3$ rad/s; la fuerza está escalada para que, a frecuencia muy baja, la
respuesta tenga amplitud 1). La masa parte del reposo en $x=0$. Arriba, la solución completa (negro) y el estado estacionario $x_p$ (azul); abajo,
el transitorio $x-x_p$, que es una solución de la homogénea.

```{code-cell}
:tags: [hide-input]
def dibujar_forzado(w=2.0, gamma=0.5):
    w0, F = 3.0, 9.0
    t = np.linspace(0, 30, 3000)
    p = w0**2 - w**2 + 1j * gamma * w           # p(iω)
    if abs(p) < 1e-9:                           # resonancia sin fricción
        x = F / (2 * w0) * t * np.sin(w0 * t); xp = None
        titulo = "γ = 0 y ω = ω₀: la amplitud crece como t (Ejemplo 6)"
    else:
        K = F / p
        xp = (K * np.exp(1j * w * t)).real
        x = xp + homogenea(gamma, w0, -K.real, -(1j * w * K).real, t)
        titulo = (f"estado estacionario: amplitud {abs(K):.2f}, atraso δ = {np.degrees(np.angle(p)):.0f}°"
                  f" (ω = {w:.1f}, γ = {gamma:.2f})")
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6), sharex=True, gridspec_kw={"height_ratios": [1.6, 1]})
    a1.plot(t, x, "k", lw=1.6, label="x(t) completa")
    if xp is not None:
        a1.plot(t, xp, "C0--", lw=1.4, label="estado estacionario x_p")
        a2.plot(t, x - xp, "C3", lw=1.4, label="transitorio x − x_p")
    a1.axhline(0, color="0.5", lw=0.8); a2.axhline(0, color="0.5", lw=0.8)
    a1.set_ylabel("x (m)"); a2.set_ylabel("x − x_p (m)"); a2.set_xlabel("t (s)")
    a1.set_title(titulo, fontsize=10); a1.legend(fontsize=8, loc="upper right")
    if xp is not None:
        a2.legend(fontsize=8, loc="upper right")
    else:
        a1.plot(t, F / (2 * w0) * t, "C0--", lw=1, label="envolvente ±F t/(2ω₀)"); a1.plot(t, -F / (2 * w0) * t, "C0--", lw=1)
        a1.legend(fontsize=8, loc="upper left")
        a2.text(15, 0, "sin fricción y en resonancia no hay estado estacionario:\nx(t) = F t sin(ω₀t)/(2ω₀) crece sin límite",
                ha="center", va="center", fontsize=10, bbox=dict(fc="white", ec="none")); a2.set_ylim(-1, 1)
    plt.tight_layout(); plt.show()

dibujar_forzado()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_forzado, w=FloatSlider(min=0.2, max=6, step=0.1, value=2, description="ω (rad/s)"),
         gamma=FloatSlider(min=0, max=3, step=0.05, value=0.5, description="γ (1/s)"));
```

**Para explorar:**

1. Pon $\omega=3$ (igual a $\omega_0$) con $\gamma=0.5$: la amplitud estacionaria sube a $\frac{9}{\gamma\omega_0}=6$ y el atraso es $90°$.
2. Baja $\gamma$ a $0.1$: el transitorio dura mucho más (decae como $e^{-\gamma t/2}$) y, cerca de $\omega_0$, la curva completa muestra **pulsaciones** mientras el
   transitorio y el estacionario, de frecuencias parecidas, interfieren.
3. Con $\omega=6$ el atraso se acerca a $180°$: la masa va en contra de la fuerza y la amplitud es pequeña.

## 5. Resolver numéricamente · Para profundizar

Casi ninguna ecuación de la física real es lineal con coeficientes constantes (el péndulo sin la aproximación de ángulo pequeño, un resorte
que se endurece, una fricción que va como $v^2$). Para esas, se resuelve en el computador. El primer paso es siempre el mismo: **pasar a un sistema
de primer orden** con el estado $(x,v)$:

$$
\dot x=v,\qquad\dot v=a(x,v,t)=\frac{F(x,v,t)}{m}.
$$

**Método de Euler.** Con un paso $h$: $x_{n+1}=x_n+hv_n$, $v_{n+1}=v_n+h\,a_n$. Es lo más simple, pero para un oscilador es **malo**: la energía crece en cada paso
por un factor $1+\omega^2h^2$ (ejercicio 10), sin importar qué tan pequeño sea $h$. **Euler-Cromer** cambia una sola cosa, actualizar primero $v$ y usar
la $v$ nueva para $x$, y ya no se dispara. **Runge-Kutta de orden 4** (RK4) evalúa la aceleración cuatro veces por paso y es muchísimo más preciso; es
lo que hace por dentro `scipy.integrate.solve_ivp`.

> **Conexión con Cálculo Integral.** En la [U3B de Integral](../integral/u3b-arco-masa-trabajo-edo.ipynb) usaste el método de Euler con el
> enfriamiento de Newton y viste que con $kh>2$ la solución explota. Con un oscilador es peor: Euler gana energía con **cualquier** paso. Por eso
> aquí se usa Euler-Cromer o RK4.

```{code-cell}
:tags: [hide-input]
def pasos(metodo, h, n, w=1.0):
    x, v = 1.0, 0.0; X = [x]; V = [v]
    a = lambda x: -w**2 * x
    for _ in range(n):
        if metodo == "euler":
            x, v = x + h * v, v + h * a(x)
        elif metodo == "cromer":
            v = v + h * a(x); x = x + h * v
        else:   # RK4 para el sistema (x, v)
            k1x, k1v = v, a(x)
            k2x, k2v = v + h / 2 * k1v, a(x + h / 2 * k1x)
            k3x, k3v = v + h / 2 * k2v, a(x + h / 2 * k2x)
            k4x, k4v = v + h * k3v, a(x + h * k3x)
            x += h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x); v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        X.append(x); V.append(v)
    return np.array(X), np.array(V)

h, n = 0.1, 300
t = h * np.arange(n + 1)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.4))
a1.plot(t, np.cos(t), color="0.6", lw=4, label="exacta cos t")
for metodo, color, nombre in [("euler", "C3", "Euler"), ("cromer", "C0", "Euler-Cromer"), ("rk4", "k", "RK4")]:
    X, V = pasos(metodo, h, n)
    a1.plot(t, X, color, lw=1.2, ls="--" if metodo == "rk4" else "-", label=nombre)
    a2.plot(t, X**2 + V**2, color, lw=1.6, ls="--" if metodo == "rk4" else "-", label=nombre)
a1.set_xlabel("t (s)"); a1.set_ylabel("x (m)"); a1.set_ylim(-5, 5); a1.legend(fontsize=8, loc="upper left")
a1.set_title("ẍ = −x con paso h = 0.1 s", fontsize=10)
a2.set_yscale("log"); a2.set_ylim(0.8, 30); a2.set_yticks([1, 2, 5, 10, 20]); a2.set_yticklabels(["1", "2", "5", "10", "20"])
a2.minorticks_off(); a2.set_xlabel("t (s)"); a2.set_ylabel("E / E₀  (escala log)")
a2.set_title(f"energía: Euler la multiplica por 1.01 en cada paso (×{1.01**n:.0f} al final)", fontsize=10)
a2.legend(fontsize=8, loc="upper left"); plt.tight_layout(); plt.show()
```

En la práctica no hace falta programar RK4: `solve_ivp` lo hace con paso adaptativo. Esta es la receta que vas a reutilizar en todo el curso
(cambia solo la función `aceleracion`):

```{code-cell}
from scipy.integrate import solve_ivp

def aceleracion(t, x, v, gamma=1.0, w0=3.0):
    return -gamma * v - w0**2 * x          # aquí va F/m de tu sistema

def derivadas(t, y):
    x, v = y
    return [v, aceleracion(t, x, v)]

sol = solve_ivp(derivadas, (0, 10), [1.0, 0.0], dense_output=True, rtol=1e-10, atol=1e-12)
tt = np.linspace(0, 10, 2001)
exacta = homogenea(1.0, 3.0, 1.0, 0.0, tt)
print(f"error máximo frente a la solución exacta: {np.max(np.abs(sol.sol(tt)[0] - exacta)):.1e} m")
```

## Ejercicios

**1 ★.** Halla la solución general de $\ddot x-\dot x-6x=0$.

<details>
<summary>Solución completa</summary>

$p(s)=s^2-s-6=(s-3)(s+2)$: $x=C_1e^{3t}+C_2e^{-2t}$. (Una raíz positiva: el equilibrio es **inestable**, cualquier perturbación crece.)

</details>

**2 ★.** Resuelve $\ddot x+9x=0$ con $x(0)=1$, $\dot x(0)=6$, y escribe el resultado como $A\cos(3t+\varphi)$.

<details>
<summary>Pista 1</summary>

$x=C_1\cos3t+C_2\sin3t$; la derivada en cero es $3C_2$.

</details>

<details>
<summary>Solución completa</summary>

$C_1=1$, $C_2=2$: $x=\cos3t+2\sin3t$. Fasores (P1): $1$ y $-2i$, suma $1-2i=\sqrt5e^{-i\,63.4°}$, así que $x=\sqrt5\cos(3t-63.4°)$.

</details>

**3 ★★.** Resuelve $\ddot x+6\dot x+9x=0$ con $x(0)=2$, $\dot x(0)=0$.

<details>
<summary>Pista 1</summary>

Raíz doble: $x=(C_1+C_2t)e^{-3t}$. Deriva con la regla del producto antes de evaluar en cero.

</details>

<details>
<summary>Solución completa</summary>

$C_1=2$; $\dot x(0)=C_2-3C_1=0$, así que $C_2=6$: $x=(2+6t)e^{-3t}$.

</details>

**4 ★★ · opcional** *(repite el Ejemplo 3).* Resuelve $\ddot x+4\dot x+13x=0$ con $x(0)=0$, $\dot x(0)=3$.

<details>
<summary>Solución completa</summary>

$s=-2\pm3i$; $x=e^{-2t}(C_1\cos3t+C_2\sin3t)$ con $C_1=0$ y $3C_2=3$: $x=e^{-2t}\sin3t$.

</details>

**5 ★★.** Un bloque de $0.5$ kg en un resorte de $50$ N/m está sumergido en aceite con fricción $-b\dot x$. (a) ¿Qué $b$ da amortiguamiento crítico?
(b) Con $b=2$ kg/s, ¿cuánto vale $\omega_d$? (c) Con $b=20$ kg/s, halla las dos raíces y estima en cuánto tiempo la desviación cae a $1/e$ de su valor.
(d) ¿Por qué los amortiguadores de un carro se diseñan cerca del crítico?

<details>
<summary>Pista 1</summary>

$\omega_0=\sqrt{k/m}=10$ rad/s y $\gamma=b/m$. Crítico: $\gamma=2\omega_0$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\gamma=20$ s⁻¹, $b=m\gamma=10$ kg/s. (b) $\gamma=4$: $\omega_d=\sqrt{100-4}=9.80$ rad/s, casi $\omega_0$. (c) $\gamma=40$: $s=-20\pm\sqrt{400-100}=-2.68$ y $-37.3$ s⁻¹.
Manda la lenta: $1/2.68=0.37$ s. En el crítico la desviación es $(C_1+C_2t)e^{-10t}$, que cae mucho antes. (d) Subamortiguado, el carro rebota
varias veces; sobreamortiguado, tarda en volver y transmite el golpe. El crítico vuelve lo más rápido posible sin rebotar.

</details>

**6 ★★.** La masa de $0.2$ kg cuelga de un resorte de $20$ N/m. Se suelta **desde la longitud natural** del resorte, en reposo. Halla $x(t)$ (hacia abajo)
y el estiramiento máximo.

<details>
<summary>Pista 1</summary>

Es el Ejemplo 4: $x=\frac{mg}k+A\cos(\omega_0t+\varphi)$. Impón $x(0)=0$ y $\dot x(0)=0$ a la suma.

</details>

<details>
<summary>Solución completa</summary>

$\omega_0=10$ rad/s, $\frac{mg}k=0.098$ m. $x=0.098(1-\cos10t)$ m. El estiramiento máximo es $2\frac{mg}k=19.6$ cm, el doble del de equilibrio: la masa
"se pasa" tanto como el equilibrio. (Comprobación por energía: $mg\,x_{\max}=\frac12kx_{\max}^2$.)

</details>

**7 ★★.** Halla el estado estacionario de $\ddot x+\dot x+4x=3\cos2t$. ¿Qué tiene de especial la fase?

<details>
<summary>Pista 1</summary>

$p(2i)=-4+2i+4$.

</details>

<details>
<summary>Solución completa</summary>

$p(2i)=2i$, así que $x_p=\operatorname{Re}\left(\frac{3}{2i}e^{2it}\right)=\operatorname{Re}(-1.5i\,e^{2it})=1.5\sin2t=1.5\cos(2t-90°)$. La fuerza oscila justo a la frecuencia natural
($\omega=\omega_0=2$) y la respuesta va **atrasada exactamente $90°$**, con amplitud $\frac{F}{\gamma\omega_0}=\frac{3}{1\cdot2}$. Es la marca de la resonancia: la velocidad queda en
fase con la fuerza, y la fuerza hace trabajo positivo todo el tiempo (U02).

</details>

**8 ★★★.** Una masa con $\omega_0=2$ rad/s, sin fricción, parte del reposo en $x=0$ y la empuja una fuerza $\ddot x+4x=\cos\omega t$.
(a) Con $\omega\neq2$, muestra que $x=\frac{\cos\omega t-\cos2t}{4-\omega^2}$. (b) Escríbelo como un producto de senos y explica qué se ve si $\omega=2.2$.
(c) Toma el límite $\omega\to2$ y compara con el Ejemplo 6.

<details>
<summary>Pista 1</summary>

(a) $x_p=\frac{\cos\omega t}{4-\omega^2}$ y $x_h=C_1\cos2t+C_2\sin2t$. (b) $\cos A-\cos B=-2\sin\frac{A+B}2\sin\frac{A-B}2$.

</details>

<details>
<summary>Pista 2</summary>

(c) Es una forma $\frac00$ en $\omega$: usa L'Hôpital derivando respecto a $\omega$ (no a $t$).

</details>

<details>
<summary>Solución completa</summary>

(a) $x(0)=0$ da $C_1=-\frac{1}{4-\omega^2}$; $\dot x(0)=2C_2=0$. (b) $x=\frac{2}{\omega^2-4}\sin\frac{(\omega+2)t}{2}\sin\frac{(\omega-2)t}{2}$. Con $\omega=2.2$: una oscilación
rápida de frecuencia $2.1$ rad/s dentro de una envolvente lenta $\sin(0.1t)$, de período $2\pi/0.1\approx63$ s: **pulsaciones**. La energía va y viene entre la
fuerza y la masa. (c) $\lim_{\omega\to2}\frac{-t\sin\omega t}{-2\omega}=\frac t4\sin2t$, que es $\frac{F}{2\omega_0}t\sin\omega_0t$ con $F=1$, $\omega_0=2$ ✓. La resonancia es una pulsación
de período infinito.

</details>

**9 ★★ (datos de la práctica 11).** El circuito RLC de la Práctica 11 tuvo su resonancia en $f_0\approx82.5$ kHz con $Q=\omega_0/\gamma\approx4.75$.
(a) Calcula $\gamma$ y di si el circuito libre es subamortiguado. (b) ¿Cuánto vale la frecuencia $f_d$ de la oscilación libre? (c) ¿En cuánto
tiempo cae la amplitud de la oscilación libre a $1/e$, y cuántas oscilaciones caben en ese tiempo?

<details>
<summary>Pista 1</summary>

$\omega_0=2\pi f_0$; subamortiguado si $\gamma<2\omega_0$, es decir, $Q>\frac12$. La amplitud decae como $e^{-\gamma t/2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\omega_0=5.18\times10^5$ rad/s, $\gamma=\omega_0/Q=1.09\times10^5$ s⁻¹. $Q>\frac12$: subamortiguado. (b) $\omega_d=\omega_0\sqrt{1-\frac{1}{4Q^2}}=0.994\,\omega_0$, $f_d=82.0$ kHz.
(c) $\frac2\gamma=18.3\ \mu$s; caben $18.3\ \mu\text{s}\times82.0\text{ kHz}\approx1.5$ oscilaciones (en general, $Q/\pi$). Con un $Q$ tan bajo la oscilación libre casi no se ve en
el osciloscopio: por eso en el laboratorio se midió la respuesta forzada, barriendo la frecuencia.

</details>

**10 ★★★ (para profundizar).** Para $\ddot x=-\omega^2x$, el método de Euler da $x_{n+1}=x_n+hv_n$, $v_{n+1}=v_n-h\omega^2x_n$. (a) Muestra que $E_n=\omega^2x_n^2+v_n^2$ cumple
$E_{n+1}=(1+\omega^2h^2)E_n$. (b) Con $h=T/100$, ¿por cuánto se multiplica la energía en 10 períodos?

<details>
<summary>Pista 1</summary>

Desarrolla $\omega^2(x_n+hv_n)^2+(v_n-h\omega^2x_n)^2$: los términos cruzados se cancelan.

</details>

<details>
<summary>Solución completa</summary>

(a) $\omega^2x_n^2+2h\omega^2x_nv_n+\omega^2h^2v_n^2+v_n^2-2h\omega^2x_nv_n+h^2\omega^4x_n^2=(1+\omega^2h^2)(\omega^2x_n^2+v_n^2)$. (b) $\omega h=2\pi/100$, y son 1000 pasos:
$(1+0.00395)^{1000}\approx e^{3.94}\approx51$. La energía se multiplica por 51, aunque el paso parezca pequeño. En forma matricial, el paso de Euler tiene valores
propios $1\pm i\omega h$, de módulo mayor que 1.

</details>

**11 ★★★ · opcional.** Halla una solución particular de $\ddot x+3\dot x+2x=e^{-t}$. ¿Por qué no sirve $x_p=Ke^{-t}$?

<details>
<summary>Pista 1</summary>

$-1$ es raíz de $p(s)=s^2+3s+2$. Usa $x_p=\frac{F}{p'(r)}te^{rt}$.

</details>

<details>
<summary>Solución completa</summary>

$p(-1)=0$: $Ke^{-t}$ es solución de la homogénea y da $L[Ke^{-t}]=0$. Con $p'(s)=2s+3$, $p'(-1)=1$: $x_p=te^{-t}$. Comprobación:
$\dot x_p=(1-t)e^{-t}$, $\ddot x_p=(t-2)e^{-t}$, y $(t-2)+3(1-t)+2t=1$ ✓.

</details>

**12 ★★★ (para profundizar, en Python).** Cambia la función `aceleracion` de la receta para simular el péndulo **sin** aproximar, $\ddot\theta=-\frac gL\sin\theta$, con $L=1$ m,
$\theta(0)=60°$ y $\dot\theta(0)=0$. Mide el período (dos cruces seguidos por cero en el mismo sentido) y compáralo con $2\pi\sqrt{L/g}$.

<details>
<summary>Pista 1</summary>

`return -9.8 * np.sin(x)` (con `x` como $\theta$ en radianes). Para el período, busca dónde `sol.sol(tt)[0]` cambia de signo, por ejemplo con
`np.where(np.diff(np.sign(theta)))[0]`.

</details>

<details>
<summary>Solución completa</summary>

$2\pi\sqrt{1/9.8}=2.007$ s y la simulación da $T\approx2.154$ s: un $7.3\,\%$ más largo. A $60°$ la aproximación $\sin\theta\approx\theta$ ya no es buena, y el período
depende de la amplitud (el péndulo real **no** es isócrono). La [U01](u01-osciladores-libres.ipynb) explica esa corrección con la energía.

```python
def aceleracion(t, x, v):
    return -9.8 * np.sin(x)

sol = solve_ivp(derivadas, (0, 10), [np.radians(60), 0.0], dense_output=True, rtol=1e-10, atol=1e-12)
tt = np.linspace(0, 10, 100001); theta = sol.sol(tt)[0]
cruces = tt[np.where((theta[:-1] > 0) & (theta[1:] <= 0))[0]]   # cruces hacia abajo
print("período:", np.mean(np.diff(cruces)), "s")
```

</details>

## Errores comunes

- **Olvidar la $t$ con la raíz doble.** $C_1e^{s_0t}+C_2e^{s_0t}$ es una sola función con una sola constante $(C_1+C_2)$; no alcanza para dos condiciones
  iniciales.
- **Imponer las condiciones iniciales antes de sumar $x_p$.** Las constantes de $x_h$ se calculan con la solución completa $x_h+x_p$.
- **Dejar la respuesta compleja.** $\frac{F}{p(i\omega)}e^{i\omega t}$ es una herramienta; lo que se mide es su parte real.
- **Confundir $\omega_0$, $\omega_d$ y $\omega$.** La natural ($\sqrt{k/m}$), la de la oscilación libre amortiguada ($\sqrt{\omega_0^2-\gamma^2/4}$) y la de la fuerza externa. En
  estado estacionario el sistema oscila a $\omega$, la de la fuerza.

## Quiz

```{quiz} P2 · EDO de segundo orden
? Las raíces de $s^2+6s+25=0$ son $\alpha\pm i\beta$. ¿Cuánto vale $\beta$ (la frecuencia de la oscilación, en rad/s)?
= 4
> $s=-3\pm\sqrt{9-25}=-3\pm4i$.

? La solución general de $\ddot x-2\dot x+x=0$ es:
- [x] $(C_1+C_2t)e^{t}$
- [ ] $C_1e^{t}+C_2e^{t}$ :: Es una sola función: falta la $t$.
- [ ] $C_1e^{t}+C_2e^{-t}$ :: Esas son las raíces de $s^2-1$.
> $p(s)=(s-1)^2$, raíz doble $s=1$.

? ¿Qué valor de $\gamma$ hace crítico el amortiguamiento de $\ddot x+\gamma\dot x+16x=0$?
= 8
> Crítico cuando $\gamma=2\omega_0=2\cdot4$.

? Una solución particular de $\ddot x+3\dot x+2x=6$ es la constante:
= 3
> Con $r=0$: $x_p=6/p(0)=6/2$.

? Para $\ddot x+4x=\cos\omega t$, ¿con qué $\omega$ (positiva) falla la receta $x_p=\operatorname{Re}\frac{e^{i\omega t}}{p(i\omega)}$?
= 2
> $p(2i)=-4+4=0$: es la frecuencia natural. Hay que usar $t\,e^{i\omega t}$ (resonancia).

? Si simulas un oscilador sin fricción con el método de Euler, la energía numérica:
- [x] crece en cada paso
- [ ] se conserva exactamente :: Eso no pasa con ningún método sencillo.
- [ ] decrece en cada paso :: Euler la aumenta: se multiplica por $1+\omega^2h^2$.
> Por eso se usa Euler-Cromer o RK4 (`solve_ivp`).
```

## Tarjetas de repaso

<details>
<summary>Ecuación característica</summary>

$\ddot x+b\dot x+cx=0$: prueba $e^{st}$ → $p(s)=s^2+bs+c=0$. Dos raíces → dos soluciones → dos constantes de las condiciones iniciales.

</details>

<details>
<summary>Tres casos</summary>

Reales distintas: $C_1e^{s_1t}+C_2e^{s_2t}$. Doble: $(C_1+C_2t)e^{s_0t}$. Complejas $\alpha\pm i\beta$: $Ae^{\alpha t}\cos(\beta t+\varphi)$.

</details>

<details>
<summary>Forma física</summary>

$\ddot x+\gamma\dot x+\omega_0^2x=0$: $s=-\frac\gamma2\pm\sqrt{\frac{\gamma^2}4-\omega_0^2}$. Sub ($\gamma<2\omega_0$, oscila con $\omega_d$), crítico ($\gamma=2\omega_0$), sobre ($\gamma>2\omega_0$).

</details>

<details>
<summary>Fuerza externa</summary>

$x=x_h+x_p$; condiciones iniciales a la suma. $f=Fe^{rt}$ → $x_p=\frac{F}{p(r)}e^{rt}$; seno o coseno con $r=i\omega$ y parte real. Si $p(r)=0$: $x_p=\frac{F}{p'(r)}te^{rt}$.

</details>

<details>
<summary>Numérico</summary>

Sistema $(\dot x,\dot v)=(v,F/m)$. Euler gana energía ($\times(1+\omega^2h^2)$ por paso); Euler-Cromer y RK4 no. En Python: `solve_ivp`.

</details>

## Para leer más

- **Stewart** (la edición de varias variables o la completa): el capítulo de **ecuaciones diferenciales de segundo orden**: lineales homogéneas,
  no homogéneas (coeficientes indeterminados) y aplicaciones a resortes y circuitos eléctricos.
- **Apostol**, vol. 1: el capítulo de **introducción a las ecuaciones diferenciales**, con las ecuaciones lineales de segundo orden con
  coeficientes constantes y la demostración de que la solución general tiene dos constantes.
- **Apostol**, vol. 2: el capítulo de **sistemas de ecuaciones diferenciales**, donde el sistema $(\dot x,\dot v)$ se resuelve con matrices; prepara la
  [U03](u03-acoplados-modos.ipynb).
- **Kleppner-Kolenkow**: el capítulo del **oscilador armónico** (oscilador amortiguado y forzado, con la solución por exponenciales complejas).
- **Alonso-Finn**, vol. 1: el capítulo de **movimiento oscilatorio**, en las secciones de oscilaciones amortiguadas y forzadas.
- Otras lecturas estándar: Crawford, *Ondas* (Berkeley vol. 3), el primer capítulo.
