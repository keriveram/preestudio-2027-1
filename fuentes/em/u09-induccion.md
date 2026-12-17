# U09 · Inducción: Faraday, Lenz e inductancia

**Tiempo estimado:** 3 h · **Prerrequisitos:** el flujo del [kit K1](kit1-flujo.ipynb), la fuerza de Lorentz de la
[U07](u07-campo-magnetico-lorentz.ipynb) y los campos de la [U08](u08-biot-savart-ampere.ipynb).
**Al terminar podrás:** calcular el flujo magnético y la fem inducida con la ley de Faraday, encontrar el sentido de la
corriente con la ley de Lenz, explicar la fem de movimiento con la fuerza de Lorentz, y calcular inductancias y la
energía magnética $\frac12LI^2$.

## La idea · 🟢 NÚCLEO

Ørsted mostró en 1820 que una corriente produce un campo magnético. Durante diez años se buscó lo contrario:
que un campo magnético produjera corriente. Faraday lo encontró en 1831, con una sorpresa: un imán **quieto** junto
a una bobina no hace nada; lo que produce corriente es el imán **en movimiento**, o un campo que **cambia**. La ley:

$$
\boxed{\ \mathcal E=-\frac{d\Phi_B}{dt},\qquad\Phi_B=\iint_S\mathbf B\cdot d\mathbf a\ }
$$

Una fem (un "voltaje" que empuja la corriente alrededor del circuito) aparece cada vez que cambia el **flujo
magnético** por el circuito, sin importar por qué cambia: porque se mueve el imán, porque se mueve o se deforma
el circuito, o porque cambia la corriente que produce el campo. El signo menos es la **ley de Lenz**: la corriente
inducida se opone al cambio que la produce. De aquí salen los generadores de todas las centrales eléctricas, los
transformadores, los cargadores inalámbricos y las guitarras eléctricas.

## 1. Flujo magnético y ley de Faraday · 🟢 NÚCLEO

El flujo $\Phi_B$ se mide en webers ($1$ Wb $=1$ T·m²). Para una espira plana de área $A$ en un campo uniforme que forma un ángulo
$\theta$ con la normal: $\Phi_B=BA\cos\theta$. Para una bobina de $N$ vueltas, la fem es $N$ veces la de una vuelta:
$\mathcal E=-N\frac{d\Phi_B}{dt}$. El flujo puede cambiar de tres maneras:

$$
\frac{d}{dt}(BA\cos\theta):\quad\text{cambia }B\ \ \text{o cambia }A\ \ \text{o cambia }\theta.
$$

### Ejemplo 1 (campo que crece)

Una bobina de $200$ vueltas y $4$ cm² está dentro de un solenoide cuyo campo sube de $0$ a $0.5$ T en $0.1$ s, de manera
uniforme: $\mathcal E=N\frac{\Delta B}{\Delta t}A=200\cdot5\cdot4\times10^{-4}=0.4$ V mientras el campo cambia, y cero después.

### Ejemplo 2 (generador)

Una espira de área $A$ gira con velocidad angular $\omega$ en un campo uniforme $B$: $\theta=\omega t$, $\Phi=BA\cos\omega t$ y

$$
\mathcal E=BA\omega\sin\omega t.
$$

Una **fem alterna**. Con $N=100$ vueltas de $0.01$ m² en $0.5$ T girando a $60$ Hz: $\mathcal E_{\max}=NBA\omega=188$ V. Así funciona cada
generador de una hidroeléctrica (con la turbina como manivela).

## 2. Ley de Lenz · 🟢 NÚCLEO

**La corriente inducida produce un campo que se opone al cambio de flujo.** Si el flujo aumenta, la corriente inducida
crea un campo en contra; si disminuye, crea un campo a favor, para "sostenerlo". Receta: (1) ¿hacia dónde apunta $\mathbf B$
por la espira? (2) ¿el flujo aumenta o disminuye? (3) el campo inducido va al revés del cambio; (4) mano derecha para
el sentido de la corriente.

Lenz es la **conservación de la energía**. Si la corriente inducida reforzara el cambio, acercar un poco un imán
produciría una corriente que lo atraería más, que produciría más corriente... energía gratis. En cambio, el imán que se
acerca a una espira es **repelido** y hay que hacer trabajo para empujarlo: ese trabajo es la energía eléctrica que se
disipa en la espira.

### Ejemplo 3

