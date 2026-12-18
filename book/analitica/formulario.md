# Formulario · Mecánica Analítica I

Una página para imprimir (en el navegador: *Imprimir → Guardar como PDF*; la barra lateral y los
botones no salen). Cada fórmula está explicada en su unidad. Convenciones del sitio: $q_j$ coordenadas generalizadas, $p_j=\partial L/\partial\dot q_j$,
$\mu$ masa reducida, $\ell$ momento angular de la fuerza central, $I_1\le I_2\le I_3$ momentos principales y $\boldsymbol\omega$ en ejes del cuerpo.

:::{container} formulario

## Capítulo 1 · Formulación lagrangiana (U01-U06)

### Ligaduras y coordenadas (U01)

Grados de libertad: $n=3N-k$ ($2N-k$ en el plano), $k$ ligaduras holónomas independientes. Cuerpo rígido libre: $6$; con un punto fijo: $3$.
$\mathbf r_i=\mathbf r_i(q_1,\dots,q_n,t)$; $\mathbf v_i=\sum_j\frac{\partial\mathbf r_i}{\partial q_j}\dot q_j+\frac{\partial\mathbf r_i}{\partial t}$; $T=T_2+T_1+T_0$.
Esclerónoma: $T=\frac12\sum M_{jk}(q)\dot q_j\dot q_k$. Holónoma: $f(\mathbf r,t)=0$; no holónoma: desigualdades o velocidades no integrables (moneda, patín).

### Trabajo virtual y D'Alembert (U02)

$\delta\mathbf r_i=\sum_j\frac{\partial\mathbf r_i}{\partial q_j}\delta q_j$ con $t$ congelado; las ligaduras ideales no hacen trabajo virtual: $\sum\mathbf f_i\cdot\delta\mathbf r_i=0$.
$Q_j=\sum_i\mathbf F_i^{(a)}\cdot\frac{\partial\mathbf r_i}{\partial q_j}$. Equilibrio: $Q_j=0$ (conservativo: $\partial V/\partial q_j=0$).
D'Alembert: $\sum(\mathbf F_i^{(a)}-m_i\mathbf a_i)\cdot\delta\mathbf r_i=0$.

### Euler-Lagrange (U03-U04)

$\dfrac{d}{dt}\dfrac{\partial T}{\partial\dot q_j}-\dfrac{\partial T}{\partial q_j}=Q_j$; con $Q_j=-\partial V/\partial q_j$: $\dfrac{d}{dt}\dfrac{\partial L}{\partial\dot q_j}-\dfrac{\partial L}{\partial q_j}=0$, $L=T-V$.
Receta: coordenadas $\to$ posiciones $\to$ $T$ (con el término cruzado) $\to$ $V\to L\to$ una ecuación por coordenada.
Aro que gira: $V_{\rm ef}=-mgR\cos\theta-\frac12mR^2\omega^2\sin^2\theta$; bifurcación en $\omega^2=g/R$, $\cos\theta_e=\frac g{\omega^2R}$.
Multiplicadores: $\dfrac{d}{dt}\dfrac{\partial L}{\partial\dot q_j}-\dfrac{\partial L}{\partial q_j}=\sum_a\lambda_a\dfrac{\partial f_a}{\partial q_j}$ con $f_a=0$; la fuerza de ligadura es $\lambda\nabla f$.
No holónomas: $\sum_ja_{aj}\dot q_j+a_{at}=0\Rightarrow$ lado derecho $\sum_a\lambda_aa_{aj}$ (no se sustituye en $L$).
Rayleigh: $\mathcal F=\frac12\sum b\,v^2$, $Q_j=-\frac{\partial\mathcal F}{\partial\dot q_j}$, $\frac{dE}{dt}=-2\mathcal F$. Sobre una esfera lisa: $N=mg(3\cos\theta-2)$, se despega en $\cos\theta=\frac23$.

### Electromagnetismo e impulsos (U05)

