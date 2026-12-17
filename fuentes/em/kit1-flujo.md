# K1 · Kit justo a tiempo: flujo

**Tiempo estimado:** 45 min · **Prerrequisitos:** el campo eléctrico de la [U01](u01-coulomb-campo.ipynb).
**Al terminar podrás:** calcular el flujo de un campo a través de una superficie plana o curva,
abierta o cerrada, y entender por qué el flujo de una carga puntual a través de cualquier esfera que
la rodea es $q/\varepsilon_0$.

Esta página es un **resumen para usar ya** en la [U02](u02-gauss.ipynb). La versión completa, con
superficies parametrizadas y todos los detalles, es la
[U09 de Cálculo Vectorial](../vectorial/u09-integrales-superficie.ipynb). Si ya la hiciste, esto es
un repaso de diez minutos: salta a la simulación.

## La idea · 🟢 NÚCLEO

Pon una ventana en un chorro de agua. El volumen que la atraviesa por segundo depende de tres cosas:
la rapidez del agua, el área de la ventana y su **inclinación**. De frente pasa todo; de canto, nada.
Solo cuenta la componente de la velocidad **perpendicular** a la ventana.

El **flujo** de un campo cualquiera, $\mathbf E$ por ejemplo, se define igual, aunque nada "fluya":
mide **cuánto campo atraviesa** una superficie. Si se dibujan las líneas de campo con densidad
proporcional a $|\mathbf E|$, el flujo es (proporcional a) el **número neto de líneas** que cruzan la
superficie. Esa imagen es la ley de Gauss entera.

## 1. Superficie plana en un campo uniforme · 🟢 NÚCLEO

A una superficie plana de área $A$ se le asocia un **vector área** $\mathbf A=A\,\hat{\mathbf n}$, perpendicular
a ella. Para un campo uniforme:

$$
\Phi=\mathbf E\cdot\mathbf A=EA\cos\theta ,
$$

con $\theta$ el ángulo entre $\mathbf E$ y la normal $\hat{\mathbf n}$. Máximo si el campo es perpendicular a la
superficie ($\theta=0$), cero si es paralelo ($\theta=90°$), negativo si atraviesa "al revés". Hay dos
normales posibles ($\pm\hat{\mathbf n}$): escoger una es **orientar** la superficie, y cambiarla cambia el
signo del flujo. Unidades del flujo eléctrico: N·m²/C.

## 2. Superficies curvas y campos no uniformes · 🟢 NÚCLEO

Se parte la superficie en trocitos casi planos de área $dA$ con normal $\hat{\mathbf n}$, se aplica lo anterior
a cada uno y se suma:

$$
\boxed{\ \Phi=\iint_S\mathbf E\cdot\hat{\mathbf n}\,dA=\iint_S\mathbf E\cdot d\mathbf a\ },\qquad d\mathbf a=\hat{\mathbf n}\,dA .
$$

En la práctica casi siempre se usa una de estas superficies, donde $\hat{\mathbf n}$ y $dA$ son fáciles
(notación de física: en la esfera $\theta$ se mide desde el eje $z$ y $\phi$ es el azimut):

| Superficie | Normal hacia afuera $\hat{\mathbf n}$ | $dA$ | Área |
|---|---|---|---|
| esfera de radio $r$ | $\hat{\mathbf r}$ (radial) | $r^2\sin\theta\,d\theta\,d\phi$ | $4\pi r^2$ |
| cilindro (pared) de radio $s$ y largo $L$ | $\hat{\mathbf s}$ (radial desde el eje) | $s\,d\phi\,dz$ | $2\pi sL$ |
| tapa plana | $\pm\hat{\mathbf z}$ | $dx\,dy$ o $s\,ds\,d\phi$ | la de la tapa |

**El truco que se usa siempre.** Si en toda la superficie $\mathbf E$ es perpendicular a ella y tiene la
misma magnitud, $\mathbf E\cdot\hat{\mathbf n}=E$ es constante y sale de la integral: $\Phi=E\cdot(\text{área})$.
Si en una parte $\mathbf E$ es paralelo a la superficie, esa parte aporta cero. La ley de Gauss (U02)
consiste en escoger superficies donde pase eso.

### Ejemplo 1 (carga puntual y esfera centrada)

Carga $q$ en el centro de una esfera de radio $r$. En la esfera, $\mathbf E=\frac{q}{4\pi\varepsilon_0r^2}\hat{\mathbf r}$ es
radial (perpendicular a la superficie) y de magnitud constante:

$$
\Phi=\frac{q}{4\pi\varepsilon_0r^2}\cdot4\pi r^2=\frac{q}{\varepsilon_0} .
$$

**No depende del radio**: el campo se debilita como $1/r^2$ y el área crece como $r^2$. En el lenguaje de
las líneas: todas las líneas que salen de la carga atraviesan cualquier esfera que la rodee.

### Ejemplo 2 (campo uniforme y un cubo)

Un campo uniforme $\mathbf E=E\,\hat{\mathbf x}$ y un cubo de lado $a$ con caras perpendiculares a los ejes. Por la cara
$x=a$ sale $+Ea^2$; por la cara $x=0$ (normal $-\hat{\mathbf x}$) entra: $-Ea^2$; en las otras cuatro el campo es
paralelo a la cara: cero. **Flujo neto: cero.** Lo que entra, sale.

## 3. Superficies cerradas · 🟢 NÚCLEO

Una superficie **cerrada** (esfera, cubo, cilindro con tapas) separa un "adentro" de un "afuera". Por
convención la normal apunta **hacia afuera**, y se escribe $\oint_S\mathbf E\cdot d\mathbf a$. Entonces:

$$
\oint_S\mathbf E\cdot d\mathbf a=(\text{lo que sale})-(\text{lo que entra}).
$$

Con la imagen de las líneas: **solo las cargas de adentro producen flujo neto**. Una carga de afuera
manda líneas que entran por un lado y salen por otro (Ejemplo 2); una carga de adentro manda líneas que
solo salen. La simulación lo muestra.

> 🔗 **Conexión con Cálculo Vectorial.** Esta página es la versión corta de la
> [U09 de Vectorial](../vectorial/u09-integrales-superficie.ipynb) (superficies parametrizadas,
> $d\mathbf a=(\mathbf r_u\times\mathbf r_v)\,du\,dv$, orientación). Que el flujo de una carga puntual sea $q/\varepsilon_0$
> por **cualquier** superficie cerrada que la rodee, y no solo por esferas centradas, se demuestra con el
> teorema de la divergencia en la [U10 de Vectorial](../vectorial/u10-stokes-gauss.ipynb); aquí lo vemos
> numéricamente.

## Simulación: flujo de cargas puntuales por una esfera

Una o dos cargas sobre el eje $x$ y una esfera de radio $R$ centrada en $(x_0,0,0)$. A la izquierda, el
corte $z=0$: las líneas de campo y la esfera, con flechitas en su borde que muestran $\mathbf E\cdot\hat{\mathbf n}$
(rojo: sale; azul: entra; el largo crece con $|\mathbf E\cdot\hat{\mathbf n}|$). A la derecha, el flujo calculado numéricamente sobre **toda** la esfera
(integrando en $\theta$ y $\phi$) comparado con $Q_{\text{enc}}/\varepsilon_0$. Unidades con $\varepsilon_0=1$.

