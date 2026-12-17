# U12 · Ecuaciones de Maxwell

**Tiempo estimado:** 3 h · **Prerrequisitos:** las leyes de Gauss ([U02](u02-gauss.ipynb)), Ampère ([U08](u08-biot-savart-ampere.ipynb)) y
Faraday ([U09](u09-induccion.ipynb)); los kits [K2](kit2-divergencia.ipynb) y [K4](kit4-rotacional.ipynb) (o las unidades
[U08](../vectorial/u08-divergencia-rotacional.ipynb) y [U10](../vectorial/u10-stokes-gauss.ipynb) de Vectorial).
**Al terminar podrás:** explicar por qué hace falta la corriente de desplazamiento, escribir las cuatro ecuaciones de
Maxwell en forma integral y diferencial y pasar de una a otra con Gauss y Stokes, y deducir la ecuación de onda con
$c=1/\sqrt{\mu_0\varepsilon_0}$.

## La idea · 🟢 NÚCLEO

A lo largo del curso se juntaron cuatro leyes:

| Ley | Qué dice |
|---|---|
| Gauss eléctrica | las cargas son fuentes de $\mathbf E$ |
| Gauss magnética | no hay cargas magnéticas: las líneas de $\mathbf B$ son cerradas |
| Faraday | un $\mathbf B$ que cambia produce un $\mathbf E$ que circula |
| Ampère | una corriente produce un $\mathbf B$ que circula |

En 1865, Maxwell notó que la ley de Ampère, tal como estaba, era **inconsistente** con la conservación de la carga
cuando las corrientes cambian. Para arreglarla le agregó un término: **un $\mathbf E$ que cambia también produce un $\mathbf B$ que
circula**, igual que Faraday pero al revés. Con ese término, las ecuaciones tienen una consecuencia que nadie había
pedido: campos que se sostienen el uno al otro y viajan por el vacío a una velocidad que se calcula con dos constantes
de laboratorio, $\varepsilon_0$ y $\mu_0$, y que resulta ser **la velocidad de la luz**. La luz es una onda electromagnética. Es una de
las grandes unificaciones de la física.

## 1. La corriente de desplazamiento · 🟢 NÚCLEO

Un condensador se está cargando con corriente $I$. Se aplica Ampère a un círculo $C$ alrededor del cable. La ley dice
que $\oint_C\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}$, donde $I_{\text{enc}}$ atraviesa **cualquier** superficie con borde $C$. Con un disco plano que corta el cable,
$I_{\text{enc}}=I$. Con una superficie en forma de bolsa que pasa **entre las placas** (con el mismo borde $C$), no la atraviesa ninguna
corriente: $I_{\text{enc}}=0$. Contradicción.

Entre las placas no hay corriente, pero hay un campo eléctrico que **crece**: $E=\frac{q}{\varepsilon_0A}$, así que
$\varepsilon_0\frac{d}{dt}(EA)=\frac{dq}{dt}=I$. Maxwell definió la **corriente de desplazamiento** $I_d=\varepsilon_0\frac{d\Phi_E}{dt}$ y corrigió la ley:

$$
\boxed{\ \oint_C\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}+\mu_0\varepsilon_0\frac{d\Phi_E}{dt}\ }
$$

Ahora las dos superficies dan lo mismo: por el disco pasa $I$; por la bolsa, $I_d=I$. En forma diferencial,
$\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\frac{\partial\mathbf E}{\partial t}$. (La inconsistencia, dicha en una línea: la divergencia de un rotacional es cero, así que
$\nabla\times\mathbf B=\mu_0\mathbf J$ exigiría $\nabla\cdot\mathbf J=0$; pero la ecuación de continuidad de la U06 dice $\nabla\cdot\mathbf J=-\partial_t\rho$. El término nuevo lo compensa
exactamente, usando $\nabla\cdot\mathbf E=\rho/\varepsilon_0$.)

### Ejemplo 1 (B entre las placas)

Placas circulares de radio $R$, corriente de carga $I$. Entre las placas, a distancia $s<R$ del eje, el flujo eléctrico
encerrado por un círculo de radio $s$ es la fracción $s^2/R^2$ del total. Ampère-Maxwell: $B\cdot2\pi s=\mu_0I\frac{s^2}{R^2}$, así que $B=\frac{\mu_0Is}{2\pi R^2}$:
**igual que dentro de un alambre grueso**. Es un campo real y medible (aunque pequeño: con $I=1$ A y $R=5$ cm, en el borde,
$4\ \mu$T).

