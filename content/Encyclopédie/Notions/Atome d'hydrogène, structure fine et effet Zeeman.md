---
title: "Atome d'hydrogène, structure fine et effet Zeeman"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Moment cinétique et spin]]"
related:
  - "[[Symétrie cachée SO(n+1)]]"
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Atome d'hydrogène, structure fine et effet Zeeman

> [!abstract] Bohr, structure fine, hyperfin, Landé, Zeeman
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Moment cinétique et spin]] (n3)

**Concours :** leçons « Atome d'hydrogène », « Structure fine », « Effet Zeeman », « Moment cinétique », « Interaction rayonnement-matière » ; composition de physique (annexe : physique atomique). Résultats à connaître : niveaux de Bohr, dégénérescence, ordres de grandeur $\alpha^2$, $\alpha^4$, formule de Landé.

## 1. Cours : le spectre de Bohr–Schrödinger
Pour $V=-e^2/4\pi\varepsilon_0 r$ avec la masse réduite $\mu$ :
$$E_n=-\frac{\mu c^2\alpha^2}{2n^2}=-\frac{13{,}6\ \text{eV}}{n^2}\,\frac{\mu}{m_e},\qquad a_0=\frac{\hbar}{m_e c\,\alpha}=0{,}529\ \text{Å},\qquad \alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137{,}036}.$$
Les états $|n\,l\,m\rangle$ ($l\le n-1$) sont dégénérés $n^2$ fois ($2n^2$ avec le spin). La dégénérescence en $l$ est **accidentelle** : elle vient du vecteur de Runge–Lenz et de la symétrie $SO(4)$ (voir [[Symétrie cachée SO(n+1)]]). Valeurs moyennes : $\langle r\rangle=\tfrac{a_0}{2}[3n^2-l(l+1)]$, $\langle 1/r\rangle=1/(n^2a_0)$, $\langle r^{-3}\rangle=\dfrac1{a_0^3n^3\,l(l+\frac12)(l+1)}$. Le moment cinétique est traité dans [[Moment cinétique et spin]].

**Échelle.** $E_n\sim\alpha^2mc^2$. Les corrections relativistes sont d'ordre $\alpha^2$ plus petites ($\sim\alpha^4mc^2$), l'effet Lamb d'ordre $\alpha^5$ et l'hyperfin d'ordre $\alpha^4(m_e/m_p)mc^2$.

## 2. Cours : structure fine
Trois termes de même ordre $\alpha^4mc^2$ :
- **énergie cinétique relativiste** : $H_r=-p^4/8m^3c^2$ ;
- **couplage spin-orbite** : $H_{so}=\dfrac{1}{2m^2c^2}\dfrac1r\dfrac{dV}{dr}\,\vec L\cdot\vec S$ (le facteur $\tfrac12$ est celui de la précession de Thomas) ;
- **terme de Darwin** (seulement pour $l=0$).

Leur somme, exacte à cet ordre et en accord avec Dirac, ne dépend que de $n$ et $j$ :
$$E_{nj}=E_n\Big[1+\frac{\alpha^2}{n^2}\Big(\frac{n}{j+\frac12}-\frac34\Big)\Big].$$
Les niveaux $2S_{1/2}$ et $2P_{1/2}$ restent donc dégénérés ; c'est l'**effet Lamb** (fluctuations du vide, $\approx1{,}06$ GHz) qui les sépare. Le spin-orbite seul s'écrit, avec $E_n=-13{,}6/n^2$ eV :
$$E_{so}=\frac{E_n^2}{mc^2}\,\frac{n\,[\,j(j+1)-l(l+1)-\frac34\,]}{l\,(l+\frac12)(l+1)}.$$

**Hyperfin.** Le moment du proton couple $\vec I$ et $\vec S$ : $F=0$ ou $1$. L'écart du fondamental vaut $\Delta E\approx\tfrac43g_p\tfrac{m_e}{m_p}\alpha^4m_ec^2\approx5{,}9\ \mu$eV, soit $1\,420{,}4$ MHz : la raie à $21$ cm.

## 3. Cours : effet Zeeman
Dans un champ $\vec B=B\vec e_z$ : $H_Z=\dfrac{\mu_B}{\hbar}(\vec L+2\vec S)\cdot\vec B$, avec $\mu_B/h=13{,}996$ GHz/T.
- **Champ faible** ($\mu_BB\ll$ structure fine) : $j$ est un bon nombre quantique et $E=g_J\mu_BBm_j$ avec la formule de Landé
$$g_J=1+\frac{j(j+1)+s(s+1)-l(l+1)}{2j(j+1)}.$$
Elle vient du théorème de projection : $\langle\vec L+2\vec S\rangle=g_J\vec J$.
- **Champ fort** (Paschen–Back) : $l,s$ découplés, $E=\mu_BB(m_l+2m_s)$.
- **Effet Zeeman « normal »** : si $S=0$ ($g=1$), le triplet de Lorentz $\Delta\nu=\pm\mu_BB/h$ est polarisé : $\pi$ pour $\Delta m=0$, $\sigma^\pm$ pour $\Delta m=\pm1$.

Règles de sélection dipolaires : $\Delta l=\pm1$, $\Delta m=0,\pm1$, $\Delta j=0,\pm1$.

## 4. Exercices
>[!question]+ **Ex. 1 — ★ classique : échelles d'énergie**
>Calculer la raie $H_\alpha$ ($n=3\to2$) et la raie Lyman-$\alpha$, puis les énergies de l'atome muonique $(\mu^-p)$ et du positronium.

