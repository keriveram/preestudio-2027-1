# Formulario · Oscilaciones y Ondas

Una página para imprimir (en el navegador: *Imprimir → Guardar como PDF*; la barra lateral y los
botones no salen). Cada fórmula está explicada en su unidad. Notación del sitio: $\ddot x+\gamma\dot x+\omega_0^2x$, con $\gamma=b/m$.

:::{container} formulario

## Complejos y EDO (P1-P2)

$e^{i\theta}=\cos\theta+i\sin\theta$; fasor: $A\cos(\omega t+\varphi)=\operatorname{Re}(\tilde Ae^{i\omega t})$, $\tilde A=Ae^{i\varphi}$; derivar $=\times i\omega$. Sumar oscilaciones de igual $\omega$ = sumar fasores.
$\langle P\rangle=\frac12\operatorname{Re}(\tilde V\bar{\tilde I})$. Dos ondas con desfase $\delta$: amplitud $2A|\cos\frac\delta2|$.

$\ddot x+b\dot x+cx=0$: $e^{st}$ con $s^2+bs+c=0$. Raíces reales: $C_1e^{s_1t}+C_2e^{s_2t}$; doble: $(C_1+C_2t)e^{s_0t}$; complejas $\alpha\pm i\beta$: $Ae^{\alpha t}\cos(\beta t+\varphi)$.
Forzada: $x=x_h+x_p$; para $Fe^{rt}$, $x_p=\frac{F}{p(r)}e^{rt}$.

## Un oscilador (U01-U02)

Pequeñas oscilaciones: $\omega_0=\sqrt{U''(q_0)/M}$. Resorte $\sqrt{k/m}$; péndulo $\sqrt{g/L}$; físico $\sqrt{mgd/I}$; LC $\frac1{\sqrt{LC}}$.
MAS: $E=\frac12kA^2$, $\langle K\rangle=\langle U\rangle=\frac E2$.

Amortiguado: $s=-\frac\gamma2\pm\sqrt{\frac{\gamma^2}4-\omega_0^2}$; sub $\gamma<2\omega_0$, crítico $\gamma=2\omega_0$, sobre $\gamma>2\omega_0$; $\omega_d=\sqrt{\omega_0^2-\gamma^2/4}$.
Débil: amplitud $\propto e^{-\gamma t/2}$, $E=E_0e^{-\gamma t}$, $\tau=\frac1\gamma$; $Q=\frac{\omega_0}\gamma=2\pi\frac{E}{\Delta E_{\text{ciclo}}}$; decremento $\delta\approx\pi/Q$.

Forzado $F_0\cos\omega t$: $A=\frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}}$, $\tan\delta=\frac{\gamma\omega}{\omega_0^2-\omega^2}$. En $\omega_0$: $A=QF_0/k$, $\delta=90°$.
$\langle P\rangle=\frac12m\gamma\omega^2A^2$, máxima $\frac{F_0^2}{2b}$; ancho a media potencia $\Delta\omega=\gamma$; $Q=\omega_0/\Delta\omega$. RLC: $\omega_0=\frac1{\sqrt{LC}}$, $\Delta\omega=\frac{R_{\text{total}}}L$.

## Osciladores acoplados (U03-U04)

$M\ddot{\mathbf x}=-K\mathbf x$ → $\det(K-\omega^2M)=0$, modos $(K-\omega^2M)\mathbf a=0$ (Python: `eigh(K, M)`).
Simétrico $k$-$\kappa$-$k$: $\omega_1=\sqrt{k/m}$ con $(1,1)$; $\omega_2=\sqrt{(k+2\kappa)/m}$ con $(1,-1)$.
Condiciones iniciales: $C_n=\frac{\mathbf a_n^TM\mathbf x(0)}{\mathbf a_n^TM\mathbf a_n}$. Pulsaciones: transferencia completa en $\pi/\Delta\omega$.

Forzados: $(K-\omega^2M+i\omega B)\tilde{\mathbf X}=\tilde{\mathbf F}$; un pico de potencia por modo. Antirresonancia del simétrico: $\omega^2=\frac{k+\kappa}m$.

## N osciladores y redes (U05-U06)

$m\ddot x_j=k(x_{j+1}-2x_j+x_{j-1})$, extremos fijos: $x_j^{(n)}=\sin\frac{jn\pi}{N+1}$, $\omega_n=2\omega_0\sin\frac{n\pi}{2(N+1)}$.
Dispersión $\omega=2\omega_0|\sin\frac{ka}2|$, corte $2\omega_0$; $v_f=\omega/k$, $v_g=d\omega/dk=a\omega_0\cos\frac{ka}2$.

Forzada por un extremo: dispersivo ($\omega<2\omega_0$) se propaga; reactivo ($\omega>2\omega_0$) $A_j\approx A(-1)^je^{-j\kappa}$, $\omega=2\omega_0\cosh\frac\kappa2$.
Péndulos acoplados: $\omega^2=\omega_p^2+4\omega_0^2\sin^2\frac{ka}2$. Escalera LC: corte $\frac2{\sqrt{LC}}$, impedancia $\sqrt{L/C}$.

## Ecuación de onda (U07)

$y_{tt}=v^2y_{xx}$, cuerda $v=\sqrt{T/\mu}$. d'Alembert: $y=f(x-vt)+g(x+vt)$; desde el reposo $y=\frac12[y_0(x-vt)+y_0(x+vt)]$.