## 2. Las cuatro ecuaciones · 🟢 NÚCLEO

En el vacío, con cargas y corrientes:

| | Forma integral | Forma diferencial |
|---|---|---|
| Gauss | $\oint_S\mathbf E\cdot d\mathbf a=\dfrac{Q_{\text{enc}}}{\varepsilon_0}$ | $\nabla\cdot\mathbf E=\dfrac{\rho}{\varepsilon_0}$ |
| Gauss magnética | $\oint_S\mathbf B\cdot d\mathbf a=0$ | $\nabla\cdot\mathbf B=0$ |
| Faraday | $\oint_C\mathbf E\cdot d\mathbf l=-\dfrac{d}{dt}\iint_S\mathbf B\cdot d\mathbf a$ | $\nabla\times\mathbf E=-\dfrac{\partial\mathbf B}{\partial t}$ |
| Ampère-Maxwell | $\oint_C\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}+\mu_0\varepsilon_0\dfrac{d}{dt}\iint_S\mathbf E\cdot d\mathbf a$ | $\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\dfrac{\partial\mathbf E}{\partial t}$ |

Con la fuerza de Lorentz, $\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B)$, y la conservación de la carga, esto es **todo** el electromagnetismo clásico. En
medios materiales se escriben con $\mathbf D$ y $\mathbf H$ y cargas y corrientes libres (U05, U11): $\nabla\cdot\mathbf D=\rho_{\text{libre}}$,
$\nabla\times\mathbf H=\mathbf J_{\text{libre}}+\partial_t\mathbf D$.

**Simetría.** Sin cargas ni corrientes, las ecuaciones son casi simétricas entre $\mathbf E$ y $\mathbf B$: un $\mathbf B$ variable produce $\mathbf E$ y un $\mathbf E$
variable produce $\mathbf B$. El signo menos de Faraday (Lenz) es lo que hace posibles las ondas en lugar de una "explosión".

## 3. De la forma integral a la diferencial · 🟢 NÚCLEO

El paso es siempre el mismo, con uno de los dos teoremas:

- **Gauss (divergencia)** para las ecuaciones con superficies cerradas: $\oint_S\mathbf E\cdot d\mathbf a=\iiint_V\nabla\cdot\mathbf E\,dV$ y $Q=\iiint_V\rho\,dV$. Como vale para
  **todo** volumen $V$, los integrandos son iguales: $\nabla\cdot\mathbf E=\rho/\varepsilon_0$.
- **Stokes** para las ecuaciones con curvas cerradas: $\oint_C\mathbf E\cdot d\mathbf l=\iint_S(\nabla\times\mathbf E)\cdot d\mathbf a$, y el lado derecho de Faraday es
  $-\iint_S\partial_t\mathbf B\cdot d\mathbf a$ (para una superficie fija). Vale para **toda** superficie: $\nabla\times\mathbf E=-\partial_t\mathbf B$.

El argumento "si la integral es igual para toda región, los integrandos son iguales" requiere que los integrandos sean
continuos: si en un punto fueran distintos, una región diminuta alrededor de ese punto daría integrales distintas.

> 🔗 **Conexión con Cálculo Vectorial.** Esta sección es la razón por la cual los teoremas de Gauss y de Stokes de la
> [U10 de Vectorial](../vectorial/u10-stokes-gauss.ipynb) están en el curso: convierten las leyes que se miden en el laboratorio
> (flujos y circulaciones) en ecuaciones locales (divergencias y rotacionales) que se pueden resolver. La identidad
> $\nabla\times(\nabla\times\mathbf F)=\nabla(\nabla\cdot\mathbf F)-\nabla^2\mathbf F$ de la [U08](../vectorial/u08-divergencia-rotacional.ipynb) es la que da la ecuación de onda en la
> sección siguiente.

## 4. Ondas electromagnéticas · 🟢 NÚCLEO

En el vacío ($\rho=0$, $\mathbf J=\mathbf 0$), se toma el rotacional de Faraday y se usa Ampère-Maxwell:

$$
\nabla\times(\nabla\times\mathbf E)=-\frac{\partial}{\partial t}(\nabla\times\mathbf B)=-\mu_0\varepsilon_0\frac{\partial^2\mathbf E}{\partial t^2}.
$$

Con la identidad del rotacional del rotacional y $\nabla\cdot\mathbf E=0$, el lado izquierdo es $-\nabla^2\mathbf E$. Queda

