# U09 · Principio de Hamilton, transformada de Legendre y hamiltoniano

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U07](u07-calculo-variacional.ipynb) (ecuación de Euler y segunda variación), [U06](u06-simetrias-noether.ipynb) (función energía $h$) y la
descomposición $T=T_2+T_1+T_0$ de la [U01](u01-configuracion-ligaduras.ipynb).
**Al terminar podrás:** enunciar el principio de Hamilton y deducir de él las ecuaciones de Lagrange, calcular momentos canónicos, hacer la transformada de
Legendre para pasar de $L(q,\dot q,t)$ a $H(q,p,t)$, decidir por separado si $H$ se conserva y si $H$ es la energía, y usar coordenadas ignorables para reducir un
problema.

## La idea · 🟢 NÚCLEO

Hasta ahora las ecuaciones de Lagrange salieron de D'Alembert, es decir, de Newton. El **principio de Hamilton** las pone como punto de partida: de todos los
caminos $q(t)$ que salen de una configuración en $t_1$ y llegan a otra en $t_2$, el sistema sigue aquel para el cual la **acción**

$$
S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt
$$

es estacionaria. Las ecuaciones de Lagrange son simplemente las ecuaciones de Euler de la [U07](u07-calculo-variacional.ipynb) para este funcional. La mecánica queda reducida a escoger un
escalar $L$, y por eso el mismo principio sirve para campos, relatividad y (con otra interpretación) mecánica cuántica.

La segunda parte de la unidad cambia de variables: en vez de posiciones y velocidades, posiciones y **momentos**. La herramienta es la transformada de Legendre,
y el resultado es el **hamiltoniano** $H(q,p,t)$, la función que ya apareció como $h$ en la U06. Aquí se responde con calma la pregunta que quedó pendiente: ¿cuándo es $H$
la energía?

## 1. El principio de Hamilton · 🟢 NÚCLEO

Compara el camino real $q(t)$ con caminos vecinos $q(t)+\varepsilon\eta(t)$ que tienen **los mismos extremos en el tiempo**: $\eta(t_1)=\eta(t_2)=0$. El cálculo de la U07, con $x\to t$, $y\to q$
y $f\to L$, da

$$
\delta S=\int_{t_1}^{t_2}\sum_j\left(\frac{\partial L}{\partial q_j}-\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}\right)\eta_j\,dt=0\qquad\Longleftrightarrow\qquad\frac{d}{dt}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=0 .
$$

$$
\boxed{\ \delta\int_{t_1}^{t_2}L\,dt=0\ }
$$

Tres consecuencias:

- **No depende de las coordenadas.** $S$ es un número que no sabe en qué coordenadas se calculó; por eso las ecuaciones de Lagrange tienen la misma forma en
  cualquier sistema de coordenadas generalizadas.
- **No pide fuerzas de ligadura**: los caminos que se comparan ya cumplen las ligaduras holónomas.
- **Estacionaria, no mínima.** Para tiempos cortos la acción es mínima; para tiempos largos puede ser un punto de silla (la condición de Jacobi de la U07 y la
  simulación de la sección 5).

¿Por qué $L=T-V$ y no otra cosa? Porque da las ecuaciones de Newton. Para sistemas nuevos se adivina un $L$ con las simetrías correctas (las de la [U06](u06-simetrias-noether.ipynb)) y se
comprueba que da lo que se mide. Así se obtuvo el lagrangiano de la carga en la [U05](u05-lagrangiano-em.ipynb).

## 2. Momentos canónicos y transformada de Legendre · 🟢 NÚCLEO

Los momentos canónicos son $p_j=\frac{\partial L}{\partial\dot q_j}$. La idea es usar $(q,p)$ como variables en lugar de $(q,\dot q)$. Para cambiar de variable sin perder información se usa la
**transformada de Legendre**.

**En una variable.** Sea $f(v)$ convexa ($f''>0$). Su pendiente $p=f'(v)$ crece con $v$, así que se puede despejar $v(p)$. La transformada es

$$
g(p)=p\,v(p)-f\big(v(p)\big) .
$$

Geométricamente: la recta tangente a $f$ con pendiente $p$ corta el eje vertical en $-g(p)$. Y la transformada se deshace a sí misma: $g'(p)=v$. Con $f=\frac12mv^2$, $p=mv$ y
$g=\frac{p^2}{2m}$: la energía cinética escrita con el momento.

