---
title: "QFT 04 : Espace de Fock, CCR et CAR"
tags: [qft, fock, ccr, car, seconde-quantification, weyl, stone-von-neumann, bosons, fermions]
---

# Espace de Fock sans coordonnées : CCR et CAR

> [!abstract] En bref
> À partir d'un seul espace de Hilbert à une particule $\mathfrak h$ : $\mathcal F_\pm(\mathfrak h)=\bigoplus_nS_\pm\mathfrak h^{\otimes n}$, opérateurs $a(f),a^\dagger(f)$ avec $[a(f),a^\dagger(g)]_\mp=\langle f,g\rangle$.
> Bornes : bosons $\|a(f)\Psi\|\le\|f\|\|N^{1/2}\Psi\|$ (non bornés), fermions $\|a(f)\|=\|f\|$.
> Seconde quantification $d\Gamma(A)=\sum A_{ij}a_i^\dagger a_j$, $\Gamma(U)=U^{\otimes n}$ ; champs de Weyl, non-unicité des représentations en dimension infinie.
> Les phonons ([[QFT 02 Oscillateur et phonons]]) et le champ scalaire ([[QFT 03 Ligne continue et champ scalaire]]) sont $\hat H=d\Gamma(\omega)$ (+ constante). Suite fermionique : [[QFT 06 Champ de Dirac]].

## 1. Construction

$\mathfrak h$ Hilbert, $S_\pm=\frac1{n!}\sum_{\sigma\in\mathfrak S_n}(\pm1)^{|\sigma|}U_\sigma$ (projecteur de symétrisation $+$ / antisymétrisation $-$), $U_\sigma(f_1\otimes\cdots\otimes f_n)=f_{\sigma^{-1}(1)}\otimes\cdots\otimes f_{\sigma^{-1}(n)}$.

> [!note] Définition
> $\mathcal F_\pm(\mathfrak h)=\bigoplus_{n\ge0}S_\pm\mathfrak h^{\otimes n}$, $\mathfrak h^{\otimes0}=\mathbb C\Omega$ (vide). $\mathcal D$ = vecteurs à nombre fini de particules. Pour $f\in\mathfrak h$ :
> $$a^\dagger(f)\Psi_n=\sqrt{n+1}\,S_\pm(f\otimes\Psi_n),\qquad a(f)\Psi_n=\sqrt n\,(\langle f|\otimes\mathbf 1)\Psi_n,\qquad a(f)\Omega=0 .$$
> $a^\dagger$ est $\mathbb C$-linéaire en $f$, $a$ antilinéaire ; adjoints l'un de l'autre sur $\mathcal D$. $N\Psi_n=n\Psi_n$.

> [!note] Théorème (CCR/CAR)
> Sur $\mathcal D$ :
> | | bosons ($+$) | fermions ($-$) |
> |---|---|---|
> | relation | $[a(f),a^\dagger(g)]=\langle f,g\rangle$ | $\{a(f),a^\dagger(g)\}=\langle f,g\rangle$ |
> | | $[a(f),a(g)]=0$ | $\{a(f),a(g)\}=0$ |
> | norme | $\|a(f)\Psi\|\le\|f\|\|N^{1/2}\Psi\|$, $\|a^\dagger(f)\Psi\|\le\|f\|\|(N+1)^{1/2}\Psi\|$ | $\|a(f)\|=\|a^\dagger(f)\|=\|f\|$ |

*Schéma* : $a(f)a^\dagger(g)\Psi_n=(n+1)\langle f|\!\otimes\!\mathbf 1\,S_\pm(g\otimes\Psi_n)$ ; développer $S_\pm$ selon la position de $g$ : le terme où $g$ est en première place donne $\langle f,g\rangle\Psi_n$, les $n$ autres donnent $\pm\,a^\dagger(g)a(f)\Psi_n$. Donc $a(f)a^\dagger(g)\mp a^\dagger(g)a(f)=\langle f,g\rangle$. $[a,a]=0$ vient de la (anti)symétrie. Fermions : $a^2=0$ et $\{a,a^\dagger\}=\|f\|^2$ donnent $(a^\dagger a)^2=\|f\|^2a^\dagger a$, donc $\|a(f)\|^2=\|f\|^2$.

**Vérifié numériquement** (mon script `vchk/qft1/fock.py` : $\mathfrak h=\mathbb C^3$, $n\le3$, états aléatoires dans $S_\pm\mathfrak h^{\otimes n}$, $f,g$ complexes) : $\|a(f)a^\dagger(g)\mp a^\dagger(g)a(f)-\langle f,g\rangle\|\le3\cdot10^{-15}$ (bosons et fermions) et $\|a(f)a(g)\mp a(g)a(f)\|\le5\cdot10^{-16}$ ; la convention est donc bien « $\langle f,g\rangle$ antilinéaire en $f$ ».

