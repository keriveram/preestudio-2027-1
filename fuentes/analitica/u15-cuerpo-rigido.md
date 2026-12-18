# U15 · Tensor de inercia y ecuaciones de Euler

**Tiempo estimado:** 3 h · **Prerrequisitos:** [U14](u14-sistemas-rotantes.ipynb) (la regla $(d\mathbf A/dt)_S=(d\mathbf A/dt)_{S'}+\boldsymbol\omega\times\mathbf A$ y los ejes fijos al cuerpo),
[U01](u01-configuracion-ligaduras.ipynb) (el cuerpo rígido tiene $6$ grados de libertad) y, de Álgebra Lineal, diagonalizar una matriz simétrica.
**Al terminar podrás:** calcular el tensor de inercia de un cuerpo y cambiarlo de origen (Steiner), hallar sus ejes principales, escribir $T$ y $\mathbf L$ del cuerpo rígido,
deducir las ecuaciones de Euler, resolver el cuerpo simétrico libre y explicar con ellas el teorema de la raqueta (por qué el eje intermedio es inestable).

## Convenciones de esta unidad (léelas primero)

Esta es la unidad donde más se pierden los signos, así que todo queda fijado aquí:

| Símbolo | Significado |
|---|---|
| $S$ (ejes del espacio) | base inercial $(\hat{\mathbf X},\hat{\mathbf Y},\hat{\mathbf Z})$. Aquí vale $\dot{\mathbf L}=\mathbf N$. |
| $S'$ (ejes del cuerpo) | base $(\hat{\mathbf e}_1,\hat{\mathbf e}_2,\hat{\mathbf e}_3)$ **pegada al cuerpo**, con origen en el centro de masa (o en un punto fijo). En ella el tensor de inercia es **constante**. |
| $\boldsymbol\omega$ | velocidad angular **del cuerpo respecto al espacio**. Sus componentes en la base del cuerpo son $\omega_1,\omega_2,\omega_3$. |
| $I_1,I_2,I_3$ | momentos principales, **ordenados $I_1<I_2<I_3$** (el eje 2 es el *intermedio*) salvo que se diga otra cosa. |
| $\mathbf L=I\boldsymbol\omega$, $T=\frac12\boldsymbol\omega\cdot I\boldsymbol\omega$ | $I_{ij}=\sum m\,(r^2\delta_{ij}-x_ix_j)$, con $x_i$ las coordenadas **en los ejes del cuerpo**. |
| Torque | $\mathbf N$ = torque externo respecto al mismo punto, también con componentes en los ejes del cuerpo. |

La regla de oro: **las ecuaciones de Euler están escritas en componentes sobre los ejes del cuerpo**, pero la derivada que aparece en $\dot{\mathbf L}=\mathbf N$ es la del *espacio*; el término $\boldsymbol\omega\times\mathbf L$ es justo la corrección de la [U14](u14-sistemas-rotantes.ipynb) por derivar en una base que gira.
Los ángulos de Euler (y su orden de rotaciones) llegan en la [U16](u16-trompo.ipynb); aquí no hacen falta.

## La idea · Esencial

Una partícula tiene una masa. Un cuerpo rígido tiene, en cambio, **muchas** formas de resistirse a girar: una varilla gira fácil alrededor de su eje y difícil alrededor de un eje perpendicular. Esa "inercia rotacional" no es un número sino un objeto con
direcciones, una matriz simétrica $3\times3$ que se llama *tensor de inercia*. Tiene tres consecuencias que sorprenden la primera vez:

1. El momento angular $\mathbf L$ **no es paralelo** a la velocidad angular $\boldsymbol\omega$ (salvo alrededor de ciertos ejes especiales): por eso una rueda mal balanceada hace temblar el eje aunque gire a ritmo constante.
2. Hay tres ejes especiales, los **ejes principales**, que salen de diagonalizar la matriz (Álgebra Lineal); alrededor de ellos $\mathbf L\parallel\boldsymbol\omega$.
3. Sin torques, el cuerpo no gira "como quiere": gira alrededor del eje de máximo o mínimo momento de inercia de forma estable, y alrededor del **intermedio** de forma inestable (tira al aire un libro cerrado con una liga y compruébalo).

## 1. Cuerpo rígido: velocidad, energía y momento angular · Esencial

Un cuerpo es *rígido* si las distancias entre sus partículas no cambian: tiene $6$ grados de libertad (la posición del centro de masa y tres ángulos de orientación). El movimiento más general es una traslación del centro de masa más una rotación alrededor de él:
cada punto, con posición $\mathbf r'$ medida desde el centro de masa, tiene la velocidad

$$
\mathbf v=\mathbf V+\boldsymbol\omega\times\mathbf r'
$$

(la fórmula $\mathbf v_S=\mathbf v'+\boldsymbol\omega\times\mathbf r$ de la [U14](u14-sistemas-rotantes.ipynb) con $\mathbf v'=0$, porque en el cuerpo los puntos están quietos). Sustituyendo en $T=\sum\frac12m\,v^2$ y en $\mathbf L=\sum m\,\mathbf r\times\mathbf v$, los términos cruzados se anulan por la definición de centro de masa ($\sum m\,\mathbf r'=0$) y queda

$$
T=\tfrac12MV^2+\tfrac12\sum_a m_a\left|\boldsymbol\omega\times\mathbf r'_a\right|^2,\qquad
\mathbf L=M\,\mathbf R\times\mathbf V+\sum_am_a\,\mathbf r'_a\times\left(\boldsymbol\omega\times\mathbf r'_a\right).
$$

Con la identidad $|\boldsymbol\omega\times\mathbf r|^2=\omega^2r^2-(\boldsymbol\omega\cdot\mathbf r)^2$ y $\mathbf r\times(\boldsymbol\omega\times\mathbf r)=r^2\boldsymbol\omega-(\boldsymbol\omega\cdot\mathbf r)\mathbf r$, ambas sumas dependen de $\boldsymbol\omega$ a través de la **misma matriz**:

$$
\boxed{\ I_{ij}=\sum_am_a\left(r_a^2\,\delta_{ij}-x_{a,i}\,x_{a,j}\right)\ \xrightarrow{\ \text{continuo}\ }\ I_{ij}=\int\rho\,\left(r^2\delta_{ij}-x_ix_j\right)dV\ },\qquad
T_{\rm rot}=\tfrac12\,\boldsymbol\omega\cdot I\boldsymbol\omega,\quad \mathbf L_{\rm rot}=I\boldsymbol\omega .
$$

Explícitamente, la diagonal son los momentos de inercia usuales y los términos fuera de la diagonal los **productos de inercia**:

$$
I=\begin{pmatrix}\sum m(y^2+z^2)&-\sum m\,xy&-\sum m\,xz\\-\sum m\,xy&\sum m(x^2+z^2)&-\sum m\,yz\\-\sum m\,xz&-\sum m\,yz&\sum m(x^2+y^2)\end{pmatrix}.
$$

Es simétrica ($I_{ij}=I_{ji}$) y definida positiva (con $T_{\rm rot}>0$ para todo $\boldsymbol\omega\ne0$). Cuando el origen es un punto **fijo** del cuerpo (la punta de un trompo), se usa ese punto en lugar del centro de masa y no hay término de traslación.

> **Conexión con Cálculo Integral y Vectorial.** $I_{ij}$ es una integral de volumen de $\rho\,(r^2\delta_{ij}-x_ix_j)$: los momentos de inercia de la tabla siguiente se calculan con las integrales triples de la [U05 de Vectorial](../vectorial/u05-triples-cambio-variables.ipynb) (cilíndricas y esféricas), igual que los centros de masa de la [U3B de Integral](../integral/u3b-arco-masa-trabajo-edo.ipynb) lo hacían en una dimensión.

| Cuerpo (masa $M$, uniforme) | Ejes por el centro de masa | Momentos principales |
|---|---|---|
| Barra delgada, longitud $\ell$ | $\perp$ a la barra / a lo largo | $\frac1{12}M\ell^2$ / $0$ |
| Disco o cilindro macizo, radio $R$ | a lo largo del eje | $\frac12MR^2$ |
| Disco delgado, radio $R$ | en el plano del disco | $\frac14MR^2$ (dos ejes) |
| Cilindro macizo, radio $R$, altura $h$ | $\perp$ al eje | $\frac1{12}M(3R^2+h^2)$ |
| Esfera maciza, radio $R$ | cualquiera | $\frac25MR^2$ |
| Caja $a\times b\times c$ | paralelos a las aristas | $\frac1{12}M(b^2+c^2)$, $\frac1{12}M(a^2+c^2)$, $\frac1{12}M(a^2+b^2)$ |

(Los seis resultados se comprueban integrando con SymPy, ejercicios 1, 2 y 10.)

## 2. Steiner, ejes principales y elipsoide de inercia · Esencial

**Cambio de origen (Steiner generalizado).** Si $I^{\rm cm}$ es el tensor respecto al centro de masa y se calcula respecto a otro origen desplazado un vector $\mathbf a$, el tensor es

$$
I_{ij}=I^{\rm cm}_{ij}+M\left(a^2\delta_{ij}-a_ia_j\right).
$$

En la diagonal da el teorema de los ejes paralelos $I=I_{\rm cm}+Md^2$; fuera de ella aparecen productos de inercia aunque en el centro de masa no los hubiera (ejercicio 10: el cubo desde un vértice).

**Ejes principales.** Como $I$ es real y simétrica, el teorema espectral de Álgebra Lineal garantiza que existe una base ortonormal de vectores propios y valores propios reales positivos $I_1,I_2,I_3$. En esa base el tensor es diagonal:

$$
I=\begin{pmatrix}I_1&0&0\\0&I_2&0\\0&0&I_3\end{pmatrix},\qquad
T_{\rm rot}=\tfrac12\left(I_1\omega_1^2+I_2\omega_2^2+I_3\omega_3^2\right),\qquad L_i=I_i\omega_i .
$$

Hay una pista geométrica cómoda: los ejes de simetría de un cuerpo son ejes principales (un cuerpo con simetría de revolución alrededor de $\hat{\mathbf e}_3$ tiene $I_1=I_2$, y entonces cualquier eje perpendicular a $\hat{\mathbf e}_3$ es principal). Si dos momentos son iguales, el cuerpo es **simétrico** (peonza, cilindro);
si $I_1=I_2=I_3$ es un **trompo esférico** (esfera, cubo: $\mathbf L\parallel\boldsymbol\omega$ siempre).

> **Conexión con Álgebra Lineal.** Hallar los ejes principales es diagonalizar una matriz simétrica $3\times3$: los $I_k$ son los valores propios (raíces de $\det(I-\lambda\mathbb 1)=0$) y los ejes los vectores propios, ortogonales entre sí. Es la misma operación que dará los modos normales en [Oscilaciones U03](../oscilaciones/u03-acoplados-modos.ipynb).

**Restricciones físicas.** Como $I_1+I_2=\sum m\,(x_1^2+x_2^2+2x_3^2)\ge\sum m\,(x_1^2+x_2^2)=I_3$, los momentos principales de un cuerpo real cumplen la **desigualdad triangular** $I_1+I_2\ge I_3$ (y las análogas), con igualdad para una lámina plana (ejercicio 5): por eso $I_3=I_1+I_2$ en un disco o una hoja.

**Elipsoide de inercia.** En los ejes principales, el conjunto $\{\boldsymbol\omega:\ \tfrac12\boldsymbol\omega\cdot I\boldsymbol\omega=T\}$ es un elipsoide con semiejes $\sqrt{2T/I_k}$ (el más largo en la dirección de menor momento). Aparece en la sección 5 como una de las dos superficies de la construcción de Poinsot.

**Un ejemplo que explica el temblor.** Una mancuerna (dos masas $m$ en $\pm\ell(\sin\alpha,0,\cos\alpha)$, varilla ligera) gira con $\boldsymbol\omega=\omega\hat{\mathbf z}$ alrededor de un eje que forma el ángulo $\alpha$ con ella. Entonces

$$
\mathbf L=I\boldsymbol\omega=\left(-2m\ell^2\omega\sin\alpha\cos\alpha,\ 0,\ 2m\ell^2\omega\sin^2\alpha\right),\qquad
\mathbf N=\dot{\mathbf L}=\boldsymbol\omega\times\mathbf L=-2m\ell^2\omega^2\sin\alpha\cos\alpha\ \hat{\mathbf y}.
$$

$\mathbf L$ no es paralelo a $\boldsymbol\omega$ y, aunque $\omega$ es constante, **gira con el cuerpo**, así que el eje debe aplicar un torque $\mathbf N\ne0$ que se renueva en cada vuelta: es el *desbalanceo dinámico*. (Se comprueba que es el torque centrífugo opuesto: ejercicio 3.) Equilibrar una llanta es mover pesas hasta que $\mathbf L\parallel\boldsymbol\omega$, es decir, hasta que el eje de giro sea principal.

## 3. Ecuaciones de Euler · Esencial

Respecto al centro de masa (o a un punto fijo) $\dot{\mathbf L}=\mathbf N$ en el espacio. Como $I$ es constante solo en el cuerpo, se escribe $\mathbf L$ en los ejes del cuerpo y se usa la regla de la [U14](u14-sistemas-rotantes.ipynb) con $\boldsymbol\omega$ la rotación de esa base:

$$
\mathbf N=\left(\frac{d\mathbf L}{dt}\right)_S=\left(\frac{d\mathbf L}{dt}\right)_{\rm cuerpo}+\boldsymbol\omega\times\mathbf L .
$$

En ejes principales, $\left(d\mathbf L/dt\right)_{\rm cuerpo}=(I_1\dot\omega_1,I_2\dot\omega_2,I_3\dot\omega_3)$. Escribiendo el producto vectorial componente por componente se obtienen las **ecuaciones de Euler**:

$$
\boxed{\ \begin{aligned}
I_1\dot\omega_1-(I_2-I_3)\,\omega_2\omega_3&=N_1\\
I_2\dot\omega_2-(I_3-I_1)\,\omega_3\omega_1&=N_2\\
I_3\dot\omega_3-(I_1-I_2)\,\omega_1\omega_2&=N_3
\end{aligned}\ }
$$

(SymPy confirma el desarrollo de $\dot{\mathbf L}_{\rm cuerpo}+\boldsymbol\omega\times\mathbf L$, ejercicio 6.) Los índices avanzan en orden cíclico $1\to2\to3\to1$. Tres comentarios:

- **No son lineales:** el producto $\omega_2\omega_3$ viene de que la base gira. Si $I_1=I_2=I_3$ el término se anula y $\omega$ es constante (trompo esférico).
- **Signo.** Con $I_1<I_2<I_3$ y torque nulo, $\dot\omega_1\propto(I_2-I_3)<0$ cuando $\omega_2\omega_3>0$. Si cambias el orden de los ejes los signos cambian de sitio, pero las ecuaciones siguen siendo las mismas.
- **Tres ecuaciones para $\omega_i$, pero no dan la orientación.** Con $\boldsymbol\omega(t)$ en los ejes del cuerpo todavía falta integrar los ángulos de Euler ([U16](u16-trompo.ipynb)).

**Cantidades conservadas sin torque.** Si $\mathbf N=0$ hay dos, y se verifican derivando con las ecuaciones de Euler (ejercicio 6):

$$
2T=I_1\omega_1^2+I_2\omega_2^2+I_3\omega_3^2,\qquad L^2=I_1^2\omega_1^2+I_2^2\omega_2^2+I_3^2\omega_3^2 .
$$

($\mathbf L$ es constante **en el espacio**; en el cuerpo solo es constante su módulo.) Geométricamente, el vector $\boldsymbol\omega(t)$ (visto desde el cuerpo) tiene que quedarse en la **intersección** de dos elipsoides concéntricos: la curva que traza se llama *polhodia* (construcción de Poinsot). Con estas dos superficies se decide casi todo sin resolver nada.

## 4. El cuerpo simétrico libre · Esencial

Sea $I_1=I_2\neq I_3$ y $\mathbf N=0$. La tercera ecuación da $\dot\omega_3=0$: $\omega_3$ es **constante**. Las dos primeras son entonces lineales, con $\Omega_b=\frac{I_3-I_1}{I_1}\,\omega_3$:

$$
\dot\omega_1=-\Omega_b\,\omega_2,\qquad\dot\omega_2=\Omega_b\,\omega_1
\ \Longrightarrow\ \omega_1+i\,\omega_2=A\,e^{i\,\Omega_b t}\ \ \Longrightarrow\ \ \boxed{\ \Omega_b=\frac{I_3-I_1}{I_1}\,\omega_3\ }
$$

El vector $\boldsymbol\omega$ da vueltas **en el cuerpo** alrededor del eje 3 con frecuencia $\Omega_b$ (antihoraria para $I_3>I_1$ y $\omega_3>0$): es la *precesión libre* vista desde el cuerpo. Visto desde el espacio, $\mathbf L$ está fijo y es el eje del cuerpo el que da vueltas a su alrededor (ver [U16](u16-trompo.ipynb)). Algunos casos:

- **Disco o plato** ($I_3=2I_1$): $\Omega_b=\omega_3$. Un frisbi que se bambolea con ángulo pequeño da, **visto desde el espacio**, dos bamboleos por cada giro propio: es el "plato de Feynman" (ejercicio 7).
- **Cilindro alargado** ($I_3<I_1$): $\Omega_b<0$ para $\omega_3>0$ (retrógrado). Un balón de rugby bien pateado cabecea al revés que un disco.
- **La Tierra** achatada: $\frac{I_3-I_1}{I_1}=\frac1{304.5}$ (con $\frac{I_3-I_1}{I_3}=0.003273$), así que el eje de rotación debería bambolear en el cuerpo con período $304.5$ días siderales (Euler, 1765). Se observa un bamboleo de unos $430$ días (el de Chandler), más largo porque la Tierra no es rígida (océanos, manto elástico). El orden de magnitud es el correcto.

## 5. Simulación: el teorema de la raqueta · Esencial

**Teorema de la raqueta** (o del eje intermedio): la rotación libre alrededor del eje de momento principal **máximo** o **mínimo** es estable; alrededor del **intermedio** es inestable. Se ve con una raqueta, un libro cerrado con una liga o un celular, lanzado al aire con un giro rápido alrededor de cada uno de sus tres ejes.

*Explicación con las ecuaciones de Euler.* Supón $I_1<I_2<I_3$ y $\omega_2\approx\Omega$ casi constante, con $\omega_1,\omega_3$ pequeñas. Derivando la primera ecuación y usando la tercera:

$$
\ddot\omega_1=\frac{(I_2-I_3)}{I_1}\Omega\,\dot\omega_3=\frac{(I_2-I_3)(I_1-I_2)}{I_1I_3}\,\Omega^2\,\omega_1=+\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}\Omega^2\,\omega_1 .
$$

El coeficiente es **positivo**: solución exponencial $\omega_1\propto e^{\pm\lambda t}$ con tasa de crecimiento

$$
\boxed{\ \lambda=\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}\ \Omega\ }.
$$

