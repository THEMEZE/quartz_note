---
title: "Phonons et capacités thermiques"
type: notion
domaine: "Agrégation de physique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Oscillateurs]]"
  - "[[Statistique quantique]]"
related:
  - "[[Gaz réels, machines et bilans thermiques]]"
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Phonons et capacités thermiques

> [!abstract] Chaîne diatomique, Einstein, Debye
> **Agrégation de physique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Oscillateurs]] (n1)
- [[Statistique quantique]] (n4)

**Concours :** leçons « Capacités thermiques : description, interprétations microscopiques », « Phonons », « Propagation d'ondes dans les milieux périodiques », « Conduction thermique » ; composition de physique (annexe : physique du solide, physique statistique).

## 1. Cours : chaîne d'oscillateurs
**Chaîne monoatomique** (masse $m$, raideur $K$, pas $a$) : $m\ddot u_n=K(u_{n+1}+u_{n-1}-2u_n)$, ondes $u_n=e^{i(kna-\omega t)}$ :
$$\omega(k)=2\sqrt{K/m}\,\Big|\sin\frac{ka}{2}\Big|.$$
Vitesse du son $c=a\sqrt{K/m}$ ; coupure à $\omega_{\max}=2\sqrt{K/m}$ ; $k$ est défini modulo $2\pi/a$ ; en bord de zone $v_g=0$ (onde stationnaire).
**Chaîne diatomique** (masses $m<M$, même $K$) :
$$\omega^2=K\Big(\frac1m+\frac1M\Big)\pm K\sqrt{\Big(\frac1m+\frac1M\Big)^2-\frac{4\sin^2(ka/2)}{mM}}.$$
Branche **acoustique** ($\omega\approx ka\sqrt{K/2(m+M)}$) et **optique** ($\omega(0)=\sqrt{2K(1/m+1/M)}$), séparées en $k=\pi/a$ par un **gap** de $\sqrt{2K/M}$ à $\sqrt{2K/m}$ (aucune onde propagative dans le gap : analogue du cristal photonique).
**Quantification** : chaque mode est un oscillateur ; les quanta sont les **phonons**, d'énergie $\hbar\omega$ et de quasi-impulsion $\hbar k$. Leur nombre n'est pas conservé : à l'équilibre $\langle n\rangle=1/(e^{\hbar\omega/k_BT}-1)$ (Bose–Einstein, [[Statistique quantique]]).

## 2. Cours : capacités thermiques
- **Dulong–Petit** (classique, équipartition, [[Ensembles statistiques]]) : $C_V=3R=24{,}9$ J/mol/K.
- **Einstein** : $3N$ oscillateurs à $\omega_E$ ; $C_V=3R\,x^2e^x/(e^x-1)^2$ avec $x=\Theta_E/T$ ; décroît exponentiellement à basse température (trop vite).
- **Debye** : spectre acoustique linéaire $\omega=ck$ coupé à $\omega_D$ tel que le nombre de modes vaille $3N$ : $k_B\Theta_D=\hbar c\,(6\pi^2N/V)^{1/3}$ ; l'énergie vaut $U=9Nk_BT(T/\Theta_D)^3\int_0^{\Theta_D/T}\dfrac{x^3dx}{e^x-1}$ et
$$C_V\xrightarrow{T\ll\Theta_D}\frac{12\pi^4}{5}\,R\Big(\frac T{\Theta_D}\Big)^3\ \ (\text{loi en }T^3).$$
- **Conduction thermique** : $\kappa=\tfrac13C v\ell$ (loi de Fourier ; gaz de phonons). Les processus **Umklapp** (non-conservation de la quasi-impulsion modulo $\hbar G$) limitent $\ell$ ; pour un isolant $\kappa$ présente un maximum à basse température.

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : le cuivre à 300 K**
>$\Theta_D(\mathrm{Cu})=343$ K. Comparer $C_V$ de Debye à Dulong–Petit. À quelle température la loi en $T^3$ est-elle valable ?

>[!success]- Solution
>L'intégrale numérique donne $C_V(300\,\text{K})=23{,}4$ J/mol/K, soit $94\%$ de $3R$ : la loi de Dulong–Petit est valable dès que $T\gtrsim\Theta_D$. La loi en $T^3$ vaut pour $T\lesssim\Theta_D/50\approx7$ K ; à $20$ K, la formule limite donne $0{,}385$ J/mol/K et le calcul complet $0{,}385$ (les deux concordent à $10^{-4}$ près, donc la validité est bien meilleure que la règle prudente $\Theta_D/50$).

>[!question]+ **Ex. 2 — ★★ astucieux : le diamant « gelé »**
>À $300$ K le diamant a $C_V\approx6{,}1$ J/mol/K, très inférieur à $3R$. Expliquer avec $\Theta_E\approx1\,320$ K, puis avec un modèle de Debye à $\Theta_D=2\,230$ K.

