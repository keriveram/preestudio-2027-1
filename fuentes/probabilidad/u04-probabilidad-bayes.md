# U04 · Probabilidad: axiomas, conteo, probabilidad condicional y Bayes

**Tiempo estimado:** 3 h · **Prerrequisitos:** conjuntos y conteo (el [mini-repaso del Módulo 0](../modulo0/repasos/conjuntos-conteo.ipynb), si no
recuerdas las combinaciones) y la tabla de contingencia de la [U03](u03-dos-variables-correlacion.ipynb), sección 5.
**Al terminar podrás:** escribir el espacio muestral de un experimento, calcular probabilidades con los axiomas y sus consecuencias, contar casos con
permutaciones y combinaciones, calcular y usar probabilidades condicionales, decidir si dos eventos son independientes, y aplicar la ley de probabilidad
total y el teorema de Bayes, incluido el caso en que una prueba muy buena da casi siempre falsas alarmas.

## La idea · 🟢 NÚCLEO

Las unidades U01 a U03 describían datos que ya tenías. Desde aquí se da la vuelta: antes de medir, ¿qué resultados **esperas** y con qué frecuencia?
Ese es el trabajo del **modelo de probabilidad**, y es lo que permite, en la U08, decir qué tan lejos puede estar tu $\bar x$ del valor verdadero.

¿Qué significa "la probabilidad de que salga cara es $\frac12$"? La lectura que usa la física es la **frecuentista**: si se repite el experimento muchas
veces, la fracción de caras se acerca a $\frac12$. La simulación de la sección 2 lo muestra. Pero esa lectura no sirve para **calcular**, porque nadie
repite infinitas veces. Para calcular se usan unas pocas reglas, los axiomas, y todo lo demás sale de ellas.

La segunda mitad de la unidad trata la pregunta más útil de la estadística: **cómo cambia una probabilidad cuando sabes algo más.** La respuesta es la
probabilidad condicional y, al darle la vuelta, el teorema de Bayes.

## 1. Espacio muestral y eventos · 🟢 NÚCLEO

- Un **experimento aleatorio** es un procedimiento cuyo resultado no se puede predecir con certeza, aunque se repita igual: lanzar un dado, contar
  desintegraciones en $10$ s, escoger una resistencia de una caja.
- El **espacio muestral** $\Omega$ es el conjunto de **todos** los resultados posibles. Lanzar un dado: $\Omega=\{1,2,3,4,5,6\}$. Lanzar dos monedas:
  $\Omega=\{CC,CS,SC,SS\}$. Medir un tiempo de vida: $\Omega=[0,\infty)$.
- Un **evento** es un subconjunto de $\Omega$: "sale par" es $\{2,4,6\}$. Se dice que el evento **ocurre** si el resultado cae en él.

Los eventos se combinan con las operaciones de conjuntos: $A\cup B$ ("$A$ o $B$", al menos uno), $A\cap B$ ("$A$ y $B$"), $A^c$ ("no $A$"). Dos eventos son
**mutuamente excluyentes** (disjuntos) si $A\cap B=\varnothing$: no pueden pasar a la vez. Si esto no te es familiar, el mini-repaso del Módulo 0 tiene
la tabla de operaciones y las leyes de De Morgan.

Un detalle que evita muchos errores: **escoge un $\Omega$ cuyos resultados sean igualmente probables** cuando puedas. Con dos monedas, "número de caras"
tiene tres valores, $0$, $1$ y $2$, pero no son igual de probables: el $1$ sale de $CS$ y de $SC$.

## 2. Los axiomas y sus consecuencias · 🟢 NÚCLEO

Una **probabilidad** es una regla que le asigna a cada evento $A$ un número $P(A)$ que cumple (Kolmogorov, 1933):

1. $P(A)\ge0$ para todo evento $A$.
2. $P(\Omega)=1$.
3. Si $A_1,A_2,\dots$ son mutuamente excluyentes, $P(A_1\cup A_2\cup\cdots)=P(A_1)+P(A_2)+\cdots$.

De ahí salen, en uno o dos renglones cada una (ejercicio 2):

- **Complemento:** $P(A^c)=1-P(A)$. En particular $P(\varnothing)=0$.
- **Monotonía:** si $A\subseteq B$, entonces $P(A)\le P(B)$. Y $0\le P(A)\le1$.
- **Unión de dos eventos (inclusión-exclusión):** $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. Se resta la intersección porque se contó dos veces.

