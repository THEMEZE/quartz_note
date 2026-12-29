---
title: "TQC III-b — Règles de Feynman, diffusion Compton et section efficace"
tags: [tqc, feynman, compton]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-5-matrice-s]]. Suite : [[tqc-7-groupes]]. Voir aussi [[06-matiere-lumiere]].

Processus : $\gamma(k_1,\lambda_1)+e^-(p_1,s_1)\to\gamma(k_2,\lambda_2)+e^-(p_2,s_2)$, photons transverses $e_1,e_2$, volume $V=(2\pi)^3\delta^3(\mathbf 0)$, états
$$
|i\rangle=C_i\,b_1^\dagger a_1^\dagger|0\rangle,\qquad|f\rangle=C_f\,b_2^\dagger a_2^\dagger|0\rangle .
$$

### III-17 · Normalisation des états

> [!success]- Démonstration
> $$
> \|b_1^\dagger a_1^\dagger|0\rangle\|^2=\{b_1,b_1^\dagger\}[a_1,a_1^\dagger]=\Big(\frac{E_1}{m}V\Big)(2\epsilon_1V),
> $$
> donc
> $$
> C_i=\frac1{\sqrt{2\epsilon_1V}\sqrt{(E_1/m)V}},\qquad C_f=\frac1{\sqrt{2\epsilon_2V}\sqrt{(E_2/m)V}}.
> $$

La probabilité $|\langle f|S|i\rangle|^2$ rapportée à $VT$, $T=2\pi\delta(0)$, est le taux de réaction par unité de volume.

### III-18 · Les termes qui contribuent

> [!success]- Démonstration
> Il faut détruire un électron et un photon puis en créer un de chaque : un $\psi$, un $\bar\psi$ et deux $A$ libres. Dans III-16, seules les lignes $\beta\eta$ et $\xi\alpha$ conviennent :
> $$
> F_{\rm eff}=\,:\bar\psi\cancel A\psi(x)\,\bar\psi\cancel A\psi(y):\Big|_{\psi_x\bar\psi_y}+\;:\ldots:\Big|_{\psi_y\bar\psi_x}.
> $$
> Les bilinéaires commutent, donc $x\leftrightarrow y$ échange les deux termes sous l'intégrale : le $\tfrac12$ disparaît et
> $$
> S_{\rm C}=(-ie)^2\int d^4x\,d^4y\;:\bar\psi(x)\cancel A(x)\,iS_F(x-y)\,\cancel A(y)\psi(y):\,.
> $$

### III-19 · Réduction des pattes fermioniques

> [!success]- Démonstration
> Dans $:(\bar\psi^++\bar\psi^-)(\psi^++\psi^-):$, seul $\bar\psi^-\psi^+\sim b^\dagger b$ relie un électron à un électron. Avec $\{b_k,b_p^\dagger\}=(2\pi)^3\frac Em\delta^3$, la mesure $\tilde{dk}=\frac mE\frac{d^3k}{(2\pi)^3}$ compense exactement :
> $$
> \psi^+(y)\,b^\dagger(p_1,s_1)|0\rangle=\int\tilde{dk}\sum_\alpha u(k,\alpha)e^{-iky}\{b_{k\alpha},b^\dagger_1\}|0\rangle=u(p_1,s_1)\,e^{-ip_1y}|0\rangle,
> $$
> $$
> \langle0|\,b(p_2,s_2)\,\bar\psi^-(x)=\bar u(p_2,s_2)\,e^{ip_2x}\langle0| .
> $$

### III-20 · Réduction des pattes bosoniques

> [!success]- Démonstration
> Avec $[a(k,\lambda),a^\dagger(p,\sigma)]=-\eta_{\lambda\sigma}(2\pi)^32\omega\,\delta^3$, et $-\eta_{\lambda\lambda}=+1$ pour $\lambda=1,2$ :
> $$
> \begin{gathered}A_\mu^+(x)\,a^\dagger(k_1,\lambda_1)|0\rangle=e_\mu(k_1,\lambda_1)\,e^{-ik_1x}|0\rangle,\\[4pt]\langle0|a(k_2,\lambda_2)A_\mu^-(x)=e_\mu(k_2,\lambda_2)\,e^{ik_2x}\langle0|.\end{gathered}
> $$

