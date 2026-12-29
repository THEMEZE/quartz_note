---
title: "Livre PNP1 — Calculabilité, P, NP et réductions (ch. 33–35)"
tags: [livre, millenaire, p-np, calculabilite, turing, cook-levin, np-completude, approximation]
---

# Livre PNP1 — Calculabilité, $\mathsf P$, $\mathsf{NP}$ et réductions

> [!abstract] En bref
> On fixe le modèle (machines de Turing), on prouve l'indécidabilité de l'arrêt (diagonale, Rice) et la hiérarchie en temps ($\mathsf P\subsetneq\mathsf{EXP}$). Puis $\mathsf{NP}$ = certificats = non-déterminisme, **Cook–Levin** ($\mathsf{SAT}$ est $\mathsf{NP}$-complet), $3$-$\mathsf{SAT}$, et l'atelier de réductions (clique, $\mathsf{VC}$, $\mathsf{SUBSET\text{-}SUM}$) avec optimisation/approximation.
> **Rien ici ne résout $\mathsf P$ contre $\mathsf{NP}$** : problème **ouvert** (Clay). Tout est classique (1936–1975) ; ce qui est admis est signalé **[admis]**. Suite : barrières et circuits dans [[Livre PNP2 Circuits et barrieres]].

## 1. Machines, universalité, indécidabilité (ch. 33)

**Modèle.** Ruban infini à droite, alphabet $\Gamma\supset\{0,1,\sqcup\}$, états $Q$ avec $q_{\rm acc},q_{\rm rej}$, $\delta:Q'\times\Gamma\to Q\times\Gamma\times\{-1,0,+1\}$. Temps $T_M(n)=\max_{|w|=n}t_M(w)$ ; $\mathsf P$ = langages décidés avec $T_M(n)\le n^k+k$.

