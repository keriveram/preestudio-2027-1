# U06 · Simetrías y leyes de conservación

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [U03](u03-euler-lagrange.ipynb) (momento generalizado y coordenadas cíclicas) y [U05](u05-lagrangiano-em.ipynb) (cambio de gauge).
**Al terminar podrás:** reconocer coordenadas cíclicas y elegir coordenadas en las que una simetría se vea, mostrar que dos lagrangianos que difieren en una
derivada total dan las mismas ecuaciones, enunciar y usar el teorema de Noether para traslaciones, rotaciones y simetrías mixtas, y obtener la
conservación de la función energía $h$ de un lagrangiano que no depende del tiempo.

## La idea · 🟢 NÚCLEO

¿Por qué se conserva el momento lineal? Newton diría: por la tercera ley. Lagrange y Noether dan otra respuesta, más profunda: porque **el espacio es
igual en todas partes**. Si mover todo el sistema un poco no cambia el lagrangiano, hay una cantidad que no cambia en el tiempo. Cada simetría continua
da una ley de conservación:

| Simetría del lagrangiano | Cantidad conservada |
|---|---|
| traslación en el espacio | momento lineal |
| rotación | momento angular |
| traslación en el tiempo | energía (la función $h$) |
| traslación en $z$ más rotación (simetría de hélice) | una combinación $p_\varphi+c\,p_z$ |

La versión más simple ya se vio: si $L$ no tiene una coordenada, su momento se conserva. El teorema de Noether generaliza eso a simetrías que no
coinciden con ninguna coordenada, y dice cómo construir la cantidad conservada.

## 1. Coordenadas cíclicas · 🟢 NÚCLEO

Si $\frac{\partial L}{\partial q_k}=0$, la ecuación de $q_k$ es $\frac{d}{dt}\frac{\partial L}{\partial\dot q_k}=0$: el **momento conjugado** $p_k=\frac{\partial L}{\partial\dot q_k}$ se conserva. Ejemplos de las unidades anteriores:

| Sistema | Cíclica | Se conserva |
|---|---|---|
| partícula libre en cartesianas | $x,y,z$ | $m\dot x$, $m\dot y$, $m\dot z$ |
| fuerza central en polares | $\varphi$ | $mr^2\dot\varphi$ |
| péndulo esférico | $\phi$ | $m\ell^2\sin^2\theta\,\dot\phi$ |
| péndulo sobre un carrito | $x$ | $(M+m)\dot x+m\ell\dot\theta\cos\theta$ |
| carga en $B\hat{\mathbf z}$, gauge simétrico | $\varphi$ | $mr^2\dot\varphi+\frac12qBr^2$ |

Que una coordenada sea cíclica depende de **las coordenadas que uno elija**. En cartesianas, la fuerza central no tiene ninguna cíclica; en polares, sí. Por eso
conviene escoger coordenadas que se adapten a la simetría: el sistema se reduce, porque cada momento conservado es un número fijo y la coordenada
cíclica sale de una integral al final. Con $p_\varphi=\ell_z$ fijo, la fuerza central queda como un problema de una sola variable, $r$ ([U11](u11-fuerza-central.ipynb)).

## 2. Lagrangianos equivalentes e invariancia gauge · 🟢 NÚCLEO

Si $F(q,t)$ es cualquier función de las coordenadas y el tiempo, los lagrangianos $L$ y

$$
L'=L+\frac{dF}{dt},\qquad\frac{dF}{dt}=\sum_j\frac{\partial F}{\partial q_j}\dot q_j+\frac{\partial F}{\partial t},
$$

dan **las mismas** ecuaciones de movimiento. La prueba es una cuenta: con $G=\frac{dF}{dt}$, $\frac{\partial G}{\partial\dot q_j}=\frac{\partial F}{\partial q_j}$, así que $\frac{d}{dt}\frac{\partial G}{\partial\dot q_j}=\frac{d}{dt}\frac{\partial F}{\partial q_j}$, y también
$\frac{\partial G}{\partial q_j}=\frac{\partial}{\partial q_j}\frac{dF}{dt}=\frac{d}{dt}\frac{\partial F}{\partial q_j}$ (las derivadas parciales conmutan). La expresión de Euler-Lagrange de $G$ es idénticamente cero.

