---
title: "Calcul des variations"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/QFT 01 Mecanique analytique et relativiste|QFT 01 Mecanique analytique et relativiste]]"
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Calcul des variations

> [!abstract] Dériver une fonctionnelle
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/QFT 01 Mecanique analytique et relativiste|QFT 01 Mecanique analytique et relativiste]]

$S[q]=\int_{a}^{b}L(t,q,\dot q)\,dt$, extrémités fixées, $L$ et $q$ de classe $C^2$.

## 1. Lemme fondamental
>[!tip]+ Si $g$ est continue et $\int g\,h=0$ pour tout $h\in C_c^\infty(]a,b[)$, alors $g=0$.
>*Démonstration.* Si $g(t_0)>0$, alors $g>0$ près de $t_0$ ; une fonction plateau positive $h$ donne $\int gh>0$. $\square$

## 2. Euler–Lagrange
$\frac d{d\varepsilon}S[q+\varepsilon h]\big|_0=\int\big(L_qh+L_{\dot q}\dot h\big)=\int\Big(L_q-\frac d{dt}L_{\dot q}\Big)h.$ Donc $S$ est stationnaire ssi $\frac d{dt}L_{\dot q}=L_q$.

## 3. Intégrale de Beltrami
>[!tip]+ Si $L$ ne dépend pas de $t$, alors $H=\dot qL_{\dot q}-L$ est constante le long de toute solution d'Euler–Lagrange.
>*Démonstration.* $\dot H=\ddot qL_{\dot q}+\dot q\frac d{dt}L_{\dot q}-L_q\dot q-L_{\dot q}\ddot q=0$. $\square$

## 4. Exemple : la brachistochrone
Avec $y$ vers le bas, départ au repos en $y=0$ : temps $\int\sqrt{(1+y'^2)/2gy}\,dx$. Beltrami donne $y(1+y'^2)=2R$, résolu par la **cycloïde**
$$x=R(\varphi-\sin\varphi),\qquad y=R(1-\cos\varphi).$$

## 5. Stationnaire n'est pas minimal
Pour $L=\frac12(\dot q^2-\omega^2q^2)$ sur $[0,T]$, $q$ extrémale et $h(0)=h(T)=0$ : $S[q+h]=S[q]+\frac12\int(\dot h^2-\omega^2h^2)$. L'inégalité de Wirtinger, $\int\dot h^2\ge(\pi/T)^2\int h^2$, montre que l'extrémale est un minimum si $T<\pi/\omega$, et ne l'est plus si $T>\pi/\omega$.

## 6. Contraintes
Pour $\int G\,dt$ fixée, on applique Euler–Lagrange à $L-\lambda G$ (multiplicateur de Lagrange, sous condition de qualification).

[[Principe de moindre action]] · suite : [[Descente de gradient]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