Un imán con el polo norte hacia abajo cae hacia una espira horizontal. El campo del imán por la espira apunta hacia
abajo y crece. La corriente inducida crea un campo hacia **arriba**: vista desde arriba, circula en sentido
**antihorario**, y la espira se comporta como un imán con el norte hacia arriba, que repele al que cae. Cuando el imán
ya pasó y se aleja por abajo, el flujo (hacia abajo) disminuye, la corriente se invierte y la espira **atrae** al
imán hacia arriba: en los dos casos lo frena.

## 3. Fem de movimiento · 🟢 NÚCLEO

Una barra de largo $\ell$ desliza con velocidad $v$ sobre dos rieles conectados por una resistencia $R$, en un campo $B$
perpendicular al plano. Cada electrón de la barra se mueve con ella y siente la fuerza de Lorentz $q\mathbf v\times\mathbf B$, a lo largo
de la barra. Esa fuerza por unidad de carga, integrada a lo largo de la barra, es la fem:

$$
\mathcal E=vB\ell.
$$

Es lo mismo que da Faraday: el área del circuito crece a razón $\ell v$, así que $\frac{d\Phi}{dt}=B\ell v$. Con corriente $I=\frac{vB\ell}{R}$, la
barra siente una fuerza $I\ell B=\frac{B^2\ell^2v}{R}$ **en contra** de su movimiento (Lenz). Para mantenerla a velocidad constante hay
que empujar con una potencia $Fv=\frac{(B\ell v)^2}{R}=I^2R$: exactamente lo que se disipa en la resistencia.

**¿Y cuando no hay movimiento?** Si el circuito está quieto y lo que cambia es $\mathbf B$, no hay fuerza magnética que empuje
las cargas. Lo que pasa es que **un campo magnético variable produce un campo eléctrico**, con circulación no nula:

$$
\oint_C\mathbf E\cdot d\mathbf l=-\frac{d}{dt}\iint_S\mathbf B\cdot d\mathbf a\quad\Longleftrightarrow\quad\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}.
$$

Este campo eléctrico **no es conservativo** (no viene de un potencial): por eso una fem inducida no se puede medir
como "diferencia de potencial entre dos puntos". Es la tercera ecuación de Maxwell (U12).

> 🔗 **Conexión con Cálculo Vectorial.** El paso de $\oint\mathbf E\cdot d\mathbf l=-\frac{d\Phi_B}{dt}$ a $\nabla\times\mathbf E=-\partial_t\mathbf B$ es otra vez el teorema de
> Stokes ([K4](kit4-rotacional.ipynb), [U10 de Vectorial](../vectorial/u10-stokes-gauss.ipynb)). Y la ley de Faraday da el ejemplo físico más
> importante de un campo con rotacional no nulo que **no** es un gradiente
> ([U06 de Vectorial](../vectorial/u06-campos-integrales-linea.ipynb)).

## Simulación: imán que atraviesa una espira y generador

Dos situaciones (unidades arbitrarias). **Imán:** un dipolo magnético viaja a velocidad constante a lo largo del eje de
una espira de radio $a$; el flujo por la espira es $\Phi(z)=\frac{\mu_0ma^2}{2(a^2+z^2)^{3/2}}$ (el mismo perfil que el campo de una espira en
su eje, U08). **Generador:** una espira gira con frecuencia $f$ en un campo uniforme. En ambos casos se grafican el flujo
y la fem $\mathcal E=-d\Phi/dt$, calculada derivando numéricamente.

```{code-cell}
:tags: [hide-input]
def dibujar_faraday(situacion="imán que atraviesa la espira", v=1.0, a=1.0, f=1.0):
    if situacion.startswith("imán"):
        t = np.linspace(-6, 6, 1201)
        z = v * t
        Phi = a**2 / (2 * (a**2 + z**2) ** 1.5)
        etiqueta_x = "t (s); el imán pasa por la espira en t = 0"
    else:
        t = np.linspace(0, 3, 1201)
        Phi = np.pi * a**2 * np.cos(2 * np.pi * f * t)
        etiqueta_x = "t (s)"
    fem = -np.gradient(Phi, t)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8, 6.2), sharex=True)
    a1.plot(t, Phi, "C0", lw=2.5); a1.set_ylabel("flujo Φ (Wb)")
    a1.axhline(0, color="0.5", lw=0.8)
    a2.plot(t, fem, "C3", lw=2.5); a2.set_ylabel("fem = −dΦ/dt (V)")
    a2.axhline(0, color="0.5", lw=0.8); a2.set_xlabel(etiqueta_x)
    if situacion.startswith("imán"):
        a2.fill_between(t, fem, 0, where=fem > 0, color="C3", alpha=0.15)
        a2.fill_between(t, fem, 0, where=fem < 0, color="C0", alpha=0.15)
        area = np.sum(fem[:-1] * np.diff(t))
        a1.set_title(f"pico de la fem = {np.max(np.abs(fem)):.3f} V;  ∫ fem dt = {round(area, 4) + 0.0:.4f} (el flujo vuelve a cero)", fontsize=10)
    else:
        a1.set_title(f"fem máxima = ωBA = {2 * np.pi * f * np.pi * a**2:.2f} V (B = 1)", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_faraday()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_faraday, situacion=Dropdown(options=["imán que atraviesa la espira", "generador (espira que gira)"]),
         v=FloatSlider(min=0.2, max=4, step=0.2, value=1.0, description="v del imán"),
         a=FloatSlider(min=0.3, max=2, step=0.1, value=1.0, description="radio a"),
         f=FloatSlider(min=0.5, max=3, step=0.5, value=1.0, description="f (Hz)"));
```

