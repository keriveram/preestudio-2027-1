# U07 · Campo magnético y fuerza de Lorentz

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** producto cruz ([mini-repaso de vectores](../modulo0/repasos/vectores.ipynb)),
movimiento circular uniforme ([mini-repaso de Newton](../modulo0/repasos/newton-energia.ipynb)) y la corriente de la
[U06](u06-corriente-circuitos-dc.ipynb).
**Al terminar podrás:** calcular la fuerza magnética sobre cargas y corrientes, describir el movimiento ciclotrónico
y el de campos cruzados, y hallar el torque sobre una espira a partir de su momento magnético.

## La idea · 🟢 NÚCLEO

Dos alambres paralelos con corriente se atraen, aunque cada uno sea eléctricamente neutro. Una brújula se
desvía junto a un cable con corriente. Hay una segunda fuerza entre cargas, que solo aparece cuando **se
mueven**: la fuerza **magnética**. Igual que con la eléctrica, se describe en dos pasos: las corrientes producen un
campo $\mathbf B$ (U08), y $\mathbf B$ empuja a las cargas en movimiento. Esta unidad trata del segundo paso.

La fuerza total sobre una carga es la **fuerza de Lorentz**:

$$
\boxed{\ \mathbf F=q\left(\mathbf E+\mathbf v\times\mathbf B\right)\ }
$$

El producto cruz hace que la fuerza magnética sea **perpendicular a la velocidad**. Consecuencia enorme: **el campo
magnético no hace trabajo**. Puede cambiar la dirección de una carga, nunca su rapidez. El campo $\mathbf B$ se mide en
teslas ($1$ T $=1$ N·s/(C·m)); el de la Tierra es de unos $3\times10^{-5}$ T en Bogotá, un imán de nevera $\sim10^{-2}$ T, un
resonador de resonancia magnética $1.5$-$3$ T.

> 🧪 **Esto lo mediste en el Lab 8 (campo terrestre con el celular).** Durante 24 h el magnetómetro del celular dio en Bogotá
> $|\mathbf B|=(30.01\pm0.57)\ \mu$T con una inclinación de $(26.8\pm2.9)°$, de acuerdo con el modelo geomagnético WMM2025
> (29.88 μT y 26.4°). La componente vertical salió negativa: el campo apunta hacia adentro de la Tierra, porque Bogotá está al
> norte del ecuador magnético. Para tener escala: la Tierra da unas decenas de μT, la bobina de 15 espiras del Lab 9 casi
> 100 μT con medio amperio, un imán de nevera unos mT junto a su superficie y un resonador de hospital de 1.5 a 3 T. Las
> variaciones de hasta 5 μT que viste eran del entorno de la casa; la variación diaria del campo terrestre es de 10 a 50 nT.

## 1. Movimiento en un campo uniforme · 🟢 NÚCLEO

Si $\mathbf v\perp\mathbf B$, la fuerza $qvB$ es perpendicular a $\mathbf v$ y de magnitud constante: la carga describe un **círculo**.
Igualando con la fuerza centrípeta, $qvB=\frac{mv^2}{r}$:

$$
\boxed{\ r=\frac{mv}{|q|B},\qquad\omega_c=\frac{|q|B}{m},\qquad T=\frac{2\pi m}{|q|B}\ }
$$

La **frecuencia ciclotrónica** $\omega_c$ **no depende de la velocidad**: las partículas rápidas dan círculos más grandes en el
mismo tiempo. En eso se basa el **ciclotrón**. Si $\mathbf v$ tiene una componente paralela a $\mathbf B$, esa componente no
cambia y el movimiento es una **hélice** (así siguen los electrones del viento solar las líneas del campo
terrestre hasta los polos: las auroras).

### Ejemplo 1 (un electrón en un tubo)

Un electrón de $2000$ eV ($v=2.65\times10^7$ m/s, de la U03) en un campo de $10^{-3}$ T perpendicular:
$r=\frac{9.11\times10^{-31}\cdot2.65\times10^7}{1.6\times10^{-19}\cdot10^{-3}}=0.15$ m, y $f_c=\frac{\omega_c}{2\pi}=28$ MHz.

