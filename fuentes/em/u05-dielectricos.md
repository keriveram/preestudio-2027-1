# U05 · Dieléctricos

**Tiempo estimado:** 2 h · **Prerrequisitos:** el dipolo de la [U01](u01-coulomb-campo.ipynb), la ley de Gauss de la
[U02](u02-gauss.ipynb) y los condensadores de la [U04](u04-conductores-capacitancia.ipynb).
**Al terminar podrás:** explicar qué es la polarización de un material aislante, usar la constante dieléctrica
para calcular capacitancias y campos en medios, y aplicar la ley de Gauss para $\mathbf D$ con cargas libres.

## La idea · 🟢 NÚCLEO

En un **aislante** (vidrio, plástico, aceite, agua pura) las cargas no pueden viajar por el material, pero sí
pueden **desplazarse un poquito** dentro de cada molécula. En un campo externo, cada átomo se estira un poco
(dipolo **inducido**) o las moléculas que ya son dipolos, como el agua, **se alinean** parcialmente. El material
se llena de pequeños dipolos, todos apuntando más o menos en la dirección de $\mathbf E$.

¿Qué efecto tiene eso? Los dipolos producen su propio campo, que **se opone** al externo dentro del material.
Resultado: el campo adentro queda reducido por un factor $\kappa\ge1$, la **constante dieléctrica**. Y si el material
está entre las placas de un condensador, la capacitancia **aumenta** por el mismo factor:

$$
\boxed{\ C=\kappa\,C_0\ }
$$

Por eso todos los condensadores reales tienen un dieléctrico adentro: más capacitancia en menos espacio, y además
el dieléctrico aguanta campos más fuertes que el aire antes de "romperse".

## 1. Polarización · 🟢 NÚCLEO

La **polarización** $\mathbf P$ es el momento dipolar por unidad de volumen (unidades: C/m²). En la mayoría de los
materiales, con campos no muy grandes, es proporcional al campo (**dieléctrico lineal**):

$$
\mathbf P=\varepsilon_0\chi_e\,\mathbf E,\qquad\kappa=1+\chi_e,
$$

con $\chi_e$ la **susceptibilidad eléctrica**. ¿Cómo reduce el campo? Piensa en una placa de dieléctrico entre las
placas de un condensador. Adentro, la cabeza positiva de cada dipolo queda junto a la cola negativa del
siguiente, y se cancelan. **Solo sobreviven las capas de las caras**: una capa negativa junto a la placa
positiva y una positiva junto a la negativa. Son **cargas ligadas**, de densidad $\sigma_b=P$, y su campo se opone al
de las cargas libres de las placas.

| Material | $\kappa$ | Rigidez dieléctrica (MV/m) |
|---|---|---|
| vacío | 1 (exacto) | — |
| aire seco | 1.0006 | 3 |
| polietileno | 2.3 | 50 |
| papel | 3.5 | 15 |
| vidrio | 5-10 | 10 |
| agua (20 °C) | 80 | — |
| titanato de bario | ~1200 | 8 |

La **rigidez dieléctrica** es el campo máximo antes de que el material se ionice y conduzca (una chispa). El agua
tiene $\kappa$ enorme porque sus moléculas son dipolos permanentes que se orientan; por eso disuelve tan bien la sal:
la fuerza entre $\mathrm{Na^+}$ y $\mathrm{Cl^-}$ dentro del agua es 80 veces menor.

## 2. Dieléctricos en condensadores · 🟢 NÚCLEO

Hay que distinguir dos casos, igual que en la U04:

- **Desconectado ($Q$ fijo).** Al meter el dieléctrico, $E$ y $\Delta V$ bajan en un factor $\kappa$; $C=Q/\Delta V$ sube en $\kappa$; la
  energía $\frac{Q^2}{2C}$ **baja** en $\kappa$ (el condensador "chupa" el dieléctrico hacia adentro: hace trabajo sobre él).
