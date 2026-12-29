---
title: "Livre YM2 — Axiomes, réseau et écart de masse"
tags: [livre, yang-mills, wightman, osterwalder-schrader, reseau, confinement, ecart-de-masse]
---

# Livre YM2 — Axiomes, réseau et écart de masse

> [!abstract] En bref
> Chapitres 30–32. On fixe ce que « théorie de Yang–Mills quantique avec écart de masse » veut dire (Wightman, Osterwalder–Schrader, énoncé Jaffe–Witten), on démontre le lien écart $\Leftrightarrow$ regroupement exponentiel (en mécanique quantique), on construit la mesure de Wilson sur réseau (écart automatique à pas fixé, loi de l'aire exacte en $D=2$, Elitzur), et on liste les obstacles de la limite continue.
> **Rien ici ne résout le problème.** Les annonces de 2026 sont rapportées de seconde main et marquées « non vérifié ».
> Amont : [[Livre YM1 Champs de jauge et instantons]] ; vue d'ensemble : [[Livre 00 Etat de l art et structures communes]].

Liens thématiques : [[QFT 04 Espace de Fock CCR CAR]], [[QFT 02 Oscillateur et phonons]], [[Maths 02 Operateurs et theorie spectrale]], [[Livre F3 Operateurs et theorie spectrale]], [[Livre F6 Probabilites et calcul]], [[Maths 09 Physique statistique et dictionnaire]].

## 1. Premiers écarts : oscillateur et champ libre

**Oscillateur** $H=\tfrac12(-\partial_x^2+\omega^2x^2)$, $a=(\omega x+\partial_x)/\sqrt{2\omega}$ : $[a,a^*]=1$, $H=\omega(a^*a+\tfrac12)$, base hilbertienne $h_n=(n!)^{-1/2}(a^*)^nh_0$, $h_0=(\omega/\pi)^{1/4}e^{-\omega x^2/2}$, spectre $\omega(n+\tfrac12)$, fondamental simple, écart $\omega$. Complétude : si $f\perp h_n$, $\hat F(t)=\int fe^{-\omega x^2/2}e^{itx}dx$ est entière à dérivées nulles en $0$, donc $f=0$.
Corrélation : $\langle\Omega,x\,e^{-tH'}x\,\Omega\rangle=\dfrac{e^{-\omega t}}{2\omega}$ ($H'=H-\omega/2$) ; $\Delta x\Delta p=\tfrac12$ dans $h_0$ ; $\langle x^2\rangle_n=\tfrac{2n+1}{2\omega}$ (viriel).

**Champ libre** (Fock $\mathcal F=\bigoplus L^2_{sym}((\mathbb R^d)^n)$, $H_0=\sum\omega(k_j)$, $\omega=\sqrt{|k|^2+m^2}$) :

| Cas | $\sigma(H_0)$ | Écart |
|---|---|---|
| $m>0$ | $\{0\}\cup[m,\infty)$ | $m$ |
| $m=0$ | $[0,\infty)$ | aucun ($0$ non isolé) |

Seuil à deux particules : $(\omega_1+\omega_2)^2-|k_1+k_2|^2\ge4m^2$ (Cauchy–Schwarz). En volume fini périodique, $m>0$ : écart $m$ indépendant de $L$ ; $m=0$ : $2\pi/L\to0$.
Voir [[QFT 04 Espace de Fock CCR CAR]] et [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]].

## 2. Axiomes

**Wightman** (espace de Hilbert $\mathcal H$, représentation unitaire $U$ du groupe de Poincaré, champs $\phi_a(f)$, $f\in\mathcal S$) :
W1 spectre conjoint de $P^\mu$ dans $\overline V_+=\{p^0\ge|\vec p|\}$ ; W2 vide $\Omega$ invariant, unique à phase près ; W3 champs = distributions tempérées sur domaine dense stable ; W4 covariance $U(g)\phi_a(x)U(g)^{-1}=S_{ab}(\Lambda^{-1})\phi_b(gx)$ ; W5 localité (commutateur/anticommutateur nul à séparation de genre espace) ; W6 cyclicité de $\Omega$.
**Écart de masse** : $\sigma(H)\cap(0,\Delta)=\emptyset$ pour un $\Delta>0$ ; masse $m=\sup\Delta<\infty$ (exclut $\mathcal H=\mathbb C\Omega$).

