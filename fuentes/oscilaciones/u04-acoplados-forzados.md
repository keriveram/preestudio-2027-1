# U04 · Dos osciladores amortiguados y forzados

**Tiempo estimado:** 2 h · **Prerrequisitos:** [U02](u02-forzado-resonancia.ipynb) (un oscilador forzado) y [U03](u03-acoplados-modos.ipynb) (modos
normales y método matricial).
**Al terminar podrás:** escribir la respuesta forzada de dos osciladores acoplados como suma de las respuestas de sus modos, resolverla también como un
sistema lineal complejo, reconocer la antirresonancia y los dos picos de absorción, y diseñar un absorbedor dinámico de vibraciones.

## La idea · Esencial

En la U03 vimos que dos osciladores acoplados son, en el fondo, **dos osciladores independientes**: sus modos. Si ahora se empuja una de las masas con
una fuerza periódica, cada modo responde como el oscilador forzado de la U02, con su propia frecuencia de resonancia. Resultado: el sistema tiene
**dos picos de resonancia**, uno en cada frecuencia normal. Entre los dos aparece algo nuevo: una frecuencia en la que la masa empujada **no se mueve**
(la antirresonancia), porque los dos modos se cancelan justo en ella. Esa cancelación es el principio de los absorbedores de vibraciones de
edificios y máquinas.

## 1. Fricción y fuerza en coordenadas normales · Esencial

Con fricción viscosa y una fuerza externa, el sistema de la U03 queda

$$
M\ddot{\mathbf x}+B\dot{\mathbf x}+K\mathbf x=\mathbf F(t).
$$

Si cada masa siente la misma fricción por unidad de masa ($B=\gamma M$, "amortiguamiento proporcional"), las coordenadas normales siguen separando el
problema. En el sistema simétrico ($k$-$\kappa$-$k$, masas $m$), con la fuerza $F_0\cos\omega t$ **solo sobre la masa 1**, la suma y la resta de las ecuaciones dan

$$
\ddot q_1+\gamma\dot q_1+\omega_1^2q_1=\frac{F_0}{2m}\cos\omega t,\qquad\ddot q_2+\gamma\dot q_2+\omega_2^2q_2=\frac{F_0}{2m}\cos\omega t,
$$

con $q_{1,2}=\frac{x_1\pm x_2}{2}$. Cada modo es un oscilador forzado de la U02, empujado por la **proyección** de la fuerza sobre él (aquí la mitad de $F_0$ para cada
uno, porque $(1,0)=\frac12(1,1)+\frac12(1,-1)$). En estado estacionario, con $p_n(i\omega)=\omega_n^2-\omega^2+i\gamma\omega$:

$$
\tilde x_1=\frac{F_0}{2m}\left(\frac{1}{p_1(i\omega)}+\frac{1}{p_2(i\omega)}\right),\qquad\tilde x_2=\frac{F_0}{2m}\left(\frac{1}{p_1(i\omega)}-\frac{1}{p_2(i\omega)}\right).
$$

**Dos picos.** Cerca de $\omega_1$ manda el primer término y las dos masas se mueven en fase; cerca de $\omega_2$ manda el segundo y se mueven en oposición.

**La antirresonancia.** Sin fricción, $\tilde x_1=\frac{F_0}{2m}\left(\frac{1}{\omega_1^2-\omega^2}+\frac{1}{\omega_2^2-\omega^2}\right)$ se anula cuando los dos términos se cancelan, en

$$
\omega_{\text{ar}}^2=\frac{\omega_1^2+\omega_2^2}{2}=\frac{k+\kappa}{m}.
$$

Ahí la masa empujada se queda **quieta** y solo se mueve la otra. Lo curioso es el valor: $\frac{k+\kappa}m$ es la frecuencia natural de la masa 2 sola, con la masa 1
fija. La masa 2 oscila en su propia resonancia y empuja a la masa 1 con una fuerza que cancela exactamente a $F_0$.

