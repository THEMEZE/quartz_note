---
title: "TD 9 — Diffusion Thomson quantique"
tags: [td, thomson, perturbations, qed]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-8-corde-casimir]] · Voir [[td-4-electron-lie]], [[tqc-6-feynman]]

Diffusion élastique $|a;\vec k,\vec e\rangle\to|a;\vec k',\vec e'\rangle$ avec $E_I\ll\hbar\omega$, boîte de côté $L$.

## 0, 1 · Règle d'or et hamiltonien

> [!success]- Solution
> $\Gamma_{if}=\dfrac{2\pi}{\hbar}|\langle f|W_0|i\rangle|^2\delta(E_f-E_i)$.
>
> En jauge de Coulomb, charge $-q$ : $H=(\vec p+q\vec A)^2/2m+V$, d'où
> $$
> H_I^{(1)}=\frac qm\,\vec A\cdot\vec p,\qquad H_I^{(2)}=\frac{q^2}{2m}\vec A^2 .
> $$
> Dipolaire : $\lambda\gg a_0$, soit $E_I\ll\hbar\omega\ll\hbar c/a_0\simeq3{,}7$ keV.

## 2, 3 · Le terme en $A^2$

> [!success]- Solution
> $\vec A$ est linéaire en $a,a^\dagger$ : $H^{(1)}$ change le nombre de photons de $\pm1$, son élément entre deux états à un photon est nul.
>
> $$
> \vec A(0)=\sum_{\vec k\lambda}\sqrt{\frac{\hbar}{2\varepsilon_0L^3\omega}}\,\vec e_{\vec k\lambda}\,(a_{\vec k\lambda}+a^\dagger_{\vec k\lambda}).
> $$
> Dans $\vec A^2$, seuls les deux termes croisés $a_{\vec k\lambda}a^\dagger_{\vec k'\lambda'}$ et $a^\dagger_{\vec k'\lambda'}a_{\vec k\lambda}$ contribuent (égaux pour deux modes distincts) :
> $$
> \langle f|H_I^{(2)}|i\rangle=\frac{q^2\hbar}{2m\varepsilon_0L^3}\,\frac{\vec e\cdot\vec e^{\,\prime}}{\omega}.
> $$

## 4 · Section efficace

> [!success]- Solution
> **Flux.** Un photon dans $L^3$ : densité $L^{-3}$, flux $c/L^3$.
>
> **Somme sur les états finals.** $\sum\to\dfrac{L^3}{(2\pi)^3}\int k'^2dk'\,d\Omega\sum_{\lambda'}$ et $\delta(\hbar ck'-\hbar ck)=\delta(k'-k)/\hbar c$ :
> $$
> \sum\Gamma=\frac{q^4}{16\pi^2m^2\varepsilon_0^2c^3L^3}\int d\Omega\sum_{\lambda'}(\vec e\cdot\vec e^{\,\prime})^2 .
> $$
> $$
> \frac{d\sigma}{d\Omega}=r_0^2\sum_{\lambda'}(\vec e\cdot\vec e^{\,\prime})^2=r_0^2\sin^2\Theta,\qquad\sigma=\frac{8\pi}{3}r_0^2 .
> $$
> ($\Theta$ : angle entre $\vec e$ et $\vec k'$.) **Exactement Thomson classique**, et $\hbar$ a disparu : au-dessus de ses fréquences propres l'électron répond comme une particule libre.

## 5 · Le second ordre en $H^{(1)}$

> [!success]- Solution a, b : amplitude et annulation
> Les deux états intermédiaires (zéro photon : absorption puis émission ; deux photons : ordre inverse) donnent
> $$
> \begin{gathered}T^{(1)}=\frac{q^2\hbar}{2m^2\varepsilon_0L^3\omega}\sum_b\left[\frac{\langle a|\vec p\cdot\vec e^{\,\prime}|b\rangle\langle b|\vec p\cdot\vec e\,|a\rangle}{\hbar\omega-\Delta_b}+\frac{\langle a|\vec p\cdot\vec e\,|b\rangle\langle b|\vec p\cdot\vec e^{\,\prime}|a\rangle}{-\hbar\omega-\Delta_b}\right],\\[4pt]\Delta_b=E_b-E_a .\end{gathered}
> $$
> À l'ordre $\Delta_b=0$, la fermeture donne $\langle a|[\vec p\cdot\vec e^{\,\prime},\vec p\cdot\vec e\,]|a\rangle/\hbar\omega=0$.

> [!success]- Solution c, d : ordre suivant, calculé exactement
> $$
> \frac1{\hbar\omega-\Delta}\simeq\frac1{\hbar\omega}+\frac{\Delta}{(\hbar\omega)^2},\qquad\frac1{-\hbar\omega-\Delta}\simeq-\frac1{\hbar\omega}+\frac{\Delta}{(\hbar\omega)^2}.
> $$
> Les termes d'ordre zéro s'annulent (b), les suivants s'ajoutent :
> $$
> T^{(1)}\simeq\frac{q^2\hbar}{2m^2\varepsilon_0L^3\omega}\,\frac1{(\hbar\omega)^2}\sum_b\Delta_b\left[\langle a|p_{e'}|b\rangle\langle b|p_e|a\rangle+\langle a|p_e|b\rangle\langle b|p_{e'}|a\rangle\right].
> $$
> Pour un état $s$, l'isotropie rend la somme proportionnelle à $\vec e\cdot\vec e^{\,\prime}$, les deux termes sont égaux, et la règle de somme donne
> $$
> \begin{aligned}\sum_b\Delta_b\,|\langle b|p_z|a\rangle|^2&=\tfrac12\langle a|[p_z,[H,p_z]]|a\rangle=\frac{\hbar^2}{6}\langle\nabla^2V\rangle\\&=\frac{2\pi}{3}\hbar^2e^2|\psi_a(0)|^2=\frac{2\hbar^2e^2}{3a_0^3}.\end{aligned}
> $$
> On en déduit, avec $e^2/(ma_0^3)=4E_I^2/\hbar^2$,
> $$
> \boxed{\left|\frac{T^{(1)}}{\langle f|H^{(2)}|i\rangle}\right|=\frac{16}{3}\left(\frac{E_I}{\hbar\omega}\right)^2}
> $$
> négligeable pour $\hbar\omega\gg E_I$. L'amplitude totale est $\propto1+\omega_0^2/\omega^2$, développement haute fréquence de Kramers-Heisenberg, et accord avec l'oscillateur $\omega^2/(\omega^2-\omega_0^2)$ de [[td-4-electron-lie]].
>
> *Remarque* : la formule (9.5) de l'énoncé ne garde qu'un des deux termes ; en les sommant le préfacteur devient $q^2\hbar/(m^2\varepsilon_0L^3\omega)$. L'ordre de grandeur (9.6) est inchangé.

