---
title: GHD 01 Quantification et champ moyen
tags: [GHD, Lieb-Liniger, Gross-Pitaevskii, Bogoliubov, champ-moyen, seconde-quantification]
---

# GHD 01 — Quantification et champ moyen

> [!abstract] En bref
> - On définit le hamiltonien de Lieb–Liniger (LL) $H_N=-\tfrac12\sum\partial_j^2+c\sum_{j<l}\delta(x_j-x_l)$ comme opérateur auto-adjoint (forme quadratique, borne relative nulle) et on en déduit la **condition de saut** qui mène à l'ansatz de Bethe ([[GHD 02 Ansatz de Bethe et limite thermodynamique]]).
> - Seconde quantification : $H=\int(\tfrac12\partial\psi^\dagger\partial\psi+\tfrac c2\psi^\dagger\psi^\dagger\psi\psi)$, équation de Heisenberg = NLS quantique.
> - Champ moyen à $\gamma=c/n\ll1$ : Gross–Pitaevskii (GP), son, soliton noir, Madelung ; Bogoliubov $\varepsilon_k=\sqrt{\frac{k^2}2(\frac{k^2}2+2cn)}$ ; correction de Lee–Huang–Yang (LHY) 1D $e(\gamma)=\gamma-\frac4{3\pi}\gamma^{3/2}$ ; *ripples*.
> - Conventions fixées : $\hbar=m=1$, $\varepsilon(\theta)=\theta^2/2$, $c=g>0$ **couplage**, $\gamma=c/n$, vitesse du son $c_s=\sqrt{cn}$.

Statuts : **(D)** démontré ci-dessous, **(E)** énoncé de la littérature, **(C)** conjecture/modélisation, **(N)** numérique.

## 1. Le hamiltonien comme opérateur auto-adjoint

Soit $\mathbb T=\mathbb R/L\mathbb Z$, $\mathcal H_N=L^2_{\rm sym}(\mathbb T^N)$, $n=N/L$, $\gamma=c/n$. Le delta n'est pas borné ; on passe par la forme
$$q(\psi)=\tfrac12\sum_j\|\partial_j\psi\|^2+c\sum_{j<l}\big\|\psi|_{x_j=x_l}\big\|^2_{L^2(\mathbb T^{N-1})},\qquad D(q)=H^1_{\rm sym}(\mathbb T^N).$$

**Lemme (trace) (D).** $\forall\varepsilon>0$ : $\|\psi|_{x_j=x_l}\|^2\le\varepsilon\|\partial_j\psi\|^2+(\tfrac1L+\tfrac1\varepsilon)\|\psi\|^2$.

**Théorème (D).** $q$ est fermée, positive ; il existe un unique opérateur auto-adjoint $H_N\ge0$ de forme $q$, à résolvante compacte (spectre discret).
*Schéma* : le lemme donne une borne relative **nulle** du contact par rapport à l'énergie cinétique, donc $q\simeq\|\cdot\|_{H^1}^2$ (KLMN ou simple équivalence de normes, le contact étant positif) ; Rellich $\Rightarrow$ résolvante compacte.

**Proposition (condition de saut) (D).** Si $\psi\in D(H_N)$, $\psi$ est continue, $H^2$ hors des diagonales, et
$$\big[(\partial_j-\partial_l)\psi\big]_{x_j-x_l=0^-}^{x_j-x_l=0^+}=2c\,\psi|_{x_j=x_l}.$$
Réciproquement toute $\psi\in H^1_{\rm sym}$, $H^2$ par morceaux, avec ce saut, est dans $D(H_N)$ et $H_N\psi=-\frac12\Delta\psi$ hors des diagonales.
*Schéma* : $r=x_j-x_l$, $-\frac12(\partial_j^2+\partial_l^2)=-\frac14\partial_R^2-\partial_r^2$, $\partial_r=\frac12(\partial_j-\partial_l)$ ; l'intégration par parties en $r$ laisse un terme de bord qui doit compenser le terme de contact : $[\partial_r\psi]_{0^-}^{0^+}=c\,\psi|_{r=0}$.

