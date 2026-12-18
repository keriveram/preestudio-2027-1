# Antes de empezar · Electricidad y Magnetismo

**Tiempo estimado:** 2-4 h según el [mini-diagnóstico](diagnostico.ipynb). **Para qué sirve esta página:** entrar a la U01 con la
mecánica, los vectores y las integrales que E&M da por sabidos desde la primera clase, y con el vocabulario y la notación de las
primeras semanas.

## 1. Qué vas a ver y por qué · Esencial

Mecánica Newtoniana te enseñó a predecir el movimiento cuando conoces las fuerzas. E&M estudia **una** fuerza, la electromagnética,
que es la responsable de casi todo lo que ves a tu alrededor: la química, la luz, la electrónica, la fricción y la rigidez de una
mesa. La idea nueva es el **campo**: una carga no empuja a otra "a distancia"; llena el espacio de un campo $\mathbf E$, y el campo empuja a
las demás cargas. Si las cargas se mueven, aparece además un campo $\mathbf B$.

El curso va de la ley de Coulomb (muy parecida a la gravedad de Newton) a las cuatro **ecuaciones de Maxwell**, que contienen toda la
electricidad, el magnetismo y la luz. Por el camino calcularás campos de distribuciones de carga (con integrales), potenciales (con
energía), circuitos (con Kirchhoff) y fenómenos de inducción. Y verás por qué funcionan las cosas que se miden en el laboratorio de
Mediciones Electromagnéticas.

## 2. Lo que necesitas saber · Esencial

<a id="nivel-vectores"></a>

### 2.1 Vectores y componentes

En E&M **todo campo es un vector** y la mitad de los errores son de dirección. Lo que hay que dominar: escribir un vector en componentes,
su magnitud, el **vector unitario** $\hat{\mathbf R}=\mathbf R/|\mathbf R|$, sumar vectores por componentes (nunca sumar magnitudes), y el producto
cruz con la mano derecha. El vector "de la fuente al punto", $\mathbf R=\mathbf r-\mathbf r'$, es la pieza central de la U01.

**Ejercicio N1 ★.** Dos fuerzas de $3$ N: una hacia $+x$ y otra a $120°$ de la primera. ¿Cuál es la fuerza total (magnitud y dirección)?

<details>
<summary>Solución completa</summary>

$(3,0)+(3\cos120°,3\sin120°)=(1.5,\ 2.6)$: magnitud $3$ N, a $60°$. Sumar las magnitudes ($6$ N) sería un error.

</details>

Repaso completo: [mini-repaso de vectores](../modulo0/repasos/vectores.ipynb).

<a id="nivel-energia"></a>

### 2.2 Newton, trabajo y energía potencial

El potencial eléctrico (U03) es la energía potencial de la mecánica, por unidad de carga. Hay que tener frescos: $W=\int\mathbf F\cdot d\mathbf l$; una
fuerza es **conservativa** si su trabajo no depende del camino, y entonces existe $U$ con $W=-\Delta U$ y $\mathbf F=-\nabla U$ (en 1D, $F=-\frac{dU}{dx}$);
conservación de la energía $K+U=$ constante.

**El modelo: la gravedad de Newton.** $F=\frac{Gm_1m_2}{r^2}$ y $U=-\frac{Gm_1m_2}{r}$. La ley de Coulomb tiene **exactamente la misma forma**,
$F=\frac{kq_1q_2}{r^2}$ y $U=\frac{kq_1q_2}{r}$, con dos diferencias: hay cargas de los dos signos (y por eso también repulsión), y es enormemente más fuerte
(entre dos protones, la eléctrica es $10^{36}$ veces la gravitacional). Todo lo que sabes de órbitas, energía de escape y campo
gravitacional se traduce.

**Ejercicio N2 ★★.** Un protón se lanza directo hacia otro protón fijo, desde muy lejos, con $1$ MeV. ¿A qué distancia mínima llega?

<details>
<summary>Pista 1</summary>

Conservación de la energía: toda la cinética se vuelve potencial $\frac{ke^2}{r}$ en el punto de máximo acercamiento.

</details>

<details>
<summary>Solución completa</summary>

$r=\frac{ke^2}{K}=\frac{8.99\times10^9(1.602\times10^{-19})^2}{1.602\times10^{-13}}=1.44\times10^{-15}$ m: el tamaño de un núcleo. Es el mismo cálculo que la altura máxima de
una piedra lanzada hacia arriba.