Repitiendo con el eje $k$ como eje de giro y $i,j$ los otros dos: $\ddot\omega_i=-\,\frac{(I_k-I_i)(I_k-I_j)}{I_iI_j}\,\omega_k^2\,\omega_i$. Para $k=1$ o $k=3$ ambos factores tienen el mismo signo y hay **oscilación** de frecuencia $\sqrt{\frac{(I_k-I_i)(I_k-I_j)}{I_iI_j}}\,\omega_k$ (estable); para $k=2$ los factores tienen signos opuestos y la oscilación se vuelve crecimiento exponencial. SymPy verifica las tres fórmulas (ejercicio 8).

*Explicación con las dos conservadas.* Normaliza $L=1$ y mira el vector $\boldsymbol\ell=\mathbf L/L$ en la esfera unidad: la energía es $2T=\frac{\ell_1^2}{I_1}+\frac{\ell_2^2}{I_2}+\frac{\ell_3^2}{I_3}$, que en esa esfera tiene un **mínimo** en los polos del eje 3, un **máximo** en los del eje 1 y un **punto silla** en los del eje 2. Las curvas de nivel alrededor de un máximo o un mínimo son lazos pequeños y cerrados (estable); alrededor de la silla se cruzan (inestable).
La simulación integra las ecuaciones de Euler y muestra, a la izquierda, $\omega_i(t)$ y, a la derecha, las curvas de energía constante sobre la esfera de $\mathbf L$ proyectada en el plano $(\ell_1,\ell_3)$ con la trayectoria encima (puntos llenos si $\ell_2>0$, huecos si $\ell_2<0$).

