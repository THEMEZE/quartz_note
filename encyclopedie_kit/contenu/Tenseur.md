## 1. Définition
Application multilinéaire $T:(E^*)^p\times E^q\to\mathbb K$ ; composantes $T^{i_1\dots i_p}{}_{j_1\dots j_q}$. L'espace a la dimension $n^{p+q}$.

## 2. Transformation
Chaque indice haut se transforme avec $\partial x'/\partial x$, chaque indice bas avec $\partial x/\partial x'$. Une égalité tensorielle vraie dans une carte l'est dans toutes.

## 3. Critère pratique
>[!tip]+ Une opération sur des champs définit un champ de tenseurs ssi elle est linéaire sur les **fonctions** en chaque argument.
>*Idée.* $C^\infty$-linéarité ⇒ la valeur en $p$ ne dépend que des arguments en $p$.

Ainsi $[X,Y]$ n'est pas tensoriel : $[fX,Y]=f[X,Y]-(Yf)X$. La [[Connexion]] non plus, mais la différence de deux connexions l'est.

## 4. Opérations
Produit $\otimes$, contraction (un haut, un bas), symétrisation $T_{(\mu\nu)}$, antisymétrisation $T_{[\mu\nu]}$. La contraction d'un symétrique avec un antisymétrique est nulle : $S^{\mu\nu}A_{\mu\nu}=-S^{\mu\nu}A_{\mu\nu}$.

>[!example]- En physique
>Inertie $I_{ij}$, contraintes $\sigma_{ij}$, métrique $g_{\mu\nu}$, Faraday $F_{\mu\nu}$.

En IA, « tenseur » désigne souvent un simple tableau multidimensionnel.

[[Calcul tensoriel]] · [[Algèbre linéaire]]