</details>

Repaso completo: [mini-repaso de Newton y energía](../modulo0/repasos/newton-energia.ipynb).

<a id="nivel-integrales"></a>

### 2.3 Integrales con densidades y simetría

Desde la semana 2 se calculan campos de varillas, anillos y discos: se parte la distribución en pedacitos $dq=\lambda\,dl$, $\sigma\,dA$ o $\rho\,dV$, se
escribe el campo de cada pedacito y se **suma** (integra). Antes de integrar, se usa la **simetría** para ver qué componentes se cancelan:
en el eje de un anillo, las componentes horizontales de lados opuestos se anulan y solo hay que integrar la vertical. Cálculo Integral
llega a la sustitución trigonométrica (que es la que sale aquí) unas semanas después; para eso está el
[kit mínimo de integrales](../modulo0/repasos/kit-integrales.ipynb).

**Ejercicio N3 ★★.** Una varilla de $1$ m tiene densidad de carga $\lambda(x)=2x^2$ μC/m ($0\le x\le1$). Halla su carga. Luego explica por qué, en
cualquier punto de la mediatriz de una varilla **uniforme**, el campo no tiene componente paralela a la varilla.

<details>
<summary>Solución completa</summary>

$Q=\int_0^12x^2dx=\frac23\ \mu$C. Para la varilla uniforme: a cada pedacito a la izquierda del centro le corresponde uno simétrico a la derecha;
sus componentes paralelas a la varilla son opuestas y se cancelan; las perpendiculares se suman. (Con $\lambda=2x^2$ no hay esa simetría.)

</details>

<a id="nivel-aproximaciones"></a>

### 2.4 Unidades, órdenes de magnitud y aproximaciones

Los números de E&M van de $10^{-19}$ C (un electrón) a $10^{9}$ (la constante $k$). Prefijos (p, n, μ, m, k, M) y análisis dimensional:
[mini-repaso de unidades](../modulo0/repasos/unidades-si.ipynb). Y la herramienta favorita para revisar un resultado: **mirar lejos**. Lejos de
cualquier distribución con carga neta $Q$, el campo debe parecerse a $\frac{kQ}{r^2}$; si la carga neta es cero (un dipolo), cae más rápido. Para
verlo hacen falta las aproximaciones $(1+x)^n\approx1+nx$: [mini-repaso de aproximaciones](../modulo0/repasos/aproximaciones.ipynb).

<a id="nivel-coordenadas"></a>

### 2.5 Coordenadas cilíndricas y esféricas (a nivel de dibujo)

Las distribuciones con simetría se describen mejor en otras coordenadas:

- **Cilíndricas** $(s,\phi,z)$: $s$ es la distancia **al eje** $z$ (no al origen), $\phi$ el ángulo alrededor del eje. Para hilos, cilindros y cables.
- **Esféricas** $(r,\theta,\phi)$: $r$ distancia **al origen**, $\theta$ ángulo **desde el eje $z$** (polar), $\phi$ el azimut. Para cargas puntuales, esferas y
  dipolos.

En E&M se usa la convención de física ($\theta$ polar). Cálculo Vectorial usa la de Stewart ($\phi$ polar): ver la tabla de la
[U05 de Vectorial](../vectorial/u05-triples-cambio-variables.ipynb). Por ahora basta con **dibujar**: saber qué es $\hat{\mathbf r}$ (apunta lejos del origen)
y qué es $\hat{\mathbf s}$ (apunta lejos del eje).

**Ejercicio N4 ★.** El punto $(x,y,z)=(3,4,12)$: ¿cuánto valen $s$ (cilíndrica) y $r$ (esférica)? ¿Y $\cos\theta$?

<details>
<summary>Solución completa</summary>

$s=\sqrt{9+16}=5$; $r=\sqrt{9+16+144}=13$; $\cos\theta=\frac zr=\frac{12}{13}$.

</details>

## Visualización: sumar campos y ver la simetría

Dos cargas iguales en $(\pm1,0)$ y un punto de observación $P$ que puedes mover. Se dibujan los campos de la carga de la izquierda (rojo) y de la derecha (azul) y la suma
(negro). Pon $P$ sobre el eje $y$ (la mediatriz): las componentes $x$ se cancelan. Cambia el signo de una carga y mira qué componente se
cancela ahora.

