---
title: "Livre 00 — État de l'art et structures communes"
tags: [livre, millenaire, etat-de-l-art, annonces-2026, echelle, spectre, calculabilite]
---

# Livre 00 — État de l'art et structures communes

> [!abstract] En bref
> Porte d'entrée du livre sur les problèmes du Millénaire (Clay, 2000) : mode d'emploi, plan et prérequis, **statut de chaque problème**, lecture critique des annonces de l'automne 2026 et quatre « structures communes » avec un résultat démontré chacune (exposants d'échelle, écarts spectraux, décroissance de Stokes, $\mathsf{PREUVE}\in\mathsf{NP}$).
> **Règle de lecture** : théorème/proposition = démontré (ou **[admis]** signalé) ; annonce non évaluée par les pairs = « annonce ». Toutes les annonces de 2026 ci-dessous sont **non vérifiées** : l'auteur du livre ne les a lues que via des sources secondaires, et je n'ai pas pu les vérifier non plus.
> Le livre a cinq problèmes ouverts ou résolus : Navier–Stokes, Riemann, Poincaré, Yang–Mills, P/NP ; Birch–Swinnerton-Dyer et Hodge sont hors périmètre.

## 1. Plan du livre et notes du vault

| Partie | Chapitres | Notes |
|---|---|---|
| I Fondations | 1–10 | [[Livre F1 Espaces metriques normes et Lebesgue]], [[Livre F2 Hilbert distributions et Sobolev]], [[Livre F3 Operateurs et theorie spectrale]], [[Livre F4 Analyse complexe et fonctions entieres]], [[Livre F5 Groupes de Lie topologie et varietes]], [[Livre F6 Probabilites et calcul]] |
| II Navier–Stokes | 11–16 | [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre NS2 Stokes Leray et solutions faibles]], [[Livre NS3 Solutions fortes et explosion]] |
| III Riemann | 17–22 | [[Livre RH1 Dirichlet et equation fonctionnelle]], [[Livre RH2 Premiers formule explicite et zeros]], [[Livre RH3 Matrices aleatoires et corps finis]] |
| IV Poincaré | 23–27 | [[Livre PC1 Varietes de dimension 3 et geometrisation]], [[Livre PC2 Flot de Ricci et Perelman]] |
| V Yang–Mills | 28–32 | [[Livre YM1 Champs de jauge et instantons]], [[Livre YM2 Axiomes reseau et ecart de masse]] |
| VI P et NP | 33–36 | [[Livre PNP1 Calculabilite P NP et reductions]], [[Livre PNP2 Circuits et barrieres]] |
| VII Liens | 37 | cette note |

Volume estimé : I 380 p. ; II 220 ; III 215 ; IV 200 ; V 185 ; VI 150 ; VII 40, soit **1390 pages** (sommes recalculées, exactes).
Retour au sommaire : [[00 Index]]. Notes voisines hors livre : [[Maths 01 Algebre lineaire et Hilbert]], [[Maths 08 Groupes et algebres de Lie]], [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]].

## 2. Mode d'emploi

