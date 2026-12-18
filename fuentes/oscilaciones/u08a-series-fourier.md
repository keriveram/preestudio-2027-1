# U08A · Series de Fourier desde cero

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U07](u07-limite-continuo.ipynb) (modos de la cuerda), [U05](u05-n-osciladores.ipynb) (proyectar sobre los modos) e
integrales de productos de senos y cosenos ([U2B de Integral](../integral/u2b-trigonometricas.ipynb)).
**Al terminar podrás:** hallar la amplitud de cada modo de una cuerda a partir de su forma inicial, explicar por qué una guitarra suena distinto según dónde se
pulse, calcular la serie de Fourier de una función periódica (onda cuadrada, diente de sierra, triangular, tren de pulsos), usar la paridad para ahorrar
cuentas, reconocer el fenómeno de Gibbs y pasar a la forma exponencial y al espectro.

## La idea · 🟢 NÚCLEO

En la U07 vimos que una cuerda fija en los extremos tiene modos $\sin\frac{n\pi x}{L}$, cada uno con su frecuencia $f_n=\frac{nv}{2L}$, y que el movimiento general es una
suma de modos. Falta la pregunta práctica: **si pulso la cuerda en un punto y la suelto, ¿cuánto de cada modo hay?** La forma inicial es un triángulo, y un
triángulo no se parece a ningún seno. Aun así se puede escribir como suma de senos, y las amplitudes de esa suma deciden **cómo suena** la cuerda.

La herramienta que lo resuelve es la **ortogonalidad**: los senos $\sin\frac{n\pi x}{L}$ se comportan como los vectores perpendiculares de una base, y la amplitud de cada
modo se saca "proyectando" la forma inicial sobre él, igual que en la U03 y la U05. Fourier vio que el truco sirve para **cualquier** función periódica: una onda
cuadrada, el voltaje de un generador o la presión de una nota musical son sumas de armónicos. Esta unidad hace ese camino: primero la cuerda, después la regla
general.

## 1. El problema de la guitarra: la cuerda pulsada · 🟢 NÚCLEO

Una cuerda de largo $L$, fija en $x=0$ y $x=L$, se levanta una altura $h$ en el punto $x=a$ y se suelta desde el reposo. La forma inicial es un triángulo:

$$
y_0(x)=\begin{cases}\dfrac{h\,x}{a}, & 0\le x\le a,\\[2mm] \dfrac{h\,(L-x)}{L-a}, & a\le x\le L.\end{cases}
$$

Cada modo oscila con su frecuencia, y como la cuerda parte del reposo todos arrancan en su máximo (fase cero):

$$
y(x,t)=\sum_{n=1}^{\infty}A_n\sin\frac{n\pi x}{L}\cos\omega_nt,\qquad \omega_n=\frac{n\pi v}{L}.
$$

En $t=0$ los cosenos valen $1$ y la condición inicial pide

$$
y_0(x)=\sum_{n=1}^{\infty}A_n\sin\frac{n\pi x}{L}.
$$

**El truco para despejar $A_m$.** Multiplica los dos lados por $\sin\frac{m\pi x}{L}$ e integra de $0$ a $L$. Las integrales de productos de senos de la
[U2B de Integral](../integral/u2b-trigonometricas.ipynb) dicen que

$$
\int_0^L\sin\frac{n\pi x}{L}\sin\frac{m\pi x}{L}\,dx=\begin{cases}0,& n\neq m,\\ \tfrac L2,& n=m.\end{cases}
$$

De toda la suma sobrevive un solo término, el de $n=m$, y queda $\int_0^Ly_0\sin\frac{m\pi x}{L}dx=A_m\frac L2$:

$$
\boxed{\ A_n=\frac2L\int_0^Ly_0(x)\sin\frac{n\pi x}{L}\,dx\ }
$$

Para el triángulo, la integral se hace por partes en cada tramo (ejercicio 4) y da

$$
A_n=\frac{2hL^2}{\pi^2a(L-a)}\,\frac{\sin(n\pi a/L)}{n^2}.
$$

Esta fórmula explica tres cosas que cualquier guitarrista conoce:

- **Las amplitudes caen como $1/n^2$.** La fundamental domina y los armónicos altos son débiles. Por eso una cuerda pulsada suena "redonda".
- **Pulsar en el centro ($a=L/2$) apaga los armónicos pares**, porque $\sin\frac{n\pi}{2}=0$ para $n$ par: el centro es un nodo de esos modos, y un modo no se excita
  empujando justo en su nodo. Queda $A_n=\frac{8h}{\pi^2n^2}$ para $n$ impar, con signos alternados: $A_1\approx0.81h$, $A_3\approx-0.09h$, $A_5\approx0.03h$.
- **Pulsar cerca del puente ($a$ pequeño) da un sonido más brillante.** Con $a$ pequeño, $\sin\frac{n\pi a}{L}\approx\frac{n\pi a}{L}$ para los primeros modos y $A_n$ cae solo como
  $1/n$: los armónicos altos pesan más. En general, **pulsar en $a=L/m$ apaga el armónico $m$** y sus múltiplos.

> 🔗 **Conexión con la U05.** En la cadena de $N$ masas, la amplitud de cada modo era
> $C_n=\frac{2}{N+1}\sum_jx_j(0)\sin\frac{jn\pi}{N+1}$. Con separación $a_0=\frac{L}{N+1}$ y $x=ja_0$, esa suma es $\frac2L\sum_jy_0(x_j)\sin\frac{n\pi x_j}{L}\,a_0$, una suma de
> Riemann, y con $N\to\infty$ se vuelve la integral de arriba. La ortogonalidad discreta $\sum_j\sin\frac{jn\pi}{N+1}\sin\frac{jm\pi}{N+1}=\frac{N+1}2\delta_{nm}$ se vuelve la
> continua.