Tres apariciones de esta libertad:

- **Gauge electromagnético** ([U05](u05-lagrangiano-em.ipynb)): $\mathbf A\to\mathbf A+\nabla\chi$, $\phi\to\phi-\partial_t\chi$ cambia $L$ en $q\frac{d\chi}{dt}$. Los campos y el movimiento no cambian; el momento canónico sí.
- **Cambio de sistema de referencia galileano**: para una partícula libre, pasar a un sistema que se mueve con velocidad $u$ ($x=x'+ut$) cambia $L$ en
  $\frac{d}{dt}\left(mux'+\frac12mu^2t\right)$ (ejercicio 7). Las leyes son las mismas en los dos sistemas, aunque $L$ no lo sea.
- **Multiplicar $L$ por una constante** tampoco cambia las ecuaciones. Juntas, estas dos libertades dicen que $L$ no es una cantidad física medible, a
  diferencia de la energía: es una herramienta.

## 3. El teorema de Noether · 🟢 NÚCLEO

Considera una familia de transformaciones de las coordenadas que depende de un parámetro $\varepsilon$, con

$$
q_j\ \to\ q_j+\varepsilon K_j(q)\qquad(\varepsilon\text{ pequeño}).
$$

Si el lagrangiano no cambia (a primer orden en $\varepsilon$) cuando se transforman a la vez las coordenadas y las velocidades ($\dot q_j\to\dot q_j+\varepsilon\dot K_j$), entonces

$$
\boxed{\ I=\sum_jp_j\,K_j(q)\quad\text{se conserva.}\ }
$$

**Prueba.** $\frac{dI}{dt}=\sum_j\left(\dot p_jK_j+p_j\dot K_j\right)=\sum_j\left(\frac{\partial L}{\partial q_j}K_j+\frac{\partial L}{\partial\dot q_j}\dot K_j\right)$, usando la ecuación de movimiento $\dot p_j=\frac{\partial L}{\partial q_j}$. Pero la última suma es
justamente el cambio de $L$ dividido por $\varepsilon$, que es cero por hipótesis.

Si la transformación no deja $L$ igual sino que lo cambia en una derivada total, $\delta L=\varepsilon\frac{dF}{dt}$ (y por la sección 2 las ecuaciones siguen siendo las mismas), la
cantidad conservada es $I=\sum_jp_jK_j-F$.

Una coordenada cíclica es el caso más simple: $K_k=1$ y las demás $K_j=0$ dan $I=p_k$.

### Ejemplo 1 (traslación: momento lineal)

$N$ partículas con $L=\sum_i\frac12m_i\dot{\mathbf r}_i^2-V$, donde $V$ solo depende de las **diferencias** $\mathbf r_i-\mathbf r_j$. Mover todas en $x$: $x_i\to x_i+\varepsilon$, así que $K=1$ para cada $x_i$. $T$ no
cambia (las velocidades no cambian) y $V$ tampoco. Noether: $I=\sum_ip_{x,i}=P_x$, el momento lineal total. No hizo falta la tercera ley: lo que la reemplaza es que $V$
dependa solo de las posiciones relativas.

### Ejemplo 2 (rotación: momento angular)

Girar todo el sistema un ángulo $\varepsilon$ alrededor de $z$: $\delta x_i=-\varepsilon y_i$, $\delta y_i=\varepsilon x_i$, es decir $K_{x_i}=-y_i$, $K_{y_i}=x_i$. Si $V$ solo depende de distancias (que no cambian al girar), $L$ es
invariante y

$$
I=\sum_i\left(p_{y,i}\,x_i-p_{x,i}\,y_i\right)=L_z .
$$

### Ejemplo 3 (simetría de hélice)

Una partícula se mueve en un campo con forma de tornillo, como el de un alambre enrollado en hélice: $V(r,\varphi,z)=V\!\left(r,\ \varphi-\frac zc\right)$, con $2\pi c$ el paso. No hay
simetría de traslación en $z$ ni de rotación por separado, pero sí la combinación "girar $\varepsilon$ y subir $c\varepsilon$": $K_\varphi=1$, $K_z=c$. Noether da

$$
I=p_\varphi+c\,p_z=mr^2\dot\varphi+c\,m\dot z ,
$$

una mezcla de momento angular y lineal que ninguna coordenada cíclica habría mostrado. (Con las coordenadas $u=\varphi-z/c$ y $z$, la nueva $z$ sí sería cíclica:
Noether ahorra encontrar esas coordenadas.)

## 4. Energía: la simetría en el tiempo · 🟢 NÚCLEO

Para el tiempo no hay una coordenada que desplazar, pero sí una cuenta directa. Define la **función energía**

$$
h=\sum_j\dot q_j\,\frac{\partial L}{\partial\dot q_j}-L .
$$

Derivando con la regla de la cadena y usando las ecuaciones de Lagrange, casi todo se cancela y queda

$$
\boxed{\ \frac{dh}{dt}=-\frac{\partial L}{\partial t}\ }
$$

Si $L$ no depende explícitamente del tiempo, $h$ se conserva. ¿Es la energía? Si $T$ es cuadrática en las $\dot q$ (ligaduras esclerónomas) y $V$ no depende de ellas,
el teorema de Euler de las funciones homogéneas da $\sum\dot q_j\frac{\partial T}{\partial\dot q_j}=2T$, así que $h=2T-(T-V)=T+V=E$. Pero no siempre:

- **La cuenta en el aro que gira** ([U02](u02-trabajo-virtual.ipynb), [U03](u03-euler-lagrange.ipynb)): $L$ no depende de $t$, así que $h=\frac12mR^2\dot\theta^2-\frac12mR^2\omega^2\sin^2\theta-mgR\cos\theta$ se conserva, pero
  $E=T+V$ no (el motor hace trabajo). Es la curva verde de la simulación de la U02.
- **El péndulo de Kapitza** ([U03](u03-euler-lagrange.ipynb)): $L$ depende de $t$ por el soporte; ni $h$ ni $E$ se conservan.

La relación general entre $h$ y $E$, con $T=T_2+T_1+T_0$, se estudia en la [U09](u09-hamilton-legendre.ipynb), donde $h$ se vuelve el **hamiltoniano**.

## 5. Simulación: romper una simetría · 🟢 NÚCLEO

Un oscilador en el plano con $V=\frac12\,k(t)\left(x^2+(1+\varepsilon)\,y^2\right)$, con $k(t)=1+\delta\sin(1.3\,t)$ (en unidades con $m=1$ y $\omega_0=1$). Hay dos simetrías que se pueden romper por separado:

- $\varepsilon\neq0$ hace el resorte **anisótropo** y rompe la simetría de rotación: $L_z$ deja de conservarse.
- $\delta\neq0$ hace que el resorte cambie con el tiempo y rompe la simetría temporal: $E$ deja de conservarse. Pero el resorte sigue siendo isótropo, así que $L_z$
  **sigue** constante.

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

def dibujar_simetrias(eps=0.3, delta=0.0):
    Om = 1.3
    k = lambda t: 1 + delta * np.sin(Om * t)
    f = lambda t, s: [s[2], s[3], -k(t) * s[0], -k(t) * (1 + eps) * s[1]]
    sol = solve_ivp(f, (0, 40), [1.0, 0.0, 0.0, 0.6], max_step=0.01, rtol=1e-10, atol=1e-10)
    x, y, vx, vy = sol.y
    Lz = x * vy - y * vx
    E = 0.5 * (vx**2 + vy**2) + 0.5 * k(sol.t) * (x**2 + (1 + eps) * y**2)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1, 1.5]})
    a1.plot(x, y, "C0", lw=0.8); a1.plot(1, 0, "o", color="C3", ms=7, label="inicio")
    a1.set_xlim(-1.4, 1.4); a1.set_ylim(-1.4, 1.4); a1.set_aspect("equal"); a1.grid(alpha=0.3)
    a1.set_xlabel("x"); a1.set_ylabel("y"); a1.legend(fontsize=8, loc="upper right")
    rot = "simetría de rotación" if eps == 0 else "rotación rota"
    tie = "simetría temporal" if delta == 0 else "tiempo roto"
    a1.set_title(f"ε = {eps:.2f}, δ = {delta:.2f}  ({rot}; {tie})", fontsize=10)
    a2.plot(sol.t, Lz / Lz[0], "C2", lw=1.8, label="L_z / L_z(0)")
    a2.plot(sol.t, E / E[0], "C1", lw=1.8, label="E / E(0)")
    a2.axhline(1, color="k", lw=0.8, ls=":")
    a2.set_xlabel("t"); a2.set_ylabel("cantidad / valor inicial"); a2.set_ylim(-1.3, 1.9)
    a2.legend(fontsize=8, loc="lower left"); a2.set_title("¿qué se conserva?", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_simetrias()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_simetrias, eps=FloatSlider(min=0, max=0.6, step=0.01, value=0.3, description="ε (anisotropía)"),
         delta=FloatSlider(min=0, max=0.4, step=0.01, value=0, description="δ (k(t))"));