$L=\frac12mv^2-q\phi+q\mathbf v\cdot\mathbf A$, $\mathbf B=\nabla\times\mathbf A$, $\mathbf E=-\nabla\phi-\partial_t\mathbf A$ $\Rightarrow$ $m\ddot{\mathbf r}=q(\mathbf E+\mathbf v\times\mathbf B)$.
$\mathbf p=m\mathbf v+q\mathbf A$ (canónico $\ne$ cinético). Potencial generalizado: $Q_j=-\frac{\partial U}{\partial q_j}+\frac d{dt}\frac{\partial U}{\partial\dot q_j}$.
Gauge: $\mathbf A\to\mathbf A+\nabla\chi$, $\phi\to\phi-\partial_t\chi$, $L\to L+q\frac{d\chi}{dt}$, $\mathbf p\to\mathbf p+q\nabla\chi$.
Impulso: $\Delta p_j=\hat P_j=\sum_i\hat{\mathbf J}_i\cdot\frac{\partial\mathbf r_i}{\partial q_j}$, y $M\,\Delta\dot q=\hat P$ si $T=\frac12\dot q^TM\dot q$.

### Simetrías (U06)

Cíclica: $\partial L/\partial q_k=0\Rightarrow p_k$ constante. $L'=L+\frac{dF(q,t)}{dt}$ da las mismas ecuaciones.
Noether: $q_j\to q_j+\varepsilon K_j$ con $\delta L=\varepsilon\frac{dF}{dt}$ $\Rightarrow$ $\sum_jp_jK_j-F$ se conserva. Energía: $h=\sum\dot q_jp_j-L$, $\frac{dh}{dt}=-\frac{\partial L}{\partial t}$; $h=T+V$ si $\mathbf r=\mathbf r(q)$ y $V=V(q)$.

## Capítulo 2 · Método variacional (U07-U10)

### Ecuación de Euler (U07-U08)

