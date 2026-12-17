# U11 · Materiales magnéticos

**Tiempo estimado:** 2 h · **Prerrequisitos:** el momento magnético de la [U07](u07-campo-magnetico-lorentz.ipynb), la ley de Ampère
de la [U08](u08-biot-savart-ampere.ipynb) y, como modelo, los dieléctricos de la [U05](u05-dielectricos.ipynb).
**Al terminar podrás:** describir la magnetización de un material, usar el campo $\mathbf H$ y la susceptibilidad magnética,
distinguir dia-, para- y ferromagnetismo, e interpretar un ciclo de histéresis.

## La idea · 🟢 NÚCLEO

Toda la materia está hecha de pequeños **momentos magnéticos**: cada electrón tiene uno por su movimiento orbital
(una espira de corriente microscópica) y otro intrínseco, el **espín**. Casi siempre se cancelan entre sí y el material
parece no magnético. Pero en un campo externo pueden pasar tres cosas, y esa es toda la clasificación:

- **Diamagnetismo** (todos los materiales, muy débil): el campo modifica las órbitas y, por Lenz, aparece un momento
  **opuesto** al campo. El material es repelido débilmente. Agua, cobre, bismuto, grafito.
- **Paramagnetismo** (átomos con momento neto): los momentos tienden a **alinearse** con el campo, pero la agitación
  térmica los desordena. Atracción débil, que disminuye al subir la temperatura. Aluminio, oxígeno líquido.
- **Ferromagnetismo** (hierro, níquel, cobalto y sus aleaciones): una interacción cuántica entre vecinos los alinea
  **espontáneamente** en regiones llamadas **dominios**. Un campo externo pequeño basta para orientar los dominios, y el
  efecto es enorme (miles de veces el campo aplicado). Además, el material "recuerda": queda magnetizado. Así se hacen
  los imanes permanentes.

Es la historia de los dieléctricos con una diferencia de signo posible: allí los dipolos siempre reducían el campo;
aquí lo pueden reducir (dia) o reforzar (para y ferro).

## 1. Magnetización y el campo H · 🟢 NÚCLEO

La **magnetización** $\mathbf M$ es el momento magnético por unidad de volumen (en A/m). Igual que la polarización producía
cargas ligadas, la magnetización produce **corrientes ligadas** (o de magnetización): en un cilindro uniformemente
magnetizado, las espiras microscópicas vecinas se cancelan por dentro y solo queda una corriente superficial
$K_m=M$ que da la vuelta al cilindro, como un solenoide.

La ley de Ampère con todas las corrientes es $\nabla\times\mathbf B=\mu_0(\mathbf J_{\text{libre}}+\mathbf J_m)$, con $\mathbf J_m=\nabla\times\mathbf M$. Se define

$$
\mathbf H=\frac{\mathbf B}{\mu_0}-\mathbf M,\qquad\boxed{\ \oint\mathbf H\cdot d\mathbf l=I_{\text{libre, enc}}\ }\qquad\nabla\times\mathbf H=\mathbf J_{\text{libre}},
$$

que **solo ve las corrientes libres** (las que uno controla con una fuente), igual que $\mathbf D$ solo veía cargas libres.

En materiales **lineales** (dia y para), $\mathbf M=\chi_m\mathbf H$, con $\chi_m$ la **susceptibilidad magnética**, y

$$
\mathbf B=\mu_0(1+\chi_m)\mathbf H=\mu\mathbf H,\qquad\mu_r=\frac{\mu}{\mu_0}=1+\chi_m.
$$

| Material | $\chi_m$ | Tipo |
|---|---|---|
| bismuto | $-1.7\times10^{-4}$ | diamagnético |
| agua | $-9\times10^{-6}$ | diamagnético |
| cobre | $-1\times10^{-5}$ | diamagnético |
| aire | $+4\times10^{-7}$ | paramagnético |
| aluminio | $+2\times10^{-5}$ | paramagnético |
| oxígeno líquido | $+3.5\times10^{-3}$ | paramagnético |
| hierro (recocido) | $\sim5000$ (no lineal) | ferromagnético |
| superconductor | $-1$ | diamagnético perfecto |