- **Conectado ($\Delta V$ fijo).** $E=\Delta V/d$ no cambia; la batería pone más carga, $Q\to\kappa Q$; la energía $\frac12C\Delta V^2$
  **sube** en $\kappa$.

### Ejemplo 1

Un condensador de placas de $100$ pF se carga a $50$ V y se desconecta. Se llena con vidrio de $\kappa=5$. Ahora:
$C=500$ pF, $Q=5$ nC (no cambia), $\Delta V=10$ V, $U$ pasa de $125$ nJ a $25$ nJ.

### Ejemplo 2 (dieléctrico que llena solo una parte)

Placas de área $A$ separadas $d$, con una lámina de espesor $t$ y constante $\kappa$ pegada a una placa. Es como dos
condensadores **en serie** (el de la lámina y el de aire, con la misma carga):

$$
\frac1C=\frac{t}{\kappa\varepsilon_0A}+\frac{d-t}{\varepsilon_0A}\quad\Longrightarrow\quad C=\frac{\varepsilon_0A}{d-t+t/\kappa}.
$$

Con $t=d$: $C=\kappa\varepsilon_0A/d$ ✓. Con $\kappa\to\infty$ (como un metal): $C=\frac{\varepsilon_0A}{d-t}$, como si las placas se acercaran $t$.
Si en cambio el dieléctrico llena una fracción del **área** (franja de lado a lado), es un **paralelo**.

> 🧪 **Esto lo mediste en el Lab 12 (dieléctricos).** Con papel, acrílico y vidrio entre las placas la capacitancia subió, en
> el orden vidrio > acrílico > papel, como pide $C=\kappa C_0$. Pero las $\kappa$ que calculaste salieron **menores** que las de
> tabla. La razón más probable: entre la lámina y las placas quedaban capas de aire, y aire más dieléctrico son dos
> condensadores en serie. El ejercicio 9 calcula cuánto baja la $\kappa$ aparente.

## 3. El campo D y la ley de Gauss en medios · 🟢 NÚCLEO

La ley de Gauss sigue siendo $\oint\mathbf E\cdot d\mathbf a=Q_{\text{enc}}/\varepsilon_0$, pero ahora $Q_{\text{enc}}$ incluye las cargas ligadas, que no se
conocen de antemano. El truco es definir el **desplazamiento eléctrico**

$$
\mathbf D=\varepsilon_0\mathbf E+\mathbf P,\qquad\boxed{\ \oint_S\mathbf D\cdot d\mathbf a=Q_{\text{libre, enc}}\ }\qquad\nabla\cdot\mathbf D=\rho_{\text{libre}},
$$

que **solo ve las cargas libres** (las que uno pone). En un medio lineal, $\mathbf D=\varepsilon\mathbf E$ con
$\varepsilon=\kappa\varepsilon_0$ la **permitividad**. La receta: con simetría, Gauss da $\mathbf D$ a partir de las cargas libres; después,
$\mathbf E=\mathbf D/\varepsilon$ en cada material.

### Ejemplo 3 (carga en aceite)

Una carga $q$ sumergida en un aceite de $\kappa=2.5$ que llena todo: $D\cdot4\pi r^2=q$, así que $D=\frac{q}{4\pi r^2}$ y
$E=\frac{q}{4\pi\kappa\varepsilon_0r^2}$. **Todas las fórmulas del vacío valen cambiando $\varepsilon_0\to\varepsilon$**, si el dieléctrico lo llena todo.

### Ejemplo 4 (coaxial con polietileno)

El coaxial de la U04 relleno de polietileno ($\kappa=2.3$): $C/L=2.3\cdot46\approx106$ pF/m, cerca de los $100$ pF/m que trae
la hoja de datos del RG-58.

> 🔗 **Conexión con Cálculo Vectorial.** Las cargas ligadas dentro del material son $\rho_b=-\nabla\cdot\mathbf P$: donde los
> dipolos "divergen" (salen más cabezas que colas) queda carga negativa. Con el teorema de la divergencia de la
> [U10 de Vectorial](../vectorial/u10-stokes-gauss.ipynb), la carga ligada total de un trozo neutro es cero, como debe ser.
> El repaso intuitivo está en el [kit K2](kit2-divergencia.ipynb).