> [!success]- Base de nombres d'occupation, Pauli
> $(e_i)$ base orthonormée de $\mathfrak h$, $a_i=a(e_i)$ : les $\prod_i(a_i^\dagger)^{n_i}\Omega/\sqrt{n_i!}$ forment une base orthonormée. Fermions : $(a_i^\dagger)^2=0$ donc $n_i\in\{0,1\}$ (Pauli). Cas $\mathfrak h=\mathbb C$ : on retrouve l'oscillateur ($|n\rangle$, $a|n\rangle=\sqrt n|n-1\rangle$) de [[QFT 02 Oscillateur et phonons]] ; pour les fermions, $\mathcal F_-(\mathbb C)=\mathbb C^2$ ($\Omega$, $a^\dagger\Omega$).

> [!info]- Pourquoi les bosons ne sont pas bornés
> $a(e)|n\rangle=\sqrt n|n-1\rangle$ : $\|a\|\ge\sqrt n$ pour tout $n$. On travaille donc sur $\mathcal D$ (ou sur le domaine de $N^{1/2}$) et on utilise l'estimation $\|a(f)\Psi\|\le\|f\|\|N^{1/2}\Psi\|$, preuve : $\|a(f)\Psi_n\|^2=n\|(\langle f|\otimes1)\Psi_n\|^2\le n\|f\|^2\|\Psi_n\|^2$.

## 2. Seconde quantification d'opérateurs

> [!note] $d\Gamma$ et $\Gamma$
> $A$ opérateur à une particule : $d\Gamma(A)|_{\mathfrak h^{\otimes n}}=\sum_{j=1}^n\mathbf 1\otimes\cdots\otimes A_{(j)}\otimes\cdots\otimes\mathbf 1$ ; $U$ unitaire : $\Gamma(U)|_{\mathfrak h^{\otimes n}}=U^{\otimes n}$. Alors $\Gamma(e^{itA})=e^{it\,d\Gamma(A)}$, $N=d\Gamma(\mathbf 1)$.
> Si $A_{ij}=\langle e_i,Ae_j\rangle$ : $d\Gamma(A)=\sum_{ij}A_{ij}\,a_i^\dagger a_j$ sur $\mathcal D$ ; pour un potentiel à deux corps, $d\Gamma^{(2)}(V)=\frac12\sum V_{ij,kl}\,a_i^\dagger a_j^\dagger a_la_k$ avec $V_{ij,kl}=\langle e_ie_j|V|e_ke_l\rangle$.
> $\mathfrak h=L^2(\mathbb R^d)$, $a(x)=a(\delta_x)$ : $[a(x),a^\dagger(y)]=\delta(x-y)$ (bosons), $d\Gamma(-\frac{\Delta}{2m})=\int a^\dagger(x)(-\frac{\Delta}{2m})a(x)dx$.

*Preuve* : sur $a^\dagger_{i_1}\cdots a^\dagger_{i_n}\Omega$ les deux membres agissent par $A$ sur chaque facteur ($a_i^\dagger a_j$ envoie $e_j$ sur $e_i$, laisse les autres, par le théorème CCR/CAR).

**Exemple** : le gaz de Bose avec contact, $H=\int\big(\frac1{2m}\partial a^\dagger\partial a+\frac c2a^\dagger a^\dagger aa\big)dx$ (Lieb–Liniger) est de cette forme ; $[N,H]=0$. Voir [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]], [[GHD 01 Quantification et champ moyen]].

> [!example]- Phonons et champ scalaire comme $d\Gamma(\omega)$
> Phonons de la chaîne cyclique : $\hat H=d\Gamma(\omega)+E_0+\frac{P_0^2}{2m}$ avec $\mathfrak h=\mathbb C^{N-1}\simeq\ell^2(\{k\ne0\})$, $a_k=a(e_k)$, $\omega=\mathrm{diag}(\omega_k)$, $E_0=\frac12\sum_{k\ne0}\hbar\omega_k$ (le mode $k=0$ est une particule libre, hors de $\mathfrak h$). Champ scalaire : $\hat H=d\Gamma(\omega)$ avec $\mathfrak h=L^2(\mathbb R^3,d^3k/(2\pi)^3)$, $\omega(k)=\sqrt{k^2+m^2}$ après ordre normal. Formulation « sans coordonnées » de Piron : on ne donne que $\mathfrak h$ et l'hamiltonien à une particule.

> [!warning]- Correction : $\mathfrak h=\mathbb C^N$ pour les phonons
> **Source** (c07, dernière sous-section) : « $\mathfrak h=\mathbb C^N\simeq\ell^2(\text{zone de Brillouin})$ et $a_k=a(e_k)$ » avec $\hat H=d\Gamma(\omega)+E_0$.
> **Incohérent** : $\omega_{k=0}=0$ et le mode $k=0$ n'a pas d'opérateur $a_0$ (pas d'oscillateur, c'est le centre de masse, cf. théorème des phonons). Les $a_k$ n'existent que pour $k\ne0$ : $\mathfrak h=\mathbb C^{N-1}$ et il reste le terme libre $\frac{P_0^2}{2m}$ à ajouter, ce que la formule $d\Gamma(\omega)+E_0$ omet. Corrigé ci-dessus.

## 3. Champs de Weyl