El complemento es la herramienta más subestimada del curso: **"al menos uno" casi siempre se calcula como $1-P(\text{ninguno})$.**

**Simulación: la frecuencia relativa se estabiliza.** Tres secuencias simuladas de lanzamientos de un dado. La curva es la fracción de seises en los
primeros $n$ lanzamientos. Al principio salta mucho; con miles de lanzamientos se queda cerca de $\frac16$. Que esto pase siempre es la **ley de los
grandes números** de la U07.

```{code-cell}
:tags: [hide-input]
fig, ax = plt.subplots(figsize=(9, 3.6))
n = np.arange(1, 10_001)
for semilla, color in [(1, "C0"), (2, "C1"), (3, "C2")]:
    seis = np.random.default_rng(semilla).integers(1, 7, size=n.size) == 6
    ax.plot(n, np.cumsum(seis) / n, color=color, lw=1.2, label=f"secuencia {semilla}")
ax.axhline(1/6, color="k", ls="--", lw=1.5, label="1/6 ≈ 0.167")
ax.set_xscale("log"); ax.set_ylim(0, 0.5)
ax.set_xlabel("número de lanzamientos n (escala logarítmica)"); ax.set_ylabel("fracción de seises")
ax.legend(fontsize=8); plt.tight_layout(); plt.show()
```

## 3. Espacios equiprobables y conteo · 🟢 NÚCLEO

Si $\Omega$ tiene $N$ resultados **igualmente probables** (la lectura **clásica**), cada uno tiene probabilidad $\frac1N$ y

$$P(A)=\frac{\text{número de resultados en }A}{N}=\frac{\text{casos favorables}}{\text{casos posibles}}.$$

Entonces calcular es **contar**, y las herramientas son las del mini-repaso:

| Situación | Número de maneras |
|---|---|
| $k$ etapas con $n_1,\dots,n_k$ opciones (principio multiplicativo) | $n_1n_2\cdots n_k$ |
| ordenar $n$ objetos distintos | $n!$ |
| escoger $k$ de $n$ **en orden**, sin repetir (permutaciones) | $\frac{n!}{(n-k)!}=n(n-1)\cdots(n-k+1)$ |
| escoger $k$ de $n$ **sin orden**, sin repetir (combinaciones) | $\binom nk=\frac{n!}{k!\,(n-k)!}$ |
| escoger $k$ veces de $n$ con repetición, en orden | $n^k$ |

La pregunta que decide la fórmula: **¿importa el orden?** Un podio (oro, plata, bronce) es en orden; un comité de tres, no.

**Ejemplo.** Una caja tiene $10$ resistencias, $2$ defectuosas. Se toman $3$ al azar, sin devolverlas. ¿Probabilidad de que ninguna sea defectuosa? Los
casos posibles son los grupos de $3$, sin orden: $\binom{10}3=120$. Los favorables, grupos de $3$ entre las $8$ buenas: $\binom83=56$. Entonces
$P=\frac{56}{120}=0.467$, y la de que haya **al menos una** defectuosa es $1-0.467=0.533$. Este tipo de conteo es la distribución hipergeométrica de la
[U06A](u06a-modelos-discretos.ipynb).

**Ejemplo (el problema del cumpleaños).** En un grupo de $n$ personas, ¿qué probabilidad hay de que al menos dos cumplan el mismo día (ignorando el
$29$ de febrero)? Por el complemento: que todos cumplan en días distintos es
$\frac{365\cdot364\cdots(365-n+1)}{365^n}$. Con $n=23$ esto da $0.493$, así que la probabilidad de coincidencia es $0.507$: **más de la mitad con solo
$23$ personas.** La intuición falla porque no hay que coincidir con *una* persona dada, sino que cualquiera de las $\binom{23}2=253$ parejas coincida.

## 4. Probabilidad condicional · 🟢 NÚCLEO

Saber que $B$ ocurrió **achica el espacio muestral** a $B$. La probabilidad de $A$ en ese mundo nuevo es la fracción de $B$ que también está en $A$:

$$P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad P(B)>0.$$

Se lee "probabilidad de $A$ dado $B$". Es exactamente la frecuencia condicional de la tabla de contingencia de la U03: de los $70$ que fueron a monitorías,
aprobó el $\frac{54}{70}$. Con la tabla como modelo de probabilidad, $P(\text{aprobó}\mid\text{fue})=\frac{54/200}{70/200}=\frac{54}{70}$.