## Simulación: una lámina de dieléctrico en el condensador

Condensador de placas con separación $d=1$ (unidades arbitrarias, $\varepsilon_0=1$, área 1) y una lámina de espesor $t$ y
constante $\kappa$ pegada a la placa de abajo. Escoge si está **conectado** a una batería de 1 V o **aislado** con la carga
que tenía sin dieléctrico. Las gráficas muestran $D$, $E$ y $V$ a través del condensador.

```{code-cell}
:tags: [hide-input]
def dibujar_lamina(kappa=4.0, t=0.5, modo="conectado (ΔV fijo)"):
    d, A, V0 = 1.0, 1.0, 1.0
    C0 = A / d
    C = A / (d - t + t / kappa)
    Q = C * V0 if modo.startswith("conectado") else C0 * V0
    dV = Q / C
    D = Q / A
    z = np.linspace(0, d, 501)
    E = np.where(z < t, D / kappa, D)
    V = np.concatenate([[0], np.cumsum((E[1:] + E[:-1]) / 2 * np.diff(z))])
    fig, axs = plt.subplots(1, 3, figsize=(13, 4))
    for ax in axs:
        ax.axvspan(0, t, color="C2", alpha=0.18, label=f"dieléctrico κ = {kappa:.1f}")
        ax.set_xlabel("z (de la placa − a la placa +)"); ax.set_xlim(0, d)
    tope = 1.15 * max(D, 1.0)
    axs[0].plot(z, D * np.ones_like(z), "C1", lw=2.5); axs[0].set_ylim(0, tope)
    axs[0].set_ylabel("D (C/m²)"); axs[0].set_title(f"D = Q/A = {D:.2f}: no cambia en la lámina", fontsize=10)
    axs[1].plot(z, E, "C3", lw=2.5); axs[1].set_ylim(0, tope)
    axs[1].set_ylabel("E (V/m)"); axs[1].set_title("E = D/ε: κ veces menor adentro", fontsize=10)
    axs[2].plot(z, V, "k", lw=2.5); axs[2].set_ylim(0, 1.1)
    axs[2].set_ylabel("V (voltios, placa − en 0)")
    axs[2].set_title(f"ΔV = {dV:.2f} V   C/C₀ = {C / C0:.2f}   U = {Q**2 / (2 * C):.2f} J", fontsize=10)
    axs[0].legend(fontsize=8, loc="upper right")
    plt.tight_layout(); plt.show()

dibujar_lamina()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_lamina, kappa=FloatSlider(min=1, max=10, step=0.5, value=4.0, description="κ"),
         t=FloatSlider(min=0, max=1, step=0.05, value=0.5, description="t"),
         modo=Dropdown(options=["conectado (ΔV fijo)", "aislado (Q fijo)"]));
```

**Para explorar:**

1. $D$ es el mismo en el aire y en la lámina (solo depende de la carga libre de las placas); $E$ salta en un factor $\kappa$.
2. La pendiente de $V$ es menor dentro del dieléctrico: ahí "cae" menos voltaje. Por eso, en un condensador
   mal fabricado con una burbuja de aire, el campo se concentra en la burbuja y es ahí donde salta la chispa.
3. Conectado: al aumentar $\kappa$ o $t$, la energía crece. Aislado: decrece. (Ejercicio 6.)

## 4. Cargas ligadas y energía · 🔵 PROFUNDIZACIÓN

En general, un material polarizado con $\mathbf P(\mathbf r)$ produce exactamente el mismo campo que dos distribuciones de
carga:

$$
\sigma_b=\mathbf P\cdot\hat{\mathbf n}\ \text{(en la superficie)},\qquad\rho_b=-\nabla\cdot\mathbf P\ \text{(en el volumen)}.
$$

