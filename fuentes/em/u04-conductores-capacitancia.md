# U04 · Conductores y capacitancia

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** la ley de Gauss de la [U02](u02-gauss.ipynb) y el potencial de la
[U03](u03-potencial.ipynb).
**Al terminar podrás:** explicar por qué el campo es cero dentro de un conductor en equilibrio y qué pasa en su
superficie, calcular la capacitancia de condensadores de placas, esféricos y cilíndricos, combinarlos en serie
y en paralelo, y calcular la energía que almacenan.

## La idea · Esencial

Un **conductor** (un metal) tiene cargas libres, los electrones de conducción, que se mueven en cuanto sienten
un campo. Si se pone un metal en un campo externo, los electrones se corren hasta que el campo que producen
**cancela** el externo en todo el interior. Eso pasa en unos $10^{-19}$ s. Después, en **equilibrio
electrostático**, ya no se mueve nada, y por eso:

$$
\mathbf E=\mathbf 0\ \text{ dentro del conductor.}
$$

De ese único hecho sale todo lo demás en esta unidad: la carga se va a la superficie, el conductor entero
está a un mismo potencial, y un par de conductores con cargas opuestas guarda energía en el campo que hay
entre ellos. Ese par es un **condensador**, el primer componente de circuitos de este curso y el "resorte"
del circuito oscilante LC.

## 1. Conductores en equilibrio · Esencial

Cinco consecuencias de $\mathbf E=\mathbf 0$ adentro:

1. **No hay carga neta en el interior.** Gauss con una superficie dentro del metal: $\Phi=0\Rightarrow Q_{\text{enc}}=0$.
   Toda la carga en exceso está en la **superficie**.
2. **El conductor es una equipotencial.** Entre dos puntos del metal, $\Delta V=-\int\mathbf E\cdot d\mathbf l=0$.
3. **Afuera, justo en la superficie, $\mathbf E$ es perpendicular a ella.** Si tuviera componente tangencial, movería
   las cargas de la superficie.
4. **Justo afuera, $E=\sigma/\varepsilon_0$.** Caja de pastillas con una tapa adentro (donde $E=0$) y una afuera: $EA=\sigma A/\varepsilon_0$.
   Compárese con el plano aislado de la U02, $\sigma/2\varepsilon_0$: aquí todo el flujo sale por un solo lado.
5. **Una cavidad vacía dentro de un conductor tiene $\mathbf E=\mathbf 0$**, aunque afuera haya campos enormes. Es la
   **jaula de Faraday**: por eso dentro de un carro o de un avión alcanzado por un rayo no pasa nada, y por eso
   el celular pierde señal en un ascensor metálico.

### Ejemplo 1 (carga en una cavidad)

Una cáscara conductora neutra, de radios $a<b$, tiene una carga $+q$ en su cavidad. Gauss con una superficie
dentro del metal: $Q_{\text{enc}}=0$, así que en la pared de la cavidad aparece $-q$. Como el conductor es neutro, en la
superficie exterior queda $+q$. Afuera el campo es $kq/r^2$, como si la cáscara no estuviera: el blindaje
funciona **hacia adentro** (protege la cavidad de lo de afuera), pero **no hacia afuera**, salvo que la cáscara se
conecte a tierra.

### Ejemplo 2 (las puntas)

Dos esferas conductoras de radios $R_1=1$ cm y $R_2=10$ cm, muy separadas, unidas por un alambre: quedan al mismo
potencial, $\frac{kQ_1}{R_1}=\frac{kQ_2}{R_2}$. Entonces $\frac{\sigma_1}{\sigma_2}=\frac{Q_1/R_1^2}{Q_2/R_2^2}=\frac{R_2}{R_1}=10$. **La esfera pequeña tiene un campo
superficial 10 veces mayor.** Por eso la carga se concentra en las puntas, el aire se ioniza cerca de ellas
(efecto corona) y los pararrayos son puntudos.

> **En el laboratorio, práctica 3 (blindaje).** Dentro del electrodo en forma de anillo de la cubeta se midió
> $V=(19.69\pm0.02)$ V en todos los puntos y un campo prácticamente nulo, aunque afuera, junto al anillo, el campo llegaba a
> 132 V/m. Es el blindaje de esta sección: el interior de un conductor hueco es una equipotencial, como en una jaula de Faraday.

## 2. Capacitancia · Esencial

