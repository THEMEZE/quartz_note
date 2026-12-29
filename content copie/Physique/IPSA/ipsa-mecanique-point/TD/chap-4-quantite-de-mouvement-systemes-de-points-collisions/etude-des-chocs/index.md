---
title: "Étude des chocs"
tags:
  - td
  - chap-4-quantite-de-mouvement-systemes-de-points-collisions
---

[[physique/IPSA/ipsa-mecanique-point/index|⬅ Mécanique du point — IPSA]]

> [!info] ℹ️ Chap. 4 — Quantité de mouvement, systèmes de points, collisions
> Séance 6


<a href="/pdfs/td6_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td6_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td6_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td6_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

> [!question]- 🪝 Accroche
> **Pourquoi un airbag sauve-t-il des vies ?**
>
> *Durée de l'introduction : 5 min*
>
> *Une voiture s'arrête contre un mur en $0{,}1$ s ; avec un airbag, la tête s'arrête en $0{,}2$ s. **La variation de quantité de mouvement est la même : pourquoi la force est-elle différente ?** Et que se passe-t-il quand deux voitures identiques se percutent de plein fouet à $50$ km/h chacune ?*
>
> **Idée clé : pendant un choc, $\vec p$ se conserve (pseudo-isolé) ; l'énergie cinétique, elle, est en général dissipée.** $\bar F=\Delta p/\Delta t$ : allonger la durée du choc réduit la force. L'énergie perdue vaut $\tfrac12\mu_rv_{\rm rel}^2(1-e^2)$.

> [!abstract]- 🧠 À savoir avant
> **Les lois de Newton et la quantité de mouvement**
>
> $\vec p=m\vec v$ ; $\dfrac{\mathrm d\vec p}{\mathrm dt}=\sum\vec F_{\rm ext}$ ; pour un système de points $\vec P=\sum m_i\vec v_i=M\vec v_G$.
>
> **Travail et énergie (TD5)**
>
> $E_c=\tfrac12mv^2$, théorème de l'énergie cinétique, $\Delta E_m=W_{\rm nc}$ ; utile pour la phase **avant et après le choc** (descente du pendule, glissement du bloc).
>
> **Projection des vecteurs**
>
> Composantes cartésiennes, angles remarquables ($30^\circ,45^\circ,60^\circ$), norme $\sqrt{v_x^2+v_y^2}$, angle $\arctan(v_y/v_x)$.
>
> **Système d'équations**
>
> Système $2\times2$ linéaire (substitution, combinaison) ; identité remarquable $a^2-b^2=(a-b)(a+b)$ ; développement limité $(1+\epsilon)^n\approx1+n\epsilon$.

> [!info]- 🎯 Ce que tu sauras faire
> **Savoir ce qui se conserve dans un choc**
>
> Savoir justifier la conservation de la quantité de mouvement (système pseudo-isolé), distinguer choc élastique ($E_c$ conservée), partiellement élastique et parfaitement mou, calculer l'énergie dissipée, utiliser un coefficient de restitution.
>
> **Résoudre une collision 1D ou 2D**
>
> Savoir écrire les relations de conservation, les projeter, résoudre en vitesses finales ; savoir traiter un choc entre deux billes, une voiture et un mur, un projectile et un pendule.
>
> **Enchaîner mouvement, choc, mouvement**
>
> Savoir découper un problème en phases : (1) avant le choc (énergie), (2) choc (quantité de mouvement), (3) après le choc (énergie ou Newton). Utiliser les bons outils à chaque phase.

> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Positionnement du TD**
>
> Après les théorèmes énergétiques (TD5), le TD6 introduit le **deuxième intégrale première** de la mécanique : la quantité de mouvement. Le message clé : **pendant un choc, la quantité de mouvement se conserve (pseudo-isolé), l'énergie cinétique ne se conserve que si le choc est élastique**. Le TD prépare le référentiel du centre de masse, le théorème du moment cinétique, la mécanique des systèmes de points et la physique nucléaire (modération des neutrons).
>
> **Trois parcours selon le temps disponible**
>
> **Parcours essentiel** (environ 2 h 30) : exercices 1, 2, 3 et 4.
>
> **Parcours renforcé** (environ $+1$ h) : exercice 5 (pendule balistique) et exercice 6 (balle rebondissante, coefficient de restitution).
>
> **Parcours approfondi** (CPGE/licence) : exercice 7 (modération des neutrons, empilement de billes) et variantes de l'exercice 1 dans le référentiel du centre de masse.
>
> **Compétences évaluables**
>
> **S'approprier** : repérer les phases (avant, choc, après). **Analyser** : choisir la bonne loi de conservation pour chaque phase. **Réaliser** : systèmes linéaires, projections, racines, développements limités. **Valider** : $\Delta E_c\le0$, cas limites ($m_1=m_2$, $m_1\gg m_2$, $e=0$, $e=1$), ordre de grandeur. **Communiquer** : schéma avant/après avec les angles et les vitesses.
>
> **Points de vigilance sur la gestion de séance**
>
> Les exercices 2 et 3 s'appuient sur une **figure** (angles de diffusion, orientation des vitesses) : vérifier qu'elle est distribuée. Dans l'exercice 4, la tension du fil n'est pas impulsive pendant le choc (fil vertical, choc horizontal) : point à discuter. L'exercice 5 est la version **mesure** du choc mou ; l'exercice 6 introduit $e$ ; le 7 est un problème de physique nucléaire.

> [!tip]- 📖 Rappel de cours
> **Quantité de mouvement et système pseudo-isolé**
>
> $\vec p=m\vec v$. Pour un système de points : $\vec P=\sum_im_i\vec v_i=M\vec v_G$ et $\dfrac{\mathrm d\vec P}{\mathrm dt}=\sum\vec F_{\rm ext}$. Si $\sum\vec F_{\rm ext}=\vec0$ (système isolé) ou si elles sont négligeables devant les forces impulsives (pseudo-isolé), $\vec P$ est conservée : $\vec P_{\rm avant}=\vec P_{\rm après}$. La conservation est **vectorielle** : une équation par composante.
>
> **Impulsion**
>
> $\vec J=\displaystyle\int_{t_1}^{t_2}\vec F\,\mathrm dt=\Delta\vec p$. Un choc de durée $\Delta t$ avec une force moyenne $\bar F$ : $\bar F\,\Delta t=\Delta p$. Réduire $\Delta t$ (mur rigide) augmente $\bar F$ ; allonger $\Delta t$ (airbag, zone de déformation) la réduit : lien avec la sécurité routière.
>
> **Classification des chocs**
>
> **Élastique** : $E_c$ conservée. **Parfaitement mou** : les corps restent liés après le choc, $\vec v_1'=\vec v_2'$, perte maximale. **Partiellement élastique** : intermédiaire. L'énergie perdue est transformée en déformation, chaleur, son. Toujours $\Delta E_c\le0$.
>
> **Coefficient de restitution**
>
> Choc frontal 1D : $e=-\dfrac{v_2'-v_1'}{v_2-v_1}$ (rapport des vitesses relatives après/avant), $0\le e\le1$ : $e=1$ élastique, $e=0$ parfaitement mou. Combiné avec la conservation de $p$ : $v_1'=\dfrac{(m_1-em_2)v_1+(1+e)m_2v_2}{m_1+m_2}$, $v_2'=\dfrac{(m_2-em_1)v_2+(1+e)m_1v_1}{m_1+m_2}$. Perte d'énergie : $\Delta E_c=-\tfrac12\mu_r(1-e^2)(v_1-v_2)^2$ avec $\mu_r=\dfrac{m_1m_2}{m_1+m_2}$.
>
> **Choc frontal élastique entre deux billes**
>
> $v_1'=\dfrac{(m_1-m_2)v_1+2m_2v_2}{m_1+m_2}$, $v_2'=\dfrac{(m_2-m_1)v_2+2m_1v_1}{m_1+m_2}$ ; la vitesse relative s'inverse : $v_2'-v_1'=-(v_2-v_1)$. Cas $m_2$ au repos : $v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1$, $v_2'=\dfrac{2m_1}{m_1+m_2}v_1$. Cas limites : $m_1=m_2$ échange des vitesses ; $m_1\gg m_2$ : $v_1'\approx v_1$, $v_2'\approx2v_1$ ; $m_1\ll m_2$ : $v_1'\approx-v_1$, $v_2'\approx0$ (rebond sur un mur).
>
> **Référentiel du centre de masse**
>
> $\vec v_G=\dfrac{m_1\vec v_1+m_2\vec v_2}{m_1+m_2}$ ; dans $\mathcal R^*$ (de vitesse $\vec v_G$), la quantité de mouvement totale est nulle : $\vec p_1^*=-\vec p_2^*$. Pour un choc élastique, les vitesses **pivotent** sans changer de norme (en 1D : inversion de signe). Énergie cinétique relative : $E_c^*=\tfrac12\mu_rv_{\rm rel}^2$, la seule énergie qui peut être dissipée ; $\tfrac12(m_1+m_2)v_G^2$ est conservée dans tous les cas.
>
> **Choc dans le plan : conservation vectorielle**
>
> Deux équations scalaires (projections sur $Ox$ et $Oy$) pour quatre inconnues (deux normes et deux angles de diffusion) : il faut **deux** données (un angle, un coefficient de restitution, la conservation de $E_c$). Deux billes identiques, choc élastique, l'une au repos : les vitesses finales sont **perpendiculaires** ($\theta_1+\theta_2=90^\circ$) ; si $\theta_1+\theta_2<90^\circ$ le choc est inélastique (cas de l'exercice 2).
>
> **Choc parfaitement mou**
>
> $\vec V=\dfrac{m_1\vec v_1+m_2\vec v_2}{m_1+m_2}=\vec v_G$ ; énergie perdue $\Delta E_c=-\tfrac12\mu_rv_{\rm rel}^2$ avec $v_{\rm rel}=\|\vec v_1-\vec v_2\|$ : **elle ne dépend que de la vitesse relative**. Exemple : deux voitures identiques (masse $m$) qui se percutent de plein fouet à la vitesse $v$ chacune : $v_{\rm rel}=2v$, $\mu_r=m/2$, énergie dissipée $mv^2$ au total, soit $\tfrac12mv^2$ par voiture : **chaque voiture subit la même dissipation que contre un mur rigide à $v$** (et non à $2v$).
>
> **Les trois phases : avant, choc, après**
>
> Pendule balistique, boule qui frappe un bloc : (1) **avant** : énergie mécanique (chute sans frottement), (2) **choc** : quantité de mouvement (et énergie si élastique), (3) **après** : énergie ou Newton (remontée, frottement). Ne jamais appliquer la conservation de $E_m$ à travers le choc sauf choc élastique, ni la conservation de $p$ à travers la phase de glissement (frottement extérieur non négligeable).

