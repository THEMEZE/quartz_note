---
title: "Livre PNP2 — Circuits et barrières (ch. 36)"
tags: [livre, millenaire, p-np, circuits, relativisation, natural-proofs, algebrisation, valiant]
---

# Livre PNP2 — Circuits, bornes inférieures et barrières

> [!abstract] En bref
> Prouver $\mathsf P\ne\mathsf{NP}$ = borne inférieure pour un problème explicite. On voit les circuits booléens ($\mathsf P\subset\mathsf{P/poly}$), les seules bornes connues (modèles restreints : DNF, $\mathsf{AC}^0$, monotone), puis les **trois barrières** : relativisation (Baker–Gill–Solovay, démontrée), preuves naturelles (Razborov–Rudich **[admis]**), algébrisation (Aaronson–Wigderson **[admis]**). Enfin circuits arithmétiques ($\mathsf{VP}$ contre $\mathsf{VNP}$) et lecture critique des annonces de 2026.
> $\mathsf P$ contre $\mathsf{NP}$ reste **ouvert**. Prérequis : [[Livre PNP1 Calculabilite P NP et reductions]].

## 1. Circuits booléens et $\mathsf{P/poly}$

Circuit = suite de portes $\wedge,\vee,\neg$ ; taille = nombre de portes. $\mathsf{P/poly}$ = langages décidés par une famille $(C_n)$ de taille $\le p(n)$, **sans uniformité**.

**Proposition.** Un langage décidé en temps $T(n)\ge n$ par une machine à un ruban a des circuits de taille $O(T^2)$ ; donc $\mathsf P\subset\mathsf{P/poly}$.
*Preuve.* Le tableau de Cook–Levin ([[Livre PNP1 Calculabilite P NP et reductions]]) sans variables libres : chaque case de la ligne $i+1$ est $\nu$ de trois cases de la ligne $i$ (circuit de taille constante) ; $(T+1)^2$ cases.

