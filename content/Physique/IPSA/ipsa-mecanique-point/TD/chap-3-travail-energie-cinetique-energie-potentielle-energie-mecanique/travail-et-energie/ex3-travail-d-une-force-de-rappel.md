---
title: "Exercice 3 — Travail d'une force de rappel"
tags:
  - td
  - chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/index|⬅ Retour]] · <a href="/pdfs/td5_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td5_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td5_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td5_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 3. Travail d'une force de rappel

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Application / Cours actif*

Un cube $M$ de masse $m$, assimilé à un point matériel, est relié à un ressort de raideur $k=32~\mathrm{N\,m^{-1}}$ et glisse sur un plan horizontal. L'axe $(Ox)$ a pour origine $O$ la position d'équilibre. On écarte $M$ jusqu'à $x=a$ (point $A$) puis on le lâche avec la vitesse initiale $v_A$. Le poly ne donne pas $m$ : on prendra $m=6$ kg comme dans la correction officielle. Frottements négligés sauf aux questions (g) et suivantes.

> [!question]- 🪝 Accroche
> **L'énergie d'un ressort : de quoi dépend-elle ?**
>
> *Durée de l'introduction : 3 min*
>
> *Un ressort comprimé de $5$ cm lance un cube. Si on le comprime de $10$ cm, **quelle sera la vitesse** : deux fois plus, quatre fois plus ? Que devient l'énergie quand on double l'étirement ?*
>
> **Idée clé : l'énergie élastique est quadratique : $E_p=\tfrac12kx^2$.** Doubler la compression multiplie l'énergie par $4$ et la vitesse par $2$.


> [!abstract]- 🧠 À savoir avant
> **Force de rappel d'un ressort**
>
> $\vec F=-k\,x\,\vec u_x$ avec $x$ l'allongement algébrique (origine à la longueur à vide) ; conservative, $E_p=\tfrac12kx^2$.
>
> **Intégrale d'une force dépendant de la position**
>
> $W_{A\to B}=\displaystyle\int_{x_A}^{x_B}F(x)\,\mathrm dx$.


> [!info]- 🎯 Ce que tu sauras faire
> **Travail et énergie d'un ressort**
>
> Savoir intégrer le travail de la force de rappel, en déduire $E_p$, écrire $E_m$ et l'utiliser pour trouver une vitesse et une amplitude ; savoir prendre en compte un frottement constant.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Première force non constante**
>
> Le travail du ressort ne se calcule plus par $\vec F\cdot\Delta\vec r$ : il faut intégrer $-kx\,\mathrm dx$. Occasion d'introduire la notion de **différentielle exacte**. L'exercice contient trois pièges : (i) le signe de $W_{A\to O}=+\tfrac12ka^2$ (force motrice, on se rapproche de $O$) ; (ii) l'amplitude maximale $x_{\max}=\sqrt{2E_m/k}=5{,}29$ cm (**la correction papier écrit $5{,}3$ cm via une écriture $\sqrt{0{,}28\times10^{-4}}=0{,}53\times10^{-2}$ qui est fausse**, car $2E_m/k=2{,}8\times10^{-3}$ m$^2$ et non $0{,}28\times10^{-4}$ ; le résultat final est correct à l'arrondi) ; (iii) avec le frottement de la question (g), l'énergie cinétique en $O$ peut être négative : le cube s'arrête avant.


> [!tip]- 📖 Rappel de cours
> **Énergie potentielle élastique**
>
> $\delta W=-kx\,\mathrm dx=-\mathrm d\big(\tfrac12kx^2\big)$, donc $E_p=\tfrac12kx^2$ (avec $E_p(0)=0$). $E_m=\tfrac12mv^2+\tfrac12kx^2$.
>
> **Oscillateur harmonique**
>
> $m\ddot x=-kx$, $\omega_0=\sqrt{k/m}$ ; l'énergie $E_m=\tfrac12kx_{\max}^2$ fixe l'amplitude ; $v_{\max}=\omega_0x_{\max}$ en $O$.
>
> **Frottement de glissement constant**
>
> Force $\vec f$ opposée à la vitesse, norme $f=\mu mg$ (plan horizontal) : $W_f=-f\,\ell$ avec $\ell$ la **distance parcourue** ; $\Delta E_m=W_f$.


