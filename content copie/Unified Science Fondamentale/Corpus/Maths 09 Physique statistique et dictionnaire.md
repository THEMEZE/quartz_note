---
title: "Maths 09 : Physique statistique et dictionnaire math–physique"
tags: [maths, physique-statistique, entropie, klein, gibbs, dictionnaire, synthèse, parcours, errata]
---

# Physique statistique, dictionnaire math–physique, parcours de lecture

> [!abstract] En bref
> **Partie A** : états mixtes (opérateurs densité), entropie de von Neumann, inégalité de Klein, principe d'entropie maximale $\Rightarrow$ Gibbs, statistiques de Fermi–Dirac / Bose–Einstein. **Partie B** : dictionnaire math–physique, tableau des opérateurs (domaines, spectres), carte des dépendances, tableau des théorèmes. **Partie C** : parcours de lecture dans tout le vault (Maths, QFT, GHD).
> Corrections : « état stationnaire = fonction de $H$ » (faux), fin de la preuve de Klein (inégalité, pas égalité), existence de $\beta$, précisions sur Ingham et $H_{\rm osc}$.

## A. Physique statistique

### A1. États mixtes

État = opérateur densité $\rho=\rho^*\ge0$, $\mathrm{tr}\rho=1$ (à trace) ; compact autoadjoint, donc $\rho=\sum p_i|i\rangle\langle i|$, $p_i\ge0$, $\sum p_i=1$ ([[Maths 02 Operateurs et theorie spectrale]], théorème de Hilbert–Schmidt). $\langle A\rangle_\rho=\mathrm{tr}(\rho A)$ ; pur $\iff\rho^2=\rho\iff$ rang $1$. Évolution (von Neumann) : $\rho(t)=e^{-itH/\hbar}\rho_0e^{itH/\hbar}$, $i\hbar\dot\rho=[H,\rho]$.

**Stationnaire $\iff[\rho,H]=0$.** Cela **n'implique pas** $\rho=f(H)$ : un niveau dégénéré admet tout $\rho$ bloc-diagonal, et $\rho$ peut dépendre d'autres charges commutantes (ex. $e^{-\beta H+\mu J_3}$, voir [[Maths 08 Groupes et algebres de Lie]]). Les $f(H)$ sont les stationnaires « canoniques ».

### A2. Entropie

$S(\rho)=-k_B\,\mathrm{tr}\rho\ln\rho=-k_B\sum p_i\ln p_i$ ; entropie relative $S(\rho\|\sigma)=k_B\,\mathrm{tr}\rho(\ln\rho-\ln\sigma)$.

> [!success] Inégalité de Klein
> Pour deux opérateurs densité en dimension finie, $S(\rho\|\sigma)\ge0$, avec égalité ssi $\rho=\sigma$.

*Preuve* : $\rho=\sum p_i|i\rangle\langle i|$, $\sigma=\sum q_j|j\rangle\langle j|$, $P_{ij}=|\langle i|j\rangle|^2$ (bistochastique). $S/k_B=\sum_ip_i\ln p_i-\sum_ip_i\sum_jP_{ij}\ln q_j$. Jensen (concavité de $\ln$, $\sum_jP_{ij}=1$) : $\sum_jP_{ij}\ln q_j\le\ln r_i$, $r_i=\langle i|\sigma|i\rangle$. Puis $\ln(p_i/r_i)\ge1-r_i/p_i$ donne
$$S/k_B\ \ge\ \sum_{p_i>0}p_i\ln\frac{p_i}{r_i}\ \ge\ \sum_{p_i>0}(p_i-r_i)=1-\sum_{p_i>0}r_i\ \ge0 .$$
Égalité : $r_i=p_i$ et Jensen saturée, i.e. $q_j=r_i$ pour tout $j$ avec $P_{ij}>0$, donc $\sigma|i\rangle=p_i|i\rangle$ pour tout $i$ (et $r_i=0$ si $p_i=0$) : $\sigma=\rho$. Vérifié numériquement : minimum de $S(\rho\|\sigma)$ sur 200 paires aléatoires $4\times4$ : $0{,}36>0$ ; $S(\rho\|\rho)=0$.

