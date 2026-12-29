---
title: "TD 6 — Tenseur des contraintes, voile solaire, champ de Schrödinger"
tags: [td, maxwell, voile-solaire, noether, schrodinger]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-5-proca]] · Suivant : [[td-7-higgs]] · Voir [[10-voile-solaire]]

$$
\begin{gathered}T_{ij}=\varepsilon_0\left[E_iE_j+c^2B_iB_j-\frac{\delta_{ij}}{2}(E^2+c^2B^2)\right],\\[4pt]\frac{d}{dt}(\vec P_{\rm champ}+\vec P_{\rm part})_i=\oint T_{ij}n_j\,d\sigma .\end{gathered}
$$

## 6.1 Force entre deux charges

> [!success]- Solution
> Charges $q_A$ en $-a\vec e_z$, $q_B$ en $+a\vec e_z$. On entoure $B$ par le plan $z=0$ et une demi-sphère à l'infini (contribution nulle), normale sortante $-\vec e_z$. Statique : $F_z=-\int_{z=0}T_{zz}$. On pose $d^2=\varrho^2+a^2$.
>
> **$q_A=q_B=e$.** Sur le plan $E_z=0$, $E_\varrho=2e\varrho/(4\pi\varepsilon_0d^3)$, $T_{zz}=-\varepsilon_0E^2/2$, et $\int_0^\infty\varrho^3d\varrho/d^6=1/4a^2$ :
> $$
> F_z=+\frac{e^2}{4\pi\varepsilon_0(2a)^2}\quad\text{(répulsion)}.
> $$
> **$q_B=-q_A=-e$.** Sur le plan $E_\varrho=0$, $E_z=2ea/(4\pi\varepsilon_0d^3)$, $T_{zz}=+\varepsilon_0E^2/2$, et $\int_0^\infty\varrho\,d\varrho/d^6=1/4a^4$ :
> $$
> F_z=-\frac{e^2}{4\pi\varepsilon_0(2a)^2}\quad\text{(attraction)}.
> $$
> Lignes de champ : elles « tirent » le long d'elles-mêmes et « poussent » transversalement.

## 6.2 La force de Lorentz

> [!success]- Solution
> $\vec P_{\rm champ}=\int\varepsilon_0\vec E\wedge\vec B$, donc $\dfrac{dP^{\rm part}_i}{dt}=\int\left[\partial_jT_{ij}-\varepsilon_0\partial_t(\vec E\wedge\vec B)_i\right]d^3x$. Avec l'identité de l'indication :
> $$
> \partial_jT_{ij}=\varepsilon_0\left[E_i\,\nabla\cdot\vec E-(\vec E\wedge\nabla\wedge\vec E)_i\right]-\varepsilon_0c^2(\vec B\wedge\nabla\wedge\vec B)_i
> $$
> (le terme $B_i\nabla\cdot\vec B$ est nul). Maxwell donne
> $$
> \varepsilon_0\partial_t(\vec E\wedge\vec B)=\varepsilon_0c^2(\nabla\wedge\vec B)\wedge\vec B-\vec j\wedge\vec B-\varepsilon_0\vec E\wedge\nabla\wedge\vec E .
> $$
> La différence vaut $\rho\vec E+\vec j\wedge\vec B$. Pour des charges ponctuelles : $\dfrac{d\vec P}{dt}=\sum q(\vec E+\vec v\wedge\vec B)$. (Le champ propre de chaque particule, divergent, est à renormaliser dans la masse : voir [[11-boucles]].)

## 6.3 Voile solaire

> [!success]- Solution : tenseur d'une onde plane et identité ε ε
> $\vec E\perp\hat N$, $c\vec B=\hat N\wedge\vec E$, donc $(\vec e,c\vec b,\hat N)$ orthogonaux et $E_iE_j+c^2B_iB_j=E^2(\delta_{ij}-N_iN_j)$. Avec $u=\tfrac{\varepsilon_0}{2}(E^2+c^2B^2)=\varepsilon_0E^2$ :
> $$
> T_{ij}=-u\,N_iN_j .
> $$
> **Identité.** $\epsilon_{ijk}\epsilon_{lpq}=\det(\delta_{ab})_{a\in\{ijk\},\,b\in\{lpq\}}$ : les deux membres sont antisymétriques dans chaque triplet et valent $1$ pour $(123,123)$. Le développement selon la première ligne est la formule (6.4).