Despejando sale la **regla de la multiplicación**, que es como se usa casi siempre:

$$P(A\cap B)=P(B)\,P(A\mid B)=P(A)\,P(B\mid A).$$

Para un experimento en etapas, se dibuja un **diagrama de árbol**: cada rama lleva la probabilidad condicional de esa etapa, dado lo que pasó antes, y la
probabilidad de un camino es el **producto** de sus ramas.

**Ejemplo.** De la misma caja ($10$ resistencias, $2$ defectuosas) se sacan dos, una tras otra, sin devolver. ¿Probabilidad de que las dos sean
defectuosas? $P(D_1\cap D_2)=P(D_1)\,P(D_2\mid D_1)=\frac2{10}\cdot\frac19=\frac1{45}$. Con combinaciones da lo mismo: $\frac{\binom22}{\binom{10}2}=\frac1{45}$.

**Cuidado: $P(A\mid B)$ no es $P(B\mid A)$.** La probabilidad de que un físico sepa programar no es la probabilidad de que alguien que sabe programar sea
físico. Confundirlas tiene nombre, la **falacia del fiscal**, y la sección 6 muestra lo grave que puede ser.

## 5. Independencia · 🟢 NÚCLEO

$A$ y $B$ son **independientes** si saber que pasó uno no cambia la probabilidad del otro: $P(A\mid B)=P(A)$. Equivalentemente, y sin dividir,

$$P(A\cap B)=P(A)\,P(B).$$

Para más de dos eventos se pide que el producto valga para **todos** los subgrupos: $P(A\cap B\cap C)=P(A)P(B)P(C)$, y también para cada pareja.

- Lanzamientos distintos de una moneda, o mediciones hechas por separado con el mismo procedimiento, se modelan como independientes. Esa suposición es la
  que permite multiplicar, y es la base de toda la estadística de las U07-U10.
- **Independiente no es lo mismo que excluyente.** Si $A$ y $B$ son excluyentes y tienen probabilidad positiva, saber que pasó $A$ dice que $B$ **no**
  pasó: son lo más dependientes posible (ejercicio 9).
- La independencia se **supone** por cómo es el experimento, o se **comprueba** con los números; no se adivina mirando las palabras.

**Ejemplo (confiabilidad).** Un circuito tiene tres componentes que funcionan, cada uno, con probabilidad $0.9$, de forma independiente. En **serie**
funciona solo si funcionan los tres: $0.9^3=0.729$. En **paralelo** funciona si al menos uno funciona: $1-0.1^3=0.999$. Redundar en paralelo es como se
diseñan los sistemas que no pueden fallar.

## 6. Probabilidad total y teorema de Bayes · 🟢 NÚCLEO

**Ley de la probabilidad total.** Si $B_1,\dots,B_k$ forman una **partición** de $\Omega$ (son excluyentes y entre todos cubren todo), entonces cualquier
evento $A$ se parte en los pedazos $A\cap B_j$ y

$$P(A)=\sum_{j=1}^kP(B_j)\,P(A\mid B_j).$$

En el árbol: se suman todos los caminos que terminan en $A$.

**Teorema de Bayes.** Da la vuelta a la condicional:

$$P(B_j\mid A)=\frac{P(B_j)\,P(A\mid B_j)}{\sum_iP(B_i)\,P(A\mid B_i)}.$$

El numerador es un camino del árbol; el denominador, todos los caminos que llevan a $A$. $P(B_j)$ se llama probabilidad **a priori** (antes de ver $A$) y
$P(B_j\mid A)$, **a posteriori** (después).

**Ejemplo (el disparo de un detector).** En un experimento, solo el $1\,\%$ de los eventos que llegan al detector son la señal buscada $S$; el resto es
fondo. El sistema de disparo marca ($M$) el $95\,\%$ de las señales, pero también, por error, el $2\,\%$ del fondo. Si un evento quedó marcado, ¿qué
probabilidad hay de que sea señal?

- Probabilidad total: $P(M)=P(S)P(M\mid S)+P(S^c)P(M\mid S^c)=0.01\cdot0.95+0.99\cdot0.02=0.0095+0.0198=0.0293$.
- Bayes: $P(S\mid M)=\frac{0.0095}{0.0293}=0.32$.