$$
\boxed{\ \nabla^2\mathbf E=\mu_0\varepsilon_0\frac{\partial^2\mathbf E}{\partial t^2},\qquad\nabla^2\mathbf B=\mu_0\varepsilon_0\frac{\partial^2\mathbf B}{\partial t^2}\ }
$$

que es la **ecuación de onda** con velocidad

$$
c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}=\frac{1}{\sqrt{1.2566\times10^{-6}\cdot8.854\times10^{-12}}}=2.998\times10^8\ \text{m/s}.
$$

Maxwell conocía las dos constantes por experimentos con condensadores y bobinas, y la velocidad de la luz por medidas
astronómicas y de Fizeau. Coincidían. "Difícilmente podemos evitar la conclusión de que la luz consiste en ondulaciones
transversales del mismo medio que es la causa de los fenómenos eléctricos y magnéticos."

**Onda plana.** Una solución es $\mathbf E=E_0\cos(kz-\omega t)\,\hat{\mathbf x}$, $\mathbf B=\frac{E_0}{c}\cos(kz-\omega t)\,\hat{\mathbf y}$, con $\omega=ck$. De las ecuaciones de Maxwell
salen tres propiedades: (1) la onda es **transversal** ($\mathbf E$ y $\mathbf B$ son perpendiculares a la dirección de propagación);
(2) $\mathbf E\perp\mathbf B$ y $\mathbf E\times\mathbf B$ apunta en la dirección de propagación; (3) $|\mathbf B|=|\mathbf E|/c$, en fase. La energía viaja con la onda, con
densidad $u=\varepsilon_0E^2$ (mitad eléctrica, mitad magnética) e intensidad media $\langle S\rangle=\frac12c\varepsilon_0E_0^2$.

En un medio con $\varepsilon=\kappa\varepsilon_0$ y $\mu\approx\mu_0$, la velocidad es $v=c/\sqrt\kappa$: el **índice de refracción** es $n=\sqrt\kappa$ (a la frecuencia de la luz).

> 🔗 **Conexión con Oscilaciones y Ondas.** La ecuación de onda es la misma de la cuerda y del límite continuo de la
> [U07 de Oscilaciones](../oscilaciones/u07-limite-continuo.ipynb). Las ondas electromagnéticas en detalle (polarización, líneas de
> transmisión, medios conductores, guías de onda) son la [U10 de Oscilaciones](../oscilaciones/u10-ondas-em.ipynb), que está pensada
> para después de esta unidad.

## Simulación: una onda electromagnética que se propaga

Se resuelven numéricamente Faraday y Ampère-Maxwell en una dimensión (método de Yee, el estándar para simular antenas y
circuitos de microondas): un pulso de $E_x$ y $B_y$ viaja por el eje $z$. A la derecha de $z=0.45$ hay un dieléctrico de constante $\kappa$
(con $\kappa=1$, vacío). Unidades con $c=1$; las curvas muestran $E_x$ y $cB_y$.

```{code-cell}
:tags: [hide-input]
def simular_onda(kappa=4.0, ancho=0.03, tiempos=(0.0, 0.22, 0.55), N=1200, z_interfaz=0.45):
    z = np.linspace(0, 1, N); dz = z[1] - z[0]; dt = 0.5 * dz          # Courant 0.5 (c = 1)
    eps = np.where(z > z_interfaz, kappa, 1.0)
    E = np.exp(-((z - 0.2) / ancho) ** 2)                             # E en t = 0
    cB = np.exp(-((z[:-1] + dz / 2 - 0.2 + dt / 2) / ancho) ** 2)     # c·B en t = −dt/2: pulso hacia +z
    marcas = {int(round(tk / dt)): tk for tk in tiempos}
    fotos = {}
    for n in range(max(marcas) + 1):
        if n in marcas:
            fotos[marcas[n]] = (E.copy(), np.concatenate([cB, [0]]))
        cB -= dt / dz * (E[1:] - E[:-1])                              # Faraday:  ∂t B_y = −∂z E_x
        E[1:-1] -= dt / dz / eps[1:-1] * (cB[1:] - cB[:-1])           # Ampère-Maxwell: ∂t E_x = −(c²/κ) ∂z B_y
    return z, fotos, z_interfaz

def dibujar_onda(kappa=4.0, ancho=0.03):
    z, fotos, z0 = simular_onda(kappa, ancho)
    fig, axs = plt.subplots(3, 1, figsize=(8.5, 7), sharex=True)
    for ax, (tk, (E, cB)) in zip(axs, fotos.items()):
        ax.axvspan(z0, 1, color="C2", alpha=0.12, label=f"dieléctrico κ = {kappa:g}")
        ax.plot(z, E, "C3", lw=2, label="E_x")
        ax.plot(z, cB, "C0", lw=1.5, ls="--", label="c·B_y")
        tope = 1.1 * max(1.0, np.abs(cB).max(), np.abs(E).max())
        ax.set_ylim(-tope, tope); ax.set_ylabel("campo")
        ax.set_title(f"t = {tk:.2f}", fontsize=10)
    axs[0].legend(fontsize=8, loc="upper right", ncol=3)
    axs[-1].set_xlabel("z (c = 1)")
    r = (1 - np.sqrt(kappa)) / (1 + np.sqrt(kappa)); tr = 2 / (1 + np.sqrt(kappa))
    fig.suptitle(f"velocidad en el dieléctrico c/√κ = {1 / np.sqrt(kappa):.2f};  reflejada r = {r:.2f}, transmitida t = {tr:.2f} (amplitud de E)", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_onda()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_onda, kappa=FloatSlider(min=1, max=9, step=0.5, value=4.0, description="κ"),
         ancho=FloatSlider(min=0.01, max=0.08, step=0.01, value=0.03, description="ancho"));
```

