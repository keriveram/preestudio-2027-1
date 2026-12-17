# Formulario · Electricidad y Magnetismo

Una página para imprimir (en el navegador: *Imprimir → Guardar como PDF*; la barra lateral y los
botones no salen). Cada fórmula está explicada en su unidad. SI; esféricas de física ($\theta$ polar).

:::{container} formulario

## Constantes

$k=\frac1{4\pi\varepsilon_0}=8.99\times10^9$ N·m²/C²; $\varepsilon_0=8.854\times10^{-12}$ F/m; $\mu_0\approx4\pi\times10^{-7}$ T·m/A;
$e=1.602\times10^{-19}$ C; $m_e=9.11\times10^{-31}$ kg; $m_p=1.67\times10^{-27}$ kg; $c=1/\sqrt{\mu_0\varepsilon_0}=3.00\times10^8$ m/s; $1$ eV $=1.602\times10^{-19}$ J.

## Campo eléctrico (U01-U02)

Coulomb: $\mathbf F=\frac{kq_1q_2}{r^2}\hat{\mathbf r}$; $\mathbf E=\frac{\mathbf F}{q}$; $\mathbf E=\int\frac{k\,dq}{r^2}\hat{\mathbf r}$, $dq=\lambda\,dl,\ \sigma\,da,\ \rho\,dV$.

| Fuente | $E$ |
|---|---|
| puntual | $\frac{kq}{r^2}$ |
| anillo (eje) | $\frac{kQz}{(a^2+z^2)^{3/2}}$ |
| disco (eje) | $\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{a^2+z^2}}\right)$ |
| hilo infinito | $\frac{\lambda}{2\pi\varepsilon_0s}$ |
| plano infinito | $\frac{\sigma}{2\varepsilon_0}$ |
| esfera uniforme | adentro $\frac{\rho r}{3\varepsilon_0}$; afuera $\frac{kQ}{r^2}$ |
| dipolo ($r\gg d$) | $\frac{kp}{r^3}(2\cos\theta\,\hat{\mathbf r}+\sin\theta\,\hat{\boldsymbol\theta})$ |

Dipolo en campo: $\boldsymbol\tau=\mathbf p\times\mathbf E$, $U=-\mathbf p\cdot\mathbf E$.

Gauss: $\oint\mathbf E\cdot d\mathbf a=\frac{Q_{\text{enc}}}{\varepsilon_0}$; $\nabla\cdot\mathbf E=\frac{\rho}{\varepsilon_0}$. Simetrías: esfera, cilindro, caja de pastillas.

## Potencial (U03)

$V(B)-V(A)=-\int_A^B\mathbf E\cdot d\mathbf l$; $\mathbf E=-\nabla V$; $U=qV$. Puntual $\frac{kq}{r}$; anillo (eje) $\frac{kQ}{\sqrt{a^2+z^2}}$;
disco $\frac{\sigma}{2\varepsilon_0}(\sqrt{a^2+z^2}-|z|)$; dipolo $\frac{kp\cos\theta}{r^2}$; placas $\Delta V=Ed$.

Energía: $U=\sum_{i<j}\frac{kq_iq_j}{r_{ij}}=\frac12\sum q_iV_i$; $u_E=\frac{\varepsilon_0}{2}E^2$. Poisson $\nabla^2V=-\frac{\rho}{\varepsilon_0}$; Laplace $\nabla^2V=0$.

## Conductores y condensadores (U04-U05)

Conductor: $\mathbf E=0$ adentro, equipotencial, $E=\frac{\sigma}{\varepsilon_0}$ justo afuera ($\perp$).

$C=\frac{Q}{\Delta V}$. Placas $\frac{\varepsilon_0A}{d}$; esférico $\frac{4\pi\varepsilon_0ab}{b-a}$; esfera $4\pi\varepsilon_0R$; cilíndrico $\frac{2\pi\varepsilon_0L}{\ln(b/a)}$.

Paralelo $C_1+C_2$; serie $\frac1C=\frac1{C_1}+\frac1{C_2}$. $U=\frac{Q^2}{2C}=\frac12CV^2$.

Dieléctrico: $C=\kappa C_0$; $\mathbf D=\varepsilon_0\mathbf E+\mathbf P=\varepsilon\mathbf E$; $\oint\mathbf D\cdot d\mathbf a=Q_{\text{libre}}$; $\sigma_b=\mathbf P\cdot\hat{\mathbf n}$, $\rho_b=-\nabla\cdot\mathbf P$.

## Corriente y circuitos DC (U06)

