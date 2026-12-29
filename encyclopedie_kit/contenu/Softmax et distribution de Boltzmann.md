>[!tip]+ Parmi les lois sur $\{1..n\}$ d'énergie moyenne $U$ (strictement entre $\min E$ et $\max E$), l'entropie $-\sum p_i\ln p_i$ est maximale pour $p_i=e^{-\beta E_i}/Z$.
>*Démonstration.* Soit $p$ de cette forme avec la bonne moyenne, et $q$ une autre loi admissible. $0\le D(q\|p)=\sum q\ln q-\sum q\ln p=-S(q)+\beta U+\ln Z=S(p)-S(q)$. $\square$

**Softmax** : $p_i=e^{z_i/T}/\sum_je^{z_j/T}$, soit $E_i=-z_i$ et $kT\to T$.
## Liens
[[Entropie]] · [[Ensembles statistiques]] · [[Méthode de Monte-Carlo]]