> [!note] Théorème (cas bosonique)
> $\varphi(f)=\frac1{\sqrt2}(a(f)+a^\dagger(f))$ est essentiellement autoadjoint sur $\mathcal D$ (Nelson ; Reed–Simon II, X.41 cité de mémoire, non vérifié). Les opérateurs de Weyl $W(f)=e^{i\varphi(f)}$ vérifient
> $$[\varphi(f),\varphi(g)]=i\,\mathrm{Im}\langle f,g\rangle,\qquad W(f)W(g)=e^{-\frac i2\mathrm{Im}\langle f,g\rangle}\,W(f+g).$$
> Représentation irréductible des relations de Weyl, unique (à équivalence unitaire) si $\dim\mathfrak h<\infty$ (Stone–von Neumann), non unique si $\dim\mathfrak h=\infty$.

*Clé de la preuve d'autoadjonction* : $\|\varphi(f)\Psi\|\le\sqrt2\|f\|\|(N+1)^{1/2}\Psi\|$ (somme des deux bornes ci-dessus, $\frac{2}{\sqrt2}$). *Phase de Weyl* : BCH $e^Ae^B=e^{A+B}e^{[A,B]/2}$ avec $A=i\varphi(f)$, $B=i\varphi(g)$, $[A,B]=-i\,\mathrm{Im}\langle f,g\rangle$. **Vérifié numériquement** ($\mathfrak h=\mathbb C^3$, niveau $n=1$) : $[\varphi(f),\varphi(g)]\Psi=i\,\mathrm{Im}\langle f,g\rangle\Psi$ à $1{,}4\cdot10^{-15}$ (les composantes qui changent de niveau se compensent).

La non-unicité en dimension infinie est la source du « choix du vide » et du théorème de Haag ([[QFT 07 Matrice S et diffusion]]). Cadre mathématique des opérateurs non bornés : [[Maths 02 Operateurs et theorie spectrale]] ; relations de Weyl pour $(X,P)$ : [[Maths 05 Fourier et mecanique quantique]].

> [!question]- Piste : Fock et espaces de nombres d'occupation
> $\mathcal F_+(\mathfrak h)\simeq\bigotimes_i\mathcal F_+(\mathbb C)$ (produit tensoriel infini restreint) pour une base $(e_i)$ ; cela explique pourquoi une famille de modes indépendants est un produit d'oscillateurs. Le statut de ce produit en dimension infinie (choix de la suite de référence $\Omega$) est précisément le point de non-unicité ci-dessus ; non démontré ici.

## 4. Récapitulatif

| Objet | Bosons | Fermions |
|---|---|---|
| Espace | $S_+\mathfrak h^{\otimes n}$ | $S_-\mathfrak h^{\otimes n}$ (= $\Lambda^n\mathfrak h$) |
| Relations | $[a_i,a_j^\dagger]=\delta_{ij}$ | $\{a_i,a_j^\dagger\}=\delta_{ij}$ |
| Occupation | $n_i\in\mathbb N$ | $n_i\in\{0,1\}$ |
| Bornes | $a$ non borné | $\|a(f)\|=\|f\|$ |
| Hamiltonien libre | $\sum\omega_ia_i^\dagger a_i=d\Gamma(\omega)$ | idem |
| Champ | $\varphi(f)$ essent. autoadj., Weyl | $a(f)+a^\dagger(f)$ borné, Clifford |

## Voir aussi

- [[QFT 02 Oscillateur et phonons]] : cas $\mathfrak h=\mathbb C$ et $\mathbb C^{N-1}$.
- [[QFT 03 Ligne continue et champ scalaire]] : $\mathfrak h=L^2(\mathbb R^3)$, champ réel/chargé.
- [[QFT 05 Electromagnetisme et photons]] (photons, états cohérents $=W(f)\Omega$), [[QFT 06 Champ de Dirac]] (CAR), [[QFT 07 Matrice S et diffusion]] (espace de Fock asymptotique).
- [[Maths 01 Algebre lineaire et Hilbert]] (produits tensoriels), [[Maths 08 Groupes et algebres de Lie]] ($\Gamma(U)$ et représentations), [[00 Index]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **$\mathfrak h=\mathbb C^N$ pour les phonons** (c07) : les $a_k$ n'existent que pour $k\ne0$ ; $\mathfrak h=\mathbb C^{N-1}$ et le terme libre $P_0^2/2m$ manquait dans $\hat H=d\Gamma(\omega)+E_0$ (non listé dans l'errata ; lié à l'errata n°10).
> 2. **Borne de $a^\dagger$ pour les bosons** absente du théorème CCR, mais utilisée dans la remarque sur $\varphi(f)$ (avec $(N+1)^{1/2}$) : ajoutée (omission, pas erreur de calcul).
> 3. **Convention** : $\langle f,g\rangle$ antilinéaire en $f$, ce qui est nécessaire pour que $a(f)$ soit antilinéaire ; vérifiée numériquement (CCR, CAR, commutateur de Weyl).
> 4. Les références Reed–Simon X.41 et le théorème de Nelson sont cités sans lecture (non vérifié) ; unicité/non-unicité de Stone–von Neumann citée sans preuve.
