# U06 · Corriente, resistencia y circuitos DC

**Tiempo estimado:** 3 h · **Prerrequisitos:** el potencial de la [U03](u03-potencial.ipynb), los condensadores de la
[U04](u04-conductores-capacitancia.ipynb), sistemas lineales ([mini-repaso](../modulo0/repasos/sistemas-valores-propios.ipynb)) y
la introducción a EDO de la [U3B de Integral](../integral/u3b-arco-masa-trabajo-edo.ipynb).
**Al terminar podrás:** relacionar corriente, densidad de corriente y velocidad de arrastre; usar la ley de Ohm y
la resistividad; resolver circuitos con las reglas de Kirchhoff; y describir la carga y descarga de un
condensador con su constante de tiempo $\tau=RC$.

## La idea · Esencial

Hasta aquí todo estaba quieto (electrostática). Si se conectan los extremos de un alambre a una batería, dentro
del metal **sí hay campo** (ya no está en equilibrio) y los electrones de conducción se ponen en marcha. Pero no
se aceleran sin límite: chocan todo el tiempo con los iones de la red y avanzan con una **velocidad de arrastre**
pequeñísima, unos décimos de milímetro por segundo. Es como una bola que cae en un tarro de miel: la fricción
hace que la velocidad sea proporcional a la fuerza. De ahí sale la **ley de Ohm**, $V=IR$.

Los circuitos son la parte "de ingeniería" del curso, pero la física es la de siempre: **conservación de la
carga** (lo que entra a un nodo sale) y **conservación de la energía** (el potencial vuelve a su valor al dar
una vuelta completa). Esas dos leyes son las **reglas de Kirchhoff**. Y cuando hay un condensador, el circuito
tiene memoria: aparece una ecuación diferencial y una escala de tiempo, $\tau=RC$.

## 1. Corriente y densidad de corriente · Esencial

La **corriente** es la carga que atraviesa una sección por unidad de tiempo: $I=\frac{dQ}{dt}$, en amperios
($1$ A $=1$ C/s). La **densidad de corriente** $\mathbf J$ es corriente por unidad de área, $I=\iint\mathbf J\cdot d\mathbf a$ (un flujo, como
en el [kit K1](kit1-flujo.ipynb)). Si hay $n$ portadores por m³, de carga $q$, con velocidad de arrastre $\mathbf v_d$:

$$
\mathbf J=nq\,\mathbf v_d,\qquad I=nqv_dA.
$$

### Ejemplo 1 (qué tan lento van los electrones)

Un cable de cobre de $1$ mm² lleva $1$ A. El cobre tiene $n\approx8.5\times10^{28}$ electrones libres por m³:
$v_d=\frac{I}{neA}=\frac{1}{8.5\times10^{28}\cdot1.6\times10^{-19}\cdot10^{-6}}\approx7\times10^{-5}$ m/s, ¡unos $0.25$ m por hora! La luz se prende de inmediato
porque lo que viaja rápido es la **señal** (el campo dentro del cable), no los electrones.

## 2. Ley de Ohm y resistividad · Esencial

En la mayoría de los metales, la densidad de corriente es proporcional al campo (**ley de Ohm microscópica**):

$$
\mathbf J=\sigma\mathbf E=\frac{\mathbf E}{\rho},
$$

con $\sigma$ la **conductividad** y $\rho=1/\sigma$ la **resistividad** (en Ω·m; no confundir con la densidad de carga). Para un
alambre de largo $L$ y sección $A$: $E=V/L$ e $I=JA$, así que

$$
\boxed{\ V=IR,\qquad R=\frac{\rho L}{A}\ }
$$

| Material | $\rho$ (Ω·m, 20 °C) |
|---|---|
| plata | $1.6\times10^{-8}$ |
| cobre | $1.7\times10^{-8}$ |
| aluminio | $2.8\times10^{-8}$ |
| nicromo | $1.1\times10^{-6}$ |
| silicio puro | $\sim2\times10^{3}$ |
| vidrio | $10^{10}$-$10^{14}$ |

La resistividad de los metales crece con la temperatura (más vibraciones de la red, más choques):
$\rho\approx\rho_0[1+\alpha(T-T_0)]$, con $\alpha\approx0.004\ \mathrm K^{-1}$ para el cobre.