### Ejemplo 2 (espectrómetro de masas)

Iones de carga $q$ acelerados por una diferencia de potencial $V$ entran en un campo $B$: $\frac12mv^2=qV$ y $r=\frac{mv}{qB}$
dan $r=\frac1B\sqrt{\frac{2mV}{q}}$. Iones de distinta masa caen en puntos distintos; así se separan isótopos (y así se midió
que el neón tiene dos isótopos, de masas 20 y 22).

## 2. Campos cruzados · 🟢 NÚCLEO

**Selector de velocidades.** Si $\mathbf E\perp\mathbf B$ y la carga se mueve perpendicular a los dos, la fuerza eléctrica y la
magnética se oponen. Pasan sin desviarse solo las partículas con

$$
qE=qvB\quad\Longrightarrow\quad v=\frac EB.
$$

Con $E=10^4$ V/m y $B=0.01$ T, solo pasan las de $10^6$ m/s. J. J. Thomson combinó este selector con una desviación
para medir $e/m$ del electrón en 1897.

**Deriva $\mathbf E\times\mathbf B$.** Si la carga empieza en reposo, el campo $\mathbf E$ la acelera, $\mathbf B$ la curva, se frena, se
detiene... y vuelve a empezar, un poco más allá. La trayectoria es una **cicloide** y, en promedio, la carga
avanza con velocidad $\mathbf v_d=\frac{\mathbf E\times\mathbf B}{B^2}$, **perpendicular a $\mathbf E$**, sin importar su carga ni su masa. Es lo que se ve en la
simulación.

## 3. Fuerza sobre corrientes · 🟢 NÚCLEO

Una corriente son cargas en movimiento. Un trozo de alambre $d\mathbf l$ con corriente $I$ contiene una carga $dq$ que
se mueve con $\mathbf v$, y $dq\,\mathbf v=I\,d\mathbf l$. Entonces:

$$
\boxed{\ d\mathbf F=I\,d\mathbf l\times\mathbf B\ },\qquad\text{alambre recto en campo uniforme: }\mathbf F=I\,\mathbf L\times\mathbf B.
$$

### Ejemplo 3

Un alambre de $0.5$ m con $3$ A, perpendicular a un campo de $0.2$ T: $F=ILB=0.3$ N. Si se dobla en cualquier forma
entre dos puntos, en un campo uniforme siente la misma fuerza que un alambre recto entre esos dos puntos (porque
$\int d\mathbf l$ es el desplazamiento). En particular, **una espira cerrada en un campo uniforme siente fuerza neta cero**.

## 4. Torque sobre una espira y momento magnético · 🟢 NÚCLEO

Aunque la fuerza neta sea cero, sobre una espira hay **torque**. Para una espira rectangular de lados $a$ y $b$ con
corriente $I$, en un campo $\mathbf B$ que forma un ángulo $\theta$ con la normal: los dos lados de largo $a$ sienten fuerzas $IaB$
opuestas separadas por un brazo $b\sin\theta$, así que $\tau=IabB\sin\theta$. Se define el **momento magnético**

$$
\boldsymbol\mu=I\,A\,\hat{\mathbf n}\qquad(\hat{\mathbf n}\text{ por la regla de la mano derecha con la corriente}),
$$

y entonces, para cualquier espira plana,

$$
\boxed{\ \boldsymbol\tau=\boldsymbol\mu\times\mathbf B,\qquad U=-\boldsymbol\mu\cdot\mathbf B\ }
$$

La espira tiende a alinear $\boldsymbol\mu$ con $\mathbf B$, como una brújula (que es, justamente, un pequeño momento magnético).
Es exactamente lo mismo que el dipolo eléctrico en un campo de la U01: $\boldsymbol\tau=\mathbf p\times\mathbf E$, $U=-\mathbf p\cdot\mathbf E$. Así funciona un
**motor eléctrico**: un conmutador invierte la corriente cada media vuelta para que el torque siga en el mismo
sentido.