**Para explorar:**

1. Imán: la fem tiene dos lóbulos de signo contrario (Lenz: la corriente se invierte cuando el imán pasa). El área de
   cada lóbulo es el cambio de flujo, y la suma total es cero porque el flujo empieza y termina en cero.
2. Duplica la velocidad: el pico de la fem se duplica, pero dura la mitad. El área de cada lóbulo **no cambia**.
3. Generador: la fem es máxima cuando el flujo es cero (la espira está paralela al campo) y es cero cuando el flujo es
   máximo. Están desfasados un cuarto de período: la derivada de un coseno es un seno.

## 4. Inductancia · 🟢 NÚCLEO

**Inductancia mutua.** Si la corriente $I_1$ de un circuito produce un flujo $\Phi_{21}$ por otro, $\Phi_{21}=MI_1$, con $M$ la inductancia
mutua (en henrios, $1$ H $=1$ Wb/A). Cuando $I_1$ cambia, en el segundo circuito aparece $\mathcal E_2=-M\frac{dI_1}{dt}$. Es el principio del
**transformador**: dos bobinas en un mismo núcleo, con $\frac{V_2}{V_1}=\frac{N_2}{N_1}$. (Un dato notable: $M_{12}=M_{21}$ siempre.)

**Autoinductancia.** Un circuito también atraviesa su propio flujo: $\Phi=LI$. Si la corriente cambia, aparece una fem que
se opone al cambio:

$$
\boxed{\ \mathcal E_L=-L\frac{dI}{dt}\ }
$$

Una bobina es "inercia eléctrica": se resiste a que la corriente cambie (como la masa a que cambie la velocidad). Para
un **solenoide** de $N$ vueltas, largo $\ell$ y área $A$: $B=\mu_0\frac N\ell I$, $\Phi_{\text{total}}=N\cdot BA$, así que

$$
L=\frac{\mu_0N^2A}{\ell}.
$$

Con $N=500$, $\ell=10$ cm y $A=2$ cm²: $L=0.63$ mH.

**Energía magnética.** Para subir la corriente de $0$ a $I$ hay que vencer la fem de la bobina: $dW=LI\,dI$, y

$$
\boxed{\ U_B=\frac12LI^2\ }
$$

Para el solenoide, $U_B=\frac12\frac{\mu_0N^2A}{\ell}\frac{B^2\ell^2}{\mu_0^2N^2}=\frac{B^2}{2\mu_0}(A\ell)$: densidad de energía $u_B=\frac{B^2}{2\mu_0}$, el análogo de $\frac{\varepsilon_0}{2}E^2$.

> 🔗 **Conexión con Oscilaciones y Ondas.** $\frac12LI^2=\frac12L\dot q^2$ es la energía **cinética** del circuito (con $L$ como masa y $\dot q$
> como velocidad), y $\frac{q^2}{2C}$ la potencial (U04). Juntos dan el oscilador LC de la [U10](u10-circuitos-rl-lc-rlc.ipynb) y de la
> [U01 de Oscilaciones](../oscilaciones/u01-osciladores-libres.ipynb).

## 5. Corrientes de Foucault · 🔵 PROFUNDIZACIÓN

