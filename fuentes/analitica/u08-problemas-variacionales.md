# U08 · Problemas variacionales clásicos

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U07](u07-calculo-variacional.ipynb) (ecuación de Euler, Beltrami y multiplicadores), la longitud de arco de la
[U3B de Cálculo Integral](../integral/u3b-arco-masa-trabajo-edo.ipynb) y la cicloide de la [U4B de Cálculo Integral](../integral/u4b-parametricas.ipynb).
**Al terminar podrás:** plantear y resolver la braquistócrona, la catenaria, la superficie mínima de revolución, el problema de Dido y las geodésicas
del plano, el cilindro y la esfera; y comparar numéricamente tiempos de descenso por distintas curvas.

## La idea · 🟢 NÚCLEO

En 1696 Johann Bernoulli retó a los matemáticos de Europa: ¿por qué curva debe bajar una bolita, sin fricción, para ir de un punto a otro más bajo **en el
menor tiempo**? La recta es el camino más corto, pero no el más rápido: conviene caer casi en vertical al principio, ganar rapidez pronto y usarla en el resto
del recorrido. Respondieron Newton, Leibniz, Jakob Bernoulli y L'Hôpital, y la respuesta fue una curva conocida: la **cicloide**, la que dibuja un punto de
una rueda. De ese reto nació el cálculo variacional.

Todos los problemas de esta unidad siguen el mismo guion de la [U07](u07-calculo-variacional.ipynb): escribir el funcional, notar que $f$ no depende de $x$ (o de $y$) para usar
una primera integral, e integrar una vez más. Lo que cambia es la física de cada uno.

## 1. La distancia más corta y el funcional de longitud · 🟢 NÚCLEO