**Bornes (D).** $E_0(N,L)\le\frac{cN(N-1)}{2L}$ (essai $\psi\equiv L^{-N/2}$) et $c\mapsto E_0$ croissante. Avec $E_0/L\to\frac12n^3e(\gamma)$ : $e(\gamma)\le\gamma$ et $e(\gamma)\le\pi^2/3$ (limite $c\to\infty$, [[GHD 02 Ansatz de Bethe et limite thermodynamique]]).

**Positivité (E, preuve partielle).** Le fondamental est non dégénéré et peut être pris $>0$ : $q(|\psi|)\le q(\psi)$ donne $\ge0$ ; la stricte positivité vient de la positivité améliorante de $e^{-tH}$ (Reed–Simon XIII.44, non reproduit).

> [!success]- Preuve du lemme de trace et du théorème
> Pour $f\in H^1(\mathbb T)$ : $|f(x)|^2=|f(y)|^2+\int_y^x(|f|^2)'\le|f(y)|^2+2\|f\|\|f'\|$. Moyenne en $y$ :
> $$\sup|f|^2\le\frac{\|f\|^2}L+2\|f\|\|f'\|\le\frac{\|f\|^2}L+\varepsilon\|f'\|^2+\frac{\|f\|^2}\varepsilon.$$
> On l'applique en $x_j$ à $(x_i)_{i\ne j}$ fixés ($|\psi|_{x_j=x_l}|\le\sup_{x_j}|\psi|$) puis on intègre sur les autres variables.
>
> Fermeture : $0\le q-q_0\le\frac12\sum\|\partial_j\psi\|^2\cdot(\text{petit})+C\|\psi\|^2$ avec $q_0=\frac12\sum\|\partial_j\psi\|^2$ ; donc $q+\|\cdot\|^2$ est équivalente à la norme $H^1$. Le théorème de représentation des formes fermées positives donne $H_N$.

## 2. Seconde quantification

Espace de Fock $\mathcal F=\bigoplus_N\mathcal H_N$, $[\psi(x),\psi^\dagger(y)]=\delta(x-y)$ (voir [[QFT 04 Espace de Fock CCR CAR]]).

**Proposition (D).** La forme de $H=\int_{\mathbb T}\big(\tfrac12\partial\psi^\dagger\partial\psi+\tfrac c2\psi^\dagger\psi^\dagger\psi\psi\big)dx$ restreinte à $\mathcal H_N$ est $q_N$ ; $[H,\hat N]=0$ avec $\hat N=\int\psi^\dagger\psi$.
*Idée* : $\psi^\dagger(x)\psi^\dagger(y)\psi(y)\psi(x)=\sum_{j\ne l}\delta(x-x_j)\delta(y-x_l)$ sur $\mathcal H_N$, donc le terme quartique vaut $\frac c2\sum_{j\ne l}\delta(x_j-x_l)=c\sum_{j<l}\delta$.

**Modes (D).** Avec $a_k=L^{-1/2}\int\psi e^{-ikx}$ :
$$H=\sum_k\frac{k^2}2a_k^\dagger a_k+\frac c{2L}\sum_{k_1+k_2=k_3+k_4}a^\dagger_{k_1}a^\dagger_{k_2}a_{k_3}a_{k_4},\quad \hat P=\sum_kk\,a_k^\dagger a_k.$$
L'équation de Heisenberg est la **NLS quantique** $i\partial_t\psi=-\frac12\psi''+c\,\psi^\dagger\psi\psi$ ($[\psi,\tfrac c2\int\psi^\dagger\psi^\dagger\psi\psi]=c\,\psi^\dagger\psi\psi$).

> [!info]- Pourquoi deux quantifications ; limite de champ moyen
> La première quantification donne le sens analytique (domaine, saut) $\Rightarrow$ Bethe ; la seconde fournit les $a_k$ (Bogoliubov, §6) et le formalisme de champ de la QISM ([[GHD 03 Integrabilite Lax et QISM]]).
> Quand $N\to\infty$ avec $cN$ fixé et un état initial condensé, la matrice densité à un corps suit GP (en 1D delta : Adami–Bardos–Golse–Teta, **E**). Le régime $\gamma$ fixé relève au contraire de Bethe.

## 3. Gross–Pitaevskii (ordre 1)

