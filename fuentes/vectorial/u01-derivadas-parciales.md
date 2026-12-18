# U01 · Funciones de varias variables y derivadas parciales

**Tiempo estimado:** 2.5 h · **Prerrequisitos:** [repaso de derivadas](../modulo0/repasos/derivadas.ipynb)
y [repaso de vectores](../modulo0/repasos/vectores.ipynb).
**Al terminar podrás:** leer una función de dos o tres variables con su gráfica y sus curvas de
nivel, reconocer cuándo un límite en el plano no existe, calcular derivadas parciales de
cualquier orden, escribir el plano tangente y usar la diferencial para propagar errores de
medición.

## La idea · Esencial

En física casi nada depende de una sola variable. La temperatura de un cuarto es $T(x,y,z)$; la
presión de un gas ideal es $P(V,T)=\frac{nRT}{V}$; el potencial de una carga puntual es
$V(x,y,z)=\frac{kq}{\sqrt{x^2+y^2+z^2}}$. Hay dos maneras de "ver" una función $z=f(x,y)$:

- su **gráfica**, una superficie en el espacio (un paisaje con montañas y valles);
- sus **curvas de nivel** $f(x,y)=c$, como en un mapa topográfico. Las isotermas de un mapa del
  clima y las equipotenciales de E&M son curvas (o superficies) de nivel.

¿Y la derivada? En un paisaje la pendiente depende de **hacia dónde** camines. Lo más simple es
caminar en las direcciones de los ejes: la pendiente al caminar hacia el este (solo cambia $x$)
es la **derivada parcial** $\frac{\partial f}{\partial x}$, y hacia el norte (solo cambia $y$),
$\frac{\partial f}{\partial y}$. Cada una es una derivada de una variable de siempre, con la otra
letra congelada.

## 1. Funciones, gráficas y curvas de nivel · Esencial

Una función $f:D\subseteq\mathbb R^2\to\mathbb R$ asigna un número a cada punto $(x,y)$ de su
**dominio** $D$. Ejemplos que vas a ver una y otra vez:

| Función | Gráfica | Curvas de nivel |
|---|---|---|
| $x^2+y^2$ | paraboloide (un tazón) | círculos centrados en el origen |
| $x^2-y^2$ | silla de montar | hipérbolas |
| $\sqrt{9-x^2-y^2}$ | media esfera de radio 3 | círculos de radio $\le3$ |
| $e^{-(x^2+y^2)}$ | colina (campana) | círculos |
| $ax+by+c$ | plano | rectas paralelas |

Para tres variables, $w=f(x,y,z)$, la gráfica viviría en cuatro dimensiones, pero las
**superficies de nivel** $f(x,y,z)=c$ se pueden dibujar. Las del potencial de una carga puntual
son esferas: las superficies equipotenciales.

**Cómo leer un mapa de curvas de nivel:** si las curvas (dibujadas con el mismo salto $\Delta c$)
están **juntas**, la función cambia rápido; si están **separadas**, el terreno es plano.

## 2. Límites y continuidad · Esencial

$\lim_{(x,y)\to(a,b)}f(x,y)=L$ significa que $f$ se acerca a $L$ **sin importar por qué camino**
se llegue a $(a,b)$. En una variable solo hay dos caminos (izquierda y derecha); en el plano hay
infinitos: rectas, parábolas, espirales…

**Para probar que un límite no existe**, basta encontrar dos caminos con límites distintos.

### Ejemplo 1

$f(x,y)=\dfrac{xy}{x^2+y^2}$ cerca del origen. Por la recta $y=mx$:

$$
f(x,mx)=\frac{mx^2}{x^2+m^2x^2}=\frac{m}{1+m^2},
$$

que depende de $m$: por el eje $x$ ($m=0$) da $0$, por la diagonal ($m=1$) da $\frac12$. **El
límite no existe.** (En la simulación, la superficie tiene una "rampa en espiral" en el origen.)

**Para probar que un límite sí existe**, comprobar muchos caminos no basta. Una técnica útil son
las **coordenadas polares**: si $|f-L|\le g(r)$ con $g(r)\to0$, el límite es $L$.

### Ejemplo 2

$\dfrac{x^2y}{x^2+y^2}$: con $x=r\cos\theta$, $y=r\sin\theta$ queda $r\cos^2\theta\sin\theta$, y
$|r\cos^2\theta\sin\theta|\le r\to0$. El límite es $0$.