**Para explorar:**

1. Con $\kappa=1$, el pulso viaja sin deformarse a velocidad $1$ y $E_x$ y $cB_y$ coinciden: $|B|=|E|/c$, en fase.
2. Con $\kappa=4$, la parte transmitida viaja a la **mitad** de velocidad (ocupa la mitad del ancho) y una parte se **refleja**.
   El pulso reflejado tiene $E$ **invertido** (coeficiente $r<0$) y $B$ sin invertir: la onda reflejada va hacia $-z$, y $\mathbf E\times\mathbf B$ tiene
   que apuntar hacia allá. Dentro del dieléctrico, $cB_y=nE_x$ con $n=\sqrt\kappa$: allí $B=E/v$, con $v=c/n$.
3. La amplitud transmitida $t=\frac{2}{1+n}$ con $n=\sqrt\kappa$: la fórmula de Fresnel para incidencia normal, que se estudia en Oscilaciones.

## 5. Energía y vector de Poynting · 🔵 PROFUNDIZACIÓN

La densidad de energía del campo es $u=\frac{\varepsilon_0}{2}E^2+\frac{1}{2\mu_0}B^2$ (U03 y U09). Con las ecuaciones de Maxwell se demuestra el
**teorema de Poynting**:

$$
\frac{\partial u}{\partial t}+\nabla\cdot\mathbf S=-\mathbf J\cdot\mathbf E,\qquad\mathbf S=\frac{1}{\mu_0}\mathbf E\times\mathbf B,
$$

una ecuación de continuidad para la energía: la energía del campo en una región disminuye porque sale (flujo del **vector de
Poynting** $\mathbf S$, en W/m²) o porque se entrega a las cargas ($\mathbf J\cdot\mathbf E$, el calor de Joule). Ejemplo sorprendente: en un alambre con
corriente, $\mathbf S$ apunta **hacia adentro** del alambre desde los lados. La energía que calienta una resistencia no viaja "por el
cable" con los electrones, sino por el espacio de alrededor, en los campos. La luz del Sol en la Tierra tiene
$\langle S\rangle\approx1360$ W/m², es decir, $E_0=\sqrt{2S/(c\varepsilon_0)}\approx1000$ V/m.

## Ejercicios

**1 ★.** Calcula $c$ con $\mu_0=4\pi\times10^{-7}$ T·m/A y $\varepsilon_0=8.854\times10^{-12}$ F/m.

<details>
<summary>Solución completa</summary>

$\mu_0\varepsilon_0=1.1127\times10^{-17}$ s²/m², $c=2.998\times10^8$ m/s.

</details>

**2 ★.** Una onda de radio tiene $E_0=0.05$ V/m. ¿Cuánto vale $B_0$? ¿Y su intensidad?

<details>
<summary>Solución completa</summary>

$B_0=E_0/c=1.7\times10^{-10}$ T; $\langle S\rangle=\frac12c\varepsilon_0E_0^2=3.3\times10^{-6}$ W/m².

</details>

**3 ★.** Escribe, de memoria, las cuatro ecuaciones en forma diferencial y di cuál es la "nueva" de Maxwell.