```

**Para explorar:**

1. Con $\varepsilon=0$ y $\delta=0$ la órbita es una elipse fija y las dos curvas son rectas en $1$.
2. Con $\varepsilon=0.3$ y $\delta=0$, la energía sigue en $1$ pero $L_z$ oscila y **cambia de signo**: la órbita pasa de girar en un sentido a girar en el otro.
3. Con $\varepsilon=0$ y $\delta=0.3$, al revés: $E$ cambia y $L_z$ sigue clavado en $1$. Las dos leyes de conservación son independientes, como sus simetrías.

## 6. Simetrías discretas · 🟢 NÚCLEO

No todas las simetrías son continuas. Si $L$ no cambia al intercambiar dos coordenadas o al cambiar $x$ por $-x$, no hay ningún $\varepsilon$ pequeño y Noether no
aplica: no aparece una cantidad conservada nueva. Pero la simetría sigue sirviendo, porque **clasifica** las soluciones: si el sistema empieza simétrico,
sigue simétrico, y los modos de oscilación son simétricos o antisimétricos.

> 🔗 **Conexión con Oscilaciones y Ondas.** En la sección 2 de la [U03 de Oscilaciones](../oscilaciones/u03-acoplados-modos.ipynb), los modos de dos osciladores
> iguales salieron sumando y restando las ecuaciones: eso es usar la simetría de intercambio $x_1\leftrightarrow x_2$ del lagrangiano. El modo en fase es
> simétrico y el modo en oposición, antisimétrico. En la cadena de $N$ masas de la [U05 de Oscilaciones](../oscilaciones/u05-n-osciladores.ipynb), lejos de las paredes
> cada masa ve lo mismo que su vecina. Si la cadena se cierra en un anillo, correr todo un sitio deja $L$ igual, y los modos son $e^{ij\theta}$, que esa traslación
> solo multiplica por $e^{i\theta}$; las paredes combinan $e^{ij\theta}$ y $e^{-ij\theta}$ en los senos muestreados de esa unidad.

## 7. Noether con derivada total: el centro de masa · 🔵 PROFUNDIZACIÓN

Un cambio galileano, $x_i\to x_i+\varepsilon t$ (todas las partículas reciben la misma velocidad extra $\varepsilon$), no deja $L$ igual: $T$ cambia en $\varepsilon\sum_im_i\dot x_i=\varepsilon\frac{d}{dt}\sum_im_ix_i$.
Es una derivada total, con $F=\sum_im_ix_i=MX$. Con $K_i=t$:

$$
I=\sum_ip_{x,i}\,t-MX=P_x\,t-MX\quad\text{se conserva}.
$$

Como $P_x$ también se conserva, $X(t)=\frac{P_x}Mt-\frac IM$: el **centro de masa se mueve con velocidad constante**. Es la ley que acompaña a la conservación del momento,
y sale de la simetría galileana. Hay simetrías aún menos evidentes: en el problema de Kepler, una simetría "oculta" que no es ninguna transformación de
las posiciones da el vector de **Runge-Lenz**, que fija la orientación de la elipse ([U12](u12-kepler.ipynb)).

## Ejercicios

**1 ★.** Para cada sistema, di qué coordenadas son cíclicas y qué se conserva: (a) una partícula libre en esféricas; (b) una partícula sobre un cilindro de radio $R$ con
$V=mgz$; (c) un péndulo plano.

<details>
<summary>Solución completa</summary>

(a) $L=\frac12m(\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2)$: solo $\phi$ es cíclica, con $p_\phi=mr^2\sin^2\theta\,\dot\phi=L_z$. (Las otras componentes del momento angular también se conservan, pero no
como momentos conjugados de estas coordenadas.) (b) $L=\frac12m(R^2\dot\varphi^2+\dot z^2)-mgz$: $\varphi$ es cíclica, se conserva $mR^2\dot\varphi$. (c) Ninguna: $\theta$ aparece en $\cos\theta$.

</details>

**2 ★.** Comprueba con la cuenta que $L=\frac12m\dot q^2-\frac12kq^2$ y $L'=L+\frac{d}{dt}(q^2t)$ dan la misma ecuación.

<details>
<summary>Solución completa</summary>

$\frac{d}{dt}(q^2t)=2q\dot qt+q^2$. En $L'$: $\frac{\partial L'}{\partial\dot q}=m\dot q+2qt$, cuya derivada es $m\ddot q+2\dot qt+2q$; $\frac{\partial L'}{\partial q}=-kq+2\dot qt+2q$. Restando: $m\ddot q+kq=0$, igual que con $L$.

</details>

**3 ★★.** Una partícula se mueve en el potencial helicoidal $V=V_0\cos\left(\varphi-\frac zc\right)f(r)$. (a) ¿Se conserva $p_z$? ¿Y $p_\varphi$? (b) Muestra con Noether que $p_\varphi+c\,p_z$ sí se conserva.

<details>
<summary>Solución completa</summary>

(a) No: $\frac{\partial L}{\partial z}=-\frac{V_0}cf(r)\sin(\cdot)\neq0$ y $\frac{\partial L}{\partial\varphi}=V_0f(r)\sin(\cdot)\neq0$. (b) Con $K_\varphi=1$ y $K_z=c$, $\delta V=\varepsilon\left(\frac{\partial V}{\partial\varphi}+c\frac{\partial V}{\partial z}\right)=\varepsilon V_0f\left(-\sin+\sin\right)=0$, y $T$ no
cambia. Entonces $I=p_\varphi\cdot1+p_z\cdot c$. Directamente: $\dot p_\varphi+c\,\dot p_z=\frac{\partial L}{\partial\varphi}+c\frac{\partial L}{\partial z}=0$.

</details>

**4 ★★.** Dos partículas en una recta interactúan con $V(x_1-x_2)$. Escribe $L$, aplica Noether a la traslación $x_i\to x_i+\varepsilon$ y luego elige coordenadas (centro de masa y
relativa) en las que la simetría aparezca como una coordenada cíclica.

<details>
<summary>Solución completa</summary>

$I=m_1\dot x_1+m_2\dot x_2$. Con $X=\frac{m_1x_1+m_2x_2}{M}$ y $x=x_1-x_2$: $L=\frac12M\dot X^2+\frac12\mu\dot x^2-V(x)$, con $\mu=\frac{m_1m_2}{M}$. $X$ es cíclica y $p_X=M\dot X$ es el mismo $I$. Es el primer paso del
problema de dos cuerpos de la [U11](u11-fuerza-central.ipynb).

</details>

**5 ★★.** Para la cuenta en el aro que gira, calcula $h$ a partir de $L$ y verifica que es la cantidad constante de la simulación de la [U02](u02-trabajo-virtual.ipynb). ¿Por qué
$h\neq E$?

<details>
<summary>Solución completa</summary>

$L=\frac12mR^2\dot\theta^2+\frac12mR^2\omega^2\sin^2\theta+mgR\cos\theta$, $\dot\theta\frac{\partial L}{\partial\dot\theta}=mR^2\dot\theta^2$, así que $h=\frac12mR^2\dot\theta^2-\frac12mR^2\omega^2\sin^2\theta-mgR\cos\theta$. Es distinta de $E$ porque $T$ tiene un
término $T_0=\frac12mR^2\omega^2\sin^2\theta$ que no es cuadrático en $\dot\theta$: la ligadura es reónoma. $h=E-2T_0$.

</details>

**6 ★★ ⏭️** *(energía en un caso conocido).* En la Atwood con polea de masa de la [U03](u03-euler-lagrange.ipynb), usa la conservación de $h=E$ para hallar la rapidez después de que
$m_1$ baja una distancia $d$ desde el reposo.

<details>
<summary>Solución completa</summary>

$\frac12\left(m_1+m_2+\frac I{R^2}\right)v^2=(m_1-m_2)gd$, así que $v^2=\frac{2(m_1-m_2)gd}{m_1+m_2+I/R^2}$, que es $v^2=2ad$ con la aceleración de la U03.

</details>

**7 ★★.** Una partícula libre: con $x=x'+ut$, muestra que $L=\frac12m\dot x^2$ se vuelve $\frac12m\dot x'^2+\frac{d}{dt}\left(mux'+\frac12mu^2t\right)$.

<details>
<summary>Solución completa</summary>

$\frac12m(\dot x'+u)^2=\frac12m\dot x'^2+mu\dot x'+\frac12mu^2$, y $mu\dot x'+\frac12mu^2=\frac{d}{dt}\left(mux'+\frac12mu^2t\right)$. Los dos lagrangianos dan $\ddot x'=0$: la ley de inercia es la misma en los dos sistemas.

</details>

**8 ★★★.** **Péndulo esférico reducido.** Con $L=\frac12m\ell^2(\dot\theta^2+\sin^2\theta\,\dot\phi^2)+mg\ell\cos\theta$: (a) usa $p_\phi$ conservado para eliminar $\dot\phi$ de la **energía** y escribe un potencial efectivo
$V_{\text{ef}}(\theta)$; (b) muestra que su mínimo es el péndulo cónico del ejercicio 4 de la U03.

<details>
<summary>Pista 1</summary>

$E=\frac12m\ell^2\dot\theta^2+\frac{p_\phi^2}{2m\ell^2\sin^2\theta}-mg\ell\cos\theta$. Ojo: se reemplaza en la energía, no en $L$ (el error común de la U03).

</details>

<details>
<summary>Solución completa</summary>

(a) $V_{\text{ef}}=\frac{p_\phi^2}{2m\ell^2\sin^2\theta}-mg\ell\cos\theta$. (b) $V_{\text{ef}}'=-\frac{p_\phi^2\cos\theta}{m\ell^2\sin^3\theta}+mg\ell\sin\theta=0$. Con $p_\phi=m\ell^2\sin^2\theta\,\dot\phi$: $m\ell^2\dot\phi^2\sin\theta\cos\theta=mg\ell\sin\theta$, o sea $\dot\phi^2=\frac g{\ell\cos\theta}$ ✓. El
movimiento general oscila en $\theta$ entre dos ángulos de retorno, como en la [nivelación](nivelacion.ipynb).

</details>

**9 ★★★.** Con Noether y la rotación $\delta x=-\varepsilon y$, $\delta y=\varepsilon x$, muestra que una partícula en un potencial $V(x^2+y^2,z)$ conserva $L_z$, y explica por qué en un potencial que solo
depende de $r$ se conservan las tres componentes de $\mathbf L$.

<details>
<summary>Solución completa</summary>

$T$ no cambia (es una rotación de la velocidad) y $x^2+y^2$ tampoco. $I=p_xK_x+p_yK_y=-yp_x+xp_y=L_z$. Si $V$ depende solo de $r$, el lagrangiano es invariante bajo rotaciones alrededor
de **cualquier** eje, y cada eje da su componente: $L_x$, $L_y$, $L_z$. Por eso la órbita queda en un plano fijo, perpendicular a $\mathbf L$ ([U11](u11-fuerza-central.ipynb)).

</details>

**10 ★★★.** Una carga en $B\hat{\mathbf z}$ uniforme con el gauge simétrico $\mathbf A=\frac B2(-y,x,0)$. (a) Muestra que la traslación $x\to x+\varepsilon$ cambia $L$ en una derivada total. (b) Con
Noether en su versión con $F$, halla la cantidad conservada y compárala con el $p_x$ del ejercicio 6 de la [U05](u05-lagrangiano-em.ipynb), donde $\mathbf A=(-By,0,0)$.

<details>
<summary>Solución completa</summary>

(a) $q\mathbf v\cdot\mathbf A=\frac{qB}2(x\dot y-y\dot x)$; con $x\to x+\varepsilon$ cambia en $\varepsilon\frac{qB}2\dot y=\varepsilon\frac{d}{dt}\left(\frac{qB}2y\right)$. (b) $F=\frac{qB}2y$ y $K_x=1$: $I=p_x-\frac{qB}2y=m\dot x-\frac{qB}2y-\frac{qB}2y=m\dot x-qBy$. Es el
momento conservado en el gauge $\mathbf A=(-By,0,0)$, y dice dónde está el centro de la órbita en $y$. El sistema sí es invariante bajo traslaciones (el campo es
uniforme); lo que no lo es es la elección del gauge simétrico, que tiene un origen privilegiado.

</details>

## Errores comunes

- **Creer que "no hay coordenada cíclica" significa "no hay conservación".** La simetría puede no coincidir con ninguna coordenada (ejemplo 3): Noether la encuentra igual.
- **Confundir la función energía $h$ con $T+V$.** Solo coinciden con ligaduras esclerónomas y potenciales que no dependen de la velocidad. Con un aro que gira, se
  conserva $h$ y no $E$.
- **Pensar que si $L$ cambia, no hay simetría.** Basta que cambie en una derivada total (cambio galileano, gauge).
- **Olvidar transformar las velocidades.** Al comprobar si $L$ es invariante, $\dot q\to\dot q+\varepsilon\dot K$. En una rotación, la velocidad también gira.
- **Esperar una cantidad conservada de una simetría discreta.** La paridad o el intercambio de partículas no dan una ley de conservación clásica nueva; dan una
  clasificación de las soluciones.

## Quiz

```{quiz} U06 · Simetrías y leyes de conservación
? Si $L$ no depende de la coordenada $q_k$,
- [x] se conserva $\partial L/\partial\dot q_k$
- [ ] se conserva $q_k$ :: Lo que se conserva es su momento conjugado; $q_k$ puede cambiar.
- [ ] se conserva la energía :: La energía tiene que ver con la dependencia en $t$, no en $q_k$.
> $\dot p_k=\partial L/\partial q_k=0$.