**Continuidad.** $f$ es continua en $(a,b)$ si el límite existe y vale $f(a,b)$. Los polinomios,
las funciones racionales donde el denominador no se anula, y las composiciones de funciones
continuas ($e^{xy}$, $\sin(x^2+y)$, …) son continuas.

## 3. Derivadas parciales · Esencial

$$
f_x(a,b)=\frac{\partial f}{\partial x}(a,b)=\lim_{h\to0}\frac{f(a+h,b)-f(a,b)}{h},\qquad
f_y(a,b)=\frac{\partial f}{\partial y}(a,b)=\lim_{h\to0}\frac{f(a,b+h)-f(a,b)}{h}.
$$

**Interpretación geométrica:** corta la gráfica con el plano vertical $y=b$. Queda una curva
$z=f(x,b)$, y $f_x(a,b)$ es la pendiente de su recta tangente en $x=a$. Lo mismo con $x=a$ para
$f_y$.

**Regla práctica:** para derivar respecto a $x$, trata todas las demás letras como constantes.

### Ejemplo 3

$f(x,y)=x^3y^2+e^{xy}$:

$$
f_x=3x^2y^2+y\,e^{xy},\qquad f_y=2x^3y+x\,e^{xy}.
$$

En $e^{xy}$, derivar respecto a $x$ con la regla de la cadena saca el factor $y$ (la derivada del
exponente respecto a $x$).

### Ejemplo 4 (gas ideal)

$P=\frac{nRT}{V}$: $\left(\frac{\partial P}{\partial T}\right)_V=\frac{nR}{V}$ (calentar a volumen
fijo sube la presión), $\left(\frac{\partial P}{\partial V}\right)_T=-\frac{nRT}{V^2}$ (comprimir a
temperatura fija también). En termodinámica el subíndice dice qué variable se mantiene fija,
porque eso cambia el resultado.

### Derivadas de orden superior

$f_{xx}=\frac{\partial^2f}{\partial x^2}$, $f_{xy}=\frac{\partial}{\partial y}\left(\frac{\partial f}{\partial x}\right)$, etc.

> **Teorema de Clairaut (o de Schwarz).** Si $f_{xy}$ y $f_{yx}$ son continuas, son iguales:
> $f_{xy}=f_{yx}$. El orden de derivación no importa.

Con el ejemplo 3: $f_{xy}=6x^2y+e^{xy}+xy\,e^{xy}$ y $f_{yx}$ da lo mismo.

### Ecuaciones con derivadas parciales

Las leyes de la física de medios continuos son ecuaciones con derivadas parciales:

$$
\underbrace{\frac{\partial u}{\partial t}=\alpha\frac{\partial^2u}{\partial x^2}}_{\text{calor}},\qquad
\underbrace{\frac{\partial^2y}{\partial t^2}=v^2\frac{\partial^2y}{\partial x^2}}_{\text{onda}},\qquad
\underbrace{\frac{\partial^2V}{\partial x^2}+\frac{\partial^2V}{\partial y^2}+\frac{\partial^2V}{\partial z^2}=0}_{\text{Laplace}}.
$$

Comprobar que una función cumple una de ellas es un buen ejercicio de derivadas parciales.

### Ejemplo 5

$y(x,t)=\sin(x-vt)$: $y_{tt}=-v^2\sin(x-vt)$ y $y_{xx}=-\sin(x-vt)$, así que $y_{tt}=v^2y_{xx}$.
Cualquier forma $f(x-vt)$ cumple la ecuación de onda: es un pulso que viaja a velocidad $v$ sin
deformarse.

> **Conexión con Oscilaciones y Ondas.** La ecuación de onda aparece en la
> [U07 de Oscilaciones](../oscilaciones/u07-limite-continuo.ipynb) como límite de una cadena de
> masas y resortes, y sus soluciones viajeras $f(x-vt)+g(x+vt)$ son la solución de d'Alembert.
> Todo lo que necesitas para manipularla son las derivadas parciales de esta unidad.

## Simulación: cortes, pendientes y curvas de nivel

Elige una función y mueve el punto $(a,b)$. A la izquierda, la superficie con el corte $y=b$ (en
rojo) y su recta tangente, cuya pendiente es $f_x(a,b)$. A la derecha, el mapa de curvas de
nivel con el mismo punto. Fíjate en que donde las curvas de nivel están juntas, la pendiente es
grande. Con la función $\frac{xy}{x^2+y^2}$ verás que todas las curvas de nivel llegan al origen:
por eso el límite no existe ahí.