> 🔗 **Conexión con Oscilaciones y Ondas.** Una brújula (o una espira) ligeramente desviada de $\mathbf B$ siente un torque
> restaurador $\tau\approx-\mu B\theta$ para ángulos pequeños ($\sin\theta\approx\theta$, la serie de Taylor de la
> [U5B de Integral](../integral/u5b-potencias-taylor.ipynb)): oscila como un péndulo con $\omega=\sqrt{\mu B/I_{\text{rot}}}$, el oscilador de la
> [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb). Midiendo ese período se mide $B$.

## Simulación: trayectorias en campos eléctrico y magnético

Una partícula (carga $q=1$, masa $m=1$) en un campo $\mathbf B=B\,\hat{\mathbf z}$ uniforme (saliendo de la pantalla) y un campo
$\mathbf E=E\,\hat{\mathbf y}$. Escoge la rapidez inicial, su dirección y los campos. La integración usa el **método de Boris**, el
estándar en física de plasmas porque conserva exactamente la energía cuando solo hay campo magnético.

```{code-cell}
:tags: [hide-input]
def trayectoria(v0=1.0, angulo=0.0, B=1.0, E=0.0, q=1.0, pasos=4000, tmax=25.0):
    dt = tmax / pasos
    r = np.zeros((pasos + 1, 2)); v = np.array([v0 * np.cos(np.radians(angulo)), v0 * np.sin(np.radians(angulo)), 0.0])
    Ev = np.array([0.0, E, 0.0]); Bv = np.array([0.0, 0.0, B])
    pos = np.zeros(3)
    for k in range(pasos):
        vm = v + q * Ev * dt / 2                      # medio empujón eléctrico
        tvec = q * Bv * dt / 2
        vp = vm + np.cross(vm, tvec)
        v = vm + np.cross(vp, 2 * tvec / (1 + tvec @ tvec)) + q * Ev * dt / 2   # rotación magnética + otro medio
        pos = pos + v * dt
        r[k + 1] = pos[:2]
    return r, np.linspace(0, tmax, pasos + 1)

def dibujar_lorentz(v0=1.0, angulo=0.0, B=1.0, E=0.0, signo="positiva"):
    q = 1.0 if signo == "positiva" else -1.0
    r, t = trayectoria(v0, angulo, B, E, q)
    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    ax.plot(r[:, 0], r[:, 1], "C0", lw=1.8)
    ax.plot(0, 0, "o", color="C3" if q > 0 else "C0", ms=9, mec="k", label="inicio")
    if abs(B) > 1e-9 and abs(E) > 1e-9:
        vd = E / B
        ax.plot(t * vd, np.zeros_like(t) + r[:, 1].mean(), "k--", lw=1, label=f"deriva E×B/B², v = E/B = {vd:.2f}")
    titulo = f"B = {B:.1f} (saliendo), E = {E:.1f} (hacia +y)"
    if abs(B) > 1e-9:
        titulo += f"   r = mv/|q|B = {v0 / abs(B):.2f},  T = 2π/ω_c = {2 * np.pi / abs(B):.2f}"
    ax.set_title(titulo, fontsize=9)
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(fontsize=8, loc="best")
    plt.show()

dibujar_lorentz(v0=0.0, B=1.0, E=0.5)
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_lorentz, v0=FloatSlider(min=0, max=3, step=0.1, value=1.0, description="rapidez"),
         angulo=FloatSlider(min=-180, max=180, step=15, value=0, description="ángulo (°)"),
         B=FloatSlider(min=0, max=3, step=0.1, value=1.0, description="B"),
         E=FloatSlider(min=-1.5, max=1.5, step=0.1, value=0.0, description="E"),
         signo=Dropdown(options=["positiva", "negativa"], description="carga"));
```

**Para explorar:**

