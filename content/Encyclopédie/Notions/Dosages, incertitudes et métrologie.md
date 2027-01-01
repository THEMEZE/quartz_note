---
title: "Dosages, incertitudes et métrologie"
type: notion
domaine: "Agrégation de chimie"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Acides et bases en solution]]"
  - "[[Précipitation et complexation]]"
  - "[[Oxydoréduction et diagrammes potentiel-pH]]"
  - "[[Probabilités]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Dosages, incertitudes et métrologie

> [!abstract] Type A et B, Student, régression
> **Agrégation de chimie** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Acides et bases en solution]] (n2)
- [[Précipitation et complexation]] (n2)
- [[Oxydoréduction et diagrammes potentiel-pH]] (n2)
- [[Probabilités]] (n2)

**Concours :** leçons « Dosages » (L.C. 07), « Détermination de constantes d'équilibre » (L.C. 21), « Capteurs électrochimiques » (L.C. 11) ; montages d'agrégation (tous ceux qui comportent une mesure). Tout résultat s'exprime avec son incertitude.

## 1. Cours
**Dosage direct** : l'avancement à l'équivalence s'écrit $n_{\rm titré}/\nu_1=n_{\rm titrant}/\nu_2$, donc $C_0V_0=\dfrac{\nu_1}{\nu_2}C_tV_{\rm éq}$. Détection de l'équivalence : **colorimétrie** (indicateur), **pH-métrie** (méthode des tangentes, dérivée), **conductimétrie** (ruptures de pente, $\sigma=\sum\lambda_ic_i$), **potentiométrie** (saut de potentiel d'une électrode indicatrice, [[Oxydoréduction et diagrammes potentiel-pH]]). Dosage **indirect/en retour** pour les réactions lentes ou les solides.
**Incertitudes (GUM).** **Type A** : écart-type expérimental de la moyenne $u=s/\sqrt N$ ($N$ mesures). **Type B** : loi rectangulaire, $u=a/\sqrt3$ pour une tolérance $\pm a$ ; pour une lecture numérique de résolution $r$, $u=r/\sqrt{12}$. **Propagation** pour un produit/quotient $f=\prod x_i^{p_i}$ : $\Big(\dfrac{u(f)}f\Big)^2=\sum p_i^2\Big(\dfrac{u(x_i)}{x_i}\Big)^2$ (variables indépendantes). **Incertitude élargie** $U=ku$ ($k=2$ : $\approx95\%$). **Compatibilité** de deux valeurs : $E_n=\dfrac{|x_1-x_2|}{\sqrt{u_1^2+u_2^2}}<2$. Pour $N$ petit, **Student** : $t_{0{,}95}=2{,}78$ pour $N-1=4$.
**Régression linéaire** $y=a+bx$ : $b=\dfrac{S_{xy}}{S_{xx}}$ ; écart-type résiduel $s_r=\sqrt{\sum(y_i-a-bx_i)^2/(N-2)}$ ; incertitude d'une valeur $x_0$ déduite de $y_0$ : $u(x_0)=\dfrac{s_r}b\sqrt{1+\dfrac1N+\dfrac{(x_0-\bar x)^2}{S_{xx}}}$. Limite de détection : $\approx3s_r/b$.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : incertitude sur un titrage**
>$V_0=10{,}00$ mL (pipette jaugée classe A, $\pm0{,}02$ mL), $V_{\rm éq}=12{,}00$ mL (burette de $25$ mL, $\pm0{,}03$ mL), $C_t=0{,}1000$ mol/L ($u=1\times10^{-4}$). Calculer $C_0$ et $u(C_0)$.

>[!success]- Solution
>$C_0=C_tV_{\rm éq}/V_0=0{,}1200$ mol/L. Incertitudes relatives : pipette $0{,}02/\sqrt3/10=0{,}115\%$ ; burette $0{,}03/\sqrt3/12=0{,}144\%$ ; titrant $0{,}10\%$. Somme quadratique : $0{,}21\%$ soit $u(C_0)=2{,}5\times10^{-4}$ mol/L et $U(k=2)=5\times10^{-4}$ mol/L. Résultat : $C_0=(0{,}1200\pm0{,}0005)$ mol/L. La burette domine ; une burette plus petite (10 mL) ou un titrage plus précis de $V_{\rm éq}$ (dérivée, répétitions) améliorerait. La lecture de l'équivalence (repérage du saut) est une source **supplémentaire** non comptée ici.

>[!question]+ **Ex. 2 — ★★ astucieux : le dosage conductimétrique de $\mathrm{HCl}$ par $\mathrm{NaOH}$**
>$\lambda^\circ(\mathrm{H_3O^+})=349{,}8$, $\lambda^\circ(\mathrm{Na^+})=50{,}1$, $\lambda^\circ(\mathrm{Cl^-})=76{,}3$, $\lambda^\circ(\mathrm{HO^-})=198{,}6$ ($10^{-4}$ S m² mol$^{-1}$). Prévoir les pentes avant et après l'équivalence.

>[!success]- Solution
>Avant : chaque ajout de $\mathrm{HO^-}$ remplace $\mathrm{H_3O^+}$ par $\mathrm{Na^+}$ ($\mathrm{Cl^-}$ spectateur) : pente $\propto-(349{,}8-50{,}1)=-299{,}7$. Après : on ajoute $\mathrm{Na^+}$ et $\mathrm{HO^-}$ sans rien consommer : pente $\propto+(50{,}1+198{,}6)=+248{,}7$. La courbe $\sigma(V)$ est en **V** ; l'intersection des droites donne $V_{\rm éq}$. Corriger la **dilution** en traçant $\sigma\times(V_0+V)/V_0$ ou en ajoutant beaucoup d'eau au départ. Avec un acide faible la pente avant équivalence est faible et positive (le sel formé est peu conducteur comparé à $\mathrm{H_3O^+}$, mais apporte des ions).

>[!question]+ **Ex. 3 — ★★★ problème : répétabilité et Student**
>Cinq mesures de $V_{\rm éq}$ : $12{,}02;\ 11{,}98;\ 12{,}00;\ 12{,}03;\ 11{,}97$ mL. Moyenne, $s$, incertitude de type A, intervalle à $95\%$ et comparaison à une valeur de référence $12{,}05$ mL ($u=0{,}02$).

>[!success]- Solution
>$\bar V=12{,}00$ mL, $s=0{,}0255$ mL, $u_A=s/\sqrt5=0{,}0114$ mL ; intervalle à $95\%$ avec $t=2{,}776$ : $\pm0{,}032$ mL. La burette a une incertitude de type B de $0{,}017$ mL : on combine $u=\sqrt{0{,}0114^2+0{,}0173^2}=0{,}021$ mL. Comparaison : $E_n=|12{,}00-12{,}05|/\sqrt{0{,}021^2+0{,}02^2}=1{,}7<2$ : compatible, mais à la limite ; il faudrait davantage de mesures pour conclure. Attention : la répétabilité ne détecte **pas** les erreurs systématiques (titre du titrant faux).

>[!question]+ **Ex. 4 — ★★★ docteur : étalonnage par régression**
>Absorbances de $\mathrm{Fe(phen)_3^{2+}}$ pour $c=(0,2,4,6,8,10)\times10^{-5}$ mol/L : $0{,}002;\ 0{,}225;\ 0{,}447;\ 0{,}668;\ 0{,}887;\ 1{,}112$. Pente, ordonnée, $s_r$, puis $c_0$ et $u(c_0)$ pour $A_0=0{,}450$.

>[!success]- Solution
>Régression : $b=1{,}108\times10^4\ \mathrm{L\,mol^{-1}}$ (donc $\varepsilon=11\,080$ pour $\ell=1$ cm), $a=0{,}0028$, $s_r=1{,}45\times10^{-3}$. $c_0=(0{,}450-0{,}0028)/b=4{,}04\times10^{-5}$ mol/L ; $u(c_0)=\dfrac{s_r}{b}\sqrt{1+\dfrac16+\dfrac{(c_0-\bar c)^2}{S_{xx}}}=1{,}4\times10^{-7}$ mol/L, soit $0{,}35\%$. Limite de détection $3s_r/b=3{,}9\times10^{-7}$ mol/L. L'incertitude est minimale au centre de la gamme (terme $(c_0-\bar c)^2$) : **encadrer** l'inconnue par les étalons.

## Pièges et attendus
- Ne pas confondre **erreur** (écart à la vraie valeur, inconnue) et **incertitude** (dispersion raisonnablement attribuable).
- Les chiffres significatifs suivent l'incertitude : 1 ou 2 chiffres significatifs sur $U$, valeur arrondie en conséquence.
- Corréler les variables : la propagation en quadrature suppose des grandeurs **indépendantes**.

Liens : [[Acides et bases en solution]] · [[Précipitation et complexation]] · [[Oxydoréduction et diagrammes potentiel-pH]] · [[Spectroscopies et analyse structurale]] · [[Probabilités]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