## 2. El método matricial para la respuesta forzada · Esencial

Sin usar modos: con $\mathbf x=\operatorname{Re}(\tilde{\mathbf X}e^{i\omega t})$, la ecuación se vuelve un **sistema lineal complejo**

$$
\left(K-\omega^2M+i\omega B\right)\tilde{\mathbf X}=\tilde{\mathbf F}.
$$

Para el sistema simétrico sin fricción, con la regla de Cramer:

$$
\tilde X_1=\frac{F_0\,(k+\kappa-m\omega^2)}{\det},\qquad\tilde X_2=\frac{F_0\,\kappa}{\det},\qquad\det=(k+\kappa-m\omega^2)^2-\kappa^2=m^2(\omega_1^2-\omega^2)(\omega_2^2-\omega^2).
$$

El determinante se anula en las frecuencias normales (los picos) y el numerador de $\tilde X_1$ en $\omega_{\text{ar}}$ (el cero). En el computador basta `np.linalg.solve` con
números complejos, para cualquier número de masas y cualquier fricción, incluso cuando $B$ no es proporcional a $M$ y los modos ya no separan el problema.

```{code-cell}
m, k, kap, b, F0 = 1.0, 1.0, 0.2, 0.01, 1.0
K = np.array([[k + kap, -kap], [-kap, k + kap]]); M = m * np.eye(2); B = b * np.eye(2)
F = np.array([F0, 0.0])
for w in [0.9, 1.0, np.sqrt(1.2), np.sqrt(1.4), 1.6]:
    X = np.linalg.solve(K - w**2 * M + 1j * w * B, F)
    print(f"ω = {w:.3f}:  |X₁| = {abs(X[0]):7.3f},  |X₂| = {abs(X[1]):7.3f},  fase de X₁ = {np.degrees(np.angle(X[0])):7.1f}°")
```

Con $\omega_1=1$ y $\omega_2=\sqrt{1.4}=1.18$ rad/s: picos grandes en las frecuencias normales, y en $\omega=\sqrt{1.2}=1.095$ la masa 1 casi no se mueve (no es cero exacto por la
fricción).

> **Conexión con Álgebra Lineal.** La respuesta forzada es la solución de $A\tilde{\mathbf X}=\tilde{\mathbf F}$ con $A=K-\omega^2M+i\omega B$: un sistema lineal, ahora con
> números complejos. Los picos son las $\omega$ donde $A$ se vuelve (casi) singular, y la antirresonancia es un cero del cofactor que aparece en la regla de
> Cramer. **Diagonalizar** con los vectores propios (cambiar a coordenadas normales) convierte ese sistema acoplado en dos ecuaciones de un solo
> oscilador: es la misma cuenta hecha en una base mejor.

## 3. Potencia absorbida: dos picos · Esencial

La fuerza actúa sobre la masa 1, así que la potencia media que entrega es $\langle P\rangle=\frac12\operatorname{Re}(\tilde F\,\overline{\tilde v_1})$ con $\tilde v_1=i\omega\tilde x_1$. Haciendo la cuenta
(ejercicio 6) sale la **suma de dos lorentzianas**, una por modo:

$$
\langle P\rangle=\frac{F_0^2}{4m}\left(\frac{\gamma\omega^2}{(\omega_1^2-\omega^2)^2+\gamma^2\omega^2}+\frac{\gamma\omega^2}{(\omega_2^2-\omega^2)^2+\gamma^2\omega^2}\right).
$$

Cada modo absorbe energía cerca de su frecuencia y casi nada lejos de ella. Si $\Delta\omega=\omega_2-\omega_1$ es mayor que el ancho $\gamma$ de cada pico, se ven dos picos
separados; si es menor, se funden en uno solo. Así funciona la **espectroscopía**: una molécula absorbe luz infrarroja en las frecuencias de sus
modos normales de vibración, y el espectro de absorción es la lista de esos modos.

## Simulación: los dos picos

