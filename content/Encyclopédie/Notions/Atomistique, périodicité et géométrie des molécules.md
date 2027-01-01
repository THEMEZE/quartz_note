---
title: "Atomistique, périodicité et géométrie des molécules"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Atome d'hydrogène, structure fine et effet Zeeman]]"
related:
  - "[[Groupe ponctuel]]"
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Atomistique, périodicité et géométrie des molécules

> [!abstract] Vos exercices : Slater, VSEPR, OM de l'eau
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Atome d'hydrogène, structure fine et effet Zeeman]] (n3)

**Origine :** cette fiche intègre et complète votre document *Semaine 1 — Atomistique et liaison chimique* (fiches de cours, 12 exercices corrigés, leçon type). Les calculs ont été **recalculés** pour l'atlas. **Concours :** leçons « Classification périodique » (L.C. 17), « Liaisons chimiques » (L.C. 15), « Chimie et couleur » (L.C. 01) ; composition de chimie.

## 1. Cours
**Hydrogénoïde.** $E_n=-13{,}6\,Z^2/n^2$ eV ; $\dfrac1\lambda=R_HZ^2\Big(\dfrac1{n_1^2}-\dfrac1{n_2^2}\Big)$, $R_H=1{,}097\times10^7\ \mathrm{m^{-1}}$ ; $hc=1\,239{,}84$ eV nm. Séries : Lyman ($n_1=1$, UV), Balmer ($2$, visible), Paschen ($3$, IR). Nombres quantiques $n\ge1$, $0\le\ell\le n-1$, $|m_\ell|\le\ell$, $m_s=\pm\tfrac12$ ; nœuds radiaux $n-\ell-1$, angulaires $\ell$ ; sélection dipolaire $\Delta\ell=\pm1$. Approfondissement : [[Atome d'hydrogène, structure fine et effet Zeeman]].
**Polyélectronique.** Règles de **Pauli**, de **Hund**, de **Klechkowski** ($n+\ell$ croissant, puis $n$). Exceptions : $\mathrm{Cr}\ [\mathrm{Ar}]3d^54s^1$, $\mathrm{Cu}\ [\mathrm{Ar}]3d^{10}4s^1$ ; pour les **cations** de transition on retire d'abord les électrons $4s$. **Écrantage de Slater** : $Z^*=Z-S$ ; groupes (1s)(2s2p)(3s3p)(3d)(4s4p) ; contributions : $0{,}35$ (même groupe, $0{,}30$ pour 1s), $0{,}85$ (couche $n-1$, pour un électron $s$ ou $p$), $1{,}00$ (couches plus profondes ; pour un électron $d$ ou $f$ tous les groupes inférieurs).
**Périodicité.** Rayon : décroît dans une période, croît dans une colonne ; $E_i$ inverse, avec les irrégularités Be$>$B et N$>$O ; affinité maximale pour Cl ; électronégativité (Pauling, Mulliken $\chi_M=\tfrac12(E_i+A_e)$).
**Lewis et VSEPR.** Charge formelle $=N_{\rm val}-N_{\rm nl}-\tfrac12N_l$. Pour $\mathrm{AX}_n\mathrm E_m$ : $n+m=2$ linéaire ; $3$ trigonal plan ; $4$ tétraédrique ; $5$ bipyramide trigonale (doublets non liants **équatoriaux**) ; $6$ octaédrique. Répulsions : $\mathrm{NL\text{-}NL}>\mathrm{NL\text{-}L}>\mathrm{L\text{-}L}$. L'hybridation **décrit** la géométrie, elle ne l'explique pas. Les molécules hypervalentes s'interprètent par des liaisons à trois centres et quatre électrons plutôt que par des orbitales $d$. Suite : [[Orbitales et liaison chimique]].

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : configurations électroniques**
>Configurations de $\mathrm{Fe}$ ($Z=26$), $\mathrm{Fe^{2+}}$, $\mathrm{Fe^{3+}}$, $\mathrm{Cr}$, $\mathrm{Cu}$ et électrons célibataires.

>[!success]- Solution
>$\mathrm{Fe}$ : $[\mathrm{Ar}]3d^64s^2$ (4 célibataires) ; $\mathrm{Fe^{2+}}$ : $[\mathrm{Ar}]3d^6$ (4) ; $\mathrm{Fe^{3+}}$ : $[\mathrm{Ar}]3d^5$ (5, demi-couche stable) ; $\mathrm{Cr}$ : $[\mathrm{Ar}]3d^54s^1$ (6) ; $\mathrm{Cu}$ : $[\mathrm{Ar}]3d^{10}4s^1$ (1). Les électrons $4s$ partent en premier car, une fois les $3d$ peuplées, leur énergie est **plus haute** que celle des $3d$ (contraction des $3d$ sous l'effet de la charge nucléaire effective).

>[!question]+ **Ex. 2 — ★ classique : charges de Slater**
>$Z^*$ pour l'électron de valence de $\mathrm{Na}$, $\mathrm{Cl}$, $\mathrm K$. Conclure sur les rayons.

>[!success]- Solution
>$\mathrm{Na}$ ($3s^1$) : $S=8\times0{,}85+2=8{,}8$, $Z^*=2{,}2$. $\mathrm{Cl}$ ($3s^23p^5$) : $S=6\times0{,}35+8\times0{,}85+2=10{,}9$, $Z^*=6{,}1$. $\mathrm K$ ($4s^1$) : $S=8\times0{,}85+10=16{,}8$, $Z^*=2{,}2$. De Na à Cl, $Z^*$ est multiplié par $2{,}8$ à même $n$ : le rayon diminue et $E_i$ augmente ; Na et K ont même $Z^*$ mais $n=3$ contre $4$ : K est plus gros.

>[!question]+ **Ex. 3 — ★ classique : hydrogénoïdes**
>(a) Raie $n=2\to1$ de $\mathrm{He^+}$. (b) Énergie d'ionisation de $\mathrm{Li^{2+}}$. (c) Raie $\mathrm H_\alpha$.

>[!success]- Solution
>(a) $\Delta E=13{,}6\times4\times\tfrac34=40{,}8$ eV, $\lambda=1\,239{,}84/40{,}8=30{,}4$ nm (UV). (b) $13{,}6\times9=122{,}4$ eV. (c) $\Delta E=13{,}6(\tfrac14-\tfrac19)=1{,}889$ eV, $\lambda=656$ nm (rouge).

>[!question]+ **Ex. 4 — ★★ astucieux : irrégularités de $E_i$**
>Expliquer $E_i(\mathrm{Be})=9{,}32>E_i(\mathrm B)=8{,}30$ eV et $E_i(\mathrm N)=14{,}53>E_i(\mathrm O)=13{,}62$ eV.

>[!success]- Solution
>Pour B, l'électron arraché est un $2p$, moins pénétrant et écranté par $2s^2$, donc moins lié qu'un $2s$ de Be. Pour O ($2p^4$), une paire occupe une même orbitale : la répulsion interélectronique facilite le départ de l'un d'eux, alors que N ($2p^3$) a trois spins parallèles (demi-couche stable).

>[!question]+ **Ex. 5 — ★ classique : VSEPR**
>Géométrie et polarité de $\mathrm{CO_2}$, $\mathrm{SO_2}$, $\mathrm{BF_3}$, $\mathrm{NH_3}$, $\mathrm{H_2O}$, $\mathrm{SF_4}$, $\mathrm{ClF_3}$, $\mathrm{XeF_4}$, $\mathrm{I_3^-}$.

>[!success]- Solution
>$\mathrm{CO_2}$ $\mathrm{AX_2}$ linéaire, apolaire ; $\mathrm{SO_2}$ $\mathrm{AX_2E}$ coudée ($\approx119^\circ$), polaire ; $\mathrm{BF_3}$ $\mathrm{AX_3}$ trigonale plane, apolaire (lacunaire, 6 électrons autour de B) ; $\mathrm{NH_3}$ $\mathrm{AX_3E}$ pyramide ($107^\circ$), polaire ; $\mathrm{H_2O}$ $\mathrm{AX_2E_2}$ coudée ($104{,}5^\circ$), polaire ; $\mathrm{SF_4}$ $\mathrm{AX_4E}$ balançoire, polaire ; $\mathrm{ClF_3}$ $\mathrm{AX_3E_2}$ en T, polaire ; $\mathrm{XeF_4}$ $\mathrm{AX_4E_2}$ carré plan, apolaire ; $\mathrm{I_3^-}$ $\mathrm{AX_2E_3}$ linéaire, apolaire (symétrique).

>[!question]+ **Ex. 6 — ★ classique : caractère ionique de HCl**
>$\mu=1{,}08$ D, $d=127{,}4$ pm.

>[!success]- Solution
>$\mu_{\rm ion}=ed=1{,}602\times10^{-19}\times127{,}4\times10^{-12}=2{,}04\times10^{-29}$ C·m $=6{,}12$ D. Caractère ionique $=1{,}08/6{,}12=17{,}6\%$ : liaison covalente polarisée.

>[!question]+ **Ex. 7 — ★★ astucieux : températures d'ébullition**
>Expliquer : $\mathrm{CH_4}$ 112 K, $\mathrm{H_2S}$ 213 K, $\mathrm{NH_3}$ 240 K, $\mathrm{HF}$ 293 K, $\mathrm{H_2O}$ 373 K. Pourquoi NaCl se dissout-il dans l'eau ?

>[!success]- Solution
>Sans liaison H, la température croît avec la polarisabilité (London) : $\mathrm{H_2S}$, peu apte à la liaison H, reste bas. N, O, F forment des liaisons H de $10$ à $40$ kJ/mol. L'eau est la plus élevée car chaque molécule peut en former en moyenne **quatre** (deux en donneuse, deux en acceptrice), contre deux pour HF (un seul doublet utile et un H) et environ une à deux pour $\mathrm{NH_3}$ (trois H mais un seul doublet). NaCl se dissout car l'hydratation (interaction ion-dipôle) compense l'énergie réticulaire et $\varepsilon_r=78$ divise la force de Coulomb entre ions.

>[!question]+ **Ex. 8 — ★★★ problème : OM de l'eau**
>Diagramme qualitatif de $\mathrm{H_2O}$ ($C_{2v}$). Orbitales occupées ; pourquoi les deux doublets non liants ne sont-ils pas équivalents ?

>[!success]- Solution
>Orbitales de O : $2s$ ($a_1$), $2p_z$ ($a_1$), $2p_y$ ($b_2$), $2p_x$ ($b_1$, perpendiculaire au plan). Combinaisons des $1s$ de H : $\phi_a+\phi_b$ ($a_1$) et $\phi_a-\phi_b$ ($b_2$). Trois orbitales $a_1$ donnent $1a_1$ (quasi $2s$ de O), $2a_1$ (liante O–H) et $3a_1^*$ ; deux $b_2$ donnent $1b_2$ (liante) et $2b_2^*$ ; $2p_x$ reste **non liante** ($1b_1$). Les $8$ électrons occupent $(1a_1)^2(1b_2)^2(2a_1)^2(1b_1)^2$. La HOMO $1b_1$ est le doublet non liant pur de O (première ionisation $12{,}6$ eV) ; l'autre doublet, partiellement engagé dans $2a_1$, est moins haut : spectroscopie photoélectronique à **deux** pics, alors que Lewis prédit deux doublets équivalents.

>[!question]+ **Ex. 9 — ★★★ docteur : l'or est jaune**
>Pourquoi l'or est-il jaune et l'argent incolore (argenté) ? Relier à la périodicité et à la relativité.

>[!success]- Solution
>La couleur métallique vient de la transition interbande $5d\to6s$ (au niveau de Fermi). Dans l'argent elle est dans l'UV ($\approx3{,}7$–$3{,}9$ eV) : tout le visible est réfléchi, d'où l'aspect blanc. Pour l'or, la forte charge nucléaire ($Z=79$) accélère les électrons $1s$, et par **contraction relativiste** des orbitales $s$ (et dilatation indirecte des $d$), l'écart $5d$–$6s$ tombe à $\approx2{,}4$ eV soit $\lambda=1\,239{,}84/2{,}4=517$ nm : le bleu-vert est absorbé, le reste (jaune) est réfléchi. Le même effet explique que le mercure soit liquide (liaison Hg–Hg faible par contraction de $6s^2$) et l'inertie chimique de l'or. La relativité n'est donc pas un détail réservé aux particules : elle colore un bijou (voir [[Mécanique relativiste]]).

## Leçon type : « Structure électronique et géométrie des molécules » (40 min)
I. Atome (8 min) : hydrogénoïde, polyélectronique, Slater, périodicité. II. Lewis et VSEPR (8 min) : charge formelle, table AXE, limites (hypervalence, $\mathrm{O_2}$ paramagnétique). III. Orbitales moléculaires (14 min) : LCAO, $\mathrm{N_2}$/$\mathrm{O_2}$, $\mathrm{CO}$, $\mathrm{H_2O}$, Hückel. IV. Grandeurs mesurables (6 min) : longueurs, moment dipolaire de HCl, spectre photoélectronique de l'eau, couleur et conjugaison. Conclusion (2 min). **Expériences** : spectre de Balmer (réseau, régression de $1/\lambda$ en fonction de $1/4-1/n^2$, $R_H\approx1{,}097\times10^7\ \mathrm{m^{-1}}$), paramagnétisme de $\mathrm{O_2}$ liquide (précautions : lunettes, gants, pas de matière organique), spectres UV-visible de colorants en fonction de la conjugaison. **Erreurs classiques** : mélanger hydrogénoïde et polyélectronique ; oublier les charges formelles ; placer les doublets en axial ; dire que l'hybridation « explique ».

Liens : [[Orbitales et liaison chimique]] · [[Atome d'hydrogène, structure fine et effet Zeeman]] · [[Groupe ponctuel]] · [[Agrégation de chimie, épreuves et méthode]]

## Pour continuer

- [[Orbitales et liaison chimique]]
- [[Stéréochimie]]

## Notions liées

- [[Groupe ponctuel]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