> [!success] Entropie maximale, ensemble canonique
> Parmi les $\rho$ de dimension finie avec $\mathrm{tr}(\rho H)=E$, l'entropie est maximale en $\rho_\beta=e^{-\beta H}/Z$, $Z=\mathrm{tr}\,e^{-\beta H}$, $\beta$ tel que $\mathrm{tr}(\rho_\beta H)=E$ ; $S(\rho_\beta)=k_B(\beta E+\ln Z)$. De plus $\rho_\beta$ minimise $F(\rho)=\mathrm{tr}(\rho H)-TS(\rho)$ ($k_B\beta T=1$), de minimum $-k_BT\ln Z$.

*Preuve* : $\mathrm{tr}\rho\ln\rho_\beta=-\beta\,\mathrm{tr}\rho H-\ln Z$, donc $S(\rho\|\rho_\beta)=-S(\rho)+k_B\beta\,\mathrm{tr}(\rho H)+k_B\ln Z\ge0$. À énergie $E$ fixée : $S(\rho)\le k_B\beta E+k_B\ln Z=S(\rho_\beta)$, égalité ssi $\rho=\rho_\beta$. Et $F(\rho)=T\,S(\rho\|\rho_\beta)-k_BT\ln Z\ge-k_BT\ln Z$. Vérifié : $S(\rho_\beta)=k_B(\beta E+\ln Z)$ (erreur $0$), $F(\rho)\ge F(\rho_\beta)$ sur 2000 états aléatoires.

> [!warning]- Précision : existence de $\beta$
> Pour $E\in(E_{\min},\bar E_\infty)$, $\bar E_\infty=\mathrm{tr}H/\dim$, on a $\beta>0$ ; pour $E>\bar E_\infty$, **$\beta<0$** (températures négatives, possibles en dimension finie) ; $E=E_{\min}$ n'est atteint qu'à la limite $\beta\to\infty$. La source dit seulement « $\beta$ est choisi » ; en dimension infinie il faut $Z<\infty$.

### A3. Statistiques quantiques, ensembles

Modes indépendants $k$, $H-\mu N=\sum_k(\varepsilon_k-\mu)n_k$, grand canonique $\rho=e^{-\beta(H-\mu N)}/\mathcal Z$ : factorise sur les modes (les $n_k$ commutent : ECOC).

| | $n_k$ | $\mathcal Z_k$ | $\langle n_k\rangle$ |
|---|---|---|---|
| Fermions | $\{0,1\}$ | $1+e^{-\beta(\varepsilon_k-\mu)}$ | $\dfrac1{e^{\beta(\varepsilon_k-\mu)}+1}$ |
| Bosons | $\mathbb N$ | $\dfrac1{1-e^{-\beta(\varepsilon_k-\mu)}}$ ($\varepsilon_k>\mu$) | $\dfrac1{e^{\beta(\varepsilon_k-\mu)}-1}$ |

Obtenu par $\langle n_k\rangle=-\frac1\beta\partial_{\varepsilon_k}\ln\mathcal Z_k$ (vérifié numériquement, série tronquée à $4000$ termes : écart $0$ ; $10^{-17}$ pour FD). Limite $\beta(\varepsilon-\mu)\gg1$ : Maxwell–Boltzmann $e^{-\beta(\varepsilon-\mu)}$. **Microcanonique** : $\rho\propto\mathbf 1_{[E,E+\delta E]}(H)$, $S=k_B\ln\Omega$ ; canonique ci-dessus ; grand canonique par une contrainte de plus ($\mu N$), même preuve.