Sistema simétrico con $m=1$ kg, $k=1$ N/m ($\omega_1=1$ rad/s), acople $\kappa$ y fricción $\gamma=\omega_1/Q$ en cada masa; la fuerza actúa sobre la masa 1. A la
izquierda, las amplitudes de las dos masas (escala logarítmica, para ver la antirresonancia); al centro, la potencia absorbida; a la derecha, el
movimiento estacionario a la frecuencia escogida (punto rojo).

```{code-cell}
:tags: [hide-input]
def dibujar_dos_picos(acople=0.2, Q=30.0, razon=1.0):
    m, k, kap = 1.0, 1.0, acople; g = 1.0 / Q
    w1, w2 = 1.0, np.sqrt(1 + 2 * kap); war = np.sqrt(1 + kap)
    w = np.linspace(0.5, 2.0, 3000)
    p1 = w1**2 - w**2 + 1j * g * w; p2 = w2**2 - w**2 + 1j * g * w
    X1 = 0.5 * (1 / p1 + 1 / p2); X2 = 0.5 * (1 / p1 - 1 / p2)
    P = 0.25 * g * w**2 * (1 / abs(p1)**2 + 1 / abs(p2)**2)
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(14.5, 4.3), gridspec_kw={"width_ratios": [1.1, 1.1, 1]})
    a1.semilogy(w, abs(X1), "C0", lw=2, label="|X₁| (masa empujada)"); a1.semilogy(w, abs(X2), "C3", lw=2, label="|X₂|")
    for x, n in [(w1, "ω₁"), (w2, "ω₂")]:
        a1.axvline(x, color="0.5", ls=":"); a2.axvline(x, color="0.5", ls=":")
    a1.axvline(war, color="C2", ls="--", lw=1, label=f"antirresonancia {war:.3f}")
    a1.set_ylim(1e-2, 1.5 * max(abs(X1).max(), abs(X2).max())); a1.set_xlabel("ω (rad/s)"); a1.set_ylabel("amplitud / (F₀/k)")
    a1.legend(fontsize=8, loc="lower left"); a1.set_title(f"κ/k = {kap:.2f}, Q = {Q:.0f}: ω₂ = {w2:.3f} rad/s", fontsize=10)
    a2.plot(w, P / P.max(), "k", lw=2); a2.set_xlabel("ω (rad/s)"); a2.set_ylabel("⟨P⟩ / máximo")
    wr = razon * w1; pr1 = w1**2 - wr**2 + 1j * g * wr; pr2 = w2**2 - wr**2 + 1j * g * wr
    Pr = 0.25 * g * wr**2 * (1 / abs(pr1)**2 + 1 / abs(pr2)**2)
    a2.plot(wr, Pr / P.max(), "o", color="C3", ms=8); a1.axvline(wr, color="C3", lw=1)
    a2.set_title("potencia absorbida: una lorentziana por modo", fontsize=10)
    Y1 = 0.5 * (1 / pr1 + 1 / pr2); Y2 = 0.5 * (1 / pr1 - 1 / pr2)
    t = np.linspace(0, 3 * 2 * np.pi / wr, 600)
    a3.plot(t, np.cos(wr * t) * max(abs(Y1), abs(Y2)), color="0.75", lw=1.5, label="fuerza (escalada)")
    a3.plot(t, (Y1 * np.exp(1j * wr * t)).real, "C0", lw=2, label="x₁"); a3.plot(t, (Y2 * np.exp(1j * wr * t)).real, "C3", lw=2, label="x₂")
    a3.set_xlabel("t (s)"); a3.set_ylabel("x / (F₀/k)"); a3.legend(fontsize=8, loc="upper right", ncol=3)
    a3.set_ylim(-1.3 * max(abs(Y1), abs(Y2)), 1.6 * max(abs(Y1), abs(Y2)))
    a3.set_title(f"ω = {wr:.3f}: |X₁| = {abs(Y1):.2f}, |X₂| = {abs(Y2):.2f}", fontsize=10)
    plt.tight_layout(); plt.show()

dibujar_dos_picos()
```