> [!note]- 🧮 Outils mathématiques
> **Résolution d'un système linéaire $2\times2$**
>
> Deux équations de conservation (projections) $\to$ deux inconnues ; élimination par combinaison linéaire.
>
> **Identité remarquable**
>
> $a^2-b^2=(a-b)(a+b)$ : transforme la conservation de $E_c$ ($m_1(v_1^2-v_1'^2)=m_2(v_2'^2-v_2^2)$) en $v_1+v_1'=v_2+v_2'$ après division par l'équation de $p$.
>
> **Développement limité**
>
> $(1+\epsilon)^n\approx1+n\epsilon$, $\dfrac1{1+\epsilon}\approx1-\epsilon$, $\sqrt{1+\epsilon}\approx1+\tfrac\epsilon2$ pour $|\epsilon|\ll1$.
>
> **Suite géométrique**
>
> $\displaystyle\sum_{n=0}^\infty q^n=\dfrac1{1-q}$ pour $|q|<1$ (rebonds successifs, exercice 6).
>
> **Trigonométrie**
>
> $\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta$ ; $\cos30^\circ=\tfrac{\sqrt3}2$, $\sin45^\circ=\tfrac{\sqrt2}2$.


## Exercices

- [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex1-choc-frontal-elastique|Exercice 1 — Choc frontal élastique]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex2-choc-dans-le-plan-et-perte-d-energie|Exercice 2 — Choc dans le plan et perte d'énergie]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex3-choc-parfaitement-mou-entre-deux-voitures|Exercice 3 — Choc parfaitement mou entre deux voitures]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex5-pendule-balistique|Exercice 5 — (*) Pendule balistique]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex6-balle-rebondissante-et-coefficient-de-restitution|Exercice 6 — (*) Balle rebondissante et coefficient de restitution]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex7-moderation-des-neutrons-et-chaine-de-billes|Exercice 7 — (*) Modération des neutrons et chaîne de billes]]

