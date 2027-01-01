---
title: "Cristallographie et diffraction"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Transformée de Fourier (fiche)|Transformée de Fourier]]"
  - "[[Groupe ponctuel]]"
related: []
sources: []
paths:
  - "[[Parcours N]]"
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Cristallographie et diffraction

> [!abstract] Réseaux, Bragg, facteur de structure, poudres
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Transformée de Fourier (fiche)|Transformée de Fourier]] (n2)
- [[Groupe ponctuel]] (n3)

**Concours :** leçons « Cristallographie », « Diffraction par des structures périodiques », « Cohésion de la matière », « Capacités thermiques » (prérequis) ; composition de physique (annexe : physique du solide) et leçons de chimie « Solides cristallins ». Ce point est commun aux deux options.

## 1. Cours : réseau, motif, maille
Un cristal est un **réseau de Bravais** $\vec R=n_1\vec a_1+n_2\vec a_2+n_3\vec a_3$ décoré d'un **motif**. Il y a $14$ réseaux de Bravais en 3D, répartis en $7$ systèmes cristallins, $32$ classes ponctuelles et $230$ groupes d'espace (voir [[Groupe ponctuel]]). Cubique : P (simple), I (centré, $2$ atomes par maille conventionnelle), F (faces centrées, $4$ atomes).
Les **indices de Miller** $(hkl)$ repèrent la famille de plans qui coupe les axes en $a/h,\,b/k,\,c/l$ ; la distance interréticulaire cubique est $d_{hkl}=a/\sqrt{h^2+k^2+l^2}$.

**Compacités** (sphères dures tangentes) : cfc $\pi\sqrt2/6=0{,}740$ (maximale, comme l'hc) ; cc $\pi\sqrt3/8=0{,}680$ ; cubique simple $\pi/6=0{,}524$. **Sites** de la structure cfc : octaédrique (rayon max. $0{,}414R$, $4$ par maille) et tétraédrique ($0{,}225R$, $8$ par maille).

## 2. Cours : diffraction
**Réseau réciproque** : $\vec G\cdot\vec R\in2\pi\mathbb Z$ ; pour le cubique de côté $a$, $\vec G_{hkl}=\tfrac{2\pi}{a}(h,k,l)$ et $|\vec G_{hkl}|=2\pi/d_{hkl}$.
**Condition de Laue** : $\vec k'-\vec k=\vec G$ (diffusion élastique $|\vec k'|=|\vec k|$) ; elle équivaut à la **loi de Bragg** $2d_{hkl}\sin\theta=n\lambda$.
**Intensité** : $I_{hkl}\propto|F_{hkl}|^2$, avec le **facteur de structure** $F_{hkl}=\sum_jf_j\,e^{-2i\pi(hx_j+ky_j+lz_j)}$. Pour une maille centrée ou à faces centrées on obtient des **extinctions systématiques** :
- cc : $F\ne0$ seulement si $h+k+l$ pair ;
- cfc : seulement si $h,k,l$ de même parité (tous pairs ou tous impairs) ;
- NaCl (cfc, motif Na en $0$, Cl en $\tfrac12\tfrac12\tfrac12$) : $F=4(f_{\rm Cl}+f_{\rm Na})$ si $h,k,l$ pairs, $4(f_{\rm Cl}-f_{\rm Na})$ si tous impairs.

**Sondes.** Rayons X ($\lambda\sim0{,}1$ nm, diffusés par le cortège électronique, $f\propto Z$), neutrons (diffusés par les noyaux, sensibles aux atomes légers $\mathrm H$ et aux moments magnétiques), électrons (interaction forte, surfaces). La **méthode des poudres** (Debye–Scherrer) donne des anneaux à $2\theta_{hkl}$ ; la largeur de raie renseigne sur la taille des cristallites (**Scherrer**) : $\Delta(2\theta)=K\lambda/(L\cos\theta)$ avec $K\approx0{,}9$. L'agitation thermique réduit l'intensité par le facteur de Debye–Waller $e^{-2W}$ sans élargir les raies.

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : cuivre**
>Le cuivre est cfc, $a=361{,}5$ pm, $M=63{,}55$ g/mol. (a) Masse volumique. (b) Position des quatre premiers pics avec la raie $K\alpha$ du cuivre ($\lambda=154{,}06$ pm). (c) Rayon atomique.

>[!success]- Solution
>(a) $\rho=4M/(N_Aa^3)=8{,}93$ g/cm³. (b) Pics permis : $(111),(200),(220),(311)$ avec $h^2+k^2+l^2=3,4,8,11$ ; $d=a/\sqrt s$ puis $2\theta=2\arcsin(\lambda/2d)=43{,}32^\circ,\ 50{,}45^\circ,\ 74{,}13^\circ,\ 89{,}93^\circ$. (c) Contact le long de la diagonale d'une face : $4R=a\sqrt2$, soit $R=127{,}8$ pm.