```{code-cell}
:tags: [hide-input]
from scipy.integrate import solve_ivp

def raqueta(eje="2 (intermedio)", eps=0.02, I2=1.6, tmax=12.0):
    I = np.array([1.0, I2, 2.4])                       # I1 < I2 < I3, con I1 + I2 >= I3
    k = int(eje[0]) - 1
    w0 = np.zeros(3); w0[k] = 3.0
    pert = [i for i in range(3) if i != k][0]
    w0[pert] = eps * w0[k]                              # perturbación pequeña en un eje transversal
    def rhs(t, w):
        return [(I[1] - I[2]) / I[0] * w[1] * w[2],
                (I[2] - I[0]) / I[1] * w[2] * w[0],
                (I[0] - I[1]) / I[2] * w[0] * w[1]]
    sol = solve_ivp(rhs, [0, tmax], w0, rtol=1e-11, atol=1e-13, dense_output=True)
    t = np.linspace(0, tmax, 3000)
    w = sol.sol(t)
    T = 0.5 * np.sum(I[:, None] * w**2, axis=0)
    L = I[:, None] * w
    L2 = np.sum(L**2, axis=0)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.15, 1]})
    for i, (c, nom) in enumerate(zip(["C0", "C1", "C2"], ["ω₁", "ω₂", "ω₃"])):
        a1.plot(t, w[i], c, lw=1.6, label=nom + f"  (I = {I[i]:.1f})")
    a1.axhline(0, color="0.7", lw=0.8)
    a1.set_xlabel("t"); a1.set_ylabel("componentes de ω en los ejes del cuerpo")
    a1.legend(fontsize=8, loc="upper right")
    a1.set_title(f"giro inicial sobre el eje {k + 1}; deriva relativa de T = {np.ptp(T) / T[0]:.1e}, de L² = {np.ptp(L2) / L2[0]:.1e}", fontsize=9)
    # curvas de energía constante sobre la esfera |ℓ| = 1, proyectadas en (ℓ1, ℓ3)
    g = np.linspace(-1, 1, 401)
    l1, l3 = np.meshgrid(g, g)
    inside = l1**2 + l3**2 <= 1
    l2sq = np.where(inside, 1 - l1**2 - l3**2, np.nan)
    e = l1**2 / I[0] + l2sq / I[1] + l3**2 / I[2]
    a2.contour(l1, l3, e, levels=np.linspace(1 / I[2], 1 / I[0], 22), colors="0.75", linewidths=0.8)
    a2.contour(l1, l3, e, levels=[1 / I[1]], colors="C3", linewidths=1.6)            # separatriz
    ang = np.linspace(0, 2 * np.pi, 300)
    a2.plot(np.cos(ang), np.sin(ang), "0.4", lw=1)
    lh = L / np.sqrt(L2)
    pos = lh[1] >= 0
    a2.plot(lh[0][pos], lh[2][pos], ".", color="C0", ms=2.5)
    a2.plot(lh[0][~pos], lh[2][~pos], ".", color="C0", ms=2.5, mfc="none")
    a2.plot([0], [0], "C3", marker="x", ms=8, ls="none")
    a2.set_aspect("equal"); a2.set_xlim(-1.08, 1.08); a2.set_ylim(-1.08, 1.08)
    a2.set_xticks(np.arange(-1, 1.1, 0.5)); a2.set_yticks(np.arange(-1, 1.1, 0.5))
    a2.set_xlabel("ℓ₁ = L₁/L"); a2.set_ylabel("ℓ₃ = L₃/L")
    a2.set_title("energía constante sobre la esfera de L  (roja = separatriz;\n× = eje 2, silla; bordes: ejes 1 y 3)", fontsize=9)
    plt.tight_layout(); plt.show()

raqueta()
```

