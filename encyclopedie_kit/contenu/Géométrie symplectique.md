## 1. Définition
$(M,\omega)$ : 2-forme fermée non dégénérée.
>[!tip]+ La dimension est paire.
>*Démonstration.* La matrice $A$ de $\omega_p$ est antisymétrique et inversible ; $\det A=\det(-A^T)=(-1)^n\det A$ impose $n$ pair. $\square$

Sur $T^*Q$ : $\omega=dq^i\wedge dp_i=-d(p_i\,dq^i)$.

## 2. Flot hamiltonien
$\iota_{X_H}\omega=dH$ donne $\dot q=\partial_pH$, $\dot p=-\partial_qH$. [[Crochet de Poisson]] : $\{f,g\}=\omega(X_f,X_g)$. L'énergie se conserve : $X_HH=\{H,H\}=0$.

## 3. Invariance
>[!tip]+ Le flot préserve $\omega$.
>*Démonstration.* $\mathcal L_{X_H}\omega=d\,\iota_{X_H}\omega+\iota_{X_H}d\omega=d(dH)+0=0$ (Cartan, [[Géométrie différentielle]]). $\square$

Donc $\omega^n$ est conservée : [[Théorème de Liouville]].

## 4. Darboux (admis)
Localement, toute forme symplectique s'écrit $dq^i\wedge dp_i$ : contrairement à la métrique, **aucun invariant local**.

[[Schémas numériques pour les EDO]] · [[Quantification]]