**Solo un tercio de los eventos marcados son señal**, aunque el disparo acierte el $95\,\%$ de las señales y se equivoque solo con el $2\,\%$ del fondo. La
razón: el fondo es $99$ veces más común, y el $2\,\%$ de algo enorme es más que el $95\,\%$ de algo pequeño. Ignorar la probabilidad a priori se llama la
**falacia de la tasa base**, y es el mismo fenómeno de las pruebas médicas para enfermedades raras.

**Simulación: Bayes como áreas.** El cuadrado tiene área $1$. El ancho de la franja de la izquierda es $P(S)$; dentro de cada franja, la parte oscura es la
fracción que queda marcada. $P(S\mid M)$ es la parte oscura de la izquierda dividida por **toda** la parte oscura. Sube la probabilidad a priori y mira
cómo cambia la respuesta; luego baja la tasa de falsas alarmas.

```{code-cell}
:tags: [hide-input]
def dibujar_bayes(previa=0.01, sensibilidad=0.95, falsa_alarma=0.02):
    p_sm = previa * sensibilidad
    p_fm = (1 - previa) * falsa_alarma
    post = p_sm / (p_sm + p_fm)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [1.3, 1]})
    a1.add_patch(plt.Rectangle((0, 0), previa, 1, color="C3", alpha=0.25))
    a1.add_patch(plt.Rectangle((0, 0), previa, sensibilidad, color="C3", alpha=0.9))
    a1.add_patch(plt.Rectangle((previa, 0), 1 - previa, 1, color="C0", alpha=0.2))
    a1.add_patch(plt.Rectangle((previa, 0), 1 - previa, falsa_alarma, color="C0", alpha=0.9))
    a1.set_xlim(0, 1); a1.set_ylim(0, 1)
    a1.set_xlabel("ancho: P(S) a la izquierda, P(no S) a la derecha")
    a1.set_ylabel("alto: fracción marcada")
    a1.set_title("rojo oscuro: señal marcada · azul oscuro: fondo marcado", fontsize=9)
    a2.bar(["señal\nmarcada", "fondo\nmarcado"], [p_sm, p_fm], color=["C3", "C0"])
    a2.set_ylabel("probabilidad")
    a2.set_title(f"P(M) = {p_sm + p_fm:.4f}   →   P(S | M) = {post:.3f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_bayes()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_bayes,
         previa=FloatSlider(min=0.005, max=0.5, step=0.005, value=0.01, readout_format=".3f", description="P(S)"),
         sensibilidad=FloatSlider(min=0.5, max=1.0, step=0.01, value=0.95, description="P(M | S)"),
         falsa_alarma=FloatSlider(min=0.0, max=0.2, step=0.005, value=0.02, readout_format=".3f", description="P(M | no S)"));
```

Con $P(S)=0.01$, la franja roja es tan angosta que su parte oscura apenas se ve frente a la azul. Para que $P(S\mid M)$ pase de $0.9$ hay que bajar las falsas
alarmas a alrededor de $0.1\,\%$, o subir la probabilidad a priori, por ejemplo con un primer filtro.

## 7. Actualizar con datos: Bayes en cadena · 🔵 PROFUNDIZACIÓN

La probabilidad a posteriori de una observación es la a priori de la siguiente. Si un evento marcado pasa por un **segundo** filtro independiente, con
las mismas características, se aplica Bayes otra vez con $P(S)=0.32$:

$$P(S\mid M_1\cap M_2)=\frac{0.32\cdot0.95}{0.32\cdot0.95+0.68\cdot0.02}=\frac{0.304}{0.3176}=0.96.$$

Dos filtros mediocres seguidos dan una conclusión fuerte. Esta idea, que cada dato actualiza lo que se cree, es el corazón de la **estadística bayesiana**.
El curso usa la frecuentista (U08-U10), pero la diferencia es de interpretación: aquí $P(S)$ es una probabilidad de algo que ya es o no es verdad, cosa que
la lectura frecuentista no permite. DeGroot desarrolla las dos.

## Ejercicios

**1 ★.** Se lanzan dos dados. (a) ¿Cuántos resultados tiene $\Omega$ si se distinguen los dados? (b) ¿Probabilidad de que la suma sea $7$? (c) ¿De que la
suma sea $2$? (d) ¿Por qué no se puede decir que las sumas posibles, de $2$ a $12$, son $11$ casos igual de probables?

<details>
<summary>Pista 1</summary>