? La conservación del momento angular total de un sistema aislado viene de
- [x] la invariancia de $L$ bajo rotaciones
- [ ] la invariancia de $L$ bajo traslaciones :: Esa da el momento lineal.
- [ ] que $L$ no dependa del tiempo :: Esa da la energía.
> Noether con $K_{x}=-y$, $K_y=x$ da $L_z$.

? ¿Cuál de estos cambios **no** altera las ecuaciones de movimiento?
- [x] $L\to L+\frac{d}{dt}F(q,t)$
- [ ] $L\to L+\dot q^2$ :: Eso cambia la masa efectiva.
- [ ] $L\to L+q^2$ :: Eso agrega una fuerza.
> La parte de Euler-Lagrange de una derivada total es idénticamente cero.

? Una cuenta en un aro que gira con $\omega$ constante. ¿Qué se conserva?
- [x] la función $h$, pero no $T+V$
- [ ] $T+V$ :: El motor que mantiene $\omega$ hace trabajo.
- [ ] nada :: $L$ no depende explícitamente del tiempo, así que $h$ sí se conserva.
> $h=T_2-T_0+V$.

? En un potencial con simetría de hélice de paso $2\pi c$ con $c=0.5$ m, se conserva $p_\varphi+c\,p_z$. Si $p_\varphi$ cambia de $0.2$ a $0.35$ kg·m²/s, ¿cuánto cambia $p_z$, en kg·m/s?
= -0.3 ~ 0.005
> $\Delta p_\varphi+c\,\Delta p_z=0$: $\Delta p_z=-\frac{0.15}{0.5}=-0.3$.