Dos conductores con cargas $+Q$ y $-Q$ tienen una diferencia de potencial $\Delta V$ proporcional a $Q$ (si se duplica la
carga, se duplica el campo y la integral). La constante es la **capacitancia**:

$$
\boxed{\ C=\frac{Q}{\Delta V}\ }\qquad[C]=\mathrm{F}=\mathrm{C/V}.
$$

Depende solo de la geometría (y del material entre los conductores, U05). La receta es siempre: **supón $Q$ →
halla $\mathbf E$ con Gauss → integra para $\Delta V$ → divide.**

| Condensador | $C$ | Cómo sale |
|---|---|---|
| placas paralelas (área $A$, separación $d$) | $\dfrac{\varepsilon_0A}{d}$ | $E=\frac{\sigma}{\varepsilon_0}$, $\Delta V=Ed$ |
| esférico (radios $a<b$) | $\dfrac{4\pi\varepsilon_0ab}{b-a}$ | $E=\frac{kQ}{r^2}$, $\Delta V=kQ\left(\frac1a-\frac1b\right)$ |
| esfera aislada (radio $R$) | $4\pi\varepsilon_0R$ | el anterior con $b\to\infty$ |
| cilíndrico (radios $a<b$, largo $L$) | $\dfrac{2\pi\varepsilon_0L}{\ln(b/a)}$ | $E=\frac{\lambda}{2\pi\varepsilon_0s}$, $\Delta V=\frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba$ |

### Ejemplo 3 (¿qué tan grande es un faradio?)

Placas de $1\ \mathrm{cm}^2$ separadas $0.1$ mm: $C=\frac{8.85\times10^{-12}\cdot10^{-4}}{10^{-4}}=8.9$ pF. Para tener 1 F con
$d=0.1$ mm harían falta placas de $11\ \mathrm{km}^2$. Una esfera del tamaño de la Tierra tiene
$C=4\pi\varepsilon_0R\approx0.7$ mF. Los "supercondensadores" de varios faradios usan electrodos porosos con áreas
efectivas de miles de m² por gramo y separaciones de nanómetros.

### Ejemplo 4 (cable coaxial)

Un coaxial típico (RG-58) tiene $a=0.45$ mm y $b=1.5$ mm (con aire, para simplificar):
$\frac CL=\frac{2\pi\varepsilon_0}{\ln(1.5/0.45)}=\frac{5.56\times10^{-11}}{1.20}=46$ pF/m. (Con su dieléctrico real, unas 2.3 veces más: U05.)

## 3. Serie y paralelo · Esencial

- **Paralelo** (mismo $\Delta V$, las cargas se suman): $C_{\text{eq}}=C_1+C_2+\cdots$. Es como juntar las áreas.
- **Serie** (misma $Q$, los voltajes se suman): $\dfrac1{C_{\text{eq}}}=\dfrac1{C_1}+\dfrac1{C_2}+\cdots$. Es como aumentar la separación.

Es al revés que con las resistencias (U06). En serie, $C_{\text{eq}}$ es **menor** que el más pequeño.

### Ejemplo 5

$C_1=2\ \mu$F en serie con el paralelo de $C_2=3\ \mu$F y $C_3=1\ \mu$F, conectados a $12$ V. El paralelo da $4\ \mu$F; en serie
con $2\ \mu$F: $C_{\text{eq}}=\frac{2\cdot4}{2+4}=\frac43\ \mu$F. Carga total $Q=16\ \mu$C, que es la de $C_1$: $\Delta V_1=8$ V; el paralelo tiene
$\Delta V=4$ V, así que $Q_2=12\ \mu$C y $Q_3=4\ \mu$C.

## 4. Energía en un condensador · Esencial

Cargar un condensador cuesta trabajo: pasar $dq$ de una placa a la otra cuando ya tiene $q$ cuesta $\Delta V\,dq=\frac qC\,dq$.
Integrando de $0$ a $Q$:

$$
\boxed{\ U=\frac{Q^2}{2C}=\frac12C\,\Delta V^2=\frac12Q\,\Delta V\ }
$$

(El $\frac12$ aparece porque el voltaje va creciendo mientras se carga, igual que la energía de un resorte
$\frac12kx^2$.) Para las placas paralelas: $U=\frac12\frac{\varepsilon_0A}{d}(Ed)^2=\frac{\varepsilon_0}{2}E^2\cdot(Ad)$, es decir, densidad de energía
$\frac{\varepsilon_0}{2}E^2$ por el volumen entre las placas: la fórmula de la U03 para la **energía en el campo**.

