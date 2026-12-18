# U10 · Regresión lineal simple e incertidumbre de la pendiente

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U03](u03-dos-variables-correlacion.ipynb) (covarianza y $r$), [U08](u08-estimacion-intervalos.ipynb)
(intervalos con la $t$, media ponderada y $\chi^2$ reducido) y derivadas parciales de Cálculo Vectorial.
**Al terminar podrás:** ajustar una recta por mínimos cuadrados a mano y con Python, interpretar la pendiente, el intercepto y $R^2$, leer un gráfico de
residuos, dar la incertidumbre y el intervalo de confianza de la pendiente, linealizar una ley física para sacar una constante de la pendiente, propagar
incertidumbres a una magnitud calculada y saber cuándo hace falta una regresión ponderada.

```{code-cell}
:tags: [hide-input]
from scipy import stats
```

## La idea · Esencial

En casi todo laboratorio hay una recta. Cuelgas masas de un resorte y mides el estiramiento: $F=kx$. Cambias la longitud de un péndulo y mides el
período: $T^2=\frac{4\pi^2}{g}L$. Descargas un condensador: $\ln V=\ln V_0-\frac t\tau$. La constante que buscas ($k$, $g$, $\tau$) está en la **pendiente**,
y los puntos no caen exactamente sobre una recta porque cada medición tiene ruido.

La regresión responde tres preguntas: **¿cuál es la mejor recta?** (mínimos cuadrados), **¿qué tan bien describe los datos?** ($R^2$ y residuos) y
**¿con qué incertidumbre queda la pendiente?** (su error estándar). La última es la que va en tu informe.

## 1. Mínimos cuadrados · Esencial

El modelo es $y_i=a+bx_i+\varepsilon_i$, con errores $\varepsilon_i$ independientes, de media $0$ y la misma varianza $\sigma^2$, y con los $x_i$ conocidos sin
error. Para una recta candidata, el **residuo** de cada punto es $e_i=y_i-(a+bx_i)$, lo que la recta no explica. La recta de **mínimos cuadrados** es la que
hace mínima la suma de los residuos al cuadrado:

$$S(a,b)=\sum_{i=1}^n\big(y_i-a-bx_i\big)^2 .$$

Igualando a cero las dos derivadas parciales salen las **ecuaciones normales**, y de ellas

$$b=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}=\frac{s_{xy}}{s_x^2},\qquad a=\bar y-b\,\bar x .$$

La pendiente es la covarianza de la U03 dividida por la varianza de $x$, y la recta pasa siempre por el punto $(\bar x,\bar y)$.

> **Conexión con Cálculo Vectorial.** Minimizar $S(a,b)$ es el problema de extremos de dos variables de la
> [U03 de Vectorial](../vectorial/u03-maximos-lagrange.ipynb): su ejercicio 10 ajusta la recta a $(0,1)$, $(1,3)$, $(2,4)$, $(3,6)$ y obtiene $b=1.6$ y
> $a=1.1$, con la hessiana que garantiza que es un mínimo. Aquí se usa la fórmula, pero es la misma cuenta.

**¿Por qué cuadrados?** Porque dan fórmulas cerradas, castigan más los residuos grandes y, si los errores son normales, la recta de mínimos cuadrados es
la de máxima verosimilitud. El precio es que un solo punto muy lejano la arrastra (U03).

## 2. Interpretar la recta · Esencial

**Ejemplo (ley de Hooke).** Se cuelgan masas de $50$ g en pasos y se mide el estiramiento:

| $x$ (m) | $0.021$ | $0.040$ | $0.062$ | $0.079$ | $0.101$ | $0.119$ |
|---|---|---|---|---|---|---|
| $F$ (N) | $0.49$ | $0.98$ | $1.47$ | $1.96$ | $2.45$ | $2.94$ |

El ajuste de $F$ contra $x$ da $b=24.8$ N/m y $a=-0.03$ N.