| Résultat | Énoncé | Statut |
|---|---|---|
| $k$ rubans $\to$ 1 ruban | $t(n)\ge n\Rightarrow O(t^2)$ ; donc $\mathsf P$ ne dépend pas de $k$ | démontré |
| Machine universelle $U$ | simule $t$ pas de $M$ en $O(\lvert\langle M\rangle\rvert\,t\log t)$ (2 rubans) | **[admis]** (Hennie–Stearns) |
| Diagonale | $L_d=\{\langle M\rangle: M\text{ n'accepte pas }\langle M\rangle\}$ non semi-décidable ; $K$ semi-décidable, indécidable | démontré |
| Arrêt | $\mathsf{HALT}$ semi-décidable, indécidable ($K\le_m\mathsf{HALT}$) | démontré |
| Rice | toute propriété sémantique non triviale de $L(M)$ est indécidable | démontré |
| Hiérarchie en temps | $f,g$ constructibles, $f\log f=o(g)\Rightarrow\mathsf{DTIME}(f)\subsetneq\mathsf{DTIME}(g)$ | **[admis]**, esquisse |
| $\mathsf P\subsetneq\mathsf{EXP}$ | conséquence de la hiérarchie | démontré |
| Cobham–Edmonds, Church–Turing | robustesse de $\mathsf P$ / de « calculable » | principes, pas théorèmes |

**Proposition (complémentaire).** $L$ décidable $\iff$ $L$ et $\overline L$ semi-décidables (on alterne un pas de chaque machine).

**Diagonale (idée).** Si $M_0$ semi-décidait $L_d$ : $\langle M_0\rangle\in L_d\iff\langle M_0\rangle\notin L(M_0)=L_d$. Absurde. Si $K$ était décidable, $L_d=\overline K\cap\{\text{codes}\}$ le serait.

**Corollaire $\mathsf P\subsetneq\mathsf{EXP}$.** $\mathsf{DTIME}(2^n)\subsetneq\mathsf{DTIME}(2^{2n})\subset\mathsf{EXP}$ et $\mathsf P\subset\mathsf{DTIME}(2^n)$. Donc **au moins une** de $\mathsf P\subset\mathsf{NP}$, $\mathsf{NP}\subset\mathsf{EXP}$ est stricte (on ignore laquelle). La diagonalisation relativise : voir [[Livre PNP2 Circuits et barrieres#3. Relativisation]].

> [!success]- Preuve : un ruban suffit (coût quadratique)
> La machine à un ruban $M'$ a des cases à $k$ pistes (symbole + marque de tête). Pour un pas de $M$ elle balaie de la case la plus à gauche à la plus à droite touchées (mémorisant les $k$ symboles lus dans l'état), puis revient en appliquant $\delta$. Après $s\le t$ pas, $O(t)$ cases ont été touchées (avec $t\ge n$) : un pas coûte $O(t)$, au total $O(t^2)$. Corollaire : $T\le n^k+k\Rightarrow O(T^2)$ encore polynomial.

> [!success]- Preuve : $\mathsf{HALT}$ et Rice
> **Arrêt.** $K\le_m\mathsf{HALT}$ : à $\langle M\rangle$ on associe $(\langle M'\rangle,\langle M\rangle)$, où $M'$ exécute $M$ puis **boucle** si $M$ rejette. $M'$ s'arrête sur $\langle M\rangle$ ssi $M$ accepte $\langle M\rangle$.
> **Rice.** $\mathcal P$ non trivial ; quitte à passer au complémentaire, $\emptyset\notin\mathcal P$ ; soit $L(M_1)\in\mathcal P$. À $(\langle M\rangle,x)$ on associe $M'$ : sur $y$, exécuter $M(x)$ puis, si elle s'arrête, $M_1(y)$. Alors $L(M')=L(M_1)\in\mathcal P$ si $M(x)$ s'arrête, $\emptyset\notin\mathcal P$ sinon : un décideur de $\mathcal P$ déciderait $\mathsf{HALT}$.
> Les propriétés du **code** ou du comportement **borné** (« $\ge5$ états », « s'arrête en $<100$ pas ») sont décidables : Rice ne s'applique qu'aux propriétés de $L(M)$.

> [!example]- Esquisse de la hiérarchie en temps
> $D$ sur $x=\langle M\rangle1^j$ simule $M(x)$ avec une horloge de $g(|x|)$ pas, puis fait le contraire de $M$ (si $M$ a fini à temps). $D$ tourne en $O(g)$ grâce à la simulation en $t\log t$ et à la constructibilité de $g$. Si $L(D)\in\mathsf{DTIME}(f)$ via $M$, on prend $j$ assez grand pour que $f(|x|)\log f(|x|)$ tienne dans l'horloge : $D(x)\ne M(x)$, absurde.

> [!example]- Castor affairé $\mathrm{BB}(n)$ (max de pas des machines à $n$ états qui s'arrêtent sur $\varepsilon$)
> Si $\mathrm{BB}\le g$ calculable à partir d'un certain rang, on déciderait « $M$ s'arrête sur $\varepsilon$ ? » en simulant $g(n)$ pas : contradiction. Donc $\mathrm{BB}$ n'est majorée par aucune fonction calculable.
> (Le livre n'énonce que « $\mathrm{BB}>g$ pour une infinité de $n$ » ; c'est en fait vrai pour **tout $n$ assez grand** : appliquer l'argument à $g'(n)=\max_{k\le n}g(k)$, croissante.)

> [!question]- Piste de l'auteur : que vaut « $\mathsf P$ robuste » ?
> Les machines RAM se simulent avec un surcoût polynomial (quadratique/cubique) : la classe $\mathsf P$ ne dépend pas du modèle « raisonnable ». C'est une thèse d'expérience (Cobham–Edmonds), pas un théorème ; les ordinateurs quantiques sont le cas où elle est mise en doute pour $\mathsf{BQP}$.

## 2. $\mathsf{NP}$, non-déterminisme, Cook–Levin (ch. 34)

**Définition.** $L\in\mathsf{NP}$ s'il existe un polynôme $p$ et $V\in\mathsf P$ avec $x\in L\iff\exists y,\ |y|\le p(|x|),\ V(x,y)$.

**Théorème.** $\mathsf{NP}=\bigcup_k\mathsf{NTIME}(n^k)$ (le « N » est « non déterministe », pas « non polynomial »). Preuve : certificat $\leftrightarrow$ suite des choix non déterministes ($\le d$ transitions, mot de $\{1..d\}^{t(n)}$).

**Réductions.** $A\le_pB$ : $f$ polynomiale avec $x\in A\iff f(x)\in B$. $B$ est $\mathsf{NP}$-complet s'il est dans $\mathsf{NP}$ et $\mathsf{NP}$-difficile. Si un $\mathsf{NP}$-complet est dans $\mathsf P$, alors $\mathsf P=\mathsf{NP}$.

> [!tip] Théorème de Cook–Levin (1971/1973)
> $\mathsf{SAT}$ (CNF satisfaisable) est $\mathsf{NP}$-complet. Donc $\mathsf P=\mathsf{NP}\iff\mathsf{SAT}\in\mathsf P\iff 3\text{-}\mathsf{SAT}\in\mathsf P$.

**Schéma de preuve.** $L\in\mathsf{NP}$, $V$ décidé par une machine déterministe $M$ en temps $T$ poly sur $x\#y$, $|y|=p$ (certificat complété à longueur exacte). Tableau $(T+1)\times(T+1)$ de cases dans $C=\Gamma\cup(Q\times\Gamma)$, variables $x_{i,j,c}$ (« case $j$ contient $c$ à l'instant $i$ »). La formule $\varphi_x=\varphi_{\rm cell}\wedge\varphi_{\rm init}\wedge\varphi_{\rm move}\wedge\varphi_{\rm acc}$ :

- $\varphi_{\rm cell}$ : exactement un symbole par case ;
- $\varphi_{\rm init}$ : ligne $0$ $=(q_0,x_1)x_2\cdots x_n\#\,y\,\sqcup\cdots$, les cases de $y$ sont **libres** dans $\{0,1\}$ (ce sont les inconnues = le certificat) ;
- $\varphi_{\rm move}$ : $\bigwedge(\neg x_{i,j-1,a}\vee\neg x_{i,j,b}\vee\neg x_{i,j+1,c}\vee\neg x_{i+1,j,d})$ pour $d\ne\nu(a,b,c)$, où $\nu$ est la **règle locale** (fenêtre $1\times3\to$ case suivante) ;
- $\varphi_{\rm acc}$ : une case de la dernière ligne contient $q_{\rm acc}$.

Taille : $(T+1)^2|C|$ variables, $O(T^2|C|^4)$ clauses, calculée en temps poly. Correction : $x\in L\iff\exists y$ accepté $\iff\varphi_x$ satisfaisable. Les affectations satisfaisantes sont **en bijection** avec les certificats acceptés (réduction parcimonieuse : base de $\#\mathsf P$).

> [!warning]- Correction : la règle locale $\nu$ oublie le déplacement $D=0$
> **Source (ch. 34).** $\nu$ est défini par : (i) si $b=(q,s)$, $q$ non final, $\nu(a,b,c)=s'$ où $\delta(q,s)=(q',s',D)$ ; (ii)–(iii) la case d'arrivée de la tête reçoit $(q',b)$ quand $D=\pm1$. Or le modèle du chapitre 33 autorise $D\in\{-1,0,+1\}$.
> **Problème.** Si $D=0$, la tête reste sur place et la case doit contenir $(q',s')$, pas $s'$ : la tête disparaît du tableau, la ligne suivante ne code plus une configuration.
> **Version correcte.** (i) $\nu(a,b,c)=(q',s')$ si $D=0$, $s'$ si $D=\pm1$ ; le reste est inchangé.
> **Vérifié** (script `/home/claude/vchk/pnp/chk.py`) : sur 294 machines aléatoires à 4 états (décalage $D\in\{-1,0,1\}$), la règle du livre échoue sur 167 (celles utilisant $D=0$), la règle corrigée sur 0. Alternative : se restreindre à $D=\pm1$ (sans perte de généralité, au prix d'un facteur $2$ en temps).

> [!warning]- Précision : longueur exacte du certificat
> Le livre remplace $y$ par $y10^{p(n)-|y|-1}$ : cela exige $|y|\le p(n)-1$ ; il faut donc prendre $p=p_0+1$ où $p_0$ est la borne initiale (et $V'$ rejette les mots non de la forme $y10^k$).

**$3$-$\mathsf{SAT}$ est $\mathsf{NP}$-complet.** Clause $(\ell_1\vee\cdots\vee\ell_k)$, $k\ge4$, remplacée par ($k-3$ variables fraîches $z_i$)
$$(\ell_1\vee\ell_2\vee z_1)\wedge(\neg z_1\vee\ell_3\vee z_2)\wedge\cdots\wedge(\neg z_{k-4}\vee\ell_{k-2}\vee z_{k-3})\wedge(\neg z_{k-3}\vee\ell_{k-1}\vee\ell_k).$$
Si $\ell_r$ est vrai : $z_i=1$ pour $i<r-1$, $z_i=0$ sinon. Si tous les $\ell_i$ sont faux : $z_1=1$, puis $z_2=1$, …, $z_{k-3}=1$ et la dernière clause est fausse. (**Vérifié** numériquement pour $k=4..8$.) En revanche $2$-$\mathsf{SAT}\in\mathsf P$ et $\mathsf{HORN\text{-}SAT}\in\mathsf P$ (propagation de faits : on met à vrai le strict nécessaire, puis on teste les clauses négatives).

> [!example]- Codage CNF des portes (CIRCUIT-SAT $\le_p3$-SAT)
> $z=x\wedge y$ : $(\neg z\vee x)(\neg z\vee y)(z\vee\neg x\vee\neg y)$ ; $z=x\vee y$ : $(z\vee\neg x)(z\vee\neg y)(\neg z\vee x\vee y)$ ; $z=\neg x$ : $(\neg z\vee\neg x)(z\vee x)$ ; $z=x\oplus y$ : $(\neg x\vee\neg y\vee\neg z)(x\vee y\vee\neg z)(x\vee\neg y\vee z)(\neg x\vee y\vee z)$. Pour un circuit : une CNF par porte + la clause $(g_s)$. « Exactement un parmi $k$ » : $1+\binom k2$ clauses.

> [!example]- Compléments : $\mathsf{coNP}$, Ladner, 3 occurrences
> - $\mathsf{UNSAT}$ est $\mathsf{coNP}$-complet ; $\mathsf{NP}=\mathsf{coNP}\iff\mathsf{UNSAT}\in\mathsf{NP}$ ; $\mathsf{NP}\ne\mathsf{coNP}\Rightarrow\mathsf P\ne\mathsf{NP}$ (car $\mathsf P$ est clos par complémentaire).
> - **Ladner (1975)** **[admis]** : si $\mathsf P\ne\mathsf{NP}$, il existe $L\in\mathsf{NP}\setminus\mathsf P$ non $\mathsf{NP}$-complet.
> - $3$-$\mathsf{SAT}$ reste complet si chaque variable apparaît $\le3$ fois : remplacer les $k\ge4$ occurrences de $x$ par $x^{(1)},\dots,x^{(k)}$ et ajouter le cycle d'implications $(\neg x^{(i)}\vee x^{(i+1)})$.
> - Réductions de Karp (1972, many-one) vs Cook (1971, Turing) : many-one $\Rightarrow$ Turing ; $\mathsf{SAT}\le_m\mathsf{UNSAT}$ équivaut à $\mathsf{NP}=\mathsf{coNP}$.

## 3. Atelier de réductions (ch. 35)

Recette : (1) $B\in\mathsf{NP}$ ; (2) choisir $A$ $\mathsf{NP}$-complet ; (3) $f$ polynomiale ; (4) $x\in A\iff f(x)\in B$ **dans les deux sens**.

| Problème | Réduction | Idée |
|---|---|---|
| $\mathsf{CLIQUE}$ | depuis $3$-$\mathsf{SAT}$ | construction standard (un sommet par littéral de clause, arêtes entre littéraux compatibles) ; l'exercice du livre n'a pas été relu |
| $\mathsf{IS}$ | $\mathsf{CLIQUE}\le_p\mathsf{IS}$ | $(G,k)\mapsto(\overline G,k)$ |
| $\mathsf{VC}$ | $\mathsf{IS}\le_p\mathsf{VC}$ | $S$ indépendant $\iff V\setminus S$ recouvrement : $(G,k)\mapsto(G,|V|-k)$ |
| $\mathsf{SET\text{-}COVER}$ | $\mathsf{VC}\le_p$ | $U=E$, $S_v=$ arêtes incidentes à $v$ |
| $\mathsf{SUBSET\text{-}SUM}$ | depuis $3$-$\mathsf{SAT}$ | nombres en base $10$, colonnes variables/clauses |
| $\mathsf{KNAPSACK}$ (décision) | depuis $\mathsf{SUBSET\text{-}SUM}$ | $v_i=w_i=a_i$, $W=V=t$ |
| $\mathsf{TSP}$ | depuis $\mathsf{HAM}$ | distances $1$/$2$ ; $\mathsf{HAM}$ complet **[admis]** (Karp) |

> [!tip] $\mathsf{SUBSET\text{-}SUM}$ est $\mathsf{NP}$-complet
> $\varphi$ à $n$ variables, $m$ clauses. Nombres à $n+m$ chiffres (base $10$) : pour chaque $x_i$, $v_i$ (vrai) et $v_i'$ (faux) avec un $1$ en colonne $i$ et un $1$ en colonne $n+j$ si le littéral figure dans $C_j$ ; pour chaque clause deux « marges » ($1$ en colonne $n+j$) ; cible $t=1^n3^m$. Somme par colonne $\le5<10$ : **pas de retenue**. $\Rightarrow$ : $c_j\in\{1,2,3\}$ littéraux vrais + $0,1,2$ marges $=3$. $\Leftarrow$ : colonne $i$ choisit une valeur de $x_i$ ; colonne $n+j$ : $3=c_j+(\le2)\Rightarrow c_j\ge1$.
> **Vérifié** sur 300 formules aléatoires (satisfaisabilité $\iff$ somme atteinte) ; exemple $\varphi=(x_1\vee\neg x_2)$ : $v_1=101,v_1'=100,v_2=010,v_2'=011$, marges $001$, cible $113$.

**Pseudo-polynomial.** $\mathsf{SUBSET\text{-}SUM}$ en $O(rt)$ (tableau des sommes atteignables), exponentiel en $\log t$ : pas de contradiction. Fortement $\mathsf{NP}$-complet = encore complet en unaire ; $\mathsf{SUBSET\text{-}SUM}$ ne l'est pas sauf si $\mathsf P=\mathsf{NP}$. $\mathsf{KNAPSACK}$ en $O(nW)$.

**Optimisation $\simeq$ décision (auto-réductibilité).** Pour $\mathsf{VC}$ : $\tau(G)$ par $|V|+1$ appels, puis solution en $O(|V|)$ appels : pour $v$, si $G'-v$ a un recouvrement de taille $t-1$ on prend $v$ ; sinon tout recouvrement optimal contient $N(v)$ et on passe à $(G'-v-N(v),t-|N(v)|)$.

### Approximation

$\rho$-approximation : valeur $\le\rho\,\mathrm{OPT}$ (min) ou $\ge\mathrm{OPT}/\rho$ (max), temps polynomial.

| Problème | Résultat | Preuve |
|---|---|---|
| $\mathsf{VC}$ | facteur $2$ | couplage maximal $M$ : $V(M)$ recouvre, $|V(M)|=2|M|\le2\,\mathrm{OPT}$ |
| $\mathsf{MAX\text{-}3SAT}$ (3 variables distinctes par clause) | $\frac78$ | tirage uniforme : clause fausse avec prob. $2^{-3}$ ; espérance $\frac78m$ |
| $\mathsf{MAX\text{-}3SAT}$ | $\frac78$ optimal si $\mathsf P\ne\mathsf{NP}$ | Håstad 2001, via PCP **[admis]** |
| $\mathsf{MAX\text{-}CUT}$ | facteur $2$ | recherche locale : chaque sommet a $\ge\frac12$ de ses arêtes coupées, valeur $\ge|E|/2$ ; $\le|E|$ étapes |
| $\mathsf{KNAPSACK}$ | FPTAS en $O(n^3/\varepsilon)$ | arrondi $v_i'=\lfloor v_i/K\rfloor$, $K=\varepsilon V/n$ ; perte $\le nK=\varepsilon V\le\varepsilon\,\mathrm{OPT}$ |
| $\mathsf{TSP}$ général | pas de $\rho(n)$-approx. si $\mathsf P\ne\mathsf{NP}$ | $\mathsf{HAM}$ : arêtes de $G$ de poids $1$, autres $\lceil\rho n\rceil+1$ |

(Preuves relues et correctes ; le livre annonce des tests numériques pour le FPTAS et $\mathsf{MAX\text{-}CUT}$, que je n'ai **pas** refaits. La méthode des espérances conditionnelles dérandomise $\frac78$, non démontrée ici.)

> [!warning]- Correction : « les réductions ne transportent pas l'approximation » (exercice 16)
> Le livre dit que l'erreur relative sur $\alpha$ peut être arbitrairement grande « quand $\alpha$ est petit devant $\tau$ ». Dans l'exemple $K_{n,n}$ on a $\alpha=\tau=n$. La bonne formulation : un recouvrement $C$ avec $|C|\le2\tau$ donne un indépendant de taille $\ge|V|-2\tau=\alpha-\tau$, **borne vide dès que $\tau\ge\alpha$** (cas $K_{n,n}$ : indépendant vide, alors que $\alpha=n$). Seule l'erreur **absolue** ($\le\tau$) est conservée. Par ailleurs $\mathsf{IS}$ est inapproximable à $n^{1-\varepsilon}$ sous $\mathsf P\ne\mathsf{NP}$ (Håstad, Zuckerman ; de mémoire, non vérifié).

> [!info]- Ce que la $\mathsf{NP}$-complétude ne dit pas
> C'est un résultat de **pire cas**. Les solveurs $\mathsf{SAT}$ industriels traitent des instances énormes. Une éventuelle amélioration exponentielle des algorithmes exacts ($2^{o(n)}$ pour $3$-$\mathsf{SAT}$, réfutation de l'ETH) ne placerait pas $\mathsf{SAT}$ dans $\mathsf P$ ($2^{o(n)}$ n'est pas polynomial) : elle ne donnerait pas $\mathsf P=\mathsf{NP}$.

> [!question]- Piste : preuves courtes et $\mathsf P=\mathsf{NP}$
> Pour un système formel à vérification polynomiale, $\{(\varphi,1^n):\varphi\text{ a une preuve de longueur}\le n\}\in\mathsf{NP}$ ; si $\mathsf P=\mathsf{NP}$ on les trouverait en temps polynomial (pont avec [[Livre 00 Etat de l art et structures communes]]). Lean vérifie la preuve de l'énoncé **écrit**, pas son adéquation à l'énoncé de Clay.

## Statut des annonces de 2026

Le livre (écrit en décembre 2026, d'après des sources secondaires) classe $\mathsf P$ contre $\mathsf{NP}$ comme **ouvert** et les annonces voisines (ETH, $\mathsf{VP}$ contre $\mathsf{VNP}$) comme **non validées** ; je ne peux pas les vérifier. Détail dans [[Livre PNP2 Circuits et barrieres#6. Annonces de 2026]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Ch. 34, règle locale $\nu$** : cas $D=0$ oublié (voir plus haut) ; vérifié sur 294 machines aléatoires.
> 2. **Ch. 34, normalisation du certificat** : le bourrage $y10^{\cdots}$ exige $p=p_0+1$.
> 3. **Ch. 35, ex. 16** : formulation « $\alpha$ petit devant $\tau$ » inexacte ; la borne $\alpha-\tau$ est vide dès que $\tau\ge\alpha$.
> 4. **Ch. 33, castor affairé** : énoncé trop faible (« infinité de $n$ ») ; vrai pour tout $n$ assez grand.
> 5. Sans erreur : réduction $\mathsf{SUBSET\text{-}SUM}$ et découpage des clauses (testés numériquement), hiérarchie $\Rightarrow\mathsf P\subsetneq\mathsf{EXP}$, exercices Rice/$\mathsf{TOT}$, FPTAS, $\mathsf{MAX\text{-}CUT}$, Horn (preuves relues seulement).
> 6. Les mentions d'« annonces 2026 » et de dates de consultation viennent du texte source : **non vérifiées** par moi.

## Voir aussi

- [[Livre PNP2 Circuits et barrieres]] : circuits, $\mathsf{P/poly}$, relativisation, preuves naturelles, algébrisation.
- [[Livre 00 Etat de l art et structures communes]] : statuts des cinq problèmes, structure $\mathsf{PREUVE}\in\mathsf{NP}$.
- [[Livre F6 Probabilites et calcul]] : méthode probabiliste (linéarité de l'espérance pour $\mathsf{MAX\text{-}3SAT}$).
- [[Livre RH3 Matrices aleatoires et corps finis]], [[Livre YM2 Axiomes reseau et ecart de masse]] : autres problèmes du millénaire, mêmes règles de lecture.
- [[00 Index]]