La longitud de una curva $y(x)$ es $\int\sqrt{1+y'^2}\,dx$. Como $f$ no depende de $y$, Euler da $\frac{y'}{\sqrt{1+y'^2}}=C$, así que $y'$ es constante: **una recta**. (En paramétricas, el
ejercicio 8 de la U07 dio lo mismo.) Sobre una superficie, la curva más corta entre dos puntos se llama **geodésica** (sección 7).

> 🔗 **Conexión con Cálculo Integral.** La integral $\int\sqrt{1+f'(x)^2}\,dx$ de la [U3B](../integral/u3b-arco-masa-trabajo-edo.ipynb) calculaba la longitud de **una** curva dada. Aquí la misma
> integral es un funcional y se busca la curva que la hace mínima. Lo mismo con el área de una superficie de revolución, $2\pi\int y\sqrt{1+y'^2}\,dx$, que en la sección 5 se
> minimiza, y con la catenaria $y=a\cosh\frac xa$, cuya longitud se calculó allá y cuya forma se deduce aquí (sección 4).

## 2. La braquistócrona · 🟢 NÚCLEO

Pon el origen en el punto de salida con $y$ **hacia abajo**. Partiendo del reposo, la energía da $v=\sqrt{2gy}$, y el tiempo es

$$
T=\int\frac{ds}{v}=\frac1{\sqrt{2g}}\int_0^{x_B}\sqrt{\frac{1+y'^2}{y}}\,dx .
$$

$f=\sqrt{(1+y'^2)/y}$ no depende de $x$: Beltrami. Con $\frac{\partial f}{\partial y'}=\frac{y'}{\sqrt{y(1+y'^2)}}$,

$$
f-y'\frac{\partial f}{\partial y'}=\frac{1}{\sqrt{y\,(1+y'^2)}}=C\qquad\Longrightarrow\qquad y\,(1+y'^2)=2a ,
$$

con $2a=1/C^2$ una constante. Para resolverla, prueba $y=a(1-\cos t)=2a\sin^2\frac t2$. Entonces $1+y'^2=\frac{2a}y=\frac1{\sin^2(t/2)}$, así que $y'=\frac{\cos(t/2)}{\sin(t/2)}$, y

$$
dx=\frac{dy}{y'}=\frac{2a\sin\frac t2\cos\frac t2\,dt}{\cos\frac t2/\sin\frac t2}=2a\sin^2\tfrac t2\,dt=a(1-\cos t)\,dt\qquad\Longrightarrow\qquad\boxed{\ x=a(t-\sin t),\quad y=a(1-\cos t)\ }
$$

Es la **cicloide**, colgando hacia abajo: la curva que dibuja un punto del borde de una rueda de radio $a$ que rueda **por debajo** de una recta horizontal. El
radio $a$ se ajusta para que pase por el punto de llegada $B=(x_B,y_B)$: el parámetro de llegada $t_B$ cumple $\frac{t_B-\sin t_B}{1-\cos t_B}=\frac{x_B}{y_B}$, y luego $a=\frac{y_B}{1-\cos t_B}$.

**El tiempo.** A lo largo de la cicloide, $ds=2a\sin\frac t2\,dt$ y $v=\sqrt{2gy}=2\sqrt{ga}\sin\frac t2$, así que $\frac{ds}v=\sqrt{\frac ag}\,dt$ y

$$
T=\sqrt{\frac ag}\;t_B .
$$

Hasta el punto más bajo ($t=\pi$), $T=\pi\sqrt{a/g}$. Si $B$ está muy lejos en horizontal ($\frac{x_B}{y_B}>\frac\pi2$), $t_B>\pi$ y la curva más rápida **baja por debajo de $B$** y luego sube:
vale la pena perder altura para ganar rapidez.

> 🔗 **Conexión con Cálculo Integral.** Es la cicloide de la [U4B](../integral/u4b-parametricas.ipynb), con el eje $y$ hacia abajo. Allá se calcularon su área y la longitud de un arco
> ($8a$); aquí aparece como la solución de un problema de optimización, y su forma paramétrica es la que permite integrar la ecuación de Beltrami.

## 3. Simulación: la carrera de bolitas · 🟢 NÚCLEO

Tres bolitas salen del reposo en $A=(0,0)$ y llegan a $B=(X,\,1\text{ m})$ (más abajo, $y$ hacia abajo) por una **recta**, una **parábola** que sale en vertical ($x=X\,y^2$) y la
**cicloide**. Los tiempos se calculan numéricamente con $T=\int ds/\sqrt{2gy}$ sobre cada curva; el de la cicloide se compara con la fórmula $\sqrt{a/g}\,t_B$. Mueve el
deslizador de tiempo para ver la carrera.

```{code-cell}
:tags: [hide-input]
from scipy.optimize import brentq

def curvas_carrera(X):
    g, Y = 9.8, 1.0
    u = np.linspace(0, 1, 6001)
    tB = brentq(lambda t: (t - np.sin(t)) / (1 - np.cos(t)) - X / Y, 1e-6, 2 * np.pi - 1e-6)
    a = Y / (1 - np.cos(tB))
    t = tB * u
    c = {"recta": (X * u**2, Y * u**2),
         "parábola x = X y²": (X * u**4, Y * u**2),
         "cicloide": (a * (t - np.sin(t)), a * (1 - np.cos(t)))}
    tiempos = {}
    for k, (x, y) in c.items():
        ds = np.hypot(np.diff(x), np.diff(y))
        ym = 0.5 * (y[1:] + y[:-1])
        tiempos[k] = np.concatenate([[0.0], np.cumsum(ds / np.sqrt(2 * g * ym))])
    return c, tiempos, a, tB

def dibujar_carrera(X=2.0, tiempo=0.6):
    g = 9.8
    c, tiempos, a, tB = curvas_carrera(X)
    colores = {"recta": "C0", "parábola x = X y²": "C2", "cicloide": "C3"}
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1.5, 1]})
    for k, (x, y) in c.items():
        a1.plot(x, y, color=colores[k], lw=2, label=f"{k}: {tiempos[k][-1]:.3f} s")
        T = tiempos[k]
        tt = min(tiempo, T[-1])
        a1.plot(np.interp(tt, T, x), np.interp(tt, T, y), "o", color=colores[k], ms=11, mec="k")
    a1.plot([0, X], [0, 1], "ks", ms=6)
    a1.text(0.03, -0.05, "A", fontsize=11); a1.text(X + 0.04, 0.97, "B", fontsize=11)
    ymax = max(1.15, 1.08 * np.max(c["cicloide"][1]))
    a1.set_xlim(-0.1, X + 0.3); a1.set_ylim(ymax, -0.15); a1.set_aspect("equal")
    a1.set_xlabel("x (m)"); a1.set_ylabel("y (m, hacia abajo)"); a1.legend(fontsize=8, loc="upper right")
    a1.set_title(f"t = {tiempo:.2f} s", fontsize=10)
    nombres = list(c); vals = [tiempos[k][-1] for k in nombres]
    a2.barh(nombres, vals, color=[colores[k] for k in nombres])
    for i, v in enumerate(vals):
        a2.text(v + 0.01, i, f"{v:.3f} s", va="center", fontsize=9)
    a2.axvline(tiempo, color="k", ls=":", lw=1)
    a2.set_xlim(0, 1.3 * max(vals)); a2.set_xlabel("tiempo de llegada (s)")
    a2.set_title(f"cicloide: a = {a:.3f} m, t_B = {tB:.3f}, fórmula √(a/g)·t_B = {np.sqrt(a/g)*tB:.3f} s", fontsize=9)
    plt.tight_layout(); plt.show()

dibujar_carrera()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_carrera, X=FloatSlider(min=0.5, max=4, step=0.1, value=2, description="X (m)"),
         tiempo=FloatSlider(min=0, max=2, step=0.01, value=0.6, description="t (s)"));
```

**Para explorar:**

1. Con $X=2$ m la cicloide gana con $0.806$ s, contra $1.010$ s de la recta, aunque recorre más camino, y baja por debajo de $B$ antes de llegar.
2. La parábola que sale en vertical queda en medio: caer al principio ayuda, pero su forma no reparte bien la rapidez en el resto del camino.
3. Con $X=0.5$ m las tres curvas casi coinciden y los tiempos se parecen: si $B$ está casi debajo de $A$, todas se acercan a la caída libre.
4. Con $X=\frac\pi2\approx1.6$ m, $B$ es justo el punto más bajo de la cicloide ($t_B=\pi$).

## 4. La catenaria · 🟢 NÚCLEO

Una cadena de longitud $\ell$ y densidad $\rho$ cuelga entre dos puntos. Su forma hace **mínima la energía potencial** $\rho g\int y\,ds$ ($y$ hacia arriba) con la longitud
$\int ds=\ell$ fija: un problema isoperimétrico. Con un multiplicador, se aplica Euler a

$$
f-\lambda g=(y-\lambda)\sqrt{1+y'^2} ,
$$

que no depende de $x$. Beltrami: $(y-\lambda)\sqrt{1+y'^2}-y'\frac{(y-\lambda)y'}{\sqrt{1+y'^2}}=\frac{y-\lambda}{\sqrt{1+y'^2}}=a$. Con $w=y-\lambda$, $w'^2=\frac{w^2}{a^2}-1$, cuya solución es

$$
y=\lambda+a\cosh\frac{x-x_0}a ,
$$

la **catenaria**. Con los soportes a la misma altura en $x=\pm b$, $x_0=0$ y la longitud fija $a$: $2a\sinh\frac ba=\ell$ (la longitud de la U3B de Integral), y $\lambda$ solo sube o baja la
curva. Esa ecuación para $a$ no se despeja: se resuelve numéricamente (ejercicio 9).

## 5. La superficie mínima de revolución · 🟢 NÚCLEO

Una película de jabón entre dos anillos coaxiales de radio $R$, en $x=\pm b$, minimiza su área (la tensión superficial la estira). El área es $2\pi\int y\sqrt{1+y'^2}\,dx$, que
es la catenaria con $\lambda=0$: la solución es

$$
y=a\cosh\frac xa\qquad(\text{el **catenoide**}),\qquad\text{con }R=a\cosh\frac ba .
$$

Lo interesante es que esa condición **no siempre tiene solución**. Con $u=\frac ba$, la condición es $\frac Rb=\frac{\cosh u}u$, y $\frac{\cosh u}u$ tiene un mínimo de $1.509$ (en $u\approx1.200$). Si los
anillos están demasiado separados, $\frac bR>0.663$, no hay catenoide: la película se rompe y quedan dos discos planos en los anillos. Si están más cerca, hay **dos**
catenoides, uno con cuello ancho (estable, el que se ve) y uno con cuello estrecho (inestable: una extremal que no es mínimo, como en la U07).

## 6. El problema de Dido · 🟢 NÚCLEO

La leyenda: a la reina Dido le ofrecieron la tierra que pudiera encerrar con una piel de buey. La cortó en tiras, armó una cuerda y la tendió contra la costa
(recta). ¿Qué forma encierra el área máxima? Con la costa en el eje $x$, se maximiza $\int y\,dx$ con longitud $\int\sqrt{1+y'^2}\,dx=\ell$ fija. Con $f-\lambda g=y-\lambda\sqrt{1+y'^2}$,
que no depende de $x$, Beltrami da

$$
y-\frac{\lambda}{\sqrt{1+y'^2}}=C\qquad\Longrightarrow\qquad(x-x_0)^2+(y-C)^2=\lambda^2 :
$$

**un arco de círculo**, de radio $\lambda$ (el multiplicador tiene aquí un sentido geométrico). Si los extremos sobre la costa son libres, el mejor arco es un **semicírculo** de radio
$\frac\ell\pi$, con área $\frac{\ell^2}{2\pi}$. Sin costa, el área máxima con perímetro fijo es el círculo: la **desigualdad isoperimétrica**, $A\leq\frac{P^2}{4\pi}$.

## 7. Geodésicas · 🟢 NÚCLEO

**En un cilindro** de radio $R$, la longitud es $\int\sqrt{R^2d\varphi^2+dz^2}$. Con $z(\varphi)$, $f=\sqrt{R^2+z'^2}$ no depende de $z$: $z'$ es constante y las geodésicas son **hélices** $z=c\varphi+d$.
Es lo que se ve al desenrollar el cilindro en un plano: las rectas del plano se vuelven hélices.

**En una esfera** de radio $R$, $ds^2=R^2\left(d\theta^2+\sin^2\theta\,d\varphi^2\right)$. Con $\varphi(\theta)$, $f=\sqrt{1+\sin^2\theta\,\varphi'^2}$ no depende de $\varphi$:

$$
\frac{\sin^2\theta\,\varphi'}{\sqrt{1+\sin^2\theta\,\varphi'^2}}=C .
$$

Despejando $\varphi'$ e integrando (con $w=\cot\theta$) sale $\cot\theta=k\cos(\varphi-\varphi_0)$. Multiplicando por $R\sin\theta$: $z=k\,(x\cos\varphi_0+y\sin\varphi_0)$, la ecuación de un **plano que pasa por el
centro**. Las geodésicas de la esfera son los **círculos máximos**, y por eso las rutas de los aviones entre Bogotá y Madrid se ven curvas en un mapa plano.

## 8. La solución de Bernoulli: la luz y la braquistócrona · 🔵 PROFUNDIZACIÓN

Johann Bernoulli resolvió su propio problema sin cálculo variacional, con una analogía. La luz también busca el menor tiempo (principio de Fermat), y en un medio
donde la rapidez es $v(y)$ cumple la ley de Snell en la forma $\frac{\sin\alpha}{v}=$ constante, con $\alpha$ el ángulo del rayo con la vertical. Para la bolita, $v=\sqrt{2gy}$, así que el camino
más rápido cumple

$$
\frac{\sin\alpha}{\sqrt y}=\text{constante}.
$$

En la cicloide, $\sin\alpha=\frac{dx}{ds}=\frac{a(1-\cos t)}{2a\sin(t/2)}=\sin\frac t2$ y $\sqrt y=\sqrt{2a}\sin\frac t2$: el cociente es $\frac1{\sqrt{2a}}$, constante ✓. La cicloide tiene además otra propiedad que
Huygens usó para hacer relojes de péndulo precisos: una bolita que la recorre desde el reposo llega al fondo en el mismo tiempo, $\pi\sqrt{a/g}$, **desde cualquier
altura** (la **tautócrona**, ejercicio 7).

## Ejercicios

**1 ★.** Una cicloide con $a=1$ m. ¿Cuánto tarda una bolita en ir del vértice de arriba al punto más bajo, $(\pi a,2a)$? Compara con la recta entre esos puntos.

<details>
<summary>Solución completa</summary>

$T=\pi\sqrt{1/9.8}\approx1.003$ s. La recta mide $\sqrt{\pi^2+4}\approx3.72$ m y la bolita la recorre con aceleración $g\frac{2}{3.72}$: $T=\sqrt{\frac{2\cdot3.72^2}{9.8\cdot2}}\approx1.19$ s.

</details>

**2 ★.** Una catenaria $y=2\cosh\frac x2$ (en metros) cuelga entre $x=-3$ y $x=3$. ¿Cuánto mide la cadena y cuánto se descuelga en el centro respecto a los soportes?

<details>
<summary>Solución completa</summary>

$\ell=2a\sinh\frac ba=4\sinh1.5\approx8.52$ m. La flecha es $a\cosh\frac ba-a=2(\cosh1.5-1)\approx2.70$ m.

</details>

**3 ★★.** Con $100$ m de cuerda contra una costa recta, ¿qué área máxima se encierra? Compárala con un rectángulo de $25\times50$ m (con el lado de $50$ m paralelo a la costa).

<details>
<summary>Solución completa</summary>

El semicírculo de radio $\frac{100}\pi\approx31.8$ m encierra $\frac{100^2}{2\pi}\approx1592$ m². El rectángulo, $1250$ m² (que es el mejor rectángulo posible). El círculo gana un 27 %.

</details>

**4 ★★.** Dos anillos de radio $R=1$ separados $2b=1$. (a) ¿Hay catenoide? (b) Comprueba que $a\approx0.848$ y $a\approx0.235$ cumplen $a\cosh\frac{0.5}a=1$. ¿Cuál se ve?

<details>
<summary>Solución completa</summary>

(a) $\frac bR=0.5<0.663$: sí. (b) $0.848\cosh0.590\approx0.848\cdot1.179\approx1.00$ y $0.235\cosh2.13\approx0.235\cdot4.26\approx1.00$. Se ve el de cuello ancho ($a\approx0.848$, el cuello mide $0.848$ de radio); el de
cuello estrecho tiene más área y es inestable.

</details>

**5 ★★.** Desenrolla un cilindro de radio $R$ sobre un plano y muestra que una recta del plano se vuelve una hélice. ¿Cuál es la geodésica entre dos puntos a la misma altura?

<details>
<summary>Solución completa</summary>

Con $s=R\varphi$ como coordenada horizontal del plano, una recta es $z=ms+d=mR\varphi+d$: una hélice. Entre dos puntos a la misma altura, $m=0$: un arco de círculo horizontal
(el más corto de los dos arcos posibles). Hay infinitas geodésicas entre dos puntos si se permiten vueltas extra.

</details>

**6 ★★ ⏭️** *(es el método de la sección 2 con números).* Con $B=(2,1)$ m, el parámetro de llegada de la braquistócrona es $t_B\approx3.508$. Halla $a$, el tiempo y cuánto baja por
debajo de $B$.

<details>
<summary>Solución completa</summary>

$a=\frac1{1-\cos3.508}\approx0.517$ m, $T=\sqrt{0.517/9.8}\cdot3.508\approx0.806$ s, como en la simulación. El punto más bajo está en $y=2a\approx1.034$ m: $3.4$ cm por debajo de $B$.

</details>

**7 ★★★.** **La tautócrona.** Una bolita parte del reposo en el punto de parámetro $t_0$ de la cicloide. Muestra que llega al fondo ($t=\pi$) en $\pi\sqrt{a/g}$, sin importar $t_0$.

<details>
<summary>Pista 1</summary>

Ahora $v=\sqrt{2g(y-y_0)}$, y $y-y_0=a(\cos t_0-\cos t)=2a\left(\cos^2\frac{t_0}2-\cos^2\frac t2\right)$. Cambia a $u=\cos\frac t2$.

</details>

<details>
<summary>Solución completa</summary>

$dT=\frac{2a\sin(t/2)\,dt}{2\sqrt{ga}\sqrt{u_0^2-u^2}}$ con $u=\cos\frac t2$, $du=-\frac12\sin\frac t2\,dt$: $T=\sqrt{\frac ag}\int_0^{u_0}\frac{2\,du}{\sqrt{u_0^2-u^2}}=\sqrt{\frac ag}\cdot2\cdot\frac\pi2=\pi\sqrt{\frac ag}$. El arcoseno no depende de $u_0$.
Por eso un péndulo que se mueve sobre una cicloide tiene un período exactamente independiente de la amplitud.

</details>

**8 ★★★.** Completa la cuenta de las geodésicas de la esfera: despeja $\varphi'$ de la primera integral, integra con $w=\cot\theta$ y llega a $\cot\theta=k\cos(\varphi-\varphi_0)$.

<details>
<summary>Pista 1</summary>

$\varphi'^2\sin^2\theta\,(\sin^2\theta-C^2)=C^2$, así que $\varphi'=\frac{C}{\sin\theta\sqrt{\sin^2\theta-C^2}}$. Divide arriba y abajo por $\sin^2\theta$ y usa $\frac1{\sin^2\theta}=1+\cot^2\theta$.

</details>

<details>
<summary>Solución completa</summary>

$\varphi'=\frac{C/\sin^2\theta}{\sqrt{1-C^2/\sin^2\theta}}=\frac{C(1+w^2)}{\sqrt{1-C^2-C^2w^2}}$ con $w=\cot\theta$, y $\frac{dw}{d\theta}=-(1+w^2)$. Entonces $\frac{d\varphi}{dw}=-\frac{C}{\sqrt{1-C^2-C^2w^2}}$, que integra a
$\varphi=\varphi_0+\arccos\frac{w}{k}$ con $k=\frac{\sqrt{1-C^2}}C$. Es decir, $\cot\theta=k\cos(\varphi-\varphi_0)$.

</details>

**9 ★★★.** Una cadena de $3$ m cuelga entre dos clavos a la misma altura separados $2$ m. Plantea la ecuación para $a$ y resuélvela numéricamente (bisección o `brentq`). ¿Cuánto
se descuelga?

<details>
<summary>Solución completa</summary>

$2a\sinh\frac1a=3$. Probando: $a=0.6$ da $3.15$; $a=0.62$ da $2.98$. Con `brentq`, $a\approx0.616$ m. La flecha es $a\cosh\frac1a-a\approx1.005$ m.

</details>

**10 ★★★.** Con la idea de Bernoulli, ¿qué curva sigue la luz en un medio donde la rapidez crece linealmente con la altura, $v=v_0+ky$? (Pista: es una curva conocida.)

<details>
<summary>Solución completa</summary>

Snell: $\frac{\sin\alpha}{v}=C$, con $\alpha$ el ángulo con la vertical. Un círculo centrado a la altura donde $v=0$ ($y_c=-v_0/k$) cumple que $\sin\alpha$ es proporcional a la distancia vertical
al centro, $y-y_c=\frac vk$: $\sin\alpha=\frac{y-y_c}{\rho}$, así que $\frac{\sin\alpha}v=\frac1{k\rho}$, constante ✓. Los rayos son **arcos de círculo** centrados en la recta $v=0$, como los semicírculos del
ejemplo 3 de la U07, donde $n\propto1/y$ es lo mismo que $v\propto y$.

</details>

## Errores comunes

- **Medir $y$ hacia arriba en la braquistócrona sin cambiar $v$.** Con $y$ hacia abajo, $v=\sqrt{2gy}$; si $y$ crece hacia arriba, $v=\sqrt{-2gy}$ y los signos cambian.
- **Creer que la recta es la más rápida.** Es la más corta. El tiempo depende de la rapidez, y la rapidez de la altura.
- **Olvidar el multiplicador en la catenaria.** Sin la ligadura de longitud, el "mínimo" de la energía sería una cadena infinitamente larga colgando hasta abajo.
- **Suponer que siempre hay solución.** La película de jabón muestra que el problema puede no tener extremal suave; el mínimo puede estar en una solución que
  no es una curva diferenciable (los dos discos).
- **Tomar la cicloide al revés.** Para la braquistócrona, la cicloide cuelga como un columpio (las cúspides arriba, en la recta de salida), no como la que dibuja una
  rueda sobre el piso.

## Quiz

```{quiz} U08 · Problemas variacionales clásicos
? La curva de descenso más rápido entre dos puntos es
- [x] una cicloide
- [ ] una recta :: Es la más corta, no la más rápida.
- [ ] un arco de círculo :: Galileo lo creyó, pero es más lento que la cicloide.
> Beltrami da $y(1+y'^2)=2a$, cuya solución es $x=a(t-\sin t)$, $y=a(1-\cos t)$.

? En una braquistócrona con $a=0.5$ m, ¿cuánto tarda la bolita en llegar al punto más bajo, en s?
= 0.7096 ~ 0.005
> $T=\pi\sqrt{a/g}=\pi\sqrt{0.5/9.8}\approx0.710$ s.

? La forma de una cadena colgante sale de minimizar
- [x] la energía potencial con la longitud fija
- [ ] la longitud con los extremos fijos :: Eso da una recta.
- [ ] el área bajo la curva :: No es la física del problema.
> $\int y\,ds$ con $\int ds=\ell$: un problema isoperimétrico, con multiplicador.

? Si dos anillos de radio $R$ se separan hasta $2b>1.33R$,
- [x] no hay catenoide y la película se rompe
- [ ] hay un único catenoide :: Hay uno solo justo en el límite, no más allá.
- [ ] el catenoide se vuelve un cilindro :: Un cilindro no es una superficie mínima de revolución.
> $R=a\cosh(b/a)$ solo tiene solución si $b/R\leq0.663$.

? Con $60$ m de cuerda contra una costa recta, ¿qué área máxima, en m², se puede encerrar?
= 573 ~ 3
> Semicírculo: $\frac{\ell^2}{2\pi}=\frac{3600}{2\pi}\approx573$ m².

? Las geodésicas de una esfera son
- [x] círculos máximos
- [ ] paralelos de latitud :: Solo el ecuador es geodésica.
- [ ] hélices :: Esas son las del cilindro.
> Están en planos que pasan por el centro.
```

## Tarjetas de repaso

<details>
<summary>🃏 Braquistócrona</summary>

$T=\int\frac{ds}{\sqrt{2gy}}$; Beltrami: $y(1+y'^2)=2a$; cicloide $x=a(t-\sin t)$, $y=a(1-\cos t)$; $T=\sqrt{a/g}\,t_B$. Si $x_B/y_B>\pi/2$, baja por debajo de $B$.

</details>

<details>
<summary>🃏 Catenaria y catenoide</summary>

Cadena: $\min\int y\,ds$ con $\int ds=\ell$ → $y=\lambda+a\cosh\frac{x-x_0}a$; $\ell=2a\sinh\frac ba$. Película: $y=a\cosh\frac xa$ con $R=a\cosh\frac ba$; existe solo si $b/R\leq0.663$.

</details>

<details>
<summary>🃏 Dido</summary>

$\max\int y\,dx$ con longitud fija → arco de círculo de radio $\lambda$. Contra una costa: semicírculo, $A=\frac{\ell^2}{2\pi}$. Sin costa: $A\leq\frac{P^2}{4\pi}$.

</details>

<details>
<summary>🃏 Geodésicas</summary>

Plano: rectas. Cilindro: hélices (desenrollar). Esfera: círculos máximos ($\cot\theta=k\cos(\varphi-\varphi_0)$, planos por el centro).

</details>

<details>
<summary>🃏 Bernoulli y tautócrona</summary>

Snell con $v=\sqrt{2gy}$: $\frac{\sin\alpha}{\sqrt y}=$ constante → cicloide. Desde cualquier altura de la cicloide, el tiempo al fondo es $\pi\sqrt{a/g}$.

</details>

## Para leer más

- **Goldstein** (en el Drive): el segundo capítulo, con la **superficie mínima de revolución** (y su discusión de cuándo no hay solución) y la braquistócrona.
- **Stewart** y **Apostol 1**: las secciones de longitud de arco, áreas de superficies de revolución y la cicloide, para los funcionales de esta unidad.
- Lecturas estándar que no tienes: Marion y Thornton, el capítulo de cálculo de variaciones (con la braquistócrona y la geodésica de la esfera); Courant y Robbins,
  *¿Qué son las matemáticas?*, el capítulo de máximos y mínimos, con las películas de jabón y el problema isoperimétrico.