1. $E=0$: un círculo. Duplica la rapidez: el radio se duplica pero el período (en el título) no cambia.
2. Carga negativa: el círculo se recorre al revés.
3. La figura de arriba ($v_0=0$, $E=0.5$, $B=1$): una **cicloide** que deriva hacia $+x$, que es la dirección de $\mathbf E\times\mathbf B$
   ($\hat{\mathbf y}\times\hat{\mathbf z}=\hat{\mathbf x}$). Cambia el signo de la carga: **la deriva va hacia el mismo lado**.
4. Selector de velocidades: pon $B=1$, $E=1$, rapidez $1$ y ángulo $0$. La fuerza magnética es
   $q\,v\hat{\mathbf x}\times B\hat{\mathbf z}=-qvB\,\hat{\mathbf y}$ y la eléctrica $+qE\,\hat{\mathbf y}$: se cancelan y la partícula sigue en línea recta. Con $E=-1$ las dos
   fuerzas apuntan hacia $-\hat{\mathbf y}$ y se suman. Cambia la rapidez a $1.5$ con $E=1$: ya no pasa derecho.

## 5. Efecto Hall · 🔵 PROFUNDIZACIÓN

Una lámina conductora de ancho $w$ y espesor $t$ lleva una corriente $I$ en un campo $\mathbf B$ perpendicular a la lámina. Los
portadores se desvían hacia un borde por $\mathbf v_d\times\mathbf B$ y se acumulan ahí, hasta que el campo eléctrico transversal que
producen equilibra la fuerza magnética: $qE_H=qv_dB$. Aparece un **voltaje Hall** entre los bordes:

$$
V_H=E_Hw=v_dBw=\frac{IB}{nqt}.
$$

Dos usos: (1) el **signo** de $V_H$ dice el signo de los portadores (en algunos metales y en los semiconductores
tipo p ¡son positivos!: los "huecos"); (2) con $n$ conocido, mide $B$: así funcionan los sensores de campo de los
celulares. Para el cobre ($n=8.5\times10^{28}$ m⁻³), con $I=10$ A, $B=1$ T y $t=0.1$ mm: $V_H=7\ \mu$V. En un semiconductor,
con $n$ un millón de veces menor, son voltios.

## 6. Una carga con resorte en un campo magnético · 🔵 PROFUNDIZACIÓN

Este es uno de los problemas favoritos de los complementos de parcial, porque mezcla tres cosas: la fuerza de Lorentz, un
oscilador y los números complejos. Una partícula de masa $m$ y carga $q$ está atada al origen por un resorte de constante $k$
y hay un campo uniforme $\mathbf B=B\hat{\mathbf z}$. Con $\omega_0=\sqrt{k/m}$ y $\omega_c=\frac{qB}m$:

$$
\ddot x=-\omega_0^2x+\omega_c\dot y,\qquad \ddot y=-\omega_0^2y-\omega_c\dot x,\qquad \ddot z=-\omega_0^2z .
$$

En $z$ el campo no hace nada: oscila con $\omega_0$. En el plano las dos ecuaciones están acopladas, pero se desacoplan con
la variable compleja $\alpha=x+iy$. Sumando la primera con $i$ veces la segunda:

$$
\ddot\alpha+i\omega_c\dot\alpha+\omega_0^2\alpha=0 .
$$

Con $\alpha=e^{i\omega t}$ queda $\omega^2+\omega_c\omega-\omega_0^2=0$, con dos raíces reales:

$$
\omega_{\pm}=-\frac{\omega_c}2\pm\sqrt{\omega_0^2+\frac{\omega_c^2}4}.
$$

Cada raíz es un **movimiento circular**: $e^{i\omega t}$ gira en sentido antihorario si $\omega>0$ y horario si $\omega<0$, y las
dos tienen rapidez angular distinta. Cualquier movimiento en el plano es una suma de los dos círculos. Dos límites para
comprobar:

- **Sin resorte** ($\omega_0\to0$): $\omega_+\to0$ y $\omega_-\to-\omega_c$. Queda el giro ciclotrónico de la sección 1, en sentido
  horario para $q>0$, más un término constante (el centro del círculo).