<details>
<summary>Solución completa</summary>

Ver la tabla de la sección 2. La novedad es el término $\mu_0\varepsilon_0\partial_t\mathbf E$ en la ley de Ampère.

</details>

**4 ★★.** Un condensador de placas circulares de radio $10$ cm se carga con $I=2$ A. Halla la corriente de desplazamiento total entre
las placas y el campo $B$ a $5$ cm y a $15$ cm del eje (entre las placas, en el plano medio).

<details>
<summary>Solución completa</summary>

$I_d=I=2$ A. A $5$ cm: $B=\frac{\mu_0Is}{2\pi R^2}=2\ \mu$T. A $15$ cm (fuera del borde, encierra todo el flujo): $B=\frac{\mu_0I}{2\pi s}=2.7\ \mu$T.

</details>

**5 ★★.** Muestra que $\mathbf E=E_0\cos(kz-\omega t)\hat{\mathbf x}$ cumple la ecuación de onda si $\omega=ck$, y con Faraday halla el $\mathbf B$ que la acompaña.

<details>
<summary>Pista 1</summary>

$\nabla\times\mathbf E=\partial_zE_x\,\hat{\mathbf y}$. Integra $-\partial_t\mathbf B=\nabla\times\mathbf E$ en el tiempo.

</details>

<details>
<summary>Solución completa</summary>

$\partial_z^2E_x=-k^2E_x$ y $\partial_t^2E_x=-\omega^2E_x$: la ecuación exige $k^2=\omega^2/c^2$. Faraday: $\partial_tB_y=-\partial_zE_x=kE_0\sin(kz-\omega t)$, así que
$B_y=\frac{k}{\omega}E_0\cos(kz-\omega t)=\frac{E_0}{c}\cos(kz-\omega t)$ ✓.

</details>

**6 ★★ ⏭️** *(repite la sección 3).* Pasa la ley de Gauss magnética de la forma integral a la diferencial y explica qué teorema usaste.

<details>
<summary>Solución completa</summary>

$0=\oint_S\mathbf B\cdot d\mathbf a=\iiint_V\nabla\cdot\mathbf B\,dV$ para todo $V$ (teorema de la divergencia), así que $\nabla\cdot\mathbf B=0$.

</details>

**7 ★★★.** Demuestra que las ecuaciones de Maxwell implican la conservación de la carga, $\nabla\cdot\mathbf J+\partial_t\rho=0$. ¿Qué pasaría sin la
corriente de desplazamiento?

<details>
<summary>Solución completa</summary>

Divergencia de Ampère-Maxwell: $0=\nabla\cdot(\nabla\times\mathbf B)=\mu_0\nabla\cdot\mathbf J+\mu_0\varepsilon_0\partial_t(\nabla\cdot\mathbf E)=\mu_0(\nabla\cdot\mathbf J+\partial_t\rho)$. Sin el término de Maxwell quedaría
$\nabla\cdot\mathbf J=0$ siempre, falso al cargar un condensador.

</details>

**8 ★★★ ⏭️.** Teorema de Poynting en un alambre: un alambre de radio $a$, largo $L$ y resistencia $R$ lleva una corriente $I$. Calcula $\mathbf E$ y $\mathbf B$
en su superficie, el vector de Poynting, y su flujo hacia adentro por la superficie lateral. Compara con $I^2R$.

<details>
<summary>Solución completa</summary>

$E=\frac{V}{L}=\frac{IR}{L}$ a lo largo del alambre; $B=\frac{\mu_0I}{2\pi a}$ rodeándolo. $\mathbf S=\frac1{\mu_0}\mathbf E\times\mathbf B$ apunta radialmente **hacia adentro**, con
$S=\frac{IR}{L}\frac{I}{2\pi a}$. Flujo por la superficie lateral: $S\cdot2\pi aL=I^2R$ ✓. La potencia que se disipa entra por los lados.

</details>

## Errores comunes

- **Creer que la corriente de desplazamiento es una corriente de cargas.** Es un campo eléctrico que cambia; produce campo
  magnético como si fuera una corriente, pero no hay cargas moviéndose entre las placas.
