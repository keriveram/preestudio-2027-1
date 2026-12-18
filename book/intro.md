# Preestudio 2027-1 · Física UNAL Bogotá

Material para adelantar en vacaciones las cinco materias del semestre 2027-1:
**Cálculo Integral**, **Cálculo Vectorial**, **Electricidad y Magnetismo**, **Oscilaciones y
Ondas** y **Probabilidad y Estadística**. La idea no es reemplazar las clases: es llegar el
primer día sabiendo de qué se trata cada tema, con la intuición armada y los prerrequisitos
frescos.

## Cómo usar el sitio

1. **Empieza por el [diagnóstico general](modulo0/diagnostico-general.ipynb)** (20 minutos). Al
   calificarlo te dice qué mini-repasos hacer antes de arrancar.
2. **Cada unidad** va de la idea física a la formalización. Lo marcado 🟢 **NÚCLEO** es lo
   mínimo para llegar bien a clase; lo 🔵 **PROFUNDIZACIÓN**, si te sobra tiempo.
3. **Ejercicios**: ★ fácil, ★★ medio, ★★★ difícil; ⏭️ indica que repite técnica y lo puedes
   saltar. Abre *Pista 1* antes que *Pista 2*, y la *Solución* solo al final.
4. **Simulaciones**: en la página ves la gráfica fija. Con el botón **▶ Abrir interactivo aquí**
   (arriba de cada unidad) el cuaderno corre en tu navegador, sin instalar nada: espera a que
   cargue (la primera vez tarda uno o dos minutos) y corre las celdas con `Shift+Enter` o
   *Run → Run All Cells*. **Abrir en Colab** queda como alternativa.
5. **Quiz y tarjetas**: el quiz del final se califica solo, aquí mismo. Vuelve a las 🃏
   tarjetas de repaso 2-3 días después.
6. Los recuadros 🔗 **Conexión** muestran dónde se toca una materia con otra.

## Mapa de conexiones

```{mermaid}
flowchart TD
    CD["Cálculo Diferencial ✔"]:::ya
    AL["Álgebra Lineal ✔"]:::ya
    MN["Mecánica Newtoniana ✔"]:::ya
    CI["Cálculo Integral"]
    CV["Cálculo Vectorial"]
    PE["Probabilidad y Estadística"]
    EM["Electricidad y Magnetismo"]
    OO["Oscilaciones y Ondas"]
    LAB["Laboratorios"]:::lab

    CD --> CI
    CI -->|"integrales múltiples"| CV
    CI -->|"densidades, impropias"| PE
    CV ==>|"div, rot, Gauss, Stokes"| EM
    MN --> EM
    CI -->|"Fourier, Taylor"| OO
    EM ==>|"LC, RLC, ondas EM"| OO
    AL -->|"modos normales"| OO
    MN --> OO
    PE -->|"ajustes, errores"| LAB

    classDef ya fill:#d1fae5,stroke:#059669,color:#064e3b
    classDef lab fill:#fef3c7,stroke:#d97706,color:#78350f
```

Las conexiones que más importan al empezar el semestre:

- **Vectorial ↔ E&M.** En Vectorial, Gauss y Stokes llegan al final del semestre, pero E&M los
  usa desde la semana 2. Por eso E&M trae un *kit justo a tiempo* (flujo, divergencia, integral
  de línea, rotacional) justo antes de la unidad que lo necesita.
- **E&M ↔ Oscilaciones.** Los circuitos LC y RLC son exactamente el oscilador amortiguado y
  forzado; al final, las ondas electromagnéticas salen de las ecuaciones de Maxwell.
- **Integral ↔ Oscilaciones.** Las integrales de productos de senos y cosenos son la base de las
  series de Fourier; Taylor justifica $\sin\theta\approx\theta$.
- **Álgebra Lineal ↔ Oscilaciones.** Los modos normales son vectores propios y el determinante
  secular es el polinomio característico.
- **Integral ↔ Probabilidad.** Densidades, esperanza y varianza son integrales; la normal y la
  exponencial usan integrales impropias.
- **Estadística ↔ laboratorios.** Ajustes por mínimos cuadrados y propagación de errores.

## Plan sugerido de vacaciones (8 semanas)

Supone que el semestre empieza hacia la primera mitad de febrero de 2027 y unas 12-16 horas por
semana (menos en Navidad y Año Nuevo). Respeta las cadenas **Integral → Vectorial → E&M** y pone
primero lo que se ve en las primeras semanas de clase. Las unidades marcadas *(núcleo)* se
estudian solo en sus partes 🟢.