**En mecánica.** Con $p_j=\frac{\partial L}{\partial\dot q_j}$ despejadas como $\dot q_j(q,p,t)$ (esto exige que la matriz $\frac{\partial^2L}{\partial\dot q_i\partial\dot q_j}$ sea invertible, como en todos los sistemas del curso),

$$
\boxed{\ H(q,p,t)=\sum_jp_j\dot q_j-L\ }
$$

con las $\dot q$ reemplazadas por su expresión en $p$. Es la función $h$ de la U06, pero escrita en las variables correctas. Sus derivadas son las de la transformada:
$\frac{\partial H}{\partial p_j}=\dot q_j$, $\frac{\partial H}{\partial q_j}=-\frac{\partial L}{\partial q_j}$ y $\frac{\partial H}{\partial t}=-\frac{\partial L}{\partial t}$. De ahí salen, en la [U10](u10-ecuaciones-hamilton.ipynb), las ecuaciones de Hamilton.

```{code-cell}
:tags: [hide-input]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.3))
v = np.linspace(-0.97, 0.97, 400)
L = -np.sqrt(1 - v**2)
v0 = 0.6; p0 = v0 / np.sqrt(1 - v0**2); H0 = np.sqrt(1 + p0**2)
a1.plot(v, L, "C0", lw=2.2, label="L(v) = −√(1 − v²)  (partícula libre relativista, m = c = 1)")
vv = np.linspace(-0.2, 1.0, 50)
a1.plot(vv, -H0 + p0 * vv, "C3", lw=1.6, ls="--", label=f"tangente de pendiente p = {p0:.2f}")
a1.plot(v0, -np.sqrt(1 - v0**2), "o", color="C3", ms=7)
a1.plot(0, -H0, "s", color="k", ms=7); a1.annotate("corta en −H(p)", xy=(0, -H0), xytext=(0.05, -1.45), fontsize=9,
                                                    arrowprops=dict(arrowstyle="->", color="k"))
a1.axvline(0, color="0.6", lw=0.8); a1.set_xlim(-1, 1.05); a1.set_ylim(-1.6, 0.25)
a1.set_xlabel("v / c"); a1.set_ylabel("L / (m c²)"); a1.legend(fontsize=8, loc="upper left")
a1.set_title("transformada de Legendre: la tangente de pendiente p", fontsize=10)
p = np.linspace(-3, 3, 400)
a2.plot(p, np.sqrt(1 + p**2), "C1", lw=2.2, label="H(p) = √(1 + p²): la energía relativista")
a2.plot(p, 1 + p**2 / 2, "0.5", lw=1.4, ls=":", label="1 + p²/2: el límite newtoniano")
a2.plot(p0, H0, "o", color="C3", ms=7)
a2.set_xlabel("p / (m c)"); a2.set_ylabel("H / (m c²)"); a2.set_ylim(0.8, 3.4); a2.legend(fontsize=8, loc="upper center")
a2.set_title("el resultado: H como función del momento", fontsize=10)
plt.tight_layout(); plt.show()
```

El ejemplo de la figura es la partícula libre relativista, $L=-mc^2\sqrt{1-v^2/c^2}$ (la [U05](u05-lagrangiano-em.ipynb), sección 7). Su momento es $p=\gamma mv$, que crece sin límite cuando $v\to c$, y la
transformada da $H=\sqrt{p^2c^2+m^2c^4}$: la energía de la relatividad especial, que para $p\ll mc$ es $mc^2+\frac{p^2}{2m}$.

## 3. ¿Cuándo es $H$ la energía? · 🟢 NÚCLEO

Son **dos preguntas distintas**, con respuestas independientes.

**¿Se conserva $H$?** Sí, si $L$ no depende explícitamente de $t$: $\frac{dH}{dt}=\frac{\partial H}{\partial t}=-\frac{\partial L}{\partial t}$ (U06).

**¿Es $H=T+V$?** Con $V$ independiente de las velocidades, escribe la energía cinética como en la [U01](u01-configuracion-ligaduras.ipynb): $T=T_2+T_1+T_0$, con $T_2$ cuadrática en las $\dot q$, $T_1$ lineal y $T_0$
sin ellas. Por el teorema de Euler de las funciones homogéneas, $\sum_j\dot q_j\frac{\partial T_k}{\partial\dot q_j}=k\,T_k$, así que