$\mathcal E[\Psi]=\int_{\mathbb T}\big(\frac12|\Psi'|^2+\frac c2|\Psi|^4\big)$ sous $\int|\Psi|^2=N$ ; équation d'Euler–Lagrange $-\frac12\Psi''+c|\Psi|^2\Psi=\mu\Psi$ ; dynamique $i\Psi_t=-\frac12\Psi''+c|\Psi|^2\Psi$ (NLS défocalisante).

| Résultat (D) | Énoncé |
|---|---|
| Fondamental | minimiseurs = constantes $\sqrt n\,e^{i\alpha}$ ; $\mathcal E_{\min}=cN^2/2L$, $\mu=cn$ ; donc $e(\gamma)\simeq\gamma$ |
| Linéarisation | $\Psi=\sqrt n e^{-icnt}(1+\delta)$ : $\omega^2=\varepsilon_k^2=\frac{k^2}2(\frac{k^2}2+2cn)$, $c_s=\sqrt{cn}$ |
| Soliton noir | $\Psi=\sqrt n\tanh(\sqrt{cn}\,x)$ résout l'équation stationnaire sur $\mathbb R$ |
| Madelung | $\Psi=\sqrt ne^{i\varphi}$, $u=\varphi_x$ : $n_t+(nu)_x=0$, $u_t+uu_x+cn_x=\frac12\partial_x\big(\frac{(\sqrt n)_{xx}}{\sqrt n}\big)$ |

Sans pression quantique : Euler de pression $p=cn^2/2$, $c_s^2=p'(n)=cn$, invariants de Riemann $r_\pm=u\pm2\sqrt{cn}$ de vitesses $u\pm\sqrt{cn}$. C'est ce que reproduit la GHD à $T=0$ et couplage faible ([[GHD 06 Hydrodynamique generalisee]]).

> [!success]- Preuves (GP, linéarisation, soliton, Madelung)
> *Minimiseur.* Cauchy–Schwarz $\int|\Psi|^4\ge N^2/L$ (égalité ssi $|\Psi|$ const) et $\int|\Psi'|^2\ge0$ (égalité ssi $\Psi'=0$) : simultané pour les constantes.
>
> *Linéarisation.* À gauche $i\partial_t\Psi=\sqrt ne^{-icnt}[cn(1+\delta)+i\dot\delta]$ ; à droite $|1+\delta|^2(1+\delta)=1+2\delta+\bar\delta+O(\delta^2)$. D'où $i\dot\delta=-\frac12\delta''+cn(\delta+\bar\delta)$. Avec $\delta=a+ib$ :
> $$\dot a=-\tfrac12b'',\qquad-\dot b=-\tfrac12a''+2cn\,a.$$
> En Fourier $\dot a=\frac{k^2}2b$, $\dot b=-(\frac{k^2}2+2cn)a$, donc $\ddot a=-\frac{k^2}2(\frac{k^2}2+2cn)a$.
>
> *Soliton.* $\Psi=\sqrt n\tanh(ax)$ : $-\frac12\Psi''=a^2\sqrt n(\tanh-\tanh^3)$ ; l'équation devient $a^2(\tanh-\tanh^3)+cn\tanh^3=cn\tanh$, vraie ssi $a^2=cn$.
>
> *Madelung.* On divise GP par $e^{i\varphi}$ : partie imaginaire = conservation de $n$ ; partie réelle $-\varphi_t=\frac12\varphi_x^2+cn-\frac12\frac{(\sqrt n)_{xx}}{\sqrt n}$, puis $\partial_x$. Pour Euler, $r_\pm=u\pm\int c_s\,dn/n=u\pm2\sqrt{cn}$ et $\partial_tr_\pm+(u\pm c_s)\partial_xr_\pm=0$.

## 4. Bogoliubov

Soit $A_k=\frac{k^2}2+cn$. On écrit $N_0=N-\sum_{k\ne0}a_k^\dagger a_k$ et on garde l'ordre $\le2$ en $a_{k\ne0}$ (troncature **formelle**).