> [!success]- Solution : force sur un miroir
> $\hat n$ sortant du conducteur, $\hat N\cdot\hat n=-\cos\alpha$, $\hat N'\cdot\hat n=+\cos\alpha$. En additionnant les tenseurs des ondes incidente ($u$) et réfléchie ($Ru$), sans termes croisés :
> $$
> \vec F=\bar u\,A\cos\alpha\,(\hat N-R\hat N'),
> $$
> $\bar u$ étant la moyenne temporelle de la densité d'énergie **incidente**.
>
> **Exactitude.** $R=0$ : une seule onde, rien à négliger. $R=1$ : sur un conducteur parfait $E_t=0$, $B_n=0$, la contrainte est normale, de pression $\tfrac{\varepsilon_0}{2}\langle c^2B_t^2-E_n^2\rangle$. Polarisation s : $cB_t=2E_0\cos\alpha\cos\omega t$, $E_n=0$. Polarisation p : $cB_t=2E_0\cos\omega t$, $E_n=2E_0\sin\alpha\cos\omega t$. Dans les deux cas la pression vaut $\varepsilon_0E_0^2\cos^2\alpha=2\bar u\cos^2\alpha$, exactement ce que donne la formule.

> [!success]- Solution : accélération maximale
> Miroir parfait face au Soleil : $p=2\Phi/c$. Avec $\Phi=1400$ W/m² et $\mu=10^{-3}$ kg/m² :
> $$
> a_{\max}=\frac{2\Phi}{c\,\mu}\simeq9{,}3\times10^{-3}\ \text{m/s}^2\simeq1{,}6\,g_\odot,
> $$
> où $g_\odot=GM_\odot/(1\,\text{UA})^2=5{,}9\times10^{-3}$ m/s². Flux et gravité variant tous deux en $1/r^2$, une telle voile est repoussée à toute distance.

## 6.4 Une théorie des champs pour Schrödinger

$$
\mathcal L=\frac{i\hbar}{2}(\psi^*\partial_t\psi-\psi\,\partial_t\psi^*)-\frac{\hbar^2}{2m}\partial_j\psi\,\partial_j\psi^*-V|\psi|^2 .
$$

> [!success]- Solution 1 : équations du mouvement
> En variant $\psi^*$ :
> $$
> \begin{gathered}\partial_t\!\left(-\frac{i\hbar}{2}\psi\right)+\partial_j\!\left(-\frac{\hbar^2}{2m}\partial_j\psi\right)=\frac{i\hbar}{2}\partial_t\psi-V\psi\\[4pt]\Rightarrow\ i\hbar\,\partial_t\psi=-\frac{\hbar^2}{2m}\nabla^2\psi+V\psi .\end{gathered}
> $$
> L'équation obtenue en variant $\psi$ est sa conjuguée. **(b)** $\mathcal L$ est homogène de degré 1 en $(\psi,\partial\psi)$ à $\psi^*$ fixé ; par Euler, l'expression (6.8) vaut $\mathcal L$. De même pour $\psi^*$.

> [!success]- Solution 2 : densité et courant
> $$
> \rho=|\psi|^2,\qquad\vec J=\frac{i\hbar}{2m}(\psi\nabla\psi^*-\psi^*\nabla\psi),\qquad\partial_t\rho+\nabla\cdot\vec J=0 .
> $$
> C'est le courant de Noether de $U(1)$, $\psi\to e^{i\alpha}\psi$ ; $\int\rho\,d^3x$ est constante : unitarité.

> [!success]- Solution 3 : bilan d'impulsion
> $\mathcal L$ dépend de $x_j$ par les champs et par $V$. Dérivation composée puis Euler-Lagrange :
> $$
> \partial_j\mathcal L=\partial_t\Big[\tfrac{\partial\mathcal L}{\partial\dot\psi}\partial_j\psi+\text{c.c.}\Big]+\partial_k\Big[\tfrac{\partial\mathcal L}{\partial(\partial_k\psi)}\partial_j\psi+\text{c.c.}\Big]-|\psi|^2\partial_jV .
> $$
> Le premier crochet vaut $-mJ_j=-g_j$, le second $\sigma_{jk}+\delta_{jk}\mathcal L$. D'où $\partial_tg_j=\partial_k\sigma_{jk}-|\psi|^2\partial_jV$.
>
> Intégré sur $\Omega$ : variation de l'impulsion = flux à travers $\partial\Omega$ + force $\vec F=\langle\psi|-\nabla V|\psi\rangle$. C'est le théorème d'Ehrenfest.

> [!success]- Solution 4 : diffusion à une dimension
> (a) $E=p^2/2m$ ; $|r|^2$ et $|t|^2$ sont les coefficients de réflexion et de transmission ; la constance de $J$ impose $|r|^2+|t|^2=1$.
>
> (b) La composante $Ae^{ipx/\hbar}$ à gauche : $J_{\rm inc}=A^2p/m$.
>
> (c) Ici $\sigma=-\dfrac{\hbar^2}{2m}|\varphi'|^2-E|\varphi|^2+V|\varphi|^2$. À gauche les termes d'interférence se compensent : $\sigma(-\infty)=-A^2p^2(1+|r|^2)/m$ ; à droite $\sigma(+\infty)=-A^2p^2|t|^2/m$. Régime stationnaire : $0=\sigma(+\infty)-\sigma(-\infty)+F$, donc
> $$
> F=\sigma(-\infty)-\sigma(+\infty)=-2A^2|r|^2\frac{p^2}{m}.
> $$
> (d) Il arrive $J_{\rm inc}$ particules par unité de temps, une fraction $|r|^2$ rebondit et reçoit $-2p$ : $F=J_{\rm inc}|r|^2(-2p)$. L'obstacle reçoit la force opposée. C'est l'analogue de matière de la pression de radiation sur la voile.

