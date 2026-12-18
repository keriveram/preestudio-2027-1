# U01 · Ley de Coulomb y campo eléctrico

**Tiempo estimado:** 3 h · **Prerrequisitos:** vectores en 3D ([mini-repaso](../modulo0/repasos/vectores.ipynb)),
sustitución trigonométrica ([U2B de Integral](../integral/u2b-trigonometricas.ipynb)) y la segunda ley
de Newton.
**Al terminar podrás:** calcular fuerzas y campos de varias cargas puntuales por superposición,
calcular el campo de distribuciones continuas (varilla, anillo, disco, plano), leer un diagrama de
líneas de campo y describir el campo de un dipolo.

## La idea · Esencial

Frota un globo y acércalo a pedacitos de papel: los levanta, sin tocarlos, contra la gravedad de
**toda la Tierra**. La fuerza eléctrica es enorme comparada con la gravitacional: entre dos protones
es unas $10^{36}$ veces más fuerte. Si no la notamos a diario es porque la materia es casi
perfectamente neutra; lo que vemos son pequeños desbalances.

La ley de la fuerza es como la de Newton para la gravedad, $F\propto q_1q_2/r^2$, con una diferencia:
hay cargas de **dos signos**, y las iguales se repelen. La idea realmente nueva de esta unidad es otra:
el **campo eléctrico**. En lugar de decir "la carga 1 empuja a la carga 2 a distancia", se dice:

1. la carga 1 crea en todo el espacio un campo $\mathbf E(\mathbf r)$;
2. la carga 2, puesta en $\mathbf r$, siente la fuerza $\mathbf F=q_2\,\mathbf E(\mathbf r)$.

Parece solo una manera de hablar, pero no lo es: cuando las cargas se mueven, el campo tarda en
enterarse (los cambios viajan a la velocidad de la luz), lleva energía y momento, y puede existir solo,
lejos de toda carga: eso es la luz (U12). Todo el curso trata de cómo se crean los campos y qué hacen.

## 1. La carga eléctrica · Esencial

- **Dos signos.** Protones $+$, electrones $-$. Iguales se repelen, opuestas se atraen.
- **Cuantización.** Toda carga observada es un múltiplo entero de $e=1.602\times10^{-19}\ \mathrm C$
  (los quarks tienen $\pm\frac e3,\pm\frac{2e}3$, pero nunca aparecen sueltos). Un microcoulomb son
  $\frac{10^{-6}}{1.602\times10^{-19}}\approx6.2\times10^{12}$ electrones: tantos que la carga se puede tratar
  como continua.
- **Conservación.** La carga total de un sistema aislado no cambia nunca. Y se conserva
  **localmente**: no desaparece de un lugar para aparecer en otro; si disminuye en una región, es
  porque salió una corriente por su borde (la ecuación de continuidad, U06).
- **Conductores y aislantes.** En un conductor (metal) hay electrones libres de moverse; en un
  aislante, las cargas están amarradas a sus átomos.

> **En el laboratorio, práctica 1 (fenómenos electrostáticos).** Frotados con el mismo paño, el acrílico quedó positivo y el
> acetato negativo: dos signos de carga, y lo que gana uno lo pierde el otro. Con el electróforo se cargó por **contacto** y
> por **inducción** (acercar sin tocar, conectar a tierra, separar), y el electroscopio mostró que las cargas se suman y se
> neutralizan. Los tiempos de descarga dicen cuánto conduce cada camino: unos 1900 s por el aire, entre 480 y 680 s por
> puentes de cinta de 5 a 15 cm (más cinta, más resistencia, más tiempo) e instantáneo con una llama, que ioniza el aire.
> Es un circuito RC con una resistencia enorme; el ejercicio 12 de la [U06](u06-corriente-circuitos-dc.ipynb) estima cuánto.

## 2. Ley de Coulomb y superposición · Esencial

La fuerza que una carga $q'$ en $\mathbf r'$ ejerce sobre una carga $q$ en $\mathbf r$ es