$J[y]=\int_{x_1}^{x_2}f(y,y',x)\,dx$; $\delta J=\int\left(f_y-\frac d{dx}f_{y'}\right)\eta\,dx=0\Rightarrow f_y-\dfrac d{dx}f_{y'}=0$.
Sin $y$: $f_{y'}=C$. Sin $x$ (Beltrami): $f-y'f_{y'}=C$. Varias funciones: una ecuación por $y_i$.
Ligadura integral $\int g=\ell$: Euler para $f-\lambda g$ ($\lambda$ constante); ligadura puntual $g=0$: $\lambda(x)$. Legendre: $f_{y'y'}\ge0$.
Braquistócrona ($y$ hacia abajo): $T=\int\frac{ds}{\sqrt{2gy}}$, $y(1+y'^2)=2a$, cicloide $x=a(t-\sin t)$, $y=a(1-\cos t)$, $T=\sqrt{a/g}\,t_B$; tautócrona: $\pi\sqrt{a/g}$ desde cualquier altura.
Catenaria: $y=\lambda+a\cosh\frac{x-x_0}a$; cadena de largo $\ell$ y semiancho $b$: $\ell=2a\sinh\frac ba$. Película entre aros de radio $R$: $R=a\cosh\frac ba$ (existe si $b/R\le0.663$).
Dido: arco de círculo; contra una costa $A_{\max}=\frac{\ell^2}{2\pi}$. Geodésicas: plano, rectas; cilindro, hélices; esfera, círculos máximos.

### Hamilton (U09-U10)

Acción: $S=\int_{t_1}^{t_2}L\,dt$, $\delta S=0$ con extremos fijos $\iff$ Euler-Lagrange. Legendre: $H(q,p,t)=\sum p_j\dot q_j-L$, $\partial_pH=\dot q$, $\partial_tH=-\partial_tL$.
$H=T_2-T_0+V$; $H=E$ si $\mathbf r(q)$ no depende de $t$; se conserva si $\partial_tL=0$. Partícula cargada: $H=\frac{(\mathbf p-q\mathbf A)^2}{2m}+q\phi$. Relativista: $H=\sqrt{p^2c^2+m^2c^4}$.
Ecuaciones de Hamilton: $\dot q_j=\dfrac{\partial H}{\partial p_j}$, $\dot p_j=-\dfrac{\partial H}{\partial q_j}$, $\dfrac{dH}{dt}=\dfrac{\partial H}{\partial t}$. Liouville: el área de fases se conserva.
Péndulo: separatriz $p=\pm2m\ell\sqrt{g\ell}\cos\frac\theta2$, $E=mg\ell$. Corchetes: $\dot F=\{F,H\}+\partial_tF$, $\{q_i,p_j\}=\delta_{ij}$.
*Para profundizar:* $T=\frac{dA}{dE}$, $A=\oint p\,dq$ (oscilador: $A=\frac{2\pi E}\omega$). Hamilton-Jacobi: $\partial_tS+H(q,\partial_qS,t)=0$, $S=W(q,E)-Et$.

## Capítulo 3 · Fuerza central y dispersión (U11-U13)

### Dos cuerpos (U11)

$\mathbf r=\mathbf r_1-\mathbf r_2$, $\mu=\frac{m_1m_2}{m_1+m_2}$; $L=\frac12M\dot{\mathbf R}^2+\frac12\mu\dot{\mathbf r}^2-V(r)$. $\ell=\mu r^2\dot\varphi$, $\frac{dA}{dt}=\frac\ell{2\mu}$.
$E=\frac12\mu\dot r^2+V_{\rm ef}$, $V_{\rm ef}=V+\frac{\ell^2}{2\mu r^2}$. Cuadraturas: $t=\int\frac{dr}{\sqrt{\frac2\mu(E-V_{\rm ef})}}$, $\varphi=\int\frac{\ell\,dr/\mu r^2}{\sqrt{\frac2\mu(E-V_{\rm ef})}}$.
Binet ($u=1/r$): $u''+u=-\frac{\mu}{\ell^2u^2}F(1/u)$. Kepler $F=-k/r^2$: $u=\frac{\mu k}{\ell^2}(1+e\cos\varphi)$, $e=\sqrt{1+\frac{2E\ell^2}{\mu k^2}}$, $r_0=\frac{\ell^2}{\mu k}$.

### Planetas (U12)

Elipse: $E=-\frac k{2a}$, $v^2=\frac k\mu\left(\frac2r-\frac1a\right)$, $T^2=\frac{4\pi^2\mu}ka^3$, $r_{\min,\max}=a(1\mp e)$, $\frac{v_p}{v_a}=\frac{1+e}{1-e}$. Escape: $v=\sqrt2\,v_{\rm circ}$.
Bertrand: $\beta^2=\frac{\omega_r^2}{\omega_\varphi^2}=3+\frac{rf'}f$ ($f\propto r^n$: $\beta^2=3+n$); estable si $n>-3$; órbitas cerradas solo con $1/r^2$ y $r$.
Precesión: $V=-\frac kr-\frac\varepsilon{r^2}$, $\gamma=\sqrt{1-\frac{2\mu\varepsilon}{\ell^2}}$, $\Delta\varphi=2\pi\left(\frac1\gamma-1\right)\approx\frac{2\pi\mu\varepsilon}{\ell^2}$. Mercurio (RG): $\frac{6\pi GM}{c^2a(1-e^2)}$.
Virial: $2\langle T\rangle=-\langle\mathbf F\cdot\mathbf r\rangle$; $V\propto r^s$: $2\langle T\rangle=s\langle V\rangle$. Kepler: $\langle T\rangle=-E$. *Para profundizar:* $\mathbf A=\mathbf p\times\mathbf L-\mu k\hat{\mathbf r}$, $|\mathbf A|=\mu ke$; $nt=\psi-e\sin\psi$.

### Dispersión (U13)

$\sigma(\Theta)=\frac b{\sin\Theta}\left|\frac{db}{d\Theta}\right|$, $dN=I\,n\,\sigma\,d\Omega$; esfera dura: $b=R\cos\frac\Theta2$, $\sigma=\frac{R^2}4$. $\Theta(b)=\pi-2\int_{r_{\min}}^\infty\frac{b\,dr}{r^2\sqrt{1-V/E-b^2/r^2}}$.
Rutherford: $b=\frac k{2E}\cot\frac\Theta2$, $\sigma=\left(\frac k{4E}\right)^2\frac1{\sin^4(\Theta/2)}$, $k=\frac{Z_1Z_2e^2}{4\pi\varepsilon_0}$; acercamiento frontal $d=\frac kE$.
Laboratorio: $\tan\theta_{\rm lab}=\frac{\sin\Theta}{\rho+\cos\Theta}$, $\rho=\frac{m_1}{m_2}$; energía al blanco $\frac{4\rho}{(1+\rho)^2}\sin^2\frac\Theta2$. Colisión: $\Delta T=\frac12\mu(1-\varepsilon^2)u^2$.

## Capítulo 4 · Sistemas rotantes y cuerpo rígido (U14-U16)

### Sistemas rotantes (U14)

$\left(\frac{d\mathbf A}{dt}\right)_S=\left(\frac{d\mathbf A}{dt}\right)_{S'}+\boldsymbol\omega\times\mathbf A$. $m\mathbf a'=\mathbf F-2m\boldsymbol\omega\times\mathbf v'-m\boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)-m\dot{\boldsymbol\omega}\times\mathbf r$.
$L=\frac12m|\mathbf v'+\boldsymbol\omega\times\mathbf r|^2-V$; $\mathbf p=m(\mathbf v'+\boldsymbol\omega\times\mathbf r)$; $H=\frac{p^2}{2m}-\boldsymbol\omega\cdot\mathbf L+V$ (se conserva, no es $E$).
Tierra: $\omega=7.29\times10^{-5}$ rad/s; desviación al este en caída libre $\frac13\omega g\cos\lambda\,t^3$; Foucault: $T_F=\frac{23.93\ \text{h}}{\sin\lambda}$. *Para profundizar:* Larmor: $\boldsymbol\Omega_L=-\frac q{2m}\mathbf B$.

### Tensor de inercia y Euler (U15)

$I_{ij}=\sum m(r^2\delta_{ij}-x_ix_j)$; $T=\frac12\boldsymbol\omega\cdot I\boldsymbol\omega$, $\mathbf L=I\boldsymbol\omega$; Steiner $I=I_{\rm cm}+M(a^2\mathbb 1-\mathbf a\mathbf a^T)$; $I_1+I_2\ge I_3$.
Barra: $\frac1{12}M\ell^2$ (centro); disco: $\frac12MR^2$ ($I_z$), $\frac14MR^2$ (en el plano); esfera: $\frac25MR^2$; cilindro: $\frac12MR^2$; cubo: $\frac16Ma^2$ (por el centro).
Euler: $I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1$ (y cíclicas), $\mathbf N=\dot{\mathbf L}_{\rm cuerpo}+\boldsymbol\omega\times\mathbf L$. Libre: se conservan $T$ y $L^2$.
Simétrico libre: $\omega_3$ constante, $\Omega_b=\frac{I_3-I_1}{I_1}\omega_3$. Eje intermedio inestable: $\lambda=\sqrt{\frac{(I_3-I_2)(I_2-I_1)}{I_1I_3}}\,\Omega$; ejes estables: $\sqrt{\frac{(I_k-I_i)(I_k-I_j)}{I_iI_j}}\,\omega_k$.

### Ángulos de Euler y trompo (U16)

$R=R_Z(\phi)R_X(\theta)R_Z(\psi)$; $\omega_1=\dot\phi\sin\theta\sin\psi+\dot\theta\cos\psi$, $\omega_2=\dot\phi\sin\theta\cos\psi-\dot\theta\sin\psi$, $\omega_3=\dot\phi\cos\theta+\dot\psi$.
Trompo: $L=\frac12I_1(\dot\theta^2+\dot\phi^2\sin^2\theta)+\frac12I_3\omega_3^2-Mg\ell\cos\theta$; $p_\psi=I_3\omega_3$, $p_\phi=I_1\dot\phi\sin^2\theta+I_3\omega_3\cos\theta$.
$E'=\frac12I_1\dot\theta^2+U_{\rm ef}$, $U_{\rm ef}=\frac{(p_\phi-p_\psi\cos\theta)^2}{2I_1\sin^2\theta}+Mg\ell\cos\theta$. Precesión estacionaria: $I_1\cos\theta\,\dot\phi^2-I_3\omega_3\dot\phi+Mg\ell=0$; lenta: $\dot\phi\approx\frac{Mg\ell}{I_3\omega_3}$.
Trompo dormido: estable si $\omega_3^2>\frac{4I_1Mg\ell}{I_3^2}$. Precesión de los equinoccios: $\approx50.6''$/año.

:::

*Enlaces: [U01](u01-configuracion-ligaduras.ipynb) · [U02](u02-trabajo-virtual.ipynb) · [U03](u03-euler-lagrange.ipynb) · [U04](u04-multiplicadores-disipacion.ipynb) · [U05](u05-lagrangiano-em.ipynb) · [U06](u06-simetrias-noether.ipynb) · [U07](u07-calculo-variacional.ipynb) · [U08](u08-problemas-variacionales.ipynb) · [U09](u09-hamilton-legendre.ipynb) · [U10](u10-ecuaciones-hamilton.ipynb) · [U11](u11-fuerza-central.ipynb) · [U12](u12-kepler.ipynb) · [U13](u13-dispersion.ipynb) · [U14](u14-sistemas-rotantes.ipynb) · [U15](u15-cuerpo-rigido.ipynb) · [U16](u16-trompo.ipynb).*