>[!success]- Solution
>Les liaisons C–C sont raides et les atomes légers, donc les fréquences sont élevées : $\hbar\omega\gg k_BT$ et la plupart des modes sont **gelés** (non excitables, $e^{-x}$). Einstein avec $\Theta_E=1\,320$ K donne $6{,}08$ J/mol/K, en accord avec la mesure. Debye avec $2\,230$ K donne $4{,}1$ J/mol/K : le modèle à une seule température (déterminée à basse température) sous-estime ici, car le spectre réel du diamant a des branches optiques à haute fréquence et une dispersion fortement non linéaire ; on voit que « Debye est meilleur » est vrai à basse température, **pas systématiquement** à $T\sim\Theta/5$. C'est Einstein (1907) qui explique que $C_V\to0$ lorsque $T\to0$, sur la base de la quantification, avant même la théorie des spectres.

>[!question]+ **Ex. 3 — ★★★ problème : chaîne diatomique**
>Établir la relation de dispersion et la largeur du gap pour $m=1$ u, $M=2$ u (même $K$). Que se passe-t-il si $m=M$ ?

>[!success]- Solution
>Pour deux types de sites, $-m\omega^2u=K(v+v'-2u)$ et $-M\omega^2v=K(u+u'-2v)$ avec $u,v\propto e^{ikna}$ : $\begin{vmatrix}2K-m\omega^2&-2K\cos(ka/2)\\-2K\cos(ka/2)&2K-M\omega^2\end{vmatrix}=0$, soit $mM\omega^4-2K(m+M)\omega^2+4K^2\sin^2(ka/2)=0$, ce qui donne la formule du cours. En $k=\pi/a$ : $\omega^2=2K/M$ ou $2K/m$. Pour $M=2m$ : bande acoustique jusqu'à $\sqrt{2K/M}=0{,}71\sqrt{2K/m}$ puis gap jusqu'à $\sqrt{2K/m}$. Si $m=M$ le gap disparaît : on retrouve la chaîne monoatomique avec un **repliement** de la zone de Brillouin (le pas est devenu $2a$). L'optique à $k=0$ est un mode où les deux sous-réseaux vibrent en opposition de phase : actif en infrarouge dans les cristaux ioniques (lien avec [[Spectroscopie infrarouge FTIR]]).

>[!question]+ **Ex. 4 — ★★★ docteur : la loi en $T^3$ de Debye**
>Retrouver la loi en $T^3$ et l'expression de $\Theta_D$. Calculer l'intégrale $\int_0^\infty x^3/(e^x-1)dx$.

>[!success]- Solution
>Les modes sont $\vec k=\tfrac{2\pi}{L}\vec n$ : la densité d'états en $k$ est $Vk^2dk/2\pi^2$ par polarisation. Avec $\omega=ck$ et $3$ polarisations (vitesse moyenne), $g(\omega)=3V\omega^2/2\pi^2c^3$. Imposer $\int_0^{\omega_D}g=3N$ donne $\omega_D^3=6\pi^2c^3N/V$, soit $\Theta_D=\hbar\omega_D/k_B$. L'énergie est $U=\int g\,\hbar\omega\,n_B\,d\omega=\dfrac{3V(k_BT)^4}{2\pi^2\hbar^3c^3}\int_0^{\Theta_D/T}\dfrac{x^3dx}{e^x-1}$. L'intégrale vaut $\Gamma(4)\zeta(4)=6\cdot\pi^4/90=\pi^4/15$ ; $U=\dfrac{3\pi^4}{5}Nk_B\dfrac{T^4}{\Theta_D^3}$ et $C_V=dU/dT=\dfrac{12\pi^4}{5}Nk_B(T/\Theta_D)^3$. C'est exactement le calcul du **corps noir** ($U\propto T^4$) avec $c$ la vitesse du son et seulement $3$ polarisations : les phonons forment un « gaz de photons acoustiques ». À $T>0$ il est coupé à $\omega_D$.

## Pièges et attendus
- Un phonon n'a **pas** d'impulsion vraie : $\hbar k$ est une quasi-impulsion (défini modulo $\hbar G$).
- Ne pas affirmer qu'Einstein ou Debye est « le bon » : l'un explique le gel, l'autre le comportement en $T^3$.
- $C_P-C_V$ est faible pour un solide ; savoir le relier au coefficient de dilatation.

Liens : [[Électrons dans les solides]] · [[Cristallographie et diffraction]] · [[Oscillateurs]] · [[Ensembles statistiques]] · [[Statistique quantique]] · [[Gaz réels, machines et bilans thermiques]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Gaz réels, machines et bilans thermiques]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