- **Sin campo** ($\omega_c\to0$): $\omega_\pm\to\pm\omega_0$. Dos círculos iguales en sentidos opuestos suman una oscilación sobre una
  recta: el oscilador de siempre.

Con un campo débil ($\omega_c\ll\omega_0$), $\omega_\pm\approx\pm\omega_0-\frac{\omega_c}2$: la oscilación sobre una recta sigue, pero la recta
**gira despacio** con rapidez angular $\frac{\omega_c}2$ en sentido horario. Es la *precesión de Larmor*, la misma idea que
explica el efecto Zeeman en los átomos. El método de las raíces de $e^{i\omega t}$ es el de los modos normales de
[Oscilaciones U03](../oscilaciones/u03-acoplados-modos.ipynb).

> 🔗 **Conexión con Mecánica Analítica I.** En la [U05 de Analítica](../analitica/u05-lagrangiano-em.ipynb) este mismo problema sale del lagrangiano
> $L=\frac12mv^2-\frac12m\omega_0^2r^2+q\mathbf v\cdot\mathbf A$. En cilíndricas $\varphi$ es cíclica, y lo que se conserva no es el momento angular $mr^2\dot\varphi$ sino
> $mr^2\dot\varphi+\frac12qBr^2$: los dos modos circulares $\omega_\pm$ salen de una sola ecuación, la de $r$.

En la simulación la partícula sale del origen con velocidad hacia $+x$, así que $\alpha(0)=0$ y $\dot\alpha(0)=1$ (en unidades
arbitrarias). Prueba $\omega_0=0$ (círculo ciclotrónico que pasa por el origen), $\omega_c=0$ (vaivén sobre el eje $x$), y
$\omega_0=2$ con $\omega_c=0.3$ (la recta que gira: roseta).

```{code-cell}
:tags: [hide-input]
def resorte_en_B(w0=2.0, wc=0.3, t_fin=40.0):
    t = np.linspace(0, t_fin, 4000)
    raiz = np.sqrt(w0**2 + wc**2 / 4)
    w1, w2 = -wc / 2 + raiz, -wc / 2 - raiz
    if abs(w1 - w2) < 1e-9:
        alfa = t.astype(complex)
    else:
        alfa = 1j / (w2 - w1) * (np.exp(1j * w1 * t) - np.exp(1j * w2 * t))
    fig, eje = plt.subplots(figsize=(5.6, 5.6))
    eje.plot(alfa.real, alfa.imag, color="C0", lw=1)
    eje.plot(0, 0, "o", color="C3", label="salida (origen)")
    lim = 1.1 * np.max(np.abs(alfa)) + 1e-9
    eje.set_xlim(-lim, lim); eje.set_ylim(-lim, lim); eje.set_aspect("equal")
    eje.axhline(0, color="gray", lw=0.6); eje.axvline(0, color="gray", lw=0.6)
    eje.set_xlabel("x"); eje.set_ylabel("y"); eje.legend(loc="upper right", fontsize=8)
    eje.set_title(f"ω₀ = {w0:.2f}, ω_c = {wc:.2f}:  ω₊ = {w1:.3f},  ω₋ = {w2:.3f}")
    plt.show()

resorte_en_B()
```

```{code-cell}
:tags: [interactivo]
interact(resorte_en_B, w0=FloatSlider(value=2.0, min=0.0, max=3.0, step=0.05),
         wc=FloatSlider(value=0.3, min=0.0, max=3.0, step=0.05),
         t_fin=FloatSlider(value=40.0, min=5.0, max=100.0, step=5.0));
```

> 🔗 **Conexión con Mecánica Analítica I (trompo).** Un momento magnético $\boldsymbol\mu=\gamma\mathbf L$ en un campo $\mathbf B$ cumple $\dot{\mathbf L}=\boldsymbol\mu\times\mathbf B$, la misma estructura del trompo: precesa con la frecuencia de Larmor $\omega_L=\gamma B$ ([U16 de Analítica](../analitica/u16-trompo.ipynb)).