```{code-cell}
:tags: [hide-input]
CONFIGURACIONES = {
    "+q en x = −0.6": [(1.0, -0.6)],
    "dipolo: +q en −0.6, −q en +0.6": [(1.0, -0.6), (-1.0, 0.6)],
    "+q en −0.6 y +q en +0.6": [(1.0, -0.6), (1.0, 0.6)],
    "+2q en −0.6 y −q en +0.6": [(2.0, -0.6), (-1.0, 0.6)],
}

def campo_plano(cargas, X, Y):   # corte z = 0, con ε0 = 1
    Ex, Ey = np.zeros_like(X), np.zeros_like(Y)
    for q, xq in cargas:
        dx = X - xq
        r3 = np.maximum(dx**2 + Y**2, 1e-6) ** 1.5
        Ex += q / (4 * np.pi) * dx / r3
        Ey += q / (4 * np.pi) * Y / r3
    return Ex, Ey

def flujo_esfera(cargas, x0, R, n=400):
    th = (np.arange(n) + 0.5) * np.pi / n              # regla del punto medio en θ y φ
    ph = (np.arange(2 * n) + 0.5) * np.pi / n
    T, P = np.meshgrid(th, ph, indexing="ij")
    nx, ny, nz = np.sin(T) * np.cos(P), np.sin(T) * np.sin(P), np.cos(T)
    X, Y, Z = x0 + R * nx, R * ny, R * nz
    En = 0
    for q, xq in cargas:
        dx = X - xq
        r3 = (dx**2 + Y**2 + Z**2) ** 1.5
        En = En + q / (4 * np.pi) * (dx * nx + Y * ny + Z * nz) / r3
    return np.sum(En * R**2 * np.sin(T)) * (np.pi / n) ** 2   # dA = R² sen θ dθ dφ

def dibujar_flujo_esfera(configuracion="+q en x = −0.6", x0=0.0, R=1.0):
    cargas = CONFIGURACIONES[configuracion]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"width_ratios": [1.6, 1]})
    g = np.linspace(-3, 3, 301)
    X, Y = np.meshgrid(g, g)
    Ex, Ey = campo_plano(cargas, X, Y)
    ax.streamplot(g, g, Ex, Ey, color="0.55", density=1.4, linewidth=0.7, arrowsize=0.8)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(x0 + R * np.cos(t), R * np.sin(t), "k", lw=2)
    ta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    xa, ya = x0 + R * np.cos(ta), R * np.sin(ta)
    Exa, Eya = campo_plano(cargas, xa, ya)
    En = Exa * np.cos(ta) + Eya * np.sin(ta)
    largo = 0.5 * np.sign(En) * np.sqrt(np.abs(En) / max(np.max(np.abs(En)), 1e-9))   # largo ∝ √|E·n|
    for xi, yi, c, s, e in zip(xa, ya, np.cos(ta), np.sin(ta), largo):
        ax.annotate("", xy=(xi + e * c, yi + e * s), xytext=(xi, yi),
                    arrowprops=dict(arrowstyle="->", color="C3" if e > 0 else "C0", lw=1.6))
    for q, xq in cargas:
        dentro = abs(xq - x0) < R
        ax.plot(xq, 0, "o", ms=6 + 3 * abs(q), color="C3" if q > 0 else "C0", mec="k", zorder=5)
        nombre = {1: "+q", -1: "−q", 2: "+2q"}[int(q)]
        ax.text(xq, -0.38, nombre + (" (dentro)" if dentro else ""), ha="center", fontsize=9,
                bbox=dict(fc="w", ec="none", alpha=0.85, pad=1), zorder=6)
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.set_title(f"esfera de radio {R:.1f} centrada en ({x0:.2f}, 0, 0): corte z = 0", fontsize=10)

    phi = flujo_esfera(cargas, x0, R)
    qenc = sum(q for q, xq in cargas if abs(xq - x0) < R)
    barras = ax2.bar(["Φ (numérico)", "Q_enc / ε₀"], [phi, qenc], color=["0.3", "C2"])
    for b, v in zip(barras, [phi, qenc]):
        ax2.text(b.get_x() + b.get_width() / 2, v, f"{v:+.4f}", ha="center",
                 va="bottom" if v >= 0 else "top", fontsize=10)
    ax2.axhline(0, color="k", lw=0.8)
    ax2.set_ylim(-1.6, 2.6)
    ax2.set_ylabel("flujo (en unidades de q/ε₀)")
    ax2.set_title("flujo neto por toda la esfera", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_flujo_esfera()
dibujar_flujo_esfera("dipolo: +q en −0.6, −q en +0.6", x0=0.0, R=1.5)
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_flujo_esfera, configuracion=Dropdown(options=list(CONFIGURACIONES)),
         x0=FloatSlider(min=-2, max=2, step=0.25, value=0, description="x₀"),
         R=FloatSlider(min=0.5, max=2.5, step=0.5, value=1, description="R"));
```

**Para explorar:**

1. Una carga: mueve la esfera y cambia su radio. Mientras la carga esté adentro, el flujo es $1$
   (es decir, $q/\varepsilon_0$), aunque la carga no esté en el centro y las flechitas sean muy desiguales.
   Apenas la carga queda afuera, el flujo es $0$: hay flechas rojas y azules, pero se compensan.
2. Dipolo con una esfera que encierra a las dos cargas (segunda figura): flujo $0$, aunque el campo en
   la esfera **no** es cero: sale por la izquierda y entra por la derecha. Si encierra solo a $+q$
   (por ejemplo $x_0=-1$, $R=1$): flujo $+1$.
3. $+2q$ y $-q$, con las dos adentro: flujo $+1$. El flujo solo "cuenta" la carga neta encerrada.

## Ejercicios

**1 ★.** Un campo uniforme de $500$ N/C atraviesa un rectángulo de $0.2\times0.3$ m². ¿Cuál es el flujo si la
normal del rectángulo forma $0°$, $60°$ y $90°$ con el campo?

<details>
<summary>Solución completa</summary>

$EA=500\cdot0.06=30$ N·m²/C. Con $\cos\theta$: $30$, $15$ y $0$ N·m²/C.

</details>