```{code-cell}
:tags: [interactivo]
interact(raqueta, eje=Dropdown(options=["1 (mínimo)", "2 (intermedio)", "3 (máximo)"], value="2 (intermedio)", description="eje"),
         eps=FloatSlider(min=0.001, max=0.2, step=0.001, value=0.02, readout_format=".3f", description="ε"),
         I2=FloatSlider(min=1.4, max=2.2, step=0.1, value=1.6, description="I₂"),
         tmax=FloatSlider(min=4, max=30, step=1, value=12, description="t máx"));
```

**Para explorar:**

1. Con el **eje 2** y $\varepsilon=0.02$: $\omega_2$ pasa de $+3$ a $-3$ y de vuelta, una y otra vez (los *volteos*); en el plano $(\ell_1,\ell_3)$ la trayectoria viaja por la **separatriz roja** (el cruce de la silla) hasta el otro lado. Con $I_1=1$, $I_2=1.6$, $I_3=2.4$ la tasa es $\lambda=\sqrt{\frac{0.8\cdot0.6}{2.4}}\cdot3=1.34$ por unidad de tiempo.
2. Con el **eje 1** o el **eje 3** la perturbación solo oscila: la trayectoria es un lazo pequeño en torno al borde del disco (eje 1: máximo de energía; eje 3: mínimo). Compara la frecuencia con la fórmula $\sqrt{\frac{(I_k-I_i)(I_k-I_j)}{I_iI_j}}\,\omega_k$.
3. Baja $\varepsilon$ a $0.001$: el tiempo antes del primer volteo crece solo **como $\ln(1/\varepsilon)/\lambda$**, no como $1/\varepsilon$. Por pequeña que sea la perturbación, antes o después el cuerpo se voltea.
4. Acerca $I_2$ a $I_1$ (o a $I_3$): $\lambda$ tiende a $0$ y el volteo se hace lento; en el límite es un cuerpo simétrico, estable.
5. $T$ y $L^2$ se conservan hasta $\sim10^{-9}$ (están en el título): la integración es buena.