Chaque chapitre : cours, exercices corrigés à cinq niveaux (F fondamental, I intermédiaire, A agrégation, S synthèse M1/M2, R recherche = lecture d'articles), test de validation (45 min, passer si 4 questions sur 6 sont rédigées). Méthode : lire un énoncé, fermer, chercher 20 minutes, comparer.

> [!tip]- Prérequis par problème et parcours
> | Problème | Outils | Chapitres |
> |---|---|---|
> | Navier–Stokes | $L^p$, Sobolev, compacité, semi-groupes, EDP | 1–5 puis 11–16 |
> | Riemann | analyse complexe, Fourier, $\Gamma$, Hadamard | 1, 2, 4, 6 puis 17–22 |
> | Poincaré | topologie, variétés, tenseurs, courbure | 1, 4, 8, 9 puis 23–27 |
> | Yang–Mills | groupes de Lie, fibrés, spectral, probabilités | 1–5, 7, 9, 10 puis 28–32 |
> | P/NP | logique, combinatoire, probabilités, algèbre | 7, 10 puis 33–36 |
>
> Cinq niveaux : fin de CPGE, L3, M1, M2, recherche. Calendrier indicatif (10 h/semaine) : 12–18 mois pour la partie I, 6–9 mois par problème (ordres de grandeur). Parcours rapide : $1\to2\to3\to4\to11$–$14$, en parallèle le chapitre 6 vers la partie III.

> [!info]- Preuves longues : ce qui est démontré, admis, esquissé
> - **En entier** : Leray (existence), Fujita–Kato, théorème des nombres premiers, équation fonctionnelle, Cook–Levin, Baker–Gill–Solovay, monotonie de $\mathcal F$ de Perelman.
> - **Avec lemmes techniques admis** : Caffarelli–Kohn–Nirenberg, formule de Weil, preuves naturelles, développement en amas sur réseau.
> - **Structure seulement** : chirurgie du flot de Ricci (livre de Morgan–Tian), programme de Bałaban, preuves annoncées en 2026.

## 3. Trois niveaux de validation à ne pas confondre

1. **Vérification formelle** (Lean) : la preuve dérive l'énoncé *formel* des axiomes. Reste à juger si l'énoncé formel traduit le problème de Clay (définitions, axiomes, absence de `sorry`).
2. **Évaluation par les pairs** : lecture spécialisée, publication.
3. **Reconnaissance institutionnelle** : prix Clay après publication dans un support qualifié, acceptation générale et délai d'au moins deux ans (règle rapportée d'après MathWorld, seconde main).

## 4. État des lieux (annonces 2026 : tout est « non vérifié »)

Le chapitre d'état de l'art repose sur une recherche en ligne du 26 novembre 2026, complétée ; l'auteur est un modèle d'Anthropic, société impliquée dans certaines annonces : biais possible, il faut aller aux sources primaires.