- **La pendiente** es lo que cambia $y$ por cada unidad de $x$, con sus unidades: aquí es la constante del resorte, $k\approx24.8$ N/m.
- **El intercepto** es el valor de $y$ en $x=0$. La ley de Hooke dice que debería ser $0$; salió $-0.03$ N, y la sección 4 dice si esa diferencia es
  significativa. A veces el intercepto no tiene sentido físico (extrapola fuera de los datos), y a veces revela un error sistemático, como un cero mal
  puesto en la regla.
- **No extrapolar.** La recta solo se probó entre $x=0.021$ y $0.119$ m. Un resorte estirado al doble puede dejar de ser lineal.

## 3. $R^2$ y residuos · Esencial

La variación total de $y$ se reparte en lo que explica la recta y lo que queda en los residuos:

$$\underbrace{\sum(y_i-\bar y)^2}_{\text{total}}=\underbrace{\sum(\hat y_i-\bar y)^2}_{\text{explicada}}+\underbrace{\sum e_i^2}_{\text{residual}},\qquad
R^2=\frac{\text{explicada}}{\text{total}}=1-\frac{\sum e_i^2}{\sum(y_i-\bar y)^2}.$$

En la regresión simple, $R^2=r^2$, el cuadrado del coeficiente de la U03. $R^2=0.999$ dice que la recta explica el $99.9\,\%$ de la variación de $y$.

**Pero $R^2$ alto no prueba que el modelo sea correcto.** El péndulo es el ejemplo clásico: $T$ contra $L$ es una curva ($T\propto\sqrt L$), y aun así una
recta ajustada da $R^2\approx0.99$. Lo que la delata es el **gráfico de residuos**, $e_i$ contra $x_i$. Si el modelo es bueno, los residuos se ven como ruido
sin forma alrededor de $0$. Si tienen forma (una U, una tendencia, un abanico que se abre), el modelo está mal o la varianza no es constante. Mira siempre
los residuos; la simulación lo muestra.

## Simulación: linealizar el péndulo y mirar los residuos

Se simulan $n$ períodos de un péndulo con $g=9.77\ \text{m/s}^2$, longitudes entre $0.2$ y $1.0$ m, y ruido en $T$. Escoge qué graficar. Con "$T$ contra $L$"
el $R^2$ sigue alto pero los residuos dibujan una curva; con "$T$ contra $\sqrt L$" o "$T^2$ contra $L$" son ruido. Con $T^2$ contra $L$, el título da
$g=\frac{4\pi^2}{b}$ con su incertidumbre.

```{code-cell}
:tags: [hide-input]
def pendulo(grafica="T² contra L", n=10, ruido=0.005):
    g0 = 9.77
    rng = np.random.default_rng(12)
    L = np.linspace(0.2, 1.0, n)
    T = 2 * np.pi * np.sqrt(L / g0) + rng.normal(0, ruido, n)
    if grafica == "T contra L":
        x, y, ex, ey = L, T, "L (m)", "T (s)"
    elif grafica == "T contra √L":
        x, y, ex, ey = np.sqrt(L), T, "√L (√m)", "T (s)"
    else:
        x, y, ex, ey = L, T**2, "L (m)", "T² (s²)"
    r = stats.linregress(x, y)
    e = y - (r.intercept + r.slope * x)
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.7))
    xx = np.linspace(x.min(), x.max(), 100)
    axs[0].plot(x, y, "o", color="C0", label="datos simulados")
    axs[0].plot(xx, r.intercept + r.slope * xx, color="C1", label=f"recta: b = {r.slope:.4f} ± {r.stderr:.4f}")
    axs[0].set_xlabel(ex); axs[0].set_ylabel(ey); axs[0].legend(fontsize=9)
    titulo = f"{grafica}:  R² = {r.rvalue**2:.5f}"
    if grafica == "T² contra L":
        g = 4 * np.pi**2 / r.slope
        titulo += f",  g = {g:.3f} ± {g * r.stderr / r.slope:.3f} m/s²"
    axs[0].set_title(titulo, fontsize=10)
    axs[1].axhline(0, color="k", lw=1)
    axs[1].plot(x, e, "o", color="C3")
    lim = 1.3 * max(np.abs(e).max(), 1e-6)
    axs[1].set_ylim(-lim, lim)
    axs[1].set_xlabel(ex); axs[1].set_ylabel("residuo")
    axs[1].set_title("residuos: deberían verse como ruido sin forma", fontsize=10)
    for ax in axs:
        ax.grid(alpha=0.3)
    plt.tight_layout(); plt.show()

pendulo("T contra L")
```