```{code-cell}
:tags: [interactivo]
interact(dibujar_dos_picos, acople=FloatSlider(min=0.01, max=0.6, step=0.01, value=0.2, description="κ/k"),
         Q=FloatSlider(min=2, max=100, step=1, value=30, description="Q"),
         razon=FloatSlider(min=0.5, max=2.0, step=0.005, value=1.0, description="ω (rad/s)"));
```

**Para explorar:**

1. Pon $\omega$ en la antirresonancia ($1.095$ con $\kappa/k=0.2$): la masa 1 casi no se mueve, y la 2 va en oposición a la fuerza.
2. En $\omega=\omega_1$ las masas van en fase; en $\omega=\omega_2$, en oposición: cada pico es un modo.
3. Con $\kappa/k=0.02$ y $Q=10$ los dos picos se funden: su separación ($\approx0.02$ rad/s) es menor que el ancho ($\gamma=0.1$). Sube $Q$ a $100$ y se separan.

## 4. El absorbedor dinámico de vibraciones · Para profundizar

Una máquina de masa $M$ sobre soportes de rigidez $K$ funciona a una frecuencia $\omega$ que coincide (por mala suerte o por diseño) con su resonancia $\sqrt{K/M}$:
vibra muchísimo. La solución clásica es **colgarle** un oscilador pequeño, masa $m_a$ y resorte $k_a$, sintonizado para que $k_a/m_a=\omega^2$. Las ecuaciones de amplitud
son

$$
(K+k_a-M\omega^2)X_1-k_aX_2=F_0,\qquad-k_aX_1+(k_a-m_a\omega^2)X_2=0 .
$$

Con $k_a=m_a\omega^2$ la segunda da $X_1=0$: **la máquina no se mueve**, y la primera da $X_2=-F_0/k_a$: el absorbedor oscila en oposición a la fuerza y la cancela con su
resorte. Es la antirresonancia de la sección 1, usada a propósito. El precio: el sistema ahora tiene **dos** resonancias, una a cada lado de $\omega$ (ejercicio 5),
así que el absorbedor solo sirve si la frecuencia de trabajo no cambia mucho. Los rascacielos altos usan versiones enormes (amortiguadores de masa
sintonizada de cientos de toneladas, con fricción añadida para ensanchar la zona útil), y las líneas de alta tensión, unos pesos pequeños cerca de las
torres que cumplen el mismo papel contra la vibración del viento.

```{code-cell}
:tags: [hide-input]
mu, za = 0.05, 0.002                      # m_a/M y una fricción pequeña en el absorbedor
r = np.linspace(0.6, 1.4, 4000)           # ω/ω₀, con ω₀ = √(K/M) = √(k_a/m_a)
sin_abs = 1 / np.abs(1 - r**2 + 1j * 0.02 * r)
den = (1 + mu - r**2 + 1j * 0.02 * r) * (1 - r**2 + 2j * za * r) - mu   # misma fricción en la máquina
con_abs = np.abs((1 - r**2 + 2j * za * r) / den)
fig, ax = plt.subplots(figsize=(9.5, 4.2))
ax.semilogy(r, sin_abs, "C7", lw=2, label="máquina sola")
ax.semilogy(r, con_abs, "C3", lw=2, label=f"con absorbedor (m_a/M = {mu})")
ax.axvline(1, color="0.5", ls=":")
ax.set_xlabel("ω / ω₀"); ax.set_ylabel("|X₁| / (F₀/K)"); ax.set_ylim(1e-2, 1e3)
ax.set_title("el absorbedor cambia el pico en ω₀ por un cero, con dos picos nuevos a los lados", fontsize=10)
ax.legend(fontsize=9); plt.tight_layout(); plt.show()
```

## Ejercicios

