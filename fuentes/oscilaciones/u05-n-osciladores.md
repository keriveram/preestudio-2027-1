# U05 · N osciladores acoplados

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U03](u03-acoplados-modos.ipynb) (método matricial) e identidades trigonométricas de suma de ángulos
(sección 2.4 de [Antes de empezar](nivelacion.ipynb)).
**Al terminar podrás:** plantear la ecuación de una cadena de $N$ masas, deducir sus $N$ modos (formas senoidales) y frecuencias, interpretar la relación
de dispersión $\omega(k)=2\omega_0\sin\frac{ka}2$, reconocer el límite de onda larga que lleva a la cuerda continua y la frecuencia de corte, y escribir un movimiento
cualquiera como suma de modos.

## La idea · Esencial

Con dos osciladores hubo dos modos. Con $N$ habrá $N$, y resolver un determinante de $N\times N$ a mano es imposible. Pero una cadena de masas iguales
tiene tanta simetría que los modos se **adivinan**: son ondas estacionarias, senos muestreados en las posiciones de las masas. La frecuencia de cada
modo depende de cuántas "jorobas" tiene, a través de una sola fórmula, la **relación de dispersión**. Con ella se ven dos cosas que van a dominar el
resto del curso: si la onda es mucho más larga que la separación entre masas, la cadena se comporta como una cuerda continua (U07); y hay una
**frecuencia máxima** por encima de la cual la cadena no puede oscilar (U06). Es también el modelo más simple de un sólido: los átomos de un cristal
unidos por "resortes".

## 1. La cadena de masas y resortes · Esencial

$N$ masas $m$ en línea, separadas una distancia $a$ en equilibrio, unidas por resortes $k$, con los dos extremos fijos a paredes. Si $x_j$ es el desplazamiento
de la masa $j$ (con $x_0=x_{N+1}=0$ por las paredes), el resorte de la derecha la jala con $k(x_{j+1}-x_j)$ y el de la izquierda con $-k(x_j-x_{j-1})$:

$$
m\ddot x_j=k\,(x_{j+1}-2x_j+x_{j-1}),\qquad j=1,\dots,N .
$$

Con $\omega_0^2=k/m$, en forma matricial $\ddot{\mathbf x}=-\omega_0^2A\mathbf x$, donde $A$ es **tridiagonal**: $2$ en la diagonal y $-1$ justo arriba y abajo.

**La cuerda con cuentas.** $N$ cuentas de masa $m$ en una cuerda sin masa con tensión $T$, separadas $a$, que se mueven **transversalmente** ($y_j$). Para ángulos pequeños, la
fuerza vertical de cada tramo es $T$ por la pendiente, $T\frac{y_{j+1}-y_j}{a}$, y queda la misma ecuación con

$$
\omega_0^2=\frac{T}{ma}.
$$

Por eso todo lo que sigue sirve para las dos: cadena longitudinal y cuerda con cuentas transversal.

## 2. Los modos: senos muestreados · Esencial

Prueba un modo de la forma $x_j=C\sin(j\theta)\cos\omega t$. Con la identidad $\sin(j+1)\theta+\sin(j-1)\theta=2\sin j\theta\cos\theta$:

$$
-\omega^2\sin j\theta=\omega_0^2\left[2\sin j\theta\cos\theta-2\sin j\theta\right]\quad\Longrightarrow\quad\omega^2=2\omega_0^2(1-\cos\theta)=4\omega_0^2\sin^2\frac\theta2 .
$$

La pared de la izquierda ($x_0=\sin0=0$) se cumple sola. La de la derecha pide $\sin(N+1)\theta=0$, es decir $\theta_n=\frac{n\pi}{N+1}$. Entonces el modo $n$ tiene

$$
\boxed{\ x_j^{(n)}=\sin\frac{jn\pi}{N+1},\qquad\omega_n=2\omega_0\sin\frac{n\pi}{2(N+1)},\qquad n=1,2,\dots,N.\ }
$$