### Ejemplo 1 (solenoide con núcleo)

Un solenoide con $n$ vueltas por metro y corriente $I$ se llena con un material lineal. Ampère para $\mathbf H$ con el mismo
rectángulo de la U08: $H=nI$, **sin importar el material**. Entonces $B=\mu nI=\mu_r\mu_0nI$. Con aluminio, $B$ sube $0.002\ \%$; con un
núcleo de hierro ($\mu_r\sim5000$), unas cinco mil veces. Por eso los transformadores, motores y electroimanes tienen núcleos de
hierro: la inductancia también se multiplica por $\mu_r$.

### Ejemplo 2 (levitación)

La fuerza sobre un material de volumen $V$ con susceptibilidad $\chi_m$ pequeña en un campo no uniforme es aproximadamente
$F_z=\frac{\chi_mV}{2\mu_0}\frac{d(B^2)}{dz}$. Para el agua ($\chi_m<0$) el material es empujado hacia donde el campo es **más débil**. Con un campo de unos
$16$ T y un gradiente grande, la fuerza sobre el agua de una rana iguala su peso: en 1997 se hizo levitar una rana viva
en Nimega (Países Bajos). Todos somos diamagnéticos.

## 2. Ferromagnetismo e histéresis · 🟢 NÚCLEO

En un ferromagneto, $M$ **no** es proporcional a $H$ y además depende de la historia. Si se parte de un trozo de hierro
desmagnetizado (dominios orientados al azar) y se sube $H$, los dominios alineados con el campo crecen a costa de los
demás y $M$ sube rápido, hasta la **saturación** $M_s$ (todos alineados). Si después se baja $H$ a cero, $M$ **no vuelve** a cero:
queda una **magnetización remanente** $M_r$. Para anularla hay que aplicar un campo en contra, el **campo coercitivo** $H_c$. La
curva completa al ir y volver es el **ciclo de histéresis**.

- **Materiales blandos** ($H_c$ pequeño, ciclo estrecho): hierro dulce, acero al silicio. Se magnetizan y desmagnetizan
  fácil; sirven para núcleos de transformadores y electroimanes.
- **Materiales duros** ($H_c$ grande, ciclo ancho): aleaciones de neodimio-hierro-boro, ferritas, alnico. Una vez
  magnetizados, no se desmagnetizan: **imanes permanentes**, discos duros, tarjetas.

**El área del ciclo es energía perdida.** Recorrer un ciclo cuesta un trabajo por unidad de volumen $\oint H\,dB$, que se convierte
en calor. En un transformador, el ciclo se recorre 60 veces por segundo: por eso el núcleo debe ser blando.

**Temperatura de Curie.** Por encima de una temperatura $T_C$, la agitación térmica rompe el orden de los dominios y el
material pasa a ser paramagnético. Para el hierro, $T_C=1043$ K ($770$ °C); para el níquel, $627$ K. Las rocas volcánicas que se
enfriaron por debajo de $T_C$ guardaron la dirección del campo terrestre de su época: así se descubrió que el campo de la
Tierra se ha invertido muchas veces.

## Simulación: histéresis y paramagnetismo

**Izquierda:** un modelo simple de ciclo de histéresis para un ferromagneto: rama de subida $M=M_s\tanh\frac{H-H_c}{a}$ y de bajada
$M=M_s\tanh\frac{H+H_c}{a}$ (es solo un modelo; los ciclos reales se miden). Cambia el campo coercitivo y la "suavidad" $a$, y mira la
remanencia y el área (energía perdida por ciclo). **Derecha:** un paramagneto ideal (función de Langevin $L(x)=\coth x-\frac1x$, con
$x=\frac{\mu B}{k_BT}$): magnetización contra campo a varias temperaturas.