```{code-cell}
:tags: [interactivo]
interact(pendulo,
         grafica=Dropdown(options=["T contra L", "T contra √L", "T² contra L"], value="T contra L", description="gráfica"),
         n=IntSlider(min=4, max=40, step=1, value=10, description="n"),
         ruido=FloatSlider(min=0.001, max=0.05, step=0.001, value=0.005, readout_format=".3f", description="σ de T (s)"));
```

Con mucho ruido la curvatura de "$T$ contra $L$" se esconde: con datos malos, un modelo equivocado puede pasar todas las pruebas. Por eso conviene
linealizar con la teoría, no solo con la vista.

## 4. Incertidumbre de la pendiente y del intercepto · Esencial

La pendiente $b$ se calcula con datos ruidosos, así que es una variable aleatoria con su error estándar. Primero se estima $\sigma$ con los residuos,
dividiendo por $n-2$ porque se gastaron dos grados de libertad en estimar $a$ y $b$ (es el mismo argumento del $n-1$ de la U08):

$$s_e=\sqrt{\frac{\sum e_i^2}{n-2}},\qquad S_{xx}=\sum(x_i-\bar x)^2,$$

$$\mathrm{se}(b)=\frac{s_e}{\sqrt{S_{xx}}},\qquad\mathrm{se}(a)=s_e\sqrt{\frac1n+\frac{\bar x^2}{S_{xx}}}.$$

Los intervalos de confianza usan la $t$ con $n-2$ grados de libertad: $b\pm t_{0.975,\,n-2}\,\mathrm{se}(b)$, y lo mismo para $a$. La fórmula de
$\mathrm{se}(b)$ dice cómo diseñar el experimento: la pendiente queda mejor determinada con **más puntos** y, sobre todo, con los $x_i$ **bien separados**
($S_{xx}$ grande). Medir diez veces en el mismo $x$ no dice nada de la pendiente.

**Ejemplo (Hooke).** Con los datos de la sección 2, $\mathrm{se}(b)=0.37$ N/m y $\mathrm{se}(a)=0.029$ N. Con $t_{0.975,4}=2.776$:

$$k=(24.8\pm1.0)\ \text{N/m}\ (95\,\%),\qquad a=(-0.03\pm0.08)\ \text{N}\ (95\,\%).$$

El intervalo del intercepto contiene al $0$: los datos son compatibles con $F=kx$ (U09). En Python, `r = stats.linregress(x, y)` da `r.slope`,
`r.intercept`, `r.stderr` (la de $b$), `r.intercept_stderr` y `r.rvalue`.

## 5. Propagación de incertidumbres · Esencial

Casi nunca reportas la pendiente misma, sino algo calculado con ella: $g=\frac{4\pi^2}{b}$. Si $f(x_1,\dots,x_k)$ depende de cantidades medidas con
incertidumbres $\sigma_i$ pequeñas e **independientes**, la aproximación lineal (la diferencial) da

$$\sigma_f^2\approx\sum_{i=1}^k\left(\frac{\partial f}{\partial x_i}\right)^2\sigma_i^2 .$$

Es la regla de la U05 para sumas, $\mathrm{Var}(c_1X_1+c_2X_2)=c_1^2\sigma_1^2+c_2^2\sigma_2^2$, aplicada a la aproximación lineal de $f$. Para productos y
potencias, $f=Cx^py^q$, queda en **incertidumbres relativas**:

$$\frac{\sigma_f}{|f|}=\sqrt{\left(p\,\frac{\sigma_x}{x}\right)^2+\left(q\,\frac{\sigma_y}{y}\right)^2}.$$