**1 ★.** En el sistema simétrico, $\omega_1=1$ rad/s y $\omega_2=1.2$ rad/s. Si se empuja la masa 1, ¿en qué frecuencia se queda quieta?

<details>
<summary>Solución completa</summary>

$\omega_{\text{ar}}=\sqrt{\frac{1+1.44}{2}}=1.105$ rad/s.

</details>

**2 ★★.** El mismo sistema, sin fricción, se empuja en la masa 1 con $\omega=0.5$ rad/s. Halla $X_1$ y $X_2$ en unidades de $F_0/m$. ¿Van en fase?

<details>
<summary>Solución completa</summary>

$X_1=\frac12\left(\frac{1}{0.75}+\frac{1}{1.19}\right)=1.087$ y $X_2=\frac12\left(\frac{1}{0.75}-\frac{1}{1.19}\right)=0.247$ (en $F_0/m$). Las dos positivas: en fase con la fuerza y entre sí. A baja
frecuencia la masa empujada se mueve más y arrastra a la otra.

</details>

**3 ★★ · opcional** *(repite la sección 2).* Comprueba que las fórmulas de Cramer y las de los modos dan el mismo $\tilde X_2$.

<details>
<summary>Pista 1</summary>

$\frac{1}{\omega_1^2-\omega^2}-\frac{1}{\omega_2^2-\omega^2}=\frac{\omega_2^2-\omega_1^2}{(\omega_1^2-\omega^2)(\omega_2^2-\omega^2)}$ y $\omega_2^2-\omega_1^2=2\kappa/m$.

</details>

<details>
<summary>Solución completa</summary>

$\frac{F_0}{2m}\cdot\frac{2\kappa/m}{(\omega_1^2-\omega^2)(\omega_2^2-\omega^2)}=\frac{F_0\kappa}{m^2(\omega_1^2-\omega^2)(\omega_2^2-\omega^2)}=\frac{F_0\kappa}{\det}$ ✓.

</details>

**4 ★★ (tipo tarea).** Un motor de $100$ kg gira a $1500$ rpm sobre soportes con $K=2.47\times10^6$ N/m, y le transmite una fuerza de $500$ N de amplitud. (a) Muestra
que está en resonancia. (b) Diseña un absorbedor de $5$ kg: ¿qué $k_a$ necesita y cuánto oscilará?

<details>
<summary>Solución completa</summary>

(a) $\omega=1500\cdot\frac{2\pi}{60}=157.1$ rad/s y $\sqrt{K/M}=157.2$ rad/s. (b) $k_a=m_a\omega^2=5(157.1)^2=1.23\times10^5$ N/m; amplitud $F_0/k_a=4.1$ mm, en oposición a la fuerza.

</details>

**5 ★★★.** Con el absorbedor sintonizado ($k_a/m_a=K/M=\omega_0^2$) y $\mu=m_a/M$, muestra que las dos nuevas frecuencias de resonancia cumplen
$u^2-(2+\mu)u+1=0$ con $u=\omega^2/\omega_0^2$. Calcúlalas para $\mu=0.05$. ¿Qué pasa al encender el motor, que arranca desde $\omega=0$?

<details>
<summary>Pista 1</summary>

Iguala a cero el determinante del sistema, $(K+k_a-M\omega^2)(k_a-m_a\omega^2)-k_a^2$, divídelo por $Kk_a$ y usa $k_a/K=\mu$ (porque $k_a=m_a\omega_0^2$ y
$K=M\omega_0^2$).

</details>

<details>
<summary>Solución completa</summary>

Dividiendo por $Kk_a$: $(1+\mu-u)(1-u)-\mu=0$, que es $u^2-(2+\mu)u+1=0$. Con $\mu=0.05$: $u=\frac{2.05\pm0.45}{2}=1.25$ y $0.80$, es decir $\omega=1.118\,\omega_0$ y $0.894\,\omega_0$.
Al arrancar, el motor pasa por $0.894\,\omega_0$, una resonancia: debe cruzarla rápido. Cuanto mayor $\mu$, más separados quedan los picos.