```{code-cell}
:tags: [hide-input]
def langevin(x):
    x = np.asarray(x, float)
    out = np.where(np.abs(x) < 1e-4, x / 3, 1 / np.tanh(np.where(x == 0, 1, x)) - 1 / np.where(x == 0, 1, x))
    return out

def dibujar_magnetismo(Hc=1.0, a=0.6, T=300.0):
    H = np.linspace(-5, 5, 1001)
    sube = np.tanh((H - Hc) / a); baja = np.tanh((H + Hc) / a)
    area = np.trapezoid(baja - sube, H) if hasattr(np, "trapezoid") else np.trapz(baja - sube, H)
    Mr = np.tanh(Hc / a)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6))
    a1.plot(H, sube, "C3", lw=2.2, label="H subiendo →")
    a1.plot(H, baja, "C0", lw=2.2, label="← H bajando")
    a1.fill_between(H, sube, baja, color="C1", alpha=0.12)
    a1.plot([0, 0], [Mr, -Mr], "ko", ms=6); a1.plot([Hc, -Hc], [0, 0], "ks", ms=6)
    a1.annotate("remanencia M_r", (0, Mr), (0.6, Mr + 0.15), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.8))
    a1.annotate("coercitivo −H_c", (-Hc, 0), (-Hc - 2.6, -0.35), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.8))
    a1.axhline(0, color="0.5", lw=0.8); a1.axvline(0, color="0.5", lw=0.8)
    a1.set_xlabel("H (unidades arbitrarias)"); a1.set_ylabel("M / M_s"); a1.set_ylim(-1.25, 1.25)
    a1.set_title(f"ferromagneto: M_r/M_s = {Mr:.2f}, área del ciclo = {area:.2f}", fontsize=10)
    a1.legend(fontsize=8, loc="lower right")
    B = np.linspace(0, 10, 400)            # teslas
    mu_kB = 9.27e-24 / 1.38e-23            # magnetón de Bohr / k_B (K/T)
    for Tk, c in [(T, "C2"), (T / 4, "C1"), (4.0, "C4"), (1.0, "C3")]:
        a2.plot(B, langevin(mu_kB * B / Tk), lw=2, color=c, label=f"T = {Tk:g} K")
    a2.plot(B, mu_kB * B / T / 3, "k:", lw=1, label=f"Curie lineal (T = {T:g} K)")
    a2.set_xlabel("B (T)"); a2.set_ylabel("M / M_s"); a2.set_ylim(0, 1.05)
    a2.set_title("paramagneto ideal (μ = 1 magnetón de Bohr)", fontsize=10); a2.legend(fontsize=8)
    plt.tight_layout(); plt.show()

dibujar_magnetismo()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_magnetismo, Hc=FloatSlider(min=0.05, max=3, step=0.05, value=1.0, description="H_c"),
         a=FloatSlider(min=0.1, max=2, step=0.1, value=0.6, description="suavidad a"),
         T=FloatSlider(min=10, max=600, step=10, value=300, description="T (K)"));
```

**Para explorar:**

1. Con $H_c$ pequeño el ciclo es estrecho (material blando, poca pérdida); con $H_c$ grande, ancho (imán permanente).
2. El área crece con $H_c$: esa es la energía que se calienta por ciclo y por unidad de volumen.
3. A temperatura ambiente, un paramagneto con momentos de un magnetón de Bohr está **lejísimos** de saturarse incluso con
   $10$ T: $M$ es casi lineal en $B$ (ley de Curie, $\chi_m\propto1/T$). Solo cerca del cero absoluto se alinean todos.

## 3. Corrientes de magnetización · 🔵 PROFUNDIZACIÓN

En general, un material con magnetización $\mathbf M(\mathbf r)$ produce exactamente el mismo campo que

$$
\mathbf J_m=\nabla\times\mathbf M\ \text{(en el volumen)},\qquad\mathbf K_m=\mathbf M\times\hat{\mathbf n}\ \text{(en la superficie)}.
$$

(Compárese con $\rho_b=-\nabla\cdot\mathbf P$ y $\sigma_b=\mathbf P\cdot\hat{\mathbf n}$.) Un **imán de barra** uniformemente magnetizado equivale a un solenoide con
corriente superficial $K_m=M$: por eso su campo de afuera es idéntico al de un solenoide corto (simulación de la U08), y por
eso no se pueden aislar sus polos: partir el imán en dos da dos imanes. Para un imán de neodimio, $M\approx9\times10^5$ A/m, que
equivale a un solenoide con $9000$ vueltas por centímetro y $1$ A: un campo de más de $1$ T.