Solo hay $N$ modos distintos: con $n=N+1$ todas las masas quedan quietas, y con $n>N+1$ se repiten los anteriores (cambiados de signo). El modo $n=1$ es una
sola joroba (todas en fase, la más lenta); el modo $n=N$ alterna de signo masa a masa (vecinas en oposición, la más rápida).

**Verificación con la U03.** Con $N=2$: $\omega_1=2\omega_0\sin\frac\pi6=\omega_0$ y $\omega_2=2\omega_0\sin\frac\pi3=\sqrt3\,\omega_0$, con formas $(\sin\frac\pi3,\sin\frac{2\pi}3)\propto(1,1)$ y
$(\sin\frac{2\pi}3,\sin\frac{4\pi}3)\propto(1,-1)$. Es el sistema simétrico con $\kappa=k$ ✓.

> **Conexión con Álgebra Lineal.** La matriz tridiagonal $A$ (con $2$ en la diagonal y $-1$ al lado) es una de las pocas matrices cuyos valores y
> vectores propios tienen fórmula cerrada: $\lambda_n=2-2\cos\frac{n\pi}{N+1}$ con vectores $\left(\sin\frac{jn\pi}{N+1}\right)_j$. Como $A$ es simétrica, esos vectores son
> ortogonales: $\sum_{j=1}^N\sin\frac{jn\pi}{N+1}\sin\frac{jm\pi}{N+1}=\frac{N+1}{2}\delta_{nm}$. Es la versión discreta de la ortogonalidad de senos que da las series de
> Fourier en la [U08A](u08a-series-fourier.ipynb).

> **Conexión con Mecánica Analítica I.** ¿Por qué senos? En la [U06 de Analítica](../analitica/u06-simetrias-noether.ipynb) las simetrías del lagrangiano
> clasifican los modos. Si la cadena se cierra en un anillo, correr todas las masas un sitio deja el lagrangiano igual, y los modos son $e^{ij\theta}$, que esa
> traslación solo multiplica por $e^{i\theta}$. Las paredes obligan a combinar $e^{ij\theta}$ y $e^{-ij\theta}$ en un seno que se anule en los extremos.

## 3. La relación de dispersión · Esencial

Escribe la posición de la masa $j$ como $z_j=ja$ y el largo total como $L=(N+1)a$. El modo $n$ es $\sin(k_nz_j)$ con **número de onda** $k_n=\frac{n\pi}{L}$ (longitud de onda
$\lambda_n=2L/n$): una onda estacionaria de la cuerda, **muestreada** en las masas. Y su frecuencia es

$$
\omega(k)=2\omega_0\left|\sin\frac{ka}{2}\right| .
$$

Esa función, frecuencia contra número de onda, es la **relación de dispersión** de la cadena. Dice todo:

- **Onda larga** ($\lambda\gg a$, es decir $ka\ll1$): $\sin\frac{ka}2\approx\frac{ka}2$ y $\omega\approx(a\omega_0)\,k=vk$. La frecuencia es proporcional a $k$, como en una cuerda continua con
  velocidad $v=a\omega_0$. Para la cuerda con cuentas, $v=a\sqrt{\frac{T}{ma}}=\sqrt{\frac{T}{m/a}}=\sqrt{T/\mu}$, con $\mu=m/a$ la masa por unidad de longitud: la velocidad de las
  ondas en una cuerda.
- **Onda corta** ($ka\to\pi$, $\lambda\to2a$): vecinas en oposición. La frecuencia llega a su máximo, $\omega_{\max}=2\omega_0$, la **frecuencia de corte**. La cadena no tiene modos
  más rápidos: si se la fuerza por encima de $2\omega_0$, la respuesta no se propaga (U06).
- **Dispersión.** La **velocidad de fase** $v_f=\omega/k$ disminuye al crecer $k$: ondas de distinta longitud viajan a distinta velocidad. Un pulso, que mezcla muchas
  longitudes de onda, se deforma al viajar (simulación 2). Es la misma razón por la que un prisma separa los colores: en el vidrio, la luz de distinta
  frecuencia viaja a distinta velocidad.