</details>

**6 ★★★.** Deduce la fórmula de la potencia absorbida de la sección 3.

<details>
<summary>Pista 1</summary>

$\langle P\rangle=\frac12\operatorname{Re}(F_0\,\overline{i\omega\tilde x_1})=-\frac12F_0\,\omega\operatorname{Im}\tilde x_1$, y $\operatorname{Im}\frac{1}{p}=-\frac{\operatorname{Im}p}{|p|^2}=-\frac{\gamma\omega}{|p|^2}$.

</details>

<details>
<summary>Solución completa</summary>

$\operatorname{Im}\tilde x_1=\frac{F_0}{2m}\left(-\frac{\gamma\omega}{|p_1|^2}-\frac{\gamma\omega}{|p_2|^2}\right)$, así que $\langle P\rangle=\frac{F_0^2}{4m}\gamma\omega^2\left(\frac{1}{|p_1|^2}+\frac{1}{|p_2|^2}\right)$. Cada término es la potencia que absorbe un
oscilador de frecuencia $\omega_n$ con masa efectiva $\mathbf a_n^TM\mathbf a_n=2m$, empujado por la fuerza generalizada $\mathbf a_n\cdot\mathbf F=F_0$: cada modo recibe su parte de la
fuerza y la disipa a su ritmo.

</details>

**7 ★★ (cruce con E&M).** Dos circuitos RLC idénticos, con $f_0=100$ kHz y $Q=50$, se acoplan por inductancia mutua ([U09 de E&M](../em/u09-induccion.ipynb)), y el acople
separa las frecuencias normales en $\Delta f=1$ kHz. Si se excita uno de los circuitos y se mide la potencia que absorbe, ¿se ven uno o dos picos? ¿Y con
$\Delta f=5$ kHz?

<details>
<summary>Solución completa</summary>

Cada pico tiene un ancho $f_0/Q=2$ kHz. Con $\Delta f=1$ kHz, menor que el ancho, se ve un solo pico (más ancho). Con $\Delta f=5$ kHz, dos picos separados. Los
filtros de "doble sintonía" de los receptores de radio eligen el acople para que los dos picos queden justo juntos y den una banda pasante plana.

</details>

**8 ★★★ (para profundizar, en Python).** Tres masas iguales entre paredes (cuatro resortes $k$), con fricción $b=0.05$ en cada una, y la fuerza sobre la masa 1. Usa
`np.linalg.solve` para graficar $|X_3(\omega)|$ entre $0.5$ y $2$ rad/s. ¿Cuántos picos tiene?

<details>
<summary>Solución completa</summary>

```python
K = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]], dtype=float)
w = np.linspace(0.5, 2, 2000)
X3 = [abs(np.linalg.solve(K - wi**2 * np.eye(3) + 0.05j * wi * np.eye(3), [1, 0, 0])[2]) for wi in w]
plt.semilogy(w, X3); plt.xlabel("ω (rad/s)"); plt.ylabel("|X₃| (m)"); plt.show()
```

Tres picos, en $\omega=0.765$, $1.414$ y $1.848$ rad/s (las frecuencias de la U03, ejercicio 11). El modo del medio, $(1,0,-1)$, sí se excita desde la masa 1, aunque deja
quieta a la masa 2.

</details>

## Errores comunes

- **Esperar un solo pico.** Un sistema con $N$ grados de libertad tiene hasta $N$ picos de resonancia, uno por modo, salvo que la fuerza no "toque" algún modo
  (si se empuja justo en un nodo del modo, ese pico no aparece).
- **Creer que en la antirresonancia nada se mueve.** Solo la masa empujada queda quieta; la otra oscila con amplitud finita.
- **Usar las coordenadas normales con cualquier fricción.** Solo separan el problema si $B$ es proporcional a $M$ (o a $K$). En general, se resuelve el
  sistema complejo directamente.