**Ley de Curie.** Para un paramagneto con momentos $\mu$ a temperatura $T$, cuando $\mu B\ll k_BT$, la estadística de Boltzmann da
$M\approx\frac{n\mu^2}{3k_BT}B$: $\chi_m=\frac{C}{T}$ (constante de Curie $C$). La recta punteada de la simulación es esa aproximación.

## Ejercicios

**1 ★.** Un solenoide de $1000$ vueltas/m con $2$ A tiene un núcleo de aluminio. Halla $H$, $B$ y $M$.

<details>
<summary>Solución completa</summary>

$H=nI=2000$ A/m; $M=\chi_mH=0.04$ A/m; $B=\mu_0(H+M)\approx2.513$ mT: prácticamente lo mismo que en vacío (la diferencia
está en la quinta cifra).

</details>

**2 ★.** ¿Qué es más fácil de desmagnetizar, un material con $H_c=50$ A/m o uno con $H_c=8\times10^5$ A/m? ¿Cuál sirve para el núcleo de
un transformador?

<details>
<summary>Solución completa</summary>

El de $50$ A/m (blando): ciclo estrecho, poca pérdida por ciclo. El otro es un imán permanente (tipo neodimio).

</details>

**3 ★★.** Un toroide de $N=500$ vueltas con radio medio $10$ cm y núcleo de hierro de $\mu_r=2000$ (supón lineal) lleva $0.1$ A. Halla $H$ y $B$ en
el núcleo. ¿Qué corriente haría falta sin núcleo para el mismo $B$?

<details>
<summary>Solución completa</summary>

$H=\frac{NI}{2\pi s}=79.6$ A/m; $B=\mu_r\mu_0H=0.20$ T. Sin núcleo haría falta $2000$ veces más: $200$ A.

</details>

**4 ★★.** Explica con Lenz por qué el diamagnetismo da $\chi_m<0$. ¿Por qué es tan débil?

<details>
<summary>Solución completa</summary>

Al encender el campo, el flujo por cada "espira" orbital aumenta; el campo eléctrico inducido acelera o frena al electrón de
modo que su cambio de momento magnético se opone al aumento: $\Delta\boldsymbol\mu$ es antiparalelo a $\mathbf B$. Es débil porque el cambio de
velocidad del electrón es una fracción minúscula de su velocidad orbital (la fuerza magnética de laboratorio es diminuta
frente a la atracción del núcleo).

</details>

**5 ★★★ ⏭️.** Un cilindro largo de radio $R$ tiene magnetización uniforme $\mathbf M=M\hat{\mathbf z}$ a lo largo de su eje. Halla las corrientes de
magnetización y el campo $\mathbf B$ dentro (lejos de los extremos). Halla también $\mathbf H$ adentro.

<details>
<summary>Solución completa</summary>

$\mathbf J_m=\nabla\times\mathbf M=0$ (uniforme); $\mathbf K_m=\mathbf M\times\hat{\mathbf s}=M\hat{\boldsymbol\phi}$: un solenoide con corriente por unidad de largo $M$. Adentro, $\mathbf B=\mu_0M\hat{\mathbf z}$;
$\mathbf H=\frac{\mathbf B}{\mu_0}-\mathbf M=0$, consistente con que no hay corrientes libres.

</details>

**6 ★★★.** Con el modelo de la simulación, la energía perdida por ciclo y por unidad de volumen es $\mu_0\oint H\,dM$. Si un núcleo de $0.5$ L
tiene un ciclo de área $\oint H\,dB=200$ J/m³ y trabaja a $60$ Hz, ¿cuánta potencia pierde por histéresis?

<details>
<summary>Solución completa</summary>

$P=200\cdot5\times10^{-4}\cdot60=6$ W, que se convierten en calor (por eso los transformadores se calientan aun sin carga).