**La cuerda golpeada (piano).** Si la cuerda parte **recta** pero con una velocidad inicial $u_0(x)$ (un martillo la golpea), los modos arrancan en cero:
$y=\sum B_n\sin\frac{n\pi x}{L}\sin\omega_nt$, y derivando en $t=0$, $u_0(x)=\sum B_n\omega_n\sin\frac{n\pi x}{L}$. La misma receta da $B_n\omega_n=\frac2L\int_0^Lu_0\sin\frac{n\pi x}{L}dx$.
Un martillo estrecho produce $B_n$ que caen solo como $1/n$ (ejercicio 9): el piano tiene más armónicos altos que la guitarra.

### Ejemplo (pulsar a un quinto de la cuerda)

Una guitarra con $L=0.65$ m, pulsada a $a=13$ cm $=L/5$. Entonces $\sin\frac{n\pi}{5}$ se anula para $n=5,10,15,\dots$: **falta el quinto armónico**. En la cuerda de mi grave
($82.4$ Hz) falta la componente de $412$ Hz. Los demás quedan, con $|A_n|$ proporcional a $|\sin(n\pi/5)|/n^2$: el segundo armónico tiene
$\frac{\sin(2\pi/5)}{4\sin(\pi/5)}\approx0.40$ veces la amplitud de la fundamental, el tercero $\approx0.18$ y el cuarto $\approx0.06$.

## Simulación: la cuerda pulsada como suma de modos

Escoge dónde se pulsa, cuántos modos sumar y el instante. **Izquierda:** la forma inicial (gris punteado) y la suma de los primeros $N$ modos en el instante $t$.
**Derecha:** la amplitud de cada modo, $|A_n|/h$; las barras rojas son los modos que entran en la suma.

```{code-cell}
:tags: [hide-input]
def amplitudes_pulsada(a, n):
    return 2 * np.sin(n * np.pi * a) / (np.pi**2 * a * (1 - a) * n**2)   # L = 1, h = 1

def dibujar_cuerda_pulsada(a=0.2, N=10, t=0.0):
    x = np.linspace(0, 1, 800)
    y0 = np.where(x <= a, x / a, (1 - x) / (1 - a))
    n = np.arange(1, N + 1)
    An = amplitudes_pulsada(a, n)
    y = (An[:, None] * np.sin(n[:, None] * np.pi * x) * np.cos(n[:, None] * 2 * np.pi * t)).sum(0)  # t en períodos 2L/v
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.4), gridspec_kw={"width_ratios": [1.5, 1]})
    a1.plot(x, y0, ":", color="0.5", lw=1.5, label="forma inicial")
    a1.plot(x, y, color="C0", lw=2, label=f"suma de {N} modos")
    a1.plot([0, 1], [0, 0], "s", color="0.4", ms=9)
    a1.set_ylim(-1.25, 1.25); a1.set_xlabel("x / L"); a1.set_ylabel("y / h")
    a1.set_title(f"pulsada en a = {a:.2f} L,  t = {t:.2f} períodos", fontsize=10); a1.legend(fontsize=8, loc="lower right")
    m = np.arange(1, 21)
    Am = np.abs(amplitudes_pulsada(a, m))
    a2.bar(m, Am, color=["C3" if k <= N else "0.7" for k in m])
    a2.set_xticks(m[::2]); a2.set_xlabel("número de modo n"); a2.set_ylabel("|A_n| / h")
    faltan = [int(k) for k in m if Am[k - 1] < 1e-3 * Am.max()]
    a2.set_title("faltan los modos " + ", ".join(map(str, faltan[:4])) + ("…" if len(faltan) > 4 else "") if faltan
                 else "no falta ningún modo de los primeros 20", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_cuerda_pulsada()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_cuerda_pulsada, a=FloatSlider(min=0.05, max=0.95, step=0.01, value=0.2, description="a / L"),
         N=IntSlider(min=1, max=40, value=10, description="modos N"),
         t=FloatSlider(min=0, max=1, step=0.01, value=0, description="t (períodos)"));
```

**Para explorar:**

1. Con $t=0$ sube $N$ desde $1$: con un solo modo la cuerda es un seno; con $5$ ya se parece al triángulo y con $40$ solo se nota el vértice algo redondeado.
2. Pon $a=0.50$: en las barras desaparecen todos los pares. Pon $a=0.20$ y $a=0.25$: faltan el $5$ y el $4$ (con sus múltiplos).
3. Con $N=40$, mueve $t$. La cuerda no se ve como un seno que sube y baja: es una forma de **segmentos rectos** cuyas esquinas viajan por la cuerda y
   rebotan en los extremos. Es lo que en la U07 hacía d'Alembert con las dos mitades del triángulo; aquí sale sumando modos.
4. Compara $a=0.05$ con $a=0.5$: cerca del puente las barras bajan mucho más despacio. Ese es el sonido "metálico" de pulsar junto al puente.

## 2. Ortogonalidad y la serie de Fourier general · 🟢 NÚCLEO

La cuerda era un caso con solo senos (los modos de extremos fijos). Una función **periódica** cualquiera, de período $T$, también necesita cosenos y una constante.
Con $\omega=\frac{2\pi}{T}$ la **serie de Fourier** es

$$
f(t)=\frac{a_0}2+\sum_{n=1}^{\infty}\big(a_n\cos n\omega t+b_n\sin n\omega t\big).
$$

El término $n=1$ es la **fundamental** y los demás son los **armónicos** $2\omega,3\omega,\dots$. Las funciones $1,\cos n\omega t,\sin n\omega t$ son ortogonales en un período:

$$
\int_0^T\cos n\omega t\cos m\omega t\,dt=\int_0^T\sin n\omega t\sin m\omega t\,dt=\tfrac T2\delta_{nm},\qquad\int_0^T\sin n\omega t\cos m\omega t\,dt=0,
$$

para $n,m\ge1$. Multiplicando por cada una e integrando, igual que en la sección 1:

$$
\boxed{\ a_n=\frac2T\int_0^Tf(t)\cos n\omega t\,dt,\qquad b_n=\frac2T\int_0^Tf(t)\sin n\omega t\,dt\ }
$$

El $\frac{a_0}2$ (con el $\frac12$ para que la fórmula de $a_n$ también sirva con $n=0$) es el **promedio** de $f$ en un período. La integral puede ir de $0$ a $T$ o de
$-\frac T2$ a $\frac T2$; da lo mismo porque el integrando es periódico. Con $T=2\pi$ y la variable $x$, las fórmulas son $a_n=\frac1\pi\int_{-\pi}^{\pi}f\cos nx\,dx$ y
$b_n=\frac1\pi\int_{-\pi}^{\pi}f\sin nx\,dx$.

> 🔗 **Conexión con Álgebra Lineal.** En $\mathbb R^3$, si $\mathbf e_1,\mathbf e_2,\mathbf e_3$ son ortogonales, la componente de $\mathbf v$ sobre $\mathbf e_n$ es
> $\frac{\mathbf v\cdot\mathbf e_n}{\mathbf e_n\cdot\mathbf e_n}$. Aquí el "producto punto" de dos funciones es $\int_0^Tf\,g\,dt$, los $\cos n\omega t$ y $\sin n\omega t$ son una base
> ortogonal (infinita) y cada coeficiente es "producto punto sobre norma al cuadrado": $b_n=\frac{\int f\sin n\omega t}{T/2}$. Es la misma cuenta que $C_n$ en la U03.

**La paridad ahorra la mitad del trabajo.** Si $f$ es **par** ($f(-t)=f(t)$), $f\sin n\omega t$ es impar y su integral en $[-\frac T2,\frac T2]$ es cero: **solo hay cosenos**.
Si $f$ es **impar**, solo hay **senos** (y $a_0=0$). Antes de integrar, mira la gráfica: muchas veces la mitad de los coeficientes son cero sin hacer cuentas.
Mover el origen del tiempo cambia la paridad pero no las amplitudes $\sqrt{a_n^2+b_n^2}$ de cada armónico.

## 3. Ejemplos: cuadrada, diente de sierra, triangular y tren de pulsos · 🟢 NÚCLEO

**Onda cuadrada.** $f(x)=1$ en $(0,\pi)$ y $-1$ en $(-\pi,0)$. Es impar: solo senos. Como $f\sin nx$ es par,

$$
b_n=\frac2\pi\int_0^\pi\sin nx\,dx=\frac{2}{n\pi}\,(1-\cos n\pi)=\begin{cases}\dfrac{4}{n\pi},& n\text{ impar},\\ 0,& n\text{ par},\end{cases}
\qquad
f(x)=\frac4\pi\Big(\sin x+\frac{\sin3x}3+\frac{\sin5x}5+\cdots\Big).
$$

Solo armónicos impares, con amplitudes que caen como $1/n$. Corrida un cuarto de período, la cuadrada se vuelve par y la serie es la de cosenos con signos
alternados que se usó en la [U02](u02-forzado-resonancia.ipynb) para forzar un oscilador.

**Diente de sierra.** $f(x)=x$ en $(-\pi,\pi)$, repetida. Impar. Por partes, $b_n=\frac2\pi\int_0^\pi x\sin nx\,dx=\frac{2(-1)^{n+1}}n$:

$$
x=2\Big(\sin x-\frac{\sin2x}2+\frac{\sin3x}3-\cdots\Big),\qquad -\pi<x<\pi.
$$

Aquí aparecen **todos** los armónicos, también con $1/n$.

**Triangular.** $f(x)=|x|$ en $(-\pi,\pi)$. Par: solo cosenos. El promedio es $\frac\pi2$ y $a_n=\frac2\pi\int_0^\pi x\cos nx\,dx=\frac{2}{\pi n^2}\big((-1)^n-1\big)$:

$$
|x|=\frac\pi2-\frac4\pi\Big(\cos x+\frac{\cos3x}{9}+\frac{\cos5x}{25}+\cdots\Big).
$$

Ahora caen como $1/n^2$, igual que en la cuerda pulsada, que también es un triángulo.

**Tren de pulsos rectangulares.** Un pulso de altura $1$ y duración $\tau$ que se repite cada $T$, centrado en $t=0$. El **ciclo útil** es $d=\tau/T$. Es par, su promedio
es $d$ y

$$
a_n=\frac2T\int_{-\tau/2}^{\tau/2}\cos n\omega t\,dt=\frac{2}{n\pi}\sin(n\pi d)=2d\,\frac{\sin(n\pi d)}{n\pi d}.
$$

La función $\frac{\sin u}{u}$ (se llama **sinc**) dibuja la envolvente de los coeficientes. Sus ceros caen en $n=\frac1d,\frac2d,\dots$: con $d=\frac14$ faltan los armónicos $4$, $8$,
$12$… Mientras **más corto es el pulso, más ancha es la envolvente** y más armónicos hacen falta. Esa observación es el corazón de la [U08B](u08b-paquetes-incertidumbre.ipynb).

**Qué tan rápido caen los coeficientes** depende de qué tan suave es la función. Con un salto (cuadrada, diente de sierra), como $1/n$. Continua pero con
esquinas (triangular, cuerda pulsada), como $1/n^2$. Mientras más suave, más rápido caen y menos términos hacen falta para que la suma se parezca a la función.

> 🔗 **Conexión con Cálculo Integral.** Evaluar una serie de Fourier en un punto da sumas de series numéricas de la
> [U5A de Integral](../integral/u5a-sucesiones-series.ipynb). La cuadrada en $x=\frac\pi2$ da $1=\frac4\pi\big(1-\frac13+\frac15-\cdots\big)$, la serie de Leibniz
> $\frac\pi4=1-\frac13+\frac15-\cdots$. La triangular en $x=0$ da $\sum_{n\text{ impar}}\frac1{n^2}=\frac{\pi^2}8$ (ejercicio 6).