```{code-cell}
:tags: [hide-input]
fig, ax = plt.subplots(figsize=(9.5, 4.4))
ka = np.linspace(0, np.pi, 300)
ax.plot(ka, 2 * np.sin(ka / 2), "k", lw=2, label="ω = 2ω₀ sin(ka/2)")
ax.plot(ka, ka, "C7", ls="--", lw=1.5, label="cuerda continua: ω = (aω₀) k")
for N, c, mk in [(5, "C3", "o"), (10, "C0", "s"), (30, "C2", ".")]:
    n = np.arange(1, N + 1); kan = n * np.pi / (N + 1)
    ax.plot(kan, 2 * np.sin(kan / 2), mk, color=c, ms=7 if mk != "." else 9, label=f"modos de N = {N}")
ax.axhline(2, color="C1", ls=":", lw=1.2); ax.text(2.0, 2.07, "frecuencia de corte 2ω₀", color="C1", fontsize=9)
ax.set_xlim(0, np.pi * 1.02); ax.set_ylim(0, 2.4)
ax.set_xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi]); ax.set_xticklabels(["0", "π/4", "π/2", "3π/4", "π"])
ax.set_xlabel("ka  (número de onda × separación)"); ax.set_ylabel("ω / ω₀")
ax.set_title("relación de dispersión de la cadena: los modos son puntos sobre una sola curva", fontsize=10)
ax.legend(fontsize=8, loc="lower right"); plt.tight_layout(); plt.show()
```

Con más masas, los modos llenan la curva más densamente, pero la curva es la misma. Los primeros modos están cerca de la recta de la cuerda continua; los
últimos se quedan por debajo.

## Simulación: los modos de la cadena

Escoge el número de masas $N$ y el modo $n$ (si $n>N$ se usa $n=N$). A la izquierda, la forma del modo en varios instantes de un período: los puntos son las
masas (con desplazamiento transversal, como en la cuerda con cuentas) y la línea punteada es el seno continuo que muestrean. A la derecha, el modo sobre la
curva de dispersión.

```{code-cell}
:tags: [hide-input]
def dibujar_modos_cadena(N=8, n=3):
    n = min(n, N)
    j = np.arange(0, N + 2); z = j / (N + 1)                 # posiciones z/L, con paredes en 0 y 1
    forma = np.sin(j * n * np.pi / (N + 1))
    zz = np.linspace(0, 1, 400)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw={"width_ratios": [1.6, 1]})
    for fase, alfa in zip(np.linspace(0, np.pi, 5), [1, 0.55, 0.3, 0.55, 1]):
        c = np.cos(fase)
        a1.plot(z, c * forma, "-", color="C0", lw=1, alpha=alfa)
        a1.plot(z[1:-1], c * forma[1:-1], "o", color="C0", ms=7, alpha=alfa)
    a1.plot(zz, np.sin(n * np.pi * zz), "k:", lw=1.2, label="sin(nπz/L)")
    a1.plot([0, 1], [0, 0], "s", color="0.4", ms=9, label="extremos fijos")
    a1.set_ylim(-1.35, 1.35); a1.set_xlabel("posición z / L"); a1.set_ylabel("desplazamiento (forma del modo)")
    wn = 2 * np.sin(n * np.pi / (2 * (N + 1)))
    a1.set_title(f"N = {N}, modo n = {n}:  ω_n = 2ω₀ sin(nπ/(2(N+1))) = {wn:.3f} ω₀", fontsize=10)
    a1.legend(fontsize=8, loc="lower left", ncol=2)
    ka = np.linspace(0, np.pi, 300)
    a2.plot(ka, 2 * np.sin(ka / 2), "k", lw=1.5); a2.plot(ka, ka, "C7", ls="--", lw=1)
    kan = np.arange(1, N + 1) * np.pi / (N + 1)
    a2.plot(kan, 2 * np.sin(kan / 2), "o", color="C0", ms=5)
    a2.plot(n * np.pi / (N + 1), wn, "o", color="C3", ms=11)
    a2.set_xticks([0, np.pi / 2, np.pi]); a2.set_xticklabels(["0", "π/2", "π"])
    a2.set_ylim(0, 2.3); a2.set_xlabel("ka"); a2.set_ylabel("ω / ω₀")
    a2.set_title(f"λ = 2L/n = {2 * (N + 1) / n:.2f} a", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_modos_cadena()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_modos_cadena, N=IntSlider(min=1, max=30, value=8, description="N"),
         n=IntSlider(min=1, max=30, value=3, description="modo n"));
```

