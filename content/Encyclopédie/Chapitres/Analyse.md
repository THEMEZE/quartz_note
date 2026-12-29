---
title: "Analyse"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites: []
related:
  - "[[Équations différentielles]]"
sources:
  - "[[Physique/IPSA/ipsa-piscines-sciences-methodologie/index|index]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours E]]"
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - chapitre
---

# Analyse

> [!abstract] Limites, dérivées, différentielles, intégrales
> **Fondements mathématiques** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- aucun

## Contenu déjà rédigé

- [[Physique/IPSA/ipsa-piscines-sciences-methodologie/index|index]]

## 1. Différentielle
$f:U\subset\mathbb R^n\to\mathbb R^m$ est **différentiable** en $a$ s'il existe $Df_a$ linéaire avec $f(a+h)=f(a)+Df_ah+o(\|h\|)$. Des dérivées partielles continues suffisent ; leur seule existence ne suffit pas.

Règle de la chaîne : $D(g\circ f)_a=Dg_{f(a)}\circ Df_a$. C'est le moteur de la [[Rétropropagation]].

## 2. Accroissements finis
>[!tip]+ $f$ continue sur $[a,b]$, dérivable sur $]a,b[$ : $\exists c,\ f(b)-f(a)=f'(c)(b-a)$.
>*Démonstration.* $g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)$ est nulle aux deux bouts ; elle atteint un extremum intérieur ([[Topologie]]), ou est constante. Là, $g'=0$. $\square$

## 3. Intégrale
$\int_a^bf'=f(b)-f(a)$ pour $f\in C^1$.
**Convergence dominée** (admis) : $f_n\to f$ p.p. et $|f_n|\le g\in L^1$ impliquent $\int f_n\to\int f$.
La domination est nécessaire en pratique : $n\,1_{]0,1/n[}\to0$ mais son intégrale vaut $1$.

## 4. Taylor avec reste intégral
$$f(x)=\sum_{k\le n}\frac{f^{(k)}(a)}{k!}(x-a)^k+\int_a^x\frac{(x-t)^n}{n!}f^{(n+1)}(t)\,dt,\quad f\in C^{n+1}.$$
*Démonstration :* récurrence par intégration par parties.

## 5. Point fixe de Banach
>[!tip]+ Dans un espace métrique complet non vide, une contraction ($d(Tx,Ty)\le k\,d(x,y)$, $k<1$) a un unique point fixe.
>*Démonstration.* Pour $x_{n+1}=Tx_n$ : $d(x_{n+1},x_n)\le k^nd(x_1,x_0)$, série géométrique, donc suite de Cauchy. La limite est fixe par continuité ; deux points fixes vérifient $d\le kd$. $\square$

Conséquences : [[Théorème de Cauchy–Lipschitz]], inversion locale.

Suite : [[Topologie]] · [[Équations différentielles]]

## Pour continuer

- [[Équations différentielles]]
- [[Trajectoires, chemins et champs]]
- [[Analyse de Fourier]]
- [[Probabilités]]
- [[Espace de Hilbert]]
- [[Topologie]]
- [[Variété différentielle]]
- [[Exponentielle de matrice]]
- [[Théorème de Cauchy–Lipschitz]]
- [[Séries de Fourier]]
- [[Transformée de Fourier (fiche)|Transformée de Fourier]]
- [[Convolution]]
- [[Calcul des variations]]
- [[Principe de moindre action]]
- [[Transformée de Legendre]]
- [[Optique géométrique]]
- [[Électrostatique]]
- [[Thermodynamique]]
- [[Descente de gradient]]

## Notions liées

- [[Équations différentielles]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours F]] — Mathématiques et physique théorique avancée