En un dieléctrico lineal y **homogéneo** sin carga libre adentro, $\rho_b=0$: la carga ligada está solo en las
superficies. En la lámina de la simulación, $\sigma_b=P=\left(1-\frac1\kappa\right)\sigma_{\text{libre}}$: con $\kappa\to\infty$ la carga ligada cancela
toda la libre y el campo adentro es cero, como en un metal.

La densidad de energía en un medio lineal es $u=\frac12\mathbf D\cdot\mathbf E=\frac12\varepsilon E^2$. La fuerza que "chupa" un dieléctrico hacia dentro de
un condensador aislado sale de $F=-\frac{dU}{dx}$ con $Q$ fijo, y la producen los campos de borde (*fringing*) de la
simulación de la U04: sin bordes no habría fuerza horizontal.

## Ejercicios

**1 ★.** Un condensador de $2\ \mu$F con aire se llena de papel ($\kappa=3.5$). ¿Cuál es su nueva capacitancia?

<details>
<summary>Solución completa</summary>

$C=3.5\cdot2=7\ \mu$F.

</details>

**2 ★.** ¿Qué voltaje máximo aguanta un condensador de placas con aire separadas $0.5$ mm? ¿Y con polietileno?

<details>
<summary>Solución completa</summary>

Aire: $3\times10^6\cdot5\times10^{-4}=1500$ V. Polietileno: $50\times10^6\cdot5\times10^{-4}=25\,000$ V. El dieléctrico aumenta a la vez $C$ y el voltaje
máximo.

</details>

**3 ★ ⏭️** *(repite el Ejemplo 1).* Un condensador de $50$ pF a $200$ V se desconecta y se llena con un dieléctrico de
$\kappa=4$. Halla $C$, $Q$, $\Delta V$ y $U$ antes y después.

<details>
<summary>Solución completa</summary>

Antes: $50$ pF, $10$ nC, $200$ V, $1\ \mu$J. Después: $200$ pF, $10$ nC, $50$ V, $0.25\ \mu$J.

</details>

**4 ★★.** Un condensador de placas de área $A$ y separación $d$ tiene la **mitad del área** llena con un dieléctrico
$\kappa$ (de una placa a la otra) y la otra mitad con aire. Halla $C$.

<details>
<summary>Solución completa</summary>

Dos condensadores en paralelo de área $A/2$: $C=\frac{\kappa\varepsilon_0A}{2d}+\frac{\varepsilon_0A}{2d}=\frac{(1+\kappa)}{2}\frac{\varepsilon_0A}{d}$.

</details>

**5 ★★.** Una esfera conductora de radio $a$ y carga $Q$ está rodeada por una capa de dieléctrico $\kappa$ hasta el radio
$b$; afuera hay vacío. Halla $D$ y $E$ en todas partes y el potencial de la esfera.

<details>
<summary>Pista 1</summary>

Gauss para $\mathbf D$ con la carga libre $Q$ da $D=\frac{Q}{4\pi r^2}$ para $r>a$, sin importar el material. Luego $E=D/\varepsilon$.

</details>

<details>
<summary>Solución completa</summary>

$r<a$: $E=D=0$. $a<r<b$: $E=\frac{Q}{4\pi\kappa\varepsilon_0r^2}$. $r>b$: $E=\frac{Q}{4\pi\varepsilon_0r^2}$. Potencial de la esfera:
$V(a)=\frac{kQ}{b}+\frac{kQ}{\kappa}\left(\frac1a-\frac1b\right)$.

</details>

**6 ★★.** En la simulación, con la batería conectada, la energía del condensador **sube** al meter la lámina, y
aislado, **baja**. En los dos casos el condensador atrae la lámina hacia adentro. ¿Cómo cuadran las cuentas de
energía en el caso conectado?

<details>
<summary>Solución completa</summary>

Conectado: la batería entrega $\Delta Q\,\Delta V$ de energía. La mitad, $\frac12\Delta Q\,\Delta V$, aumenta la energía del condensador; la otra
mitad es el trabajo que hace el campo para meter la lámina (se va en energía cinética de la lámina o en calor).
Aislado: no hay batería, y el trabajo sobre la lámina sale de la energía almacenada.