**Osterwalder–Schrader** (fonctions de Schwinger $S_n$, temps imaginaire) : OS0 régularité ; OS1 covariance euclidienne ; **OS2 positivité par réflexion** ; OS3 symétrie ; OS4 regroupement (unicité du vide). Théorèmes de reconstruction de Wightman et d'OS : **admis**.
Pour Yang–Mills seuls des opérateurs locaux **invariants de jauge** ($\mathrm{Tr}F^2$, …) sont demandés.

> [!info]- Histoire d'OS (de seconde main)
> D'après la littérature (non relue par l'auteur), la preuve de reconstruction de 1973 contenait une lacune sur le prolongement analytique, corrigée en 1975 avec une condition de croissance supplémentaire. Information exacte, mais rapportée sans lecture des articles : à vérifier.

### Deux propositions-clés (mécanique quantique)

**RP.** $H\ge0$, $H\Omega=0$, $Q$ borné autoadjoint : $\sum_{i,j}\bar c_ic_j\langle\Omega,Q\,e^{-(t_i+t_j)H}Q\Omega\rangle=\big\|\sum_jc_je^{-t_jH}Q\Omega\big\|^2\ge0$. (La réflexion euclidienne devient l'adjoint.)

**Écart $\Leftrightarrow$ regroupement exponentiel.** $\ker H=\mathbb C\Omega$.
(a) Si $\sigma(H)\cap(0,\Delta)=\emptyset$ : $|\langle\psi,e^{-tH}\varphi\rangle-\langle\psi,\Omega\rangle\langle\Omega,\varphi\rangle|\le e^{-\Delta t}\|\psi\|\|\varphi\|$.
(b) Réciproque : si $\langle\psi,e^{-tH}\psi\rangle\le C_\psi e^{-\Delta't}$ pour $\psi$ dans un sous-espace **dense** de $\Omega^\perp$, alors $\sigma(H)\cap(0,\Delta')=\emptyset$.

> [!success]- Preuve
> (a) $e^{-tH}=P+e^{-tH}(1-P)$ et $\|e^{-tH}(1-P)\|\le e^{-\Delta t}$ (théorème spectral).
> (b) Pour $\delta<\Delta'$, $\langle\psi,e^{-tH}\psi\rangle\ge e^{-t\delta}\mu_\psi([0,\delta])$, donc $\mu_\psi([0,\delta])\le C_\psi e^{-(\Delta'-\delta)t}\to0$ : $E([0,\delta])\psi=0$ sur un dense de $\Omega^\perp$, donc sur $\Omega^\perp$ tout entier (continuité), donc $E([0,\delta])=P$ et $\sigma(H)\cap(0,\delta]=\emptyset$. La densité est indispensable : un seul $\psi$ ne contrôle que son propre support spectral.

> [!tip]- Masse effective et log-convexité
> $S(t)=\langle\psi,e^{-tH}\psi\rangle=\int e^{-t\lambda}d\mu_\psi$ est complètement monotone, $\ln S$ convexe, donc $m_{eff}(t)=\ln\frac{S(t)}{S(t+1)}$ décroît ; $-\ln S(t)/t\to\inf\mathrm{supp}\,\mu_\psi$. C'est ainsi que les simulations extraient $\Delta$.

> [!example]- Fonctions de Green euclidiennes
> $G_m=(-\Delta+m^2)^{-1}$ : $D=1$ : $\dfrac{e^{-m|t|}}{2m}$ ; $D=3$ : $\dfrac{e^{-mr}}{4\pi r}$ (Yukawa) ; $m=0$ : $\dfrac1{4\pi r}$, décroissance en puissance, pas d'écart. Pour $D=1$ c'est l'oscillateur de fréquence $m$ (processus d'Ornstein–Uhlenbeck, markovien : $\mathbb E[q_t|q_s]=e^{-m(t-s)}q_s$). Wightman $\to$ Schwinger : $t=-i\tau$, $\langle\Omega,\phi(-i\tau,x)\phi(0)\Omega\rangle=\int\frac{d^dk}{(2\pi)^d}\frac{e^{-\omega\tau}}{2\omega}e^{ik\cdot x}$.
> Limite continue sur $\mathbb Z$ de pas $a$ : $G_a(n)=\dfrac{a\,e^{-\mu|n|}}{2\sinh\mu}$, $\cosh\mu=1+\tfrac{m^2a^2}2$, $\to\dfrac{e^{-m|t|}}{2m}$.