## Ejercicios

**1 ★.** Un protón se mueve a $5\times10^6$ m/s hacia $+x$ en un campo $\mathbf B=0.4\,\hat{\mathbf y}$ T. Halla la fuerza (magnitud y dirección).

<details>
<summary>Solución completa</summary>

$\mathbf F=q\mathbf v\times\mathbf B=1.6\times10^{-19}\cdot5\times10^6\cdot0.4\,(\hat{\mathbf x}\times\hat{\mathbf y})=3.2\times10^{-13}\,\hat{\mathbf z}$ N.

</details>

**2 ★.** ¿Cuál es el radio de la órbita de un protón de $1$ MeV en un campo de $1$ T? ¿Y su frecuencia?

<details>
<summary>Solución completa</summary>

$v=\sqrt{2K/m}=\sqrt{2\cdot1.6\times10^{-13}/1.67\times10^{-27}}=1.38\times10^7$ m/s; $r=\frac{mv}{eB}=0.144$ m; $f=\frac{eB}{2\pi m}=15.2$ MHz.

</details>

**3 ★ ⏭️** *(repite el Ejemplo 3).* Un alambre de $20$ cm con $5$ A forma $30°$ con un campo de $0.5$ T. ¿Qué fuerza siente?

<details>
<summary>Solución completa</summary>

$F=ILB\sin30°=0.25$ N, perpendicular al plano del alambre y del campo.

</details>

**4 ★★.** Una bobina circular de $50$ vueltas y radio $3$ cm lleva $2$ A en un campo de $0.3$ T. (a) ¿Cuál es su momento
magnético? (b) ¿Qué torque máximo siente? (c) ¿Cuánto trabajo hace falta para girarla desde la posición de
equilibrio estable hasta la inestable?

<details>
<summary>Solución completa</summary>

(a) $\mu=NIA=50\cdot2\cdot\pi(0.03)^2=0.283$ A·m². (b) $\tau_{\max}=\mu B=0.085$ N·m. (c) $\Delta U=-\mu B\cos180°+\mu B\cos0°=2\mu B=0.17$ J.

</details>

**5 ★★.** Un electrón entra con $v=10^6$ m/s formando $60°$ con un campo de $5$ mT. Describe la hélice: radio, período
y paso (avance por vuelta).

<details>
<summary>Solución completa</summary>

$v_\perp=v\sin60°=8.66\times10^5$ m/s, $v_\parallel=5\times10^5$ m/s. $r=\frac{mv_\perp}{eB}=0.98$ mm; $T=\frac{2\pi m}{eB}=7.1$ ns; paso $=v_\parallel T=3.6$ mm.

</details>

**6 ★★.** En un ciclotrón de radio $0.5$ m con $B=1.5$ T, ¿qué energía máxima (en MeV) alcanzan los protones? ¿A qué
frecuencia debe oscilar el voltaje entre las "des"?

<details>
<summary>Solución completa</summary>

$v_{\max}=\frac{eBR}{m}=7.2\times10^7$ m/s y $K=\frac12mv^2=\frac{(eBR)^2}{2m}=4.3\times10^{-12}$ J $=27$ MeV. $f=\frac{eB}{2\pi m}=22.9$ MHz.
(A esa velocidad, un cuarto de la de la luz, la relatividad empieza a notarse: la frecuencia ciclotrónica deja de
ser constante.)

</details>

**7 ★★★.** Demuestra que la fuerza magnética no hace trabajo y deduce, con el teorema trabajo-energía, que la rapidez
es constante. ¿Puede entonces un campo magnético "acelerar" una partícula?

<details>
<summary>Solución completa</summary>