> **Conexión con Oscilaciones y Ondas.** La energía $\frac{Q^2}{2C}$ hace el papel de la energía del resorte
> $\frac12kx^2$, con $Q$ como "posición" y $1/C$ como "constante del resorte". En la [U10](u10-circuitos-rl-lc-rlc.ipynb) el
> condensador y la bobina forman el circuito LC, que es el oscilador de la
> [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb).

## Simulación: el condensador real y el borde de las placas

$C=\varepsilon_0A/d$ supone placas infinitas. Aquí se resuelve numéricamente la ecuación de Laplace (U03) para dos
placas de largo $L$ y separación $d$ a $\pm\frac12$ V (en 2D: placas "infinitas en profundidad", dentro de una caja
lejana a $0$ V, $\varepsilon_0=1$). Se ven las equipotenciales, el campo que se "escapa" por los bordes (*fringing*) y
la capacitancia por unidad de profundidad comparada con la ideal $L/d$. La carga se obtiene sumando
$-\varepsilon_0\nabla^2V$ sobre los puntos de la placa.

```{code-cell}
:tags: [hide-input]
import scipy.sparse as sp
import scipy.sparse.linalg as spla

def resolver_condensador(L=2.0, d=0.6, N=161, W=3.0):
    h = 2 * W / (N - 1)
    x = np.linspace(-W, W, N)
    X, Y = np.meshgrid(x, x)
    fijo = np.zeros((N, N), bool); Vf = np.zeros((N, N))
    fijo[0, :] = fijo[-1, :] = fijo[:, 0] = fijo[:, -1] = True
    jt = np.argmin(np.abs(x - d / 2)); jb = np.argmin(np.abs(x + d / 2))
    en_placa = np.abs(x) <= L / 2 + 1e-9
    fijo[jt, en_placa] = True; Vf[jt, en_placa] = 0.5
    fijo[jb, en_placa] = True; Vf[jb, en_placa] = -0.5
    n = N * N
    idx = np.arange(n).reshape(N, N)
    libre = ~fijo.ravel()
    filas, cols, vals = [], [], []
    b = np.zeros(n)
    for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        vec = np.roll(np.roll(idx, -di, 0), -dj, 1).ravel()
        filas.append(idx.ravel()[libre]); cols.append(vec[libre]); vals.append(np.ones(libre.sum()))
    filas.append(idx.ravel()[libre]); cols.append(idx.ravel()[libre]); vals.append(-4 * np.ones(libre.sum()))
    filas.append(idx.ravel()[~libre]); cols.append(idx.ravel()[~libre]); vals.append(np.ones((~libre).sum()))
    b[~libre] = Vf.ravel()[~libre]
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(filas), np.concatenate(cols))), shape=(n, n))
    V = spla.spsolve(A, b).reshape(N, N)
    lap = np.zeros_like(V)
    lap[1:-1, 1:-1] = V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2] - 4 * V[1:-1, 1:-1]
    q_sup = -lap[jt, en_placa].sum()          # carga por unidad de profundidad (ε0 = 1)
    return X, Y, V, q_sup, x[jt] - x[jb]

def dibujar_condensador(L=2.0, d=0.6):
    X, Y, V, q, d_real = resolver_condensador(L, d)
    Ey, Ex = np.gradient(-V, X[0, 1] - X[0, 0])
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    cs = ax.contour(X, Y, V, levels=np.linspace(-0.45, 0.45, 19), cmap="coolwarm", linewidths=1)
    ax.streamplot(X, Y, Ex, Ey, color="0.6", density=1.2, linewidth=0.7, arrowsize=0.7)
    ax.plot([-L / 2, L / 2], [d_real / 2] * 2, color="C3", lw=4, label="+½ V")
    ax.plot([-L / 2, L / 2], [-d_real / 2] * 2, color="C0", lw=4, label="−½ V")
    fig.colorbar(cs, ax=ax, label="V (voltios)")
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper right", fontsize=8)
    ax.set_title(f"C' numérica = {q:.2f}   ideal L/d = {L / d_real:.2f}   cociente = {q / (L / d_real):.2f}", fontsize=10)
    plt.show()

dibujar_condensador()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_condensador, L=FloatSlider(min=0.5, max=4.0, step=0.25, value=2.0, description="L"),
         d=FloatSlider(min=0.2, max=1.6, step=0.1, value=0.6, description="d"));
```