```{code-cell}
:tags: [hide-input]
FUNCIONES = {
    "colina e^(-(x²+y²))": lambda x, y: np.exp(-(x**2 + y**2)),
    "silla x² - y²": lambda x, y: x**2 - y**2,
    "paraboloide x² + y²": lambda x, y: x**2 + y**2,
    "dos colinas": lambda x, y: np.exp(-((x - 1)**2 + y**2)) + 0.7 * np.exp(-((x + 1)**2 + (y - 0.8)**2)),
    "xy/(x²+y²)": lambda x, y: np.where(x**2 + y**2 > 1e-12, x * y / (x**2 + y**2 + 1e-300), 0.0),
}

def dibujar_parcial(funcion="colina e^(-(x²+y²))", a=0.6, b=0.3):
    f = FUNCIONES[funcion]
    g = np.linspace(-2, 2, 81)
    X, Y = np.meshgrid(g, g)
    Z = f(X, Y)
    h = 1e-5
    fx = (f(a + h, b) - f(a - h, b)) / (2 * h)
    fy = (f(a, b + h) - f(a, b - h)) / (2 * h)
    fab = float(f(a, b))
    fig = plt.figure(figsize=(11, 4.6))
    eje = fig.add_subplot(1, 2, 1, projection="3d")
    eje.plot_surface(X, Y, Z, cmap="viridis", alpha=0.55, linewidth=0)
    eje.plot(g, np.full_like(g, b), f(g, b), color="C3", lw=2.5, label="corte y = b")
    t = np.linspace(-0.7, 0.7, 2)
    eje.plot(a + t, np.full_like(t, b), fab + fx * t, color="k", lw=2, label="tangente")
    eje.scatter([a], [b], [fab], color="k", s=30)
    eje.set_xlabel("x"); eje.set_ylabel("y"); eje.set_zlabel("z")
    eje.set_title(f"f_x({a:.2f}, {b:.2f}) = {fx:.3f}")
    eje.legend(loc="upper left", fontsize=8)
    eje2 = fig.add_subplot(1, 2, 2)
    cs = eje2.contour(X, Y, Z, levels=15, cmap="viridis")
    eje2.clabel(cs, fontsize=7, fmt="%.2f")
    eje2.axhline(b, color="C3", lw=1.5, ls="--")
    eje2.plot(a, b, "ko")
    eje2.set_aspect("equal"); eje2.set_xlabel("x"); eje2.set_ylabel("y")
    eje2.set_title(f"curvas de nivel · f_y({a:.2f}, {b:.2f}) = {fy:.3f}")
    plt.tight_layout(); plt.show()

dibujar_parcial()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_parcial, funcion=Dropdown(options=list(FUNCIONES)),
         a=FloatSlider(value=0.6, min=-1.8, max=1.8, step=0.05),
         b=FloatSlider(value=0.3, min=-1.8, max=1.8, step=0.05));
```

## 4. Plano tangente, aproximación lineal y diferencial · Esencial

Cerca de un punto, una superficie suave se parece a un plano. Ese plano debe pasar por
$(a,b,f(a,b))$ y tener pendientes $f_x$ y $f_y$ en las direcciones de los ejes:

$$
z=f(a,b)+f_x(a,b)\,(x-a)+f_y(a,b)\,(y-b).
$$

Leído como aproximación, $f(x,y)\approx f(a,b)+f_x\,\Delta x+f_y\,\Delta y$. Y en forma de
**diferencial**:

$$
df=\frac{\partial f}{\partial x}dx+\frac{\partial f}{\partial y}dy .
$$

Cada variable aporta "su pendiente por su cambio", y los aportes se suman.

### Ejemplo 6

Plano tangente a $z=x^2+y^2$ en $(1,2)$: $f=5$, $f_x=2$, $f_y=4$, así que
$z=5+2(x-1)+4(y-2)$. Para estimar $f(1.1,\,1.9)$: $5+0.2-0.4=4.8$ (exacto $4.82$).

### Ejemplo 7 (propagación de errores)

En el laboratorio mides $L$ y $T$ de un péndulo y calculas $g=\frac{4\pi^2L}{T^2}$. ¿Cuánto afectan
los errores de medición? Con la diferencial (lo más cómodo es tomar logaritmo antes de derivar):