> [!note]- 🔗 Liens avec d'autres disciplines
> **Sécurité routière et biomécanique**
>
> Zones de déformation, airbags, ceintures : allonger $\Delta t$ pour réduire la force $\bar F=\Delta p/\Delta t$ ; énergie dissipée dans la déformation de la carrosserie.
>
> **Physique nucléaire**
>
> Modération des neutrons dans un réacteur (eau, graphite) par chocs élastiques successifs avec des noyaux légers (exercice 7).
>
> **Sport**
>
> Tennis, golf, billard, pétanque : coefficient de restitution de la balle, transfert d'énergie entre raquette et balle.
>
> **Astrophysique**
>
> Assistance gravitationnelle : « choc élastique » entre une sonde et une planète dans le référentiel du Soleil ; gain de vitesse jusqu'à $2V_{\rm planète}$.
>
> **Thermodynamique**
>
> Théorie cinétique des gaz : pression comme conséquence des chocs élastiques des molécules sur les parois.

> [!warning]- 🪤 Écueils classiques
> **Conserver l'énergie cinétique dans un choc mou**
>
> Dans un choc parfaitement mou, $E_c$ est perdue (déformation, chaleur). Seule la quantité de mouvement se conserve. C'est le piège principal de l'exercice 3 (voitures) et de l'exercice 5 (pendule balistique).
>
> **Oublier le caractère vectoriel de $\vec p$**
>
> Dans le choc à $90^\circ$, on ne peut pas additionner les normes : $V\ne\dfrac{m_1v_1+m_2v_2}{m_1+m_2}$. Il faut projeter : $V_x=\dfrac{m_1v_1}{m_1+m_2}$, $V_y=\dfrac{m_2v_2}{m_1+m_2}$.
>
> **Se tromper de signe des vitesses**
>
> Les composantes sont **algébriques** : $v_2<0$ si la bille 2 va vers la gauche. Pour un mur ($m_2\to\infty$), $v_1'=-v_1$ : changement de signe, pas de vitesse nulle.
>
> **Utiliser $\epsilon=m_2/m_1$ sans vérifier $\epsilon\ll1$**
>
> L'approximation $(1+\epsilon)^n\approx1+n\epsilon$ n'est valable que pour $|\epsilon|\ll1$. Dans la correction, il faut bien écrire que $m_2/m_1\ll1$ (et non $m_1\gg m_2$ mal écrit).
>
> **Appliquer la conservation de $p$ pendant le glissement**
>
> Pendant que le bloc glisse sur un plan rugueux, la force de frottement est extérieure et non négligeable : $p$ n'est plus conservée. Utiliser le théorème de l'énergie cinétique.
>
> **Confondre énergie perdue et énergie restante**
>
> Dans l'exercice 3 : énergie cinétique perdue $\approx80$ kJ (55 \% de l'énergie initiale), pas $64$ kJ (c'est l'énergie restante).
>
> **Tension du fil impulsive ?**
>
> Pendant le choc d'un pendule vertical, la tension est verticale et le choc horizontal : la composante horizontale de $p$ se conserve. Si le choc avait une composante verticale, la tension du fil interviendrait (impulsion).

> [!tip]- 🎙️ Conseils d'animation
> **Expérience : pendule de Newton**
>
> Montrer le pendule de Newton : $m_1=m_2$, choc élastique, échange de vitesse ; lever deux billes et en observer deux se détacher (conservation de $p$ ET de $E_c$ simultanément : une seule solution). Demander pourquoi une seule bille ne repart pas à vitesse double.
>
> **Billes sur coussin d'air et vidéo**
>
> Filmer un choc sur table à coussin d'air ou sur un plan lisse (Tracker), mesurer $e$ et comparer l'énergie avant/après. Les étudiants constatent une perte de quelques \%.
>
> **Prédire avant de calculer**
>
> Exercice 3 : « de quel côté part l'ensemble ? À quelle vitesse ? Quelle fraction de l'énergie est perdue ? » Faire voter. Exercice 5 : « quelle fraction de l'énergie de la balle passe en chaleur ? » (99,5 \%).
>
> **Expérience : balle de tennis sur ballon de basket**
>
> Lâcher ensemble une balle de tennis posée sur un ballon de basket : la balle repart à une hauteur environ $9$ fois supérieure (exercice 7, dernière question).
>
> **Gestion de l'hétérogénéité**
>
> Les étudiants rapides abordent les exercices 5, 6, 7. Les autres consolident les trois phases sur les exercices 1 à 4. Réserver cinq minutes pour « quels théorèmes à quelle phase ? ».