## 6. La separatriz y el tiempo de un volteo · Para profundizar

La curva roja de la simulación es la trayectoria con $2T=L^2/I_2$, que sale de un polo del eje 2 y llega al opuesto en tiempo infinito. Para ella $\omega_3=\pm k\,\omega_1$ y la solución exacta es

$$
\omega_2=W\tanh\lambda t,\qquad \omega_1=A\,\operatorname{sech}\lambda t,\qquad\omega_3=B\,\operatorname{sech}\lambda t,
$$

con $W$ el valor asintótico de $\omega_2$, $\lambda=W\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}$, $B=W\sqrt{\frac{I_2(I_2-I_1)}{I_3(I_3-I_1)}}$ y $A=\frac{(I_3-I_2)\,W\,B}{\lambda\,I_1}$.
Se verifica sustituyendo en las ecuaciones de Euler (ejercicio 9, con SymPy). El mismo $\lambda$ de la linealización aparece como la tasa de acercamiento a la silla: es la escala de tiempo de **un volteo**. Las otras órbitas se resuelven con **funciones elípticas de Jacobi**
($\operatorname{sn},\operatorname{cn},\operatorname{dn}$), cuyo período da el tiempo entre volteos; la separatriz es el límite en que ese período diverge. El efecto de volteos periódicos observado en el espacio se conoce como *efecto Dzhanibekov*.

> **Conexión con la U16.** Las ecuaciones de Euler de esta unidad, con el torque del peso como $\mathbf N$, describen el mismo movimiento que el lagrangiano en ángulos de Euler de la [U16](u16-trompo.ipynb): ahí se comprueba que ambas formulaciones dan las mismas ecuaciones del trompo.

## Ejercicios

**1 ★.** Calcula por integración (a) el momento de inercia de una barra delgada de largo $\ell$ y masa $M$ respecto a un eje perpendicular que pasa por su centro y (b) respecto a uno de sus extremos, y comprueba (b) con Steiner. (c) ¿Cuánto vale respecto a su propio eje?

<details>
<summary>Pista 1</summary>

$\rho=M/\ell$ por unidad de longitud y la distancia al eje es $x$ en el cuerpo $[-\ell/2,\ell/2]$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\int_{-\ell/2}^{\ell/2}\frac M\ell x^2dx=\frac{M\ell^2}{12}$. (b) $\int_0^\ell\frac M\ell x^2dx=\frac{M\ell^2}{3}$. Con Steiner: $\frac{M\ell^2}{12}+M\left(\frac\ell2\right)^2=\frac{M\ell^2}{3}$ ✓. (c) $0$ si la barra es infinitamente delgada. SymPy confirma las integrales.

</details>

**2 ★ · opcional** *(misma técnica que el ejercicio 1)*. Un disco delgado de radio $R$ y masa $M$: halla $I_z$ respecto a su eje y $I_x=I_y$ en su plano. Comprueba que $I_z=I_x+I_y$.

<details>
<summary>Solución completa</summary>

$I_z=\int\frac{M}{\pi R^2}\,\rho^2\,\rho\,d\rho\,d\phi=\frac12MR^2$. Para $I_x$, la distancia al eje es $y=\rho\sin\phi$: $I_x=\frac{M}{\pi R^2}\int_0^R\rho^3d\rho\int_0^{2\pi}\sin^2\phi\,d\phi=\frac14MR^2$. Luego $I_x+I_y=\frac12MR^2=I_z$ ✓ (teorema de los ejes perpendiculares, igualdad en una lámina plana).

</details>

**3 ★★.** Para la mancuerna de la sección 2 (masas $m$ en $\pm\ell(\sin\alpha,0,\cos\alpha)$, $\boldsymbol\omega=\omega\hat{\mathbf z}$), calcula $I$, $\mathbf L$ y $T$. Halla el torque $\mathbf N=\boldsymbol\omega\times\mathbf L$ y compáralo con el torque que producen las fuerzas centrífugas sobre las dos masas. ¿Para qué $\alpha$ es cero?