Escribe $\Omega$ como las parejas $(a,b)$ con $a$ el primer dado y $b$ el segundo. Cuenta cuántas parejas dan suma $7$.

</details>

<details>
<summary>Solución completa</summary>

(a) $6\cdot6=36$ parejas igual de probables. (b) $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$: $\frac6{36}=\frac16$. (c) Solo $(1,1)$: $\frac1{36}$. (d) Porque cada
suma reúne un número distinto de parejas: el $7$ tiene seis y el $2$ una.

</details>

**2 ★.** (a) Demuestra $P(A^c)=1-P(A)$ a partir de los axiomas. (b) Si $P(A)=0.5$, $P(B)=0.4$ y $P(A\cap B)=0.2$, calcula $P(A\cup B)$, $P(A^c\cap B^c)$ y
$P(A\cap B^c)$.

<details>
<summary>Pista 1</summary>

(a) $A$ y $A^c$ son excluyentes y su unión es $\Omega$. Aplica los axiomas 2 y 3.

</details>

<details>
<summary>Pista 2</summary>

(b) Para "ni $A$ ni $B$" usa De Morgan: $A^c\cap B^c=(A\cup B)^c$. Para "$A$ pero no $B$", parte $A$ en $A\cap B$ y $A\cap B^c$.

</details>

<details>
<summary>Solución completa</summary>

(a) $1=P(\Omega)=P(A\cup A^c)=P(A)+P(A^c)$. (b) $P(A\cup B)=0.5+0.4-0.2=0.7$; $P(A^c\cap B^c)=1-0.7=0.3$; $P(A\cap B^c)=P(A)-P(A\cap B)=0.3$.

</details>

**3 ★ ⏭️** *(repite el ejercicio 2b).* En un curso, el $60\,\%$ ve Probabilidad, el $45\,\%$ ve Oscilaciones y el $25\,\%$ ve las dos. ¿Qué fracción no ve
ninguna de las dos? ¿Qué fracción ve exactamente una?

<details>
<summary>Solución completa</summary>

Al menos una: $0.60+0.45-0.25=0.80$; ninguna: $0.20$. Exactamente una: $0.80-0.25=0.55$.

</details>

**4 ★★.** De una caja con $10$ resistencias, $2$ defectuosas, se toman $3$ al azar sin devolver. (a) ¿Probabilidad de exactamente una defectuosa?
(b) ¿De las dos defectuosas entre las tres? (c) Comprueba que las probabilidades de $0$, $1$ y $2$ defectuosas suman $1$.

<details>
<summary>Pista 1</summary>

Exactamente una: escoge cuál defectuosa ($\binom21$ maneras) y cuáles dos buenas ($\binom82$). Divide por $\binom{10}3=120$.

</details>

<details>
<summary>Solución completa</summary>

(a) $\frac{\binom21\binom82}{120}=\frac{2\cdot28}{120}=\frac{56}{120}=0.467$. (b) $\frac{\binom22\binom81}{120}=\frac{8}{120}=0.067$. (c) Con cero defectuosas,
$\frac{56}{120}$ (sección 3): $\frac{56+56+8}{120}=1$.

</details>

**5 ★★.** (a) Escribe la probabilidad de que en un grupo de $n$ personas al menos dos cumplan el mismo día. (b) Con Python, encuentra el menor $n$ para
el que pasa de $\frac12$, y la probabilidad con $n=50$. (c) ¿Cuántas personas hacen falta para que la probabilidad de que alguien cumpla **el mismo día
que tú** pase de $\frac12$? ¿Por qué es tan distinto?

<details>
<summary>Pista 1</summary>

(b) `np.prod((365 - np.arange(n)) / 365)` es la probabilidad de que todos cumplan en días distintos.

</details>

<details>
<summary>Pista 2</summary>

(c) Que **nadie** de $n$ personas cumpla tu día: cada una evita tu día con probabilidad $\frac{364}{365}$, de forma independiente.

</details>

<details>
<summary>Solución completa</summary>

(a) $1-\frac{365\cdot364\cdots(365-n+1)}{365^n}$. (b) $n=23$ (probabilidad $0.507$); con $n=50$, $0.970$. (c) $1-\left(\frac{364}{365}\right)^n>\frac12$ pide
$n>\frac{\ln2}{-\ln(364/365)}\approx252.7$, así que $253$ personas. En (b) sirve cualquier pareja de las $\binom n2$; en (c) solo las $n$ parejas que te
incluyen. Curiosamente, $253=\binom{23}2$.