$$
H=\sum_j\dot q_j\frac{\partial L}{\partial\dot q_j}-L=(2T_2+T_1)-(T_2+T_1+T_0-V)=\boxed{\ T_2-T_0+V\ }
$$

$H=T+V$ exactamente cuando $T_1=T_0=0$, es decir, cuando las posiciones $\mathbf r_i(q)$ **no dependen explícitamente del tiempo** (ligaduras esclerónomas y coordenadas que no se mueven).

| | $H=E$ | $H\neq E$ |
|---|---|---|
| **$H$ se conserva** | péndulo, Atwood, fuerza central | cuenta en un aro que gira con $\omega$ fija: $H=T_2-T_0+V$ |
| **$H$ no se conserva** | oscilador con resorte $k(t)$ (simulación de la U06) | péndulo de Kapitza; péndulo con hilo que se recoge |

Dos advertencias. Primera: $H$ **depende de las coordenadas**. Una partícula libre descrita desde un sistema que gira tiene $H\neq E$, y en el sistema inercial $H=E$; en los dos casos se
conserva, pero son cantidades distintas. Segunda: con potenciales que dependen de la velocidad, como el de la carga, se recalcula todo: para $L=\frac12mv^2-q\phi+q\mathbf v\cdot\mathbf A$ sale
$H=\frac12mv^2+q\phi=\frac{(\mathbf p-q\mathbf A)^2}{2m}+q\phi$. El campo magnético no aparece en la energía, porque no hace trabajo.

## 4. Coordenadas ignorables e integrales primeras · 🟢 NÚCLEO

Una coordenada cíclica (o **ignorable**) en $L$ también lo es en $H$, porque $\frac{\partial H}{\partial q_k}=-\frac{\partial L}{\partial q_k}=0$. En $H$ la ventaja es completa: su momento es una constante $p_k=\alpha$ que
entra como un **número** en $H$, y el problema pierde de golpe dos variables, $q_k$ y $p_k$. En $L$, en cambio, $\dot q_k$ sigue apareciendo.

**Ejemplo (fuerza central).** Con $L=\frac12m(\dot r^2+r^2\dot\varphi^2)-V(r)$: $p_r=m\dot r$, $p_\varphi=mr^2\dot\varphi$, y

$$
H=\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}+V(r) .
$$

$\varphi$ es ignorable: $p_\varphi=\ell$ constante, y queda un problema de una dimensión con el **potencial efectivo** $V(r)+\frac{\ell^2}{2mr^2}$, con el signo correcto. Compara con el error
común de la [U03](u03-euler-lagrange.ipynb): reemplazar $\dot\varphi$ en el lagrangiano da el término centrífugo con el signo cambiado. En $H$ el reemplazo es legítimo, porque $p_\varphi$ es una de sus
variables. Este es el punto de partida de la [U11](u11-fuerza-central.ipynb).

**Integrales primeras.** Son las funciones de $(q,p)$ que se conservan: $H$ si no depende del tiempo, cada momento de una coordenada ignorable, y las de Noether en
general. Con $n$ grados de libertad, si hay $n$ integrales primeras independientes (y compatibles entre sí), el problema se resuelve con integrales: es
**integrable**. La fuerza central (2 grados, $H$ y $p_\varphi$) lo es; el péndulo doble (2 grados, solo $H$) no, y por eso es caótico.

## 5. Simulación: el paisaje de la acción · 🟢 NÚCLEO

Un oscilador ($m=1$, $\omega=2\pi$, período $1$) sigue el camino real $x(t)=\cos\omega t$ entre $t=0$ y $t=T$. A ese camino se le suman dos deformaciones que respetan los extremos,
$\varepsilon_1\sin\frac{\pi t}T$ y $\varepsilon_2\sin\frac{2\pi t}T$, y se calcula la acción. A la derecha, el mapa de $S(\varepsilon_1,\varepsilon_2)-S_{\text{real}}$: el camino real está siempre en un punto **estacionario**
(el centro), pero según la duración $T$ ese punto es un mínimo, un punto de silla o un máximo en estas dos direcciones.