## Quiz

```{quiz} U04 · Acoplados y forzados
? Sin fricción, la amplitud de un sistema de dos osciladores acoplados forzado se hace infinita en:
- [x] las dos frecuencias normales
- [ ] la frecuencia natural de cada masa sola :: Esas no son las frecuencias del sistema acoplado.
- [ ] la antirresonancia :: Ahí la masa empujada se queda quieta.
> El determinante $\det(K-\omega^2M)$ se anula en $\omega_1$ y $\omega_2$.

? En el sistema simétrico con $\omega_1=1$ rad/s y $\omega_2=\sqrt3$ rad/s, ¿a qué frecuencia (en rad/s) queda quieta la masa empujada?
= 1.414 ~ 1% | √2 ≈ 1.414
> $\omega_{\text{ar}}^2=\frac{1+3}{2}=2$.

? Un absorbedor dinámico deja quieta la máquina cuando:
- [x] $k_a/m_a=\omega^2$, la frecuencia de la fuerza
- [ ] $k_a=K$ :: Lo que importa es la frecuencia del absorbedor, no su rigidez sola.
- [ ] $m_a=M$ :: Se usa una masa pequeña.
> Sintonizado a la frecuencia de trabajo, el absorbedor cancela la fuerza con su resorte.

? Las coordenadas normales siguen desacoplando el problema con fricción si:
- [x] la fricción por unidad de masa es la misma para todas las masas ($B=\gamma M$)
- [ ] hay cualquier fricción viscosa :: En general no: se resuelve el sistema complejo.
- [ ] la fricción es seca :: La fricción seca ni siquiera es lineal.
> Con $B=\gamma M$, cada modo es un oscilador amortiguado independiente.

? Un absorbedor con $k_a=10^4$ N/m protege una máquina empujada con $F_0=100$ N. ¿Cuántos centímetros oscila el absorbedor?
= 1
> $X_2=F_0/k_a=0.01$ m.
```

## Tarjetas de repaso

<details>
<summary>Modos forzados</summary>

Cada modo es un oscilador forzado por la proyección de la fuerza. Fuerza en la masa 1 del sistema simétrico: $\tilde x_{1,2}=\frac{F_0}{2m}\left(\frac1{p_1}\pm\frac1{p_2}\right)$.

</details>

<details>
<summary>Matricial</summary>

$(K-\omega^2M+i\omega B)\tilde{\mathbf X}=\tilde{\mathbf F}$; picos donde el determinante es casi cero. Python: `np.linalg.solve` con complejos.

</details>

<details>
<summary>Antirresonancia</summary>

$\omega_{\text{ar}}^2=\frac{\omega_1^2+\omega_2^2}2=\frac{k+\kappa}m$: la masa empujada no se mueve; la otra oscila en su propia resonancia.

</details>

<details>
<summary>Dos picos</summary>

$\langle P\rangle$ = suma de lorentzianas, una por modo. Se separan si $\Delta\omega>\gamma$. Espectroscopía: los picos de absorción son los modos.

</details>

<details>
<summary>Absorbedor</summary>

$k_a/m_a=\omega^2$ → $X_1=0$, $X_2=-F_0/k_a$. Aparecen dos resonancias nuevas: $u^2-(2+\mu)u+1=0$.

</details>

## Para leer más

- **Apostol**, vol. 2: los sistemas lineales y la regla de Cramer (con determinantes), y la diagonalización de matrices simétricas.
- **Kleppner-Kolenkow**: el oscilador forzado amortiguado, en el capítulo del **oscilador armónico**; aquí se aplica modo por modo.
- **Alonso-Finn**, vol. 1: la sección de **osciladores acoplados** del capítulo de movimiento oscilatorio.
- Otras lecturas estándar: French, *Vibraciones y ondas*, la parte de osciladores acoplados forzados; Crawford, *Ondas*, el capítulo de sistemas
  con dos grados de libertad (incluye el forzamiento).