> **Conexión con Cálculo Vectorial.** La [U01 de Vectorial](../vectorial/u01-derivadas-parciales.ipynb) dedujo con la diferencial que en
> $g=\frac{4\pi^2L}{T^2}$ el período pesa el doble que la longitud, y adelantó que errores aleatorios e independientes se combinan en cuadratura:
> $\frac{\sigma_g}{g}=\sqrt{\left(\frac{\sigma_L}{L}\right)^2+\left(2\frac{\sigma_T}{T}\right)^2}$. Las derivadas parciales dicen cuánto pesa cada error; la regla de
> la varianza de una suma (U05) dice cómo combinarlos. Si los errores no fueran independientes, aparecerían las covarianzas.

**Ejemplo (péndulo, con la pendiente).** Cinco longitudes de $0.2$ a $1.0$ m y sus períodos $0.902$, $1.268$, $1.560$, $1.795$ y $2.013$ s. El ajuste de
$T^2$ contra $L$ da $b=(4.046\pm0.018)\ \text{s}^2/\text{m}$. Entonces $g=\frac{4\pi^2}{b}=9.758\ \text{m/s}^2$ y, como $g\propto b^{-1}$,
$\frac{\sigma_g}{g}=\frac{\sigma_b}{b}=0.46\,\%$:

$$g=(9.76\pm0.04)\ \text{m/s}^2,$$

compatible con el valor de Bogotá, cerca de $9.77$. Ajustar una recta con varias longitudes es mejor que medir una sola: usa todos los puntos y deja ver
en los residuos si algo no es lineal.

## 6. Regresión ponderada y $\chi^2$ · Para profundizar

La sección 4 supuso que todos los puntos tienen la misma incertidumbre. Si no es así, por ejemplo después de linealizar, los puntos más precisos deben
pesar más. Con incertidumbres $\sigma_i$ en $y_i$ se minimiza

$$\chi^2(a,b)=\sum_i\frac{\big(y_i-a-bx_i\big)^2}{\sigma_i^2},$$

que es la media ponderada de la U08 llevada a una recta, con pesos $w_i=\frac{1}{\sigma_i^2}$. Las fórmulas son las de mínimos cuadrados con cada suma
ponderada por $w_i$, y las incertidumbres de $a$ y $b$ salen de las $\sigma_i$ (internas). El mínimo de $\chi^2$ dividido por $n-2$ es el **$\chi^2$ reducido**,
que se lee igual que en la U08: cerca de $1$ si las $\sigma_i$ y el modelo son correctos, y mucho mayor que $1$ si los datos se dispersan más de lo
declarado; en ese caso se multiplican las incertidumbres por $\sqrt{\chi^2_{\text{red}}}$ (externas). En Python, `np.polyfit(x, y, 1, w=1/sigma, cov=True)`,
o `scipy.optimize.curve_fit(f, x, y, sigma=sigma, absolute_sigma=True)`.

**Por qué linealizar cambia los pesos.** Si $V$ tiene incertidumbre $\sigma_V$ constante (la resolución del voltímetro), entonces $\ln V$ tiene
$\sigma_{\ln V}=\frac{\sigma_V}{V}$, que crece cuando $V$ se hace pequeño. Al final de una descarga, $\ln V$ es mucho menos preciso que al principio, y un
ajuste sin pesos les da a esos puntos el mismo voto que a los buenos.

> **En el laboratorio, práctica 5 (carga y descarga de un condensador).** Grabaron el multímetro en video, sacaron $100$ puntos por proceso y linealizaron
> con logaritmos. Ponderar fue esencial: sin pesos, los puntos finales, cerca de la resolución del voltímetro, sesgaban la pendiente. Con la regresión
> ponderada, $\tau$ salió un $7.7\,\%$ por encima del teórico **en la carga y en la descarga**; como las dos diferencias van en el mismo sentido, la causa es
> sistemática: la capacitancia real es de unos $1.08$ mF, dentro de la tolerancia del condensador nominal de $1$ mF. El $\chi^2$ reducido de los cuatro
> métodos, cerca de $7.5$, mostró más dispersión de la esperada, y por eso reportaron la incertidumbre externa. Son las tres ideas de esta sección y de la
> U08 en un solo informe. El ejercicio 11 reproduce el efecto de los pesos con datos simulados.