> 🧪 **Esto lo mediste en el Lab 10 (circuito RC con osciloscopio).** El generador daba una **onda cuadrada**, que según esta sección es una suma de armónicos
> impares $\frac4\pi\frac{\sin n\omega t}{n}$. El circuito RC deja pasar distinto cada armónico: el voltaje en el condensador recibe cada uno multiplicado por
> $\frac{1}{\sqrt{1+(n\omega\tau)^2}}$, con $\tau=(R+R_{\text{int}})C$ y $R_{\text{int}}\approx50.5\ \Omega$ (el valor que midieron). Los armónicos altos se atenúan, y por eso los bordes de la
> cuadrada se ven **redondeados** en el condensador: las curvas de carga y descarga $e^{-t/\tau}$ que midieron con cursores son la cuadrada sin sus armónicos más altos.
> El ejercicio 10 hace la cuenta.

## Simulación: síntesis de Fourier y el espectro

Escoge una forma de onda y cuántos armónicos sumar. **Izquierda:** la función (gris) y la suma parcial en dos períodos. **Derecha:** la amplitud de cada
armónico, $\sqrt{a_n^2+b_n^2}$, que es el **espectro**. El deslizador del ciclo útil solo cambia el tren de pulsos.

```{code-cell}
:tags: [hide-input]
def serie_forma(forma, x, N, d=0.25):
    n = np.arange(1, N + 1)[:, None]
    if forma == "cuadrada":
        f = np.sign(np.sin(x)); a0 = 0.0
        an = 0 * n; bn = np.where(n % 2 == 1, 4 / (n * np.pi), 0.0)
    elif forma == "diente de sierra":
        f = (x + np.pi) % (2 * np.pi) - np.pi; a0 = 0.0
        an = 0 * n; bn = 2 * (-1.0)**(n + 1) / n
    elif forma == "triangular":
        f = np.abs((x + np.pi) % (2 * np.pi) - np.pi); a0 = np.pi
        an = 2 / (np.pi * n**2) * ((-1.0)**n - 1); bn = 0 * n
    else:
        u = (x + np.pi) % (2 * np.pi) - np.pi
        f = (np.abs(u) < np.pi * d).astype(float); a0 = 2 * d
        an = 2 / (n * np.pi) * np.sin(n * np.pi * d); bn = 0 * n
    s = a0 / 2 + (an * np.cos(n * x) + bn * np.sin(n * x)).sum(0)
    return f, s, np.hypot(an, bn).ravel()

def dibujar_sintesis(forma="cuadrada", N=7, d=0.25):
    x = np.linspace(-2 * np.pi, 2 * np.pi, 3000)
    f, s, amp = serie_forma(forma, x, N, d)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.4), gridspec_kw={"width_ratios": [1.5, 1]})
    a1.plot(x / np.pi, f, color="0.6", lw=1.5, label="función")
    a1.plot(x / np.pi, s, color="C0", lw=1.6, label=f"suma con n ≤ {N}")
    a1.set_ylim(min(f.min(), s.min()) - 0.45, max(f.max(), s.max()) + 0.15)
    a1.set_xlabel("x / π"); a1.set_ylabel("f(x)"); a1.legend(fontsize=8, loc="lower center", ncol=2)
    titulo = f"{forma}: máximo de la suma = {s.max():.3f}  (máximo de f = {f.max():.3f})"
    a1.set_title(titulo, fontsize=10)
    _, _, amp40 = serie_forma(forma, x[:2], 30, d)
    m = np.arange(1, 31)
    a2.bar(m, amp40, color=["C3" if k <= N else "0.7" for k in m])
    a2.set_xticks(m[::2]); a2.set_xlabel("armónico n"); a2.set_ylabel("amplitud √(a_n² + b_n²)")
    a2.set_title("espectro (rojo: los que entran en la suma)", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_sintesis()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_sintesis,
         forma=Dropdown(options=["cuadrada", "diente de sierra", "triangular", "tren de pulsos"], value="cuadrada", description="forma"),
         N=IntSlider(min=1, max=30, value=7, description="armónicos"),
         d=FloatSlider(min=0.05, max=0.95, step=0.05, value=0.25, description="ciclo útil"));
```

**Para explorar:**

1. Con la cuadrada, sube los armónicos de $1$ a $30$. La suma se pega cada vez más a la cuadrada, pero junto a cada salto queda un "cuernito" que no baja:
   el máximo se queda cerca de $1.18$. Es el fenómeno de Gibbs (sección 4).
2. Cambia a triangular con solo $3$ armónicos: ya casi no se distingue de la función. Sus barras caen como $1/n^2$, mucho más rápido que las de la cuadrada.
3. Con el tren de pulsos, pon el ciclo útil en $0.25$: las barras forman la envolvente sinc con ceros en $4$, $8$, $12$… Bájalo a $0.10$: la envolvente se
   ensancha y los ceros se van a $10$, $20$. Pulso más corto, espectro más ancho.
4. Con el ciclo útil en $0.50$ el tren de pulsos es una cuadrada que va de $0$ a $1$ y sus armónicos pares desaparecen, como en la cuadrada de $-1$ a $1$.

## 4. El fenómeno de Gibbs y la convergencia · 🟢 NÚCLEO

Dos hechos sobre cómo se acerca la suma parcial $S_N$ a la función:

- **Donde $f$ es continua, $S_N\to f$.** Donde $f$ salta, la serie converge al **punto medio** del salto. La cuadrada en $x=0$ salta de $-1$ a $1$, y todos los
  $\sin nx$ valen $0$ ahí: la serie da $0$, el promedio.
