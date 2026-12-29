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

## Limite, dérivée, différentielle
$f:U\subset\mathbb R^n\to\mathbb R^m$ est **différentiable** en $a$ s'il existe $Df_a$ linéaire avec $f(a+h)=f(a)+Df_a h+o(\|h\|)$.
>[!tip]+ Accroissements finis. Si $f$ est dérivable sur $]a,b[$, continue sur $[a,b]$ : $\exists c,\ f(b)-f(a)=f'(c)(b-a)$.
>*Démonstration.* Rolle appliqué à $g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)$. $\square$
## Intégrale
$\int_a^bf'=f(b)-f(a)$ pour $f$ de classe $C^1$. **Convergence dominée** (Lebesgue) : $f_n\to f$ p.p. et $|f_n|\le g\in L^1$ impliquent $\int f_n\to\int f$.
## Taylor avec reste intégral
$f(x)=\sum_{k\le n}\frac{f^{(k)}(a)}{k!}(x-a)^k+\int_a^x\frac{(x-t)^n}{n!}f^{(n+1)}(t)\,dt$.
## Liens
[[Équations différentielles]] · [[Calcul des variations]] · [[Topologie]]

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