**Potencia.** Al bajar una diferencia de potencial $V$, cada carga pierde energía $qV$: la potencia entregada al
elemento es $P=IV$. En una resistencia se convierte en calor (**efecto Joule**): $P=I^2R=\frac{V^2}{R}$.

### Ejemplo 2

Un bombillo incandescente de $60$ W para $120$ V tiene, encendido, $R=\frac{V^2}{P}=240$ Ω y lleva $I=0.5$ A. (En frío, su
filamento de tungsteno tiene más o menos la décima parte: por eso los bombillos se funden casi siempre al
prenderlos.)

> **En el laboratorio, práctica 4 (caracterización de elementos).** La resistencia de 690 Ω dio una recta I-V casi perfecta,
> $R=(682\pm9)$ Ω con $R^2=0.99994$: es óhmica. El bombillo no lo es: pasó de ≈ 3.6 Ω en frío a ≈ 32.6 Ω a 6.5 V, porque el
> filamento llega a unos 1900 K y la resistividad crece con la temperatura. El diodo siguió la ecuación de Shockley en directa
> y bloqueó en inversa. La ley de Ohm es una propiedad de algunos materiales, no de todos los elementos. Con el diodo en
> inversa se midió también la resistencia interna del voltímetro, $R_V=(10.6\pm0.2)$ MΩ; el ejercicio 10 muestra por qué
> tiene que ser tan grande.

## 3. Fem, resistencia interna y Kirchhoff · Esencial

Una **batería** mantiene una diferencia de potencial gracias a reacciones químicas: su **fuerza electromotriz**
$\mathcal E$ es el trabajo por unidad de carga que hace al subir las cargas "cuesta arriba". Una batería real tiene una
**resistencia interna** $r$: entre sus bornes hay $V=\mathcal E-Ir$, que baja cuando se le pide más corriente.

**Reglas de Kirchhoff:**

1. **Nodos** (conservación de carga): $\sum I_{\text{entran}}=\sum I_{\text{salen}}$.
2. **Mallas** (conservación de energía): $\sum\Delta V=0$ al recorrer cualquier camino cerrado. Al cruzar una
   resistencia **a favor** de la corriente supuesta, $\Delta V=-IR$; al cruzar una fem de $-$ a $+$, $\Delta V=+\mathcal E$.

**Serie** (misma corriente): $R_{\text{eq}}=R_1+R_2+\cdots$. **Paralelo** (mismo voltaje): $\frac1{R_{\text{eq}}}=\frac1{R_1}+\frac1{R_2}+\cdots$.

### Ejemplo 3 (dos mallas)

Una batería de $12$ V con una resistencia $R_1=2$ Ω en serie alimenta dos ramas en paralelo: $R_2=3$ Ω y $R_3=6$ Ω
en serie con una batería de $6$ V que apunta en el mismo sentido que la de 12 V. Incógnitas: $I_1$ (por $R_1$), $I_2$
(por $R_2$, hacia abajo), $I_3$ (por $R_3$, hacia abajo).

- Nodo: $I_1=I_2+I_3$.
- Malla izquierda: $12-2I_1-3I_2=0$.
- Malla exterior: $12-2I_1-6I_3+6=0$.

Es un sistema lineal $3\times3$. Sustituyendo: $I_1=3.5$ A, $I_2=\frac53\approx1.67$ A, $I_3=\frac{11}6\approx1.83$ A. Si una corriente sale negativa,
solo quiere decir que va en el sentido contrario al supuesto.

> **Conexión con Álgebra Lineal.** Kirchhoff siempre lleva a un sistema $A\mathbf I=\mathbf b$. Con muchas mallas, se resuelve
> con eliminación gaussiana o con `np.linalg.solve` (ejercicio 9). La matriz es simétrica y definida positiva
> si se usan corrientes de malla: es la misma estructura que aparece en los modos normales de
> [Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb).

> **En el laboratorio, prácticas 6 y 7.** En la práctica 6, las curvas V-I de las combinaciones en serie y mixta salieron un 6-8 %
> por encima de lo que daba el óhmetro. El voltaje se leía en la fuente, así que incluía la caída en el amperímetro, cuya
> resistencia interna en la escala de 2 mA era $(1.21\pm0.18)$ kΩ: un amperímetro real no tiene $R=0$ (ejercicio 11). En la
> práctica 7, el puente de hilo midió resistencias de 142 Ω a 8 kΩ con la condición de equilibrio $R_1/R_2=L_3/L_4$, que sale de
> Kirchhoff cuando no pasa corriente por el galvanómetro (el ejercicio 9 resuelve un puente así). El error es mínimo cuando
> el equilibrio cae en el centro del hilo.