**Théorème (D, identité algébrique exacte pour $H$ tronqué).**
$$H\simeq\frac{cN^2}{2L}+\sum_{k\ne0}\Big[A_ka_k^\dagger a_k+\frac{cn}2(a_k^\dagger a_{-k}^\dagger+a_ka_{-k})\Big]=E_B+\sum_{k\ne0}\varepsilon_kb_k^\dagger b_k,$$
avec $a_k=u_kb_k-v_kb_{-k}^\dagger$, $u_k=\cosh\theta_k$, $v_k=\sinh\theta_k$, $\tanh2\theta_k=cn/A_k$, 
$$\varepsilon_k=\sqrt{A_k^2-c^2n^2}=\sqrt{\tfrac{k^2}2\big(\tfrac{k^2}2+2cn\big)},\qquad E_B=\frac{cN^2}{2L}+\frac12\sum_{k\ne0}(\varepsilon_k-A_k).$$

> [!success]- Preuve (troncature et diagonalisation)
> *Troncature.* Par conservation de l'impulsion, aucun terme n'a exactement trois indices nuls. Quatre indices nuls : $\frac c{2L}N_0(N_0-1)$. Deux indices nuls : $\frac c{2L}N_0\big[4\sum a_k^\dagger a_k+\sum(a_k^\dagger a_{-k}^\dagger+a_ka_{-k})\big]$ (le 4 compte le choix du zéro parmi créateurs/annihilateurs). Avec $N_0=N-\sum a^\dagger a$ : $\frac c{2L}N_0^2\to\frac{cN^2}{2L}-cn\sum a_k^\dagger a_k$, d'où le coefficient $\frac{k^2}2+2cn-cn=A_k$.
>
> *Diagonalisation.* Pour la paire $\pm k$ (mêmes $u,v$) et $N_k=b_k^\dagger b_k$ :
> $$a_k^\dagger a_k+a_{-k}^\dagger a_{-k}=(u^2+v^2)(N_k+N_{-k})+2v^2-2uv(b_k^\dagger b_{-k}^\dagger+b_kb_{-k}),$$
> $$a_k^\dagger a_{-k}^\dagger+a_ka_{-k}=(u^2+v^2)(b_k^\dagger b_{-k}^\dagger+b_kb_{-k})-2uv(N_k+N_{-k}+1).$$
> Les termes hors diagonale s'annulent ssi $cn(u^2+v^2)=2uvA_k$, i.e. $\tanh2\theta=cn/A$ ; alors $\cosh2\theta=A/\varepsilon$, $\sinh2\theta=cn/\varepsilon$, coefficient de $N_k+N_{-k}$ : $A\cosh2\theta-cn\sinh2\theta=\varepsilon$, constante : $A(\cosh2\theta-1)-cn\sinh2\theta=\varepsilon-A$. Somme sur les paires $=\frac12\sum_{k\ne0}$. (Recalculé ici : identités vérifiées à la main.)

> [!warning]- Statut : la troncature n'est pas justifiée
> Le théorème est exact pour le hamiltonien tronqué ; la justification mathématique de la troncature existe pour d'autres régimes (Seiringer ; Lewin–Nam–Serfaty–Solovej ; Boccato–Brennecke–Cenatiempo–Schlein) mais pas, à notre connaissance, en 1D à $\gamma\ll1$ (**C**). Les comparaisons exactes avec Bethe (§7) en tiennent lieu.

**Déplétion et quasi-condensat (D, gaussien).** $\langle a_k^\dagger a_k\rangle=v_k^2=\frac12(\frac{A_k}{\varepsilon_k}-1)\simeq\frac{\sqrt{cn}}{2|k|}$ : $\sum_kv_k^2\sim\ln L$, **pas de condensat de Bose–Einstein** à $T=0$ en 1D. Variance de phase $\langle(\varphi(x)-\varphi(0))^2\rangle\simeq\frac{c_s}{\pi n}\ln x$ et
$$g_1(x)=\langle\psi^\dagger(x)\psi(0)\rangle\sim x^{-1/2K},\qquad K=\frac{\pi n}{c_s}\overset{\rm Bog.}{=}\frac\pi{\sqrt\gamma}.$$
Accord avec le liquide de Luttinger de Haldane ; à $c\to\infty$ : $c_s=\pi n$, $K=1$, exposant $\frac12$ (Tonks–Girardeau). Voir [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]] pour le parallèle avec les phonons.

## 5. Ordre 2 : correction de Lee–Huang–Yang en 1D