<details>
<summary>Pista 1</summary>

$\mathbf L=I\boldsymbol\omega$ solo necesita la tercera columna de $I$: $-\sum m\,xz$, $-\sum m\,yz$, $\sum m\,(x^2+y^2)$.

</details>

<details>
<summary>Pista 2</summary>

La fuerza centrífuga sobre cada masa es $m\omega^2(x,y,0)$; el torque es $\mathbf r\times\mathbf F$.

</details>

<details>
<summary>Solución completa</summary>

$-\sum m\,xz=-2m\ell^2\sin\alpha\cos\alpha$ y $\sum m\,(x^2+y^2)=2m\ell^2\sin^2\alpha$, así que $\mathbf L=2m\ell^2\omega\,(-\sin\alpha\cos\alpha,\,0,\,\sin^2\alpha)$ y $T=\frac12\boldsymbol\omega\cdot\mathbf L=m\ell^2\omega^2\sin^2\alpha$. Entonces $\mathbf N=\boldsymbol\omega\times\mathbf L=-2m\ell^2\omega^2\sin\alpha\cos\alpha\,\hat{\mathbf y}$. La fuerza centrífuga $m\omega^2\ell\sin\alpha\,\hat{\mathbf x}$ en la masa de arriba da el torque $+m\omega^2\ell^2\sin\alpha\cos\alpha\,\hat{\mathbf y}$ y la otra masa lo mismo, en total $+2m\omega^2\ell^2\sin\alpha\cos\alpha\,\hat{\mathbf y}=-\mathbf N$: el eje debe contrarrestarlo. Es cero para $\alpha=0$ (varilla a lo largo del eje) y $\alpha=\pi/2$ (varilla perpendicular al eje): en ambos casos el eje de giro es principal. SymPy verifica $\mathbf L$, $\mathbf N$ y el torque centrífugo.

</details>

**4 ★★.** Un cuerpo tiene, en cierta base, $I=ma^2\begin{pmatrix}4&-1&0\\-1&4&0\\0&0&6\end{pmatrix}$. Halla los momentos y los ejes principales. Si gira con $\boldsymbol\omega=\omega_0(1,0,1)$, calcula $\mathbf L$, $T$ y el ángulo entre $\mathbf L$ y $\boldsymbol\omega$.

<details>
<summary>Solución completa</summary>

El bloque $\begin{pmatrix}4&-1\\-1&4\end{pmatrix}$ tiene valores propios $3$ (vector $(1,1)/\sqrt2$) y $5$ (vector $(1,-1)/\sqrt2$), y $6$ para $\hat{\mathbf z}$: $I_1=3ma^2$, $I_2=5ma^2$, $I_3=6ma^2$ (cumplen $3+5\ge6$ ✓). Con $\boldsymbol\omega=\omega_0(1,0,1)$: $\mathbf L=ma^2\omega_0(4,-1,6)$, $T=\frac12\boldsymbol\omega\cdot\mathbf L=5ma^2\omega_0^2$, y $\cos\theta=\frac{\mathbf L\cdot\boldsymbol\omega}{L\omega}=\frac{10}{\sqrt{53}\sqrt2}=0.971$, $\theta=13.8^\circ$. SymPy confirma valores y vectores propios.

</details>

**5 ★★.** (a) Demuestra que los momentos principales de cualquier cuerpo cumplen $I_1+I_2\ge I_3$ (y permutaciones), con igualdad solo para láminas planas. (b) ¿Puede existir un cuerpo con $I=(1,\,1,\,3)$?

<details>
<summary>Solución completa</summary>

(a) $I_1+I_2=\sum m\,(y^2+z^2)+\sum m\,(x^2+z^2)=\sum m\,(x^2+y^2)+2\sum m\,z^2=I_3+2\sum m\,z^2\ge I_3$, con igualdad si y solo si $z=0$ para toda la masa (lámina en el plano $xy$). (b) $1+1=2<3$: no, viola la desigualdad.

</details>

**6 ★★.** (a) Desarrolla $\left(\dot{\mathbf L}\right)_{\rm cuerpo}+\boldsymbol\omega\times\mathbf L$ con $L_i=I_i\omega_i$ y obtén las tres ecuaciones de Euler con torque. (b) Sin torque, demuestra que $T$ y $L^2$ son constantes.

<details>
<summary>Pista 1</summary>

$(\boldsymbol\omega\times\mathbf L)_1=\omega_2L_3-\omega_3L_2=(I_3-I_2)\omega_2\omega_3$.

</details>

<details>
<summary>Solución completa</summary>

(a) Componente 1: $I_1\dot\omega_1+(I_3-I_2)\omega_2\omega_3=N_1$, que es $I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1$; las otras dos salen por permutación cíclica. (b) $\dot T=\sum I_i\omega_i\dot\omega_i=(I_2-I_3)\omega_1\omega_2\omega_3+(I_3-I_1)\omega_1\omega_2\omega_3+(I_1-I_2)\omega_1\omega_2\omega_3=0$ porque la suma de los coeficientes es cero; $\frac12\dot{(L^2)}=\sum I_i^2\omega_i\dot\omega_i=\omega_1\omega_2\omega_3\left[I_1(I_2-I_3)+I_2(I_3-I_1)+I_3(I_1-I_2)\right]=0$. SymPy confirma ambas.

</details>

**7 ★★ · opcional** *(aplica la fórmula del cuerpo simétrico libre)*. (a) Un disco delgado gira libremente con $\omega_3=10$ rad/s y un bamboleo pequeño. ¿Con qué frecuencia gira $\boldsymbol\omega$ en el cuerpo? ¿Cuántos bamboleos hace el eje del disco, visto desde el espacio, por cada giro propio? (b) Para la Tierra ($\frac{I_3-I_1}{I_1}=\frac1{304.5}$), ¿qué período de bamboleo en el cuerpo se predice?

<details>
<summary>Solución completa</summary>

