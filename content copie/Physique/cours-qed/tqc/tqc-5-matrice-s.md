---
title: "TQC III-a — Schéma d'interaction, matrice S et théorème de Wick"
tags: [tqc, matrice-s, wick]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-4-dirac]]. Suite : [[tqc-6-feynman]]. Voir aussi [[05-wick-feynman]].

## Évolution libre

Schéma de Schrödinger : $|\psi,t\rangle=U_0(t-t_0)|\psi,t_0\rangle$ avec $U_0=e^{-iH_0(t-t_0)}$. Schéma de Heisenberg : $A(t)=e^{iH_0(t-t_0)}A\,e^{-iH_0(t-t_0)}$. Pour le champ scalaire libre, $H_0=\int\tilde{dk}\,\omega_k a_k^\dagger a_k$.

### III-1 · Commutateurs avec le hamiltonien libre

> [!success]- Démonstration
> Avec $[a_p,a_k^\dagger]=(2\pi)^32\omega_k\delta^3$ :
> $$
> [H_0,a_k^\dagger]=\int\tilde{dp}\,\omega_p\,a_p^\dagger[a_p,a_k^\dagger]=\omega_ka_k^\dagger,\qquad[H_0,a_k]=-\omega_ka_k .
> $$
> Alors $i[H_0,\varphi]=\int\tilde{dk}\,i\omega_k\big(-a_ke^{-ikx}+a_k^\dagger e^{ikx}\big)=\partial_t\varphi$.

### III-2 · Intégration de l'équation de Heisenberg

> [!success]- Démonstration
> On découpe $t-t_0$ en $N$ pas $\delta t$. Au premier ordre,
> $$
> \varphi(t+\delta t)=\varphi(t)+i\,\delta t\,[H_0,\varphi(t)]=(1+iH_0\delta t)\,\varphi(t)\,(1-iH_0\delta t)+O(\delta t^2).
> $$
> On itère $N$ fois ; avec $\lim_N(1+iH_0(t-t_0)/N)^N=e^{iH_0(t-t_0)}$ (les erreurs cumulées sont $O(1/N)$) :
> $$
> \varphi(\mathbf x,t)=e^{iH_0(t-t_0)}\varphi(\mathbf x,t_0)\,e^{-iH_0(t-t_0)}.
> $$

## Cas général

Si $H_S(t)$ dépend du temps : $i\,\dot U=H_SU$, $U(t_0\leftarrow t)=U^\dagger(t\leftarrow t_0)$, $U(t_3\leftarrow t_1)=U(t_3\leftarrow t_2)\,U(t_2\leftarrow t_1)$, et $A_H=U^\dagger A_SU$.

### III-3 · Équation de Heisenberg générale

> [!success]- Démonstration
> $\dot U=-iH_SU$ et $\dot U^\dagger=iU^\dagger H_S$. Donc
> $$
> \frac{dA_H}{dt}=U^\dagger\big(i[H_S,A_S]+\dot A_S\big)U=i\,[H_H,A_H]+\frac{\partial A_H}{\partial t},
> $$
> avec $H_H=U^\dagger H_SU$. Dans le cas libre, $U=e^{-iH_0t}$ commute avec $H_0$ : $H_H=H_S$.

## Schéma d'interaction

$H=H_0+H_1$, et l'on pose $U=U_0\,U_i$, avec $H_1=0$ avant $t_0$.

### III-4 · Équation de l'opérateur d'interaction

> [!success]- Démonstration
> $$
> i\dot U=H_0U_0U_i+iU_0\dot U_i\stackrel!=(H_0+H_1)U_0U_i .
> $$
> Donc
> $$
> i\,\dot U_i=H_I(t)\,U_i,\qquad H_I=U_0^{-1}H_{1,S}\,U_0 .
> $$
> $H_I$ est la perturbation exprimée avec les champs **libres**.

### III-5 · Oscillateur anharmonique