## Ejercicios

**1 ★.** Ajusta a mano la recta a los puntos $(1,\ 2.1)$, $(2,\ 3.9)$, $(3,\ 6.2)$, $(4,\ 7.8)$, $(5,\ 10.1)$. Da $b$, $a$ y la predicción para $x=3.5$.

<details>
<summary>Pista 1</summary>

$\bar x=3$ y $\bar y=6.02$. Haz una tabla con $x_i-\bar x$, $y_i-\bar y$ y sus productos.

</details>

<details>
<summary>Solución completa</summary>

$S_{xx}=10$ y $\sum(x_i-\bar x)(y_i-\bar y)=19.9$, así que $b=1.99$ y $a=6.02-1.99\cdot3=0.05$. En $x=3.5$: $0.05+1.99\cdot3.5=7.02$.

</details>

**2 ★.** En el ejemplo de Hooke, (a) ¿qué unidades tienen $b$ y $a$? (b) ¿Cuánto estiraría el resorte una fuerza de $2.0$ N? (c) ¿Por qué no deberías usar
la recta para predecir el estiramiento con $10$ N?

<details>
<summary>Solución completa</summary>

(a) $b$ en N/m (es $k$) y $a$ en N. (b) $x=\frac{F-a}{b}=\frac{2.0+0.03}{24.8}=0.082$ m. (c) $10$ N está muy fuera del rango medido (hasta $2.94$ N): el resorte
podría dejar de ser lineal o deformarse.

</details>

**3 ★ · opcional** *(repite el ejercicio 1).* Con los puntos $(0,1)$, $(1,3)$, $(2,4)$, $(3,6)$ del ejercicio 10 de la U03 de Vectorial, comprueba con la fórmula
de esta unidad que $b=1.6$ y $a=1.1$.

<details>
<summary>Solución completa</summary>

$\bar x=1.5$, $\bar y=3.5$, $S_{xx}=5$ y $\sum(x_i-\bar x)(y_i-\bar y)=8$: $b=1.6$ y $a=3.5-1.6\cdot1.5=1.1$.

</details>

**4 ★★.** Describe qué indica cada gráfico de residuos: (a) puntos al azar alrededor de $0$, con ancho constante; (b) una forma de U; (c) un abanico que se
abre a la derecha; (d) todos al azar salvo uno con residuo seis veces mayor que los demás.

<details>
<summary>Solución completa</summary>

(a) El modelo lineal y la varianza constante son razonables. (b) Falta curvatura: hay que linealizar o usar otro modelo. (c) La varianza crece con $x$:
conviene una regresión ponderada. (d) Un dato atípico o un error de anotación: revísalo antes de quitarlo, y reporta si lo quitaste.

</details>

**5 ★★.** Para los datos del ejercicio 1, (a) calcula $s_e$ sabiendo que $\sum e_i^2=0.107$, (b) calcula $\mathrm{se}(b)$ y (c) da el intervalo del $95\,\%$ para la
pendiente.

<details>
<summary>Pista 1</summary>

$s_e=\sqrt{\frac{\sum e_i^2}{n-2}}$, $\mathrm{se}(b)=\frac{s_e}{\sqrt{S_{xx}}}$, y $t_{0.975,3}=3.182$.

</details>

<details>
<summary>Solución completa</summary>

(a) $s_e=\sqrt{0.107/3}=0.189$. (b) $\frac{0.189}{\sqrt{10}}=0.060$. (c) $1.99\pm3.182\cdot0.060=1.99\pm0.19$.

</details>

**6 ★★.** **Diseñar el experimento.** Tienes tiempo para $10$ mediciones de un resorte entre $0$ y $3$ N. Compara $\mathrm{se}(b)$ si (a) las repartes
uniformemente, $10$ valores de $0.3$ a $3.0$ N, o (b) haces $5$ en $0.3$ N y $5$ en $3.0$ N, con el mismo $s_e$. (c) ¿Por qué no siempre conviene la (b)?