### III-21 · Élément de matrice

> [!success]- Démonstration
> Dans $:A_\mu(x)A_\nu(y):$, un photon est détruit et un créé :
> $$
> \langle0|a_2:A_\mu(x)A_\nu(y):a_1^\dagger|0\rangle=e_{2\mu}e_{1\nu}\,e^{ik_2x-ik_1y}+e_{1\mu}e_{2\nu}\,e^{ik_2y-ik_1x}.
> $$
> On insère $iS_F(x-y)=\int\frac{d^4q}{(2\pi)^4}e^{-iq(x-y)}\frac{i}{\cancel q-m+i\varepsilon}$ et on intègre sur $x$ puis $y$. Le premier terme impose $q=p_1+k_1=p_2+k_2$, le second $q=p_1-k_2=p_2-k_1$. Ainsi
> $$
> S_{fi}=C_iC_f\,(2\pi)^4\delta^4(p_1+k_1-p_2-k_2)\,\mathcal M_{fi},
> $$
> $$
> \begin{aligned}\mathcal M_{fi}={}&\bar u_2(-ie\cancel e_2)\frac{i}{\cancel p_1+\cancel k_1-m+i\varepsilon}(-ie\cancel e_1)u_1\\&+\bar u_2(-ie\cancel e_1)\frac{i}{\cancel p_1-\cancel k_2-m+i\varepsilon}(-ie\cancel e_2)u_1 .\end{aligned}
> $$

## Règles de Feynman de la QED

| élément du diagramme | facteur |
|---|---|
| électron entrant, sortant | $u(p,s)$, $\bar u(p,s)$ |
| positron entrant, sortant | $\bar v(p,s)$, $v(p,s)$ |
| photon externe | $e_\mu(k,\lambda)$ |
| vertex | $-ie\gamma^\mu$ |
| propagateur fermion | $i(\cancel q+m)/(q^2-m^2+i\varepsilon)$ |
| propagateur photon | $-i\eta_{\mu\nu}/(q^2+i\varepsilon)$ |
| boucle fermionique | trace et signe $-$ |

## Section efficace

### III-22 · Nombre d'états finaux

> [!success]- Démonstration
> Dans une boîte périodique de volume $V$, $\mathbf p=2\pi\mathbf n/V^{1/3}$ : une cellule $(2\pi)^3/V$ par état. Le nombre d'états finaux est
> $$
> \frac{V\,d^3p_2}{(2\pi)^3}\times\frac{V\,d^3k_2}{(2\pi)^3}.
> $$
> Ce $V^2$ compense le $1/V^2$ contenu dans $C_f^2$.

Par définition, taux par unité de volume $=d\sigma\,|\mathbf v_1-\mathbf V_1|\,n_1N_1$ avec $n_1=N_1=1/V$.

### III-23 · Formule de la section efficace

> [!success]- Démonstration
> $$
> \frac{|S_{fi}|^2}{VT}=C_i^2C_f^2\,(2\pi)^4\delta^4(\ldots)\,|\mathcal M|^2,
> $$
> car $[(2\pi)^4\delta^4]^2=(2\pi)^4\delta^4\cdot VT$. On multiplie par le nombre d'états (III-22) et on divise par $|\mathbf v_1-\mathbf V_1|/V^2$ ; tous les $V$ se simplifient :
> $$
> d\sigma=\frac{1}{|\mathbf v_1-\mathbf V_1|}\,\frac1{2\epsilon_1}\,\frac{m}{E_1}\;\tilde{dk_2}\,\tilde{dp_2}\;(2\pi)^4\delta^4(p_1+k_1-p_2-k_2)\,|\mathcal M_{fi}|^2 .
> $$

> [!example] Pour aller au bout
> La somme sur les spins et polarisations donne la formule de Klein–Nishina, dont la limite $\omega\ll m$ est la section de Thomson $\sigma_T=8\pi r_e^2/3$. Le calcul est mené dans [[06-matiere-lumiere]] et la même limite est retrouvée sans théorie des champs relativiste dans [[td-9-thomson-quantique|TD 9]].