$$
\ln g=\ln(4\pi^2)+\ln L-2\ln T\quad\Longrightarrow\quad\frac{dg}{g}=\frac{dL}{L}-2\frac{dT}{T}.
$$

El periodo pesa **el doble** que la longitud: un error del 1 % en $T$ da un 2 % en $g$. Por eso
conviene medir muchas oscilaciones y dividir.

> **Conexión con Probabilidad y laboratorios.** Si los errores de $L$ y $T$ son aleatorios e
> independientes, no se suman en valor absoluto sino **en cuadratura**:
> $\frac{\sigma_g}{g}=\sqrt{\left(\frac{\sigma_L}{L}\right)^2+\left(2\frac{\sigma_T}{T}\right)^2}$. Las
> derivadas parciales dicen cuánto pesa cada error; la estadística dice cómo combinarlos. Lo
> verás en la [U10 de Probabilidad](../probabilidad/u10-regresion.ipynb).

## 5. Diferenciabilidad · Para profundizar

Que existan $f_x$ y $f_y$ **no basta** para que la superficie tenga plano tangente: las parciales
solo miran dos direcciones. La definición correcta pide que el error del plano tangente sea
pequeño comparado con la distancia, en **todas** las direcciones:

$$
\lim_{(h,k)\to(0,0)}\frac{f(a+h,b+k)-f(a,b)-f_x h-f_y k}{\sqrt{h^2+k^2}}=0 .
$$

El ejemplo clásico es $\frac{xy}{x^2+y^2}$ (con $f(0,0)=0$): en el origen $f_x=f_y=0$ (sobre los
ejes la función vale 0), pero ni siquiera es continua. La buena noticia: **si las parciales
existen y son continuas cerca del punto, $f$ es diferenciable.** Casi todas las funciones de la
física cumplen esto.

## Ejercicios

**1 ★.** Dominio y curvas de nivel de $f(x,y)=\sqrt{9-x^2-y^2}$. ¿Qué forma tiene la gráfica?

<details>
<summary>Solución completa</summary>

Dominio: $x^2+y^2\le9$ (disco cerrado de radio 3). Curvas de nivel $f=c$ ($0\le c\le3$):
círculos $x^2+y^2=9-c^2$. La gráfica es la mitad superior de la esfera de radio 3.

</details>

**2 ★.** Calcula $f_x$ y $f_y$: (a) $x^2y^3-4xy$; (b) $e^x\sin y$; (c) $\ln(x^2+y^2)$.

<details>
<summary>Solución completa</summary>

(a) $f_x=2xy^3-4y$, $f_y=3x^2y^2-4x$. (b) $f_x=e^x\sin y$, $f_y=e^x\cos y$.
(c) $f_x=\frac{2x}{x^2+y^2}$, $f_y=\frac{2y}{x^2+y^2}$.

</details>

**3 ★ · opcional** *(salta si el 2 te salió sin dudar).* $f_x$ y $f_y$ de $\frac xy$ y de $\arctan\frac yx$.

<details>
<summary>Solución completa</summary>

$\frac xy$: $f_x=\frac1y$, $f_y=-\frac{x}{y^2}$. $\arctan\frac yx$: $f_x=\frac{-y/x^2}{1+y^2/x^2}=-\frac{y}{x^2+y^2}$,
$f_y=\frac{x}{x^2+y^2}$.

</details>

**4 ★★.** (a) Muestra que $\lim_{(x,y)\to(0,0)}\frac{x^2-y^2}{x^2+y^2}$ no existe. (b) Muestra que
$\lim_{(x,y)\to(0,0)}\frac{x^3}{x^2+y^2}=0$.

<details>
<summary>Pista 1</summary>

(a) Compara el eje $x$ con el eje $y$. (b) Polares: $\frac{r^3\cos^3\theta}{r^2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) Por el eje $x$ vale $1$; por el eje $y$, $-1$. (b) $|r\cos^3\theta|\le r\to0$.

</details>

**5 ★★.** Verifica Clairaut para $f(x,y)=x\sin(xy)$.

<details>
<summary>Solución completa</summary>

$f_x=\sin(xy)+xy\cos(xy)$; $f_{xy}=x\cos(xy)+x\cos(xy)-x^2y\sin(xy)=2x\cos(xy)-x^2y\sin(xy)$.
$f_y=x^2\cos(xy)$; $f_{yx}=2x\cos(xy)-x^2y\sin(xy)$. Iguales ✓.