$$
\boxed{\ \mathbf F=k\,\frac{q\,q'}{R^2}\,\hat{\mathbf R},\qquad \mathbf R=\mathbf r-\mathbf r',\quad R=|\mathbf R|,\quad k=\frac{1}{4\pi\varepsilon_0}\approx8.99\times10^9\ \frac{\mathrm{N\,m^2}}{\mathrm{C^2}}\ }
$$

$\mathbf R$ va **de la fuente ($q'$) a donde se mide ($q$)**. Si $qq'>0$ la fuerza apunta a lo largo de
$\hat{\mathbf R}$: repulsión. Una forma cómoda para calcular es $\mathbf F=kqq'\,\dfrac{\mathbf r-\mathbf r'}{|\mathbf r-\mathbf r'|^3}$,
que no necesita normalizar aparte.

**Superposición.** La fuerza de varias cargas es la **suma vectorial** de las fuerzas de cada una,
como si las otras no estuvieran. Es un hecho experimental (no tiene por qué ser así) y es lo que hace
que todo el curso sea "lineal".

### Ejemplo 1 (tres cargas)

$q_1=+2\ \mu\mathrm C$ en el origen, $q_2=-2\ \mu\mathrm C$ en $(0.3,\ 0)$ m y $q_3=+1\ \mu\mathrm C$ en
$(0,\ 0.4)$ m. Fuerza sobre $q_3$:

- de $q_1$: $\mathbf R=(0,\ 0.4)$, $R=0.4$:
  $\mathbf F_{13}=\frac{8.99\times10^9\cdot2\times10^{-6}\cdot10^{-6}}{0.16}\,\hat{\mathbf y}=0.112\ \mathrm N\ \hat{\mathbf y}$ (repulsión).
- de $q_2$: $\mathbf R=(0,0.4)-(0.3,0)=(-0.3,\ 0.4)$, $R=0.5$, $\hat{\mathbf R}=(-0.6,\ 0.8)$:
  $\mathbf F_{23}=\frac{8.99\times10^9\cdot(-2\times10^{-6})\cdot10^{-6}}{0.25}(-0.6,\ 0.8)=(0.0431,\ -0.0575)\ \mathrm N$
  (atracción, hacia $q_2$).

Total: $\mathbf F=(0.0431,\ 0.0548)\ \mathrm N$, de magnitud $0.070$ N, a $52°$ sobre el eje $x$.

### Ejemplo 2 (eléctrica contra gravitacional)

En el átomo de hidrógeno ($r=5.29\times10^{-11}$ m): $F_e=\frac{ke^2}{r^2}=8.2\times10^{-8}$ N y
$F_g=\frac{Gm_em_p}{r^2}=3.6\times10^{-47}$ N. El cociente, $2.3\times10^{39}$, no depende de $r$: la
gravedad no tiene ningún papel en la química.

## 3. El campo eléctrico · Esencial

El **campo eléctrico** en un punto es la fuerza por unidad de carga que sentiría una carga de prueba
$q_0$ puesta ahí (pequeña, para no mover las cargas que crean el campo):

$$
\mathbf E(\mathbf r)=\frac{\mathbf F}{q_0},\qquad
\mathbf E(\mathbf r)=\sum_i k\,q_i\,\frac{\mathbf r-\mathbf r_i}{|\mathbf r-\mathbf r_i|^3}.
$$

Unidades: N/C (que es lo mismo que V/m, U03). El campo de una carga puntual positiva apunta hacia
afuera; el de una negativa, hacia ella.

**Líneas de campo.** Curvas tangentes a $\mathbf E$ en cada punto. Reglas: salen de las cargas
positivas y llegan a las negativas (o al infinito); su **densidad** es proporcional a $|\mathbf E|$;
**nunca se cruzan** (en cada punto $\mathbf E$ tiene una sola dirección); el número de líneas que sale
de una carga es proporcional a la carga. Ojo: una línea de campo **no** es la trayectoria de una carga
soltada allí (la fuerza da la aceleración, no la velocidad).

Valores típicos: el aire se vuelve conductor (chispa) hacia $3\times10^6$ N/C; en la superficie de la
Tierra hay unos $100$ N/C hacia abajo; dentro de un átomo de hidrógeno, $5\times10^{11}$ N/C.

## Simulación: el campo de dos cargas

Una carga $q_1=+1$ en $x=-d/2$ y una carga $q_2$ (deslizador) en $x=+d/2$, en unidades con $k=1$. A la
izquierda, las líneas de campo sobre un mapa de $\log_{10}|\mathbf E|$. A la derecha, $|\mathbf E|$ a lo largo
de la mediatriz ($x=0$), en escala log-log, comparado con el de una carga puntual $|Q|/y^2$ (con $Q$ la
carga total) y con el de un dipolo $|p|/y^3$.

```{code-cell}
:tags: [hide-input]
def campo_cargas(cargas, X, Y):
    Ex, Ey = np.zeros_like(X, dtype=float), np.zeros_like(Y, dtype=float)
    for q, x0, y0 in cargas:
        dx, dy = X - x0, Y - y0
        r3 = np.maximum(dx**2 + dy**2, 1e-6) ** 1.5
        Ex += q * dx / r3
        Ey += q * dy / r3
    return Ex, Ey

def dibujar_cargas(q2=-1.0, d=1.0):
    cargas = [(1.0, -d / 2, 0.0), (q2, d / 2, 0.0)]
    g = np.linspace(-3, 3, 301)
    X, Y = np.meshgrid(g, g)
    Ex, Ey = campo_cargas(cargas, X, Y)
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12, 5.2))
    im = ax.imshow(np.log10(np.hypot(Ex, Ey) + 1e-12), extent=[-3, 3, -3, 3], origin="lower",
                   cmap="YlOrRd", vmin=-1.5, vmax=1.5, alpha=0.75)
    ax.streamplot(g, g, Ex, Ey, color="k", density=1.5, linewidth=0.7, arrowsize=0.8)
    for q, x0, y0 in cargas:
        if q != 0:
            ax.plot(x0, y0, "o", ms=7 + 3 * abs(q), color="C3" if q > 0 else "C0", mec="k", zorder=5)
            ax.text(x0, y0 + 0.3, f"{q:+.1f}", ha="center", fontsize=10, zorder=5,
                    bbox=dict(fc="w", ec="none", alpha=0.8, pad=1))
    ax.axvline(0, color="C2", lw=1, ls="--")
    plt.colorbar(im, ax=ax, fraction=0.046, label="log₁₀ |E|   (k = 1)")
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.set_title(f"q₁ = +1 en x = {-d/2:.2f},  q₂ = {q2:+.1f} en x = {d/2:.2f}", fontsize=10)

    yy = np.logspace(np.log10(0.2), np.log10(50), 300)
    Exb, Eyb = campo_cargas(cargas, 0 * yy, yy)
    ax2.loglog(yy, np.hypot(Exb, Eyb), "k", lw=2.5, label="|E| en la mediatriz (línea verde)")
    Q = 1 + q2
    p = q2 * d / 2 - d / 2          # momento dipolar respecto al punto medio: Σ q·x
    if abs(Q) > 1e-9:
        ax2.loglog(yy, abs(Q) / yy**2, "--", color="C3", lw=1.5, label=f"carga puntual |Q|/y²  (Q = {Q:+.1f})")
    if abs(p) > 1e-9:
        ax2.loglog(yy, abs(p) / yy**3, ":", color="C0", lw=2, label=f"dipolo |p|/y³  (|p| = {abs(p):.2f})")
    ax2.set_ylim(1e-6, 1e2)
    ax2.set_xlabel("distancia y sobre la mediatriz"); ax2.set_ylabel("|E|   (k = 1)")
    ax2.grid(True, which="both", alpha=0.3); ax2.legend(fontsize=9, loc="lower left")
    ax2.set_title("lejos, manda la carga total; si es cero, el dipolo", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_cargas()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_cargas, q2=FloatSlider(min=-3, max=3, step=0.5, value=-1, description="q₂"),
         d=FloatSlider(min=0.5, max=3, step=0.25, value=1, description="d"));
```

**Para explorar:**

1. $q_2=-1$ (dipolo): todas las líneas que salen de $+1$ llegan a $-1$. Lejos, $|\mathbf E|$ cae como
   $1/y^3$, más rápido que el de una carga: vistas desde lejos, las dos cargas casi se cancelan.
2. $q_2=+1$: entre las cargas hay un punto donde $\mathbf E=\mathbf 0$ (el origen; en la mediatriz,
   la curva de la derecha baja hacia cero cuando $y\to0$). Lejos, el campo es el de una carga $Q=2$.
3. $q_2=-2$: salen la mitad de las líneas que llegan; las demás vienen del infinito. Hay un punto de
   campo nulo **fuera** del segmento, del lado de la carga pequeña (ejercicio 3).
4. Cambia $d$: el punto donde la curva negra se junta con la recta de referencia se corre. "Lejos"
   significa "lejos comparado con $d$".

> **En el laboratorio, práctica 2 (líneas de campo eléctrico).** En la cubeta con agua, entre un electrodo plano y uno
> circular a 20 V de diferencia, se trazaron 5 líneas siguiendo la dirección en que el potencial cambia más rápido. Llegaban
> perpendiculares al electrodo circular y se apretaban cerca de él: el campo es más intenso donde el conductor se curva más
> (las puntas de la [U04](u04-conductores-capacitancia.ipynb)). Cerca de los extremos del electrodo plano las líneas se
> abrían hacia los lados: es el **efecto de borde** de un plano finito. Como la separación (20 cm) era comparable al tamaño
> de los electrodos, el campo no era uniforme en ninguna parte. Cada línea recuperó entre el 97 % y el 99 % de los 20 V.

## 4. Distribuciones continuas de carga · Esencial

Para una carga repartida, se parte en trocitos $dq$, cada uno se trata como puntual y se suma:

$$
\mathbf E(\mathbf r)=k\int\frac{dq}{R^2}\,\hat{\mathbf R}=k\int\frac{(\mathbf r-\mathbf r')\,dq}{|\mathbf r-\mathbf r'|^3},
\qquad dq=\lambda\,dl,\quad \sigma\,dA\quad\text{o}\quad\rho\,dV,
$$

con $\lambda$, $\sigma$, $\rho$ las densidades lineal, superficial y volumétrica.

**Receta.** (1) Dibuja y escoge coordenadas: $\mathbf r$ fijo (donde se mide) y $\mathbf r'$ que recorre la
carga. (2) Escribe $dq$. (3) Escribe $\mathbf R=\mathbf r-\mathbf r'$ y $R$. (4) **Simetría:** decide qué
componentes se cancelan, y calcula solo las que quedan. (5) Integra. (6) **Revisa los límites:** lejos,
debe dar $kQ/r^2$.

### Ejemplo 3 (varilla finita, punto en la mediatriz)

Varilla de longitud $2L$ sobre el eje $x$, centrada en el origen, con densidad $\lambda$. Punto
$\mathbf r=(0,\ y)$. Con $\mathbf r'=(x,0)$: $\mathbf R=(-x,\ y)$, $R=\sqrt{x^2+y^2}$, $dq=\lambda\,dx$. Las
componentes $x$ de los trocitos simétricos $\pm x$ se cancelan; queda

$$
E_y=k\lambda\int_{-L}^{L}\frac{y\,dx}{(x^2+y^2)^{3/2}}=k\lambda\,y\left[\frac{x}{y^2\sqrt{x^2+y^2}}\right]_{-L}^{L}
=\frac{2k\lambda L}{y\sqrt{y^2+L^2}} .
$$

- **Lejos** ($y\gg L$): $E_y\approx\frac{k(2L\lambda)}{y^2}=\frac{kQ}{y^2}$ ✓.
- **Varilla infinita** ($L\to\infty$): $E=\dfrac{2k\lambda}{y}=\dfrac{\lambda}{2\pi\varepsilon_0\,y}$. El campo de un hilo
  cae como $1/r$, no como $1/r^2$.

> **Conexión con Cálculo Integral.** La integral $\int\frac{dx}{(x^2+y^2)^{3/2}}$ sale con la sustitución
> $x=y\tan\theta$; es el ejemplo de la [U2B de Integral](../integral/u2b-trigonometricas.ipynb), hecho allí con
> esta misma varilla. Aquí está la física para armar la integral; allá, la técnica para resolverla.

### Ejemplo 4 (anillo, punto en el eje)

Anillo de radio $a$ en el plano $xy$ con carga total $Q$; punto $(0,0,z)$. Todos los trocitos están a la
misma distancia $R=\sqrt{a^2+z^2}$, y por simetría solo sobrevive la componente $z$, que para cada
trocito es $dE\cdot\frac{z}{R}$:

$$
E_z=\frac{kz}{(a^2+z^2)^{3/2}}\int dq=\frac{kQz}{(a^2+z^2)^{3/2}} .
$$

Vale cero en el centro (por simetría), crece, tiene un máximo en $z=a/\sqrt2$ y lejos se comporta como
$kQ/z^2$ ✓.

### Ejemplo 5 (disco y plano infinito)

Disco de radio $a$ con densidad $\sigma$; punto $(0,0,z)$ con $z>0$. Se parte en anillos de radio $s$ y
ancho $ds$, con carga $dq=\sigma\,2\pi s\,ds$, y se suma el Ejemplo 4:

$$
E_z=\int_0^a\frac{kz\,\sigma\,2\pi s\,ds}{(s^2+z^2)^{3/2}}=2\pi k\sigma\left(1-\frac{z}{\sqrt{z^2+a^2}}\right)=\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{z^2+a^2}}\right).
$$

(Es el ejercicio 9 de la [U04 de Vectorial](../vectorial/u04-integrales-dobles.ipynb), hecho allá como integral
doble en polares.) Dos límites:

- **Plano infinito** ($a\to\infty$): $E=\dfrac{\sigma}{2\varepsilon_0}$, **sin importar la distancia**. Un plano
  infinito no tiene escala de longitud con la cual comparar $z$.
- **Lejos** ($z\gg a$): con $\frac{z}{\sqrt{z^2+a^2}}=\left(1+\frac{a^2}{z^2}\right)^{-1/2}\approx1-\frac{a^2}{2z^2}$ (binomio,
  [U5B de Integral](../integral/u5b-potencias-taylor.ipynb)): $E\approx\frac{\sigma}{2\varepsilon_0}\frac{a^2}{2z^2}=\frac{kQ}{z^2}$ ✓.

Dos planos paralelos con $+\sigma$ y $-\sigma$: entre ellos los campos se suman ($\sigma/\varepsilon_0$); afuera,
se cancelan. Es el condensador de placas paralelas (U04).

| Distribución | Campo | Decae como |
|---|---|---|
| carga puntual | $kq/r^2$ | $1/r^2$ |
| hilo infinito ($\lambda$) | $\lambda/(2\pi\varepsilon_0 s)$ | $1/s$ |
| plano infinito ($\sigma$) | $\sigma/(2\varepsilon_0)$ | no decae |
| dipolo ($p$), lejos | $\sim kp/r^3$ | $1/r^3$ |

## 5. El dipolo eléctrico · Esencial

Dos cargas $+q$ y $-q$ separadas una distancia $d$ forman un **dipolo**, con **momento dipolar**
$\mathbf p=q\,\mathbf d$, donde $\mathbf d$ va de $-q$ a $+q$. Es la distribución neutra más simple, y es
importantísima: una molécula de agua es un dipolo ($p\approx6.2\times10^{-30}$ C·m), y un átomo en un
campo externo se convierte en uno (U05).

**En el eje.** Con $+q$ en $z=d/2$ y $-q$ en $z=-d/2$, en un punto $(0,0,z)$ con $z>d/2$:

$$
E_z=kq\left[\frac{1}{(z-d/2)^2}-\frac{1}{(z+d/2)^2}\right]=\frac{2kp\,z}{(z^2-d^2/4)^2}\approx\frac{2kp}{z^3}\quad(z\gg d).
$$

**En la mediatriz** (plano $z=0$, a distancia $s$): $\mathbf E\approx-\dfrac{kp}{s^3}\,\hat{\mathbf z}$, antiparalelo a $\mathbf p$ y la
mitad de intenso. En general, lejos del dipolo, en coordenadas esféricas con $\theta$ medido desde $\mathbf p$
(notación de física, ver la tabla de la [U05 de Vectorial](../vectorial/u05-triples-cambio-variables.ipynb)):

$$
\mathbf E=\frac{kp}{r^3}\left(2\cos\theta\,\hat{\mathbf r}+\sin\theta\,\hat{\boldsymbol\theta}\right),
$$

que en la U03 saldrá mucho más fácil derivando el potencial. Lo importante: **cae como $1/r^3$**,
porque las dos cargas casi se cancelan vistas desde lejos.

## 6. Dipolo en un campo externo · Para profundizar

En un campo **uniforme** $\mathbf E$, las fuerzas sobre $+q$ y $-q$ son iguales y opuestas: la fuerza neta
es cero, pero hay un **torque**

$$
\boldsymbol\tau=\mathbf p\times\mathbf E,\qquad |\boldsymbol\tau|=pE\sin\theta,
$$

que tiende a alinear $\mathbf p$ con $\mathbf E$. La energía potencial correspondiente es
$U=-\mathbf p\cdot\mathbf E=-pE\cos\theta$: mínima alineado, máxima antialineado. Para ángulos pequeños, el
torque restaurador $-pE\,\theta$ produce oscilaciones con $\omega=\sqrt{pE/I}$ ($I$ el momento de
inercia).

En un campo **no uniforme**, el extremo que está donde el campo es más intenso gana: hay una fuerza neta
$\mathbf F=(\mathbf p\cdot\nabla)\mathbf E$ hacia donde el campo crece. Por eso un globo cargado atrae
pedacitos de papel **neutros**: el campo del globo los polariza (crea dipolos alineados) y luego los
jala hacia la región de campo intenso.

> **Conexión con otras materias.** La ley de Coulomb con $k=\frac{e^2}{4\pi\varepsilon_0}$ es la fuerza del átomo clásico de la [U12 de Analítica](../analitica/u12-kepler.ipynb) (órbitas de Kepler) y de la dispersión de Rutherford de la [U13](../analitica/u13-dispersion.ipynb); y el electrón en el eje de un anillo cargado es un oscilador armónico para pequeños desplazamientos ([U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb)).

## Ejercicios

**1 ★.** Una carga de $3$ nC está en el origen y otra de $-5$ nC en $(0.2,\ 0,\ 0)$ m. ¿Cuál es la
magnitud de la fuerza entre ellas? ¿Es de atracción o de repulsión?

<details>
<summary>Solución completa</summary>

$F=\frac{8.99\times10^9\cdot3\times10^{-9}\cdot5\times10^{-9}}{0.2^2}=3.37\times10^{-6}$ N, de atracción (signos opuestos).

</details>

**2 ★.** Dos cargas de $+4\ \mu$C están en $(-0.1,\ 0)$ m y $(0.1,\ 0)$ m. Halla el campo en $(0,\ 0.1)$ m.

<details>
<summary>Pista 1</summary>

Dibuja los dos vectores: por simetría, las componentes $x$ se cancelan.

</details>

<details>
<summary>Solución completa</summary>

Cada carga está a $R=\sqrt{0.02}=0.141$ m y crea $E_1=\frac{8.99\times10^9\cdot4\times10^{-6}}{0.02}=1.80\times10^6$ N/C. Las
componentes $y$ valen $E_1\cdot\frac{0.1}{0.141}$ cada una: $\mathbf E=2.54\times10^6$ N/C $\hat{\mathbf y}$.

</details>

**3 ★★.** (a) Una carga $+q$ está en $x=0$ y otra $+4q$ en $x=3$ m. ¿Dónde es cero el campo sobre el
eje $x$? (b) Lo mismo si la segunda es $-4q$.

<details>
<summary>Pista 1</summary>

(a) Entre las dos, donde los campos se oponen. (b) Entre las dos los campos apuntan igual; busca afuera,
del lado de la carga **pequeña** (cerca de la grande nunca se compensan).

</details>

<details>
<summary>Solución completa</summary>

(a) Para $0<x<3$: $\frac{q}{x^2}=\frac{4q}{(3-x)^2}\Rightarrow3-x=2x\Rightarrow x=1$ m.
(b) Para $x<0$, con $x=-s$: $\frac{q}{s^2}=\frac{4q}{(3+s)^2}\Rightarrow3+s=2s\Rightarrow s=3$: $x=-3$ m.

</details>

**4 ★★.** Un electrón entra con velocidad horizontal $1.0\times10^7$ m/s entre dos placas de $4.0$ cm de
largo donde hay un campo vertical uniforme de $1.0\times10^4$ N/C. ¿Cuánto se desvía al salir? Desprecia la
gravedad (y justifica por qué se puede).

<details>
<summary>Pista 1</summary>

Es un tiro parabólico: la aceleración es $a=eE/m$, constante y vertical.

</details>

<details>
<summary>Solución completa</summary>

$a=\frac{1.60\times10^{-19}\cdot10^4}{9.11\times10^{-31}}=1.76\times10^{15}$ m/s² (¡$10^{14}$ veces $g$!). Tiempo entre las placas:
$t=\frac{0.04}{10^7}=4\times10^{-9}$ s. Desviación: $y=\frac12at^2=1.4$ cm.

</details>

**5 ★★.** Un alambre en forma de semicircunferencia de radio $a$ tiene carga $Q$ repartida
uniformemente. Halla el campo en el centro.

<details>
<summary>Pista 1</summary>

$\lambda=\frac{Q}{\pi a}$ y $dq=\lambda a\,d\theta$. Pon la semicircunferencia en $y>0$; por simetría solo queda
la componente $y$.

</details>

<details>
<summary>Solución completa</summary>

Cada trocito en el ángulo $\theta$ está a distancia $a$ y aporta $dE_y=-\frac{k\lambda a\,d\theta}{a^2}\sin\theta$ (apunta
alejándose del trocito, hacia $-y$). $E_y=-\frac{k\lambda}{a}\int_0^\pi\sin\theta\,d\theta=-\frac{2k\lambda}{a}=-\frac{2kQ}{\pi a^2}$.

</details>

**6 ★★ · opcional** *(salta si ya ves por qué el anillo tiene un máximo).* Muestra que el campo del anillo
(Ejemplo 4) es máximo en $z=a/\sqrt2$ y que el máximo vale $\frac{2kQ}{3\sqrt3\,a^2}\approx0.385\,\frac{kQ}{a^2}$.

<details>
<summary>Solución completa</summary>

$\frac{d}{dz}\frac{z}{(a^2+z^2)^{3/2}}=\frac{(a^2+z^2)-3z^2}{(a^2+z^2)^{5/2}}=0\Rightarrow z^2=\frac{a^2}{2}$. Sustituyendo:
$E=\frac{kQ\,a/\sqrt2}{(3a^2/2)^{3/2}}=\frac{2kQ}{3\sqrt3\,a^2}$.

</details>

**7 ★★.** Un electrón está en el eje de un anillo con carga $Q>0$, muy cerca del centro ($|z|\ll a$).
(a) Muestra que la fuerza sobre él es aproximadamente $-\frac{keQ}{a^3}z$. (b) ¿Con qué frecuencia oscila
si $Q=1$ nC y $a=5$ cm?

<details>
<summary>Solución completa</summary>

(a) Para $|z|\ll a$, $(a^2+z^2)^{3/2}\approx a^3$, así que $E_z\approx\frac{kQ}{a^3}z$ y $F=-eE_z$: una fuerza
restauradora proporcional al desplazamiento (un resorte).
(b) $\omega=\sqrt{\frac{keQ}{m_ea^3}}=\sqrt{\frac{8.99\times10^9\cdot1.60\times10^{-19}\cdot10^{-9}}{9.11\times10^{-31}\cdot1.25\times10^{-4}}}=1.12\times10^8$ rad/s,
$f=\frac{\omega}{2\pi}\approx18$ MHz. Es un oscilador armónico como los de la
[U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb).

</details>

**8 ★★.** Una varilla de longitud $L$ con carga $Q$ uniforme está sobre el eje $x$, de $x=0$ a $x=L$.
Halla el campo en el punto $x=L+D$ del mismo eje y su límite para $D\gg L$.

<details>
<summary>Solución completa</summary>

$E_x=k\lambda\int_0^L\frac{dx'}{(L+D-x')^2}=k\lambda\left[\frac{1}{L+D-x'}\right]_0^L=k\lambda\left(\frac1D-\frac1{L+D}\right)=\frac{kQ}{D(D+L)}$.
Para $D\gg L$: $\frac{kQ}{D^2}$ ✓.

</details>

**9 ★★★.** Obtén el campo del plano infinito ($\sigma$) de otra manera: pártelo en tiras paralelas al
eje $y$, de ancho $dx$, y usa el campo del hilo infinito.

<details>
<summary>Pista 1</summary>

Una tira en $x$ es un hilo con $\lambda=\sigma\,dx$, a distancia $\sqrt{x^2+z^2}$ del punto $(0,0,z)$. Solo
sobrevive la componente $z$, que lleva un factor $\frac{z}{\sqrt{x^2+z^2}}$.

</details>

<details>
<summary>Solución completa</summary>

$E_z=\int_{-\infty}^{\infty}\frac{2k\sigma\,dx}{\sqrt{x^2+z^2}}\cdot\frac{z}{\sqrt{x^2+z^2}}=2k\sigma z\int_{-\infty}^\infty\frac{dx}{x^2+z^2}=2k\sigma z\cdot\frac{\pi}{z}=2\pi k\sigma=\frac{\sigma}{2\varepsilon_0}$ ✓.

</details>

**10 ★★★ · opcional.** ¿A partir de qué distancia (en unidades de $d$) la aproximación $E_z\approx2kp/z^3$ en el eje
del dipolo tiene un error menor que el 1 %?

<details>
<summary>Solución completa</summary>

$\frac{E_{\text{exacto}}}{E_{\text{aprox}}}=\frac{z^4}{(z^2-d^2/4)^2}=\left(1-\frac{d^2}{4z^2}\right)^{-2}\approx1+\frac{d^2}{2z^2}$. Pedir $<1.01$ da
$z>\sqrt{50}\,d\approx7.1\,d$. A siete veces la separación, el dipolo ya es "puntual".

</details>

**11 ★★ · para profundizar.** Una molécula de agua ($p=6.2\times10^{-30}$ C·m) está en un campo de $10^5$ N/C. (a) ¿Cuál es el
torque máximo? (b) ¿Cuánta energía cuesta voltearla de alineada a antialineada? Compárala con la
energía térmica $k_BT$ a 300 K ($4.1\times10^{-21}$ J). ¿Qué concluyes?

<details>
<summary>Solución completa</summary>

(a) $\tau_{\max}=pE=6.2\times10^{-25}$ N·m. (b) $\Delta U=2pE=1.24\times10^{-24}$ J, unas 3000 veces menos que $k_BT$: la
agitación térmica desordena las moléculas mucho más de lo que el campo las alinea. Solo un pequeño
exceso queda orientado; de ahí sale la polarización de los dieléctricos
([U05](u05-dielectricos.ipynb)).

</details>

## Errores comunes

- **El vector al revés.** $\mathbf R=\mathbf r-\mathbf r'$ va de la carga **fuente** al punto donde se mide.
  Con el orden cambiado, todos los campos salen con el signo invertido.
- **Sumar magnitudes en vez de vectores.** La superposición es vectorial: descompón cada aporte en
  componentes antes de sumar (Ejemplo 1).
- **Integrar sin usar la simetría** (o usarla mal): integrar $|d\mathbf E|$ en vez de la componente que
  sobrevive. En el anillo, $\int|d\mathbf E|=\frac{kQ}{a^2+z^2}$ es falso; lo correcto lleva el factor $\frac{z}{R}$.
- **Olvidar revisar el límite lejano.** Si lejos tu resultado no se parece a $kQ/r^2$ (o a $1/r^3$ para
  una distribución neutra), hay un error.

## Quiz

```{quiz} U01 · Coulomb y campo eléctrico
? Si la distancia entre dos cargas se triplica, la fuerza entre ellas se multiplica por:
= 1/9 ~ 1% | 1/9 ≈ 0.111
> Ley del inverso del cuadrado: $(1/3)^2$.

? El campo eléctrico de una carga puntual **negativa** apunta:
- [x] hacia la carga
- [ ] alejándose de la carga :: Eso es para una carga positiva.
- [ ] perpendicular a la línea que la une con el punto
> $\mathbf E=kq\hat{\mathbf R}/R^2$ con $q<0$ apunta en $-\hat{\mathbf R}$.

? ¿Pueden cruzarse dos líneas de campo eléctrico?
- [x] No, salvo en puntos donde $\mathbf E=\mathbf 0$ o en las cargas mismas
- [ ] Sí, donde dos cargas crean campos opuestos :: El campo total tiene una sola dirección en cada punto: las líneas siguen el campo **total**.
- [ ] Sí, siempre que haya más de una carga
> En cada punto $\mathbf E$ tiene una sola dirección.

? El campo de un plano infinito con densidad $\sigma$:
- [x] no depende de la distancia al plano
- [ ] cae como $1/z$ :: Ese es el hilo infinito.
- [ ] cae como $1/z^2$ :: Eso pasa solo lejos de un disco **finito**.
> $E=\sigma/(2\varepsilon_0)$ a cualquier distancia.

? Lejos de un dipolo, la magnitud del campo cae como:
- [x] $1/r^3$
- [ ] $1/r^2$ :: Eso es para una distribución con carga total distinta de cero.
- [ ] $1/r$
> Las dos cargas casi se cancelan.

? En la mediatriz de una varilla de longitud $2L$ y carga $Q$, a una distancia $y\gg L$, el campo es aproximadamente:
- [x] $kQ/y^2$
- [ ] $2k\lambda/y$ :: Ese es el límite opuesto: varilla muy larga ($L\gg y$).
- [ ] cero
> Desde lejos, la varilla parece una carga puntual.
```

## Tarjetas de repaso

<details>
<summary>Coulomb</summary>

$\mathbf F=kqq'\frac{\mathbf R}{R^3}$, $\mathbf R=\mathbf r-\mathbf r'$ (de la fuente al punto), $k=\frac1{4\pi\varepsilon_0}=8.99\times10^9$ N·m²/C².
Superposición: se suman vectores. $e=1.602\times10^{-19}$ C.

</details>

<details>
<summary>Campo eléctrico</summary>

$\mathbf E=\mathbf F/q_0$; carga puntual: $kq\hat{\mathbf R}/R^2$. Líneas: salen de $+$, llegan a $-$, densidad $\propto|\mathbf E|$,
no se cruzan.

</details>

<details>
<summary>Receta para distribuciones</summary>

$\mathbf E=k\int\frac{(\mathbf r-\mathbf r')\,dq}{|\mathbf r-\mathbf r'|^3}$, $dq=\lambda\,dl$, $\sigma\,dA$, $\rho\,dV$. Dibujar, simetría (qué se cancela),
integrar la componente que queda, revisar el límite lejano.

</details>

<details>
<summary>Resultados</summary>

Hilo infinito $\frac{\lambda}{2\pi\varepsilon_0s}$; plano $\frac{\sigma}{2\varepsilon_0}$; anillo (eje) $\frac{kQz}{(a^2+z^2)^{3/2}}$;
disco (eje) $\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{z^2+a^2}}\right)$.

</details>

<details>
<summary>Dipolo</summary>

$\mathbf p=q\mathbf d$ (de $-$ a $+$). Eje: $2kp/r^3$; mediatriz: $-kp/r^3$. Campo uniforme: $\boldsymbol\tau=\mathbf p\times\mathbf E$,
$U=-\mathbf p\cdot\mathbf E$, fuerza neta cero.

</details>

## Para leer más

- **Alonso-Finn**, vol. II (campos y ondas): en el capítulo de **interacción eléctrica**, la **carga
  eléctrica**, la **ley de Coulomb**, el **campo eléctrico** de cargas puntuales y distribuciones,
  la cuantización de la carga y el **dipolo eléctrico**.
- Otras lecturas estándar, para buscar en la biblioteca: Purcell (*Electricidad y
  magnetismo*), el capítulo sobre electrostática y campos de distribuciones de carga; Griffiths
  (*Introduction to Electrodynamics*), el capítulo de electrostática.
- Para la técnica de integración, la [U2B de Integral](../integral/u2b-trigonometricas.ipynb); para la
  versión con integrales dobles, la [U04 de Vectorial](../vectorial/u04-integrales-dobles.ipynb).