> [!note]- 🧮 Outils mathématiques
> **Différentielle exacte**
>
> $\mathrm d\big(\tfrac12x^2\big)=x\,\mathrm dx$ ; une expression $\delta W=-kx\,\mathrm dx$ est une différentielle exacte.
>
> **Racine carrée**
>
> $\sqrt{2{,}8\times10^{-3}}=5{,}29\times10^{-2}$ ; vérifier toujours en élevant au carré.


**q1.** - [(a)] Quel est le travail de la force de rappel lorsque $M$ revient de $A$ à $O$ ?
- [(b)] Quelle est alors la vitesse $v_O$ de $M$ à son arrivée en $O$ ?
- [(c)] Montrer que la force de rappel est conservative. En déduire l'énergie potentielle associée et la représenter en fonction de $x$.
- [(d)] Donner l'expression de l'énergie mécanique. Est-elle conservée ? En quelle position $E_c$ est-elle maximale ? minimale ?

> [!tip]- 💡 Coup de pouce
> Force $\vec F=-kx\,\vec u_x$ : $\delta W=-kx\,\mathrm dx$. Reconnaître une différentielle exacte pour (c). Le TEC entre $A$ et $O$ donne la vitesse en (b).


> [!success]- ✅ Correction
> (a) $W_{A\to O}=\tfrac12ka^2$ ; (b) $v_O=\sqrt{v_A^2+ka^2/m}$ ; (c) $E_p=\tfrac12kx^2$ ; (d) $E_m=\tfrac12mv^2+\tfrac12kx^2$ conservée ; $E_c$ max en $O$, min (nulle) en $\pm x_{\max}$.


> [!example]- 📝 Solution détaillée
> **(a) Travail de $A$ à $O$**
>
> $\delta W=\vec F\cdot\mathrm d\overrightarrow{OM}=-kx\,\mathrm dx$, d'où
> $$W_{A\to O}=\int_a^0(-kx)\,\mathrm dx=-k\Big[\tfrac12x^2\Big]_a^0=\boxed{\tfrac12ka^2}>0.$$
>
> **(b) Vitesse en $O$**
>
> Seule la force de rappel travaille (le poids et la réaction sont verticaux, perpendiculaires à $\mathrm d\overrightarrow{OM}$). TEC entre $A$ et $O$ :
> $$\tfrac12mv_O^2-\tfrac12mv_A^2=\tfrac12ka^2\ \Rightarrow\ \boxed{v_O=\sqrt{v_A^2+\frac{ka^2}m}}\ \ge v_A.$$
> Dimension : $[ka^2/m]=\mathrm{N\,m^{-1}\,m^2\,kg^{-1}}=\mathrm{m^2\,s^{-2}}$ $\sird$.
>
> **(c) Force conservative et énergie potentielle**
>
> $\delta W=-kx\,\mathrm dx=-\mathrm d\big(\tfrac12kx^2\big)$ est la différentielle (au signe près) d'une fonction de $x$ seul : le travail ne dépend que des positions extrêmes, la force est conservative et
> $$\boxed{E_p(x)=\tfrac12kx^2+C}\ ,\quad C=0\text{ en prenant }E_p(0)=0.$$
> Graphe : parabole de sommet $O$, convexe, minimum en $x=0$ (équilibre stable).
>
> **(d) Énergie mécanique**
>
> $E_m=\tfrac12mv^2+\tfrac12kx^2$. Les forces qui travaillent sont conservatives ($W_{\rm nc}=0$) : $\Delta E_m=0$, **$E_m$ est conservée**. $E_c=E_m-E_p$ est maximale quand $E_p$ est minimale, soit en $x=0$ ($E_{c,\max}=E_m$), et minimale (nulle) quand $E_p=E_m$, soit aux points de rebroussement $x=\pm x_{\max}$.