>[!question]+ **Ex. 2 — ★★ astucieux : identifier un métal sur un diffractogramme**
>Un métal cubique donne, avec le même rayonnement ($\lambda=154{,}06$ pm), des pics à $2\theta=40{,}26^\circ,\ 58{,}27^\circ,\ 73{,}20^\circ,\ 87{,}02^\circ,\ 100{,}67^\circ$. Indexer, déterminer le réseau, $a$ et la masse volumique ($M=183{,}84$ g/mol).

>[!success]- Solution
>Le rapport $\sin^2\theta_i/\sin^2\theta_1$ vaut $1;\ 2{,}00;\ 3{,}00;\ 3{,}99;\ 4{,}99$ : suite $1,2,3,4,5$. Les cinq pics sont compatibles avec un cubique P (indices $(100),(110),(111),(200),(210)$, $a=223{,}8$ pm) comme avec un cubique I ($(110),(200),(211),(220),(310)$, $a=316{,}5$ pm) : seule la **masse volumique** tranche. Cubique P ($Z=1$) : $\rho=M/N_Aa^3=27$ g/cm³, plus que tout élément connu (l'osmium, le plus dense, fait $22{,}6$). Cubique I ($Z=2$) : $\rho=2M/N_Aa^3=19{,}3$ g/cm³ : c'est le **tungstène** ($a=316{,}5$ pm). La première raie $(110)$ à $40{,}26^\circ$ le confirme ; l'absence de raie « $(7)$ » ne servirait à rien ici, faute de pics assez nombreux.

>[!question]+ **Ex. 3 — ★★★ problème : NaCl contre KCl**
>Montrer que le diagramme de poudre de KCl ressemble à celui d'un cristal cubique **simple** de paramètre $a/2$, alors que celui de NaCl ne présente pas cette particularité.

>[!success]- Solution
>Avec la formule de NaCl : $F=4(f_{\rm Cl}\pm f_{\rm Na})$ selon la parité. Pour KCl, les ions $\mathrm K^+$ et $\mathrm{Cl}^-$ ont tous deux $18$ électrons donc $f_{\rm K}\approx f_{\rm Cl}$ pour les rayons X : $F\approx0$ pour $h,k,l$ impairs (le signe $-$) et $F=8f$ pour $h,k,l$ pairs. Les seuls pics visibles sont ceux de $(hkl)$ tous pairs, soit $(2h',2k',2l')$ avec $d=(a/2)/\sqrt{h'^2+k'^2+l'^2}$ : le diagramme est celui d'un réseau cubique simple de côté $a/2$. Avec les **neutrons**, les longueurs de diffusion de K et Cl sont différentes ; les raies impaires réapparaissent, ce qui illustre la complémentarité des sondes. Pour NaCl ($10$ et $18$ électrons) elles existent avec une intensité $\propto(f_{\rm Cl}-f_{\rm Na})^2$.

>[!question]+ **Ex. 4 — ★★★ docteur : taille de grains et choix de la sonde**
>(a) Une raie $(111)$ du cuivre à $2\theta=43{,}3^\circ$ a une largeur à mi-hauteur de $0{,}30^\circ$ (largeur instrumentale négligée). Estimer la taille des cristallites. (b) Quelle énergie faut-il pour des neutrons de longueur d'onde comparable à $d$ ? (c) Qu'est-ce qui distingue une largeur due à la taille d'une largeur due aux microdéformations ?

>[!success]- Solution
>(a) $L=0{,}9\lambda/(\beta\cos\theta)$ avec $\beta=0{,}30^\circ=5{,}24\times10^{-3}$ rad et $\theta=21{,}66^\circ$ : $L=28$ nm, environ $80$ mailles. (b) $E=h^2/2m\lambda^2$ : pour $\lambda=0{,}181$ nm, $E=25$ meV, soit l'énergie thermique ; un réacteur à neutrons « thermalisés » fournit donc directement la bonne longueur d'onde (alors que les photons de même $\lambda$ ont $6{,}9$ keV). (c) Taille : $\beta\propto1/\cos\theta$. Microdéformation $\varepsilon$ : $\beta\propto4\varepsilon\tan\theta$, donc la dépendance en $\theta$ (diagramme de Williamson–Hall) permet de séparer les deux contributions. La largeur instrumentale doit être soustraite (en quadrature pour des profils gaussiens). Au-delà de $\sim100$ nm la méthode devient insensible.

## Pièges et attendus
- Un même diagramme de poudre peut s'indexer de plusieurs façons : vérifier la cohérence avec la densité et les atomes par maille.
- Ne pas oublier les ordres $n$ dans la loi de Bragg : on les absorbe en indexant $(nh,nk,nl)$.
- Une extinction est une propriété du **réseau + motif**, pas de la poudre ; la maille conventionnelle contient $Z$ atomes (fixer $Z$ avant tout calcul de $\rho$).

Liens : [[Groupe ponctuel]] · [[Transformée de Fourier (fiche)|Transformée de Fourier]] · [[Optique de Fourier et cohérence]] · [[Systèmes à deux niveaux et résonance]]

## Pour continuer

- [[Électrons dans les solides]]
- [[Solides cristallins et énergie réticulaire]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
- [[Parcours O]] — Chimie pour l'agrégation