? En la simulación, con $\varepsilon=0$ y $\delta\neq0$,
- [x] $L_z$ se conserva y $E$ no
- [ ] $E$ se conserva y $L_z$ no :: Eso pasa con $\varepsilon\neq0$ y $\delta=0$.
- [ ] las dos se conservan :: $k(t)$ rompe la simetría temporal.
> El resorte sigue isótropo (simetría de rotación) pero cambia en el tiempo.
```

## Tarjetas de repaso

<details>
<summary>🃏 Coordenada cíclica</summary>

$\partial L/\partial q_k=0\Rightarrow p_k$ constante. Depende de las coordenadas: elige las que respeten la simetría (polares para fuerza central).

</details>

<details>
<summary>🃏 Lagrangianos equivalentes</summary>

$L$ y $L+\frac{dF(q,t)}{dt}$ dan las mismas ecuaciones. Ejemplos: gauge ($q\,d\chi/dt$), cambio galileano.

</details>

<details>
<summary>🃏 Teorema de Noether</summary>

$q_j\to q_j+\varepsilon K_j$ deja $L$ igual (o cambia en $\varepsilon\,dF/dt$) $\Rightarrow I=\sum p_jK_j\,(-F)$ se conserva. Traslación → $P$; rotación → $L_z$; hélice → $p_\varphi+cp_z$.

</details>

<details>
<summary>🃏 Función energía</summary>

$h=\sum\dot q_jp_j-L$, $\frac{dh}{dt}=-\frac{\partial L}{\partial t}$. Si $T$ es cuadrática y $V=V(q)$: $h=T+V$. Aro que gira: $h=T_2-T_0+V\neq E$.

</details>

<details>
<summary>🃏 Simetrías discretas</summary>

Intercambio, paridad, traslación de un sitio: no dan cantidades conservadas nuevas, pero clasifican soluciones (modos simétricos y antisimétricos, modos
sinusoidales de una cadena).

</details>

## Para leer más

- **Goldstein** (en el Drive): el segundo capítulo, en las secciones de **teoremas de conservación y propiedades de simetría** y de la **función energía**; el
  teorema de Noether en su forma general está en el capítulo de sistemas continuos.
- **Kleppner-Kolenkow**: los capítulos de momento lineal y angular, para ver cómo se obtienen las mismas leyes con la tercera ley de Newton.
- Lecturas estándar que no tienes: Landau y Lifshitz, *Mecánica*, el capítulo de las leyes de conservación, que las deduce todas de la homogeneidad e
  isotropía del espacio y del tiempo; Hand y Finch, el capítulo de simetrías.