En un bloque de metal (no un alambre) que se mueve en un campo no uniforme, o que está en un campo variable, la ley de
Faraday induce corrientes en remolino dentro del metal: las **corrientes de Foucault** (*eddy currents*). Por Lenz, frenan
el movimiento y calientan el metal. Aplicaciones: los **frenos magnéticos** de los trenes y de las montañas rusas (sin
contacto ni desgaste), las **estufas de inducción** (que calientan la olla directamente) y los detectores de metales.
Problema: en los núcleos de los transformadores desperdician energía; por eso se fabrican con láminas delgadas aisladas
entre sí, que cortan los remolinos. Un imán que cae por un tubo de cobre baja lentamente, a una velocidad terminal,
porque las corrientes inducidas en el tubo lo frenan: el experimento clásico de laboratorio.

## Ejercicios

**1 ★.** Una espira de $10\ \mathrm{cm}\times10\ \mathrm{cm}$ está perpendicular a un campo que baja de $0.8$ T a $0.2$ T en $0.05$ s. ¿Qué fem
promedio se induce?

<details>
<summary>Solución completa</summary>

$|\mathcal E|=\frac{\Delta B\cdot A}{\Delta t}=\frac{0.6\cdot0.01}{0.05}=0.12$ V.

</details>

**2 ★.** Una barra de $50$ cm se mueve a $4$ m/s perpendicular a un campo de $0.3$ T, sobre rieles unidos por $2$ Ω. Halla la fem,
la corriente y la fuerza que hay que hacer para mantener la velocidad.

<details>
<summary>Solución completa</summary>

$\mathcal E=vB\ell=0.6$ V; $I=0.3$ A; $F=I\ell B=0.045$ N. (Potencia $Fv=0.18$ W $=I^2R$ ✓.)

</details>

**3 ★ ⏭️** *(repite el Ejemplo 2).* ¿Con qué frecuencia debe girar una bobina de $50$ vueltas de $0.02$ m² en $0.4$ T para dar una fem
máxima de $170$ V?

<details>
<summary>Solución completa</summary>

$\omega=\frac{170}{50\cdot0.4\cdot0.02}=425$ rad/s, $f=67.6$ Hz.

</details>

**4 ★★.** Un alambre recto largo lleva $I(t)$ y junto a él, en el mismo plano, hay una espira rectangular de lados $a$
(paralelo al alambre) y $b$, cuyo lado cercano está a distancia $d$. (a) Halla el flujo. (b) Halla $M$. (c) Si $I$ crece, ¿en
qué sentido circula la corriente inducida?

<details>
<summary>Pista 1</summary>

$B=\frac{\mu_0I}{2\pi s}$ no es uniforme: integra franjas de ancho $ds$ y área $a\,ds$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\Phi=\int_d^{d+b}\frac{\mu_0I}{2\pi s}a\,ds=\frac{\mu_0Ia}{2\pi}\ln\frac{d+b}{d}$. (b) $M=\frac{\mu_0a}{2\pi}\ln\frac{d+b}{d}$. (c) La corriente inducida produce campo opuesto al del
alambre dentro de la espira, así que en el lado cercano al alambre circula **en sentido opuesto** a $I$ (y la espira es
repelida).

</details>

**5 ★★.** Una bobina de $L=50$ mH lleva una corriente que baja de $2$ A a $0$ en $1$ ms. ¿Qué fem aparece? ¿Cuánta energía tenía?

<details>
<summary>Solución completa</summary>

$|\mathcal E|=L\frac{\Delta I}{\Delta t}=100$ V; $U=\frac12LI^2=0.1$ J. Por eso al abrir un interruptor de un circuito con bobina salta una chispa (y
por eso los relés llevan un diodo en paralelo).

</details>

**6 ★★.** Un transformador de un cargador tiene $1100$ vueltas en el primario (conectado a $120$ V) y debe dar $5$ V. ¿Cuántas
vueltas tiene el secundario? Si el secundario entrega $2$ A, ¿qué corriente toma el primario (ideal)?

<details>
<summary>Solución completa</summary>

$N_2=1100\cdot\frac{5}{120}\approx46$ vueltas. Potencia igual: $I_1=\frac{5\cdot2}{120}=83$ mA.

</details>

**7 ★★★.** En la barra del ejercicio 2, ahora sin fuerza externa: la barra (masa $m$) parte con velocidad $v_0$. Escribe la
ecuación de movimiento, resuélvela y halla la distancia total que recorre. Comprueba que la energía disipada en $R$ es
la energía cinética inicial.

<details>
<summary>Pista 1</summary>

$m\dot v=-\frac{B^2\ell^2}{R}v$: es como el RC de la U06.

</details>

<details>
<summary>Solución completa</summary>