<details>
<summary>Pista 1</summary>

$\mathrm{se}(b)\propto\frac{1}{\sqrt{S_{xx}}}$: calcula $S_{xx}$ en los dos casos.

</details>

<details>
<summary>Solución completa</summary>

(a) $S_{xx}=7.43$. (b) $S_{xx}=10\cdot1.35^2=18.2$, así que $\mathrm{se}(b)$ es $\sqrt{18.2/7.43}=1.57$ veces menor. (c) Con solo dos valores de $x$ no puedes ver si la
relación es lineal: los residuos no muestran curvatura. Lo usual es repartir los puntos y poner varios en los extremos.

</details>

**7 ★★.** **Propagación (la conexión con Vectorial U01).** Con un solo péndulo, $L=(1.000\pm0.002)$ m y $T=(2.006\pm0.002)$ s. (a) Calcula $g=\frac{4\pi^2L}{T^2}$.
(b) Propaga la incertidumbre. (c) ¿Qué término domina?

<details>
<summary>Pista 1</summary>

Con $p=1$ para $L$ y $q=-2$ para $T$: $\frac{\sigma_g}{g}=\sqrt{\left(\frac{\sigma_L}L\right)^2+\left(2\frac{\sigma_T}T\right)^2}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $g=9.811\ \text{m/s}^2$. (b) $\frac{\sigma_L}{L}=0.20\,\%$ y $2\frac{\sigma_T}{T}=0.20\,\%$, así que $\frac{\sigma_g}{g}=0.28\,\%$ y $g=(9.81\pm0.03)\ \text{m/s}^2$. (c) Pesan igual:
aunque $\sigma_T$ es pequeña, el $2$ la duplica. Esta $g$ queda un poco alta frente a $9.77$; con un solo péndulo no se ve si hay un sistemático, y con
varias longitudes sí (sección 5).

</details>

**8 ★★.** Propaga la incertidumbre en (a) el área de un círculo, $A=\pi r^2$, con $r=(5.00\pm0.05)$ cm; (b) una resistencia $R=\frac VI$ con
$V=(5.00\pm0.02)$ V e $I=(0.250\pm0.002)$ A; (c) una energía $E=\frac12mv^2$ con $m=(0.200\pm0.001)$ kg y $v=(3.00\pm0.06)$ m/s.

<details>
<summary>Solución completa</summary>

(a) $\frac{\sigma_A}{A}=2\cdot1\,\%=2\,\%$: $A=(78.5\pm1.6)\ \text{cm}^2$. (b) $\sqrt{0.4^2+0.8^2}\,\%=0.89\,\%$: $R=(20.0\pm0.2)\ \Omega$. (c) $\sqrt{0.5^2+(2\cdot2)^2}\,\%=4.0\,\%$:
$E=(0.90\pm0.04)$ J. En los tres casos domina la variable con la potencia más alta o la incertidumbre relativa mayor.

</details>

**9 ★★.** **El $\mu_0$ de la práctica 9.** En el centro de una bobina plana de $N$ espiras y radio $R$, $B=\frac{\mu_0NI}{2R}$. Midieron $B$ contra $NI$ y obtuvieron la
pendiente $m=(12.6\pm0.2)\ \mu\text{T}/(\text{A}\cdot\text{vuelta})$, con $D\approx12$ cm. (a) Deduce $\mu_0$ de la pendiente. (b) ¿Qué incertidumbre relativa
aporta $m$? (c) Reportaron $\mu_0=(1.51\pm0.07)\times10^{-6}$ T·m/A. Si el resto de la incertidumbre viniera del diámetro, ¿de cuánto sería $\sigma_D$?

<details>
<summary>Pista 1</summary>