| Problème | Dernière information rapportée | Statut à retenir |
|---|---|---|
| Poincaré | Perelman 2002–2003 (programme de Hamilton ; exposés Kleiner–Lott, Morgan–Tian, Cao–Zhu) | **Théorème** (prix Clay décerné en 2010, refusé par Perelman) |
| Riemann | Annonce Lean (20 nov. 2026, L. Alpöge, avec un modèle Claude) : RH et GRH pour les $L$ de Dirichlet ; ~17 M de lignes ; certification annoncée par Lean FRO/Mathlib (21 nov.) ; exposé « humain » incomplet (document de M. Rubinstein, 13 hypothèses) | **non vérifié** ; Clay : problème *Active*, prix non attribué ; pas d'évaluation par les pairs |
| Riemann (proportion) | 10 août 2026 : plus de $67\,\%$ des zéros simples et critiques (contre $\approx41{,}7\,\%$ avant, soit $5/12$) ; prépublications, développement Lean | **non vérifié** ; ne démontre pas RH |
| Riemann (région sans zéro) | 6 oct. 2026 : demi-plan $\mathrm{Re}\,s>\sigma_0<1$ (« quasi-RH ») annoncé par OpenAI | **non vérifié** |
| Navier–Stokes | 8 sept. 2026 (OpenAI) : explosion **avec force** lisse, options (C)/(D), 166 p. + Lean, prix non réclamé ; 20 nov. : explosion **sans force** (A)/(B) (79 p., non évaluée) | **non vérifié** ; problème ouvert (voir [[Livre NS3 Solutions fortes et explosion]]) |
| Yang–Mills | 26 oct. 2026 (OpenAI) : existence ; comité de cinq présidé par D. Gross (nov.) : existence formelle, pas d'écart de masse ni d'unicité de la limite de volume infini | **non vérifié** ; le prix exige les deux : **ouvert** |
| P/NP | oct. 2026 : « ETH fausse » (algorithmes sous-exponentiels pour 3-SAT) ; $\mathsf{VP}\ne\mathsf{VNP}$ attribué à des modèles | **non vérifié** ; ne tranche pas $\mathsf P$ vs $\mathsf{NP}$ ($2^{o(n)}$ n'est pas polynomial) |

Fefferman : le prix NS demande l'une de quatre assertions : (A),(B) régularité globale sans force sur $\mathbb R^3$/tore ; (C),(D) existence de données régulières avec force admissible sans solution régulière globale. L'annonce de septembre viserait (C)/(D), celle de novembre contredirait (A)/(B).

> [!question]- Lecture critique : questions à poser à toute annonce
> Grille en sept questions (chapitre 37) : (1) l'énoncé démontré est-il exactement celui du Clay ? (2) qui a relu, sur quel texte public ? (3) calculs assistés, avec quelle rigueur numérique ? (4) fichier formel : définitions fidèles, axiomes, `sorry` ? (5) la méthode traverse-t-elle les obstacles connus ? (6) cas particuliers connus retrouvés ? (7) la source dit-elle « résolu » alors que l'article dit « annoncé » ?
> Adaptation à Riemann : une équivalence exacte doit être démontrée ; les calculs numériques sur les zéros (jusqu'à $\sim3\cdot10^{12}$, de mémoire) ne peuvent que réfuter ; la preuve doit utiliser une propriété propre à $\zeta$ (produit eulérien : les fonctions de Davenport–Heilbronn ont une équation fonctionnelle analogue mais des zéros hors de la droite critique) ; retrouver PNT, régions sans zéro, cas de Weil ([[Livre RH3 Matrices aleatoires et corps finis]]).

## 5. Structures communes (chapitre 37)

### 5.1 Échelle : critique, sous- et sur-critique

| Cadre | Dilatation | Exposant | Conclusion |
|---|---|---|---|
| Navier–Stokes $d$ | $u_\lambda=\lambda u(\lambda x,\lambda^2t)$ | $\|u_\lambda(t)\|_{L^p}=\lambda^{1-d/p}\|u(\lambda^2t)\|_{L^p}$ | énergie ($p=2$) critique si $d=2$, **sur-critique** si $d\ge3$ |
| Yang–Mills $n$ | $A_\lambda=\lambda A(\lambda x)$ | $\int|F_{A_\lambda}|^2=\lambda^{4-n}\int|F_A|^2$ | invariante si $n=4$, sur-critique si $n>4$, sous-critique si $n<4$ |
| Flot de Ricci | $\tilde g(t)=\lambda^2g(t/\lambda^2)$ | $|\mathrm{Rm}|_{\tilde g}=\lambda^{-2}|\mathrm{Rm}|_g$ ; $Q_g=t\sup|\mathrm{Rm}|$ vérifie $Q_{\tilde g}(t)=Q_g(t/\lambda^2)$ | une borne $|\mathrm{Rm}|\le C/t$ est critique |

Normes critiques de Navier–Stokes en $d=3$ : $2/q+3/p=1$, par exemple $(q,p)=(\infty,3),(4,6),(8,4),(2,\infty)$ ; $(\infty,2)$ a exposant $-\tfrac12$. Force $f_\lambda=\lambda^3f(\lambda x,\lambda^2t)$ : exposant $3-\tfrac dp-\tfrac2q$, nul si $\tfrac2q+\tfrac3p=3$. Ces exposants ne prouvent ni explosion ni régularité : ils disent si l'information conservée contrôle la concentration. Voir [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre PC2 Flot de Ricci et Perelman]], [[Livre YM1 Champs de jauge et instantons]].

### 5.2 Spectres et écarts

- Cercle $\mathbb R/L\mathbb Z$ : $-d^2/dx^2$ a pour valeurs propres $(2\pi k/L)^2$, écart $(2\pi/L)^2\to0$ ; $-d^2/dx^2+m^2$ est minoré par $m^2$ **uniformément** en $L$. Moralité : écart à volume fini (automatique si spectre discret) $\ne$ masse (uniforme). C'est la nuance E1–E5 de [[Livre YM2 Axiomes reseau et ecart de masse]], où le modèle de Yang–Mills 2D sur le cercle donne $\Delta=\tfrac{3g^2L}8$ pour $SU(2)$.
- **Décroissance de Stokes** : sur $\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3$, solution régulière sans force, moyenne nulle : $\|u(t)\|_2\le e^{-\nu t}\|u(0)\|_2$ (Parseval, $|k|\ge1$ pour $k\ne0$, Grönwall) ; sur période $L$ : $e^{-\nu(2\pi/L)^2t}$. Avec force bornée $\|f\|_2\le F$ : $\|u(t)\|_2^2\le e^{-\nu t}\|u(0)\|_2^2+F^2/\nu^2$. Ne dit rien de la régularité globale.
- Autres spectres : infimum de $\mathcal F$ de Perelman = plus petite valeur propre de $-4\Delta+R$ ; Hilbert–Pólya : un opérateur autoadjoint à spectre $\{\gamma_n\}$ réels existe toujours (multiplication sur $\ell^2$) ; seule une construction *naturelle*, indépendante des zéros, aurait valeur de preuve (voir [[Livre F3 Operateurs et theorie spectrale]], [[Livre RH3 Matrices aleatoires et corps finis]]).
- Écart uniforme en $N$ pour oscillateurs découplés : $2\omega$ (trivial, sans interaction).

> [!success]- Preuve de la décroissance de Stokes
> Égalité d'énergie $\tfrac12\tfrac d{dt}\|u\|_2^2=-\nu\|\nabla u\|_2^2$. La moyenne reste nulle car $\int(u\cdot\nabla)u=\int\nabla\!\cdot(u\otimes u)=0$ et $\int\nabla p=0$. Parseval : $\|\nabla u\|_2^2=(2\pi)^3\sum|k|^2|\hat u_k|^2\ge\|u\|_2^2$. Donc $\tfrac d{dt}\|u\|_2^2\le-2\nu\|u\|_2^2$ et Grönwall.

### 5.3 Singularités

Trois problèmes d'analyse partagent la structure : solution locale régulière (existence courte), puis question de l'explosion d'une quantité critique. NS : Serrin et CKN bornent l'ensemble singulier sans l'exclure ; Ricci en dimension 3 : classification et chirurgie (Perelman) ; Yang–Mills : « singularité » dans les corrections ultraviolettes quantiques. Les techniques ne se transportent pas d'un problème à l'autre.

### 5.4 Calculabilité et vérification

Halting non décidable, théorème de Rice ; $\mathsf{NP}$ = certificats courts vérifiables vite. **Proposition** : si la validité d'une preuve se vérifie en temps polynomial dans $\mathcal F$, alors $\mathsf{PREUVE}=\{(\varphi,1^n):\varphi$ a une preuve de longueur $\le n\}\in\mathsf{NP}$ (certificat = la preuve). Si $\mathsf P=\mathsf{NP}$, recherche de preuves courtes en temps polynomial en $|\varphi|+n$ (réduction recherche $\to$ décision par fixation successive des variables de $\mathsf{SAT}$) ; observation attribuée à Gödel (lettre à von Neumann, 1956, de mémoire). Lean joue le rôle du vérificateur : il certifie la preuve pour l'énoncé écrit, ni sa compréhension ni son adéquation. Voir [[Livre PNP1 Calculabilite P NP et reductions]] et [[Livre PNP2 Circuits et barrieres]].

> [!example]- Rice et vérification de programmes
> « La machine calcule la fonction nulle » est sémantique et non triviale : indécidable par Rice. On vérifie des preuves, pas des programmes arbitraires.

## 6. Parcours selon l'objectif

- Analyse/EDP : [[Livre F1 Espaces metriques normes et Lebesgue]] $\to$ [[Livre F2 Hilbert distributions et Sobolev]] $\to$ [[Livre NS1 Lois de conservation Euler Navier-Stokes]] $\to$ [[Livre NS2 Stokes Leray et solutions faibles]] $\to$ [[Livre NS3 Solutions fortes et explosion]].
- Théorie des nombres : [[Livre F4 Analyse complexe et fonctions entieres]] $\to$ [[Livre RH1 Dirichlet et equation fonctionnelle]] $\to$ [[Livre RH2 Premiers formule explicite et zeros]] $\to$ [[Livre RH3 Matrices aleatoires et corps finis]].
- Géométrie : [[Livre F5 Groupes de Lie topologie et varietes]] $\to$ [[Livre PC1 Varietes de dimension 3 et geometrisation]] $\to$ [[Livre PC2 Flot de Ricci et Perelman]].
- Physique mathématique : [[Livre F3 Operateurs et theorie spectrale]], [[Livre F6 Probabilites et calcul]] $\to$ [[Livre YM1 Champs de jauge et instantons]] $\to$ [[Livre YM2 Axiomes reseau et ecart de masse]] ; côté physique : [[QFT 08 Jauge Higgs et Weinberg-Salam]], [[GHD 08 Matrices aleatoires et Hermite]].

## Voir aussi
Toutes les notes Livre : [[Livre F1 Espaces metriques normes et Lebesgue]] · [[Livre F2 Hilbert distributions et Sobolev]] · [[Livre F3 Operateurs et theorie spectrale]] · [[Livre F4 Analyse complexe et fonctions entieres]] · [[Livre F5 Groupes de Lie topologie et varietes]] · [[Livre F6 Probabilites et calcul]] · [[Livre NS1 Lois de conservation Euler Navier-Stokes]] · [[Livre NS2 Stokes Leray et solutions faibles]] · [[Livre NS3 Solutions fortes et explosion]] · [[Livre RH1 Dirichlet et equation fonctionnelle]] · [[Livre RH2 Premiers formule explicite et zeros]] · [[Livre RH3 Matrices aleatoires et corps finis]] · [[Livre PC1 Varietes de dimension 3 et geometrisation]] · [[Livre PC2 Flot de Ricci et Perelman]] · [[Livre YM1 Champs de jauge et instantons]] · [[Livre YM2 Axiomes reseau et ecart de masse]] · [[Livre PNP1 Calculabilite P NP et reductions]] · [[Livre PNP2 Circuits et barrieres]] · [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **Chapitre 01, intitulé** « état de l'art au 26 novembre, complété le 1er décembre » alors que le texte cite la mise à jour du Clay du **4 décembre** (et que les chapitres 28 et 32 consultent leurs sources les 4–8 décembre). Datation incohérente ; contenu non vérifié.
> 2. **Chapitre 01, tableau** : classe Yang–Mills « existence annoncée, non validée » alors que le texte rapporte l'avis favorable du comité sur l'existence ; formulation harmonisée ici : avis *formel* d'un comité, adéquation à l'énoncé Clay non confirmée. De plus le texte dit le comité « sans lien actuel avec le Clay » mais omet qu'il a été désigné par l'entreprise (ch. 32) ; le tableau cite $\mathsf{VP}\ne\mathsf{VNP}$ absent du texte du chapitre.
> 3. **Chapitre 01** : « environ $41{,}6\,\%$ » ; la borne antérieure est $5/12\approx41{,}67\,\%$ (de mémoire : Pratt–Robles–Zaharescu–Zeindler), non $41{,}6$.
> 4. **Chapitre 37, tableau** : « avant l'annonce : aucune borne sur les zéros hors de la droite critique » est inexact : il existe des estimations de densité et une proportion positive de zéros critiques ; ce qui manquait était l'exclusion de zéros hors droite au-delà des régions sans zéro classiques (ou un demi-plan $\sigma_0<1$).
> 5. **Chapitre 37** : Perelman « a reçu le prix en 2010, qu'il a décliné » : le Clay lui a *décerné* le prix, il l'a *refusé*.
> 6. **Chapitre 37, proposition sur le cercle** : $-d^2/dx^2$ est l'opérateur $\omega^2$ à une particule, pas le hamiltonien $H$ du champ ; l'écart physique du champ libre est $\min\omega$ ($m$, ou $2\pi/L$ pour $m=0$). La distinction masse/écart reste correcte.
> 7. Les deux annonces du « 20 nov. » (Alpöge, RH ; Alpöge–Buckmaster, NS), les prépublications arXiv citées et les URL de la bibliographie n'ont pas été vérifiées : **non vérifié**. Plan du livre : totaux de pages recalculés, corrects. Exposants d'échelle, Stokes, force bornée, couples critiques : vérifiés sans erreur.