>[!success]- Solution
>$1/\lambda=R_H(\tfrac1{4}-\tfrac1{9})$ avec $R_H=1{,}0968\times10^7\ \text{m}^{-1}$ : $\lambda_{H\alpha}=656{,}5$ nm (dans le vide) ; Lyman-$\alpha$ ($1\leftarrow2$) : $121{,}57$ nm. L'énergie varie comme la masse réduite : pour le positronium $\mu=m_e/2$ donne $E_1=-6{,}80$ eV ; pour l'hydrogène muonique $\mu=185{,}84\,m_e$ donne $E_1=-2\,528{,}6$ eV, et un rayon de Bohr $185{,}84$ fois plus petit, ce qui rend la mesure du rayon du proton très sensible.

>[!question]+ **Ex. 2 — ★★ astucieux : le spin-orbite explique tout l'écart $2P$**
>Évaluer l'écart $2P_{3/2}-2P_{1/2}$ avec la formule du spin-orbite, puis avec la formule de structure fine complète. Que remarque-t-on ?

>[!success]- Solution
>Pour $n=2,\,l=1$ : $E_2^2/mc^2=(3{,}401)^2/511\,000=2{,}264\times10^{-5}$ eV et le dénominateur vaut $l(l+\tfrac12)(l+1)=3$. Pour $j=\tfrac32$ le crochet vaut $+1$ : $E_{so}=+1{,}509\times10^{-5}$ eV ; pour $j=\tfrac12$ il vaut $-2$ : $E_{so}=-3{,}019\times10^{-5}$ eV. L'écart est $4{,}53\times10^{-5}$ eV, soit $10{,}95$ GHz. La formule complète donne exactement le même nombre : les corrections cinétique et de Darwin sont **identiques** pour les deux niveaux (même $n$ et même $l$, mêmes $|\psi|^2$ pertinents) et se retranchent, car elles ne dépendent pas de $j$ à $l$ fixé. Le multiplet $2P$ mesure donc le seul spin-orbite.

>[!question]+ **Ex. 3 — ★★★ problème : le doublet du sodium sous champ**
>La raie jaune du sodium est le doublet $3S_{1/2}\to3P_{1/2}$ ($D_1$) et $3S_{1/2}\to3P_{3/2}$ ($D_2$). Calculer les facteurs de Landé, et le nombre et la position (en unités $\mu_BB/h$) des composantes dans le régime faible champ.

>[!success]- Solution
>$g(S_{1/2})=2$, $g(P_{1/2})=\tfrac23$, $g(P_{3/2})=\tfrac43$. Le décalage d'une composante est $(g'm'-gm)\,\mu_BB$ avec $\Delta m=m'-m\in\{0,\pm1\}$.
>**$D_1$** : $m,m'=\pm\tfrac12$, quatre composantes à $\pm\tfrac23$ et $\pm\tfrac43$.
>**$D_2$** : six composantes à $\pm\tfrac13,\ \pm1,\ \pm\tfrac53$.
>Aucune n'est à $\pm1$ pour $D_1$ ni à $\pm\tfrac23$ pour $D_2$ : le triplet de Lorentz n'est pas observé car $S\ne0$ (effet Zeeman « anormal »). À $B=1$ T, $\mu_BB/h=14$ GHz, très inférieur à l'écart fin ($515$ GHz), ce qui justifie le régime faible champ.

>[!question]+ **Ex. 4 — ★★★ docteur : la raie à 21 cm**
>(a) Estimer l'écart hyperfin du fondamental. (b) La durée de vie de l'état triplet est de l'ordre de $10^7$ ans ($A\approx2{,}9\times10^{-15}\ \text{s}^{-1}$). Pourquoi la raie est-elle pourtant observée ? (c) Quel est le rapport des populations triplet/singulet dans le milieu interstellaire, et quel est l'intérêt astrophysique ?

>[!success]- Solution
>(a) $\Delta E=\tfrac43g_p(m_e/m_p)\alpha^4m_ec^2=5{,}88\ \mu$eV, soit $1\,421$ MHz et $\lambda=21{,}09$ cm, à $0{,}1\%$ de la valeur mesurée ($1\,420{,}406$ MHz) ; l'écart restant vient de la masse réduite et du moment anormal de l'électron.
>(b) La transition est dipolaire **magnétique** ($\Delta l=0$) : le taux d'émission spontanée en $\omega^3|\mu|^2$ est minuscule (fréquence faible, moment $\sim\mu_B$). Mais le gaz d'hydrogène est présent sur des distances de plusieurs kpc, donc le nombre d'atomes émetteurs compense la rareté de chaque émission.
>(c) $h\nu/k_B=0{,}068$ K, très inférieur à la température du fond cosmologique ($2{,}7$ K) : les niveaux sont peuplés selon leurs dégénérescences, $3:1$. La raie traduit l'hydrogène **neutre**, transparent à la poussière. Son décalage Doppler donne les courbes de rotation de la Galaxie, et son intensité la densité de colonne.

## Pièges et attendus
- Dire **pourquoi** la structure fine est en $\alpha^2$ relativement à $E_n$ (rapport $v/c\sim\alpha$ au carré).
- Ne pas confondre $g_J$ (Landé) et $g_s\approx2$ ; savoir justifier le théorème de projection.
- Le régime faible/fort est fixé par la comparaison $\mu_BB$ / écart de structure fine (jamais par la valeur de $B$ seule).

Liens : [[Fondements de la mécanique quantique]] · [[Moment cinétique et spin]] · [[Potentiels carrés, effet tunnel et WKB]] · [[Systèmes à deux niveaux et résonance]]

## Pour continuer

- [[Magnétisme de la matière]]
- [[Atomistique, périodicité et géométrie des molécules]]

## Notions liées

- [[Symétrie cachée SO(n+1)]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
