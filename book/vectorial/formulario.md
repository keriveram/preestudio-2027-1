# Formulario · Cálculo Vectorial

Una página para imprimir (en el navegador: *Imprimir → Guardar como PDF*; la barra lateral y los
botones no salen). Cada fórmula está explicada en su unidad. Esféricas como en Stewart: $\phi$ desde
el eje $z$, $\theta$ el azimut.

:::{container} formulario

## Derivadas (U01-U02)

Clairaut: $f_{xy}=f_{yx}$. Plano tangente: $z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)$.

Diferencial: $dz=f_x\,dx+f_y\,dy$; error: $\Delta z\approx|f_x|\Delta x+|f_y|\Delta y$.

Cadena: $\frac{dz}{dt}=f_x\frac{dx}{dt}+f_y\frac{dy}{dt}$; $\frac{\partial z}{\partial s}=f_x\frac{\partial x}{\partial s}+f_y\frac{\partial y}{\partial s}$. Implícita: $\frac{dy}{dx}=-\frac{F_x}{F_y}$.

$\nabla f=(f_x,f_y,f_z)$; $D_{\mathbf u}f=\nabla f\cdot\mathbf u$ ($|\mathbf u|=1$); máximo $|\nabla f|$ en la dirección de $\nabla f$.

$\nabla F\perp$ superficie $F=k$: plano tangente $\nabla F(P)\cdot(\mathbf x-P)=0$. Física: $\mathbf E=-\nabla V$.

## Extremos (U03)

Críticos: $\nabla f=\mathbf 0$. $D=f_{xx}f_{yy}-f_{xy}^2$: $D>0,f_{xx}>0$ mín; $D>0,f_{xx}<0$ máx; $D<0$ silla; $D=0$ ?

Absolutos en un compacto: críticos interiores + borde. Lagrange: $\nabla f=\lambda\nabla g$, $g=k$.

## Integrales múltiples (U04-U05)

Fubini: $\iint_Rf\,dA=\int_a^b\!\int_c^df\,dy\,dx$. Cambiar el orden: **dibujar la región**.

| Coordenadas | Elemento |
|---|---|
| polares | $dA=r\,dr\,d\theta$ |
| cilíndricas | $dV=r\,dr\,d\theta\,dz$ |
| esféricas $(\rho\sin\phi\cos\theta,\rho\sin\phi\sin\theta,\rho\cos\phi)$ | $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ |
| general $x(u,v),y(u,v)$ | $dA=\left\lvert\frac{\partial(x,y)}{\partial(u,v)}\right\rvert du\,dv$ |

Masa $M=\iint\delta\,dA$; $\bar x=\frac1M\iint x\,\delta\,dA$; inercia $I_z=\iint(x^2+y^2)\,\delta\,dA$. $\int_{-\infty}^\infty e^{-x^2}dx=\sqrt\pi$.

## Integrales de línea (U06-U07)

$\int_Cf\,ds=\int_a^bf(\mathbf r(t))\,|\mathbf r'(t)|\,dt$; $\int_C\mathbf F\cdot d\mathbf r=\int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt$.

Fundamental: $\int_C\nabla f\cdot d\mathbf r=f(B)-f(A)$. Conservativo $\iff$ circulación nula $\iff\mathbf F=\nabla f$
$\Rightarrow\nabla\times\mathbf F=\mathbf 0$ (recíproco sin agujeros). En 2D: $P_y=Q_x$.

Green: $\oint_CP\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dA$; flujo $\oint_C\mathbf F\cdot\mathbf n\,ds=\iint_D(P_x+Q_y)\,dA$.

Área: $A=\frac12\oint_C(x\,dy-y\,dx)$. $C$ antihorario (región a la izquierda).

## Divergencia y rotacional (U08)

$\nabla\cdot\mathbf F=P_x+Q_y+R_z$; $\nabla\times\mathbf F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)$; $\nabla^2f=f_{xx}+f_{yy}+f_{zz}$.

$\nabla\times\nabla f=\mathbf 0$; $\nabla\cdot(\nabla\times\mathbf F)=0$; $\nabla\times(\nabla\times\mathbf F)=\nabla(\nabla\cdot\mathbf F)-\nabla^2\mathbf F$.

$\nabla\cdot\mathbf r=3$, $\nabla\times\mathbf r=\mathbf 0$; $\nabla\cdot\frac{\hat{\mathbf r}}{r^2}=0$ ($r\neq0$); $\nabla\times(\boldsymbol\omega\times\mathbf r)=2\boldsymbol\omega$.

## Superficies (U09)

$\mathbf N=\mathbf r_u\times\mathbf r_v$, $dS=|\mathbf N|\,du\,dv$. $\iint_Sf\,dS=\iint_Df\,|\mathbf N|\,du\,dv$.

Flujo: $\iint_S\mathbf F\cdot d\mathbf S=\iint_D\mathbf F(\mathbf r)\cdot(\mathbf r_u\times\mathbf r_v)\,du\,dv$ (revisar orientación).

| Superficie | $\mathbf N$ | $dS$ |
|---|---|---|
| $z=f(x,y)$ | $(-f_x,-f_y,1)$ | $\sqrt{1+f_x^2+f_y^2}\,dx\,dy$ |
| esfera radio $a$ | $a^2\sin\phi\,\hat{\mathbf r}$ | $a^2\sin\phi\,d\phi\,d\theta$ |
| cilindro radio $a$ | $a(\cos\theta,\sin\theta,0)$ | $a\,d\theta\,dz$ |

Gráfica hacia arriba: $\iint(-Pf_x-Qf_y+R)\,dA$. Esfera: $4\pi a^2$; franja de grosor $h$: $2\pi ah$.

## Teoremas integrales (U10)

**Stokes:** $\oint_{\partial S}\mathbf F\cdot d\mathbf r=\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$ (mano derecha).

**Gauss:** $\iint_{\partial E}\mathbf F\cdot d\mathbf S=\iiint_E\nabla\cdot\mathbf F\,dV$ (normal hacia afuera).

Coulomb: $\iint_S\frac{\hat{\mathbf r}}{r^2}\cdot d\mathbf S=4\pi$ si $S$ cerrada rodea el origen, $0$ si no.

Maxwell: $\nabla\cdot\mathbf E=\frac\rho{\varepsilon_0}$, $\nabla\cdot\mathbf B=0$, $\nabla\times\mathbf E=-\partial_t\mathbf B$, $\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\partial_t\mathbf E$.

Continuidad: $\partial_t\rho+\nabla\cdot\mathbf J=0$. Volumen: $V=\frac13\iint_{\partial E}\mathbf r\cdot d\mathbf S$.

:::