- **Junto al salto, $S_N$ se pasa siempre de la raya.** Cerca de cada discontinuidad la suma parcial sobrepasa la función en casi un **9 % del tamaño del
  salto**, sin importar cuántos términos se sumen. Al agregar términos, el cuernito se hace más **angosto** y se pega al salto, pero no más **bajo**. Para la
  cuadrada (salto de $2$) el máximo tiende a $\frac2\pi\int_0^\pi\frac{\sin u}{u}du\approx1.179$. Este es el **fenómeno de Gibbs**.

```{code-cell}
:tags: [hide-input]
x = np.linspace(-0.05, 1.2, 4000)
fig, ax = plt.subplots(figsize=(10, 4.2))
ax.plot(x, np.sign(np.sin(x)), color="0.6", lw=1.5, label="cuadrada")
for N, c in [(5, "C0"), (25, "C1"), (101, "C3")]:
    n = np.arange(1, N + 1, 2)[:, None]
    s = (4 / (n * np.pi) * np.sin(n * x)).sum(0)
    ax.plot(x, s, color=c, lw=1.3, label=f"n ≤ {N}: máximo {s.max():.3f}")
ax.axhline(1.179, color="k", ls=":", lw=1); ax.text(1.0, 1.19, "1.179", fontsize=9)
ax.set_xlim(-0.05, 1.2); ax.set_ylim(-0.2, 1.3)
ax.set_xlabel("x (radianes, cerca del salto en x = 0)"); ax.set_ylabel("suma parcial")
ax.set_title("fenómeno de Gibbs: el cuernito se angosta pero su altura no baja", fontsize=10)
ax.legend(fontsize=8, loc="lower right"); plt.tight_layout(); plt.show()
```

En la práctica, Gibbs aparece cuando se cortan las frecuencias altas de una señal con saltos: un filtro ideal que deja pasar hasta cierto armónico produce
oscilaciones junto a cada borde ("ringing"). En imágenes comprimidas se ve como halos junto a los bordes nítidos.

## 5. Forma exponencial y representación espectral · 🟢 NÚCLEO

Con $\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}2$ y $\sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}$ (la fórmula de Euler de la [P1](p1-complejos-fasores.ipynb)), la serie se escribe más corta, con
frecuencias positivas y negativas:

$$
\boxed{\ f(t)=\sum_{n=-\infty}^{\infty}c_n\,e^{in\omega t},\qquad c_n=\frac1T\int_0^Tf(t)\,e^{-in\omega t}\,dt\ }
$$

La relación con la forma real es $c_0=\frac{a_0}2$, $c_n=\frac{a_n-ib_n}2$ y $c_{-n}=\overline{c_n}$ (si $f$ es real). Una sola fórmula reemplaza las de $a_n$ y $b_n$, y la
ortogonalidad es más limpia: $\frac1T\int_0^Te^{in\omega t}e^{-im\omega t}dt=\delta_{nm}$.

Para la cuadrada: $c_n=\frac{-2i}{n\pi}$ para $n$ impar (positivo o negativo) y $0$ para $n$ par. El módulo $|c_n|=\frac{2}{n\pi}$ es la mitad de $b_n$: cada armónico real se reparte
entre $+n\omega$ y $-n\omega$.

La **representación espectral** de una señal es la gráfica de $|c_n|$ (o de $\sqrt{a_n^2+b_n^2}$) contra la frecuencia $n\omega$: una fila de barras en los múltiplos de la
fundamental. Es lo que muestra un analizador de espectro, y es la otra cara de la misma señal: la gráfica de $f(t)$ dice **cuándo**, el espectro dice **con qué
frecuencias**.

**Energía en cada armónico** (🔵 PROFUNDIZACIÓN). El **teorema de Parseval** dice que el promedio de $f^2$ en un período es la suma de las contribuciones de cada armónico:

$$
\frac1T\int_0^Tf^2\,dt=\sum_{n=-\infty}^{\infty}|c_n|^2=\Big(\frac{a_0}2\Big)^2+\frac12\sum_{n=1}^{\infty}\big(a_n^2+b_n^2\big).
$$

Si $f$ es un voltaje sobre una resistencia, $f^2$ es la potencia, y Parseval dice que **la potencia promedio se reparte entre los armónicos sin términos
cruzados**: es la ortogonalidad otra vez. Para la cuadrada, $f^2=1$ y la suma da $\frac12\cdot\frac{16}{\pi^2}\sum_{n\text{ impar}}\frac1{n^2}=\frac{8}{\pi^2}\cdot\frac{\pi^2}{8}=1$ ✓. La
fundamental sola lleva $\frac{8}{\pi^2}\approx81\%$ de la potencia.

> 🔗 **Conexión con Cálculo Integral.** Los coeficientes $a_n$ y $b_n$ son las integrales de productos de senos y cosenos de la [U2B de Integral](../integral/u2b-trigonometricas.ipynb): su ortogonalidad es lo que permite proyectar $f$ sobre cada armónico.

## Ejercicios

**1 ★.** Comprueba con la identidad $\sin A\sin B=\frac12[\cos(A-B)-\cos(A+B)]$ que $\int_0^L\sin\frac{2\pi x}L\sin\frac{3\pi x}L\,dx=0$ y que $\int_0^L\sin^2\frac{3\pi x}L\,dx=\frac L2$.

<details>
<summary>Pista 1</summary>

El primero es $\frac12\int_0^L\big[\cos\frac{\pi x}L-\cos\frac{5\pi x}L\big]dx$. Cada coseno da una vuelta completa o media vuelta en $[0,L]$.

</details>

<details>
<summary>Solución completa</summary>

$\frac12\big[\frac{L}{\pi}\sin\frac{\pi x}{L}-\frac{L}{5\pi}\sin\frac{5\pi x}{L}\big]_0^L=0$. Para el segundo, $\sin^2u=\frac12(1-\cos2u)$: $\frac12\int_0^L\big(1-\cos\frac{6\pi x}L\big)dx=\frac L2$.