</details>

**7 ★★★.** Un condensador cilíndrico (radios $a<b$, largo $L$) tiene dos dieléctricos en capas: $\kappa_1$ entre $a$ y $c$, y
$\kappa_2$ entre $c$ y $b$. Halla $C$. ¿Cómo debe escogerse el orden para que el campo máximo sea el menor posible?

<details>
<summary>Pista 1</summary>

Son dos condensadores cilíndricos en serie. El campo es $E=\frac{\lambda}{2\pi\kappa\varepsilon_0s}$: es mayor cerca del conductor interior.

</details>

<details>
<summary>Solución completa</summary>

$\frac1C=\frac{\ln(c/a)}{2\pi\kappa_1\varepsilon_0L}+\frac{\ln(b/c)}{2\pi\kappa_2\varepsilon_0L}$. El campo más fuerte está en $s=a$ (donde vale $\frac{\lambda}{2\pi\kappa_1\varepsilon_0a}$) o en $s=c^+$. Conviene
poner el material de **mayor** $\kappa$ adentro, donde $1/s$ es grande, para "aplanar" el campo. Es lo que se hace en
los cables de alta tensión.

</details>

**8 ★★★ ⏭️.** En la lámina de la simulación, halla $\sigma_b$ en función de la densidad libre $\sigma$ y comprueba con
Gauss para $\mathbf E$ (contando cargas libres y ligadas) que el campo dentro de la lámina es $\sigma/(\kappa\varepsilon_0)$.

<details>
<summary>Solución completa</summary>

$P=\varepsilon_0\chi_eE=\varepsilon_0(\kappa-1)\frac{\sigma}{\kappa\varepsilon_0}=\left(1-\frac1\kappa\right)\sigma$, y $\sigma_b=P$ en cada cara, con signo opuesto a la placa vecina. Caja de
pastillas con una tapa en el metal y la otra en la lámina: $EA=\frac{(\sigma-\sigma_b)A}{\varepsilon_0}=\frac{\sigma A}{\kappa\varepsilon_0}$ ✓.

</details>

**9 ★★ (Lab 12).** Unas placas separadas $d=2.0$ mm tienen entre ellas una lámina de espesor $t=1.8$ mm y $\kappa=4.0$; el resto
es aire. (a) Muestra que $C=\frac{\varepsilon_0A}{(d-t)+t/\kappa}$. (b) Si alguien supone que la lámina llena todo el espacio, ¿qué $\kappa$
aparente $C/C_0$ mide? ($C_0$ es la capacitancia con aire a la misma separación.) (c) Con $d$ fijo, ¿qué espesor de aire basta
para que la $\kappa$ aparente sea la mitad de la real?

<details>
<summary>Pista 1</summary>

Aire y lámina están en serie: $\frac1C=\frac1{C_{\text{aire}}}+\frac1{C_{\text{lámina}}}$, con $C_{\text{aire}}=\frac{\varepsilon_0A}{d-t}$ y $C_{\text{lámina}}=\frac{\kappa\varepsilon_0A}{t}$.

</details>

<details>
<summary>Solución completa</summary>

(a) Sumando los inversos: $\frac1C=\frac{(d-t)+t/\kappa}{\varepsilon_0A}$.
(b) $\kappa_{\text{ap}}=\frac{C}{C_0}=\frac{d}{(d-t)+t/\kappa}=\frac{2.0}{0.2+0.45}\approx3.1$, un 23 % menos que 4.0, con solo 0.2 mm de aire.
(c) Con aire $g$ y lámina $2-g$ (en mm): $\frac{2}{g+(2-g)/4}=2$ da $g=\frac23$ mm. Un tercio del espacio con aire basta para que la
$\kappa$ aparente quede en la mitad. Por eso el contacto entre la lámina y las placas importa tanto.

</details>

## Errores comunes