> [!success]- Démonstration
> Pour $H_1=\epsilon(t)X^4$, en insérant $U_0U_0^{-1}=1$ entre les facteurs :
> $$
> H_I=\epsilon(t)\,U_0^{-1}X^4U_0=\epsilon(t)\,(U_0^{-1}XU_0)^4=\epsilon(t)\,X_{\rm free}^4(t),
> $$
> avec $X_{\rm free}(t)=(2m\omega)^{-1/2}(a\,e^{-i\omega t}+a^\dagger e^{i\omega t})$.

En intégrant : $U_i(t)=1-i\int_{t_0}^tH_I(t')U_i(t')\,dt'$, que l'on itère (série de Dyson).

### III-6 · Du domaine ordonné à l'hypercube

> [!success]- Démonstration
> **Ordre 2** : échanger les noms $t_1\leftrightarrow t_2$ montre que l'intégrale sur le triangle $t_2<t_1$ vaut celle sur $t_1<t_2$, chacune avec l'intégrande $T\{H_I(t_1)H_I(t_2)\}$. Les deux triangles pavent le carré, d'où le facteur $\tfrac12$.
>
> **Ordre $n$** : l'hypercube $[t_0,t]^n$ se partage (à un ensemble de mesure nulle près) en $n!$ simplexes $t_{\sigma(1)}>\dots>t_{\sigma(n)}$. Sur chacun, $T\{H_I(t_1)\cdots H_I(t_n)\}=H_I(t_{\sigma(1)})\cdots H_I(t_{\sigma(n)})$ ; renommer les variables ramène au simplexe de référence. Ainsi
> $$
> \begin{aligned}&\int_{t_0}^tdt_1\int_{t_0}^{t_1}dt_2\cdots\int_{t_0}^{t_{n-1}}dt_n\,H_I(t_1)\cdots H_I(t_n)\\&\quad=\frac1{n!}\int_{[t_0,t]^n}d^nt\;T\{H_I(t_1)\cdots H_I(t_n)\},\end{aligned}
> $$
> et
> $$
> U_i(t,t_0)=T\exp\Big(-i\int_{t_0}^tH_I(t')\,dt'\Big).
> $$

La **matrice S** est $S=U_i(+\infty\leftarrow-\infty)$.

### III-7 · La matrice S en théorie des champs

> [!success]- Démonstration
> On fait $t_0\to-\infty$, $t\to+\infty$ dans III-6, avec $H_I(t)=\int d^3x\,\mathcal H_I(\mathbf x,t)$ :
> $$
> S=T\exp\Big(-i\int dt\,H_I(t)\Big)=T\exp\Big(-i\int d^4x\,\mathcal H_I(x)\Big).
> $$
> La limite suppose que l'interaction s'éteint asymptotiquement (paquets d'onde séparés).

## Électrodynamique quantique

$$
\begin{gathered}\mathcal L=-\tfrac14F^2-\tfrac\lambda2(\partial\cdot A)^2+\bar\psi(i\cancel\partial-m)\psi+\mathcal L_I,\\[4pt]\mathcal L_I=-J^\mu A_\mu=-e:\bar\psi\gamma^\mu\psi:A_\mu .\end{gathered}
$$

### III-8 · Densité d'interaction

> [!success]- Démonstration
> $\mathcal L_I$ ne contient aucune dérivée temporelle : les moments conjugués sont inchangés et $\mathcal H=\Pi\dot\phi-\mathcal L$ donne
> $$
> \mathcal H_I=-\mathcal L_I=e:\bar\psi\cancel A\,\psi:.
> $$
> Le signe exprime $L=T-V$ : $\mathcal L_I$ est l'opposé d'une énergie potentielle. Pour une charge statique, $\mathcal H_I=+\rho\,A^0$.

### III-9 · Matrice S de la QED

> [!success]- Démonstration
> En reportant III-8 dans III-7 :
> $$
> S=T\exp\Big(-ie\int d^4x\,:\bar\psi(x)\gamma^\mu\psi(x):\,A_\mu(x)\Big).
> $$

## Théorème de Wick

$\phi_i=\phi_i^++\phi_i^-$ ($\phi^+$ annihile, $\phi^-$ crée), $\phi_i^+|0\rangle=0$, $\langle0|\phi_i^-=0$. $T$ ordonne par temps décroissants, $:\,:$ place les créateurs à gauche ; pour des fermions, chaque transposition coûte un signe $-$. La **contraction** est $c_{ij}=\langle0|T\{\phi_i\phi_j\}|0\rangle$.

### III-10 et III-13 · Deux champs

> [!success]- Démonstration
> Soit $t_1>t_2$. Dans $\phi_1\phi_2$, le seul terme non ordonné est $\phi_1^+\phi_2^-$ :
> $$
> \phi_1\phi_2=\,:\phi_1\phi_2:+[\phi_1^+,\phi_2^-]_\mp,
> $$
> commutateur (bosons) ou anticommutateur (fermions), qui est un **c-nombre** : il égale sa valeur dans le vide, soit $\langle0|\phi_1\phi_2|0\rangle$. Le cas $t_2>t_1$ est identique avec le signe du $T$-produit. Donc
> $$
> T\{\phi_1\phi_2\}=\,:\phi_1\phi_2:+\,c_{12}.
> $$
> Enfin $:\phi_1\phi_2:=\pm:\phi_2\phi_1:$ a exactement la symétrie que $T$ impose, donc $T\{:\phi_1\phi_2:\}=\,:\phi_1\phi_2:$ (égal à $-:\psi_2\psi_1:$ pour des fermions).

## Cas général

> [!abstract] Théorème de Wick
> $T\{\phi_1\cdots\phi_n\}$ est la somme, sur tous les ensembles de contractions disjointes (y compris l'ensemble vide), du produit des contractions par le produit normal des champs restants, avec la signature de la permutation qui rend adjacents les champs contractés.

> [!success]- Démonstration par récurrence
> $n=2$ est acquis. Comme les deux membres ont la même symétrie sous permutation, on peut supposer $t_{n+1}$ le plus petit : $T\{\phi_1\cdots\phi_{n+1}\}=T\{\phi_1\cdots\phi_n\}\,\phi_{n+1}$. Appliquons l'hypothèse de récurrence et multiplions chaque $:W:$ par $\phi_{n+1}^++\phi_{n+1}^-$.
>
> - $:W:\phi^+_{n+1}=\,:W\phi^+_{n+1}:$, l'annihilateur étant déjà à droite.
> - Pour $\phi_{n+1}^-$, on le fait passer à gauche de tous les annihilateurs de $:W:$. Chaque traversée de $\phi_i^+$ laisse $[\phi_i^+,\phi_{n+1}^-]_\mp=c_{i,n+1}$ (car $t_i>t_{n+1}$), avec le signe fermionique des champs franchis :
> $$
> :W:\phi^-_{n+1}=\,:W\phi^-_{n+1}:+\sum_{i\in W}(\pm)\,c_{i,n+1}:W\setminus\{i\}:
> $$
>
> La somme contient une fois et une seule chaque schéma de contractions de $n+1$ champs : $n+1$ non contracté, ou apparié à un $i$ libre.

### III-11 et III-14 · Trois champs

> [!success]- Démonstration
> Avec $t_3$ minimal, la récurrence précédente donne explicitement
> $$
> :\phi_1\phi_2:\phi_3^-=\,:\phi_1\phi_2\phi_3^-:+\,c_{23}\,\phi_1\pm c_{13}\,\phi_2,\quad:\phi_1\phi_2:\phi_3^+=\,:\phi_1\phi_2\phi_3^+:,
> $$
> et $c_{12}\phi_3$ vient du terme contracté. Bosons :
> $$
> T\{\phi_1\phi_2\phi_3\}=\,:\phi_1\phi_2\phi_3:+c_{12}\phi_3+c_{13}\phi_2+c_{23}\phi_1 .
> $$
> Fermions :
> $$
> T\{\psi_1\psi_2\psi_3\}=\,:\psi_1\psi_2\psi_3:+c_{12}\psi_3-c_{13}\psi_2+c_{23}\psi_1 .
> $$

### III-12 et III-15 · Quatre champs

> [!success]- Démonstration
> On applique la même règle à $T\{\phi_1\phi_2\phi_3\}\,\phi_4$. Six termes à une contraction, trois à deux. Bosons :
> $$
> \begin{aligned}T={}&:1234:+c_{12}:34:+c_{13}:24:+c_{14}:23:+c_{23}:14:\\&+c_{24}:13:+c_{34}:12:+c_{12}c_{34}+c_{13}c_{24}+c_{14}c_{23}.\end{aligned}
> $$
> Fermions : les mêmes termes, avec un signe $-$ devant $c_{13}:24:$, $c_{24}:13:$ et $c_{13}c_{24}$ (une transposition pour rendre la paire adjacente).
>
> En moyenne dans le vide, seuls les trois derniers survivent. Pour $2p$ champs il y a $(2p-1)!!$ appariements complets.

### III-16 · La QED au second ordre

$$
S^{(2)}=\frac{(-ie)^2}{2}\int d^4x\,d^4y\,F(x,y),\quad F=T\{:\bar\psi\gamma^\mu\psi A_\mu:_x\,:\bar\psi\gamma^\nu\psi A_\nu:_y\}.
$$

> [!success]- Démonstration des huit termes
> Une contraction boson–fermion est nulle, de même que $\psi\psi$ et $\bar\psi\bar\psi$ (charge). Les contractions internes à un même point sont exclues par l'ordre normal. Restent trois paires possibles :
> $$
> \begin{gathered}\psi_\beta(x)\bar\psi_\eta(y)\to iS_F(x-y)_{\beta\eta},\\[4pt]\psi_\xi(y)\bar\psi_\alpha(x)\to iS_F(y-x)_{\xi\alpha},\\[4pt]A_\mu(x)A_\nu(y)\to i\eta_{\mu\nu}G_F.\end{gathered}
> $$
> D'où $2^3=8$ termes. En écrivant $\gamma^\mu_{\alpha\beta}\gamma^\nu_{\eta\xi}$, $\psi=\psi(x)$ ou $\psi(y)$ selon l'indice :
>
> | contractions | résultat |
> |---|---|
> | aucune | $:\bar\psi_\alpha\psi_\beta\bar\psi_\eta\psi_\xi A_\mu A_\nu:$ |
> | $\beta\eta$ | $iS_F(x-y)_{\beta\eta}:\bar\psi_\alpha\psi_\xi A_\mu A_\nu:$ |
> | $\xi\alpha$ | $-iS_F(y-x)_{\xi\alpha}:\psi_\beta\bar\psi_\eta A_\mu A_\nu:$ |
> | $\gamma$ | $i\eta_{\mu\nu}G_F:\bar\psi_\alpha\psi_\beta\bar\psi_\eta\psi_\xi:$ |
> | $\beta\eta,\xi\alpha$ | $S_F(y-x)_{\xi\alpha}S_F(x-y)_{\beta\eta}:A_\mu A_\nu:$ |
> | $\beta\eta,\gamma$ | $-S_F(x-y)_{\beta\eta}\,\eta_{\mu\nu}G_F:\bar\psi_\alpha\psi_\xi:$ |
> | $\xi\alpha,\gamma$ | $S_F(y-x)_{\xi\alpha}\,\eta_{\mu\nu}G_F:\psi_\beta\bar\psi_\eta:$ |
> | les trois | $iS_F(y-x)_{\xi\alpha}S_F(x-y)_{\beta\eta}\,\eta_{\mu\nu}G_F$ |
>
> La ligne $\beta\eta,\xi\alpha$ vaut $-\mathrm{Tr}[\gamma^\mu\,iS_F(x-y)\,\gamma^\nu\,iS_F(y-x)]$ : chaque **boucle fermionique** apporte un signe $-$.

