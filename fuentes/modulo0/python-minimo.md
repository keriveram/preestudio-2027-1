# Python mínimo para estos cuadernos

**Objetivo (20 minutos):** poder *leer* y *modificar* las simulaciones del sitio. No hace falta
saber programar en serio: basta con tres herramientas.

| Librería | Para qué | Lo que vas a usar |
|---|---|---|
| `numpy` (`np`) | arreglos de números y funciones matemáticas | `np.linspace`, `np.sin`, `np.exp`, `np.sum`, `np.sqrt` |
| `matplotlib.pyplot` (`plt`) | gráficas | `plt.plot`, `plt.xlabel`, `plt.legend`, `plt.subplots` |
| `ipywidgets` | deslizadores | `interact(funcion, parametro=(min, max, paso))` |

**Cómo correr un cuaderno (modo interactivo del sitio).** Pulsa **▶ Abrir interactivo aquí**,
arriba de cada página: el cuaderno se abre en una pestaña nueva con Python corriendo en tu propio
navegador, sin instalar nada. La primera vez tarda uno o dos minutos en cargar (descarga Python y
las librerías); después es más rápido. Corre las celdas en orden con `Shift+Enter`, o todas con
*Run → Run All Cells*; la celda ⚙️ *Configuración* va primero. Tus cambios se guardan solo en tu
navegador. Alternativa: **Abrir en Colab** (si algo falla allí, *Entorno de ejecución → Reiniciar
y ejecutar todo*).

## 1. numpy: cuentas con muchos números a la vez

Un arreglo de numpy es una lista de números con la que se puede operar **como si fuera un solo
número**. Eso se llama *vectorizar*: no hacen falta ciclos `for`.

```{code-cell}
x = np.array([0.0, 1.0, 2.0, 3.0])
print("x       =", x)
print("x**2    =", x**2)        # cada elemento al cuadrado
print("2*x + 1 =", 2*x + 1)
print("suma    =", np.sum(x))
```

La función que más vas a ver es `np.linspace(a, b, n)`: `n` puntos igualmente espaciados entre
`a` y `b` (incluidos). Sirve para evaluar una función en muchos puntos y graficarla.

```{code-cell}
t = np.linspace(0, 2*np.pi, 9)     # 9 puntos entre 0 y 2π
print(t)
print(np.round(np.sin(t), 3))       # seno de cada punto, redondeado
```

Funciones útiles: `np.sin`, `np.cos`, `np.exp`, `np.log` (logaritmo natural), `np.sqrt`,
`np.abs`, `np.pi`, `np.sum`, `np.mean`, `np.max`, `np.cumsum` (sumas acumuladas) y `np.diff`
(diferencias entre vecinos).

**Ejemplo con física: caída libre.** Posición $y(t) = y_0 - \frac12 g t^2$ cada 0.1 s:

```{code-cell}
g, y0 = 9.8, 20.0
t = np.arange(0, 2.01, 0.25)       # de 0 a 2 s en pasos de 0.25 s (arange excluye el final)
y = y0 - 0.5*g*t**2
for ti, yi in zip(t, y):
    print(f"t = {ti:4.2f} s   y = {yi:6.2f} m")
```

## 2. matplotlib: graficar

El patrón básico es siempre el mismo: crear los datos, `plt.plot(x, y)`, poner etiquetas y
mostrar. **Todas las gráficas del sitio llevan números y etiquetas en los ejes**; tú también
deberías hacerlo así.

```{code-cell}
t = np.linspace(0, 10, 400)
x1 = np.cos(2*t)
x2 = np.exp(-0.3*t) * np.cos(2*t)

plt.plot(t, x1, label="sin amortiguamiento")
plt.plot(t, x2, label="amortiguado", lw=2)
plt.xlabel("tiempo t (s)")
plt.ylabel("posición x (m)")
plt.title("Dos osciladores")
plt.legend()
plt.show()
```

Varias gráficas lado a lado con `plt.subplots(filas, columnas)`; cada `ax` es un panel:

```{code-cell}
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.5))
x = np.linspace(-2, 2, 200)
ax1.plot(x, x**2)
ax1.set_xlabel("x"); ax1.set_ylabel("f(x) = x²"); ax1.set_title("Parábola")
ax2.plot(x, np.exp(x), color="C3")
ax2.set_xlabel("x"); ax2.set_ylabel("eˣ"); ax2.set_title("Exponencial")
plt.show()
```

Otras que aparecen: `ax.fill_between(x, y)` (sombrear un área), `ax.bar` (barras),
`ax.hist(datos, bins=20)` (histograma), `ax.scatter(x, y)` (puntos), `ax.axhline(0)` (línea
horizontal), `ax.set_aspect("equal")` (misma escala en los dos ejes).

## 3. ipywidgets: deslizadores

La idea: escribes una **función que dibuja** para unos parámetros, y `interact` la vuelve a
llamar cada vez que mueves un deslizador.

```{code-cell}
def dibujar_seno(A=1.0, w=1.0, fase=0.0):
    t = np.linspace(0, 10, 500)
    plt.plot(t, A*np.sin(w*t + fase))
    plt.ylim(-3, 3)
    plt.xlabel("t (s)"); plt.ylabel("x(t)")
    plt.title(f"x(t) = {A:.1f} sin({w:.1f} t + {fase:.1f})")
    plt.show()

dibujar_seno()    # en el sitio se ve esta figura fija
```

En el modo interactivo (botón **▶ Abrir interactivo aquí**), en Colab o en Jupyter, la celda
siguiente muestra los deslizadores (en la página estática no aparecen, porque no hay Python
corriendo detrás):

```{code-cell}
:tags: [interactivo]
interact(dibujar_seno, A=(0.1, 3.0, 0.1), w=(0.2, 5.0, 0.1), fase=(0.0, 6.3, 0.1));
```

Así se lee `interact`: `A=(0.1, 3.0, 0.1)` crea un deslizador para `A` desde 0.1 hasta 3.0 en
pasos de 0.1. Si escribes `IntSlider(...)` o `FloatSlider(...)` puedes controlar más detalles
(etiqueta, valor inicial). Si pones una lista, `modo=["seno", "coseno"]`, sale un menú.

## 4. Cómo modificar una simulación

Casi todas las simulaciones del sitio tienen esta forma:

```python
def dibujar(parametro1=valor, parametro2=valor):   # 1. parámetros con valor por defecto
    x = np.linspace(...)                           # 2. datos
    y = ...fórmula...                              # 3. la física o la matemática
    plt.plot(x, y); plt.xlabel(...); plt.show()    # 4. la gráfica

dibujar()                                          # figura fija
interact(dibujar, parametro1=(min, max, paso))     # deslizadores
```

Para experimentar, cambia **la fórmula del paso 3** o **el rango del deslizador**. Si algo se
rompe, vuelve a abrir el cuaderno desde el sitio: tu copia (en el navegador o en Colab) no afecta el original.

## Ejercicios

**Ejercicio 1 ★.** Grafica $f(x) = x^3 - 3x$ entre $-2.5$ y $2.5$ con etiquetas en los ejes.

<details>
<summary>Pista 1</summary>

Usa `x = np.linspace(-2.5, 2.5, 300)` y luego `y = x**3 - 3*x`.

</details>

<details>
<summary>Solución completa</summary>

```python
x = np.linspace(-2.5, 2.5, 300)
plt.plot(x, x**3 - 3*x)
plt.xlabel("x"); plt.ylabel("f(x)")
plt.axhline(0, color="k", lw=0.8)
plt.show()
```

</details>

**Ejercicio 2 ★★.** Agrega a `dibujar_seno` un parámetro `gamma` (amortiguamiento) para que
dibuje $A e^{-\gamma t}\sin(\omega t+\varphi)$, y un deslizador para `gamma` entre 0 y 1.

<details>
<summary>Pista 1</summary>

Agrega `gamma=0.0` a los parámetros de la función y multiplica por `np.exp(-gamma*t)`.