- $\mathsf{P/poly}\supsetneq\mathsf P$ : contient des langages **indécidables** ($\{1^n:\text{la }n\text{-ième machine s'arrête sur }\varepsilon\}$, chaque $C_n$ est une constante). D'où la condition d'uniformité (calculer $C_n$ en temps poly).
- $\mathsf{NP}\not\subset\mathsf{P/poly}\Rightarrow\mathsf P\ne\mathsf{NP}$ (conjecture plus forte).
- Shannon : presque toute fonction booléenne exige des circuits de taille exponentielle (non constructif). Pour une fonction **explicite** de $\mathsf{NP}$ : seulement $\approx3n$ (Find–Golovnev–Hirsch–Kulikov 2016, Li–Yang 2022 ; de mémoire, non vérifié).

> [!warning]- Précision sur le calcul de $\mathsf P\subset\mathsf{P/poly}$
> Le $\nu$ utilisé ici est celui de [[Livre PNP1 Calculabilite P NP et reductions]] : il faut y inclure le cas $D=0$ (erreur corrigée en PNP1), sinon le circuit ne simule pas la machine.

## 2. Ce que l'on sait prouver : modèles restreints

> [!tip] Parité et DNF/CNF
> Toute DNF (ou CNF) calculant $x_1\oplus\cdots\oplus x_n$ a au moins $2^{n-1}$ termes (clauses).

*Preuve.* Un terme satisfaisable $T$ qui omet $x_i$ reste satisfait en changeant $x_i$, or la parité change : donc chaque terme fixe toutes les variables, donc une seule affectation ; il y a $2^{n-1}$ affectations de parité $1$. CNF : $\neg\Psi$ est une DNF de la parité de $(\neg x_1,x_2,\dots)$, même taille.

| Modèle | Résultat | Statut |
|---|---|---|
| $\mathsf{AC}^0$ (profondeur constante, fan-in non borné) | parité $\notin\mathsf{AC}^0$, borne exponentielle | **[admis]** Furst–Saxe–Sipser, Ajtai, Håstad |
| circuits monotones | $\mathsf{CLIQUE}$ : taille $n^{\Omega(\log n)}$ (Razborov 1985), puis exponentielle (Alon–Boppana) | **[admis]** |
| circuits généraux | $\approx3n$ | de mémoire |

> [!warning]- Correction : attribution de la borne monotone
> **Source.** « les circuits monotones qui décident $\mathsf{CLIQUE}$ exigent une taille exponentielle (Razborov, 1985, améliorée par Alon et Boppana) ».
> **Correct.** Razborov (1985) obtient une borne **super-polynomiale** ($n^{\Omega(\log n)}$ ; méthode des approximations) ; c'est Alon–Boppana (1987) qui la portent à **exponentielle**. Attribuer l'exponentielle à Razborov puis dire « améliorée » est incohérent. (De mémoire : non revérifié dans la littérature.)

> [!example]- Exercices : tailles, profondeur, formules
> - $n$ bits en conjonction : arbre équilibré, $n-1$ portes, profondeur $\lceil\log_2n\rceil$ ; DNF à $1$ terme, CNF à $n$ clauses (le $\vee$ : dual). Aucune forme exponentielle, contrairement à la parité.
> - **Formule** (arbre, pas de partage) pour la parité de $n=2^k$ bits via $x\oplus y=(x\vee y)\wedge\neg(x\wedge y)$ : chaque argument est dupliqué, $L(n)=4L(n/2)$, $L(1)=1$, soit $L(2^k)=n^2$ feuilles. Avec partage : taille linéaire.

## 3. Relativisation

Machine à oracle $M^A$ : une requête « $y\in A$ ? » coûte un pas. $\mathsf P^A$, $\mathsf{NP}^A$.

> [!tip] Baker–Gill–Solovay (1975)
> Il existe $A,B$ avec $\mathsf P^A=\mathsf{NP}^A$ et $\mathsf P^B\ne\mathsf{NP}^B$.

- $A$ = langage $\mathsf{PSPACE}$-complet (ex. $\mathsf{TQBF}$, **[admis]**) : $\mathsf{PSPACE}\subset\mathsf P^A\subset\mathsf{NP}^A\subset\mathsf{NPSPACE}=\mathsf{PSPACE}$ (Savitch, **[admis]**).
- $B$ : $L_B=\{1^n:\exists y\in B,|y|=n\}\in\mathsf{NP}^B$ toujours ; on construit $B$ pour que $L_B\notin\mathsf P^B$ par diagonalisation.

> [!success]- Preuve de l'oracle $B$ (vérifiée, détail)
> Énumérer les machines à oracle polynomiales $M_i$ (temps $p_i$). À l'étape $i$, $B$ est fixé sur les longueurs $<n_i$, avec $n_i>p_{i-1}(n_{i-1})$ et $2^{n_i}>p_i(n_i)$. Exécuter $M_i(1^{n_i})$ en répondant « non » aux requêtes de longueur $\ge n_i$.
> - Si $M_i$ **accepte** : ne rien mettre dans $B$ à la longueur $n_i$ ; $1^{n_i}\notin L_B$, $M_i$ se trompe.
> - Si $M_i$ **rejette** : elle a posé $\le p_i(n_i)<2^{n_i}$ requêtes, donc un mot $y$ de longueur $n_i$ n'a pas été interrogé ; on le met dans $B$ : $1^{n_i}\in L_B$, et le calcul de $M_i$ est inchangé (les mots ajoutés ensuite sont de longueur $\ge n_{i+1}>p_i(n_i)$, hors de portée).
> Aucune $M_i$ ne décide $L_B$. (Il n'est pas nécessaire que chaque machine apparaisse une infinité de fois, contrairement à ce que dit le livre : une seule étape suffit.)

**Conséquence.** Une preuve de $\mathsf P\ne\mathsf{NP}$ (ou de $=$) valable avec tout oracle **relativise** et ne peut exister : elle contredirait $A$ (resp. $B$). La diagonalisation pure et la simulation relativisent, d'où l'insuffisance de la méthode de la hiérarchie en temps (voir [[Livre PNP1 Calculabilite P NP et reductions]]). $\mathsf{IP}=\mathsf{PSPACE}$ ne relativise pas **[admis]** : la barrière est franchissable, mais n'a pas donné $\mathsf P\ne\mathsf{NP}$.

> [!example]- Exercices sur les oracles
> - $A=\emptyset$ : $\mathsf P^A=\mathsf P$, $\mathsf{NP}^A=\mathsf{NP}$ (réponse toujours « non »).
> - $A\in\mathsf P\Rightarrow\mathsf P^A=\mathsf P$ (requêtes de longueur $\le p(n)$, coût $p(n)\,q(p(n))$).
> - $\mathsf{NP}\cup\mathsf{coNP}\subset\mathsf P^{\mathsf{SAT}}$ (Cook–Levin : une requête ; négation pour $\mathsf{coNP}$).

## 4. Preuves naturelles et algébrisation

**Preuves naturelles** (Razborov–Rudich 1994, **[admis]**). Une propriété $\Pi$ de fonctions booléennes est *naturelle* si :

| Condition | Sens |
|---|---|
| constructive | testable en temps poly en la table de vérité |
| grande | satisfaite par une fraction non négligeable des fonctions |
| utile contre $\mathsf{P/poly}$ | aucune fonction de $\mathsf{P/poly}$ ne la satisfait |

Énoncé : si des générateurs pseudo-aléatoires de qualité suffisante existent (hypothèse cryptographique), il n'y a **pas de preuve naturelle** de $\mathsf{NP}\not\subset\mathsf{P/poly}$. La plupart des bornes pour modèles restreints (§2) sont naturelles ; obstacle **conditionnel**.

**Algébrisation** (Aaronson–Wigderson 2008, **[admis]**). Les techniques qui étendent les oracles en polynômes sur corps finis (celles de $\mathsf{IP}=\mathsf{PSPACE}$) ne suffisent pas à trancher $\mathsf P$ contre $\mathsf{NP}$.

Les barrières disent quelles familles de méthodes sont **insuffisantes**, pas que la preuve est impossible. Toute annonce de séparation doit répondre : pourquoi ne relativise-t-elle pas, n'est-elle pas naturelle, n'algébrise-t-elle pas ?

## 5. Circuits arithmétiques : $\mathsf{VP}$ contre $\mathsf{VNP}$

Circuit arithmétique sur un corps $F$ : $+,\times$, variables, constantes. $\mathsf{VP}$ : polynômes de degré poly à circuits de taille poly. $\mathsf{VNP}$ : $f_n(x)=\sum_{e\in\{0,1\}^m}g_n(x,e)$ avec $(g_n)\in\mathsf{VP}$, $m$ poly.
$$\operatorname{per}(X)=\sum_{\sigma\in\mathfrak S_m}\prod_{i=1}^mx_{i\sigma(i)},\qquad \det X=\sum_\sigma\operatorname{sgn}(\sigma)\prod_ix_{i\sigma(i)}.$$

- **Valiant 1979 [admis]** : $\operatorname{per}$ est $\mathsf{VNP}$-complet si $\operatorname{car}F\ne2$ ; $\det\in\mathsf{VP}$. En caractéristique $2$, $\operatorname{per}=\det$ (on utilise le polynôme des cycles hamiltoniens).
- **Conjecture de Valiant** : $\mathsf{VP}\ne\mathsf{VNP}$. Version algébrique de $\mathsf P\ne\mathsf{NP}$ ; **aucune implication démontrée** entre les deux dans le livre.
- Exemple (**vérifié**) : $X=\begin{pmatrix}1&2&0\\0&1&3\\4&0&1\end{pmatrix}$ : $\operatorname{per}X=\det X=25$ (seuls l'identité et un 3-cycle, tous deux pairs, contribuent).
- **Ryser** : $\operatorname{per}X=(-1)^m\sum_{S\subset[m]}(-1)^{|S|}\prod_i\sum_{j\in S}x_{ij}$, en $O(m^22^m)$ opérations contre $m\cdot m!$. **Vérifié** sur 100 matrices $m\le5$ ; $m=2$ à la main. Exponentiel : la conjecture dit qu'on ne peut pas faire polynomial.
- $\operatorname{per}X>0$ pour $X\in\mathbb N^{m\times m}$ $\iff$ couplage parfait du graphe biparti du support (décision dans $\mathsf P$) ; mais **calculer** $\operatorname{per}$ est $\#\mathsf P$-complet pour les matrices $0$-$1$ (Valiant, **[admis]**), alors que $\det$ se calcule par pivot de Gauss.

> [!warning]- Correction : pas de « formule » de Ryser démontrée pour $m$ général dans le livre
> L'exercice demande « Montrer, pour $m=2$, que… » : seul $m=2$ est prouvé, le cas général est admis. J'ai vérifié numériquement $m\le5$ (100 matrices aléatoires entières de $\{0..3\}$) ; la formule est classique et exacte pour tout $m$ (preuve par inclusion–exclusion sur les colonnes non utilisées).

## 6. Annonces de 2026

> [!warning] Non vérifié
> Tout ce qui suit est **rapporté par le livre à partir de sources secondaires**. Je n'ai pas pu accéder aux textes originaux ni aux fichiers Lean, et je ne les ai pas lus. À traiter comme des allégations. L'auteur note lui-même qu'il n'est pas neutre (certains textes sont attribués à des modèles de son éditeur).

| Annonce (selon le livre) | Affirmation rapportée | Statut |
|---|---|---|
| ETH, 26 oct. 2026 | algorithme déterministe pour $k$-$\mathsf{SAT}$ (décision et comptage) en $2^{O(n\log\log n/\sqrt{\log n})}$ : réfuterait ETH et SETH | non validée |
| $\mathsf{VP}\ne\mathsf{VNP}$, 23 nov. 2026 | bornes **quasi-polynomiales** pour le permanent ($m^{c(\log m)^{1/3}}$) et en « border size » ($\exp(\Omega((\log n)^{5/4}))$) | non validée |
| $\mathsf P$ contre $\mathsf{NP}$ | non résolu selon Clay ; rumeurs de résolution sans preuve | **ouvert** |

Lecture mathématique (indépendante de la véracité des annonces) :

- **ETH** : $\exists c>0$, $3$-$\mathsf{SAT}$ exige $2^{cn}$ ; plus forte que $\mathsf P\ne\mathsf{NP}$. Un algorithme en $2^{o(n)}$ réfuterait l'ETH mais pas $\mathsf P\ne\mathsf{NP}$. $2^{O(n\log\log n/\sqrt{\log n})}=2^{o(n)}$ : la borne annoncée est bien sous-exponentielle.
- **Bornes $2^{\Omega((\log m)^c)}$, $c>1$** : **super-polynomiales**, donc suffiraient pour la conjecture de Valiant sur les corps concernés, sans approcher l'exponentielle $2^{\Omega(m)}$ conjecturée, et **sans conséquence directe** sur les circuits booléens ni sur $\mathsf P$ contre $\mathsf{NP}$.
- **Lean** certifie l'implication à partir des axiomes ; la **fidélité** des définitions (circuit, $\mathsf{VP}$, $\mathsf{VNP}$, caractéristique, modèle de machine) demande une lecture humaine. Les sources n'analysent pas ces annonces au regard des trois barrières.

> [!question]- Piste de l'auteur : grille d'examen d'une annonce de $\mathsf P\ne\mathsf{NP}$
> 1. Énoncé exact : langage, modèle, uniformité, $\mathsf{NP}\not\subset\mathsf{P/poly}$ ou seulement $\mathsf P\ne\mathsf{NP}$ ?
> 2. Relativise-t-elle ? (alors fausse, BGS.) 3. Est-elle naturelle ? (alors contredit une hypothèse crypto usuelle.) 4. Algébrise-t-elle ?
> 5. Retrouve-t-elle parité/$\mathsf{AC}^0$/monotone, et où s'arrête-t-elle sur les modèles restreints ?
> 6. Borne précise vs l'état de l'art ($\approx3n$) ?
> 7. Qui a relu, sur quelle base, texte public ? 8. Fichier Lean : théorème principal, axiomes (`#print axioms`), `sorry`, adéquation à l'énoncé de Clay.
> 9. Si le texte vient d'une IA : que reste-t-il après lecture humaine ? Une annonce n'est pas une preuve acceptée.

> [!warning]- Erreurs corrigées dans les sources
> 1. **Ch. 36, circuits monotones** : l'exponentielle est attribuée à Razborov (1985) alors qu'elle est d'Alon–Boppana ; Razborov : $n^{\Omega(\log n)}$ (de mémoire, non revérifié).
> 2. **Ch. 36, BGS** : « chaque machine apparaît une infinité de fois » est inutile (une étape par machine suffit) ; preuve par ailleurs correcte (relue).
> 3. **Ch. 36, $\mathsf P\subset\mathsf{P/poly}$** : repose sur la règle locale $\nu$ du ch. 34, qui oubliait $D=0$ (voir [[Livre PNP1 Calculabilite P NP et reductions]]).
> 4. **Ryser** : seul $m=2$ prouvé dans le livre ; testé ici pour $m\le5$.
> 5. Vérifiés sans erreur : parité DNF/CNF, per/det de l'exemple ($25$), formule de parité à $n^2$ feuilles, oracles, $\mathsf{NP}\cup\mathsf{coNP}\subset\mathsf P^{\mathsf{SAT}}$, $\operatorname{per}>0\iff$ couplage parfait.
> 6. Annonces de 2026 : contenu **non vérifié** ; je ne tranche pas.

## Voir aussi

- [[Livre PNP1 Calculabilite P NP et reductions]] : Cook–Levin, réductions, hiérarchie en temps.
- [[Livre 00 Etat de l art et structures communes]] : statut des cinq problèmes, annonces d'automne 2026.
- [[Livre F6 Probabilites et calcul]] : outils probabilistes (pseudo-aléa, Shannon).
- [[Livre RH3 Matrices aleatoires et corps finis]] : autre problème où les corps finis et polynômes sur $\mathbb F_q$ jouent un rôle.
- [[Maths 01 Algebre lineaire et Hilbert]] : déterminant, algèbre linéaire derrière $\det\in\mathsf{VP}$.
- [[00 Index]]