</details>

**6 ★★.** (a) Comprueba que $u(x,t)=e^{-\alpha k^2t}\sin kx$ cumple la ecuación del calor
$u_t=\alpha u_{xx}$. ¿Qué le pasa a la temperatura con el tiempo? (b) Comprueba que
$y=f(x+vt)$ cumple la ecuación de onda para cualquier $f$ dos veces derivable.

<details>
<summary>Pista 1</summary>

(b) Regla de la cadena: $\frac{\partial}{\partial t}f(x+vt)=v\,f'(x+vt)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $u_t=-\alpha k^2u$ y $u_{xx}=-k^2u$ ✓. El perfil senoidal se aplana exponencialmente, más
rápido mientras más corto sea (mayor $k$): las irregularidades finas desaparecen primero.
(b) $y_{tt}=v^2f''$ y $y_{xx}=f''$ ✓. Es un pulso que viaja hacia la izquierda.

</details>

**7 ★★.** Plano tangente a $z=\ln(x^2+y^2)$ en $(1,0)$, y estimación de $\ln(1.1^2+0.1^2)$.

<details>
<summary>Solución completa</summary>

$f(1,0)=0$, $f_x=2$, $f_y=0$: $z=2(x-1)$. Estimación: $2(0.1)=0.2$; exacto $\ln1.22=0.199$.

</details>

**8 ★★.** Comprueba que $V=\ln(x^2+y^2)$ cumple la ecuación de Laplace en dos dimensiones,
$V_{xx}+V_{yy}=0$, fuera del origen. (Salvo constantes, es el potencial de un hilo cargado.)

<details>
<summary>Solución completa</summary>

$V_x=\frac{2x}{x^2+y^2}$, $V_{xx}=\frac{2(x^2+y^2)-4x^2}{(x^2+y^2)^2}=\frac{2(y^2-x^2)}{(x^2+y^2)^2}$; por
simetría $V_{yy}=\frac{2(x^2-y^2)}{(x^2+y^2)^2}$. Suman 0 ✓.

</details>

**9 ★★★.** Mides $L=1.000\pm0.002$ m y $T=2.006\pm0.004$ s. Calcula $g$ y su incertidumbre
(a) en el peor caso (errores sumados en valor absoluto) y (b) en cuadratura.

<details>
<summary>Pista 1</summary>

Usa $\frac{dg}{g}=\frac{dL}{L}-2\frac{dT}{T}$ con $\frac{dL}{L}=0.002$ y $\frac{dT}{T}\approx0.002$.

</details>

<details>
<summary>Solución completa</summary>

$g=\frac{4\pi^2(1.000)}{2.006^2}=9.811$ m/s². (a) $\frac{\Delta g}{g}=0.002+2(0.002)=0.006$:
$g=9.81\pm0.06$. (b) $\sqrt{0.002^2+0.004^2}=0.0045$: $g=9.81\pm0.04$ m/s².

</details>

**10 ★★.** Para el gas ideal $PV=nRT$, calcula $\left(\frac{\partial P}{\partial V}\right)_T\left(\frac{\partial V}{\partial T}\right)_P\left(\frac{\partial T}{\partial P}\right)_V$.
¿Por qué no da 1, como sugeriría "cancelar" los $\partial$?

<details>
<summary>Solución completa</summary>

$\left(-\frac{nRT}{V^2}\right)\left(\frac{nR}{P}\right)\left(\frac{V}{nR}\right)=-\frac{nRT}{PV}=-1$. Las derivadas
parciales no son fracciones: cada una mantiene fija una variable distinta. (Es la "regla cíclica"
de la termodinámica.)

</details>

**11 ★★★ · para profundizar.** Con $f(x,y)=\frac{xy}{x^2+y^2}$ y $f(0,0)=0$: calcula $f_x(0,0)$ y $f_y(0,0)$ con la
definición y explica por qué $f$ no es diferenciable en el origen.

<details>
<summary>Solución completa</summary>

$f(h,0)=0$ para todo $h$, así que $f_x(0,0)=\lim\frac{0-0}{h}=0$; igual $f_y(0,0)=0$. Si fuera
diferenciable, sería continua, y por el ejemplo 1 ni siquiera tiene límite en el origen.

</details>

## Errores comunes