| Semana | Qué hacer | Horas |
|---|---|---|
| 1 · 21-27 dic | [Diagnóstico general](modulo0/diagnostico-general.ipynb) y los [mini-repasos](modulo0/repasos/index.md) que salgan; [Python mínimo](modulo0/python-minimo.ipynb). Integral: [U1A](integral/u1a-primitivas-riemann.ipynb) y [U1B](integral/u1b-tfc-numerica.ipynb). | 12 |
| 2 · 28 dic-3 ene | Integral: [U2A](integral/u2a-sustitucion-partes.ipynb) y [U2B](integral/u2b-trigonometricas.ipynb). Oscilaciones: [P1 complejos y fasores](oscilaciones/p1-complejos-fasores.ipynb). | 10 |
| 3 · 4-10 ene | Integral: [U2C](integral/u2c-fracciones-impropias.ipynb) y [U3A](integral/u3a-areas-volumenes.ipynb). Oscilaciones: [P2 EDO](oscilaciones/p2-edo-segundo-orden.ipynb) y [U01](oscilaciones/u01-osciladores-libres.ipynb). | 16 |
| 4 · 11-17 ene | Integral: [U3B](integral/u3b-arco-masa-trabajo-edo.ipynb). Vectorial: [U01](vectorial/u01-derivadas-parciales.ipynb), [U02](vectorial/u02-gradiente-cadena.ipynb), [U03](vectorial/u03-maximos-lagrange.ipynb). Oscilaciones: [U02](oscilaciones/u02-forzado-resonancia.ipynb). | 16 |
| 5 · 18-24 ene | Vectorial: [U04](vectorial/u04-integrales-dobles.ipynb), [U05](vectorial/u05-triples-cambio-variables.ipynb). E&M: [U01](em/u01-coulomb-campo.ipynb), [K1](em/kit1-flujo.ipynb), [K2](em/kit2-divergencia.ipynb), [U02 Gauss](em/u02-gauss.ipynb). | 16 |
| 6 · 25-31 ene | Vectorial: [U06](vectorial/u06-campos-integrales-linea.ipynb), [U07](vectorial/u07-green.ipynb), [U08](vectorial/u08-divergencia-rotacional.ipynb) *(núcleo)*. E&M: [K3](em/kit3-integral-linea.ipynb), [U03](em/u03-potencial.ipynb), [U04](em/u04-conductores-capacitancia.ipynb). Oscilaciones: [U03](oscilaciones/u03-acoplados-modos.ipynb). Probabilidad: [U01](probabilidad/u01-conceptos-variables.ipynb)-[U03](probabilidad/u03-dos-variables-correlacion.ipynb). | 16 |
| 7 · 1-7 feb | E&M: [U05](em/u05-dielectricos.ipynb), [U06](em/u06-corriente-circuitos-dc.ipynb). Oscilaciones: [U04](oscilaciones/u04-acoplados-forzados.ipynb), [U05](oscilaciones/u05-n-osciladores.ipynb). Probabilidad: [U04](probabilidad/u04-probabilidad-bayes.ipynb), [U05](probabilidad/u05-variables-aleatorias.ipynb). Integral: [U4 polares](integral/u4-polares.ipynb). | 16 |
| 8 · 8-14 feb | Integral: [U5A](integral/u5a-sucesiones-series.ipynb), [U5B](integral/u5b-potencias-taylor.ipynb) *(núcleo)*. E&M: [U07](em/u07-campo-magnetico-lorentz.ipynb). Probabilidad: [U06A](probabilidad/u06a-modelos-discretos.ipynb), [U06B](probabilidad/u06b-modelos-continuos.ipynb). Repaso con tarjetas y formularios; presenta la [evaluación final de Integral](integral/evaluacion-final.md). | 14 |

**Durante el semestre**, una semana antes de cada tema en clase: E&M U08-U12 (con el
[kit K4](em/kit4-rotacional.ipynb)), Oscilaciones U06-U10 (la U10 *después de ver Maxwell en
E&M*), Probabilidad U07-U10 y Vectorial U09-U10.

**Si solo tienes 4 semanas** (solo 🟢 NÚCLEO):

| Semana | Qué hacer |
|---|---|
| 1 | Módulo 0 completo. Integral U1A, U1B, U2A, U2B. |
| 2 | Integral U2C, U3A. Oscilaciones P1, P2, U01. |
| 3 | Vectorial U01-U04. E&M U01, K1, K2, U02. |
| 4 | Oscilaciones U02, U03. E&M K3, U03. Probabilidad U01, U02. |

## Materias

| Materia | Código | Créditos |
|---|---|---|
| [Cálculo Integral en una Variable](integral/index.md) | 2015556 | 4 |
| [Cálculo Vectorial](vectorial/index.md) | 2015162 | 4 |
| [Electricidad y Magnetismo](em/index.md) | 2016657 | 3 |
| [Oscilaciones y Ondas](oscilaciones/index.md) | 2016682 | 3 |
| [Probabilidad y Estadística Fundamental](probabilidad/index.md) | 1000013 | 3 |

**Extra: [Mecánica Analítica I](analitica/index.md)** (2016679, 3 créditos). Va al final del sitio, para un compañero
que la ve en 2027-1; en el plan de Orizo está en 5.º semestre, así que **no hace parte del plan de vacaciones** de
arriba. Usa SymPy para obtener las ecuaciones de movimiento a partir del lagrangiano.