## 4. El circuito RC · Esencial

Una batería $\mathcal E$, una resistencia $R$ y un condensador $C$ descargado, en serie; se cierra el interruptor en
$t=0$. La malla da $\mathcal E-IR-\frac qC=0$, con $I=\frac{dq}{dt}$:

$$
R\frac{dq}{dt}+\frac qC=\mathcal E.
$$

Es una EDO lineal de primer orden (separable). Con $q(0)=0$:

$$
\boxed{\ q(t)=C\mathcal E\left(1-e^{-t/\tau}\right),\qquad I(t)=\frac{\mathcal E}{R}e^{-t/\tau},\qquad\tau=RC\ }
$$

Al principio el condensador descargado se comporta como un **cable** (toda la fem cae en $R$); al final, como un
**circuito abierto** ($I=0$). En la **descarga** (sin batería, $q(0)=Q_0$): $q=Q_0e^{-t/\tau}$.

**Qué significa $\tau$:** en $t=\tau$ el condensador tiene el $63\ \%$ de su carga final ($1-e^{-1}$); en $5\tau$, el $99.3\ \%$. La
**vida media** (mitad) es $\tau\ln2\approx0.69\tau$. Con $R=10$ kΩ y $C=100\ \mu$F: $\tau=1$ s.

> **Conexión con Cálculo Integral.** La ecuación del RC se resuelve separando variables,
> $\int\frac{dq}{C\mathcal E-q}=\int\frac{dt}{RC}$, como en la introducción a EDO de la [U3B de Integral](../integral/u3b-arco-masa-trabajo-edo.ipynb).
> La energía disipada en la resistencia, $\int_0^\infty I^2R\,dt$, es una integral impropia
> ([U2C](../integral/u2c-fracciones-impropias.ipynb)) que vale exactamente $\frac12C\mathcal E^2$ (ejercicio 7).

## Simulación: carga y descarga de un condensador

Escoge $R$, $C$, la fem y si el condensador se carga (desde cero) o se descarga (desde $C\mathcal E$). Las curvas
continuas son las fórmulas; los puntos son una integración numérica paso a paso de la EDO (método de Euler),
para que veas que la fórmula y la ecuación dicen lo mismo.

```{code-cell}
:tags: [hide-input]
def dibujar_rc(R_k=10.0, C_u=100.0, fem=9.0, proceso="carga"):
    R, C = R_k * 1e3, C_u * 1e-6
    tau = R * C
    t = np.linspace(0, 6 * tau, 600)
    if proceso == "carga":
        q = C * fem * (1 - np.exp(-t / tau)); I = fem / R * np.exp(-t / tau)
    else:
        q = C * fem * np.exp(-t / tau); I = -fem / R * np.exp(-t / tau)
    # Euler con 40 pasos
    te = np.linspace(0, 6 * tau, 41); dt = te[1] - te[0]
    qe = np.zeros_like(te); qe[0] = 0 if proceso == "carga" else C * fem
    for k in range(40):
        fuente = fem if proceso == "carga" else 0.0
        qe[k + 1] = qe[k] + dt * (fuente - qe[k] / C) / R
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4))
    a1.plot(t, q / C, "C0", lw=2.5, label="V_C = q/C (fórmula)")
    a1.plot(te, qe / C, "o", color="C1", ms=4, label="Euler, 40 pasos")
    a1.axvline(tau, color="0.5", ls="--"); a1.text(tau, 0.05 * fem, "  t = τ", color="0.3")
    a1.axhline(fem * (1 - np.exp(-1)) if proceso == "carga" else fem * np.exp(-1), color="0.7", ls=":")
    a1.set_xlabel("t (s)"); a1.set_ylabel("voltaje del condensador (V)"); a1.set_ylim(0, 1.05 * fem)
    a1.set_title(f"τ = RC = {tau:.3g} s", fontsize=10); a1.legend(fontsize=8)
    a2.plot(t, I * 1e3, "C3", lw=2.5)
    a2.axvline(tau, color="0.5", ls="--"); a2.axhline(0, color="0.5", lw=0.8)
    a2.set_xlabel("t (s)"); a2.set_ylabel("corriente (mA)")
    a2.set_title(f"I(0) = {fem / R * 1e3:.3g} mA; energía en C al final: {0.5 * C * fem**2 * (proceso == 'carga') * 1e3:.3g} mJ", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_rc()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_rc, R_k=FloatSlider(min=1, max=100, step=1, value=10, description="R (kΩ)"),
         C_u=FloatSlider(min=10, max=1000, step=10, value=100, description="C (μF)"),
         fem=FloatSlider(min=1, max=12, step=0.5, value=9, description="fem (V)"),
         proceso=Dropdown(options=["carga", "descarga"]));
```