</details>

**6 ★★.** Con la tabla de monitorías de la U03 (sección 5), tomada como modelo para escoger un estudiante al azar, calcula $P(\text{aprobó})$,
$P(\text{aprobó}\mid\text{fue})$, $P(\text{fue}\mid\text{aprobó})$ y $P(\text{fue}\cap\text{aprobó})$. ¿Son independientes "fue" y "aprobó"?

<details>
<summary>Pista 1</summary>

Cada probabilidad condicional es una celda dividida por el total de su fila o de su columna. Para la independencia, compara $P(\text{aprobó}\mid\text{fue})$
con $P(\text{aprobó})$.

</details>

<details>
<summary>Solución completa</summary>

$P(\text{aprobó})=\frac{126}{200}=0.63$; $P(\text{aprobó}\mid\text{fue})=\frac{54}{70}=0.77$; $P(\text{fue}\mid\text{aprobó})=\frac{54}{126}=0.43$;
$P(\text{fue}\cap\text{aprobó})=\frac{54}{200}=0.27$. No son independientes: $0.77\ne0.63$ (o bien, $0.35\cdot0.63=0.22\ne0.27$). Que la diferencia no sea
azar es la prueba $\chi^2$ de la U09; que no sea causa, la sección 4 de la U03.

</details>

**7 ★★.** Cada componente funciona con probabilidad $0.9$, de forma independiente. Calcula la probabilidad de que funcione el circuito: (a) dos en serie;
(b) dos en paralelo; (c) un componente $A$ en serie con un par $B$, $C$ que está en paralelo. (d) Si puedes agregar un componente más, ¿dónde lo pones en (c)?

<details>
<summary>Pista 1</summary>

Serie: "funcionan todos", producto. Paralelo: "funciona al menos uno", $1-P(\text{fallan todos})$. En (c), calcula primero el par en paralelo como si
fuera un solo componente.

</details>

<details>
<summary>Solución completa</summary>

(a) $0.81$. (b) $1-0.01=0.99$. (c) $0.9\cdot0.99=0.891$. (d) En paralelo con $A$, que es el punto débil: el circuito pasa a ser dos pares en paralelo en
serie, $0.99\cdot0.99=0.980$. Agregarlo al par $B$, $C$ solo da $0.9\cdot0.999=0.899$.

</details>

**8 ★★.** Una prueba para una condición rara (la tiene $1$ de cada $1000$ personas) detecta el $99\,\%$ de los casos y da falso positivo en el $1\,\%$ de
las personas sanas. (a) Si alguien sale positivo, ¿qué probabilidad hay de que tenga la condición? (b) Explícalo con $100\,000$ personas imaginarias.
(c) Si sale positivo dos veces, con pruebas independientes, ¿cuánto vale ahora?

<details>
<summary>Pista 1</summary>

Es el ejemplo del detector con otros números: $P(C)=0.001$, $P(+\mid C)=0.99$, $P(+\mid C^c)=0.01$.

</details>

<details>
<summary>Pista 2</summary>

(b) De $100\,000$ personas, ¿cuántas tienen la condición y salen positivas? ¿Cuántas sanas salen positivas? (c) Usa el resultado de (a) como nueva
probabilidad a priori.

</details>

<details>
<summary>Solución completa</summary>

(a) $P(C\mid+)=\frac{0.001\cdot0.99}{0.001\cdot0.99+0.999\cdot0.01}=\frac{0.00099}{0.01098}=0.090$. (b) $100$ tienen la condición y $99$ salen positivas;
$99\,900$ están sanas y $999$ salen positivas. De $1098$ positivos, solo $99$ tienen la condición: $9\,\%$. (c) Con $P(C)=0.090$:
$\frac{0.090\cdot0.99}{0.090\cdot0.99+0.910\cdot0.01}=\frac{0.0891}{0.0982}=0.91$.

</details>

**9 ★★.** (a) Demuestra que si $A$ y $B$ son excluyentes, con $P(A)>0$ y $P(B)>0$, entonces no son independientes. (b) Da un ejemplo con un dado de dos
eventos independientes que no sean excluyentes.

<details>
<summary>Pista 1</summary>

(a) Si son excluyentes, ¿cuánto vale $P(A\cap B)$? ¿Y $P(A)P(B)$? (b) Prueba con $A=\{2,4,6\}$ y un $B$ de dos elementos.

</details>