(a) Disco: $I_3=2I_1$, así que $\Omega_b=\frac{2-1}{1}\omega_3=10$ rad/s: el vector $\boldsymbol\omega$ da una vuelta al cuerpo por cada giro propio. Visto desde el espacio, el eje del cuerpo gira alrededor de $\mathbf L$ con $\dot\phi=L/I_1=\frac{I_3\omega_3}{I_1\cos\theta}\approx2\omega_3$: **dos** bamboleos por giro (se demuestra con ángulos de Euler en la [U16](u16-trompo.ipynb)). (b) $T=\frac{2\pi}{\Omega_b}=\frac{2\pi}{\omega_3/304.5}$, y con $\omega_3=2\pi$ por día sideral, $T=304.5$ días: la predicción de Euler.

</details>

**8 ★★.** Un libro tiene $I=(1,\,1.6,\,2.4)$ (unidades arbitrarias). Se lanza con $\omega_2=10$ rad/s. (a) ¿Con qué tasa crece una pequeña perturbación? (b) ¿Cuánto tarda en multiplicarse por $e^{10}\approx2\times10^4$? (c) Con $\omega=10$ rad/s alrededor del eje 3, ¿con qué frecuencia oscila la perturbación?

<details>
<summary>Pista 1</summary>

Usa $\lambda=\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}\,\Omega$ y, para el eje 3, $\sqrt{\frac{(I_3-I_1)(I_3-I_2)}{I_1I_2}}\,\omega_3$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\lambda=\sqrt{\frac{0.8\cdot0.6}{1\cdot2.4}}\cdot10=\sqrt{0.2}\cdot10=4.47\ \text{s}^{-1}$ (la integración numérica da $4.472$). (b) $t=\frac{10}{\lambda}=2.2$ s. (c) $\sqrt{\frac{1.4\cdot0.8}{1\cdot1.6}}\cdot10=\sqrt{0.7}\cdot10=8.37$ rad/s (medido en la integración: $8.366$). Para el eje 1 la fórmula análoga da $4.68$ rad/s.

</details>

**9 ★★★.** Comprueba que $\omega_2=W\tanh\lambda t$, $\omega_1=A\,\operatorname{sech}\lambda t$, $\omega_3=B\,\operatorname{sech}\lambda t$ resuelve las ecuaciones de Euler libres con los coeficientes de la sección 6 y que satisface $L^2=2TI_2$. ¿Qué pasa con $\omega_2$ para $t\to\pm\infty$?

<details>
<summary>Pista 1</summary>

$\frac{d}{dt}\operatorname{sech}\lambda t=-\lambda\operatorname{sech}\lambda t\tanh\lambda t$ y $\frac d{dt}\tanh\lambda t=\lambda\operatorname{sech}^2\lambda t$. Cada ecuación fija una relación entre $\lambda,A,B,W$.

</details>

<details>
<summary>Solución completa</summary>

La ecuación 1 da $\lambda A=\frac{(I_3-I_2)}{I_1}WB$; la 3, $\lambda B=\frac{(I_2-I_1)}{I_3}WA$; la 2, $\lambda W=\frac{(I_3-I_1)}{I_2}AB$. De las dos primeras, $\lambda^2=\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}W^2$; de la tercera, $B^2=\frac{I_2(I_2-I_1)}{I_3(I_3-I_1)}W^2$, y $A$ queda fijada por la primera. SymPy verifica numéricamente las tres ecuaciones y $L^2-I_2\cdot2T=0$ para todo $t$. Para $t\to\pm\infty$, $\omega_2\to\pm W$ y $\omega_{1,3}\to0$: el cuerpo se **voltea** de $-W$ a $+W$ (la inversión del eje intermedio), tardando un tiempo $\sim\frac1\lambda$.

</details>

**10 ★★★.** Un cubo uniforme de lado $a$ y masa $M$. (a) Usa $I^{\rm cm}=\frac16Ma^2\,\mathbb 1$ y Steiner para hallar el tensor respecto a un vértice. (b) Diagonalízalo. (c) Comprueba que $I_{xy}=-Ma^2/4$ integrando directamente.

<details>
<summary>Pista 1</summary>

$\mathbf a=\frac a2(1,1,1)$, así que $a^2\to\frac34a^2$ y $a_ia_j=\frac{a^2}{4}$.

</details>

<details>
<summary>Solución completa</summary>

(a) $I_{ii}=\frac16Ma^2+M\left(\frac34-\frac14\right)a^2=\frac23Ma^2$ y $I_{ij}=-\frac14Ma^2$ ($i\ne j$). (b) La diagonal del cubo $(1,1,1)/\sqrt3$ es propio con valor $\frac23-\frac12=\frac16Ma^2$, y todo vector perpendicular a ella con valor $\frac23+\frac14=\frac{11}{12}Ma^2$ (doblemente degenerado): el cubo desde el vértice es un trompo **simétrico**. (c) $-\int\rho\,xy\,dV=-\frac{M}{a^3}\cdot\frac{a^2}{2}\cdot\frac{a^2}{2}\cdot a=-\frac{Ma^2}{4}$ ✓.

</details>

## Errores comunes

- **Suponer $\mathbf L\parallel\boldsymbol\omega$.** Solo ocurre sobre ejes principales (o con $I$ esférico). Cuando no, $\mathbf L$ aparece rotando y exige un torque del eje, aunque $\omega$ sea constante.
- **Usar el tensor de inercia en los ejes del espacio.** En ellos $I_{ij}$ **cambia con el tiempo**; las ecuaciones de Euler solo valen con $\omega_i$ e $I_i$ en los ejes del cuerpo. Mezclar ejes es el error de signo más frecuente.
- **Olvidar el término $\boldsymbol\omega\times\mathbf L$.** Es lo que distingue $\dot{\mathbf L}=\mathbf N$ en el espacio de $I\dot{\boldsymbol\omega}=\mathbf N$.
- **Aplicar Steiner a un eje que no pasa por el centro de masa de partida.** $I=I_{\rm cm}+Md^2$ solo vale desde el centro de masa hasta el eje paralelo, no entre dos ejes cualesquiera.
- **Pensar que la inestabilidad del eje intermedio viola la conservación de la energía.** No la viola: $T$ y $L^2$ se conservan todo el tiempo; lo que pasa es que la trayectoria puede viajar por una curva de nivel que sale de la vecindad del eje (la separatriz), y por eso toda perturbación, por pequeña que sea, termina en un volteo.