- **Olvidar la regla de la cadena** al derivar parcialmente: $\frac{\partial}{\partial x}e^{xy}=ye^{xy}$, no $e^{xy}$.
- **Derivar la "constante" que no es constante**: en $f_x$, un término que solo tiene $y$ se
  deriva a 0; uno que tiene $x$ e $y$ no.
- **Probar un límite con rectas y declarar que existe.** Las rectas pueden dar todas lo mismo y
  el límite no existir (prueba $\frac{x^2y}{x^4+y^2}$ por $y=x^2$).
- **Creer que existir parciales implica diferenciabilidad** (o continuidad). Hace falta que sean
  continuas.

## Quiz

```{quiz} U01 · Derivadas parciales
? Si $f(x,y)=x^2y$, ¿cuánto vale $f_y(2,3)$?
= 4
> $f_y=x^2$, y en $(2,3)$ vale 4.

? Las curvas de nivel de $f(x,y)=x^2+4y^2$ son:
- [x] elipses
- [ ] círculos :: Los coeficientes de $x^2$ y $y^2$ son distintos.
- [ ] hipérbolas :: Eso pasaría con un signo menos.
- [ ] parábolas
> $x^2+4y^2=c$ es una elipse con semiejes $\sqrt c$ y $\frac{\sqrt c}{2}$.

? Para $f=x^3y^2$, ¿cuánto vale $f_{xy}$ en $(1,1)$?
= 6
> $f_x=3x^2y^2$, $f_{xy}=6x^2y$.

? Por la recta $y=x$ un límite en el origen da 2 y por el eje $x$ da 0. Entonces:
- [x] el límite no existe
- [ ] el límite es 1, el promedio
- [ ] hay que probar más rectas para decidir :: Con dos caminos distintos ya basta para decir que no existe.
> El límite tiene que ser el mismo por todos los caminos.

? El plano tangente a $z=f(x,y)$ en $(a,b)$ es:
- [x] $z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)$
- [ ] $z=f_x(a,b)(x-a)+f_y(a,b)(y-b)$ :: Falta que pase por el punto $(a,b,f(a,b))$.
- [ ] $z=f(a,b)+f_x(a,b)\,x+f_y(a,b)\,y$ :: Los incrementos se miden desde $(a,b)$.
> Pasa por el punto y tiene las pendientes de los dos cortes.
```

## Tarjetas de repaso

<details>
<summary>Ver una función de dos variables</summary>

Gráfica $z=f(x,y)$ (superficie) o curvas de nivel $f=c$ (mapa). Curvas juntas = cambio rápido.
Tres variables: superficies de nivel (equipotenciales).

</details>

<details>
<summary>Límites en el plano</summary>

Dos caminos con límites distintos ⇒ no existe. Para probar que existe: polares y $|f-L|\le g(r)\to0$.

</details>

<details>
<summary>Derivada parcial</summary>

$f_x$: derivar en $x$ con las demás letras fijas. Es la pendiente del corte $y=b$.
Clairaut: $f_{xy}=f_{yx}$ si son continuas.

</details>

<details>
<summary>Plano tangente y diferencial</summary>

$z=f(a,b)+f_x(x-a)+f_y(y-b)$; $df=f_xdx+f_ydy$.

</details>

<details>
<summary>Propagación de errores</summary>

Con logaritmos: $g=\frac{4\pi^2L}{T^2}\Rightarrow\frac{dg}g=\frac{dL}L-2\frac{dT}T$. Peor caso: suma de
valores absolutos; errores aleatorios: en cuadratura.

</details>

## Para leer más

- **Stewart** (*Cálculo de varias variables*): en el capítulo de **derivadas parciales**, las
  secciones **"Funciones de varias variables"**, **"Límites y continuidad"**, **"Derivadas
  parciales"** (con las ecuaciones de onda y de Laplace como ejemplos) y **"Planos tangentes y
  aproximaciones lineales"** (diferenciales).
- **Marsden-Tromba**: en el capítulo de **diferenciación**, la geometría de las funciones con
  valores reales (gráficas y conjuntos de nivel), **límites y continuidad**, **diferenciación**
  (con la definición precisa de diferenciabilidad) y **derivadas parciales iteradas**.
- **Apostol**, vol. 2: el capítulo de **cálculo diferencial de campos escalares y vectoriales**
  (derivadas direccionales y parciales, diferenciabilidad y la condición suficiente con
  parciales continuas).