**Para explorar:**

1. Con $L/d$ grande (placas largas y juntas), el campo entre las placas es casi uniforme y el cociente baja
   hacia 1 (≈1.1 con $L=4$, $d=0.2$): $C\approx\varepsilon_0A/d$ es buena aproximación.
2. Con $d$ comparable a $L$, la capacitancia real es bastante **mayor** que la ideal: la carga se acumula en los
   bordes y en las caras exteriores, y el campo se escapa.
3. Las equipotenciales nunca se cruzan con las placas: cada placa es una equipotencial (sección 1).

> **En el laboratorio, práctica 12 (condensador de placas paralelas).** Con placas circulares ajustables y un capacímetro
> se midió $C$ para separaciones de 1 a 75 mm. La gráfica de $C$ contra $1/d$ salió recta, como pide $C=\varepsilon_0A/d$, y de la
> pendiente se obtuvo $\varepsilon_0$ con un error de ≈ 17.7 %, que el grupo atribuyó a efectos de borde, capacitancias parásitas y
> falta de paralelismo. La simulación de arriba muestra el primero: cuando $d$ deja de ser pequeña frente al tamaño de las
> placas, el campo se escapa por los bordes y $C$ ya no es $\varepsilon_0A/d$. Por eso los puntos de separación grande pesan más
> en la desviación.

## 5. Método de imágenes · Para profundizar

Una carga $q$ a altura $h$ sobre un **plano conductor a tierra** ($V=0$). Adentro del conductor el campo es cero,
y arriba hay que resolver Laplace con $V=0$ en el plano. Truco: el potencial de $q$ más una carga **imagen**
$-q$ en $-h$ vale cero en todo el plano, y en la región de arriba tiene la misma carga. Por el **teorema de
unicidad** (Laplace con las mismas condiciones de frontera tiene una sola solución), arriba ese **es** el
potencial verdadero. De ahí:

- La carga siente una atracción hacia el plano $F=\frac{kq^2}{(2h)^2}$, como si estuviera la imagen.
- En el plano se induce $\sigma(s)=-\frac{qh}{2\pi(s^2+h^2)^{3/2}}$, cuya integral es exactamente $-q$ (ejercicio 9).

El mismo truco sirve para una carga frente a una esfera conductora (con una imagen de valor y posición
distintos) y es la base de muchos cálculos de microscopía y de electrónica.

## Ejercicios

**1 ★.** Un condensador de placas de $20\ \mathrm{cm}\times20\ \mathrm{cm}$ separadas $1$ mm se conecta a $9$ V. Halla $C$, $Q$ y la energía.

<details>
<summary>Solución completa</summary>

$C=\frac{8.85\times10^{-12}\cdot0.04}{10^{-3}}=354$ pF; $Q=CV=3.19$ nC; $U=\frac12CV^2=1.43\times10^{-8}$ J.

</details>

**2 ★.** ¿Cuál es el campo justo afuera de una esfera conductora de radio $5$ cm con carga $10$ nC? ¿Y adentro?

<details>
<summary>Solución completa</summary>

$\sigma=\frac{Q}{4\pi R^2}=3.18\times10^{-7}$ C/m² y $E=\sigma/\varepsilon_0=3.6\times10^4$ N/C (igual a $kQ/R^2$). Adentro, $0$.

</details>

**3 ★.** Tres condensadores de $6\ \mu$F: ¿cuál es la capacitancia equivalente en serie? ¿Y en paralelo?

<details>
<summary>Solución completa</summary>

Serie: $2\ \mu$F. Paralelo: $18\ \mu$F.

</details>

**4 ★★.** Deduce la capacitancia del condensador esférico de la tabla. Comprueba que si $b-a=d\ll a$ se recupera
$\varepsilon_0A/d$ con $A=4\pi a^2$.

<details>
<summary>Solución completa</summary>

Entre las esferas, $E=\frac{kQ}{r^2}$; $\Delta V=\int_a^b\frac{kQ}{r^2}dr=kQ\frac{b-a}{ab}$, así que $C=\frac{4\pi\varepsilon_0ab}{b-a}$. Con $b\approx a$:
$C\approx\frac{4\pi\varepsilon_0a^2}{d}=\frac{\varepsilon_0A}{d}$ ✓. Visto de cerca, el condensador esférico es plano.