**q2.** - [(e)] Exprimer l'énergie mécanique en $A$ et en $O$. Calculer sa valeur pour $v_A=4~\mathrm{cm/s}$, $a=5~\mathrm{cm}$ et $m=6$ kg. Compléter le graphique de (c) avec $E_m$.
- [(f)] Déterminer l'allongement maximal $x_{\max}$ du ressort et calculer sa valeur.
- [(g)] On suppose maintenant que le glissement de $M$ sur le plan se fait avec un frottement cinétique $\mu$, de norme $f=\mu mg$. Quelle est la vitesse de $M$ en $O$ ? Pour $\mu=0{,}1$, que se passe-t-il ? Quelle est la valeur maximale de $\mu$ pour que le cube atteigne $O$ ?

> [!tip]- 💡 Coup de pouce
> (e) $E_m(A)=\tfrac12mv_A^2+\tfrac12ka^2$, tout en SI. (f) $E_c=0$ en $x_{\max}$. (g) Ajouter le travail du frottement $-\mu mg\,a$ au TEC ; attention au signe sous la racine.


> [!success]- ✅ Correction
> (e) $E_m(A)=\tfrac12mv_A^2+\tfrac12ka^2=4{,}8\times10^{-3}+4{,}0\times10^{-2}=44{,}8$ mJ ; $E_m(O)=\tfrac12mv_O^2$. (f) $x_{\max}=\sqrt{2E_m/k}\approx5{,}29$ cm. (g) $v_O=\sqrt{v_A^2+ka^2/m-2\mu ga}$ ; pour $\mu=0{,}1$ le terme est négatif : le cube s'arrête avant $O$ ; $\mu_c\approx0{,}015$.


