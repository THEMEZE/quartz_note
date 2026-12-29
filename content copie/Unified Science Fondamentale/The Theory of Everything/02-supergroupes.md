---
title: "Supervariétés et supergroupes de Lie"
tags: [Science, supergéométrie]
---

# 1. Supervariétés

> [!success] Définition (Berezin–Kostant–Leites)
> Une supervariété de dimension $m|n$ est un couple $M=(|M|,\mathcal O_M)$ : $|M|$ variété de dimension $m$, $\mathcal O_M$ faisceau de superalgèbres supercommutatives localement isomorphe à
> $$\mathcal C^\infty(U)\otimes\Lambda^\bullet[\theta^1,\dots,\theta^n].$$

Une « fonction » s’écrit $f(x,\theta)=\sum_{I}f_I(x)\,\theta^I$, somme **finie** puisque $(\theta^a)^2=0$.

> [!info]- Batchelor
> Toute supervariété lisse réelle est isomorphe, non canoniquement, à $\Pi E=(M,\Gamma(\Lambda^\bullet E^*))$ pour un fibré vectoriel $E\to M$. C’est faux en général dans le cadre holomorphe.

> [!info]- Foncteur des points
> Les $\theta$ n’ont pas de « valeurs numériques ». On regarde $M(S)=\mathrm{Hom}(S,M)$ pour toute supervariété test $S$. Pour $\mathbb R^{m|n}$ : $m$ fonctions paires et $n$ impaires sur $S$. Yoneda permet de calculer « comme si » on avait des points.

> [!info]- Intégrale de Berezin
> $\int d\theta=0$, $\int d\theta\,\theta=1$ : intégrer, c’est dériver. Sous un changement de variables, le jacobien est le **bérézinien**
> $$\mathrm{Ber}\begin{pmatrix}A&B\\C&D\end{pmatrix}=\frac{\det(A-BD^{-1}C)}{\det D},\qquad \mathrm{Ber}(e^X)=e^{\mathrm{str}X}.$$

# 2. Supergroupes de Lie

> [!success] Définition
> Un **supergroupe de Lie** est un objet en groupes dans les supervariétés : morphismes $\mu:G\times G\to G$, $i:G\to G$, $e:\mathrm{pt}\to G$ vérifiant les axiomes de groupe par diagrammes. De façon équivalente, un foncteur $S\mapsto G(S)$ à valeurs dans les groupes, représentable.

La superalgèbre $\mathrm{Lie}(G)$ est formée des champs de vecteurs invariants à gauche, avec le supercrochet.

> [!success] Théorème (paires de Harish-Chandra, Kostant–Koszul)
> La catégorie des supergroupes de Lie est équivalente à celle des paires $(G_0,\mathfrak g)$ où $G_0$ est un groupe de Lie, $\mathfrak g$ une superalgèbre avec $\mathfrak g_0=\mathrm{Lie}\,G_0$, munie d’une action de $G_0$ sur $\mathfrak g$ dont la différentielle est $\mathrm{ad}|_{\mathfrak g_0}$.

Comme faisceau : $\mathcal O_G(U)\simeq\mathrm{Hom}_{U(\mathfrak g_0)}(U(\mathfrak g),\mathcal C^\infty(U))$.

> [!example]- $GL(m|n)$ et $OSp(m|2n)$
> $GL(m|n)(S)$ : supermatrices paires à coefficients dans $\mathcal O(S)$ avec $A,D$ inversibles. $\mathrm{Ber}$ est un morphisme vers $GL(1|0)$, de noyau $SL(m|n)$. $OSp(m|2n)$ préserve $H=\mathrm{diag}(\mathbb 1_m,J_{2n})$ : $M^{st}HM=H$, où $st$ est la supertransposée.

# 3. L’exemple clé : les supertranslations $\mathbb R^{1|1}$

$$(t,\theta)\cdot(t',\theta')=(t+t'+\theta'\theta,\ \theta+\theta').$$

Groupe non abélien, avec neutre $(0,0)$ et inverse $(-t,-\theta)$.

> [!success] Champs invariants
> $$D=\partial_\theta+\theta\partial_t\quad(\text{invariant à gauche}),\qquad Q=\partial_\theta-\theta\partial_t\quad(\text{invariant à droite}),$$
> $$D^2=\partial_t,\qquad Q^2=-\partial_t,\qquad\{Q,D\}=0.$$

> [!info]- Pourquoi c’est toute la supersymétrie en miniature
> $Q$ engendre la symétrie, $D$ commute (au sens gradué) avec elle et sert à écrire des actions invariantes. $Q^2\propto\partial_t$ : la supercharge est une **racine carrée de l’hamiltonien**.

> [!info]- Superespaces homogènes
> Le superespace-temps plat est le quotient super-Poincaré / Lorentz. AdS$_4$ superespace : $OSp(1|4)/SO(1,3)$, de dimension $4|4$.
