# Formulario · Probabilidad y Estadística

Una página para imprimir (en el navegador: *Imprimir → Guardar como PDF*; la barra lateral y los
botones no salen). Cada fórmula está explicada en su unidad. Notación del sitio: $\mu,\sigma,p$ para la población; $\bar x,s,\hat p$ para la muestra.

:::{container} formulario

## Conceptos y datos de una variable (U01-U02)

Escalas: nominal (moda), ordinal (mediana), intervalo (media, $s$), razón (además $CV=s/\bar x$). Resolución $\Delta$: error de lectura con $\sigma=\frac\Delta{\sqrt{12}}$.
Frecuencias: $f_i$, $h_i=\frac{f_i}n$, acumulada $F_i$. Clases: unas $\sqrt n$ o $1+\log_2n$.

$\bar x=\frac1n\sum x_i$; mediana: el del medio ordenado. $s^2=\frac{1}{n-1}\sum(x_i-\bar x)^2=\frac{\sum x_i^2-n\bar x^2}{n-1}$. RIC $=Q_3-Q_1$; atípicos fuera de $Q_1-1.5\,\text{RIC}$ y $Q_3+1.5\,\text{RIC}$.
Cola a la derecha: media $>$ mediana. Si $y=a+bx$: $\bar y=a+b\bar x$, $s_y=|b|s_x$.

## Dos variables (U03)

$s_{xy}=\frac{1}{n-1}\sum(x_i-\bar x)(y_i-\bar y)=\frac{\sum x_iy_i-n\bar x\bar y}{n-1}$; $r=\frac{s_{xy}}{s_xs_y}\in[-1,1]$, solo asociación lineal, no causalidad.
Tablas: conjuntas, marginales, condicionales; Simpson: juntar grupos puede invertir la comparación.

## Probabilidad (U04)

$P(A^c)=1-P(A)$; $P(A\cup B)=P(A)+P(B)-P(A\cap B)$; al menos uno $=1-P(\text{ninguno})$.
Conteo: con orden sin repetir $\frac{n!}{(n-k)!}$; sin orden $\binom nk=\frac{n!}{k!(n-k)!}$; con orden y repetición $n^k$.
$P(A\mid B)=\frac{P(A\cap B)}{P(B)}$; independientes: $P(A\cap B)=P(A)P(B)$. Serie: $\prod P_i$; paralelo: $1-\prod(1-P_i)$.
Total: $P(A)=\sum_jP(B_j)P(A\mid B_j)$. Bayes: $P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{\sum_iP(B_i)P(A\mid B_i)}$.

## Variables aleatorias (U05)

Discreta: $\sum p(x)=1$. Continua: $\int f=1$, $P(a\le X\le b)=\int_a^bf$. $F(x)=P(X\le x)$, $F'=f$, $P(a<X\le b)=F(b)-F(a)$.
$E[X]=\sum xp(x)=\int xf\,dx$; $E[g(X)]=\int g(x)f(x)\,dx$; $\mathrm{Var}(X)=E[X^2]-\mu^2$.
$E[aX+b]=aE[X]+b$, $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$; $Z=\frac{X-\mu}\sigma$. Independientes: $\mathrm{Var}(X\pm Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)$. Percentil: $F(x_q)=q$.

## Modelos (U06A-U06B)