> [!example]- 📝 Solution détaillée
> **(e) Énergie mécanique : valeurs**
>
> $E_m(A)=\tfrac12mv_A^2+\tfrac12ka^2$ et $E_m(O)=\tfrac12mv_O^2$. Numériquement :
> $$\tfrac12\times6\times(4\times10^{-2})^2=4{,}8\times10^{-3}~\mathrm J,\qquad\tfrac12\times32\times(5\times10^{-2})^2=4{,}0\times10^{-2}~\mathrm J,$$
> $$E_m=\boxed{4{,}48\times10^{-2}~\mathrm J}\ (=44{,}8~\mathrm{mJ}),\qquad v_O=\sqrt{\tfrac{2E_m}m}=\sqrt{\tfrac{2\times0{,}0448}6}\approx0{,}122~\mathrm{m/s}.$$
> Sur le graphe, $E_m$ est la droite horizontale à $44{,}8$ mJ qui coupe la parabole en $\pm x_{\max}$.
>
> **(f) Allongement maximal**
>
> En $x_{\max}$, $v=0$ :
> $$\tfrac12kx_{\max}^2=E_m\ \Rightarrow\ x_{\max}=\sqrt{\frac{2E_m}k}=\sqrt{\frac{2\times4{,}48\times10^{-2}}{32}}=\sqrt{2{,}80\times10^{-3}}\approx\boxed{5{,}29\times10^{-2}~\mathrm m}.$$
> Contrôle : $x_{\max}>a=5$ cm $\sird$ (le cube est lancé vers l'extérieur avec $v_A>0$).
>
> **(g) Avec frottement**
>
> Sur $A\to O$ (distance $a$), le frottement constant opposé au mouvement travaille $W_f=-\mu mg\,a$. TEC :
> $$\tfrac12mv_O^2-\tfrac12mv_A^2=\tfrac12ka^2-\mu mg\,a\ \Rightarrow\ \boxed{v_O=\sqrt{v_A^2+\frac{ka^2}m-2\mu g\,a}}.$$
> **Discussion.** $v_A^2+ka^2/m=1{,}49\times10^{-2}~\mathrm{m^2/s^2}$ et $2\mu ga=2\times0{,}1\times9{,}81\times0{,}05=0{,}098$ : le radicande est négatif, le cube **s'arrête avant d'atteindre $O$** (la correction ne s'applique plus). Il atteint $O$ seulement si
> $$\mu<\mu_c=\frac{v_A^2+ka^2/m}{2ga}=\frac{0{,}0149}{0{,}981}\approx\boxed{0{,}015}.$$
> Une valeur aussi faible n'existe que sur coussin d'air : pour un cube sur table, le ressort ne vainc même pas l'adhérence ($ka=1{,}6$ N contre $\mu_smg\approx5{,}9$ N pour $\mu_s=0{,}1$).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Ingénierie**
>
> Amortisseurs, suspensions, ressorts d'horlogerie ; énergie stockée $\tfrac12kx^2$ dans un ressort de $k\approx10^4$ N/m comprimé de $5$ cm : $12{,}5$ J.
>
> **Physique des matériaux**
>
> Loi de Hooke et limite d'élasticité : au-delà, la déformation est plastique et l'énergie dissipée.


> [!warning]- 🪤 Écueils classiques
> **Signe du travail du ressort**
>
> De $A$ ($x=a>0$) vers $O$, la force est dirigée vers $-x$ et le déplacement aussi : $W_{A\to O}=+\tfrac12ka^2>0$. En s'éloignant de $O$, $W<0$ (le ressort freine).
>
> **Mettre $E_m=\tfrac12mv_A^2$ seulement**
>
> En $A$ il y a de l'énergie cinétique $\tfrac12mv_A^2$ **et** de l'énergie élastique $\tfrac12ka^2$. Oublier l'un des deux est l'erreur numéro un.
>
> **Unités : cm et cm/s**
>
> $v_A=4~\mathrm{cm/s}=0{,}04~\mathrm{m/s}$ ; $a=5~\mathrm{cm}=0{,}05$ m. Les convertir avant le calcul.
>
> **Frottement : $\mu$ trop grand**
>
> Avec $\mu=0{,}1$, $\mu mg\,a=0{,}29$ J $\gg E_m=0{,}045$ J : le terme sous la racine est négatif, **le cube n'atteint jamais $O$**. Interpréter, ne pas calculer une racine d'un nombre négatif.


> [!tip]- 🎙️ Conseils d'animation
> **Tracer le graphe $E_p(x)$ et $E_m$**
>
> Faire tracer la parabole $E_p=\tfrac12kx^2$ et la droite horizontale $E_m$ : les points d'intersection sont les rebroussements $\pm x_{\max}$ ; $E_c=E_m-E_p$ est l'écart vertical.
>
> **Adhérence au démarrage**
>
> Lorsque le cube est lâché sans vitesse, la force de rappel $ka$ doit dépasser l'adhérence maximale $\mu_smg$ pour qu'il bouge : $\mu_s<ka/(mg)=0{,}027$ ici.


> [!success]- 🏁 Bilan pédagogique
> **Résultats**
>
> $W_{A\to O}=\tfrac12ka^2$ ; $E_p=\tfrac12kx^2$ ; $E_m=\tfrac12mv_A^2+\tfrac12ka^2=44{,}8$ mJ ; $v_O=\sqrt{v_A^2+ka^2/m}=0{,}122$ m/s ; $x_{\max}=\sqrt{2E_m/k}=5{,}29$ cm ; avec frottement $v_O=\sqrt{v_A^2+ka^2/m-2\mu ga}$ (existe si $\mu<\mu_c\approx0{,}015$).


> [!question]- 🔭 Aller plus loin — CPGE : Oscillateur avec frottement solide : amplitudes successives
> Avec un frottement constant $f=\mu mg$, montrer que l'amplitude diminue de $\dfrac{2f}{k}$ à chaque demi-période (décroissance **linéaire**, et non exponentielle) et que le mouvement s'arrête quand $|x|<f/k$. Comparer au frottement fluide.


> [!question]- 🔭 Aller plus loin — Licence : Ressort non linéaire
> Pour une force $F=-kx-\beta x^3$, trouver $E_p$, la vitesse en $O$ et discuter la période (dépend de l'amplitude : oscillateur de Duffing).


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]]