```{code-cell}
:tags: [hide-input]
def accion(T, e1, e2, n=1500):
    w = 2 * np.pi
    t = np.linspace(0, T, n)
    x = np.cos(w * t) + e1 * np.sin(np.pi * t / T) + e2 * np.sin(2 * np.pi * t / T)
    v = -w * np.sin(w * t) + e1 * np.pi / T * np.cos(np.pi * t / T) + e2 * 2 * np.pi / T * np.cos(2 * np.pi * t / T)
    integrar = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
    return t, x, integrar(0.5 * v**2 - 0.5 * w**2 * x**2, t)

def dibujar_accion(T=0.4, e1=0.3, e2=0.0):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1.3, 1]})
    t, x0, S0 = accion(T, 0, 0)
    t, x, S = accion(T, e1, e2)
    a1.plot(t, x0, "k", lw=2.2, label=f"camino real: S = {round(S0, 3) + 0.0:.3f}")
    a1.plot(t, x, "C0", lw=1.8, label=f"camino variado: S = {round(S, 3) + 0.0:.3f}")
    a1.plot([0, T], [x0[0], x0[-1]], "o", color="C3", ms=7, label="extremos fijos")
    a1.set_xlabel("t (períodos)"); a1.set_ylabel("x"); a1.legend(fontsize=8, loc="lower left")
    a1.set_title(f"duración T = {T:.2f} períodos", fontsize=10)
    E = np.linspace(-0.5, 0.5, 41)
    Z = np.array([[accion(T, a, b, 400)[2] - S0 for a in E] for b in E])
    lim = np.max(np.abs(Z))
    cs = a2.contourf(E, E, Z, levels=np.linspace(-lim, lim, 21), cmap="RdBu_r")
    a2.contour(E, E, Z, levels=[0], colors="k", linewidths=0.8)
    fig.colorbar(cs, ax=a2, label="S − S_real")
    a2.plot(0, 0, "k+", ms=12, mew=2); a2.plot(e1, e2, "o", color="C0", mec="k", ms=8)
    c1, c2 = 1 / T**2 - 4, 4 / T**2 - 4
    tipo = "mínimo" if c1 > 0 and c2 > 0 else ("máximo" if c1 < 0 and c2 < 0 else "punto de silla")
    a2.set_xlabel("ε₁ (deformación con una joroba)"); a2.set_ylabel("ε₂ (deformación con dos jorobas)")
    a2.set_title(f"el camino real es un {tipo}", fontsize=10); a2.set_aspect("equal")
    plt.tight_layout(); plt.show()

dibujar_accion()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_accion, T=FloatSlider(min=0.2, max=1.4, step=0.05, value=0.4, description="T (períodos)"),
         e1=FloatSlider(min=-0.5, max=0.5, step=0.02, value=0.3, description="ε₁"),
         e2=FloatSlider(min=-0.5, max=0.5, step=0.02, value=0, description="ε₂"));
```

**Para explorar:**

1. Con $T=0.4$ períodos, cualquier deformación aumenta la acción: el mapa es un "tazón" y el camino real es un mínimo.
2. Pasa $T$ de medio período: la dirección $\varepsilon_1$ se vuelve de bajada (punto de silla). Con $T$ mayor que un período, también $\varepsilon_2$: en este corte es un máximo.
3. Lo que cambia de signo en cada dirección es $\frac{k^2\pi^2}{T^2}-\omega^2$ (ejercicio 10): la deformación con $k$ jorobas deja de subir la acción cuando $T$ pasa de $\frac k2$ períodos. Son los
   puntos conjugados de la U07.

## 6. El routhiano · 🔵 PROFUNDIZACIÓN

A veces conviene un híbrido: tratar las coordenadas ignorables con $H$ (para que su momento sea un número) y las demás con $L$. Si $q_n$ es ignorable, el **routhiano**

$$
R(q_1,\dots,q_{n-1},\dot q_1,\dots,\dot q_{n-1};p_n)=L-p_n\dot q_n
$$

(con $\dot q_n$ escrito en términos de $p_n$) cumple las ecuaciones de Lagrange en las $n-1$ coordenadas restantes, con $p_n$ como constante. Para la fuerza central,
$R=\frac12m\dot r^2-\frac{\ell^2}{2mr^2}-V(r)$: un lagrangiano de una dimensión con el potencial efectivo **con el signo correcto**. Es la forma correcta de hacer lo que el error común de la
U03 hacía mal: la resta $-p_n\dot q_n$ es la que voltea el signo.

## Ejercicios