</details>

**2 ★.** Sin integrar, di qué coeficientes son cero en cada caso: (a) $f(x)=x^3$ en $(-\pi,\pi)$; (b) $f(x)=\cos^2x$; (c) la cuadrada que vale $1$ en $(-\frac\pi2,\frac\pi2)$ y $-1$
en el resto del período.

<details>
<summary>Pista 1</summary>

Mira la paridad. Para (b), usa una identidad para escribirla ya como serie.

</details>

<details>
<summary>Solución completa</summary>

(a) Impar: todos los $a_n$ (y $a_0$). (b) $\cos^2x=\frac12+\frac12\cos2x$ ya es su serie: $a_0=1$, $a_2=\frac12$ y todo lo demás es cero. (c) Par: todos los $b_n$. Además, como
la gráfica es antisimétrica alrededor de $x=\frac\pi2$, también se anulan los $a_n$ pares.

</details>

**3 ★ ⏭️** *(repite la sección 3).* Halla la serie de la cuadrada que vale $0$ en $(-\pi,0)$ y $1$ en $(0,\pi)$.

<details>
<summary>Pista 1</summary>

Es $\frac12+\frac12\times$ (la cuadrada de $-1$ a $1$).

</details>

<details>
<summary>Solución completa</summary>

$\frac12+\frac2\pi\big(\sin x+\frac{\sin3x}3+\frac{\sin5x}5+\cdots\big)$.

</details>

**4 ★★ (la fórmula de la cuerda pulsada).** Calcula $A_n=\frac2L\int_0^Ly_0\sin\frac{n\pi x}L\,dx$ para el triángulo de la sección 1 y comprueba la fórmula.

<details>
<summary>Pista 1</summary>

Llama $k=\frac{n\pi}L$. Por partes, $\int x\sin kx\,dx=-\frac{x\cos kx}{k}+\frac{\sin kx}{k^2}$.

</details>

<details>
<summary>Pista 2</summary>

En el primer tramo sale $\frac ha\big[-\frac{a\cos ka}k+\frac{\sin ka}{k^2}\big]$. En el segundo, cambia a $u=L-x$ y usa $\sin(n\pi-\theta)=-(-1)^n\sin\theta$ y
$\cos(n\pi-\theta)=(-1)^n\cos\theta$: queda $\frac{h\cos ka}{k}+\frac{h\sin ka}{(L-a)k^2}$.

</details>

<details>
<summary>Solución completa</summary>

Sumando los dos tramos, los términos $\pm\frac{h\cos ka}{k}$ se cancelan y quedan $\frac{h\sin ka}{k^2}\big(\frac1a+\frac1{L-a}\big)=\frac{h\sin ka}{k^2}\frac{L}{a(L-a)}$. Multiplicando por $\frac2L$ y
con $k^2=\frac{n^2\pi^2}{L^2}$: $A_n=\frac{2hL^2}{\pi^2a(L-a)}\frac{\sin(n\pi a/L)}{n^2}$ ✓.

</details>

**5 ★★ (tipo tarea: la guitarra).** La cuerda de la ($110$ Hz, $L=0.65$ m) se pulsa a $16.25$ cm del puente con una altura de $3$ mm. (a) ¿Qué armónico falta?
(b) ¿Cuál es la amplitud de la fundamental y la del segundo armónico? (c) ¿Qué frecuencias en Hz tiene el sonido hasta $1$ kHz?

<details>
<summary>Pista 1</summary>

$16.25$ cm $=L/4$. Usa $A_n=\frac{2hL^2}{\pi^2a(L-a)}\frac{\sin(n\pi a/L)}{n^2}$ con $a=L/4$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\sin\frac{n\pi}4=0$ para $n=4,8,\dots$: faltan el cuarto armónico ($440$ Hz) y sus múltiplos. (b) $\frac{2hL^2}{\pi^2a(L-a)}=\frac{2h}{\pi^2\cdot\frac14\cdot\frac34}=\frac{32h}{3\pi^2}\approx1.08h$.
$A_1=1.08h\sin\frac\pi4\approx0.76h\approx2.3$ mm y $A_2=1.08h\frac{\sin(\pi/2)}4\approx0.27h\approx0.81$ mm. (c) $110$, $220$, $330$, $550$, $660$, $770$ y $990$ Hz (faltan $440$ y $880$).

</details>

**6 ★★.** Usa la serie de la triangular en $x=0$ para mostrar que $1+\frac19+\frac1{25}+\cdots=\frac{\pi^2}8$. Después, separando pares e impares, deduce que
$\sum_{n=1}^\infty\frac1{n^2}=\frac{\pi^2}6$.

<details>
<summary>Pista 1</summary>

$|0|=0$. Para la segunda parte, $\sum\frac1{n^2}=\sum_{\text{impares}}+\sum_{\text{pares}}$ y $\sum_{\text{pares}}\frac1{(2m)^2}=\frac14\sum\frac1{m^2}$.

</details>

<details>
<summary>Solución completa</summary>

$0=\frac\pi2-\frac4\pi\sum_{\text{impar}}\frac1{n^2}$ da $\sum_{\text{impar}}\frac1{n^2}=\frac{\pi^2}8$. Si $S=\sum\frac1{n^2}$, entonces $S=\frac{\pi^2}8+\frac S4$, y $S=\frac{\pi^2}6$.

</details>

**7 ★★.** Halla la serie de $|\sin x|$ (la salida de un rectificador de onda completa). ¿Cuál es su frecuencia fundamental, comparada con la de $\sin x$?

<details>
<summary>Pista 1</summary>

Es par y tiene período $\pi$. Usa $\sin x\cos nx=\frac12[\sin(1+n)x+\sin(1-n)x]$ en $a_n=\frac2\pi\int_0^\pi\sin x\cos nx\,dx$.