</details>

**5 ★★.** Un condensador de $C$ cargado a $V_0$ se desconecta de la batería y se conecta a otro igual, descargado.
(a) ¿Qué voltaje queda? (b) Compara la energía antes y después. ¿Dónde está la diferencia?

<details>
<summary>Pista 1</summary>

La carga se conserva y se reparte entre dos condensadores en paralelo.

</details>

<details>
<summary>Solución completa</summary>

(a) $Q_0=CV_0$ se reparte en $2C$: $V=V_0/2$. (b) Antes $\frac12CV_0^2$; después $\frac12(2C)\frac{V_0^2}{4}=\frac14CV_0^2$. **Se pierde la mitad** en
calor en los cables (y en radiación), sin importar cuán pequeña sea su resistencia: es lo mismo que un choque
inelástico.

</details>

**6 ★★ · opcional** *(repite el Ejemplo 5).* $C_1=4\ \mu$F y $C_2=12\ \mu$F en serie, conectados a $24$ V. Halla la carga y el voltaje de cada uno.

<details>
<summary>Solución completa</summary>

$C_{\text{eq}}=3\ \mu$F, $Q=72\ \mu$C en ambos; $\Delta V_1=18$ V, $\Delta V_2=6$ V. El pequeño se lleva más voltaje.

</details>

**7 ★★.** Un condensador de placas aislado, con carga $Q$, tiene sus placas separadas de $d$ a $2d$. ¿Qué pasa con
$C$, $\Delta V$ y $U$? ¿De dónde sale la energía extra? Repite si el condensador sigue conectado a la batería.

<details>
<summary>Solución completa</summary>

Aislado ($Q$ fijo): $C\to C/2$, $\Delta V\to2\Delta V$, $U=\frac{Q^2}{2C}\to2U$. La energía extra es el trabajo que hiciste contra la atracción
de las placas. Conectado ($\Delta V$ fijo): $C\to C/2$, $Q\to Q/2$, $U=\frac12C\Delta V^2\to U/2$; tú hiciste trabajo positivo y la batería
**recibió** energía (se "recargó" con $\Delta Q\,\Delta V$), más de la que perdió el condensador.

</details>

**8 ★★★.** La fuerza entre las placas de un condensador aislado. (a) Usa $F=-\frac{dU}{dx}$ con $Q$ fijo para hallarla.
(b) ¿Por qué no es $QE$ con $E=\sigma/\varepsilon_0$?

<details>
<summary>Solución completa</summary>

(a) $U=\frac{Q^2x}{2\varepsilon_0A}$, $F=-\frac{Q^2}{2\varepsilon_0A}$ (atractiva). (b) Una placa no siente su propio campo: siente el de la otra,
$\frac{\sigma}{2\varepsilon_0}$, así que $F=Q\frac{\sigma}{2\varepsilon_0}=\frac{Q^2}{2\varepsilon_0A}$ ✓. Equivale a una "presión" $\frac{\varepsilon_0}2E^2$: la densidad de energía.

</details>

**9 ★★★ · opcional.** Con el método de imágenes, (a) halla el campo en el plano conductor y de ahí $\sigma(s)$. (b) Integra
$\sigma$ sobre todo el plano y comprueba que da $-q$.

<details>
<summary>Pista 1</summary>

En el plano, las componentes paralelas de los campos de $q$ y $-q$ se cancelan y las perpendiculares se suman.
Luego $\sigma=\varepsilon_0E_z$.

</details>

<details>
<summary>Solución completa</summary>

(a) $E_z=-2\frac{kq\,h}{(s^2+h^2)^{3/2}}$, así que $\sigma=-\frac{qh}{2\pi(s^2+h^2)^{3/2}}$. (b) $\int_0^\infty\sigma\,2\pi s\,ds=-qh\int_0^\infty\frac{s\,ds}{(s^2+h^2)^{3/2}}=-qh\cdot\frac1h=-q$ ✓
(una impropia de la [U2C de Integral](../integral/u2c-fracciones-impropias.ipynb)).

</details>

## Errores comunes

- **"El campo es cero en un conductor siempre."** Solo en **equilibrio** y solo **adentro**. En un cable con
  corriente (U06) hay campo; justo afuera de la superficie hay $\sigma/\varepsilon_0$.
