# Cálculo Integral en una Variable

**Código 2015556 · 4 créditos.** Curso de servicio del Departamento de Matemáticas. El temario
sigue la ficha de la asignatura (Facultad de Ingeniería, UNAL Bogotá); el orden exacto puede
variar con el profesor.

**De qué se trata.** Cálculo Diferencial preguntaba *¿qué tan rápido cambia algo?*. Cálculo
Integral pregunta lo inverso: *si sé qué tan rápido cambia, ¿cuánto se acumuló?* Con esa sola
idea se calculan áreas, volúmenes, trabajo, masa, centros de masa, probabilidades… y se llega a
las series, que permiten escribir funciones como "polinomios infinitos".

**Qué pesa más al comienzo del semestre.** El primer parcial suele ser la integral definida,
el teorema fundamental y las técnicas de integración (U1A-U2C). Por eso van primero en el plan
de vacaciones. Polares, paramétricas y series (U4-U5) llegan al final del semestre.

## Unidades

| Unidad | Tema | Tiempo | Prioridad |
|---|---|---|---|
| [Mini-diagnóstico](diagnostico.ipynb) | 11 preguntas de lo específico de esta materia, con veredicto | 15 min | — |
| [Antes de empezar](nivelacion.ipynb) | Nivelación: prerrequisitos, glosario, notación, primeras semanas | 2-4 h | 🟢 |
| [U1A](u1a-primitivas-riemann.ipynb) | Primitivas, sumatorias y sumas de Riemann | 2.5 h | 🟢 |
| [U1B](u1b-tfc-numerica.ipynb) | Integral definida, teorema fundamental, trapecio y Simpson | 3 h | 🟢 |
| [U2A](u2a-sustitucion-partes.ipynb) | Sustitución e integración por partes | 3 h | 🟢 |
| [U2B](u2b-trigonometricas.ipynb) | Integrales trigonométricas y sustitución trigonométrica | 3 h | 🟢 |
| [U2C](u2c-fracciones-impropias.ipynb) | Fracciones parciales, sustituciones especiales, impropias | 3 h | 🟢 |
| [U3A](u3a-areas-volumenes.ipynb) | Área entre curvas y volúmenes | 2.5 h | 🟢 |
| [U3B](u3b-arco-masa-trabajo-edo.ipynb) | Longitud de arco, superficies, centros de masa, trabajo, EDO | 3 h | 🟢 |
| [U4](u4-polares.ipynb) | Coordenadas polares | 2 h | 🟡 |
| [U4B](u4b-parametricas.ipynb) | Curvas paramétricas: tangentes, área, longitud, cicloide | 2 h | 🟡 |
| [U5A](u5a-sucesiones-series.ipynb) | Sucesiones y series: criterios de convergencia | 3 h | 🟡 |
| [U5B](u5b-potencias-taylor.ipynb) | Series alternantes, de potencias y de Taylor | 3.5 h | 🟡 |
| [Formulario](formulario.md) | Una página imprimible | — | — |
| [Evaluación final](evaluacion-final.md) | Tipo parcial, con soluciones ocultas | 2 h | — |
| [Referencias](referencias.md) | Dónde leer cada tema en tus libros | — | — |

🟢 = antes de empezar el semestre · 🟡 = si alcanza el tiempo (se ven al final del semestre).

## Conexiones con otras materias

- 🔗 **Oscilaciones y Ondas:** integrales de $\sin(mx)\sin(nx)$ (U2B) → series de Fourier;
  integración numérica (U1B); $\sin\theta\approx\theta$ por Taylor (U5B).
- 🔗 **Probabilidad:** densidades, esperanza y varianza son integrales; la exponencial y la
  normal usan integrales impropias (U2C).
- 🔗 **E&M:** el circuito RC es una EDO separable (U3B).
- 🔗 **Cálculo Vectorial:** integrales dobles en polares (U4); curvas parametrizadas e integrales
  de línea (U4B).