```{code-cell}
:tags: [hide-input]
def dibujar_suma_campos(xP=0.0, yP=1.5, q2=1.0):
    cargas = [(1.0, -1.0, 0.0), (q2, 1.0, 0.0)]
    fig, ax = plt.subplots(figsize=(6.8, 6))
    P = np.array([xP, yP]); total = np.zeros(2)
    for (q, x, y), c in zip(cargas, ["C3", "C0"]):
        R = P - np.array([x, y]); E = q * R / np.linalg.norm(R) ** 3
        total += E
        ax.plot(x, y, "o", ms=14, color="C3" if q > 0 else "C0", mec="k")
        ax.text(x, y - 0.35, f"q = {q:+.0f}", ha="center", fontsize=9)
        ax.annotate("", P + 2 * E, P, arrowprops=dict(arrowstyle="->", color=c, lw=2))
        ax.plot([x, xP], [y, yP], ":", color=c, lw=1)
    ax.annotate("", P + 2 * total, P, arrowprops=dict(arrowstyle="-|>", color="k", lw=3))
    ax.plot(*P, "ks", ms=7)
    ax.axvline(0, color="0.7", ls="--", lw=1)
    ax.set_xlim(-3, 3); ax.set_ylim(-2, 3.5); ax.set_aspect("equal")
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.set_title(f"campo total en P: E_x = {total[0]:+.3f}, E_y = {total[1]:+.3f}  (k = 1; flechas ×2)", fontsize=10)
    plt.show()

dibujar_suma_campos()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_suma_campos, xP=FloatSlider(min=-2.5, max=2.5, step=0.1, value=0.0, description="x de P"),
         yP=FloatSlider(min=-1.5, max=3, step=0.1, value=1.5, description="y de P"),
         q2=Dropdown(options=[1.0, -1.0], description="q₂"));
```

## 3. Glosario de las primeras semanas · Esencial

| Término | Qué significa | Ejemplo |
|---|---|---|
| **carga eléctrica** | propiedad que produce y siente fuerzas eléctricas; se conserva | $e=1.602\times10^{-19}$ C |
| **cuantización** | toda carga libre es múltiplo entero de $e$ | un ion tiene $\pm e$, $\pm2e$… |
| **conductor / aislante** | con o sin cargas libres que se mueven | cobre / vidrio |
| **inducción (electrostática)** | separar cargas de un objeto sin tocarlo | el electróforo de la práctica 1 |
| **carga de prueba** | carga pequeña que mide el campo sin alterarlo | $\mathbf E=\mathbf F/q_0$ |
| **campo eléctrico** | fuerza por unidad de carga en cada punto | $\frac{kq}{r^2}\hat{\mathbf r}$ |
| **principio de superposición** | el campo total es la suma vectorial | dos cargas, dipolo |
| **línea de campo** | curva tangente a $\mathbf E$ en cada punto | las que se trazan en la práctica 2 |
| **densidad lineal de carga $\lambda$** | carga por unidad de largo (C/m) | hilo, varilla, anillo |
| **densidad superficial $\sigma$** | carga por unidad de área (C/m²) | disco, plano, placa |
| **densidad volumétrica $\rho$** | carga por unidad de volumen (C/m³) | esfera maciza |
| **distribución continua** | carga repartida, se integra $dq$ | varilla de largo $L$ |
| **dipolo eléctrico** | dos cargas $\pm q$ separadas $d$; momento $p=qd$ | una molécula de agua |
| **flujo eléctrico** | "cuánto campo atraviesa" una superficie | $\Phi=\iint\mathbf E\cdot d\mathbf a$ |
| **superficie gaussiana** | superficie cerrada imaginaria escogida con simetría | esfera alrededor de una carga |
| **potencial eléctrico** | energía potencial por unidad de carga (V) | $\frac{kq}{r}$ |
| **equipotencial** | superficie de potencial constante | las que se mapean en la práctica 3 |

## 4. Notación que vas a ver · Esencial