**Para explorar:**

1. Con $N=8$ recorre $n=1,\dots,8$: el número de cruces por cero (nodos interiores) es $n-1$.
2. Con $n=N$ las masas vecinas van en oposición y la línea punteada oscila más rápido que la separación entre masas: el seno "real" no se ve, solo sus
   muestras. Es el modo de la frecuencia de corte.
3. Con $N=30$ y $n=2$ el punto rojo está casi sobre la recta: ese modo es prácticamente el de una cuerda continua.

## 4. Cualquier movimiento como suma de modos · Esencial

El movimiento general es

$$
x_j(t)=\sum_{n=1}^NC_n\sin\frac{jn\pi}{N+1}\cos(\omega_nt+\varphi_n).
$$

Si la cadena parte del reposo con desplazamientos $x_j(0)$, entonces $\varphi_n=0$ y, por la ortogonalidad del recuadro,

$$
C_n=\frac{2}{N+1}\sum_{j=1}^Nx_j(0)\sin\frac{jn\pi}{N+1}.
$$

Es la receta de la U03 (proyectar la condición inicial sobre los modos) con una fórmula explícita. En el límite de muchas masas, esta suma se vuelve una
integral: los coeficientes de Fourier de la cuerda pulsada ([U08A](u08a-series-fourier.ipynb)).

### Ejemplo (pulsar la masa del medio)

$N=3$, se desplaza la masa 2 una unidad y se suelta: $\mathbf x(0)=(0,1,0)$. Entonces $C_n=\frac24\sin\frac{n\pi}2$: $C_1=\frac12$, $C_2=0$, $C_3=-\frac12$. El modo 2, que deja quieta la masa
del medio, no se excita (la condición inicial es simétrica y ese modo es antisimétrico). La masa del medio hace $x_2(t)=\frac12(\cos\omega_1t+\cos\omega_3t)$, con
$\omega_1=0.765\,\omega_0$ y $\omega_3=1.848\,\omega_0$: no es periódica, porque las dos frecuencias no son conmensurables.

## Simulación: un pulso que viaja por la cadena

Una cadena de $N=60$ masas parte del reposo con un pulso gaussiano de desplazamiento cerca de la pared izquierda. La evolución se calcula sumando los $60$
modos. A la izquierda, un mapa de color de $x_j(t)$ (posición horizontal, tiempo vertical); a la derecha, la cadena en tres instantes. El pulso se parte en
dos, cada mitad viaja con velocidad cercana a $v=a\omega_0$ y se refleja invertida en las paredes. Si el pulso es angosto (comparable a la separación $a$), sus
componentes de onda corta viajan más despacio y lo deforman: eso es la dispersión.

