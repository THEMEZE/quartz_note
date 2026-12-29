---
title: "Yang–Mills"
type: notion
domaine: "Théories des champs"
niveau: 5
niveau_label: "Doctorat"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Théories de jauge]]"
  - "[[Courbure]]"
related:
  - "[[Modèle standard]]"
sources: []
paths:
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Yang–Mills

> [!abstract] F = dA + A∧A, action tr F∧*F
> **Théories des champs** · niveau 5 (Doctorat) · statut : rédigé (à relire)

## Prérequis

- [[Théories de jauge]] (n4)
- [[Courbure]] (n4)

**Conventions** : $T_a$ anti-hermitiens, $[T_a,T_b]=f_{ab}{}^cT_c$, $\mathrm{tr}(T_aT_b)=-\tfrac12\delta_{ab}$, $A=A^a_\mu T_a\,dx^\mu$. Pour $SU(2)$ : $T_a=-i\sigma_a/2$, $f=\varepsilon$.

## 1. Champ et action
$F=dA+A\wedge A$, soit $F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu+f_{bc}{}^aA^b_\mu A^c_\nu$.
$$S=-\frac1{4g^2}\int F^a_{\mu\nu}F^{a\mu\nu}d^4x=\frac1{2g^2}\int\mathrm{tr}(F_{\mu\nu}F^{\mu\nu})\,d^4x.$$

## 2. Équations du mouvement
>[!tip]+ $\delta S=0$ équivaut à $D_\mu F^{\mu\nu}=\partial_\mu F^{\mu\nu}+[A_\mu,F^{\mu\nu}]=0$.
>*Démonstration.* $\delta F_{\mu\nu}=D_\mu\delta A_\nu-D_\nu\delta A_\mu$. Donc $\delta S=\frac2{g^2}\int\mathrm{tr}(F^{\mu\nu}D_\mu\delta A_\nu)$. La trace étant invariante, on intègre par parties : $\delta S=-\frac2{g^2}\int\mathrm{tr}(D_\mu F^{\mu\nu}\delta A_\nu)$. $\square$

## 3. Identité de Noether
>[!tip]+ $D_\nu D_\mu F^{\mu\nu}=0$ **identiquement**.
>*Démonstration.* Par antisymétrie, $D_\nu D_\mu F^{\mu\nu}=\tfrac12[D_\nu,D_\mu]F^{\mu\nu}=\tfrac12[F_{\nu\mu},F^{\mu\nu}]=0$, chaque terme étant le commutateur d'une matrice avec elle-même (au signe près). $\square$

## 4. Borne et instantons (euclidien)
$S_E=-\frac1{2g^2}\int\mathrm{tr}(F_{\mu\nu}F_{\mu\nu})\ge0$, et $k=\frac1{8\pi^2}\int\mathrm{tr}(F\wedge F)\in\mathbb Z$ (configurations d'action finie).
>[!tip]+ $S_E\ge\dfrac{8\pi^2|k|}{g^2}$, avec égalité si $F=\pm\star F$.
>*Démonstration.* $0\le-\int\mathrm{tr}(F\mp\star F)^2_{\mu\nu}=-2\int\mathrm{tr}F_{\mu\nu}F_{\mu\nu}\pm2\int\mathrm{tr}F_{\mu\nu}(\star F)_{\mu\nu}$, et $\int\mathrm{tr}F_{\mu\nu}(\star F)_{\mu\nu}=16\pi^2k$. $\square$

Une solution auto-duale résout les équations du second ordre grâce à Bianchi : $D\star F=\pm DF=0$.

## 5. Instanton BPST (charge $|k|=1$)
En quaternions, $x=x_4+x_1\mathbf i+x_2\mathbf j+x_3\mathbf k$, avec $(\mathbf i,\mathbf j,\mathbf k)=(-i\sigma_1,-i\sigma_2,-i\sigma_3)$ :
$$A=\frac{\mathrm{Im}(\bar x\,dx)}{|x|^2+\rho^2},\qquad F=\frac{\rho^2\,d\bar x\wedge dx}{(|x|^2+\rho^2)^2}.$$
La taille $\rho>0$ est libre (invariance d'échelle classique). La densité d'action est proportionnelle à $\rho^4/(|x|^2+\rho^2)^4$.

## 6. Chern–Simons
$\mathrm{tr}(F\wedge F)=d\,\mathrm{tr}\big(A\wedge dA+\tfrac23A\wedge A\wedge A\big)$.
*Preuve :* le membre de droite vaut $\mathrm{tr}(dA\,dA+2\,dA\,A\,A)$, et $\mathrm{tr}(A^4)=0$ par cyclicité graduée. $\square$

## 7. Au-delà du classique
Liberté asymptotique ([[Renormalisation]]) ; existence de la théorie quantique et écart de masse : ouverts. Voir aussi [[Livre YM1 Champs de jauge et instantons]] et [[Modèle standard]].

## Pour continuer

- [[Modèle standard]]

## Notions liées

- [[Modèle standard]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