> [!success]- 🏁 Bilan pédagogique
> **Ce qu'il faut savoir faire à la fin du TD**
>
> Justifier la conservation de $\vec p$ dans un choc ; écrire les relations pour un choc élastique ou mou ; résoudre un choc 1D (formules, cas limites) et 2D (projections) ; calculer l'énergie perdue ; enchaîner énergie, choc et énergie pour un pendule ou un bloc ; utiliser le coefficient de restitution.
>
> **Résultats marquants du TD**
>
> Choc élastique ($m_2$ au repos) : $v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1$, $v_2'=\dfrac{2m_1}{m_1+m_2}v_1$ ; choc 2D ($30^\circ/45^\circ$) : $v_A'=\dfrac{2v_A}{1+\sqrt3}=2{,}93$ m/s, $v_B'=\dfrac{\sqrt2v_A}{1+\sqrt3}=2{,}07$ m/s, $80{,}4$ \% de l'énergie conservée ; voitures à $90^\circ$ : $V=9{,}61$ m/s, $42^\circ$ de $Ox$, perte de $55$ \% ; pendule+bloc : $v=\sqrt{2gR}$, $v'=-\tfrac12v$, $w'=\tfrac12v$, $h=R/4$, $d=R/(4\mu_c)=4{,}5$ m ; pendule balistique : $v=\dfrac{m+M}m\sqrt{2gL(1-\cos\theta)}$ ; rebonds : $h_n=e^{2n}h_0$, $t_{\rm tot}=t_0\dfrac{1+e}{1-e}$ ; neutrons : $n=\ln(E_0/E_f)/\xi$.
>
> **Ce qui sera réutilisé dans la suite**
>
> Le référentiel du centre de masse et la masse réduite reviennent pour le problème à deux corps (forces centrales, Kepler). La conservation de $p$ s'étend au moment cinétique $\vec L$ (TD suivants). Le coefficient de restitution et les pertes d'énergie annoncent la thermodynamique (dissipation, irréversibilité).

> [!question]- 🔭 Aller plus loin — CPGE : Choc dans le référentiel du centre de masse
> Refaire l'exercice 1 dans $\mathcal R^*$ : montrer que $v_1^{*\prime}=-v_1^*$ et $v_2^{*\prime}=-v_2^*$ (inversion de signe, en 1D), puis revenir à $\mathcal R$ pour retrouver $v_1',v_2'$. Comparer à la méthode algébrique : laquelle est la plus rapide ?

> [!question]- 🔭 Aller plus loin — CPGE : Choc élastique 2D de deux billes identiques
> Démontrer que les angles de diffusion vérifient $\theta_1+\theta_2=90^\circ$ et exprimer $v_1'=v\cos\theta_1$, $v_2'=v\sin\theta_1$ (billard). Que devient ce résultat si les masses sont différentes ?

> [!question]- 🔭 Aller plus loin — Licence : Section efficace de diffusion
> Pour la diffusion élastique d'une sphère dure sur une sphère fixe, de distance de contact $\mathcal R$ (somme des deux rayons), montrer que le paramètre d'impact $b$ et l'angle de déviation $\chi$ sont liés par $b=\mathcal R\cos(\chi/2)$, que la section efficace différentielle vaut $\dfrac{\mathrm d\sigma}{\mathrm d\Omega}=\dfrac{\mathcal R^2}4$ (isotrope) et que la section efficace totale vaut $\pi\mathcal R^2$.

> [!question]- 🔭 Aller plus loin — Master : Collisions relativistes
> Pour des particules relativistes, $\vec p=\gamma m\vec v$ et $E=\gamma mc^2$ ; la conservation du quadrivecteur énergie-impulsion remplace les deux lois. Montrer que dans un choc élastique de deux particules identiques (une au repos), l'angle entre les trajectoires est inférieur à $90^\circ$ (contrairement au cas non relativiste).