**1 ★.** Halla $p$ y $H$ para el oscilador $L=\frac12m\dot x^2-\frac12kx^2$ y para el péndulo $L=\frac12m\ell^2\dot\theta^2+mg\ell\cos\theta$.

<details>
<summary>Solución completa</summary>

Oscilador: $p=m\dot x$, $H=\frac{p^2}{2m}+\frac12kx^2$. Péndulo: $p_\theta=m\ell^2\dot\theta$, $H=\frac{p_\theta^2}{2m\ell^2}-mg\ell\cos\theta$. Los dos son $T+V$: ligaduras esclerónomas.

</details>

**2 ★.** Una partícula libre en polares: halla $p_r$, $p_\varphi$ y $H$. ¿Qué coordenada es ignorable?

<details>
<summary>Solución completa</summary>

$p_r=m\dot r$, $p_\varphi=mr^2\dot\varphi$, $H=\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}$. $\varphi$ es ignorable: $p_\varphi$ es el momento angular, constante.

</details>

**3 ★★.** Para el péndulo esférico, $L=\frac12m\ell^2(\dot\theta^2+\sin^2\theta\,\dot\phi^2)+mg\ell\cos\theta$, halla $H(\theta,\phi,p_\theta,p_\phi)$ y las integrales primeras.

<details>
<summary>Solución completa</summary>

$p_\theta=m\ell^2\dot\theta$, $p_\phi=m\ell^2\sin^2\theta\,\dot\phi$, $H=\frac{p_\theta^2}{2m\ell^2}+\frac{p_\phi^2}{2m\ell^2\sin^2\theta}-mg\ell\cos\theta$. Integrales: $H=E$ y $p_\phi$. Con dos grados de libertad y dos integrales, es integrable; el
segundo término es el potencial efectivo del ejercicio 8 de la U06.

</details>

**4 ★★.** Para la cuenta en el aro que gira, halla $H(\theta,p_\theta)$ y comprueba que es $T_2-T_0+V$. ¿Se conserva? ¿Es la energía?

<details>
<summary>Solución completa</summary>

$p_\theta=mR^2\dot\theta$, $H=\frac{p_\theta^2}{2mR^2}-\frac12mR^2\omega^2\sin^2\theta-mgR\cos\theta$. Es $T_2-T_0+V$ con $T_2=\frac12mR^2\dot\theta^2$ y $T_0=\frac12mR^2\omega^2\sin^2\theta$. Se conserva ($L$ no depende de $t$), pero no es $E$.

</details>

**5 ★★.** Una carga en $B\hat{\mathbf z}$ uniforme, gauge simétrico, en polares (en el plano): halla $H(r,p_r,p_\varphi)$ y muestra que vale $\frac12mv^2$.

<details>
<summary>Solución completa</summary>

$p_\varphi=mr^2\dot\varphi+\frac12qBr^2$, así que $\dot\varphi=\frac{p_\varphi-\frac12qBr^2}{mr^2}$, y $H=\frac{p_r^2}{2m}+\frac{\left(p_\varphi-\frac12qBr^2\right)^2}{2mr^2}$. Reemplazando, $H=\frac12m\dot r^2+\frac12mr^2\dot\varphi^2=\frac12mv^2$: el término $T_1$ del
potencial magnético desaparece, como debe ser.

</details>

**6 ★★.** Haz la transformada de Legendre de $L=-mc^2\sqrt{1-v^2/c^2}-V(x)$ y comprueba el límite $v\ll c$.

<details>
<summary>Solución completa</summary>

$p=\frac{mv}{\sqrt{1-v^2/c^2}}$, de donde $v=\frac{pc}{\sqrt{p^2+m^2c^2}}$. Entonces $H=pv-L=\sqrt{p^2c^2+m^2c^4}+V$. Para $p\ll mc$, $H\approx mc^2+\frac{p^2}{2m}+V$.

</details>

**7 ★★.** Una partícula libre va de $x_1$ en $t_1$ a $x_2$ en $t_2$. Calcula la acción del camino real y muestra que cualquier otro camino con los mismos extremos tiene más acción.

<details>
<summary>Pista 1</summary>

Escribe el camino como el real más $\eta(t)$ y expande $\int\frac12m(\dot x_{\text{real}}+\dot\eta)^2dt$. El término cruzado tiene $\int\dot\eta\,dt$.

</details>