**Para explorar:**

1. Duplica $R$ o duplica $C$: el eje de tiempo se estira al doble, pero la forma de la curva es la misma. Solo
   importa $\tau=RC$.
2. En $t=\tau$ la línea punteada marca el $63\ \%$ (carga) o el $37\ \%$ (descarga).
3. Euler con 40 pasos ($\Delta t=0.15\tau$) ya es bastante bueno. Es el mismo método numérico que se usa en Oscilaciones
   para ecuaciones que no tienen fórmula cerrada.

> **En el laboratorio, prácticas 5 y 10.** En la práctica 5 se grabó el multímetro mientras un condensador de 1 mF nominal se
> cargaba y descargaba con 10 V, y se linealizó con $\ln V$ contra $t$. Las dos rectas dieron un $\tau$ un 7.7 % mayor que el
> teórico, **en el mismo sentido**: no es ruido, es que la capacitancia real era ≈ 1.08 mF, dentro de la tolerancia. En la
> práctica 10, con osciloscopio y onda cuadrada, se midió $t_{1/2}=\tau\ln2$ en microsegundos. Sin resistencia externa salió que el
> generador tiene ≈ 50.5 Ω internos, que quedan **en serie**, y con resistencias externas $\tau=(R+R_{\text{int}})C$ se cumplió
> con un error promedio del 3.5 %. Esos 50 Ω vuelven a aparecer en el RLC de la [U10](u10-circuitos-rl-lc-rlc.ipynb).

## 5. Ecuación de continuidad · Para profundizar

La conservación de la carga, en forma local: si sale corriente de una región, la carga de adentro disminuye.

$$
\oint_S\mathbf J\cdot d\mathbf a=-\frac{dQ_{\text{enc}}}{dt}\quad\Longleftrightarrow\quad\nabla\cdot\mathbf J+\frac{\partial\rho}{\partial t}=0.
$$

(La equivalencia es el teorema de la divergencia, [kit K2](kit2-divergencia.ipynb); el paso a la regla de los nodos es el ejercicio 7 de la
[U10 de Vectorial](../vectorial/u10-stokes-gauss.ipynb).) En corriente **estacionaria**, $\partial\rho/\partial t=0$ y
$\nabla\cdot\mathbf J=0$: la regla de los nodos de Kirchhoff es esta ecuación aplicada a un nodo. Esta misma ecuación es la
que obligará a Maxwell a agregar la corriente de desplazamiento (U12).

**Modelo de Drude** (la ley de Ohm desde adentro). Un electrón se acelera con $e E/m$ durante un tiempo medio $\tau_c$
entre choques; después del choque "olvida" su velocidad. En promedio, $v_d=\frac{eE\tau_c}{m}$, así que
$J=nev_d=\frac{ne^2\tau_c}{m}E$ y $\sigma=\frac{ne^2\tau_c}{m}$. Para el cobre sale $\tau_c\approx2.5\times10^{-14}$ s.

## Ejercicios

**1 ★.** ¿Qué resistencia tienen $100$ m de alambre de cobre de $1$ mm de diámetro?

<details>
<summary>Solución completa</summary>

$A=\pi(0.5\times10^{-3})^2=7.85\times10^{-7}$ m²; $R=\frac{1.7\times10^{-8}\cdot100}{7.85\times10^{-7}}=2.2$ Ω.

</details>

**2 ★.** Tres resistencias de $6$ Ω: ¿cuál es la resistencia equivalente en serie, en paralelo, y con dos en
paralelo y la tercera en serie con ellas?

<details>
<summary>Solución completa</summary>

Serie $18$ Ω; paralelo $2$ Ω; mixta $3+6=9$ Ω.

</details>