## Quiz

```{quiz} U15 · Tensor de inercia y ecuaciones de Euler
? El tensor de inercia $I_{ij}=\sum m\,(r^2\delta_{ij}-x_ix_j)$ de un cuerpo rígido es
- [x] simétrico, y diagonalizable con vectores propios ortogonales (ejes principales)
- [ ] antisimétrico, como la matriz de $\boldsymbol\omega\times$ :: $I_{ij}=I_{ji}$ por construcción.
- [ ] constante en los ejes del espacio :: Es constante en los ejes del cuerpo; en los del espacio cambia al rotar.
> Teorema espectral.

? Una rueda gira con $\boldsymbol\omega$ constante pero el eje de giro no es principal. Entonces
- [x] $\mathbf L$ no es paralelo a $\boldsymbol\omega$ y gira con el cuerpo: el eje debe ejercer un torque
- [ ] $\mathbf L=0$ :: $\mathbf L=I\boldsymbol\omega\neq0$.
- [ ] no hay torque porque $\omega$ es constante :: $\dot{\mathbf L}=\boldsymbol\omega\times\mathbf L\neq0$ aunque $\omega$ sea constante.
> $\mathbf N=\boldsymbol\omega\times\mathbf L$.

? La primera ecuación de Euler para un cuerpo con torque $N_1$ es
- [x] $I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1$
- [ ] $I_1\dot\omega_1=N_1$ :: Falta el término de la base que gira, $\boldsymbol\omega\times\mathbf L$.
- [ ] $I_1\dot\omega_1+(I_2-I_3)\omega_2\omega_3=N_1$ :: Signo cambiado: $(\boldsymbol\omega\times\mathbf L)_1=(I_3-I_2)\omega_2\omega_3$.
> $\mathbf N=\dot{\mathbf L}_{\rm cuerpo}+\boldsymbol\omega\times\mathbf L$.

? Un cuerpo libre con $I_1<I_2<I_3$ gira alrededor de cada eje principal con una pequeña perturbación. ¿Cuál rotación es inestable?
- [x] la del eje 2 (intermedio)
- [ ] la del eje 1 (mínimo) :: Es un máximo de energía en la esfera de $\mathbf L$: estable.
- [ ] la del eje 3 (máximo) :: Es un mínimo de energía en la esfera de $\mathbf L$: estable.
> Teorema de la raqueta.

? Un cuerpo con $I=(1,\,1.6,\,2.4)$ gira con $\omega_2=10$ rad/s. La tasa de crecimiento de una perturbación vale (en s$^{-1}$)
= 4.47 ~ 0.05
> $\lambda=\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}\,\Omega=\sqrt{0.2}\cdot10$.

? Un cuerpo simétrico libre con $I_3=2I_1$ gira con $\omega_3=3$ rad/s. La frecuencia (rad/s) con la que $\boldsymbol\omega$ da vueltas en el cuerpo es
= 3 ~ 0.01
> $\Omega_b=\frac{I_3-I_1}{I_1}\omega_3=1\cdot3$.
```

## Tarjetas de repaso

<details>
<summary>Tensor de inercia</summary>

$I_{ij}=\sum m\,(r^2\delta_{ij}-x_ix_j)$, simétrico. $T_{\rm rot}=\frac12\boldsymbol\omega\cdot I\boldsymbol\omega$, $\mathbf L=I\boldsymbol\omega$. Steiner: $I=I_{\rm cm}+M(a^2\mathbb 1-\mathbf a\mathbf a^T)$. Desigualdad triangular $I_1+I_2\ge I_3$.

</details>

<details>
<summary>Ejes principales</summary>

Diagonalizar $I$: valores propios $I_1,I_2,I_3$, vectores propios ortogonales. En ellos $L_i=I_i\omega_i$ y $T=\frac12\sum I_i\omega_i^2$. Los ejes de simetría son principales. $I_1=I_2$: simétrico; los tres iguales: esférico.

</details>

<details>
<summary>Ecuaciones de Euler</summary>

$\mathbf N=\dot{\mathbf L}_{\rm cuerpo}+\boldsymbol\omega\times\mathbf L$ en ejes del cuerpo: $I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1$ (y cíclicas). Sin torque se conservan $T$ y $L^2$.

</details>

<details>
<summary>Cuerpo simétrico libre</summary>

$I_1=I_2$: $\omega_3$ constante; $\omega_1+i\omega_2=Ae^{i\Omega_bt}$ con $\Omega_b=\frac{I_3-I_1}{I_1}\omega_3$. Disco: $\Omega_b=\omega_3$. Tierra: período de Euler $304.5$ d (Chandler $\approx430$ d).

</details>

<details>
<summary>Teorema de la raqueta · Para profundizar: Separatriz</summary>

Estable en los ejes de $I$ máximo y mínimo, inestable en el intermedio, con $\lambda=\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}\,\Omega$. Frecuencia estable $\sqrt{\frac{(I_k-I_i)(I_k-I_j)}{I_iI_j}}\,\omega_k$. *Para profundizar:* Separatriz $2T=L^2/I_2$: $\omega_2=W\tanh\lambda t$.

</details>

## Para leer más

- **Goldstein**: el capítulo de la cinemática del cuerpo rígido, en las secciones del **tensor de inercia y el momento angular**, los **ejes principales**, las **ecuaciones de Euler** y el **movimiento de un cuerpo libre de torques** (la construcción de Poinsot).
- **Marion y Hand-Finch**: el capítulo de la dinámica del movimiento de cuerpos rígidos, en las secciones del **tensor de inercia**, los **ejes principales**, las **ecuaciones de Euler** y la **estabilidad del cuerpo libre**.
- **Kleppner-Kolenkow**: el capítulo del movimiento de un cuerpo rígido en el espacio, en la sección del **tensor de inercia** y el **giro libre**.
- **French**, *Newtonian Mechanics*: el capítulo de rotación de cuerpos rígidos, en la sección del **tensor de inercia y los ejes principales**.