**Théorème (D).** Pour $s=cn$ : $\displaystyle\int_{\mathbb R}\big(\varepsilon_k-\tfrac{k^2}2-s\big)dk=-\tfrac83s^{3/2}$. Donc
$$\frac{E_B-cN^2/2L}{L}\to-\frac2{3\pi}(cn)^{3/2},\quad\frac EN=\frac{cn}2\Big(1-\frac{4}{3\pi}\sqrt\gamma\Big),\quad e(\gamma)=\gamma-\frac4{3\pi}\gamma^{3/2},$$
$$\mu=cn\Big(1-\frac{\sqrt\gamma}\pi\Big),\qquad c_s^2=n\,\partial_n\mu=cn\Big(1-\frac{\sqrt\gamma}{2\pi}\Big),\qquad c_s=\sqrt{cn}\Big(1-\frac{\sqrt\gamma}{4\pi}\Big).$$

> [!success]- Calcul de l'intégrale
> L'intégrande décroît en $-s^2/2k^2$ : convergente. Avec $k=2\sqrt s\,t$ : $\varepsilon_k=2s|t|\sqrt{1+t^2}$, $\frac{k^2}2=2st^2$, donc l'intégrale vaut $4s^{3/2}I_0$, $I_0=\int_0^\infty(2t\sqrt{1+t^2}-2t^2-1)dt$. Primitive : $\frac23(1+t^2)^{3/2}-\frac23t^3-t\to0$ à l'infini (car $(1+t^2)^{3/2}=t^3+\frac32t+O(1/t)$), $=\frac23$ en $0$ : $I_0=-\frac23$. Puis $\frac1L\cdot\frac12\sum_k\to\frac12\int\frac{dk}{2\pi}$ donne $-\frac1{4\pi}\frac83s^{3/2}=-\frac2{3\pi}s^{3/2}$. Dérivations en $n$ de $E/L=\frac c2n^2-\frac2{3\pi}c^{3/2}n^{3/2}$ pour $\mu$ et $c_s^2=n\mu'$.

> [!question]- Piste : GP effectif à l'ordre 2 (C)
> Dans l'approximation de densité locale on peut proposer $i\Psi_t=-\frac12\Psi''+\big(c|\Psi|^2-\frac{c^{3/2}}\pi|\Psi|\big)\Psi$, d'équation d'état $e(n)=\frac c2n^2-\frac2{3\pi}c^{3/2}n^{3/2}$. C'est une **modélisation** : le théorème ne la justifie pas, mais elle est testable exactement via Bethe (§7).

## 6. Density ripples (détente libre)

**Linéarisation (D).** $\Psi_0=\sqrt n(1+\frac12d+i\phi)$, $d=\delta n/n$. Après évolution libre $i\partial_t\Psi=-\frac12\Psi''$ pendant $t$ :
$$\delta n_k(t)=\delta n_k\cos\frac{k^2t}2+2n\,\phi_k\sin\frac{k^2t}2 .$$

**Corrélations de Bogoliubov (D).** Fluide quadratique $H=\int[\frac n2(\partial\phi)^2+\frac c2\delta n^2+\frac1{8n}(\partial\delta n)^2]$, $[\delta n(x),\phi(y)]=i\delta(x-y)$ ; par mode, oscillateur de coefficients $A=nk^2$, $B=c+\frac{k^2}{4n}$, $\sqrt{AB}=\varepsilon_k$, d'où
$$\frac{\langle|\delta n_k|^2\rangle}{nL}=\frac{k^2}{2\varepsilon_k},\qquad\frac{\langle|\phi_k|^2\rangle}L=\frac{\varepsilon_k}{2nk^2},\qquad\text{covariance croisée nulle.}$$

**Facteur de structure après détente (D).**
$$S_t(k)=\frac{k^2}{2\varepsilon_k}\cos^2\frac{k^2t}2+\frac{2\varepsilon_k}{k^2}\sin^2\frac{k^2t}2 .$$
Pour $c\to0$, $S_t\equiv1$ (bruit de grenaille) ; à bas $k$ les ripples sont dominés par les **fluctuations de phase** ($\frac{2\sqrt{cn}}{|k|}\sin^2$). Version linéaire gaussienne de l'effet de ripples (Imambekov *et al.*, **E**) ; le traitement non linéaire exact n'est pas repris.

## 7. Cohérence avec Bethe (validation)

