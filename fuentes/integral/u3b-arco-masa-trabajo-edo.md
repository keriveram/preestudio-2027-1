# U3B · Longitud de arco, superficies, centros de masa, trabajo e introducción a EDO

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U3A](u3a-areas-volumenes.ipynb).
**Al terminar podrás:** calcular longitudes de curvas y áreas de superficies de revolución,
encontrar centros de masa de varillas y láminas, calcular el trabajo de fuerzas variables
(resortes, bombeo) y resolver ecuaciones diferenciales separables como el decaimiento
radiactivo, el enfriamiento de Newton y la carga de un condensador.

## La idea · Esencial

Es la misma receta de la U3A (rebanar, aproximar, sumar) con otros pedazos típicos:

| Qué se calcula | Pedazo típico | Integral |
|---|---|---|
| Longitud de una curva | segmento recto $ds=\sqrt{dx^2+dy^2}$ | $\int ds$ |
| Área de superficie de revolución | anillo de radio $y$ y ancho $ds$ | $\int2\pi y\,ds$ |
| Masa de una varilla | trozo de masa $dm=\rho(x)\,dx$ | $\int\rho\,dx$ |
| Centro de masa | "brazo" $x$ por $dm$ | $\frac{1}{M}\int x\,dm$ |
| Trabajo | fuerza por desplazamiento corto | $\int F(x)\,dx$ |

Y una idea nueva: una **ecuación diferencial** (EDO) es una ley que dice cómo cambia algo, por
ejemplo "la rapidez con que se desintegra una muestra es proporcional a cuánta queda". Para
encontrar la cantidad misma hay que **integrar**. Las más sencillas, las *separables*, se
resuelven con lo que ya sabes.

## 1. Longitud de arco · Esencial