<details>
<summary>Solución completa</summary>

(a) $P(A\cap B)=P(\varnothing)=0$, pero $P(A)P(B)>0$; el producto no se cumple. (b) $A=\{2,4,6\}$ ("par") y $B=\{1,2\}$: $P(A)=\frac12$, $P(B)=\frac13$ y
$P(A\cap B)=P(\{2\})=\frac16=\frac12\cdot\frac13$. Son independientes y tienen en común el $2$.

</details>

**10 ★★★.** **El problema de Monty Hall.** En un concurso hay tres puertas; detrás de una hay un carro y detrás de las otras, cabras. Escoges una
puerta. El presentador, que sabe dónde está el carro, abre **siempre** una de las otras dos que tenga cabra (si tiene dos para escoger, escoge al azar)
y te ofrece cambiar. (a) ¿Te conviene cambiar? Calcula la probabilidad de ganar si cambias. (b) Comprueba con una simulación de $10\,000$ juegos.
(c) ¿Qué cambia si el presentador no sabe dónde está el carro y abre una puerta al azar, que resulta tener cabra?

<details>
<summary>Pista 1</summary>

Sin pérdida de generalidad escogiste la puerta $1$. Parte según dónde está el carro: puertas $1$, $2$ o $3$, cada una con probabilidad $\frac13$. ¿En
cuáles casos ganas cambiando?

</details>

<details>
<summary>Pista 2</summary>

Si el carro está detrás de tu puerta, cambiar pierde. Si está detrás de cualquiera de las otras dos, el presentador está **obligado** a abrir la otra,
y cambiar gana. (c) Ahora hay que condicionar en que la puerta abierta al azar tuvo cabra; usa Bayes con los tres casos.

</details>

<details>
<summary>Solución completa</summary>

(a) Cambiar gana exactamente cuando tu primera elección era cabra: $P=\frac23$. Quedarse gana con $\frac13$. Conviene cambiar. (b) Una simulación:

```python
rng = np.random.default_rng(0)
carro = rng.integers(0, 3, 10_000)
eleccion = np.zeros(10_000, dtype=int)
print("gana si cambia:", np.mean(carro != eleccion))   # ≈ 0.667
```

(c) Si abre al azar una de las otras dos: con el carro en tu puerta ($\frac13$), la puerta abierta tiene cabra con probabilidad $1$; con el carro en una de
las otras ($\frac23$), con probabilidad $\frac12$. Dado que salió cabra, $P(\text{carro en la tuya})=\frac{\frac13\cdot1}{\frac13+\frac23\cdot\frac12}=\frac12$.
Cambiar ya no ayuda. Lo que hacía la diferencia era la **información** del presentador.

</details>

**11 ★★★.** En el laboratorio, el $60\,\%$ de los multímetros son de la marca $A$ y el $40\,\%$ de la $B$ (datos inventados). El $2\,\%$ de los de $A$ y el
$5\,\%$ de los de $B$ están descalibrados. (a) Escoges uno al azar: ¿probabilidad de que esté descalibrado? (b) Resulta descalibrado: ¿probabilidad de que
sea de la marca $A$? (c) Si tomas dos al azar, con reemplazo, ¿probabilidad de que al menos uno esté descalibrado?

<details>
<summary>Pista 1</summary>

(a) Probabilidad total con la partición $\{A,B\}$. (b) Bayes. (c) "Al menos uno" es $1-P(\text{ninguno})$, y con reemplazo los dos son independientes.

</details>

<details>
<summary>Solución completa</summary>

(a) $0.6\cdot0.02+0.4\cdot0.05=0.012+0.020=0.032$. (b) $\frac{0.012}{0.032}=0.375$: aunque $A$ es mayoría, es minoría entre los descalibrados.
(c) $1-0.968^2=0.063$.

</details>

## Errores comunes

- **Contar con un $\Omega$ cuyos resultados no son igual de probables** (las sumas de dos dados, el número de caras).
- **Confundir $P(A\mid B)$ con $P(B\mid A)$.** El valor de una prueba positiva es $P(\text{condición}\mid+)$, no $P(+\mid\text{condición})$.
- **Ignorar la probabilidad a priori** (la tasa base) al usar Bayes.
- **Creer que excluyentes es lo mismo que independientes.** Son casi lo contrario.
- **Sumar probabilidades de eventos que no son excluyentes** sin restar la intersección.
- **Multiplicar probabilidades sin que haya independencia.** Sacar sin reemplazo cambia la caja.
- **Calcular "al menos uno" sumando casos** cuando el complemento lo hace en un renglón.