> [!info]- Phonons, corps noir, gaz de Bose 1D
> Les modes $\varphi_n$ de la corde sont des oscillateurs de pulsation $\omega_n$ ; quantifiés : $E=\sum\hbar\omega_n(n_n+\frac12)$ ([[QFT 02 Oscillateur et phonons]]). La physique statistique de Debye est $e^{-\beta H}$ sur ce spectre ; le corps noir est l'analogue avec les modes de Maxwell ([[QFT 05 Electromagnetisme et photons]]). Pour le gaz de Bose 1D intégrable, l'ensemble de Gibbs généralisé (GGE) remplace $\rho_\beta$ par $e^{-\sum\beta_iQ_i}$ avec une infinité de charges commutantes — c'est précisément le « $\rho$ stationnaire qui n'est pas une fonction de $H$ seul » du §A1 : [[GHD 04 TBA GGE et susceptibilites]], [[GHD 02 Ansatz de Bethe et limite thermodynamique]], [[GHD 06 Hydrodynamique generalisee]].

## B. Dictionnaire, opérateurs, dépendances

### B1. Dictionnaire math $\leftrightarrow$ physique

| Mathématiques | Physique | Note |
|---|---|---|
| Hilbert $\mathcal H$, rayon | espace des états | [[Maths 01 Algebre lineaire et Hilbert]] |
| Autoadjoint (domaine !) | observable, résultats dans $\mathrm{spec}(A)$ | [[Maths 02 Operateurs et theorie spectrale]] |
| Mesure spectrale $E_A(B)$ | probabilité de $A\in B$ | [[Maths 02 Operateurs et theorie spectrale]] |
| Commutation forte | observables compatibles, ECOC | [[Maths 02 Operateurs et theorie spectrale]] |
| Groupe unitaire $e^{-itH}$ (Stone) | évolution | [[Maths 05 Fourier et mecanique quantique]] |
| Séparation des variables | états stationnaires, modes | [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] |
| Série de Fourier | modes d'un système borné | [[Maths 03 Transformee de Fourier L1 L2]] |
| Transformée de Fourier | représentation impulsion, modes d'un milieu infini | [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]] |
| Cauchy–Schwarz / Robertson | incertitude de Heisenberg | [[Maths 05 Fourier et mecanique quantique]] |
| Bessel / Parseval | conservation de la norme, énergie | [[Maths 01 Algebre lineaire et Hilbert]] |
| Ingham | observabilité, contrôle | [[Maths 02 Operateurs et theorie spectrale]] |
| Métrique lorentzienne, $\Box_g$ | espace-temps, propagation | [[Maths 07 Relativite et geometrie]] |
| Représentations de $\mathfrak{su}(2)$ | moment cinétique, spin | [[Maths 08 Groupes et algebres de Lie]] |
| Opérateurs densité, Klein | états mixtes, entropie | §A ci-dessus |
| Espace de Fock | particules, champs | [[QFT 04 Espace de Fock CCR CAR]] |

### B2. Tableau des opérateurs

| Opérateur | Domaine / propriétés | Spectre |
|---|---|---|
| $-\mathrm d^2/\mathrm dx^2$ Dirichlet sur $[0,L]$ | $H^2\cap H^1_0$ ; autoadjoint, résolvante compacte | $\{(n\pi/L)^2\}_{n\ge1}$, simple |
| $-\mathrm d^2/\mathrm dx^2$ sur $H^2(\mathbb R)$ | autoadjoint | $[0,\infty)$ continu |
| $X$ (position) | $\{f:xf\in L^2\}$ ; autoadjoint | $\mathbb R$, continu pur |
| $P=-i\hbar\,\mathrm d/\mathrm dx$ | $H^1(\mathbb R)$ ; autoadjoint | $\mathbb R$, continu pur |
| $H_{\rm osc}=\hbar\omega(N+\frac12)$ | essentiellement autoadjoint sur $\mathcal S$ | $\{\hbar\omega(n+\frac12)\}$, simple |
| $\mathcal F$ (Fourier unitaire) | unitaire, $\mathcal F^4=\mathrm{Id}$ | $\{1,-i,-1,i\}$, chacune de multiplicité infinie (Hermite, $(-i)^n$) |
| $\mathbf J^2,J_z$ | dim. finie $2j+1$ | $j(j+1)$ ; $m\in\{-j..j\}$ |
| $\Box_g$ | scalaires sur $(M,g)$ (hyperbolique) | pas de spectre simple ; pour $-\Delta_g$ compacte : discret |
| $H=\{Q,Q^*\}$ (SUSY-QM) | $\ge0$ | niveaux $E>0$ appariés B/F |