</details>

<details>
<summary>Pista 2</summary>

En el `interact`, agrega `gamma=(0.0, 1.0, 0.05)`.

</details>

<details>
<summary>Solución completa</summary>

```python
def dibujar_amortiguado(A=1.0, w=1.0, fase=0.0, gamma=0.2):
    t = np.linspace(0, 10, 500)
    plt.plot(t, A*np.exp(-gamma*t)*np.sin(w*t + fase))
    plt.ylim(-3, 3); plt.xlabel("t (s)"); plt.ylabel("x(t)")
    plt.show()

interact(dibujar_amortiguado, A=(0.1, 3, 0.1), w=(0.2, 5, 0.1),
         fase=(0, 6.3, 0.1), gamma=(0, 1, 0.05));
```

</details>

**Ejercicio 3 ★★.** Calcula con numpy la suma $\sum_{k=1}^{100} \frac{1}{k^2}$ y compárala con
$\pi^2/6$.

<details>
<summary>Pista 1</summary>

`k = np.arange(1, 101)` crea los enteros del 1 al 100. Luego `np.sum(1/k**2)`.

</details>

<details>
<summary>Solución completa</summary>

```python
k = np.arange(1, 101)
print(np.sum(1/k**2), np.pi**2/6)   # 1.6350 vs 1.6449: la serie converge despacio
```

</details>

## Errores comunes

- **Olvidar ejecutar la celda ⚙️ de configuración** → `NameError: name 'np' is not defined`.
- **Usar `^` para potencias.** En Python la potencia es `**`; `^` es otra cosa (XOR de bits).
- **Mezclar `math` y `numpy`.** `math.sin` no acepta arreglos; usa siempre `np.sin`.
- **`np.arange(0, 1, 0.1)` no incluye el 1.** Si necesitas el extremo, usa `np.linspace(0, 1, 11)`.

## Quiz

```{quiz} Python mínimo
? ¿Qué produce `np.linspace(0, 1, 5)`?
- [x] Los números 0, 0.25, 0.5, 0.75, 1.
- [ ] Los números 0, 0.2, 0.4, 0.6, 0.8. :: Ese sería `np.arange(0, 1, 0.2)`; `linspace` incluye el extremo final.
- [ ] Cinco números al azar entre 0 y 1.
> `linspace(a, b, n)` da `n` puntos igualmente espaciados, incluyendo `a` y `b`.

? Si `x = np.array([1, 2, 3])`, ¿cuánto vale `np.sum(x**2)`?
= 14
> $1+4+9=14$.

? En `interact(f, w=(0.5, 5.0, 0.5))`, ¿qué hace la tupla `(0.5, 5.0, 0.5)`?
- [x] Crea un deslizador para `w` de 0.5 a 5.0 en pasos de 0.5.
- [ ] Llama a `f` tres veces con esos tres valores.
- [ ] Fija `w = 0.5` y no crea deslizador.
> Es la forma corta de `FloatSlider(min=0.5, max=5.0, step=0.5)`.
```

## Tarjetas de repaso

<details>
<summary>🃏 ¿Cómo creo 200 puntos entre 0 y 10 para graficar?</summary>

`x = np.linspace(0, 10, 200)`

</details>

<details>
<summary>🃏 ¿Cuál es la potencia en Python?</summary>

`x**2`, nunca `x^2`.

</details>

<details>
<summary>🃏 Las cuatro líneas mínimas de una gráfica</summary>

`plt.plot(x, y)`, `plt.xlabel(...)`, `plt.ylabel(...)`, `plt.show()`.

</details>

<details>
<summary>🃏 ¿Cómo agrego un deslizador?</summary>

Escribo una función `dibujar(p=...)` y llamo `interact(dibujar, p=(min, max, paso))`.

</details>

<details>
<summary>🃏 ¿Qué hago si sale `NameError` (en el modo interactivo o en Colab)?</summary>

Ejecutar primero la celda ⚙️ de configuración (o *Reiniciar y ejecutar todo*).

</details>