| Extremos | Frecuencias |
|---|---|
| fijo-fijo, libre-libre | $f_n=\frac{nv}{2L}$ |
| fijo-libre | $f_n=\frac{(2n-1)v}{4L}$ |

Klein-Gordon: $\omega^2=\omega_p^2+v^2k^2$; si $\omega<\omega_p$, evanescente con $\kappa=\frac{\sqrt{\omega_p^2-\omega^2}}v$; $v_fv_g=v^2$.

## Fourier (U08A-U08B)

$f=\frac{a_0}2+\sum(a_n\cos n\omega t+b_n\sin n\omega t)$, $a_n=\frac2T\int_0^Tf\cos n\omega t\,dt$, $b_n=\frac2T\int_0^Tf\sin n\omega t\,dt$; par: cosenos, impar: senos.
Exponencial: $c_n=\frac1T\int_0^Tfe^{-in\omega t}dt=\frac{a_n-ib_n}2$. Parseval: $\overline{f^2}=\sum|c_n|^2$.
Cuerda pulsada: $A_n=\frac2L\int_0^Ly_0\sin\frac{n\pi x}Ldx$; triángulo de altura $h$ en $a$: $A_n=\frac{2hL^2}{\pi^2a(L-a)}\frac{\sin(n\pi a/L)}{n^2}$.

| Señal | Serie |
|---|---|
| cuadrada ($\pm1$) | $\frac4\pi\sum_{\text{impar}}\frac{\sin nx}n$ |
| diente de sierra | $2\sum\frac{(-1)^{n+1}\sin nx}n$ |
| triangular | $\frac\pi2-\frac4\pi\sum_{\text{impar}}\frac{\cos nx}{n^2}$ |
| pulsos de fracción $d$ | $a_n=2d\,\mathrm{sinc}(n\pi d)$ |

Gibbs: sobrepaso $\approx9\,\%$ del salto. Transformada: $F(\omega)=\int f\,e^{-i\omega t}dt$; pulso rectangular $\tau$: $\tau\frac{\sin(\omega\tau/2)}{\omega\tau/2}$; gaussiana $\sigma_t$ ↔ $\sigma_\omega=1/\sigma_t$.
$\Delta\omega\,\Delta t\sim1$, $\Delta k\,\Delta x\sim1$. Pulsaciones: $|f_1-f_2|$ por segundo. FFT: resolución $1/T$, máximo $f_s/2$, alias en $|f-kf_s|$.

## Sonido (U09)

Impedancia: cuerda $Z=\sqrt{T\mu}=\mu v$, sonido $Z=\rho v$. $r=\frac{Z_1-Z_2}{Z_1+Z_2}$, $t=\frac{2Z_1}{Z_1+Z_2}$, $R=r^2$, $\mathcal T=\frac{Z_2}{Z_1}t^2=1-R$.
Fluido: $p=-B\partial_xs$, $v=\sqrt{B/\rho}$; gas $v=\sqrt{\gamma RT/M}$ ($343$ m/s a $20\ °$C, $\propto\sqrt T$). $p_0=\rho v\omega s_0$.
$I=\frac{p_0^2}{2\rho v}$; $\beta=10\log_{10}\frac I{10^{-12}}$ dB; fuente puntual $I=\frac P{4\pi r^2}$.

Tubos: abierto-abierto $\frac{nv}{2L}$; cerrado-abierto $\frac{(2n-1)v}{4L}$. Membrana rectangular $\omega=v\pi\sqrt{\frac{m^2}{a^2}+\frac{n^2}{b^2}}$; circular $f_{mn}=\frac{j_{mn}v}{2\pi a}$, $j_{01}=2.405$, $j_{11}=3.832$, $j_{21}=5.136$, $j_{02}=5.520$.
Voladizo: $\cos\beta L\cosh\beta L=-1$, $\beta L=1.875,\ 4.694,\ 7.855$, $f\propto\beta^2$.

## Ondas electromagnéticas (U10)

Plana: $\mathbf E\perp\mathbf B\perp\mathbf k$, $B=E/c$, $\langle S\rangle=\frac12c\varepsilon_0E_0^2$, $Z_0=377\ \Omega$. Esférica: amplitud $\propto\frac1r$. Reflexión normal: $r=\frac{n_1-n_2}{n_1+n_2}$.
Polarización: $E_y$ desfasada $\delta$ de $E_x$; $\delta=0,\pi$ lineal; $\pm\frac\pi2$ con amplitudes iguales, circular. Malus $I=I_0\cos^2\theta$; no polarizada: $\frac12$. Brewster $\tan\theta_B=\frac{n_2}{n_1}$.

Young: $d\sin\theta=m\lambda$, $I=4I_1\cos^2\frac{\pi d\sin\theta}\lambda$, $\Delta y=\frac{\lambda L}d$. $N$ rendijas: $I=I_1\Big(\frac{\sin(N\varphi/2)}{\sin(\varphi/2)}\Big)^2$, $\varphi=\frac{2\pi d\sin\theta}\lambda$. Coherencia $\ell_c\approx\frac{\lambda^2}{\Delta\lambda}$.
Línea: $v=\frac1{\sqrt{L'C'}}$, $Z_0=\sqrt{L'/C'}$, $r=\frac{Z_L-Z_0}{Z_L+Z_0}$. Conductor: $\delta=\sqrt{\frac2{\mu_0\sigma\omega}}$. Guía: $f_c=\frac c{2a}$.

:::
