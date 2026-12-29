---
title: "TD 2 — Désintégration bêta : le rayonnement de freinage interne"
tags: [td, rayonnement, fourier]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-1-relativite]] · Suivant : [[td-3-rayleigh]] · Cours : [[ecq-2-rayonnement]]

Une charge est mise brutalement en mouvement : $\vec v(t)=v_0\,\Theta(t)\,\hat z$, $\beta_0=v_0/c$. L'accélération est infinie ; Fourier contourne la difficulté.

## 0 · Rappels et formule de l'énergie

> [!success]- Solution
> Convention $f_\omega=\int dt\,f(t)\,e^{i\omega t}$, $k=\omega/c$. En zone de rayonnement :
> $$
> \vec A_\omega=\frac{\mu_0}{4\pi}\frac{e^{ikr}}{r}\int d^3r'\,\vec J_\omega(\vec r')\,e^{-ik\hat r\cdot\vec r'},\qquad\vec B_\omega=ik\,\hat r\wedge\vec A_\omega,\qquad\vec S\cdot\hat r=\frac{c}{\mu_0}\,\vec B^2 .
> $$
> Sur une grande sphère, $W=\int dt\oint r^2d^2\Omega\;\vec S\cdot\hat r$. Parseval : $\int dt\,\vec B^2=\int\frac{d\omega}{2\pi}|\vec B_\omega|^2$. $\vec B$ réel impose $\vec B_{-\omega}=\vec B_\omega^*$, on replie sur $\omega>0$ :
> $$
> W=\frac{r^2c}{\pi\mu_0}\int_0^\infty d\omega\int d^2\Omega\;\vec B_\omega^*\cdot\vec B_\omega .
> $$

## 1 · Courant et potentiel

> [!success]- Solution
> $\vec J=qv_0\,\Theta(t)\,\delta(x)\delta(y)\delta(z-v_0t)\,\hat z$. La substitution $z=v_0t$ donne
> $$
> \vec J_\omega=q\,\delta(x)\delta(y)\,\Theta(z)\,e^{i\omega z/v_0}\,\hat z .
> $$
> Alors $\displaystyle\int_0^\infty dz\,e^{i\kappa z}=\frac{i}{\kappa}$, avec $\kappa=k(1/\beta_0-\cos\theta)>0$, la convergence venant de $\omega\to\omega+i0^+$. D'où
> $$
> \vec A_\omega=\frac{\mu_0q}{4\pi}\frac{e^{ikr}}{ikr}\,\frac{1}{\cos\theta-1/\beta_0}\,\hat z .
> $$

## 2 · Champ et énergie rayonnée

> [!success]- Solution
> $$
> \vec B_\omega=\frac{\mu_0q}{4\pi}\frac{e^{ikr}}{r}\,\frac{\hat r\wedge\hat z}{\cos\theta-1/\beta_0},\qquad|\vec B_\omega|^2=\left(\frac{\mu_0q}{4\pi r}\right)^2\left(\frac{\sin\theta}{\cos\theta-1/\beta_0}\right)^2 .
> $$
> Le spectre est **blanc** : $W$ diverge comme la coupure. Avec l'intégrale angulaire du formulaire et $\omega<\omega_{\max}$ :
> $$
> \begin{gathered}W=\frac{\mu_0cq^2\,\omega_{\max}}{4\pi^2}\left[\frac1{\beta_0}\ln\frac{1+\beta_0}{1-\beta_0}-2\right]=\frac{\alpha\,\hbar\omega_{\max}}{\pi}\left[\frac1{\beta_0}\ln\frac{1+\beta_0}{1-\beta_0}-2\right]\\[4pt](q=\pm e).\end{gathered}
> $$
> **Homogénéité.** $\alpha$ et le crochet sont sans dimension, $\hbar\omega$ est une énergie. Limite non relativiste : crochet $\simeq 2\beta_0^2/3$, donc $W\propto v_0^2$. Limite $\beta_0\to1$ : divergence logarithmique (émission collinéaire).

## 3 · Application à $n\to p+e^-+\bar\nu_e$

> [!success]- Solution
> $T_e=(m_n-m_p-m_e)c^2=939{,}565-938{,}272-0{,}511=0{,}782$ MeV (énergie maximale, neutrino négligé). $\gamma=1+T_e/m_ec^2=2{,}53$, $\beta_0=0{,}919$.
>
> **Coupure.** Un photon ne peut emporter plus que l'énergie disponible : $\hbar\omega_{\max}\simeq T_e$. (Le modèle de l'accélération instantanée cesse aussi de valoir pour $\omega\gtrsim1/\Delta t$.)
> $$
> \frac{W}{T_e}=\frac\alpha\pi\left[\frac1{\beta_0}\ln\frac{1+\beta_0}{1-\beta_0}-2\right]\simeq3{,}3\times10^{-3},\qquad W\simeq2{,}6\ \text{keV}.
> $$
> La correction est de l'ordre de $\alpha/\pi$ : traiter l'électron sans rayonnement est légitime, mais ce *bremsstrahlung interne* est observé. Le calcul quantique ([[tqc-6-feynman]]) redonne ce spectre $dW\approx\text{const}\cdot d\omega$ dans la limite des photons mous ; le nombre de photons $dW/\hbar\omega$ diverge alors logarithmiquement à basse fréquence (catastrophe infrarouge).