**3 ★.** Una batería de $\mathcal E=9$ V y $r=1$ Ω alimenta una resistencia de $8$ Ω. Halla la corriente, el voltaje en
bornes y la potencia en la resistencia.

<details>
<summary>Solución completa</summary>

$I=\frac{9}{9}=1$ A; $V=9-1=8$ V; $P=I^2R=8$ W.

</details>

**4 ★★.** Demuestra que una batería de resistencia interna $r$ entrega la **máxima potencia** a una resistencia
externa cuando $R=r$. ¿Qué eficiencia tiene en ese caso?

<details>
<summary>Pista 1</summary>

$P(R)=\frac{\mathcal E^2R}{(R+r)^2}$; deriva respecto a $R$ (U de optimización de Cálculo Diferencial).

</details>

<details>
<summary>Solución completa</summary>

$P'(R)=\mathcal E^2\frac{(R+r)-2R}{(R+r)^3}=0\Rightarrow R=r$, con $P_{\max}=\frac{\mathcal E^2}{4r}$. La eficiencia es $\frac{R}{R+r}=50\ \%$: la mitad se
calienta dentro de la batería. Por eso en la red eléctrica **no** se busca máxima potencia sino alta
eficiencia ($R\gg r$).

</details>

**5 ★★ · opcional** *(repite el Ejemplo 3).* En el Ejemplo 3, cambia la batería de $6$ V por una de $6$ V **invertida**.
Halla las tres corrientes. ¿Qué hace ahora la batería de 6 V: entrega o recibe energía?

<details>
<summary>Solución completa</summary>

La malla exterior queda $12-2I_1-6I_3-6=0$. Con $I_1=I_2+I_3$ y $12-2I_1-3I_2=0$: $I_1=2.5$ A, $I_2=\frac73\approx2.33$ A,
$I_3=\frac16\approx0.17$ A. La corriente atraviesa la batería de 6 V de $+$ a $-$: la batería **recibe** energía
($6\cdot\frac16=1$ W), es decir, la de 12 V la está cargando.

</details>

**6 ★★.** Un condensador de $470\ \mu$F cargado a $12$ V se descarga por una resistencia de $2.2$ kΩ. ¿Cuánto tarda en
bajar a $3$ V? ¿Qué corriente hay en ese instante?

<details>
<summary>Solución completa</summary>

$\tau=1.034$ s. $3=12e^{-t/\tau}\Rightarrow t=\tau\ln4=1.43$ s. $I=\frac{3}{2200}=1.36$ mA.

</details>

**7 ★★★.** Al cargar un condensador desde cero con una batería $\mathcal E$ a través de $R$: (a) ¿cuánta energía entrega la
batería? (b) ¿Cuánta se disipa en $R$? (c) ¿Depende el resultado de $R$?

<details>
<summary>Pista 1</summary>

La batería entrega $\mathcal E\cdot Q_{\text{final}}$. La resistencia disipa $\int_0^\infty I^2R\,dt$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\mathcal E\cdot C\mathcal E=C\mathcal E^2$. (b) $\int_0^\infty\frac{\mathcal E^2}{R}e^{-2t/RC}dt=\frac{\mathcal E^2}{R}\cdot\frac{RC}{2}=\frac12C\mathcal E^2$. (c) No: **siempre** se pierde la mitad,
sea cual sea $R$. Con $R$ pequeña se pierde rápido; con $R$ grande, despacio. (Compara con el ejercicio 5 de la U04.)

</details>

**8 ★★.** Un alambre de cobre de $2$ mm de diámetro lleva $10$ A. Halla $J$, el campo eléctrico dentro del
alambre y la velocidad de arrastre.

<details>
<summary>Solución completa</summary>

$A=3.14\times10^{-6}$ m²; $J=3.2\times10^6$ A/m²; $E=\rho J=0.054$ V/m; $v_d=\frac{J}{ne}=2.3\times10^{-4}$ m/s.

</details>

**9 ★★★ (Python).** Un **puente de Wheatstone**: una batería de $10$ V entre los nodos $A$ y $D$; $R_1=100$ Ω de $A$ a $B$,
$R_2=200$ Ω de $A$ a $C$, $R_3=300$ Ω de $B$ a $D$, $R_4=400$ Ω de $C$ a $D$, y un galvanómetro de $R_g=50$ Ω entre $B$ y $C$.
Halla la corriente por el galvanómetro con `np.linalg.solve`. ¿Qué valor de $R_4$ la anula?