- **Confundir $\sigma/\varepsilon_0$ con $\sigma/2\varepsilon_0$.** Junto a un conductor: $\sigma/\varepsilon_0$. Plano aislado: $\sigma/2\varepsilon_0$.
- **Serie y paralelo al revés.** Con condensadores, **paralelo suma**; con resistencias, serie suma.
- **No distinguir $Q$ fijo de $\Delta V$ fijo.** Desconectado de la batería se conserva $Q$; conectado, se conserva
  $\Delta V$. Las energías cambian en sentidos opuestos.

## Quiz

```{quiz} U04 · Conductores y capacitancia
? En un conductor en equilibrio electrostático, la carga neta en exceso está:
- [x] en la superficie
- [ ] repartida uniformemente en el volumen :: Gauss dentro del metal da $Q_{\text{enc}}=0$.
- [ ] en el centro :: Las cargas libres se repelen y se van lo más lejos posible.
> $\mathbf E=0$ adentro implica $\rho=0$ adentro.

? Si se duplica la separación de las placas de un condensador conectado a una batería, la carga:
- [x] se reduce a la mitad
- [ ] se duplica :: $C=\varepsilon_0A/d$ baja.
- [ ] no cambia :: Eso pasa si está desconectado.
> $\Delta V$ fijo y $C\to C/2$: $Q=C\Delta V\to Q/2$.

? Dos condensadores de $3\ \mu$F y $6\ \mu$F en serie. ¿Cuál es la capacitancia equivalente, en μF?
= 2
> $\frac{3\cdot6}{3+6}=2$.

? Un condensador de $10\ \mu$F está a $100$ V. ¿Cuánta energía guarda, en julios?
= 0.05
> $\frac12CV^2=\frac12\cdot10^{-5}\cdot10^4$.

? Una carga está dentro de la cavidad de una cáscara conductora **no** conectada a tierra. Afuera de la cáscara:
- [x] hay campo, como si la carga estuviera sola
- [ ] no hay campo: la cáscara blinda :: La cáscara blinda hacia adentro, no hacia afuera (salvo a tierra).
- [ ] el campo es el doble :: La carga inducida en la pared interior y la de la exterior suman cero.
> En la superficie exterior queda la misma carga que hay en la cavidad.

? ¿Cuáles son ciertas para un conductor en equilibrio? (marca todas)
- [x] Todo el conductor está al mismo potencial
- [x] Justo afuera, el campo es perpendicular a la superficie
- [ ] La densidad superficial de carga es uniforme :: Es mayor donde la superficie es más curva (puntas).
- [x] Una cavidad vacía en su interior tiene campo cero
> La densidad superficial depende de la forma.
```

## Tarjetas de repaso

<details>
<summary>Conductor en equilibrio</summary>

$\mathbf E=0$ adentro; carga solo en la superficie; conductor equipotencial; afuera $\mathbf E\perp$ superficie con $E=\sigma/\varepsilon_0$;
cavidad blindada.

</details>

<details>
<summary>Capacitancias</summary>

$C=Q/\Delta V$. Placas $\frac{\varepsilon_0A}{d}$. Esférico $\frac{4\pi\varepsilon_0ab}{b-a}$. Esfera $4\pi\varepsilon_0R$. Cilíndrico $\frac{2\pi\varepsilon_0L}{\ln(b/a)}$.

</details>

<details>
<summary>Serie y paralelo</summary>

Paralelo: $C_1+C_2$ (mismo $\Delta V$). Serie: $\frac1{C}=\frac1{C_1}+\frac1{C_2}$ (misma $Q$).

</details>

<details>
<summary>Energía</summary>

$U=\frac{Q^2}{2C}=\frac12C\Delta V^2=\frac12Q\Delta V$; densidad $\frac{\varepsilon_0}{2}E^2$.

</details>

<details>
<summary>Imágenes</summary>

Carga $q$ a altura $h$ sobre un plano a tierra = $q$ más imagen $-q$ en $-h$ (válido solo arriba). Unicidad de Laplace.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: en el capítulo de **campos eléctricos estáticos**, los **conductores en equilibrio**, la
  **capacitancia** y la **energía del campo eléctrico**.
- **Apostol**, vol. 2: las aplicaciones físicas de las integrales de superficie y del teorema de la divergencia
  (para el argumento de Gauss dentro del conductor).
- Otras lecturas estándar: Purcell, el capítulo de conductores y condensadores; Griffiths, las secciones
  sobre conductores y sobre el método de imágenes.