```{code-cell}
:tags: [hide-input]
def dibujar_pulso_cadena(ancho=4.0, N=60):
    j = np.arange(1, N + 1); n = np.arange(1, N + 1)
    S = np.sin(np.outer(j, n) * np.pi / (N + 1))              # S[j, n]
    w = 2 * np.sin(n * np.pi / (2 * (N + 1)))                 # ω_n / ω₀
    x0 = np.exp(-((j - 15) / ancho)**2)
    C = 2 / (N + 1) * S.T @ x0
    t = np.linspace(0, 120, 600)                              # en unidades de 1/ω₀
    X = (S * C) @ np.cos(np.outer(w, t))                      # X[j, t]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5, 4.8), gridspec_kw={"width_ratios": [1.1, 1]})
    im = a1.imshow(X.T, origin="lower", aspect="auto", cmap="RdBu_r", vmin=-0.8, vmax=0.8,
                   extent=[0.5, N + 0.5, t[0], t[-1]])
    a1.plot([15, 15 + 60], [0, 60], "k--", lw=1, label="velocidad v = aω₀")
    a1.set_xlim(0.5, N + 0.5); a1.set_xlabel("masa j  (posición / a)"); a1.set_ylabel("t ω₀")
    a1.legend(fontsize=8, loc="upper right"); fig.colorbar(im, ax=a1, label="desplazamiento x_j")
    a1.set_title(f"pulso de ancho {ancho:.1f} a en una cadena de {N} masas", fontsize=10)
    for k_, (ti, c) in enumerate([(0, "0.5"), (25, "C0"), (50, "C3")]):
        it = np.argmin(abs(t - ti))
        a2.plot(j, X[:, it] + 1.2 * k_, "o-", color=c, ms=3, lw=1, label=f"t ω₀ = {ti}")
        a2.axhline(1.2 * k_, color="0.8", lw=0.8)
    a2.set_xlabel("masa j"); a2.set_ylabel("x_j (desplazadas para verlas)"); a2.legend(fontsize=8, loc="upper right")
    a2.set_ylim(-0.6, 3.4); a2.set_title("instantáneas: el pulso se parte en dos que viajan", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_pulso_cadena()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_pulso_cadena, ancho=FloatSlider(min=0.6, max=8, step=0.2, value=4, description="ancho / a"),
         N=fixed(60));
```

**Para explorar:**

1. Con ancho $4a$ los dos pulsos viajan casi sin deformarse, sobre la línea punteada de velocidad $a\omega_0$, y vuelven invertidos tras reflejarse en la pared (extremo
   fijo).
2. Con ancho $0.6a$ (una sola masa desplazada) el pulso se deshace en una cola de oscilaciones que se quedan atrás: las componentes de onda corta viajan más
   lento. Es la dispersión de la cadena.
3. En el mapa, cuanto más acostada está una franja, más rápido viaja (avanza más masas por unidad de tiempo). Las franjas de la cola están más paradas
   que las del frente: son más lentas.

## 5. Otras condiciones de frontera y cadenas de dos masas · Para profundizar

- **Extremo libre.** Si la masa $N$ no está unida a una pared, la condición es $x_{N+1}=x_N$ (no hay resorte que estirar). Los modos siguen siendo senos, pero con
  $\theta_n=\frac{(2n-1)\pi}{2N+1}$: en el extremo libre hay un **antinodo**. Lo mismo pasará con la cuerda libre-fija y el tubo cerrado-abierto (U09).
- **Anillo (condiciones periódicas).** $N$ masas en un círculo: $x_{N+1}=x_1$. Ahora hay ondas **viajeras**, $x_j=\cos(j\theta-\omega t)$ con $\theta=\frac{2\pi n}{N}$, y la misma relación de
  dispersión. Hay un modo con $\omega=0$ (el anillo gira entero) y los demás vienen en pares de igual frecuencia (una onda hacia cada lado). Es el modelo usual
  de un cristal "infinito".
- **Dos masas alternadas** ($m_1$, $m_2$). La relación de dispersión tiene dos ramas: una **acústica** que empieza en $\omega=0$ (las dos masas en fase, el sonido) y una
  **óptica** por encima (en oposición), separadas por una banda de frecuencias prohibidas. En un cristal iónico la rama óptica pone a oscilar las cargas
  positivas contra las negativas, y por eso absorbe luz infrarroja.

## Ejercicios

**1 ★.** Usa la fórmula de los modos para $N=3$: frecuencias (en unidades de $\omega_0$) y formas.

<details>
<summary>Solución completa</summary>