| Grandeur | GP (ordre 1) | Bogoliubov (ordre 2) | Bethe exact |
|---|---|---|---|
| $e(\gamma)$ | $\gamma$ | $\gamma-\frac4{3\pi}\gamma^{3/2}$ | $+(\frac16-\frac1{\pi^2})\gamma^2+\dots$ |
| $\mu/cn$ | $1$ | $1-\sqrt\gamma/\pi$ | $\partial_n(E/L)$ |
| $c_s/\sqrt{cn}$ | $1$ | $1-\sqrt\gamma/4\pi$ | $v^{\rm eff}(K)$ |

**Vérifications (N), refaites indépendamment** (équation de Lieb discrétisée Gauss–Legendre, voir [[GHD 11 Validation numerique et errata]]) :
- $\frac1{4\pi}\int(\varepsilon_k-\frac{k^2}2-1)dk=-0{,}21220659\ldots$ contre $-\frac2{3\pi}=-0{,}21220659\ldots$ ✔.
- $v^{\rm eff}(K)/\sqrt{cn}-1=-2{,}520\cdot10^{-3},-7{,}99\cdot10^{-3},-2{,}55\cdot10^{-2}$ contre $-\sqrt\gamma/4\pi=-2{,}516\cdot10^{-3},-7{,}96\cdot10^{-3},-2{,}52\cdot10^{-2}$ pour $\gamma=10^{-3},10^{-2},10^{-1}$ ✔ (la correction LHY est donc confirmée par l'ansatz de Bethe).
- Troncature à trois termes de $e(\gamma)$ : erreurs $-1{,}6\cdot10^{-8}$ ($\gamma=10^{-2}$), $-5{,}2\cdot10^{-6}$ ($\gamma=10^{-1}$) ✔ ; à $\gamma=10^{-3}$ la source donne $-2{,}6\cdot10^{-10}$ (ma grille $M=400$ est trop grossière pour ce cas : non recoupé).
- Détente libre linéarisée : écart $2{,}4\cdot10^{-6}$ pour une amplitude $10^{-5}$ (valeur de la source, non relancée).

## Voir aussi
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]] : solution exacte, demi-cercle de Lieb = Thomas–Fermi des rapidités.
- [[GHD 03 Integrabilite Lax et QISM]] : paire de Lax de la NLS dont GP est la limite classique.
- [[GHD 06 Hydrodynamique generalisee]] : réduction GHD $\to$ Euler/GP.
- [[QFT 02 Oscillateur et phonons]], [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]], [[Maths 02 Operateurs et theorie spectrale]] (formes quadratiques, KLMN), [[Maths 05 Fourier et mecanique quantique]].
- [[GHD 05 Fluctuations]] : fluctuations exactes (Bethe) à comparer aux fluctuations gaussiennes de Bogoliubov.

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur mathématique détectée dans les sections 1–2 du cours (tout recalculé : lemme de trace, saut, GP, linéarisation, soliton, Madelung, Bogoliubov, LHY, ripples). Points d'attention :
> 1. **Conventions** (errata n°8 de la thèse) : la thèse utilise tantôt $\varepsilon=\theta^2$, $c=g/2$, tantôt $\varepsilon=\theta^2/2$, $c=g$, et note $c$ aussi la vitesse du son. Ici : $\varepsilon=\theta^2/2$, $c=g$, vitesse du son $c_s=\sqrt{cn}$.
> 2. **Densité de rapidités de couplage faible** (errata n°2) : la thèse écrivait $\rho=\frac1{\pi Q^2}\sqrt{Q^2-k^2}$ (intègre à $\frac12$) avec $\alpha=m/\hbar^2n$ ; la bonne forme est $\rho=\frac1{2\pi c}\sqrt{K^2-k^2}$, $K=2\sqrt{cn}$ (voir [[GHD 02 Ansatz de Bethe et limite thermodynamique]]).
> 3. **Statut** : la troncature de Bogoliubov en 1D, le « GP effectif » LHY et la positivité stricte du fondamental sont marqués (C)/(E), non démontrés.
> 4. Dans la preuve de la proposition de sauts de la source, le signe du terme de bord est écrit $-\int\bar\varphi[\partial_r\psi]$ ; le résultat final (saut $=+c\psi$) est correct, et il est cohérent avec $B/A=\frac{q-ic}{q+ic}$ de [[GHD 02 Ansatz de Bethe et limite thermodynamique]].