| Símbolo | Se lee | Significa |
|---|---|---|
| $\varepsilon_0$ | "épsilon cero" | permitividad del vacío, $8.854\times10^{-12}$ F/m |
| $k=\frac1{4\pi\varepsilon_0}$ | "ka" | constante de Coulomb, $8.99\times10^9$ N·m²/C² |
| $\mu_0$ | "mu cero" | permeabilidad del vacío, $\approx4\pi\times10^{-7}$ T·m/A |
| $\hat{\mathbf r}$, $\hat{\mathbf R}$ | "erre gorro" | vector unitario |
| $\mathbf r'$ | "erre prima" | posición de la fuente (la carga) |
| $\lambda,\ \sigma,\ \rho$ | "lambda, sigma, ro" | densidades lineal, superficial, volumétrica |
| $dq$, $d\mathbf E$ | "de cu", "de E" | carga y campo de un pedacito |
| $\oint_S\mathbf E\cdot d\mathbf a$ | "integral sobre la superficie cerrada" | flujo neto saliente |
| $Q_{\text{enc}}$ | "carga encerrada" | la que está dentro de la superficie gaussiana |
| $\nabla\cdot\mathbf E$, $\nabla\times\mathbf E$ | "divergencia", "rotacional" | ver los kits K2 y K4 |
| $d\mathbf a$, $d\mathbf l$ | "de a vector", "de ele vector" | elemento de área (normal) y de camino |

**Convenciones que confunden:** Griffiths usa una r cursiva para $\mathbf r-\mathbf r'$; aquí se escribe $\mathbf R$. "Potencial" ($V$, en voltios) y "energía
potencial" ($U=qV$, en julios) no son lo mismo. La letra $\rho$ es densidad de carga en E&M, resistividad en circuitos y coordenada radial en
Vectorial: mira el contexto.

## 5. Cómo se ven las dos primeras semanas · Esencial

**Temas:** carga, conductores y aislantes, ley de Coulomb y superposición de cargas puntuales; campo eléctrico, líneas de campo, dipolo;
campos de distribuciones continuas (varilla, anillo, disco). **Tipo de ejercicio:** sumar vectorialmente campos de 2-4 cargas puntuales
(componentes, siempre), y plantear y resolver la integral del campo de una distribución con simetría.

**Ejercicio típico de primera semana, resuelto.** *Cargas de $+2$ nC en $(0,0)$ y $-2$ nC en $(0,0.1$ m$)$. Halla el campo en $P=(0.1,\,0)$ m.*

1. Carga 1: $\mathbf R=(0.1,0)$, $|\mathbf R|=0.1$; $E_1=\frac{k\cdot2\times10^{-9}}{0.01}=1798$ N/C en $+\hat{\mathbf x}$.
2. Carga 2: $\mathbf R=(0.1,-0.1)$, $|\mathbf R|=0.1414$; $|E_2|=\frac{k\cdot2\times10^{-9}}{0.02}=899$ N/C, **hacia la carga** (es negativa): dirección $\frac{(-0.1,0.1)}{0.1414}=(-0.707,0.707)$,
   así que $\mathbf E_2=(-636,\ 636)$ N/C.
3. Total: $\mathbf E=(1162,\ 636)$ N/C, de magnitud $1325$ N/C, a $28.7°$ sobre $+x$.

## 6. Quiz de salida: ¿ya puedo empezar la U01?

```{quiz} Salida · ¿listo para E&M?
? Si una fuerza conservativa hace trabajo positivo sobre un cuerpo, su energía potencial:
- [x] disminuye
- [ ] aumenta :: $W=-\Delta U$.
- [ ] no cambia :: Solo si el trabajo es cero.
> Como una piedra que cae: la gravedad hace trabajo positivo y $U=mgh$ baja.

? Dos fuerzas de $4$ N forman $90°$. ¿Cuál es la magnitud de la suma, en N?
= 4*sqrt(2)
> $\sqrt{4^2+4^2}=5.66$ N.

? Una varilla de $2$ m con densidad uniforme $\lambda=3$ nC/m tiene una carga total, en nC, de:
= 6
> $Q=\lambda L$.

? En coordenadas cilíndricas, $s$ es:
- [x] la distancia al eje $z$
- [ ] la distancia al origen :: Esa es $r$ (esféricas).
- [ ] el ángulo con el eje $z$ :: Ese es $\theta$ (esféricas).
> $s=\sqrt{x^2+y^2}$.

? ¿Cuántos nanocoulombs son $0.5\ \mu$C?
= 500
> $1\ \mu$C $=1000$ nC.
```

Si respondiste bien 4 o 5, empieza la [U01](u01-coulomb-campo.ipynb). Si no, vuelve a la sección que falló.