$v=v_0e^{-t/\tau}$ con $\tau=\frac{mR}{B^2\ell^2}$. Distancia $\int_0^\infty v\,dt=v_0\tau$. Energía disipada:
$\int_0^\infty\frac{(B\ell v)^2}{R}dt=\frac{B^2\ell^2v_0^2}{R}\frac\tau2=\frac12mv_0^2$ ✓.

</details>

**8 ★★★ ⏭️.** Halla la autoinductancia de un **toroide** de sección rectangular (radios $a<b$, altura $h$, $N$ vueltas).

<details>
<summary>Solución completa</summary>

$B=\frac{\mu_0NI}{2\pi s}$ adentro (U08). Flujo por una vuelta: $\int_a^b\frac{\mu_0NI}{2\pi s}h\,ds=\frac{\mu_0NIh}{2\pi}\ln\frac ba$. Por $N$ vueltas: $L=\frac{\mu_0N^2h}{2\pi}\ln\frac ba$.

</details>

## Errores comunes

- **"Hay fem porque hay flujo."** No: hay fem porque el flujo **cambia**. Un imán quieto dentro de una bobina no induce nada.
- **Lenz al revés.** La corriente inducida no se opone al **campo**, sino al **cambio** del flujo: si el flujo disminuye, el
  campo inducido va a favor del original.
- **Olvidar el factor $N$** de las vueltas (en la fem y en $L\propto N^2$).
- **Tratar la fem inducida como una diferencia de potencial.** El campo eléctrico inducido no es conservativo: dos
  voltímetros conectados a los mismos puntos por caminos distintos pueden marcar distinto.

## Quiz

```{quiz} U09 · Inducción
? Un imán quieto está dentro de una bobina conectada a un amperímetro. El amperímetro marca:
- [x] cero
- [ ] una corriente constante :: La fem depende de la **variación** del flujo.
- [ ] una corriente que oscila :: Nada cambia, nada se induce.
> $\mathcal E=-d\Phi/dt=0$.

? Una espira de $0.02$ m² está perpendicular a un campo que crece a razón de $3$ T/s. ¿Cuál es la magnitud de la fem, en V?
= 0.06
> $|\mathcal E|=A\,dB/dt$.

? El polo norte de un imán se **aleja** de una espira. La espira:
- [x] atrae al imán
- [ ] repele al imán :: Eso pasa cuando se acerca.
- [ ] no hace fuerza :: La corriente inducida sí interactúa con el imán.
> Lenz: se opone a que el flujo disminuya, tratando de retener el imán.

? Si se duplica el número de vueltas de un solenoide (con el mismo largo y área), su autoinductancia:
- [x] se multiplica por 4
- [ ] se duplica :: $N$ entra dos veces: en el campo y en el número de vueltas que atraviesa.
- [ ] no cambia :: $L=\mu_0N^2A/\ell$.
> $L\propto N^2$.

? Una bobina de $0.2$ H lleva $3$ A. ¿Cuánta energía guarda, en J?
= 0.9
> $\frac12LI^2$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Faraday</summary>

$\mathcal E=-N\frac{d\Phi_B}{dt}$, $\Phi_B=\iint\mathbf B\cdot d\mathbf a$. Cambia $B$, el área o el ángulo. Diferencial: $\nabla\times\mathbf E=-\partial_t\mathbf B$.

</details>

<details>
<summary>🃏 Lenz</summary>

La corriente inducida se opone al **cambio** de flujo (conservación de la energía): frena lo que se mueve.

</details>

<details>
<summary>🃏 Movimiento y generador</summary>

Barra: $\mathcal E=vB\ell$. Generador: $\mathcal E=NBA\omega\sin\omega t$.

</details>

<details>
<summary>🃏 Inductancia</summary>

$\Phi=LI$, $\mathcal E_L=-L\,dI/dt$; solenoide $L=\mu_0N^2A/\ell$; mutua $\mathcal E_2=-M\,dI_1/dt$; transformador $V_2/V_1=N_2/N_1$.

</details>

<details>
<summary>🃏 Energía magnética</summary>

$U_B=\frac12LI^2$; densidad $u_B=\frac{B^2}{2\mu_0}$.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: el capítulo de **campos electromagnéticos dependientes del tiempo** (ley de Faraday-Henry,
  inducción por movimiento, autoinducción e inducción mutua, energía del campo magnético).
- **Marsden-Tromba**: en la sección del **teorema de Stokes**, la ley de Faraday como aplicación física.
- Lecturas estándar que no tienes: Purcell, el capítulo de inducción electromagnética; Griffiths, las secciones
  sobre fuerza electromotriz, ley de Faraday e inductancia.