(a) La pendiente es $m=\frac{\mu_0}{2R}=\frac{\mu_0}{D}$. (c) Las relativas se suman en cuadratura: $\left(\frac{\sigma_{\mu_0}}{\mu_0}\right)^2=\left(\frac{\sigma_m}m\right)^2+\left(\frac{\sigma_D}D\right)^2$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\mu_0=mD=12.6\times10^{-6}\cdot0.12=1.51\times10^{-6}$ T·m/A. (b) $\frac{0.2}{12.6}=1.6\,\%$. (c) El total es $\frac{0.07}{1.51}=4.6\,\%$, y
$\sqrt{4.6^2-1.6^2}=4.4\,\%$ de $12$ cm da $\sigma_D\approx0.5$ cm. Ninguna de esas incertidumbres explica el $20\,\%$ de diferencia con $4\pi\times10^{-7}$: es el
sistemático del recuadro de la U09.

</details>

**10 ★★★.** **Las ecuaciones normales.** (a) Deriva $S(a,b)$ respecto a $a$ y a $b$ e iguala a cero. (b) Resuelve y obtén las fórmulas de la sección 1.
(c) Demuestra que los residuos suman cero y que la recta pasa por $(\bar x,\bar y)$.

<details>
<summary>Pista 1</summary>

$\frac{\partial S}{\partial a}=-2\sum(y_i-a-bx_i)$ y $\frac{\partial S}{\partial b}=-2\sum x_i(y_i-a-bx_i)$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\sum y_i=na+b\sum x_i$ y $\sum x_iy_i=a\sum x_i+b\sum x_i^2$. (b) De la primera, $a=\bar y-b\bar x$; al reemplazar en la segunda,
$b\left(\sum x_i^2-n\bar x^2\right)=\sum x_iy_i-n\bar x\bar y$, que es $b=\frac{s_{xy}}{s_x^2}$. (c) La primera ecuación normal dice $\sum e_i=0$, y $a=\bar y-b\bar x$
dice que $\bar y=a+b\bar x$.

</details>

**11 ★★★ (Python).** **Por qué ponderar.** Simula una descarga: $t$ de $0$ a $150$ s cada $5$ s, $V=10\,e^{-t/30}$ V, más ruido normal de $\sigma_V=0.02$ V,
con `rng = np.random.default_rng(3)`. (a) Ajusta $\ln V$ contra $t$ sin pesos y saca $\tau=-\frac1b$. (b) Repite con pesos: en `np.polyfit`, `w = V / 0.02`
(es $\frac{1}{\sigma_{\ln V}}$). (c) Calcula el $\chi^2$ reducido del ajuste ponderado. (d) Repite (a) y (b) con muchas semillas y compara la dispersión de
los dos $\tau$.

<details>
<summary>Pista 1</summary>

`y = np.log(V)`; `b, a = np.polyfit(t, y, 1)` y `b_w, a_w = np.polyfit(t, y, 1, w=V/0.02)`. El $\chi^2$ es `np.sum(((y - (a_w + b_w*t)) * V/0.02)**2)`.

</details>

<details>
<summary>Solución completa</summary>

(a) Sale cerca de $30.09$ s. (b) $29.98$ s. (c) Unos $1.4$, compatible con $1$ para $29$ grados de libertad. (d) Con $2000$ semillas, sin pesos la desviación
estándar de $\tau$ es de unos $0.56$ s, y con pesos de unos $0.065$ s: casi nueve veces mejor, con los mismos datos. Es lo que encontraron en la práctica 5.

</details>

## Errores comunes

- **Creer que $R^2$ alto prueba que el modelo es correcto.** Mira los residuos.
- **Extrapolar** la recta fuera del rango de $x$ medido.
- **Reportar la pendiente sin incertidumbre**, o usar $1.96$ en vez de $t_{n-2}$ con pocos puntos.
- **Linealizar sin cambiar los pesos.** Si $\sigma_y$ es constante, $\sigma_{\ln y}$ no lo es.
- **Sumar incertidumbres en valor absoluto** cuando son independientes, u olvidar el exponente en la propagación ($T^2$ pesa el doble).
- **Poner como $x$ la variable con más error.** El modelo supone $x$ sin error; mide $x$ con cuidado o elige bien cuál es cuál.
- **Confundir correlación con causalidad** porque hay una recta (U03).

## Quiz