## 3. L'énoncé du problème (Jaffe–Witten) en cinq exigences

| | Exigence |
|---|---|
| E1 | existence d'un système de Schwinger/Wightman vérifiant les axiomes |
| E2 | pour **tout** $G$ compact simple |
| E3 | non-trivialité (cumulants d'ordre $\ge3$ non nuls) |
| E4 | identification : opérateurs locaux invariants de jauge, accord à courte distance avec la liberté asymptotique |
| E5 | écart de masse $\Delta>0$ |

Mesure formelle $d\mu=Z^{-1}e^{-S_E(A)/g^2}\mathcal DA$ : **purement formelle** (pas de Lebesgue en dimension infinie, quotient de jauge singulier, divergences UV). Définir $\mu$ puis prouver OS et l'écart est le problème.
Piège de fidélité : « il existe un système de Schwinger sur $\mathbb R^4$ vérifiant OS » est déjà vrai pour le champ libre massif ; seul E4 donne un contenu. Un fichier formel vérifié certifie la dérivation de l'énoncé **écrit**, pas son adéquation à l'énoncé Clay.

> [!warning]- Triviale ? $\varphi^4$ en dimension 4
> Aizenman–Duminil-Copin (cité, non relu) : les limites d'échelle des modèles d'Ising et $\varphi^4$ **critiques** sur réseau en $D=4$ sont gaussiennes (trivialité marginale). Constructions non triviales : $P(\varphi)_2$, $\varphi^4_3$ (Glimm–Jaffe, cité de mémoire). Pour Yang–Mills on attend le contraire grâce à la liberté asymptotique, sans démonstration.

## 4. Réseau de Wilson

$G=SU(N)$, arêtes $U_{x,\mu}\in G$, jauge $U_{x,\mu}\mapsto g_{x+\mu}U_{x,\mu}g_x^{-1}$, plaquette $U_p=U_{x,\nu}^{-1}U_{x+\nu,\mu}^{-1}U_{x+\mu,\nu}U_{x,\mu}\mapsto g_xU_pg_x^{-1}$.
$$S_W=\beta\sum_p\Big(1-\tfrac1N\mathrm{Re}\,\mathrm{Tr}\,U_p\Big),\qquad d\mu=\frac{e^{-S_W}}{Z}\prod_\ell dU_\ell\ \ (\text{Haar de probabilité}),\qquad \beta=\frac{2N}{g^2}.$$
Mesure de probabilité sur un compact, invariante de jauge, sans divergence.

- **Limite classique** : $U_p=e^{X_p}$, $X_p=-a^2F_{\mu\nu}+O(a^3)$, $\mathrm{Re}\,\mathrm{Tr}\,e^X=N+\tfrac12\mathrm{Tr}X^2+O(|X|^4)$ (le terme cubique est imaginaire), donc $S_W\to\tfrac\beta N S_E$, avec $S_E=\tfrac12\int|F|^2$ ; $\beta=N/g_0^2$ en normalisation du livre ($g_0^2=g^2/2$, voir [[Livre YM1 Champs de jauge et instantons]]).
- **Elitzur** : $\langle U_\ell\rangle=0$. Preuve : la jauge égale à $h$ central ($h=e^{2\pi i/N}$) en $x$ envoie $U_\ell\mapsto U_\ell h^{-1}$ ; $\langle U\rangle(1-e^{-2\pi i/N})=0$. Pas de brisure spontanée de la jauge locale : on n'utilise que des boucles de Wilson $W(C)=\tfrac1N\mathrm{Tr}\,U_C$.
- **Positivité par réflexion** (lemme algébrique démontré : $w(U_+,U_0)\overline{w(\theta U_-,U_0)}$ donne $\int\Theta F\cdot F\,e^{-S}=\int dU_0|\int Fw\,dU_+|^2\ge0$ ; chaîne d'Ising comme exemple). Osterwalder–Seiler 1978 : l'action de Wilson le vérifie (**admis** ; le cas entre deux sites exige un développement en caractères positifs).
- **Écart automatique à pas fixé** : opérateur de transfert $T=e^{-aH}$ à noyau continu strictement positif ; Jentzsch/Perron–Frobenius : vide simple, $\Delta_{lat}=\ln(\lambda_1/\lambda_2)>0$. Cela ne dit **rien** de $\Delta_{lat}/a$ quand $a\to0$.

> [!example]- Perron–Frobenius et Ising 1D
> $T=\begin{pmatrix}e^K&e^{-K}\\e^{-K}&e^K\end{pmatrix}$ : $\lambda_\pm=2\cosh K,\ 2\sinh K$, $\langle\sigma_0\sigma_r\rangle=(\tanh K)^r$, $\Delta_{lat}=-\ln\tanh K\approx2e^{-2K}$, $\xi\approx\tfrac12e^{2K}$ (pour $K=3$ : $201{,}71$ des deux côtés, vérifié). À longueur physique fixée, $a\approx2\xi_{phys}e^{-2K}\to0$ : même structure que $a\Lambda\sim e^{-8\pi^2/(b_0g^2)}$ pour Yang–Mills.

## 5. Confinement

Loi de l'aire : $-\ln W(R,T)\ge\sigma RT-c(R+T)$, tension $\sigma>0$ ; potentiel statique $V(R)=-\lim\frac1T\ln W(R,T)$ ; par RP, $V(R)=\inf\mathrm{supp}\,\mu_{\psi_R}$ (cf. §2). Rapport de Creutz $\chi(R,T)=-\ln\frac{W(R,T)W(R-1,T-1)}{W(R,T-1)W(R-1,T)}=\sigma$ pour $W=e^{-\sigma RT-\mu(R+T)-c}$.

**Théorème (loi de l'aire exacte, $D=2$).** Rectangle à bord libre, $\lambda(\beta)=\tfrac1N\mathbb E[\mathrm{Tr}\,u]$ avec $u\propto e^{\frac\beta N\mathrm{Re\,Tr}\,u}du$ : $\langle W(C)\rangle=\lambda^{RT}$, donc $\sigma=-\ln\lambda>0$ pour tout $\beta>0$.
Preuve en 3 temps : (i) fixation de jauge sur un arbre (arêtes verticales + ligne $t=0$) ; (ii) les plaquettes $u_{x,t}=h_{x,t}^{-1}h_{x,t-1}$ deviennent indépendantes (changement de variable de Haar triangulaire) ; (iii) $\mathbb E[u]=\lambda\mathbf 1$ (Schur, loi invariante par conjugaison et par $u\mapsto u^{-1}$), récurrence sur les colonnes avec $\mathbb E[s_k]=\lambda^T\mathbf 1$.

| Groupe, $D=2$ | $\lambda(\beta)$ | Asymptotiques |
|---|---|---|
| $SU(2)$ | $I_2(\beta)/I_1(\beta)$ | $\sim\beta/4$ ($\beta\to0$) ; $1-\tfrac3{2\beta}+O(\beta^{-2})$ |
| $U(1)$ | $I_1(\beta)/I_0(\beta)$ | $\beta/2$ ; $1-\tfrac1{2\beta}$ |
| $SU(2)$, spin $j$ | $I_{2j+1}/I_1$ | $\sigma_j\approx2j\ln\frac2\beta+\ln(2j+1)!$ |

Valeurs vérifiées : $\lambda(1)=0{,}2402$, $\lambda(1{,}5)=0{,}3441$, $\lambda(2{,}5)=0{,}5072$, $\lambda_{U(1)}(10)=0{,}9486$.

> [!success]- Preuve de $\lambda=I_2/I_1$ pour $SU(2)$
> Angle $\theta$, $\tfrac12\mathrm{Tr}\,u=\cos\theta$, poids $e^{\beta\cos\theta}$, Haar sur les classes : $\tfrac2\pi\sin^2\theta\,d\theta$ (Weyl, admis). $\int_0^\pi e^{\beta\cos\theta}\sin^2\theta\,d\theta=\pi I_1/\beta$ ; en dérivant en $\beta$ (et $I_1'=I_2+I_1/\beta$), $\int\cos\theta\,e^{\beta\cos\theta}\sin^2\theta=\pi I_2/\beta$. D'où $\lambda=I_2/I_1$. Moments de Haar : $\int(\mathrm{Tr}\,U)^2=1$, $\int(\mathrm{Tr}\,U)^4=2$ ; $\langle\tfrac12\mathrm{Tr}U_p\rangle=\beta/4+O(\beta^2)$ à couplage fort.

**Couplage fort en $D=4$** (Osterwalder–Seiler, **admis**, non relu) : pour $\beta<\beta_0$, développement en amas, loi de l'aire et écart uniforme en volume. Mise en garde : couplage fort $\ne$ limite continue ($a\to0$ exige $g\to0$, $\beta\to\infty$).
Contraste abélien : $U(1)$ en $D=4$ a une phase non confinante (Guth, Fröhlich–Spencer ; cité de mémoire). Simulations $SU(2)$ de Creutz : pas de transition, échelle compatible avec la liberté asymptotique (fait numérique, non preuve).

## 6. Yang–Mills exact en dimension 2 et en volume fini

Sur le cercle de longueur $L$, $H=\tfrac{g^2L}{2}\,C$ (Casimir $C=-\Delta_G$) sur les fonctions de classe de $L^2(G)$ (modèle **posé par définition**). **Théorème** ($G$ compact connexe) : spectre $\{\tfrac{g^2L}2C_\rho\}$, fonction propre $\chi_\rho$, fondamental constant non dégénéré, écart $\tfrac{g^2L}2\min_{\rho\ne1}C_\rho$. Pour $SU(2)$ : $C_j=j(j+1)$, $\Delta=\tfrac{3g^2L}8$ ($\chi_j=\frac{\sin((2j+1)\theta)}{\sin\theta}$, $\Delta_{S^3}\chi_j=-4j(j+1)\chi_j$, $C=-\tfrac14\Delta_{S^3}$).
Secteur invariant par le centre : $j$ entier, écart $g^2L$. Tension $\sigma_j=\tfrac{g^2}2j(j+1)$ (noyau de la chaleur $p_t=\sum(2j+1)e^{-tj(j+1)}\chi_j$, $t=g^2a^2/2$), $\sigma_{1/2}=\tfrac{3g^2}8$ : accord avec $1-\lambda\approx\tfrac3{2\beta}$, $\beta=4/g^2$ ; rapport adjoint/fondamental pour $SU(3)$ : $C_{(1,1)}/C_{(1,0)}=9/4$. Fonction de partition du tore $Z=\sum_je^{-\frac{g^2A}2j(j+1)}$ ($g^2A=2$ : $Z\approx1{,}634$) ; $U(1)$ : Poisson $Z(s)=\sqrt{\pi/s}\sum_ke^{-\pi^2k^2/s}$.
**Pas de particule propageante** : ce modèle n'éclaire pas la dimension 4. Pont avec les chaînes 1D : [[Maths 05 Fourier et mecanique quantique]].

## 7. Ce qu'il faudrait démontrer en $D=4$ (obstacles)

À une boucle et pour $SU(2)$ : $a\Lambda_{lat}=\exp\!\big(-\tfrac{8\pi^2}{b_0g^2}\big)=e^{-3\pi^2\beta/11}\approx e^{-2{,}69\beta}$ (heuristique). Doubler $\xi_{lat}$ demande $\Delta\beta\approx0{,}258$, la multiplier par 10 : $0{,}855$ ; la taille du réseau croît donc comme $e^{\kappa\beta}$ par direction.

1. **(i)** existence de la limite des fonctions de Schwinger invariantes de jauge, $\beta\to\infty$, $a(\beta)\to0$ ; **(ii)** OS dans la limite (invariance euclidienne à rétablir : le réseau brise les rotations) ; **(iii)** $\liminf\Delta_{lat}/a>0$.
2. Pas de petit paramètre infrarouge (couplage grand à longue distance) ; uniformité en $a$ et en volume ; unicité de la limite en volume infini ; copies de Gribov (évitées sur réseau) ; non-trivialité.
3. Bałaban : stabilité ultraviolette sur petits tores (dimensions 3 et 4), cité de mémoire, non relu. Voir [[Livre F6 Probabilites et calcul]] et [[Livre RH3 Matrices aleatoires et corps finis]] pour d'autres ponts probabilistes/spectraux.

## 8. Annonces de 2026 (non vérifié)

Aucune source primaire n'a été lue par l'auteur du livre ; elles proviennent de presse, d'agrégateurs et d'une page Wikipédia, consultées les 4–8 déc. 2026. Je ne les ai pas vérifiées non plus.

| Annonce | Affirmé (secondaire) | Statut ici |
|---|---|---|
| OpenAI, Yang–Mills pur, 26 oct. 2026 | existence ; écart de masse **non** revendiqué ; code Lean remis le 28 oct. | **non vérifié**, non validé par la communauté |
| Comité présidé par D. Gross, 9–10 nov. | code Lean : existence « selon les énoncés du problème » ; unicité de la limite en volume infini et écart non établis | **non vérifié** ; comité désigné par l'entreprise ; adéquation de l'énoncé Lean au problème Clay « non confirmée par des experts extérieurs » au 12 nov. (presse) |
| Mises à jour des 25 et 30 nov. ; prépublications Zenodo | aucune lue | **non vérifié** |
| OpenAI, Navier–Stokes, 8 sept. | explosion avec force | **non vérifié** (voir [[Livre NS3 Solutions fortes et explosion]]) |

Observation de méthode : même vraie, l'existence ne couvre au mieux qu'une partie de E1 pour une théorie ; E2 et E5 restent hors d'atteinte. « Preuves d'incompatibilité » (aucun écart strict sous Wightman/OS sur $\mathbb R^4$) : fausses à la lettre, contredites par le champ libre massif ; lire leurs hypothèses supplémentaires.

## 9. Statut

| Énoncé | Statut |
|---|---|
| Spectres oscillateur et champ libre ; RP ; écart $\Leftrightarrow$ regroupement (MQ) ; Green $D=1,3$ | démontré |
| Invariance de jauge, limite classique, Elitzur, lemme RP | démontré |
| Loi de l'aire exacte $D=2$, $I_2/I_1$, YM$_2$ sur le cercle | démontré |
| Reconstruction Wightman/OS ; RP de Wilson ; Jentzsch ; couplage fort $D=4$ | **admis** |
| Trivialité $\varphi^4_4$, Balaban, Guth, Fröhlich–Spencer | cité, non relu |
| Existence $D=4$ pour tout $G$ ; écart de masse | **ouvert** |
| Annonces 2026 | **non vérifié** |

## Voir aussi
[[Livre YM1 Champs de jauge et instantons]] · [[Livre 00 Etat de l art et structures communes]] · [[QFT 08 Jauge Higgs et Weinberg-Salam]] · [[Livre F3 Operateurs et theorie spectrale]] · [[Livre PNP1 Calculabilite P NP et reductions]] (la même grille de lecture critique s'applique).

> [!warning]- Erreurs corrigées dans les sources
> 1. **Ch. 30, remarque « trivialité »** : l'énoncé d'Aizenman–Duminil-Copin est donné sans préciser qu'il concerne les modèles **critiques** ; le chapitre 32 est correct. Corrigé ici (§3).
> 2. **Ch. 30, exercice 16 (Perron–Frobenius)** : « $\lambda_2$ deuxième plus grande valeur propre » ; pour la décroissance des corrélations il faut $\max_{j\ge2}|\lambda_j|$ (une valeur propre négative peut dominer). Sans conséquence pour l'opérateur de transfert, positif par RP, et pour Ising ($\lambda_\pm>0$).
> 3. **Ch. 31, corollaire écart automatique** : la compacité de $T$ est dite « admise » ; elle est élémentaire (noyau continu borné sur un espace compact de mesure finie $\Rightarrow$ Hilbert–Schmidt). Seul l'usage de la positivité stricte du noyau reste à vérifier dans la jauge temporelle.
> 4. **Ch. 31, définition de la loi de l'aire** : « $W\le e^{-\sigma RT}$ à des termes de périmètre près » est imprécis ; forme correcte : $-\ln W(R,T)\ge\sigma RT-c(R+T)$ (Creutz).
> 5. **Dates incohérentes entre chapitres** : comité de Gross « 10 nov. » (ch. 01) vs « 9–10 nov. » (ch. 32) ; ch. 01 dit « sans lien actuel avec le Clay Institute » mais omet que ch. 32 le dit désigné par l'entreprise ; ch. 28 consulté le 4 déc., ch. 32 les 5, 6 et 8 déc. Tout reste **non vérifié**.
> 6. Vérifiés sans erreur : $\lambda(\beta)$ ($SU(2)$, $U(1)$, spin $j$), moments de Haar, Ising $K=3$, $\kappa=3\pi^2/11$, énergies $E_j$, $Z$ du tore, Poisson $U(1)$, Green discrète, Wick, normalisations $\beta=2N/g^2$.