<details>
<summary>Pista 1</summary>

Usa los potenciales de los nodos como incógnitas: $V_A=10$, $V_D=0$, y para $B$ y $C$ la regla de los nodos con
$I=\frac{\Delta V}{R}$ ("análisis nodal").

</details>

<details>
<summary>Solución completa</summary>

Nodo $B$: $\frac{10-V_B}{100}=\frac{V_B}{300}+\frac{V_B-V_C}{50}$. Nodo $C$: $\frac{10-V_C}{200}+\frac{V_B-V_C}{50}=\frac{V_C}{400}$. La celda de abajo da
$V_B=7.26$ V, $V_C=7.10$ V e $I_g\approx3.2$ mA de $B$ a $C$. El puente se equilibra ($I_g=0$) cuando $\frac{R_1}{R_3}=\frac{R_2}{R_4}$, es decir, $R_4=600$ Ω.

</details>

```{code-cell}
:tags: [hide-input]
# Ejercicio 9: análisis nodal del puente de Wheatstone
def puente(R1=100, R2=200, R3=300, R4=400, Rg=50, fem=10):
    A = np.array([[1/R1 + 1/R3 + 1/Rg, -1/Rg],
                  [-1/Rg, 1/R2 + 1/R4 + 1/Rg]])
    b = np.array([fem / R1, fem / R2])
    VB, VC = np.linalg.solve(A, b)
    return VB, VC, (VB - VC) / Rg

VB, VC, Ig = puente()
print(f"V_B = {VB:.3f} V,  V_C = {VC:.3f} V,  I_g (de B a C) = {Ig*1e3:.3f} mA")
R4s = np.linspace(100, 1200, 300)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.plot(R4s, [puente(R4=r)[2] * 1e3 for r in R4s], lw=2)
ax.axhline(0, color="0.5", lw=0.8); ax.axvline(600, color="C3", ls="--", label="R₄ = R₂R₃/R₁ = 600 Ω")
ax.set_xlabel("R₄ (Ω)"); ax.set_ylabel("I_g (mA)"); ax.legend(); ax.set_title("corriente por el galvanómetro", fontsize=10)
plt.show()
```

**10 ★ (práctica 4).** Para medir una resistencia $R$ se pone el voltímetro en paralelo con ella y se divide su lectura por la
corriente total que entra al par. ¿Qué $R_V$ hace falta para medir $R=10$ kΩ con menos del 1 % de error? ¿Cuánto error comete
el voltímetro de la práctica ($R_V=10.6$ MΩ)?

<details>
<summary>Solución completa</summary>

Se mide el paralelo $\frac{RR_V}{R+R_V}$, que es menor que $R$ en la fracción $\frac{R}{R+R_V}$. Pedir $\frac{R}{R+R_V}<0.01$ da $R_V>99R=990$ kΩ.
Con $10.6$ MΩ el error es $\frac{10}{10\,010.6}\approx0.09\ \%$: despreciable, por eso el voltímetro casi no afectó la práctica 4.

</details>

**11 ★★ (práctica 6).** En la práctica 6 el voltaje se leía en la fuente y la corriente con un amperímetro en serie, así que lo que se
medía era $\frac VI=R+R_A$. (a) Con $R_A=1.2$ kΩ, ¿qué error introduce en un circuito de unos 15 kΩ? (b) En paralelo el error casi
no se notó. ¿Por qué puede ser?

<details>
<summary>Solución completa</summary>

(a) $\frac{1.2}{15}=8\ \%$, justo en el rango del 6-8 % que se observó.
(b) El informe no lo dice. La explicación más probable: en paralelo la resistencia equivalente es menor y la corriente mayor,
así que el amperímetro trabaja en una escala más alta, y en esas escalas su resistencia interna es mucho menor que 1.2 kΩ.
Lección general: la conexión correcta de un medidor depende de qué tan grande es lo que mides comparado con su resistencia
interna.

</details>

**12 ★★ (práctica 1).** Trata el electroscopio como un condensador de unos $10$ pF que se descarga por la resistencia del camino.
Con tiempos de descarga de ≈ 1900 s por el aire y ≈ 480 s por la cinta de 5 cm, estima el orden de magnitud de cada
resistencia.

<details>
<summary>Solución completa</summary>