```{quiz} U10 · Regresión lineal
? Con $s_{xy}=6$ y $s_x^2=4$, ¿cuánto vale la pendiente de mínimos cuadrados?
= 1.5
> $b=\frac{s_{xy}}{s_x^2}$.

? Si $\bar x=2$, $\bar y=7$ y $b=1.5$, ¿cuánto vale el intercepto?
= 4
> La recta pasa por $(\bar x,\bar y)$: $a=7-1.5\cdot2$.

? Con $r=-0.9$, ¿qué fracción de la variación de $y$ explica la recta?
= 0.81
> $R^2=r^2$; el signo no importa.

? ¿Cuántos grados de libertad tiene la $t$ para el intervalo de la pendiente con $12$ puntos?
= 10
> $n-2$: se estimaron $a$ y $b$.

? Si $f=x^3$ y $x$ tiene incertidumbre relativa del $2\,\%$, ¿cuál es la de $f$, en porcentaje?
= 6
> Con potencias, la relativa se multiplica por el exponente.

? Un ajuste da $R^2=0.995$ pero los residuos forman una U. ¿Qué concluyes?
- [x] el modelo lineal no es el correcto, aunque $R^2$ sea alto
- [ ] el ajuste es excelente porque $R^2$ casi vale $1$ :: $R^2$ alto no descarta curvatura; los residuos con forma la delatan.
- [ ] hay que quitar los puntos de los extremos :: El problema es el modelo, no esos datos.
> Es el caso del péndulo con $T$ contra $L$.
```

## Tarjetas de repaso

<details>
<summary>Mínimos cuadrados</summary>

Minimiza $\sum(y_i-a-bx_i)^2$. $b=\frac{s_{xy}}{s_x^2}$, $a=\bar y-b\bar x$; la recta pasa por $(\bar x,\bar y)$ y los residuos suman cero. La pendiente lleva unidades de
$\frac{y}{x}$.

</details>

<details>
<summary>R² y residuos</summary>

$R^2=1-\frac{\sum e_i^2}{\sum(y_i-\bar y)^2}=r^2$: fracción de la variación explicada. Alto no basta: los residuos deben verse como ruido sin forma.

</details>

<details>
<summary>Incertidumbre de la pendiente</summary>

$s_e=\sqrt{\frac{\sum e_i^2}{n-2}}$, $\mathrm{se}(b)=\frac{s_e}{\sqrt{S_{xx}}}$, $\mathrm{se}(a)=s_e\sqrt{\frac1n+\frac{\bar x^2}{S_{xx}}}$. Intervalo con $t_{n-2}$. Puntos más
separados, pendiente más precisa.

</details>

<details>
<summary>Propagación</summary>

$\sigma_f^2\approx\sum\left(\frac{\partial f}{\partial x_i}\right)^2\sigma_i^2$ para errores independientes. Con $f=Cx^py^q$: $\frac{\sigma_f}{f}=\sqrt{\left(p\frac{\sigma_x}x\right)^2+\left(q\frac{\sigma_y}y\right)^2}$.

</details>

<details>
<summary>Ponderar</summary>

Si las $\sigma_i$ difieren, minimizar $\chi^2=\sum\frac{(y_i-a-bx_i)^2}{\sigma_i^2}$. Linealizar cambia los pesos: $\sigma_{\ln V}=\frac{\sigma_V}V$. $\chi^2_{\text{red}}\gg1$:
incertidumbre externa.

</details>

## Para leer más

- **DeGroot**, *Probability and Statistics*: la sección de mínimos cuadrados y el capítulo de regresión lineal, con la distribución de los estimadores, las
  pruebas sobre la pendiente y los intervalos. Tiene manual de soluciones.
- La *Guía para la expresión de la incertidumbre de medida* (GUM) del BIPM, para la ley de propagación de incertidumbres; es gratuita en el sitio del BIPM.
- La documentación de SciPy y NumPy: `scipy.stats.linregress`, `numpy.polyfit` (con `w` y `cov=True`) y `scipy.optimize.curve_fit` (con `sigma` y
  `absolute_sigma`).