| Modelo | $P(X=k)$ o $f(x)$ | Media | Varianza |
|---|---|---|---|
| Bernoulli | $p^k(1-p)^{1-k}$, $k\in\{0,1\}$ | $p$ | $p(1-p)$ |
| Binomial | $\binom nkp^k(1-p)^{n-k}$ | $np$ | $np(1-p)$ |
| Hipergeométrica | $\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}$ | $n\frac KN$ | $n\frac KN\left(1-\frac KN\right)\frac{N-n}{N-1}$ |
| Poisson | $\frac{e^{-\lambda}\lambda^k}{k!}$, $\lambda=rt$ | $\lambda$ | $\lambda$ |
| Geométrica | $(1-p)^{k-1}p$, $k\ge1$ | $\frac1p$ | $\frac{1-p}{p^2}$ |
| Uniforme | $\frac1{b-a}$ en $[a,b]$ | $\frac{a+b}2$ | $\frac{(b-a)^2}{12}$ |
| Exponencial | $\lambda e^{-\lambda t}$, $P(T>t)=e^{-\lambda t}$ | $\frac1\lambda$ | $\frac1{\lambda^2}$ |
| Normal | $\frac1{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$ | $\mu$ | $\sigma^2$ |

Conteos: $N\pm\sqrt N$. Exponencial: mediana $\tau\ln2$, sin memoria. Normal: $P(a<X<b)=\Phi(z_b)-\Phi(z_a)$, $\Phi(-z)=1-\Phi(z)$, regla 68-95-99.7.
Aproximaciones: $\mathrm{Bin}\approx N(np,np(1-p))$ si $np(1-p)\gtrsim10$ (corrección: $\pm\frac12$); $\mathrm{Bin}\approx\mathrm{Poisson}(np)$ con $n$ grande y $p$ pequeña.

## Muestreo y TCL (U07)

$E[\bar X]=\mu$, $\mathrm{Var}(\bar X)=\frac{\sigma^2}n$, error estándar $\frac{s}{\sqrt n}$. Chebyshev: $P(|X-\mu|\ge k\sigma)\le\frac1{k^2}$.
TCL: $\bar X\approx N\!\left(\mu,\frac{\sigma^2}n\right)$, $\sum X_i\approx N(n\mu,n\sigma^2)$. Proporción: $\hat p\approx N\!\left(p,\frac{p(1-p)}n\right)$ si $np,\ n(1-p)\ge10$.
$\frac{(n-1)s^2}{\sigma^2}\sim\chi^2_{n-1}$ (media $k$, varianza $2k$); $\frac{\bar X-\mu}{s/\sqrt n}\sim t_{n-1}$ (datos normales).

## Intervalos (U08)

$\bar x\pm z\frac\sigma{\sqrt n}$ ($\sigma$ conocida); $\bar x\pm t_{n-1}\frac s{\sqrt n}$; $\hat p\pm z\sqrt{\frac{\hat p(1-\hat p)}n}$; $\sigma^2\in\left[\frac{(n-1)s^2}{\chi^2_{0.975}},\frac{(n-1)s^2}{\chi^2_{0.025}}\right]$.
Tamaño: $n=\left(\frac{z\sigma}E\right)^2$, $n=\frac{z^2p(1-p)}{E^2}$ (con $p=0.5$ si no se sabe), hacia arriba.
Reporte: $u=\sqrt{u_A^2+u_B^2}$, $u_A=\frac s{\sqrt n}$, $u_B=\frac\Delta{\sqrt{12}}$. Ponderada: $\bar x_w=\frac{\sum w_ix_i}{\sum w_i}$, $w_i=\frac1{\sigma_i^2}$, $\sigma_{\text{int}}=\frac1{\sqrt{\sum w_i}}$,
$\chi^2_{\text{red}}=\frac1{n-1}\sum w_i(x_i-\bar x_w)^2$, $\sigma_{\text{ext}}=\sigma_{\text{int}}\sqrt{\chi^2_{\text{red}}}$.

## Pruebas (U09)

Estadístico $=\frac{\text{estimación}-\text{valor de }H_0}{\text{error estándar}}$; rechazar si $p\le\alpha$. Tipo I: $\alpha$; tipo II: $\beta$; potencia $1-\beta$.
Media $t=\frac{\bar x-\mu_0}{s/\sqrt n}$ ($t_{n-1}$); proporción $z=\frac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}}$; varianza $\chi^2=\frac{(n-1)s^2}{\sigma_0^2}$ ($\chi^2_{n-1}$).
Dos medias (Welch): $t=\frac{\bar x_1-\bar x_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}$; pareadas: una media con las diferencias; dos proporciones: $z$ con $\hat p$ conjunta.
Tamaño para potencia: $n\approx\left(\frac{(z_{1-\alpha/2}+z_{1-\beta})\sigma}\delta\right)^2$.

## Regresión y propagación (U10)

$b=\frac{s_{xy}}{s_x^2}$, $a=\bar y-b\bar x$; $R^2=1-\frac{\sum e_i^2}{\sum(y_i-\bar y)^2}=r^2$. Mirar siempre los residuos.
$s_e=\sqrt{\frac{\sum e_i^2}{n-2}}$, $S_{xx}=\sum(x_i-\bar x)^2$, $\mathrm{se}(b)=\frac{s_e}{\sqrt{S_{xx}}}$, $\mathrm{se}(a)=s_e\sqrt{\frac1n+\frac{\bar x^2}{S_{xx}}}$; intervalos con $t_{n-2}$.
Propagación (independientes): $\sigma_f^2\approx\sum\left(\frac{\partial f}{\partial x_i}\right)^2\sigma_i^2$; $f=Cx^py^q$: $\frac{\sigma_f}{f}=\sqrt{\left(p\frac{\sigma_x}x\right)^2+\left(q\frac{\sigma_y}y\right)^2}$.
Ponderada: minimizar $\chi^2=\sum\frac{(y_i-a-bx_i)^2}{\sigma_i^2}$; linealizar con $\ln$: $\sigma_{\ln y}=\frac{\sigma_y}y$.

## Valores críticos

$z$: $z_{0.90}=1.282$, $z_{0.95}=1.645$, $z_{0.975}=1.960$, $z_{0.995}=2.576$.

| $\nu$ | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 14 | 19 | 29 | $\infty$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $t_{0.95}$ | 6.314 | 2.920 | 2.353 | 2.132 | 2.015 | 1.943 | 1.860 | 1.812 | 1.761 | 1.729 | 1.699 | 1.645 |
| $t_{0.975}$ | 12.71 | 4.303 | 3.182 | 2.776 | 2.571 | 2.447 | 2.306 | 2.228 | 2.145 | 2.093 | 2.045 | 1.960 |
| $t_{0.995}$ | 63.66 | 9.925 | 5.841 | 4.604 | 4.032 | 3.707 | 3.355 | 3.169 | 2.977 | 2.861 | 2.756 | 2.576 |

Python: `stats.norm.cdf`, `stats.t(nu).ppf(0.975)`, `stats.chi2(nu).ppf(q)`, `stats.binom(n, p).pmf(k)`, `stats.poisson(lam).cdf(k)`, `stats.linregress(x, y)`.

:::