## Quiz

```{quiz} U04 · Probabilidad y Bayes
? Si $P(A)=0.3$, $P(B)=0.5$ y $A$ y $B$ son excluyentes, ¿cuánto vale $P(A\cup B)$?
= 0.8
> Excluyentes: $P(A\cap B)=0$, así que se suman.

? Con los mismos $P(A)=0.3$ y $P(B)=0.5$, pero ahora independientes, ¿cuánto vale $P(A\cup B)$?
= 0.65
> $0.3+0.5-0.3\cdot0.5=0.65$.

? ¿De cuántas maneras se puede escoger un comité de $3$ entre $8$ personas?
= 56
> No importa el orden: $\binom83=56$.

? Se lanza una moneda $5$ veces. ¿Probabilidad de al menos una cara? (cuatro decimales)
= 31/32 ~ 0.1%
> $1-\left(\frac12\right)^5=\frac{31}{32}=0.9688$.

? $P(A\cap B)=0.12$ y $P(B)=0.4$. ¿Cuánto vale $P(A\mid B)$?
= 0.3
> $\frac{0.12}{0.4}=0.3$.

? Una prueba muy buena (pocos falsos positivos) para algo muy raro da positivo. Lo más probable es que:
- [x] aun así sea un falso positivo
- [ ] sea un verdadero positivo, porque la prueba es buena :: Esa es la falacia de la tasa base; mira el ejemplo del detector.
- [ ] la probabilidad sea exactamente $\frac12$ :: Depende de los números; no hay una regla así.
> Cuando lo buscado es muy raro, los pocos falsos positivos de una población enorme superan a los verdaderos.
```

## Tarjetas de repaso

<details>
<summary>🃏 Axiomas</summary>

$P(A)\ge0$; $P(\Omega)=1$; para excluyentes, $P(\cup A_i)=\sum P(A_i)$. Consecuencias: $P(A^c)=1-P(A)$, $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. "Al menos uno"
$=1-P(\text{ninguno})$.

</details>

<details>
<summary>🃏 Conteo</summary>

Equiprobable: favorables sobre posibles. En orden sin repetir: $\frac{n!}{(n-k)!}$. Sin orden: $\binom nk$. Con repetición y orden: $n^k$. Pregunta
clave: ¿importa el orden?

</details>

<details>
<summary>🃏 Condicional</summary>

$P(A\mid B)=\frac{P(A\cap B)}{P(B)}$: achicar $\Omega$ a $B$. Multiplicación: $P(A\cap B)=P(B)P(A\mid B)$. Árbol: producto por camino. $P(A\mid B)\ne P(B\mid A)$.

</details>

<details>
<summary>🃏 Independencia</summary>

$P(A\cap B)=P(A)P(B)$, o $P(A\mid B)=P(A)$. Excluyentes con probabilidad positiva nunca son independientes. Serie: producto; paralelo: $1-\prod P(\text{falla})$.

</details>

<details>
<summary>🃏 Probabilidad total y Bayes</summary>

$P(A)=\sum P(B_j)P(A\mid B_j)$. $P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{\sum_iP(B_i)P(A\mid B_i)}$. A priori pequeña: la mayoría de los positivos son falsos. La
a posteriori de un paso es la a priori del siguiente.

</details>

## Para leer más

- **Ross**, *A First Course in Probability*: es el libro de esta unidad. El capítulo de análisis combinatorio (conteo, combinaciones, el teorema del
  binomio), el de axiomas de la probabilidad (con el problema del cumpleaños y muchos de urnas y cartas) y el de probabilidad condicional e independencia
  (Bayes con el ejemplo de una prueba de laboratorio con falsos positivos, y los sistemas en serie y en paralelo). Sus ejercicios son excelentes y van de fáciles a muy difíciles.
- **DeGroot**, *Probability and Statistics*: los capítulos de introducción a la probabilidad y de probabilidad condicional, con el teorema de Bayes visto
  como actualización de creencias, que DeGroot retoma en la parte de inferencia bayesiana. Tienes su manual de soluciones.
- La documentación de NumPy, `numpy.random.Generator.integers` y `choice` (para simular experimentos como el de Monty Hall), y `math.comb` y `math.perm`
  de la biblioteca estándar de Python.
