# Oscilaciones y Ondas

**Código 2016682 · 3 créditos.** Curso del Departamento de Física. Estas unidades siguen el temario de las notas
de clase *Oscilaciones y Ondas* de Alicia Guerrero de Mesa (Departamento de Física, UNAL Bogotá, 2005), del tipo de
Crawford (*Ondas*, Berkeley vol. 3) y French (*Vibraciones y ondas*), ajustado con el orden y el énfasis de un curso real
de la UNAL (2020): más peso a la energía, método matricial para los modos, la cuerda pulsada antes de Fourier, tubos y
membranas, reflexión e impedancia, y cierre con óptica ondulatoria (polarización e interferencia).

**De qué se trata.** Casi todo en la física, cerca del equilibrio, oscila: una masa en un resorte, un péndulo, un
circuito LC, los átomos de un cristal, el aire en una flauta. El curso empieza con **un** oscilador (libre,
amortiguado, forzado), pasa a **dos** acoplados y luego a **N**, y en el límite de infinitos osciladores llega a las
**ondas**: la ecuación de onda, Fourier, el sonido y la luz. La herramienta central son los **modos normales**, que son
exactamente los vectores propios de Álgebra Lineal.

**Antes de empezar: dos pre-módulos.** El curso usa desde la primera clase ecuaciones diferenciales de segundo orden
y números complejos, pero Ecuaciones Diferenciales es de 5.º semestre. Los pre-módulos [P1](p1-complejos-fasores.ipynb)
(complejos y fasores) y [P2](p2-edo-segundo-orden.ipynb) (EDO lineales de 2.º orden) traen lo indispensable. Las
**series de Fourier** se construyen desde cero en la [U08A](u08a-series-fourier.ipynb), arrancando con la cuerda pulsada,
porque no están en el temario de Cálculo Integral.

## Unidades

| Unidad | Tema | Tiempo | Cuándo |
|---|---|---|---|
| [Mini-diagnóstico](diagnostico.ipynb) | 11 preguntas de lo específico de esta materia, con veredicto | 15 min | — |
| [Antes de empezar](nivelacion.ipynb) | Nivelación: prerrequisitos, glosario, notación, primeras semanas | 2-3 h | Antes |
| [P1](p1-complejos-fasores.ipynb) | Pre-módulo: números complejos y fasores | 2 h | Antes |
| [P2](p2-edo-segundo-orden.ipynb) | Pre-módulo: EDO lineales de 2.º orden | 2.5 h | Antes |
| [U01](u01-osciladores-libres.ipynb) | Osciladores libres y amortiguados | 2.5 h | Antes |
| [U02](u02-forzado-resonancia.ipynb) | Oscilador forzado y resonancia | 2.5 h | Antes |
| [U03](u03-acoplados-modos.ipynb) | Dos osciladores acoplados: modos normales | 2.5 h | Antes |
| [U04](u04-acoplados-forzados.ipynb) | Dos osciladores amortiguados y forzados | 2 h | Más adelante |
| [U05](u05-n-osciladores.ipynb) | N osciladores acoplados | 2.5 h | Más adelante |
| [U06](u06-redes-forzadas.ipynb) | Redes forzadas: rango dispersivo y reactivo | 2 h | Más adelante |
| [U07](u07-limite-continuo.ipynb) | Límite continuo: ecuación de onda | 3 h | Más adelante |
| [U08A](u08a-series-fourier.ipynb) | Cuerda pulsada y series de Fourier desde cero | 3 h | Más adelante |
| [U08B](u08b-paquetes-incertidumbre.ipynb) | Transformada de Fourier, paquetes e incertidumbre | 2.5 h | Más adelante |
| [U09](u09-sonido.ipynb) | Cuerdas, tubos, membranas y sonido; reflexión e impedancia | 3.5 h | Más adelante |
| [U10](u10-ondas-em.ipynb) | Ondas electromagnéticas: polarización e interferencia (**después de Maxwell en E&M**) | 3.5 h | Más adelante |
| [Formulario](formulario.md) | Una página imprimible | — | — |
| [Evaluación final](evaluacion-final.md) | Tipo parcial en dos partes, con soluciones ocultas | 2 × 100 min | — |
| [Referencias](referencias.md) | Dónde leer cada tema | — | — |

**Antes:** antes de empezar el semestre (es el material del primer parcial) · **Más adelante:** durante el semestre, una semana antes de
verlo en clase.

## Cómo estudiar esta materia

- **Una sola ecuación, muchos disfraces.** $\ddot x+\gamma\dot x+\omega_0^2x=F(t)/m$ aparece con resortes, péndulos, circuitos y
  átomos. Cuando veas un sistema nuevo, lo primero es escribirlo en esa forma y leer $\omega_0$ y $\gamma$.
- **Sigue la energía.** El curso real calcula la energía (y su promedio en un período) en cada tipo de oscilador: es la
  forma más rápida de revisar un resultado y la que más preguntan.
- **Piensa en modos.** Un sistema acoplado complicado es una suma de osciladores simples independientes: los modos
  normales. Encontrarlos es un problema de valores propios.
- **Usa complejos sin miedo.** $e^{i\omega t}$ convierte derivadas en multiplicaciones y ecuaciones diferenciales en álgebra.
  Al final se toma la parte real.
- **Simula.** Casi todo en este curso se puede ver en una gráfica con deslizadores. Las simulaciones de cada unidad están
  hechas para eso.

## Conexiones con otras materias

- **Electricidad y Magnetismo:** los circuitos LC y RLC son el mismo oscilador amortiguado y forzado
  ([U10 de E&M](../em/u10-circuitos-rl-lc-rlc.ipynb) ↔ U01-U02); el RLC de la práctica 11 del laboratorio es la U02. Las ondas
  electromagnéticas salen de las ecuaciones de Maxwell ([U12 de E&M](../em/u12-maxwell.ipynb) ↔ U10).
- **Cálculo Integral:** las integrales de productos de senos y cosenos son la base de la ortogonalidad de Fourier (U08A);
  la serie de Taylor justifica $\sin\theta\approx\theta$ (U01); la integración numérica aparece en P2 y U08.
- **Álgebra Lineal (materia previa):** modos normales = vectores propios; el determinante secular es el polinomio
  característico (U03, U05).