Références : [[Maths 02 Operateurs et theorie spectrale]] (Dirichlet, compacts), [[Maths 05 Fourier et mecanique quantique]] ($X,P,\mathcal F$, oscillateur), [[Maths 03 Transformee de Fourier L1 L2]] ($\mathcal F^4$).

> [!warning]- Corrections au tableau de la source
> – $H_{\rm osc}$ : la source note « $N+\frac12$ » sans $\hbar\omega$ ; écrit ici en unités dimensionnées.
> – $\mathcal F$ : multiplicités infinies précisées (chaque valeur propre a pour espace propre l'adhérence des Hermite $h_n$, $n\equiv k\bmod4$).
> – **Ingham** (tableau des théorèmes de la source : « $T>\pi/\gamma$ ») : **correct** à condition que l'intervalle soit $(-T,T)$ (longueur $2T>2\pi/\gamma$) ; cf. [[Maths 02 Operateurs et theorie spectrale]]. Sur un intervalle de longueur $T$, il faudrait $T>2\pi/\gamma$ : l'énoncé source est ambigu, pas faux.

### B3. Carte des dépendances

```mermaid
graph LR
  EV["Maths 01: EV, base, CS, Hilbert"] --> OPS["Maths 02: operateurs, spectral, commutation"]
  OPS --> CORDE["Corde de Melde: d'Alembert, separation"]
  CORDE --> FOU["Maths 03-04: Fourier, distributions"]
  OPS --> FOU
  FOU --> QM["Maths 05: Fourier et QM"]
  CORDE --> QM
  FOU --> PONT["Maths 06: ponts vers Bethe"]
  FOU --> GEO["Maths 07: Minkowski, RG"]
  QM --> GRP["Maths 08: groupes, Fock, SUSY"]
  GEO --> GRP
  QM --> STAT["Maths 09: stat, dictionnaire"]
  GRP --> QFT["QFT 01-09"]
  GEO --> QFT
  STAT --> GHD["GHD 01-11"]
  PONT --> GHD
  QFT --> GHD
```

Lecture : chaque flèche = « utilise ». La chaîne centrale : $\Box$ de la corde $\to$ séparation $\to$ $-\mathrm d^2/\mathrm dx^2$ $\to$ Fourier $\to$ quantique.

### B4. Théorèmes principaux et statut (pour les notes 07–09)

| Théorème | Statut | Hypothèse clé |
|---|---|---|
| Invariance de $\Box$ sous Lorentz | démontré | $\Lambda^{\mathsf T}\eta\Lambda=\eta$ |
| Levi-Civita | unicité démontrée, existence esquissée | sans torsion, compatible |
| Bianchi contractée | démontré (signe corrigé, sympy) | Levi-Civita |
| Forme divergence de $\Box_g$ | démontré, vérifié | $g$ non dégénérée |
| $SU(2)\to SO(3)$ ; $D^j$ ; Clebsch–Gordan | démontrés | dim. finie |
| Formule des équerres | admise, vérifiée $N=2,3,4$ | – |
| Klein, Gibbs | démontrés | dim. finie |
| SUSY-QM | démontré | $Q^2=0$ |

## C. Parcours de lecture

> [!tip] Si l'on ne lit qu'un fil
> [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] $\to$ [[Maths 02 Operateurs et theorie spectrale]] $\to$ [[Maths 03 Transformee de Fourier L1 L2]] $\to$ [[Maths 05 Fourier et mecanique quantique]] : d'Alembert $\to$ séparation $\to$ $-\mathrm d^2/\mathrm dx^2$ $\to$ Fourier $\to$ quantique.

**Licence (L2–L3)** : [[Maths 01 Algebre lineaire et Hilbert]] (§1–4), [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]], début de [[Maths 03 Transformee de Fourier L1 L2]] (séries), [[Maths 02 Operateurs et theorie spectrale]] §1 (dimension finie).