$\omega_n=2\sin\frac{n\pi}8$: $0.765$, $1.414$, $1.848$. Formas $\sin\frac{jn\pi}4$: $(1,\sqrt2,1)$, $(1,0,-1)$, $(1,-\sqrt2,1)$ (normalizadas). Coincide con el ejercicio 11 de la U03.

</details>

**2 ★.** Una cadena de $N=9$ masas: ¿cuántos nodos interiores tiene el modo 4? ¿En qué masa (si hay alguna) cae un nodo exacto?

<details>
<summary>Solución completa</summary>

$n-1=3$ nodos. La forma es $\sin\frac{4j\pi}{10}$, que se anula en $j=\frac{10}4\cdot$ entero, es decir en $j=5$ (y en $j=2.5$, $7.5$, que no son masas). La masa 5, la del medio,
queda quieta.

</details>

**3 ★★ (tipo tarea).** Una cuerda de $1.2$ m con tensión $50$ N lleva $5$ cuentas de $10$ g igualmente espaciadas (la cuerda no tiene masa). (a) Halla las frecuencias
de los 5 modos en Hz. (b) Compáralas con las de una cuerda continua de la misma masa total y el mismo largo, $f_n=\frac{n}{2L}\sqrt{T/\mu}$. ¿Por qué los modos altos de las
cuentas quedan por debajo?

<details>
<summary>Pista 1</summary>

$a=L/(N+1)=0.2$ m y $\omega_0^2=\frac{T}{ma}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\omega_0=\sqrt{\frac{50}{0.01\cdot0.2}}=158.1$ rad/s; $f_n=\frac{2\omega_0}{2\pi}\sin\frac{n\pi}{12}$: $13.0$, $25.2$, $35.6$, $43.6$, $48.6$ Hz. (b) $\mu=\frac{0.05}{1.2}=0.0417$ kg/m, $v=34.6$ m/s, $f_n=14.4\,n$:
$14.4$, $28.9$, $43.3$, $57.7$, $72.2$ Hz. Los primeros se parecen (onda larga frente a $a$); los altos se quedan cortos por la curvatura de la relación de dispersión y se
detienen en la frecuencia de corte $2\omega_0/2\pi=50.3$ Hz.

</details>

**4 ★★ · opcional** *(repite el recuadro de Álgebra Lineal).* Comprueba la ortogonalidad para $N=3$ con $n=1$, $m=3$ y calcula $\sum_j\sin^2\frac{j\pi}4$.

<details>
<summary>Solución completa</summary>

$\sum_j\sin\frac{j\pi}4\sin\frac{3j\pi}4=\frac{\sqrt2}2\cdot\frac{\sqrt2}2+1\cdot(-1)+\frac{\sqrt2}2\cdot\frac{\sqrt2}2=0$ ✓. $\sum_j\sin^2\frac{j\pi}4=\frac12+1+\frac12=2=\frac{N+1}2$ ✓.

</details>

**5 ★★ (los átomos de un sólido).** Modela una fila de átomos de aluminio como una cadena: masa $4.5\times10^{-26}$ kg, separación $2.9\times10^{-10}$ m y "resortes" de $20$ N/m.
(a) Estima la velocidad del sonido $v=a\omega_0$. (b) ¿Cuál es la frecuencia máxima de vibración? (c) Compara con la velocidad del sonido en el aluminio, unos
$6\times10^3$ m/s.

<details>
<summary>Solución completa</summary>

(a) $\omega_0=\sqrt{20/4.5\times10^{-26}}=2.1\times10^{13}$ rad/s; $v=2.9\times10^{-10}\times2.1\times10^{13}\approx6\times10^3$ m/s. (b) $f_{\max}=\frac{2\omega_0}{2\pi}\approx7\times10^{12}$ Hz, en el infrarrojo
lejano: los "fonones" más rápidos de un sólido. (c) El orden de magnitud coincide: el sonido en un sólido **es** la rama de onda larga de la cadena de átomos.

</details>