$P=\mathbf F\cdot\mathbf v=q(\mathbf v\times\mathbf B)\cdot\mathbf v=0$ porque $\mathbf v\times\mathbf B\perp\mathbf v$. Entonces $\frac{dK}{dt}=0$ y $|\mathbf v|$ es constante. Sí acelera en el sentido de
cambiar $\mathbf v$ (aceleración centrípeta), pero no le da energía. En un ciclotrón la energía la da el campo **eléctrico**
entre las des; el magnético solo la hace volver.

</details>

**8 ★★★ ⏭️.** Comprueba la deriva $\mathbf E\times\mathbf B$: busca una solución de $m\dot{\mathbf v}=q(\mathbf E+\mathbf v\times\mathbf B)$ con velocidad constante. Luego
interpreta la cicloide como esa deriva más un círculo.

<details>
<summary>Pista 1</summary>

Velocidad constante exige $\mathbf E+\mathbf v\times\mathbf B=\mathbf 0$. Prueba $\mathbf v=\frac{\mathbf E\times\mathbf B}{B^2}$ con la identidad $(\mathbf a\times\mathbf b)\times\mathbf c=\mathbf b(\mathbf a\cdot\mathbf c)-\mathbf a(\mathbf b\cdot\mathbf c)$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{(\mathbf E\times\mathbf B)\times\mathbf B}{B^2}=\frac{\mathbf B(\mathbf E\cdot\mathbf B)-\mathbf E B^2}{B^2}=-\mathbf E$ si $\mathbf E\perp\mathbf B$ ✓. En el sistema que se mueve con $\mathbf v_d$ solo hay un campo
magnético y la partícula da círculos; visto desde el laboratorio, círculo más traslación es una cicloide (como un
punto en el borde de una rueda que rueda).

</details>

**9 ★★★ (tipo complemento: carga con resorte en un campo).** Para la partícula de la sección 6: (a) deduce las tres
ecuaciones de movimiento a partir de $m\ddot{\mathbf r}=-k\mathbf r+q\dot{\mathbf r}\times\mathbf B$; (b) deduce la ecuación para $\alpha=x+iy$ y sus
frecuencias $\omega_\pm$; (c) con $\omega_0=4$ rad/s y $\omega_c=6$ rad/s calcula $\omega_\pm$ y di en qué sentido gira cada círculo;
(d) muestra que $\omega_+\omega_-=-\omega_0^2$ y $\omega_++\omega_-=-\omega_c$, y explica qué dicen esas relaciones en los dos límites.

<details>
<summary>Pista 1</summary>

$\dot{\mathbf r}\times B\hat{\mathbf z}=B(\dot y,\ -\dot x,\ 0)$. Para (b), multiplica la ecuación de $y$ por $i$ y súmala a la de $x$: aparece
$\dot y-i\dot x=-i(\dot x+i\dot y)=-i\dot\alpha$.

</details>

<details>
<summary>Pista 2</summary>

Para (d), son las relaciones entre las raíces y los coeficientes de $\omega^2+\omega_c\omega-\omega_0^2=0$.

</details>

<details>
<summary>Solución completa</summary>

(a) $m\ddot x=-kx+qB\dot y$, $m\ddot y=-ky-qB\dot x$, $m\ddot z=-kz$.
(b) $\ddot\alpha=-\omega_0^2\alpha-i\omega_c\dot\alpha$; con $e^{i\omega t}$, $\omega^2+\omega_c\omega-\omega_0^2=0$ y $\omega_\pm=-\frac{\omega_c}2\pm\sqrt{\omega_0^2+\frac{\omega_c^2}4}$.
(c) $\sqrt{16+9}=5$: $\omega_+=2$ rad/s (antihorario) y $\omega_-=-8$ rad/s (horario, cuatro veces más rápido).
(d) Producto y suma de las raíces de la cuadrática. El producto negativo dice que siempre hay un círculo en cada sentido. Sin
campo la suma es cero (dos giros iguales y opuestos: una recta); sin resorte el producto es cero (uno de los giros se detiene
y queda solo el ciclotrónico, $-\omega_c$).

</details>

## Errores comunes