</details>

<details>
<summary>Solución completa</summary>

$a_0/2=\frac2\pi$ (el promedio) y $a_n=-\frac{4}{\pi(n^2-1)}$ para $n$ par, $0$ para $n$ impar:
$|\sin x|=\frac2\pi-\frac4\pi\big(\frac{\cos2x}3+\frac{\cos4x}{15}+\frac{\cos6x}{35}+\cdots\big)$. La fundamental es $2\omega$: el doble. Por eso un rectificador de $60$ Hz deja un zumbido
de $120$ Hz.

</details>

**8 ★★ ⏭️** *(repite la sección 5).* Calcula $c_n$ para el diente de sierra $f(x)=x$ en $(-\pi,\pi)$ directamente con la fórmula exponencial, y comprueba que $c_n=\frac{a_n-ib_n}2$.

<details>
<summary>Solución completa</summary>

Por partes, $c_n=\frac1{2\pi}\int_{-\pi}^{\pi}xe^{-inx}dx=\frac{i(-1)^n}{n}$ para $n\neq0$, y $c_0=0$. Con $a_n=0$ y $b_n=\frac{2(-1)^{n+1}}n$: $\frac{-ib_n}2=\frac{-i(-1)^{n+1}}{n}=\frac{i(-1)^n}n$ ✓.

</details>

**9 ★★★ (el piano).** Un martillo de ancho $\delta$ golpea la cuerda en reposo alrededor de $x=a$ y le da una velocidad $u$ en ese tramo (cero en el resto). (a) Halla $B_n$ si
$\delta\ll L$. (b) ¿Cómo caen con $n$? Compara con la cuerda pulsada. (c) ¿Qué pasa si el martillo pega en $a=L/7$, como en muchos pianos?

<details>
<summary>Pista 1</summary>

$B_n\omega_n=\frac2L\int_0^Lu_0\sin\frac{n\pi x}Ldx$. Si $\delta$ es pequeño, el seno es casi constante en el tramo.

</details>

<details>
<summary>Solución completa</summary>

(a) $B_n\omega_n\approx\frac2Lu\delta\sin\frac{n\pi a}L$, y con $\omega_n=\frac{n\pi v}L$: $B_n=\frac{2u\delta}{n\pi v}\sin\frac{n\pi a}L$. (b) Como $1/n$: los armónicos altos pesan más que en la cuerda
pulsada ($1/n^2$), por eso el piano suena más brillante (mientras $n\delta\ll L$; un martillo ancho y blando corta los muy altos). (c) Se apaga el séptimo armónico y sus
múltiplos. El séptimo armónico desafina con la escala usual, y se suele decir que por eso los fabricantes eligieron un punto cercano a $L/7$.

</details>

**10 ★★ (el Lab 10).** Una cuadrada de $10$ kHz entra a un RC con $C=0.1\ \mu$F y solo la resistencia interna del generador, $R_{\text{int}}\approx50.5\ \Omega$. El voltaje en el
condensador recibe cada armónico multiplicado por $\frac1{\sqrt{1+(n\omega\tau)^2}}$. (a) Calcula $\tau$ y $\omega\tau$. (b) ¿Desde qué armónico la amplitud queda en menos de la
mitad? (c) Si la frecuencia sube a $100$ kHz, ¿qué le pasa a la forma de la onda en el condensador?

<details>
<summary>Pista 1</summary>

La mitad ocurre cuando $1+(n\omega\tau)^2=4$, es decir $n\omega\tau=\sqrt3$. Solo hay armónicos impares.

</details>

<details>
<summary>Solución completa</summary>

(a) $\tau=50.5\times0.1\times10^{-6}\approx5.1\ \mu$s y $\omega\tau=2\pi\cdot10^4\cdot5.1\times10^{-6}\approx0.32$. (b) $n>\sqrt3/0.32\approx5.4$: desde el séptimo armónico. La fundamental
pasa casi entera ($0.95$), así que se ve una cuadrada con los bordes redondeados. (c) Con $\omega\tau\approx3.2$ hasta la fundamental se atenúa ($\approx0.3$), y cada armónico sale
con un factor $\approx\frac1{n\omega\tau}$: las amplitudes pasan de $\frac1n$ a $\frac1{n^2}$, como las de la triangular. El condensador no alcanza a cargarse y su voltaje es casi una
**onda triangular** pequeña: el RC integra la cuadrada.

</details>

**11 ★★★ (🔵 PROFUNDIZACIÓN: energía de la cuerda pulsada).** La energía de un modo $A_n\sin k_nx\cos\omega_nt$ es $E_n=\frac14\mu L\omega_n^2A_n^2$, y la energía inicial del
triángulo es la potencial $\frac T2\int_0^Ly_0'^2dx$. (a) Calcula la energía inicial. (b) Muestra que $\sum E_n$ da lo mismo, usando $\sum_{n\ge1}\frac{\sin^2n\theta}{n^2}=\frac{\theta(\pi-\theta)}2$
para $0\le\theta\le\pi$. (c) Con $a=L/2$, ¿qué fracción de la energía lleva la fundamental?

<details>
<summary>Pista 1</summary>