<details>
<summary>Solución completa</summary>

El real tiene velocidad constante $u=\frac{x_2-x_1}{t_2-t_1}$ y $S=\frac{m(x_2-x_1)^2}{2(t_2-t_1)}$. Con $x=x_{\text{real}}+\eta$: $S=S_{\text{real}}+mu\int\dot\eta\,dt+\frac m2\int\dot\eta^2dt$. El término del medio es $mu[\eta]_{t_1}^{t_2}=0$ y el
último es positivo si $\eta\neq0$. Sin potencial, la acción siempre es un mínimo.

</details>

**8 ★★ ⏭️** *(un caso de la tabla).* Clasifica en la tabla de la sección 3: (a) una partícula en un potencial $V(x)$; (b) la Atwood con polea de masa; (c) la carga con resorte en
un campo magnético de la U05.

<details>
<summary>Solución completa</summary>

(a) y (b): $H=E$ y se conserva. (c) $H=\frac12mv^2+\frac12m\omega_0^2r^2$, que es $E$ (el campo no hace trabajo) y se conserva.

</details>

**9 ★★★.** Un péndulo cuyo hilo se recoge con una ley dada $\ell(t)$ (ejercicio 7 de la U03). Halla $H$, identifica $T_2$, $T_1$ y $T_0$, y di si $H$ es la energía y si se conserva.

<details>
<summary>Solución completa</summary>

$T=\frac12m(\dot\ell^2+\ell^2\dot\theta^2)$: $T_2=\frac12m\ell^2\dot\theta^2$, $T_1=0$, $T_0=\frac12m\dot\ell^2$. $H=\frac{p_\theta^2}{2m\ell^2}-\frac12m\dot\ell^2-mg\ell\cos\theta$, que no es $E$ (le falta $2T_0$) y no se conserva, porque $\ell$
y $\dot\ell$ dependen de $t$. Es la última casilla de la tabla.

</details>

**10 ★★★.** Para el oscilador de la simulación con la deformación $\varepsilon\eta$, $\eta=\sin\frac{k\pi t}T$, muestra que $S=S_{\text{real}}+\frac{m\varepsilon^2T}4\left(\frac{k^2\pi^2}{T^2}-\omega^2\right)$. ¿Para qué $T$ deja de ser mínimo en
la dirección $k$?

<details>
<summary>Solución completa</summary>

Como el camino real es estacionario, el término lineal en $\varepsilon$ se anula, y queda $\frac{m\varepsilon^2}2\int_0^T(\dot\eta^2-\omega^2\eta^2)dt$. Con $\int_0^T\cos^2\frac{k\pi t}T\,dt=\int_0^T\sin^2\frac{k\pi t}T\,dt=\frac T2$, sale la fórmula. Deja de ser
mínimo en la dirección $k$ cuando $T>\frac{k\pi}\omega$, es decir, $\frac k2$ períodos.

</details>

## Errores comunes

- **Escribir $H$ en función de $\dot q$.** $H$ es una función de $q$ y $p$: hay que despejar las velocidades. Con $\dot q$ es la función $h$, numéricamente igual pero inútil
  para las ecuaciones de Hamilton.
- **Suponer que $H=E$ siempre.** Solo si las posiciones no dependen explícitamente de $t$ (y $V$ no depende de las velocidades).
- **Suponer que $H$ se conserva siempre que es la energía, o al revés.** Son preguntas independientes (la tabla de la sección 3).
- **Variar también los extremos.** En el principio de Hamilton, los caminos comparados empiezan y terminan en las mismas configuraciones y en los mismos instantes.
- **Llamar "principio de mínima acción" a algo que es estacionario.** Es mínima solo para tiempos cortos.

## Quiz