$I=\frac{dQ}{dt}$; $\mathbf J=nq\mathbf v_d=\sigma\mathbf E$; $R=\frac{\rho L}{A}$; $V=IR$; $P=IV=I^2R$. Batería: $V=\mathcal E-Ir$.

Kirchhoff: nodos $\sum I=0$; mallas $\sum\Delta V=0$. Serie $R_1+R_2$; paralelo $\frac{R_1R_2}{R_1+R_2}$.

RC: carga $q=C\mathcal E(1-e^{-t/RC})$; descarga $q=Q_0e^{-t/RC}$; $\tau=RC$. Continuidad $\nabla\cdot\mathbf J+\partial_t\rho=0$.

## Magnetismo (U07-U08, U11)

$\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B)$; $r=\frac{mv}{|q|B}$, $\omega_c=\frac{|q|B}{m}$; selector $v=\frac EB$; deriva $\frac{\mathbf E\times\mathbf B}{B^2}$.

$d\mathbf F=I\,d\mathbf l\times\mathbf B$; $\boldsymbol\mu=NIA\hat{\mathbf n}$; $\boldsymbol\tau=\boldsymbol\mu\times\mathbf B$; $U=-\boldsymbol\mu\cdot\mathbf B$. Hall: $V_H=\frac{IB}{nqt}$.

Biot-Savart: $d\mathbf B=\frac{\mu_0}{4\pi}\frac{I\,d\mathbf l\times\hat{\mathbf r}}{r^2}$. Ampère: $\oint\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}$.

| Fuente | $B$ |
|---|---|
| alambre infinito | $\frac{\mu_0I}{2\pi s}$ |
| alambre finito | $\frac{\mu_0I}{4\pi s}(\sin\theta_2-\sin\theta_1)$ |
| espira (centro) | $\frac{\mu_0I}{2a}$ |
| espira (eje) | $\frac{\mu_0Ia^2}{2(a^2+z^2)^{3/2}}$ |
| solenoide | $\mu_0nI$ |
| toroide | $\frac{\mu_0NI}{2\pi s}$ |

Alambres: $\frac FL=\frac{\mu_0I_1I_2}{2\pi d}$ (paralelas se atraen). $\mathbf H=\frac{\mathbf B}{\mu_0}-\mathbf M$; $\oint\mathbf H\cdot d\mathbf l=I_{\text{libre}}$; $\mathbf B=\mu\mathbf H$, $\mu_r=1+\chi_m$.

## Inducción y circuitos (U09-U10)

$\Phi_B=\iint\mathbf B\cdot d\mathbf a$; $\mathcal E=-N\frac{d\Phi_B}{dt}$ (Lenz); barra $\mathcal E=vB\ell$; generador $NBA\omega\sin\omega t$.

$\Phi=LI$; $\mathcal E=-L\frac{dI}{dt}$; solenoide $L=\frac{\mu_0N^2A}{\ell}$; $U_B=\frac12LI^2$; $u_B=\frac{B^2}{2\mu_0}$. Transformador $\frac{V_2}{V_1}=\frac{N_2}{N_1}$.

RL: $I=\frac{\mathcal E}{R}(1-e^{-tR/L})$. LC: $\omega_0=\frac1{\sqrt{LC}}$. RLC: $L\ddot q+R\dot q+\frac qC=\mathcal E(t)$; crítico $R=2\sqrt{L/C}$; $Q=\frac1R\sqrt{\frac LC}$.

$Z_R=R$, $Z_L=i\omega L$, $Z_C=\frac1{i\omega C}$; $|I|=\frac{\mathcal E_0}{\sqrt{R^2+(\omega L-1/\omega C)^2}}$; ancho $\Delta\omega=\frac RL$; $\langle P\rangle=\frac12|I|^2R$.

## Maxwell (U12)

$\nabla\cdot\mathbf E=\frac{\rho}{\varepsilon_0}$; $\nabla\cdot\mathbf B=0$; $\nabla\times\mathbf E=-\partial_t\mathbf B$; $\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\partial_t\mathbf E$.

Integral ↔ diferencial: superficies cerradas con Gauss (divergencia), curvas con Stokes. $I_d=\varepsilon_0\frac{d\Phi_E}{dt}$.

Ondas: $\nabla^2\mathbf E=\frac1{c^2}\partial_t^2\mathbf E$; $B=E/c$, $\mathbf E\perp\mathbf B\perp\hat{\mathbf k}$; $\mathbf S=\frac1{\mu_0}\mathbf E\times\mathbf B$; $\langle S\rangle=\frac12c\varepsilon_0E_0^2$; $n=\sqrt\kappa$.

:::