**2 ★.** Una carga de $2\ \mu$C está en el centro de un cubo de lado $10$ cm. ¿Cuál es el flujo por todo el
cubo? ¿Y por una de sus caras?

<details>
<summary>Pista 1</summary>

Las líneas que salen de la carga atraviesan el cubo igual que atravesarían una esfera. Para una cara,
usa la simetría.

</details>

<details>
<summary>Solución completa</summary>

Total: $\frac{q}{\varepsilon_0}=\frac{2\times10^{-6}}{8.854\times10^{-12}}=2.26\times10^5$ N·m²/C (no depende del tamaño del cubo).
Por simetría, cada una de las seis caras recibe la sexta parte: $3.76\times10^4$ N·m²/C.

</details>

**3 ★★.** Un campo $\mathbf E=E_0\,\hat{\mathbf z}$ uniforme atraviesa un hemisferio de radio $a$ (la "cúpula" $z\ge0$, normal
hacia afuera). ¿Cuál es el flujo? Hazlo sin integrar.

<details>
<summary>Pista 1</summary>

El hemisferio y el disco de la base forman una superficie cerrada sin carga adentro.

</details>

<details>
<summary>Solución completa</summary>

Por el disco de la base (normal hacia afuera, $-\hat{\mathbf z}$) el flujo es $-E_0\pi a^2$. Como el total por la superficie
cerrada es cero, por la cúpula pasa $+E_0\pi a^2$: lo mismo que por su "sombra".

</details>

**4 ★★ ⏭️** *(salta si la simulación ya te convenció).* Una carga $q$ está a una distancia $d$ de un
plano infinito. ¿Qué flujo atraviesa el plano?

<details>
<summary>Solución completa</summary>

La mitad de las líneas que salen de la carga van hacia el plano, y todas lo cruzan (es infinito): $\frac{q}{2\varepsilon_0}$.
(Es el ejercicio 9 de la [U09 de Vectorial](../vectorial/u09-integrales-superficie.ipynb), donde se calcula
integrando.)

</details>

## Errores comunes

- **Usar la magnitud en vez de la componente normal.** El flujo es $\mathbf E\cdot\hat{\mathbf n}\,dA$, no $|\mathbf E|\,dA$. Un
  campo paralelo a la superficie no aporta nada, por intenso que sea.
- **Pensar que flujo cero significa campo cero.** En el Ejemplo 2 y en la esfera que encierra un dipolo
  el flujo neto es cero, pero el campo en la superficie no lo es.

## Quiz

```{quiz} K1 · Flujo
? Una carga $q$ está dentro de una esfera de radio $r$, pero no en el centro. El flujo por la esfera es:
- [x] $q/\varepsilon_0$
- [ ] menor que $q/\varepsilon_0$, porque la carga no está centrada :: Las líneas que salen de la carga cruzan la esfera igual; lo que cambia es dónde.
- [ ] $q/(4\pi\varepsilon_0r^2)$ :: Eso es un campo, no un flujo (y es el de una carga centrada).
> Solo importa la carga encerrada.

? Una carga está **fuera** de una superficie cerrada. El flujo neto por la superficie:
- [x] es cero
- [ ] es positivo si la carga es positiva :: Las líneas entran por un lado y salen por otro.
- [ ] depende de la distancia
> Lo que entra, sale.

? Un campo uniforme $E$ forma $90°$ con la normal de una superficie plana de área $A$. El flujo vale:
= 0
> $EA\cos90°=0$: el campo corre paralelo a la superficie.
```

## Tarjetas de repaso

<details>
<summary>🃏 Definición</summary>

$\Phi=\iint_S\mathbf E\cdot\hat{\mathbf n}\,dA$. Plano en campo uniforme: $EA\cos\theta$. Cuenta líneas netas que cruzan.

</details>

<details>
<summary>🃏 Superficies cerradas</summary>

Normal hacia afuera. Flujo neto = sale − entra. Solo la carga de adentro produce flujo neto.

</details>

<details>
<summary>🃏 Carga puntual</summary>

Por cualquier superficie cerrada que la rodee: $q/\varepsilon_0$. Por una que no la rodee: $0$.

</details>

## Para leer más

- La versión completa: [U09 de Vectorial](../vectorial/u09-integrales-superficie.ipynb) y su simulación de
  flujos por varias superficies.
- **Alonso-Finn**, vol. II (campos y ondas): en el capítulo de **interacción eléctrica**, el **flujo del
  campo eléctrico** antes de la ley de Gauss.
- **Stewart** (*Cálculo de varias variables*): la sección **"Integrales de superficie"**, con el flujo
  eléctrico como ejemplo.