Si el tiempo medido es del orden de $\tau=RC$: aire, $R\approx\frac{1900}{10^{-11}}\approx2\times10^{14}$ Ω; cinta, $\approx5\times10^{13}$ Ω. Si lo
que se midió fueron unas pocas $\tau$, $R$ cambia en un factor de pocos, no en órdenes de magnitud. Son resistencias de
cientos de teraohmios: por eso la carga estática dura minutos.

</details>

## Errores comunes

- **Pensar que la corriente "se gasta"** en una resistencia. Lo que se gasta es energía potencial; la corriente que
  entra es la que sale.
- **Signos en Kirchhoff.** Escoge el sentido de cada corriente, recorre la malla y aplica la regla de signos sin
  cambiarla a mitad de camino. Una corriente negativa no es un error.
- **Confundir fem con voltaje en bornes.** $V=\mathcal E-Ir$ cuando la batería entrega corriente.
- **Creer que el condensador "se llena" en $t=\tau$.** En $\tau$ tiene el $63\ \%$; nunca llega al 100 % (en la práctica, en $5\tau$).

## Quiz

```{quiz} U06 · Corriente y circuitos DC
? Si se duplica el largo de un alambre y también su diámetro, su resistencia:
- [x] se reduce a la mitad
- [ ] se duplica :: El área crece con el diámetro al cuadrado.
- [ ] no cambia :: $R=\rho L/A$: $L\times2$, $A\times4$.
> $R\to\frac{2}{4}R$.

? Una resistencia de $10$ Ω lleva $2$ A. ¿Cuánta potencia disipa, en W?
= 40
> $P=I^2R$.

? Dos resistencias de $4$ Ω y $12$ Ω en paralelo. ¿Cuál es la resistencia equivalente, en Ω?
= 3
> $\frac{4\cdot12}{16}$.

? Justo después de cerrar el interruptor de un RC con el condensador descargado, el condensador se comporta como:
- [x] un cable (cortocircuito)
- [ ] un circuito abierto :: Eso es al final, cuando ya está cargado.
- [ ] una resistencia igual a $R$ :: Un condensador no tiene resistencia.
> Con $q=0$, el voltaje en $C$ es cero: toda la fem cae en $R$.

? En un RC con $R=1$ MΩ y $C=2\ \mu$F, ¿cuánto vale $\tau$, en segundos?
= 2
> $\tau=RC=10^6\cdot2\times10^{-6}$.

? La regla de los nodos de Kirchhoff expresa la conservación de:
- [x] la carga
- [ ] la energía :: Esa es la de las mallas.
- [ ] el momento :: No aparece en circuitos.
> Lo que entra a un nodo sale de él.
```

## Tarjetas de repaso

<details>
<summary>Corriente</summary>

$I=dQ/dt$; $\mathbf J=nq\mathbf v_d$; $I=\iint\mathbf J\cdot d\mathbf a$. Los electrones van a fracciones de mm/s.

</details>

<details>
<summary>Ohm</summary>

$\mathbf J=\sigma\mathbf E$; $V=IR$, $R=\rho L/A$; $P=IV=I^2R=V^2/R$.

</details>

<details>
<summary>Kirchhoff</summary>

Nodos: $\sum I=0$ (carga). Mallas: $\sum\Delta V=0$ (energía). Serie $R_1+R_2$; paralelo $\frac{R_1R_2}{R_1+R_2}$. Batería: $V=\mathcal E-Ir$.

</details>

<details>
<summary>RC</summary>

Carga $q=C\mathcal E(1-e^{-t/RC})$; descarga $q=Q_0e^{-t/RC}$; $I=\frac{\mathcal E}{R}e^{-t/RC}$. $\tau$: 63 %; $5\tau$: 99 %.

</details>

<details>
<summary>Continuidad</summary>

$\nabla\cdot\mathbf J+\partial_t\rho=0$. Al cargar un condensador, la resistencia disipa siempre $\frac12C\mathcal E^2$.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: el capítulo de **corriente eléctrica** (conductividad, ley de Ohm, potencia, circuitos y
  reglas de Kirchhoff).
- **Stewart** (*Cálculo de una variable*): en las **ecuaciones diferenciales**, los modelos de crecimiento y
  decaimiento exponencial y las ecuaciones lineales de primer orden (con circuitos como aplicación).
- Otras lecturas estándar: Purcell, el capítulo de corrientes eléctricas; Griffiths, la sección sobre la
  ley de Ohm y la fem.