- **Olvidar el signo menos de Faraday** o ponérselo a Ampère-Maxwell. Faraday lleva $-\partial_t\mathbf B$; Ampère-Maxwell, $+\mu_0\varepsilon_0\partial_t\mathbf E$.
- **Pensar que $\mathbf E$ y $\mathbf B$ en una onda están desfasados** (como $q$ e $I$ en un LC). En la onda plana viajera, están **en fase**.
- **Usar la forma integral con superficies que no corresponden:** en Faraday y Ampère la superficie es abierta, con borde $C$; en
  las dos de Gauss, cerrada.

## Quiz

```{quiz} U12 · Ecuaciones de Maxwell
? La corriente de desplazamiento es proporcional a:
- [x] la rapidez de cambio del flujo eléctrico
- [ ] la corriente de conducción :: Entre las placas de un condensador no hay corriente de conducción.
- [ ] el flujo magnético :: Ese aparece en Faraday.
> $I_d=\varepsilon_0\,d\Phi_E/dt$.

? ¿Qué ecuación dice que no existen monopolos magnéticos?
- [x] $\nabla\cdot\mathbf B=0$
- [ ] $\nabla\times\mathbf E=-\partial_t\mathbf B$ :: Esa es Faraday.
- [ ] $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ :: Esa es la de cargas eléctricas.
> No hay fuentes de $\mathbf B$.

? En una onda electromagnética plana en el vacío con $E_0=300$ V/m, ¿cuánto vale $B_0$, en μT? (Usa $c=3\times10^8$ m/s.)
= 1
> $B_0=E_0/c=10^{-6}$ T.

? Para pasar Faraday de la forma integral a la diferencial se usa:
- [x] el teorema de Stokes
- [ ] el teorema de la divergencia :: Ese se usa en las dos leyes de Gauss.
- [ ] el teorema fundamental del cálculo :: Se usa uno de sus "primos" en 3D.
> La circulación de $\mathbf E$ es el flujo de su rotacional.

? ¿Cuáles son ciertas para una onda plana en el vacío? (marca todas)
- [x] $\mathbf E$ y $\mathbf B$ son perpendiculares a la dirección de propagación
- [x] $\mathbf E\times\mathbf B$ apunta en la dirección de propagación
- [ ] $\mathbf E$ y $\mathbf B$ están desfasados un cuarto de período :: Están en fase.
- [x] la energía eléctrica y la magnética son iguales
> $u_E=\frac{\varepsilon_0}{2}E^2=\frac{B^2}{2\mu_0}=u_B$ porque $B=E/c$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Las cuatro (diferencial)</summary>

$\nabla\cdot\mathbf E=\rho/\varepsilon_0$; $\nabla\cdot\mathbf B=0$; $\nabla\times\mathbf E=-\partial_t\mathbf B$; $\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\partial_t\mathbf E$.

</details>

<details>
<summary>🃏 Desplazamiento</summary>

$I_d=\varepsilon_0\frac{d\Phi_E}{dt}$. Necesaria para que Ampère sea compatible con $\nabla\cdot\mathbf J+\partial_t\rho=0$.

</details>

<details>
<summary>🃏 Integral ↔ diferencial</summary>

Superficies cerradas (Gauss): teorema de la divergencia. Curvas cerradas (Faraday, Ampère): Stokes.

</details>

<details>
<summary>🃏 Ondas</summary>

$\nabla^2\mathbf E=\mu_0\varepsilon_0\partial_t^2\mathbf E$; $c=1/\sqrt{\mu_0\varepsilon_0}$; transversal, $\mathbf E\perp\mathbf B$, $B=E/c$, en fase; $n=\sqrt\kappa$.

</details>

<details>
<summary>🃏 Poynting</summary>

$\mathbf S=\frac1{\mu_0}\mathbf E\times\mathbf B$; $\partial_tu+\nabla\cdot\mathbf S=-\mathbf J\cdot\mathbf E$; $\langle S\rangle=\frac12c\varepsilon_0E_0^2$.

</details>

## Para leer más

- **Alonso-Finn**, vol. II: el capítulo de **campos electromagnéticos dependientes del tiempo** (ley de Ampère-Maxwell,
  ecuaciones de Maxwell) y el de **ondas electromagnéticas** (ecuación de onda, energía y vector de Poynting).
- **Marsden-Tromba**: en las aplicaciones del **teorema de Stokes y del teorema de Gauss**, la deducción de las ecuaciones
  de Maxwell en forma diferencial.
- Lecturas estándar que no tienes: Purcell, el capítulo de ecuaciones de Maxwell y ondas electromagnéticas; Griffiths, el
  capítulo de electrodinámica (corriente de desplazamiento) y el de ondas electromagnéticas.