- **Olvidar el signo de la carga** en $q\mathbf v\times\mathbf B$. Para electrones, la fuerza va al revés de lo que da la mano derecha.
- **Pensar que $\mathbf B$ cambia la energía.** Nunca hace trabajo; si una partícula gana energía, fue un campo eléctrico.
- **Fuerza neta sobre una espira en campo uniforme.** Es cero; lo que no es cero es el **torque**.
- **Usar $\mu=IA$ sin contar vueltas:** una bobina de $N$ vueltas tiene $\mu=NIA$.

## Quiz

```{quiz} U07 · Campo magnético y fuerza de Lorentz
? Una carga positiva se mueve hacia $+x$ en un campo $\mathbf B$ hacia $+z$. La fuerza magnética apunta hacia:
- [x] $-y$
- [ ] $+y$ :: $\hat{\mathbf x}\times\hat{\mathbf z}=-\hat{\mathbf y}$.
- [ ] $+z$ :: La fuerza es perpendicular a $\mathbf B$.
> $\mathbf F=q\mathbf v\times\mathbf B$.

? Si se duplica la rapidez de una partícula en un campo magnético uniforme (perpendicular), su período de giro:
- [x] no cambia
- [ ] se duplica :: El radio se duplica, pero recorre el doble de camino al doble de rapidez.
- [ ] se reduce a la mitad :: $T=2\pi m/(qB)$ no depende de $v$.
> Por eso funciona el ciclotrón.

? Un selector de velocidades tiene $E=2000$ V/m y $B=0.04$ T. ¿Qué rapidez pasa sin desviarse, en m/s?
= 50000
> $v=E/B$.

? Una espira cuadrada de $10$ cm de lado con $2$ A. ¿Cuánto vale su momento magnético, en A·m²?
= 0.02
> $\mu=IA=2\cdot0.01$.

? ¿Cuáles son ciertas? (marca todas)
- [x] La fuerza magnética sobre una carga es perpendicular a su velocidad
- [ ] Un campo magnético puede aumentar la energía cinética de una carga :: $\mathbf F\cdot\mathbf v=0$.
- [x] Una espira cerrada en un campo uniforme siente fuerza neta cero
- [x] La deriva $\mathbf E\times\mathbf B$ tiene la misma dirección para cargas positivas y negativas
> La deriva no depende de $q$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Lorentz</summary>

$\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B)$. La parte magnética es $\perp\mathbf v$: no hace trabajo.

</details>

<details>
<summary>🃏 Ciclotrón</summary>

$r=\frac{mv}{|q|B}$, $\omega_c=\frac{|q|B}{m}$ (no depende de $v$). Con $v_\parallel$: hélice.

</details>

<details>
<summary>🃏 Campos cruzados</summary>

Selector: $v=E/B$. Deriva: $\mathbf v_d=\frac{\mathbf E\times\mathbf B}{B^2}$, igual para cualquier carga.

</details>

<details>
<summary>🃏 Corrientes</summary>

$d\mathbf F=I\,d\mathbf l\times\mathbf B$; recto: $\mathbf F=I\mathbf L\times\mathbf B$. Espira cerrada en campo uniforme: $\mathbf F=0$.

</details>

<details>
<summary>🃏 Momento magnético</summary>

$\boldsymbol\mu=NIA\,\hat{\mathbf n}$; $\boldsymbol\tau=\boldsymbol\mu\times\mathbf B$; $U=-\boldsymbol\mu\cdot\mathbf B$. Hall: $V_H=\frac{IB}{nqt}$.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: el capítulo de **interacción magnética** (fuerza sobre una carga en movimiento,
  movimiento en campos magnéticos, fuerza y torque sobre corrientes, efecto Hall).
- **Kleppner-Kolenkow**: en el capítulo de **leyes de Newton**, los ejemplos de movimiento de cargas en campos
  eléctricos y magnéticos.
- Lecturas estándar que no tienes: Purcell, el capítulo del campo magnético; Griffiths, la sección sobre la
  fuerza de Lorentz (incluye la cicloide).