```{quiz} U09 · Principio de Hamilton y hamiltoniano
? El principio de Hamilton dice que el movimiento real
- [x] hace estacionaria la acción $\int L\,dt$ entre caminos con los mismos extremos
- [ ] hace mínima la energía :: La energía no se minimiza; la acción es estacionaria.
- [ ] hace mínimo el tiempo de recorrido :: Ese es el principio de Fermat para la luz.
> Sus ecuaciones de Euler son las de Lagrange.

? Para $L=\frac12m\dot x^2-V(x)$, el hamiltoniano es
- [x] $\frac{p^2}{2m}+V(x)$
- [ ] $\frac12m\dot x^2-V(x)$ :: Ese es $L$.
- [ ] $\frac{p^2}{2m}-V(x)$ :: $H=p\dot x-L$ cambia el signo de $V$.
> Con $p=m\dot x$: $H=p\dot x-L$.

? Si $T=T_2+T_1+T_0$ y $V$ no depende de las velocidades, $H$ es
- [x] $T_2-T_0+V$
- [ ] $T+V$ siempre :: Solo si $T_1=T_0=0$.
- [ ] $T_2+T_1+V$ :: $T_1$ se cancela y $T_0$ cambia de signo.
> Por Euler, $\sum\dot q\,\partial_{\dot q}T=2T_2+T_1$.

? Una cuenta en un aro que gira con $\omega$ constante. ¿Qué afirmación es correcta?
- [x] $H$ se conserva pero no es la energía
- [ ] $H$ es la energía y se conserva :: El aro que gira hace la ligadura reónoma: $T_0\neq0$.
- [ ] $H$ no se conserva :: $L$ no depende explícitamente de $t$.
> $H=T_2-T_0+V$.

? Para el oscilador de la simulación ($\omega=2\pi$), ¿a partir de qué duración, en períodos, el camino real deja de ser mínimo en la dirección con dos jorobas ($k=2$)?
= 1 ~ 0.01
> $T>\frac{k\pi}\omega=\frac{2\pi}{2\pi}=1$ período.

? En $H=\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}+V(r)$, ¿por qué se puede reemplazar $p_\varphi$ por una constante?
- [x] Porque $\varphi$ es ignorable y $p_\varphi$ es una de las variables de $H$
- [ ] Porque $p_\varphi$ es pequeño :: No hace falta que lo sea.
- [ ] No se puede; da el signo equivocado :: Eso pasa al reemplazar $\dot\varphi$ en $L$, no en $H$.
> $\dot p_\varphi=-\partial H/\partial\varphi=0$.
```

## Tarjetas de repaso

<details>
<summary>🃏 Principio de Hamilton</summary>

$\delta\int_{t_1}^{t_2}L\,dt=0$ con $q(t_1)$, $q(t_2)$ fijos $\iff$ Euler-Lagrange. Estacionario: mínimo solo para tiempos cortos (oscilador: hasta $\frac k2$ períodos en la dirección $k$).

</details>

<details>
<summary>🃏 Transformada de Legendre</summary>

$p=\partial L/\partial\dot q$; $H(q,p,t)=\sum p\dot q-L$ con $\dot q(q,p)$. $\partial_pH=\dot q$, $\partial_qH=-\partial_qL$, $\partial_tH=-\partial_tL$. Relativista: $H=\sqrt{p^2c^2+m^2c^4}$.

</details>

<details>
<summary>🃏 H y la energía</summary>

$H=T_2-T_0+V$. $H=E$ si $\mathbf r(q)$ no depende de $t$. $H$ se conserva si $\partial_tL=0$. Preguntas independientes: aro que gira (se conserva, $\neq E$), resorte $k(t)$ ($=E$, no se conserva).

</details>

<details>
<summary>🃏 Ignorables en H</summary>

$\partial H/\partial q_k=0\Rightarrow p_k=\alpha$ constante, que entra como número: el problema pierde dos variables. Fuerza central: $V_{\text{ef}}=V+\frac{\ell^2}{2mr^2}$ con el signo correcto.

</details>

<details>
<summary>🃏 Carga en campos</summary>

$H=\frac{(\mathbf p-q\mathbf A)^2}{2m}+q\phi=\frac12mv^2+q\phi$. El campo magnético no entra en la energía.

</details>

## Para leer más

- **Goldstein** (en el Drive): el segundo capítulo, en la sección del **principio de Hamilton**, y el capítulo de las ecuaciones de Hamilton, en las secciones de
  la **transformada de Legendre**, las coordenadas cíclicas y el routhiano.
- **Kleppner-Kolenkow**: el apéndice o capítulo de relatividad, para comparar $H=\sqrt{p^2c^2+m^2c^4}$ con la deducción de la energía relativista.
- Lecturas estándar que no tienes: Landau y Lifshitz, *Mecánica*, el primer capítulo (el principio de mínima acción como punto de partida); Feynman, *Lectures on
  Physics*, volumen II, la lección especial sobre el principio de mínima acción.