Un pedazo muy corto de curva es casi un segmento recto de longitud
$ds=\sqrt{dx^2+dy^2}=\sqrt{1+f'(x)^2}\,dx$:

$$
L=\int_a^b\sqrt{1+f'(x)^2}\,dx,\qquad\text{o, para una curva paramétrica, }L=\int_{t_0}^{t_1}\sqrt{x'(t)^2+y'(t)^2}\,dt .
$$

### Ejemplo 1

$y=x^{3/2}$ en $[0,4]$: $f'=\frac32x^{1/2}$ y

$$
L=\int_0^4\sqrt{1+\tfrac94x}\,dx=\frac{8}{27}\left[\left(1+\tfrac94x\right)^{3/2}\right]_0^4=\frac{8}{27}\left(10^{3/2}-1\right)\approx9.07 .
$$

### Ejemplo 2 (la catenaria)

Un cable colgante toma la forma $y=a\cosh\frac xa$. Como $1+\sinh^2u=\cosh^2u$, el integrando
queda sin raíz: la longitud entre $-b$ y $b$ es $\int_{-b}^{b}\cosh\frac xa\,dx=2a\sinh\frac ba$.

> **Conexión con Mecánica Analítica I.** ¿Por qué un cable cuelga en forma de $\cosh$? En la
> [U08 de Analítica](../analitica/u08-problemas-variacionales.ipynb) la integral de longitud se vuelve un **funcional**: la catenaria es la curva
> que hace mínima la energía potencial $\int y\,ds$ con la longitud fija, y la curva más corta entre dos puntos sale de minimizar esta
> misma $\int\sqrt{1+f'^2}\,dx$. La fórmula $2a\sinh\frac ba$ de este ejemplo es la que fija el parámetro $a$ de la cadena.

**Casi todas las longitudes de arco dan integrales sin primitiva elemental** (el perímetro de
una elipse, la longitud de $\sin x$). Por eso las funciones que sí salen son "de diseño", y en la
práctica se usa Simpson.

## Simulación: aproximar una curva con segmentos

La longitud es el límite de las longitudes de poligonales inscritas. Con pocos segmentos se
subestima; al aumentar $n$ se converge a $\int_0^\pi\sqrt{1+\cos^2x}\,dx\approx3.8202$.

```{code-cell}
:tags: [hide-input]
def dibujar_arco(n=4):
    x = np.linspace(0, np.pi, 500)
    xp = np.linspace(0, np.pi, n + 1)
    poligonal = np.sum(np.hypot(np.diff(xp), np.diff(np.sin(xp))))
    exacto = 3.8201977890277115
    plt.plot(x, np.sin(x), "k", lw=2, label="y = sin x")
    plt.plot(xp, np.sin(xp), "o-", color="C3", label=f"poligonal con {n} segmentos")
    plt.xlabel("x"); plt.ylabel("y"); plt.ylim(-0.05, 1.2)
    plt.title(f"longitud de la poligonal = {poligonal:.4f}   (exacta {exacto:.4f})")
    plt.legend(loc="lower center"); plt.gca().set_aspect("equal"); plt.show()

dibujar_arco()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_arco, n=IntSlider(value=4, min=1, max=40));
```

## 2. Área de una superficie de revolución · Esencial

Al girar un pedacito de curva de longitud $ds$ alrededor del eje $x$, barre un anillo (la franja
lateral de un cono truncado) de área $2\pi y\,ds$:

$$
S=2\pi\int_a^bf(x)\sqrt{1+f'(x)^2}\,dx .
$$

**Ojo:** el ancho del anillo es $ds$, no $dx$. Con $dx$ el área del cono saldría mal.

### Ejemplo 3 (la esfera)

$f=\sqrt{R^2-x^2}$, $f'=-\frac{x}{f}$, así que $f\sqrt{1+f'^2}=\sqrt{f^2+x^2}=R$:

$$
S=2\pi\int_{-R}^{R}R\,dx=4\pi R^2 .
$$

Dato curioso (Arquímedes): cada franja de la esfera entre dos planos paralelos tiene la misma
área que la franja correspondiente del cilindro que la envuelve, porque el integrando es
constante.

## 3. Momentos y centros de masa · Esencial

**Varilla** sobre el eje $x$, con densidad lineal $\rho(x)$ (kg/m):

$$
M=\int_a^b\rho(x)\,dx,\qquad\bar x=\frac1M\int_a^bx\,\rho(x)\,dx .
$$

**Lámina homogénea** entre $y=f(x)$ (arriba) y $y=g(x)$ (abajo), de área $A$. El centro de
masa (centroide) de cada franja vertical está en su punto medio, $\frac{f+g}{2}$:

$$
\bar x=\frac1A\int_a^bx\,\big[f(x)-g(x)\big]\,dx,\qquad
\bar y=\frac1A\int_a^b\frac12\big[f(x)^2-g(x)^2\big]\,dx .
$$

### Ejemplo 4 (varilla no homogénea)

Varilla de longitud $L$ con $\rho(x)=\rho_0\left(1+\frac xL\right)$ (más pesada en $x=L$):
$M=\frac32\rho_0L$ y $\int_0^Lx\rho\,dx=\rho_0\left(\frac{L^2}2+\frac{L^2}3\right)=\frac56\rho_0L^2$, así que
$\bar x=\frac{5L}{9}$: corrido hacia el lado pesado, como se esperaba.

### Ejemplo 5 (semicírculo)

Lámina semicircular de radio $R$ (arriba del eje $x$): por simetría $\bar x=0$, y

$$
\bar y=\frac{1}{\pi R^2/2}\int_{-R}^{R}\frac12(R^2-x^2)\,dx=\frac{2R^3/3}{\pi R^2/2}=\frac{4R}{3\pi}\approx0.42R .
$$

## 4. Trabajo · Esencial

Si la fuerza depende de la posición, $W=\int_a^bF(x)\,dx$. Dos casos típicos:

- **Resorte** (Hooke, $F=kx$): estirar de $x_1$ a $x_2$ cuesta $W=\frac12k(x_2^2-x_1^2)$.
- **Bombeo:** cada capa de líquido sube una distancia **diferente**; se rebana el líquido en
  capas horizontales.

### Ejemplo 6 (vaciar un tanque)

Un tanque cilíndrico de radio 1 m y altura 3 m está lleno de agua ($\rho=1000$ kg/m³). ¿Cuánto
trabajo cuesta bombear toda el agua por el borde superior? La capa a altura $y$, de grosor
$dy$, pesa $\rho g\pi(1)^2dy$ y sube $3-y$:

$$
W=\int_0^3\rho g\pi(3-y)\,dy=\rho g\pi\cdot\frac92\approx1.39\times10^5\ \text{J}.
$$

## 5. Introducción a las ecuaciones diferenciales · Esencial

Una ecuación **separable** tiene la forma $\frac{dy}{dx}=g(x)\,h(y)$. Se separan las variables y
se integra cada lado:

$$
\int\frac{dy}{h(y)}=\int g(x)\,dx .
$$

Aparece **una** constante de integración, que se fija con la condición inicial.

**Crecimiento y decaimiento exponencial.** $\frac{dy}{dt}=ky$ da
$\int\frac{dy}{y}=\int k\,dt$, $\ln|y|=kt+C$, es decir

$$
y(t)=y_0\,e^{kt}.
$$

Con $k<0$ es el **decaimiento radiactivo**: la semivida es $t_{1/2}=\frac{\ln2}{|k|}$.

**Ley de enfriamiento de Newton.** Un objeto a temperatura $T$ en un ambiente a $T_a$ cumple
$\frac{dT}{dt}=-k(T-T_a)$. Separando con $u=T-T_a$:

$$
T(t)=T_a+(T_0-T_a)\,e^{-kt}.
$$

### Ejemplo 7 (el tinto que se enfría)

Un tinto a 90 °C en una oficina a 20 °C baja a 60 °C en 10 minutos. Entonces
$40=70e^{-10k}$, $k=\frac{\ln(7/4)}{10}\approx0.056$ min⁻¹. ¿Cuándo llega a 40 °C? De
$20=70e^{-kt}$: $t=\frac{\ln3.5}{k}\approx22.4$ min.

> **Conexión con Electricidad y Magnetismo.** Al cargar un condensador $C$ a través de una
> resistencia $R$ con una batería $\varepsilon$, la ley de Kirchhoff da
> $R\frac{dq}{dt}+\frac qC=\varepsilon$, una EDO separable (ejercicio 10). Su solución,
> $q=C\varepsilon\left(1-e^{-t/RC}\right)$, es el circuito RC de la
> [U06 de E&M](../em/u06-corriente-circuitos-dc.ipynb).

## Simulación: la ley de enfriamiento y el método de Euler

Las flechas grises son el **campo de pendientes**: en cada punto $(t,T)$ indican la pendiente
$-k(T-T_a)$ que impone la ecuación. La solución sigue las flechas. En naranja, el **método de
Euler**: avanzar en pasos $h$ siguiendo la pendiente del punto actual. Con $h$ grande se
equivoca; con $h$ pequeño se acerca a la solución exacta.

```{code-cell}
:tags: [hide-input]
def dibujar_enfriamiento(k=0.056, T0=90.0, h=5.0):
    Ta = 20.0
    t = np.linspace(0, 60, 400)
    tt, TT = np.meshgrid(np.linspace(0, 60, 16), np.linspace(10, 100, 12))
    pend = -k*(TT - Ta)
    norma = np.sqrt(1 + (pend/1.5)**2)
    plt.quiver(tt, TT, 1/norma, pend/1.5/norma, color="0.7", angles="xy", width=0.003)
    plt.plot(t, Ta + (T0 - Ta)*np.exp(-k*t), "C0", lw=2.5, label="solución exacta")
    te, Te = [0.0], [T0]
    while te[-1] < 60:
        Te.append(Te[-1] + h*(-k*(Te[-1] - Ta))); te.append(te[-1] + h)
    plt.plot(te, Te, "o-", color="C1", ms=4, label=f"Euler con h = {h:.1f} min")
    plt.axhline(Ta, color="C3", ls="--", lw=1, label="ambiente 20 °C")
    plt.xlim(0, 60); plt.ylim(10, 100)
    plt.xlabel("tiempo t (min)"); plt.ylabel("temperatura T (°C)")
    plt.legend(loc="upper right", fontsize=9); plt.show()

dibujar_enfriamiento()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_enfriamiento, k=FloatSlider(min=0.01, max=0.2, step=0.002, value=0.056),
         T0=FloatSlider(min=10, max=100, step=1, value=90), h=FloatSlider(min=0.5, max=15, step=0.5, value=5));
```

Si $kh>1$, Euler "se pasa" del ambiente y oscila; si $kh>2$, explota.

> **Conexión con Oscilaciones y Ondas.** Con un oscilador ($\ddot x=-\omega^2x$) Euler es todavía peor:
> la energía crece en cada paso por un factor $1+\omega^2h^2$, con **cualquier** $h$. El
> [pre-módulo P2 de Oscilaciones](../oscilaciones/p2-edo-segundo-orden.ipynb) lo demuestra y muestra los
> remedios: Euler-Cromer y Runge-Kutta (`solve_ivp`).

## 6. Teorema de Pappus y la trompeta de Gabriel · Para profundizar

**Pappus.** Si una región plana de área $A$ gira alrededor de un eje que no la corta, el
volumen es $V=2\pi\bar d\,A$, donde $\bar d$ es la distancia del centroide al eje. (Para una
curva de longitud $L$: $S=2\pi\bar d\,L$.) Con el toro del ejercicio 9 de la U3A:
$V=2\pi R\cdot\pi a^2$, sin integrar.

**La trompeta de Gabriel.** Gira $y=\frac1x$, $x\ge1$, alrededor del eje $x$. El volumen es
$\pi\int_1^\infty\frac{dx}{x^2}=\pi$ (finito), pero la superficie es
$2\pi\int_1^\infty\frac1x\sqrt{1+\frac1{x^4}}\,dx\ge2\pi\int_1^\infty\frac{dx}{x}=\infty$.
"Se puede llenar con pintura, pero no pintar."

> **Conexión con Mecánica Analítica I (momentos de inercia).** Los centros de masa de esta unidad son integrales del mismo tipo que los momentos de inercia $I=\int\rho\,r^2\,dm$ del tensor de la [U15 de Analítica](../analitica/u15-cuerpo-rigido.ipynb), una dimensión más arriba.

## Ejercicios

**1 ★.** Calcula con la fórmula la longitud de $y=2x+1$ entre $x=0$ y $x=3$, y comprueba con
Pitágoras.

<details>
<summary>Solución completa</summary>

$\int_0^3\sqrt{1+4}\,dx=3\sqrt5$. Pitágoras: catetos 3 y 6, hipotenusa $\sqrt{45}=3\sqrt5$ ✓.

</details>

**2 ★★.** Longitud de $y=\frac{x^2}{2}-\frac{\ln x}{4}$ en $[1,2]$.

<details>
<summary>Pista 1</summary>

$y'=x-\frac{1}{4x}$. Calcula $1+y'^2$ y busca un cuadrado perfecto.

</details>

<details>
<summary>Solución completa</summary>

$1+y'^2=x^2+\frac12+\frac{1}{16x^2}=\left(x+\frac{1}{4x}\right)^2$. Así
$L=\int_1^2\left(x+\frac1{4x}\right)dx=\frac32+\frac{\ln2}{4}\approx1.673$.

</details>

**3 ★★.** Área de la superficie al girar $y=\sqrt x$, $0\le x\le2$, alrededor del eje $x$.

<details>
<summary>Pista 1</summary>

$\sqrt x\sqrt{1+\frac{1}{4x}}=\sqrt{x+\frac14}$.

</details>

<details>
<summary>Solución completa</summary>

$2\pi\int_0^2\sqrt{x+\frac14}\,dx=\frac{4\pi}{3}\left[\left(\tfrac94\right)^{3/2}-\left(\tfrac14\right)^{3/2}\right]=\frac{4\pi}3\cdot\frac{26}{8}=\frac{13\pi}{3}$.

</details>

**4 ★★.** Centroide de la región bajo $y=x^2$ en $[0,1]$.

<details>
<summary>Solución completa</summary>

$A=\frac13$; $\bar x=3\int_0^1x^3dx=\frac34$; $\bar y=3\int_0^1\frac{x^4}{2}dx=\frac{3}{10}$.

</details>

**5 ★ · opcional** *(salta si hiciste el ejemplo 4).* Centro de masa de una varilla en $[0,L]$ con
$\rho(x)=cx$.

<details>
<summary>Solución completa</summary>

$M=\frac{cL^2}{2}$, $\int_0^Lcx^2dx=\frac{cL^3}{3}$, así que $\bar x=\frac{2L}{3}$.

</details>

**6 ★★.** Estirar un resorte 0.1 m desde su longitud natural cuesta 2 J. ¿Cuánto cuesta
estirarlo de 0.1 m a 0.2 m?

<details>
<summary>Solución completa</summary>

$\frac12k(0.1)^2=2\Rightarrow k=400$ N/m. Entonces $W=\frac12\cdot400\,(0.2^2-0.1^2)=6$ J.

</details>

**7 ★★★.** Una cadena de 10 m y 2 kg/m cuelga del techo de un edificio. ¿Cuánto trabajo cuesta
subirla toda?

<details>
<summary>Pista 1</summary>

Rebana la cadena: el trozo que está a $y$ metros debajo del techo pesa $2g\,dy$ y debe subir $y$.

</details>

<details>
<summary>Solución completa</summary>

$W=\int_0^{10}2g\,y\,dy=g\cdot100=980$ J. (Equivale a subir toda la masa, 20 kg, la distancia de
su centro de masa, 5 m.)

</details>

**8 ★★.** Resuelve $\frac{dy}{dx}=xy$ con $y(0)=2$.

<details>
<summary>Pista 1</summary>

$\int\frac{dy}{y}=\int x\,dx$.

</details>

<details>
<summary>Solución completa</summary>

$\ln|y|=\frac{x^2}{2}+C$, así que $y=Ae^{x^2/2}$ con $A=2$: $y=2e^{x^2/2}$.

</details>

**9 ★★.** El carbono-14 tiene semivida de 5730 años. Un hueso conserva el 30 % del C-14
original. ¿Qué edad tiene?

<details>
<summary>Pista 1</summary>

$k=\frac{\ln2}{5730}$ y $0.3=e^{-kt}$.

</details>

<details>
<summary>Solución completa</summary>

$t=\frac{\ln(1/0.3)}{\ln2}\cdot5730\approx9950$ años.

</details>

**10 ★★★.** Circuito RC: $R\frac{dq}{dt}+\frac qC=\varepsilon$ con $q(0)=0$. Resuélvela. Con
$R=10$ kΩ, $C=100$ μF y $\varepsilon=9$ V, ¿cuánto tarda en llegar al 99 % de la carga final?

<details>
<summary>Pista 1</summary>

Reescribe como $\frac{dq}{dt}=-\frac{1}{RC}(q-C\varepsilon)$: es como la ley de enfriamiento.

</details>

<details>
<summary>Pista 2</summary>

$\int\frac{dq}{q-C\varepsilon}=-\int\frac{dt}{RC}$.

</details>

<details>
<summary>Solución completa</summary>

$q(t)=C\varepsilon\left(1-e^{-t/RC}\right)$. Aquí $RC=10^4\cdot10^{-4}=1$ s. El 99 % se alcanza
cuando $e^{-t}=0.01$: $t=\ln100\approx4.6$ s (unas cinco constantes de tiempo).

</details>

**11 ★★★ · para profundizar.** Usa Pappus para obtener el área de la superficie del toro (círculo de radio $a$
cuyo centro gira a distancia $R$).

<details>
<summary>Solución completa</summary>

La curva es la circunferencia, de longitud $2\pi a$, y su centroide recorre $2\pi R$:
$S=2\pi R\cdot2\pi a=4\pi^2Ra$.

</details>

## Errores comunes

- **Olvidar el cuadrado o la raíz** en la longitud: es $\sqrt{1+f'^2}$, no $1+f'$ ni $\sqrt{1+f'}$.
- **Usar $dx$ en vez de $ds$** en el área de superficie.
- **Bombeo con la distancia fija:** cada capa sube una distancia distinta; esa distancia va
  dentro de la integral.
- **Constante mal puesta en la EDO:** de $\ln|y|=\frac{x^2}2+C$ sale $y=Ae^{x^2/2}$, **no**
  $y=e^{x^2/2}+C$.

## Quiz

```{quiz} U3B · Arco, masa, trabajo y EDO
? La longitud de $y=f(x)$ entre $a$ y $b$ es:
- [x] $\int_a^b\sqrt{1+f'(x)^2}\,dx$
- [ ] $\int_a^b\sqrt{1+f(x)^2}\,dx$ :: Va la derivada, no la función.
- [ ] $\int_a^b\left(1+f'(x)\right)dx$
> Pitágoras en un pedazo corto: $ds=\sqrt{dx^2+dy^2}$.

? Una varilla de 2 m tiene densidad $\rho(x)=3x^2$ kg/m. ¿Dónde está su centro de masa (en m)?
= 3/2
> $M=\int_0^23x^2dx=8$ y $\int_0^23x^3dx=12$: $\bar x=\frac{12}{8}=1.5$ m.

? Para estirar un resorte de $k=50$ N/m desde su longitud natural hasta 0.2 m hacen falta (en J):
= 1
> $\frac12\cdot50\cdot0.04=1$ J.

? La solución de $\frac{dy}{dt}=-3y$ con $y(0)=5$ es:
- [x] $y=5e^{-3t}$
- [ ] $y=e^{-3t}+5$ :: Revisa: $y(0)=6$ y además no cumple la ecuación.
- [ ] $y=5-3t$
> Decaimiento exponencial con $k=-3$.

? Una muestra tiene semivida de 8 días. ¿Qué fracción queda a los 24 días?
= 1/8
> Tres semividas: $\left(\frac12\right)^3$.
```

## Tarjetas de repaso

<details>
<summary>Longitud de arco y superficie de revolución</summary>

$L=\int\sqrt{1+f'^2}\,dx$; $S=2\pi\int f\sqrt{1+f'^2}\,dx$.

</details>

<details>
<summary>Centro de masa de una varilla y de una lámina</summary>

$\bar x=\frac{\int x\rho\,dx}{\int\rho\,dx}$; lámina: $\bar x=\frac1A\int x(f-g)$, $\bar y=\frac1A\int\frac12(f^2-g^2)$.

</details>

<details>
<summary>Trabajo</summary>

$W=\int F(x)\,dx$. Resorte: $\frac12k(x_2^2-x_1^2)$. Bombeo: rebanar en capas que suben distancias distintas.

</details>

<details>
<summary>EDO separable</summary>

$\frac{dy}{dx}=g(x)h(y)\Rightarrow\int\frac{dy}{h(y)}=\int g(x)\,dx$, una sola constante.

</details>

<details>
<summary>Tres soluciones exponenciales</summary>

$y=y_0e^{kt}$; $T=T_a+(T_0-T_a)e^{-kt}$; $q=C\varepsilon(1-e^{-t/RC})$.

</details>

## Para leer más

- **Stewart**: en "Más aplicaciones de la integración", **"Longitud de arco"**, **"Área de una
  superficie de revolución"** y **"Aplicaciones a la física y a la ingeniería"** (momentos y
  centros de masa, teorema de Pappus); en aplicaciones de la integración, **"Trabajo"**; en el
  capítulo de ecuaciones diferenciales, **"Ecuaciones separables"** y **"Modelos de crecimiento
  poblacional"**.
- **Apostol**, vol. 1: el capítulo de **introducción a las ecuaciones diferenciales** (ecuaciones
  lineales de primer orden, decaimiento radiactivo) y las aplicaciones de la integral al
  **trabajo**.
- **Kleppner-Kolenkow**: **centro de masa de cuerpos continuos** (capítulo de momentum) y
  **trabajo de fuerzas variables** (capítulo de energía).
- **Alonso-Finn**, vol. I: **centro de masa** y **trabajo y energía**, con más ejemplos físicos.
