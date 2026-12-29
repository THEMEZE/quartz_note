---
title: "TD 4 — Diffusion par un électron classique lié"
tags: [td, rayonnement, thomson, rayleigh, resonance]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-3-rayleigh]] · Suivant : [[td-5-proca]] · Voir [[06-matiere-lumiere]]

Électron de charge $-q$ autour d'un noyau fixe, $z=a\cos\omega t$. Notations : $e^2=q^2/4\pi\varepsilon_0$, $r_0=e^2/mc^2=2{,}82$ fm.

## 1, 2 · Champs et flux du dipôle

> [!success]- Solution
> $\vec d=-qa\cos\omega t\,\vec e_z$. Pour $r\gg\lambda\gg a$, $\vec E=-\ddot{\vec d}_\perp(t-r/c)/(4\pi\varepsilon_0c^2r)$ et $\vec B=\hat r\wedge\vec E/c$ :
> $$
> \vec B=\frac{\mu_0qa\omega^2}{4\pi cr}\sin\theta\,\cos\omega(t-r/c)\,\vec e_\varphi,\qquad\vec E=c\,B_\varphi\,\vec e_\theta .
> $$
> $$
> \langle\phi\rangle=\oint\frac{c\langle B^2\rangle}{\mu_0}r^2d\Omega=\frac{\mu_0q^2a^2\omega^4}{32\pi^2c}\cdot\frac{8\pi}{3}=\frac{e^2a^2\omega^4}{3c^3}.
> $$

## 3 · La force de réaction de rayonnement

> [!success]- Solution
> $F_R=\dfrac{2e^2}{3c^3}\dddot z$, avec $\dddot z=a\omega^3\sin\omega t$ et $\dot z=-a\omega\sin\omega t$ :
> $$
> \left\langle F_R\,\dot z\right\rangle=-\frac{e^2a^2\omega^4}{3c^3}=-\langle\phi\rangle .
> $$
> En moyenne, $F_R$ retire à l'électron exactement l'énergie rayonnée à l'infini. (Forme d'Abraham-Lorentz : on intègre $-\tfrac{2e^2}{3c^3}\ddot z^2$ par parties sur une période.)

## 4 · Amortissement radiatif

> [!success]- Solution a, b : ordre de grandeur
> $|F_R|/|m\omega_0^2z|\sim e^2\omega_0/mc^3=r_0\omega_0/c=2\pi r_0/\lambda_0$. Pour une raie optique, $r_0/\lambda_0\sim2\times10^{-8}$ : perturbation.

> [!success]- Solution c : fréquences propres
> Posons $\tau=2r_0/3c$. Avec $z=e^{i\Omega t}$ : $\Omega^2=\omega_0^2+i\tau\Omega^3$. En perturbant $\Omega=\pm\omega_0+\delta$ : $\pm2\omega_0\delta=\pm i\tau\omega_0^3$, d'où
> $$
> \Omega=\pm\omega_0+\frac{i\gamma_0}{2},\qquad\gamma_0=\tau\omega_0^2=\frac{2}{3}\frac{r_0\,\omega_0^2}{c}.
> $$
> L'amplitude décroît en $e^{-\gamma_0t/2}$, l'énergie en $e^{-\gamma_0t}$ : $\tau_0=1/\gamma_0$ est la **durée de vie** ($\sim10$ ns dans le visible).
>
> La troisième racine, $\Omega\simeq-i/\tau$, donne une solution qui s'emballe en $e^{t/\tau}$ : pathologie d'Abraham-Lorentz, hors du domaine de validité classique.
>
> **Comparaison quantique.** $\Gamma=\dfrac{4e^2\omega^3|\vec r_{ba}|^2}{3\hbar c^3}$, donc $\Gamma/\gamma_0=2m\omega|\vec r_{ba}|^2/\hbar=f$, la **force d'oscillateur**. Pour $2p\to1s$ : $\Gamma=6{,}27\times10^8$ s⁻¹, $\gamma_0=1{,}51\times10^9$ s⁻¹, $f=0{,}416$.

## 5 · Oscillation forcée et section efficace

> [!success]- Solution : équation et validité
> Force électrique : $(-q)(-\mathcal E\cos\omega t)=q\mathcal E\cos\omega t$. La force magnétique est d'ordre $v/c\ll1$ fois la force électrique ($B=E/c$). On a pris le champ à l'origine : il faut $\lambda\gg a_0$, soit $\hbar\omega\ll\hbar c/a_0\simeq3{,}7$ keV (et a fortiori $\hbar\omega\ll mc^2$).

> [!success]- Solution a–c : réponse et σ(ω)
> Avec $z=\mathrm{Re}\{z_0e^{i\omega t}\}$, $\dddot z\to-i\omega^3z_0$ :
> $$
> z_0=\frac{q\mathcal E/m}{\omega_0^2-\omega^2+i\gamma_0\,\omega^3/\omega_0^2}.
> $$
> Puissance rayonnée : $P=e^2|z_0|^2\omega^4/3c^3$. Onde plane : $\langle S\rangle=\mathcal E^2/2\mu_0c$. Le quotient donne
> $$
> \boxed{\sigma(\omega)=\frac{8\pi}{3}r_0^2\,\frac{\omega^4}{(\omega_0^2-\omega^2)^2+(\gamma_0\omega^3/\omega_0^2)^2}}.
> $$

> [!success]- Solution d–f : les trois régimes
> - **Rayleigh** $\omega\ll\omega_0$ : $\sigma\simeq\sigma_T(\omega/\omega_0)^4$.
> - **Thomson** $\omega_0\ll\omega\ll c/r_0$ : $\sigma\simeq\sigma_T=\tfrac{8\pi}{3}r_0^2=0{,}665$ barn, indépendante de $\omega$.
> - **Résonance** $\delta=\omega-\omega_0$ : $\omega_0^2-\omega^2\simeq-2\omega_0\delta$, d'où la lorentzienne
> $$
> \sigma\simeq\frac{8\pi}{3}r_0^2\,\frac{\omega_0^2}{4\delta^2+\gamma_0^2},
> $$
> de largeur à mi-hauteur $\gamma_0$ et de maximum $\sigma_{\rm res}=6\pi c^2/\omega_0^2=3\lambda_0^2/2\pi$ : $r_0$ disparaît, la section efficace est à l'échelle de la longueur d'onde, $10^{15}$ fois $\sigma_T$.

Version quantique du régime Thomson : [[td-9-thomson-quantique]].