**6 ★★★.** La **velocidad de grupo** $v_g=\frac{d\omega}{dk}$ es la velocidad a la que viaja un pulso de número de onda $k$ (U07). (a) Calcula $v_f=\omega/k$ y $v_g$ para la cadena.
(b) ¿Cuánto valen en $ka\to0$ y en $ka=\pi$? Interpreta el segundo resultado.

<details>
<summary>Solución completa</summary>

(a) $v_f=a\omega_0\frac{\sin(ka/2)}{ka/2}$ y $v_g=a\omega_0\cos\frac{ka}2$. (b) En $ka\to0$, las dos valen $a\omega_0$ (sin dispersión). En $ka=\pi$, $v_g=0$: el modo de corte es una onda
estacionaria que no transporta energía. En la simulación 2, la cola de onda corta se queda atrás porque su $v_g$ es menor.

</details>

**7 ★★★.** En el ejemplo de la sección 4 ($N=3$, $\mathbf x(0)=(0,1,0)$), escribe $x_1(t)$ y comprueba que $x_1(0)=0$ y $\dot x_1(0)=0$.

<details>
<summary>Solución completa</summary>

$x_1=\frac12\sin\frac\pi4\cos\omega_1t-\frac12\sin\frac{3\pi}4\cos\omega_3t=\frac{\sqrt2}4(\cos\omega_1t-\cos\omega_3t)$. En $t=0$ vale $0$, y la derivada, con senos, también. La masa 1 arranca quieta y
después hace pulsaciones entre $\omega_1$ y $\omega_3$.

</details>

**8 ★★★ (para profundizar).** En un anillo de $N=6$ masas (condiciones periódicas), halla las frecuencias de los modos. ¿Cuántas distintas hay y cuál es su degeneración?

<details>
<summary>Solución completa</summary>

$\theta=\frac{2\pi n}{6}$, $n=0,\dots,5$: $\omega=2\omega_0\left|\sin\frac{n\pi}6\right|=0,\ 1,\ \sqrt3,\ 2,\ \sqrt3,\ 1$ (en $\omega_0$). Cuatro frecuencias distintas: $0$ y $2\omega_0$ simples, $\omega_0$ y $\sqrt3\omega_0$ dobles
(ondas que giran en los dos sentidos, o sus combinaciones estacionarias).

</details>

**9 ★★★ (para profundizar, en Python).** Arma la matriz $A$ para $N=50$, calcula sus valores propios con `np.linalg.eigvalsh` y compara $\omega_n=\sqrt{\lambda_n}$ con la fórmula.
Luego cambia la última masa por una de masa $4m$ (usa `eigh(K, M)`): ¿qué pasa con los modos altos?

<details>
<summary>Solución completa</summary>

```python
N = 50
A = 2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
w = np.sqrt(np.linalg.eigvalsh(A))
print(np.max(abs(w - 2 * np.sin(np.arange(1, N + 1) * np.pi / (2 * (N + 1))))))   # ~1e-15
M = np.eye(N); M[-1, -1] = 4
w2, V = eigh(A, M)          # from scipy.linalg import eigh
```

Coincide con la fórmula a precisión de máquina. Con la masa pesada al final, un modo alto queda **localizado** cerca de ella (la masa pesada casi no
sigue a las vecinas), y la fórmula de senos deja de valer. Ya no hay simetría que adivinar: para eso sirve el computador.

</details>

## Errores comunes

- **Contar mal los modos.** Una cadena de $N$ masas tiene exactamente $N$ modos; $n=N+1$ no es un modo (todas quietas).
- **Confundir $N+1$ con $N$.** Con extremos fijos hay $N+1$ resortes y el largo es $L=(N+1)a$; de ahí el $\frac{n\pi}{N+1}$.
- **Usar $\omega=vk$ para todos los modos.** Solo vale en el límite de onda larga; los modos altos están por debajo de esa recta y nunca pasan de $2\omega_0$.
- **Olvidar que la cuerda con cuentas usa $\omega_0^2=T/(ma)$**, no $T/m$: la "constante del resorte" de cada tramo es $T/a$.