- **Creer que el dieléctrico siempre baja la energía.** Depende de qué se mantiene fijo: con $Q$ fijo baja, con
  $\Delta V$ fijo sube.
- **Usar $\varepsilon_0\to\varepsilon$ cuando el dieléctrico no llena todo.** Esa regla solo vale si el medio ocupa toda la región
  con campo. Si llena una parte, hay que usar $\mathbf D$ (o serie/paralelo).
- **Poner las cargas ligadas en la ley de Gauss para $\mathbf D$.** $\mathbf D$ solo ve las libres; $\mathbf E$ ve todas.
- **Confundir $\kappa$ con la rigidez dieléctrica.** La primera dice cuánto sube $C$; la segunda, qué campo aguanta.

## Quiz

```{quiz} U05 · Dieléctricos
? Al meter un dieléctrico en un condensador **aislado**, el voltaje entre las placas:
- [x] disminuye
- [ ] aumenta :: Con $Q$ fijo y $C$ mayor, $\Delta V=Q/C$ baja.
- [ ] no cambia :: Eso pasa si está conectado a la batería.
> $\Delta V\to\Delta V/\kappa$.

? La constante dieléctrica de un material es $\kappa=3$. ¿Cuánto vale su susceptibilidad $\chi_e$?
= 2
> $\kappa=1+\chi_e$.

? La ley de Gauss para $\mathbf D$ involucra:
- [x] solo las cargas libres
- [ ] solo las cargas ligadas :: Al revés.
- [ ] todas las cargas :: Esa es la de $\mathbf E$ (dividida por $\varepsilon_0$).
> $\oint\mathbf D\cdot d\mathbf a=Q_{\text{libre}}$.

? Dentro de un dieléctrico, el campo producido por la polarización:
- [x] se opone al campo externo
- [ ] refuerza el campo externo :: Las capas ligadas de las caras tienen signo opuesto a la placa vecina.
- [ ] es perpendicular al externo :: En un material lineal e isótropo, $\mathbf P\parallel\mathbf E$.
> Por eso $E$ queda reducido en $\kappa$.

? Un condensador de $10$ pF con aire se llena de agua ($\kappa=80$). ¿Cuál es su capacitancia, en pF?
= 800
> $C=\kappa C_0$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Qué hace un dieléctrico</summary>

Se polariza ($\mathbf P$, dipolos por volumen); las cargas ligadas de las caras reducen $E$ en $\kappa$; $C=\kappa C_0$.

</details>

<details>
<summary>🃏 Lineal</summary>

$\mathbf P=\varepsilon_0\chi_e\mathbf E$, $\kappa=1+\chi_e$, $\varepsilon=\kappa\varepsilon_0$, $\mathbf D=\varepsilon_0\mathbf E+\mathbf P=\varepsilon\mathbf E$.

</details>

<details>
<summary>🃏 Gauss en medios</summary>

$\oint\mathbf D\cdot d\mathbf a=Q_{\text{libre}}$, $\nabla\cdot\mathbf D=\rho_{\text{libre}}$. Si el medio llena todo: $\varepsilon_0\to\varepsilon$ en las fórmulas.

</details>

<details>
<summary>🃏 Q fijo vs ΔV fijo</summary>

Aislado: $E$, $\Delta V$ y $U$ bajan en $\kappa$. Conectado: $Q$ y $U$ suben en $\kappa$; $E$ igual.

</details>

<details>
<summary>🃏 Cargas ligadas</summary>

$\sigma_b=\mathbf P\cdot\hat{\mathbf n}$, $\rho_b=-\nabla\cdot\mathbf P$. Energía $u=\frac12\mathbf D\cdot\mathbf E$.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: en el capítulo de **campos eléctricos estáticos**, la **polarización de la materia**,
  el **desplazamiento eléctrico** y la **susceptibilidad y permitividad**.
- Lecturas estándar que no tienes: Purcell, el capítulo de campos eléctricos en la materia; Griffiths, el
  capítulo de campos eléctricos en la materia (polarización, cargas ligadas, $\mathbf D$).