</details>

## Errores comunes

- **Creer que solo el hierro es magnético.** Todos los materiales responden; la mayoría muy débilmente (dia o para).
- **Usar $\mathbf B=\mu\mathbf H$ con un ferromagneto como si $\mu$ fuera constante.** En los ferromagnetos $\mu$ depende de $H$ y de la historia.
- **Confundir $\mathbf H$ con $\mathbf B$.** $\mathbf H$ lo fijan las corrientes libres; $\mathbf B$ es el campo que ejerce fuerza sobre las cargas.
- **Signos de $\chi_m$:** diamagnético $<0$ (repelido), paramagnético $>0$ pequeño (atraído débilmente), ferromagnético $\gg0$.

## Quiz

```{quiz} U11 · Materiales magnéticos
? Un material diamagnético colocado cerca del polo de un imán potente:
- [x] es repelido débilmente
- [ ] es atraído débilmente :: Eso hace un paramagnético.
- [ ] es atraído fuertemente :: Eso hace un ferromagnético.
> $\chi_m<0$: se va hacia donde el campo es más débil.

? La ley de Ampère para $\mathbf H$ involucra:
- [x] solo las corrientes libres
- [ ] solo las corrientes de magnetización :: Al revés.
- [ ] todas las corrientes :: Esa es la de $\mathbf B$.
> $\oint\mathbf H\cdot d\mathbf l=I_{\text{libre}}$.

? Por encima de la temperatura de Curie, un ferromagneto se vuelve:
- [x] paramagnético
- [ ] diamagnético :: Sus átomos siguen teniendo momento; lo que se pierde es el orden.
- [ ] superconductor :: No tiene relación.
> La agitación térmica destruye los dominios.

? Un material lineal tiene $\chi_m=499$. ¿Cuánto vale su permeabilidad relativa $\mu_r$?
= 500
> $\mu_r=1+\chi_m$.

? El área de un ciclo de histéresis representa:
- [x] la energía disipada por unidad de volumen en cada ciclo
- [ ] la magnetización de saturación :: Esa es la altura del ciclo.
- [ ] la energía almacenada en el imán :: El área es energía que se pierde como calor.
> Por eso los núcleos de transformador deben ser blandos.
```

## Tarjetas de repaso

<details>
<summary>🃏 Clasificación</summary>

Dia: $\chi_m<0$, todos, débil (Lenz). Para: $\chi_m>0$ pequeño, $\propto1/T$. Ferro: dominios, $\chi_m\gg1$, no lineal, histéresis.

</details>

<details>
<summary>🃏 H y M</summary>

$\mathbf H=\mathbf B/\mu_0-\mathbf M$; $\oint\mathbf H\cdot d\mathbf l=I_{\text{libre}}$. Lineal: $\mathbf M=\chi_m\mathbf H$, $\mathbf B=\mu\mathbf H$, $\mu_r=1+\chi_m$.

</details>

<details>
<summary>🃏 Solenoide con núcleo</summary>

$H=nI$ siempre; $B=\mu_rnI\mu_0$; $L$ también se multiplica por $\mu_r$.

</details>

<details>
<summary>🃏 Histéresis</summary>

Saturación $M_s$, remanencia $M_r$, coercitivo $H_c$. Blando (ciclo estrecho): núcleos. Duro (ancho): imanes. Área = pérdida por ciclo.

</details>

<details>
<summary>🃏 Corrientes de magnetización</summary>

$\mathbf J_m=\nabla\times\mathbf M$, $\mathbf K_m=\mathbf M\times\hat{\mathbf n}$. Imán de barra = solenoide con $K=M$. Curie $T_C$: ferro → para.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: en el capítulo de **campos magnéticos estáticos**, la **magnetización de la materia**, el
  **campo magnetizante H**, la **susceptibilidad** y el **ferromagnetismo**.
- Lecturas estándar que no tienes: Purcell, el capítulo de campos magnéticos en la materia; Griffiths, el capítulo de
  campos magnéticos en la materia (magnetización, corrientes ligadas, $\mathbf H$).