## Quiz

```{quiz} U05 · N osciladores
? ¿Cuántos modos normales tiene una cadena de 4 masas con los dos extremos fijos?
= 4
> Uno por cada grado de libertad.

? En una cadena muy larga, la frecuencia de los modos más rápidos se acerca a:
- [x] $2\omega_0$
- [ ] $\omega_0$ :: Eso es la mitad del máximo.
- [ ] infinito :: La relación de dispersión está acotada.
> $\omega=2\omega_0\sin\frac{ka}2\le2\omega_0$.

? Para $N=5$, ¿cuánto vale $\omega_1/\omega_0$?
= 0.5176 ~ 1%
> $2\sin\frac{\pi}{12}=0.5176$.

? Si la longitud de onda es mucho mayor que la separación entre masas, la cadena se comporta como:
- [x] una cuerda continua, sin dispersión, con $v=a\omega_0$
- [ ] un solo oscilador de frecuencia $\omega_0$ :: Los modos de onda larga son lentos, no de frecuencia $\omega_0$.
- [ ] un medio con frecuencia de corte :: El corte aparece en el otro extremo, con onda corta.
> $\omega\approx a\omega_0k$.

? La forma del modo $n$ en la masa $j$ es proporcional a:
- [x] $\sin\frac{jn\pi}{N+1}$
- [ ] $\cos\frac{jn\pi}{N}$ :: No cumple que el extremo izquierdo esté fijo.
- [ ] $e^{-jn/N}$ :: Los modos son oscilantes en el espacio, no exponenciales.
> Seno muestreado, con nodos en las paredes.

? ¿Cuánto vale la velocidad de grupo del modo de corte ($ka=\pi$)?
= 0 ~ 1e-9
> $v_g=a\omega_0\cos\frac\pi2=0$: es una onda estacionaria.
```

## Tarjetas de repaso

<details>
<summary>Ecuación de la cadena</summary>

$m\ddot x_j=k(x_{j+1}-2x_j+x_{j-1})$, $x_0=x_{N+1}=0$. Cuerda con cuentas: igual con $\omega_0^2=T/(ma)$.

</details>

<details>
<summary>Modos</summary>

$x_j^{(n)}=\sin\frac{jn\pi}{N+1}$, $\omega_n=2\omega_0\sin\frac{n\pi}{2(N+1)}$, $n=1..N$. El modo $n$ tiene $n-1$ nodos interiores.

</details>

<details>
<summary>Dispersión</summary>

$\omega=2\omega_0|\sin\frac{ka}2|$. Onda larga: $\omega\approx a\omega_0k$ (cuerda, $v=\sqrt{T/\mu}$). Corte: $2\omega_0$ en $ka=\pi$.

</details>

<details>
<summary>Superposición</summary>

$x_j(t)=\sum C_n\sin\frac{jn\pi}{N+1}\cos\omega_nt$; $C_n=\frac2{N+1}\sum_jx_j(0)\sin\frac{jn\pi}{N+1}$.

</details>

<details>
<summary>Velocidades</summary>

$v_f=\omega/k$, $v_g=d\omega/dk=a\omega_0\cos\frac{ka}2$. Pulso angosto → se dispersa; modo de corte → $v_g=0$.

</details>

## Para leer más

- **Apostol**, vol. 2: valores y vectores propios de matrices simétricas; la matriz tridiagonal es un buen ejercicio de ese capítulo.
- **Kleppner-Kolenkow** y **Alonso-Finn**, vol. 1: los osciladores acoplados, como punto de partida (no llegan a $N$ masas).
- **Alonso-Finn**, vol. 2: el capítulo de **movimiento ondulatorio**, para el paso de la cadena a la onda.
- Otras lecturas estándar: Crawford, *Ondas*, el capítulo de sistemas con muchos grados de libertad (la cuerda con cuentas, con este mismo
  cálculo); French, *Vibraciones y ondas*, el capítulo de $N$ osciladores acoplados.
