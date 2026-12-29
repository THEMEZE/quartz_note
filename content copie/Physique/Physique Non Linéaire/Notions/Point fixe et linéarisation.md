---
tags: [definition, theoreme]
---
# Point fixe et développement à l'ordre 1
> [!abstract] Définitions
> $x^*$ est fixe si $F(x^*)=x^*$. **Stable** : $\forall\varepsilon>0\,\exists\delta>0$, $\|x_0-x^*\|<\delta\Rightarrow\forall n,\ \|x_n-x^*\|<\varepsilon$. **Asymptotiquement stable** : stable et $x_n\to x^*$ localement.

## Linéarisation
$$\eta_{n+1}=DF(x^*)\,\eta_n+o(\|\eta_n\|),\qquad \eta_n=x_n-x^*$$

> [!success] Théorème ($F\in C^1$)
> $\rho(DF(x^*))<1$ ⇒ asymptotiquement stable ; $\rho>1$ ⇒ instable ; $\rho=1$ : on ne peut pas conclure ($x\pm x^3$).
> Flot : remplacer $|\lambda|<1$ par $\Re\lambda<0$.

## Plan : critère de Jury
$\lambda^2-\tau\lambda+\delta=0$ a ses racines dans le disque unité ⇔ $|\tau|<1+\delta$ et $\delta<1$.

## Banach
$F$ $k$-contractante ($k<1$) sur un complet non vide ⇒ unique point fixe et $d(x_n,x^*)\le\frac{k^n}{1-k}d(x_1,x_0)$.

Voir [[Bifurcations]], [[Bille rebondissante]].