**Master (M1–M2)** :
1. Analyse : [[Maths 01 Algebre lineaire et Hilbert]] §5, [[Maths 02 Operateurs et theorie spectrale]], [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]].
2. Quantique : [[Maths 05 Fourier et mecanique quantique]], puis géométrie et symétries : [[Maths 07 Relativite et geometrie]], [[Maths 08 Groupes et algebres de Lie]], cette note (§A).
3. Champs : [[QFT 01 Mecanique analytique et relativiste]], [[QFT 02 Oscillateur et phonons]], [[QFT 03 Ligne continue et champ scalaire]], [[QFT 04 Espace de Fock CCR CAR]], [[QFT 05 Electromagnetisme et photons]].

**Doctorat / recherche** :
- QFT avancée : [[QFT 06 Champ de Dirac]], [[QFT 07 Matrice S et diffusion]], [[QFT 08 Jauge Higgs et Weinberg-Salam]], [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]].
- Gaz 1D intégrable : [[Maths 06 Fourier ponts vers Bethe]] puis [[GHD 01 Quantification et champ moyen]], [[GHD 02 Ansatz de Bethe et limite thermodynamique]], [[GHD 03 Integrabilite Lax et QISM]], [[GHD 04 TBA GGE et susceptibilites]], [[GHD 05 Fluctuations]], [[GHD 06 Hydrodynamique generalisee]], [[GHD 07 Transport et Onsager]], [[GHD 08 Matrices aleatoires et Hermite]], [[GHD 09 Probleme de Riemann bipartite]], [[GHD 10 Cumulants]], [[GHD 11 Validation numerique et errata]].
- Géométrie et symétries avancées : [[Livre F5 Groupes de Lie topologie et varietes]], [[Livre PC2 Flot de Ricci et Perelman]], [[Livre YM1 Champs de jauge et instantons]].
- Matrices aléatoires et gaz : [[GHD 08 Matrices aleatoires et Hermite]], [[Livre RH3 Matrices aleatoires et corps finis]].

## Voir aussi

[[00 Index]] · [[Maths 07 Relativite et geometrie]] · [[Maths 08 Groupes et algebres de Lie]] · [[Maths 06 Fourier ponts vers Bethe]] · [[Livre 00 Etat de l art et structures communes]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **« Un état stationnaire est une fonction de $H$ qui commute avec $H$ »** : faux ; $[\rho,H]=0$ ne force pas $\rho=f(H)$ (dégénérescences, charges supplémentaires, GGE).
> 2. **Preuve de Klein** : la source écrit « $=1-\sum_ir_i=0$ » ; correct : $1-\sum_{p_i>0}r_i\ge0$ (les $i$ avec $p_i=0$ sont exclus de la somme), puis cas d'égalité traité explicitement.
> 3. **Gibbs** : existence/signe de $\beta$ non discutés (dimension finie : $\beta<0$ pour $E>\mathrm{tr}H/\dim$).
> 4. **Tableau des opérateurs** : $H_{\rm osc}$ sans $\hbar\omega$ ; multiplicités de $\mathcal F$ non précisées.
> 5. **Tableau des théorèmes** : Ingham, hypothèse « $T>\pi/\gamma$ » ambiguë (intervalle $(-T,T)$ requis).
> 6. Fautes d'autres notes recensées ici : signe de Bianchi, « $R=0$ ssi plat », signature d'Einstein ([[Maths 07 Relativite et geometrie]]) ; Jordan–Wigner, Poincaré, saveur approchée ([[Maths 08 Groupes et algebres de Lie]]).
> Vérifié sans erreur : Klein (numérique), $S(\rho_\beta)$, minimisation de $F$, FD/BE, formule $\langle n\rangle=-\frac1\beta\partial_\varepsilon\ln\mathcal Z$, jensen/cas d'égalité (raisonnement).
> Non revérifié : liens physiques GHD/GGE (renvoi aux notes GHD).