La pendiente vale $\frac ha$ en un tramo y $-\frac h{L-a}$ en el otro. Para (b), $\mu\omega_n^2=T\frac{n^2\pi^2}{L^2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac T2\big(\frac{h^2}a+\frac{h^2}{L-a}\big)=\frac{Th^2L}{2a(L-a)}$. (b) $E_n=\frac{T\pi^2}{4L}n^2A_n^2=\frac{Th^2L^3}{\pi^2a^2(L-a)^2}\frac{\sin^2(n\pi a/L)}{n^2}$, y con $\theta=\frac{\pi a}L$ la suma da
$\frac{Th^2L^3}{\pi^2a^2(L-a)^2}\cdot\frac{\pi^2a(L-a)}{2L^2}=\frac{Th^2L}{2a(L-a)}$ ✓. (c) $E_1/E=\frac{8}{\pi^2}\approx81\%$, la misma fracción que la fundamental de la cuadrada.

</details>

## Errores comunes

- **Olvidar el $\frac12$ de $a_0$.** Con la fórmula $a_n=\frac2T\int f\cos n\omega t$, el término constante es $\frac{a_0}2$, que es el promedio de $f$. Si escribes $a_0$ solo, la serie
  queda corrida.
- **Integrar sin mirar la paridad.** Media hora de integrales por partes para descubrir que todos los $a_n$ eran cero porque la función era impar.
- **Creer que Gibbs desaparece con más términos.** El sobrepaso de $\approx9\%$ del salto se queda; solo se hace más angosto.
- **Confundir $\sin n\pi$ con $\cos n\pi$.** $\sin n\pi=0$ siempre; $\cos n\pi=(-1)^n$. Casi todos los coeficientes "raros" salen de equivocarse aquí.
- **Pensar que los armónicos ausentes "no se pueden tocar".** Pulsar en $L/5$ apaga el quinto armónico **de esa pulsada**; tocando en otro punto vuelve.
- **Usar la serie de senos fuera de $[0,L]$ como si fuera la función.** La serie de la cuerda repite la forma de manera impar y periódica; fuera de la cuerda
  no describe nada físico.

## Quiz

```{quiz} U08A · Series de Fourier
? Una cuerda fija en los extremos se pulsa exactamente en su centro. ¿Qué armónicos faltan en su sonido?
- [x] todos los pares
- [ ] todos los impares :: La fundamental ($n=1$) es la más fuerte.
- [ ] ninguno :: El centro es nodo de los modos pares.
> $\sin\frac{n\pi}2=0$ para $n$ par.

? En la serie de la cuadrada, $f=\frac4\pi\sum_{\text{impar}}\frac{\sin nx}n$, ¿cuánto vale $b_3$? (con dos decimales)
= 0.42 ~ 2%
> $b_3=\frac{4}{3\pi}\approx0.42$.

? Si $f$ es par, su serie de Fourier tiene:
- [x] solo cosenos (y la constante)
- [ ] solo senos :: Eso es para funciones impares.
- [ ] senos y cosenos siempre :: La paridad anula la mitad.
> $f\sin n\omega t$ es impar y su integral simétrica es cero.

? La serie de Fourier de una función con un salto de $-1$ a $3$ en $x_0$, ¿a qué valor converge en $x_0$?
= 1 ~ 1%
> Al punto medio, $\frac{-1+3}2=1$.

? ¿Cuál se parece más a su función con solo 3 términos?
- [x] la onda triangular
- [ ] la onda cuadrada :: Tiene saltos: coeficientes como $1/n$ y Gibbs.
- [ ] el diente de sierra :: También tiene saltos.
> Continua con esquinas: coeficientes como $1/n^2$.

? Un tren de pulsos tiene ciclo útil $d=0.2$. ¿Cuál es el primer armónico que falta?
= 5 ~ 1%
> Los ceros de $\sin(n\pi d)$ caen en $n=1/d=5$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Cuerda pulsada</summary>

$y=\sum A_n\sin\frac{n\pi x}L\cos\omega_nt$ con $A_n=\frac2L\int_0^Ly_0\sin\frac{n\pi x}Ldx$. Triángulo en $a$: $A_n\propto\frac{\sin(n\pi a/L)}{n^2}$. Pulsar en $L/m$ apaga el armónico $m$.

</details>

<details>
<summary>🃏 Coeficientes de Fourier</summary>

$f=\frac{a_0}2+\sum(a_n\cos n\omega t+b_n\sin n\omega t)$, $a_n=\frac2T\int_0^Tf\cos n\omega t$, $b_n=\frac2T\int_0^Tf\sin n\omega t$. Proyectar sobre una base ortogonal. Par: solo cosenos; impar:
solo senos.

</details>

<details>
<summary>🃏 Series que hay que saber</summary>

Cuadrada: $\frac4\pi\sum_{\text{impar}}\frac{\sin nx}n$. Diente de sierra: $2\sum\frac{(-1)^{n+1}\sin nx}n$. Triangular: $\frac\pi2-\frac4\pi\sum_{\text{impar}}\frac{\cos nx}{n^2}$. Pulsos: $a_n=2d\,\mathrm{sinc}(n\pi d)$.

</details>

<details>
<summary>🃏 Convergencia y Gibbs</summary>

Salto: coeficientes como $1/n$; esquina: $1/n^2$. En el salto converge al punto medio. Gibbs: sobrepaso de $\approx9\%$ del salto que no desaparece, solo se angosta.

</details>

<details>
<summary>🃏 Forma exponencial</summary>

$f=\sum c_ne^{in\omega t}$, $c_n=\frac1T\int_0^Tfe^{-in\omega t}dt$, $c_n=\frac{a_n-ib_n}2$. Espectro: $|c_n|$ contra $n\omega$. Parseval: $\overline{f^2}=\sum|c_n|^2$.

</details>

## Para leer más

- **Alonso-Finn**, vol. 1: la sección de **análisis de Fourier del movimiento periódico**, al final del capítulo de movimiento oscilatorio; y vol. 2, el capítulo
  de **movimiento ondulatorio**, donde están las ondas estacionarias en una cuerda.
- **Stewart**: las integrales de productos de senos y cosenos, en la sección de integrales trigonométricas, y las series de Leibniz y de $\sum1/n^2$ en el
  capítulo de series.
- Lecturas estándar que no tienes: Crawford, *Ondas* (Berkeley vol. 3), el capítulo de sistemas continuos y análisis de Fourier, donde está la cuerda pulsada;
  French, *Vibraciones y ondas*, el capítulo de modos normales de sistemas continuos y análisis de Fourier.
