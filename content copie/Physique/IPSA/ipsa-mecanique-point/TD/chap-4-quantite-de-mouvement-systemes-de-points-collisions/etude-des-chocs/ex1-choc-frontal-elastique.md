---
title: "Exercice 1 — Choc frontal élastique"
tags:
  - td
  - chap-4-quantite-de-mouvement-systemes-de-points-collisions
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/index|⬅ Retour]] · <a href="/pdfs/td6_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td6_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td6_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td6_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Choc frontal élastique

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Cours actif / Application fondamentale*

Collision frontale **élastique** entre deux billes de masses $m_1$ et $m_2$, assimilées à deux points matériels. Toutes les vitesses sont colinéaires, suivant un axe $(Ox)$ ; on note $v_1,v_2$ les composantes algébriques avant le choc et $v_1',v_2'$ après le choc. Les frottements sont négligés.

> [!question]- 🪝 Accroche
> **Pourquoi une boule de pétanque en plein dans la cible reste-t-elle sur place ?**
>
> *Durée de l'introduction : 3 min*
>
> *Au billard ou à la pétanque, une boule qui en frappe une autre **de plein fouet**, de même masse, s'arrête net. Que se passe-t-il si la boule frappée est beaucoup plus lourde ? beaucoup plus légère ?*
>
> **Idée clé : deux lois de conservation ($p$ et $E_c$) pour deux inconnues.** Le calcul donne $v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1$ : nul si $m_1=m_2$, négatif (rebond) si $m_1<m_2$.


> [!abstract]- 🧠 À savoir avant
> **Système pseudo-isolé**
>
> Pendant le choc (durée très brève), les forces extérieures (poids, réaction) sont négligeables devant les forces d'interaction impulsives : $\vec p_{\rm tot}=\text{cte}$.
>
> **Choc élastique**
>
> $E_c$ totale conservée : $\tfrac12m_1v_1^2+\tfrac12m_2v_2^2=\tfrac12m_1v_1'^2+\tfrac12m_2v_2'^2$.
>
> **Identité remarquable**
>
> $a^2-b^2=(a-b)(a+b)$.


> [!info]- 🎯 Ce que tu sauras faire
> **Établir les vitesses après un choc élastique frontal**
>
> Savoir écrire les deux lois de conservation, les combiner (identité remarquable) pour obtenir $v_1+v_1'=v_2+v_2'$, résoudre le système et discuter les cas limites ($m_1=m_2$, $m_1\gg m_2$, $m_1\ll m_2$).


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Le résultat de référence**
>
> Établir et retenir $v_1'=\dfrac{(m_1-m_2)v_1+2m_2v_2}{m_1+m_2}$, $v_2'=\dfrac{(m_2-m_1)v_2+2m_1v_1}{m_1+m_2}$. La **astuce clé** : diviser l'équation de $E_c$ par celle de $p$ pour obtenir **une équation linéaire** $v_1+v_1'=v_2+v_2'$ (conservation de la vitesse relative au signe près). Les cas limites ont chacun un nom : « pétanque » ($m_1=m_2$), « service au tennis » ($m_1\gg m_2$), « rebond sur un mur » ($m_1\ll m_2$). Dans l'énoncé du poly, il faut lire $m_2/m_1\ll1$ pour l'approximation de la question (f) (la correction signale cette coquille).


> [!tip]- 📖 Rappel de cours
> **Résultats généraux**
>
> $v_1'=\dfrac{(m_1-m_2)v_1+2m_2v_2}{m_1+m_2}$ ; $v_2'=\dfrac{(m_2-m_1)v_2+2m_1v_1}{m_1+m_2}$ ; $v_2'-v_1'=-(v_2-v_1)$.
>
> **Transfert d'énergie**
>
> Avec $m_2$ au repos, la fraction d'énergie transférée à la bille 2 est $\dfrac{\Delta E_{c,2}}{E_{c,1}}=\dfrac{4m_1m_2}{(m_1+m_2)^2}\le1$, maximale pour $m_1=m_2$.


> [!note]- 🧮 Outils mathématiques
> **Identité remarquable et simplification**
>
> $m_1(v_1-v_1')(v_1+v_1')=m_2(v_2'-v_2)(v_2'+v_2)$ divisé par $m_1(v_1-v_1')=m_2(v_2'-v_2)$.
>
> **Développement limité**
>
> Pour $\epsilon\ll1$ : $\dfrac1{1+\epsilon}\approx1-\epsilon$ ; $\dfrac{1-\epsilon}{1+\epsilon}\approx1-2\epsilon$.


**q1.** - [(a)] Faire un schéma représentant les vitesses avant et après le choc.
- [(b)] Citer les grandeurs conservées lors de ce choc et écrire les relations qui en découlent.
- [(c)] En déduire les composantes algébriques $v_1'$ et $v_2'$ en fonction de $v_1$, $v_2$, $m_1$, $m_2$.

> [!tip]- 💡 Coup de pouce
> Deux lois de conservation : $p$ et $E_c$. Écrire $m_1(v_1-v_1')=m_2(v_2'-v_2)$ et $m_1(v_1^2-v_1'^2)=m_2(v_2'^2-v_2^2)$, puis diviser membre à membre.


> [!success]- ✅ Correction
> $m_1v_1+m_2v_2=m_1v_1'+m_2v_2'$ ; $\tfrac12m_1v_1^2+\tfrac12m_2v_2^2=\tfrac12m_1v_1'^2+\tfrac12m_2v_2'^2$ ; $v_1+v_1'=v_2+v_2'$ ; $v_1'=\dfrac{(m_1-m_2)v_1+2m_2v_2}{m_1+m_2}$, $v_2'=\dfrac{(m_2-m_1)v_2+2m_1v_1}{m_1+m_2}$.


> [!example]- 📝 Solution détaillée
> **(a) Schéma**
>
> Avant : $\vec v_1=v_1\,\vec u_x$ et $\vec v_2=v_2\,\vec u_x$ avec $v_1>v_2$ (la bille 1, derrière, rattrape la bille 2, ou bien les billes vont à la rencontre l'une de l'autre avec $v_1>0>v_2$). Après : $\vec v_1'=v_1'\,\vec u_x$, $\vec v_2'=v_2'\,\vec u_x$ avec $v_2'>v_1'$ (elles s'éloignent).
>
> **(b) Grandeurs conservées**
>
> Le système $\{1,2\}$ est pseudo-isolé pendant le choc : **quantité de mouvement conservée**. Le choc est élastique : **énergie cinétique conservée** (les forces d'interaction conservatives ne dissipent pas d'énergie).
> $$m_1v_1+m_2v_2=m_1v_1'+m_2v_2'\quad(\text{i}),\qquad\tfrac12m_1v_1^2+\tfrac12m_2v_2^2=\tfrac12m_1v_1'^2+\tfrac12m_2v_2'^2\quad(\text{ii}).$$
>
> **(c) Résolution**
>
> (i) $\Leftrightarrow m_1(v_1-v_1')=m_2(v_2'-v_2)$ (i'). (ii) $\Leftrightarrow m_1(v_1^2-v_1'^2)=m_2(v_2'^2-v_2^2)$, soit avec $a^2-b^2=(a-b)(a+b)$ :
> $$m_1(v_1-v_1')(v_1+v_1')=m_2(v_2'-v_2)(v_2'+v_2).$$
> On divise par (i') (cas où le choc a lieu, $v_1\ne v_1'$) :
> $$v_1+v_1'=v_2+v_2'\quad(\text{ii}')\ :\ \text{la vitesse relative s'inverse}.$$
> Système linéaire (i') et (ii') : de (ii') $v_1'=v_2+v_2'-v_1$, qu'on reporte dans (i') : $m_1(2v_1-v_2-v_2')=m_2(v_2'-v_2)$, d'où
> $$\boxed{v_2'=\frac{(m_2-m_1)v_2+2m_1v_1}{m_1+m_2}},\qquad\boxed{v_1'=\frac{(m_1-m_2)v_1+2m_2v_2}{m_1+m_2}}.$$
> Vérification : $m_1=m_2$ donne un échange $v_1'=v_2$, $v_2'=v_1$ $\surd$ ; $v_2=0$, $m_2\to\infty$ donne $v_1'=-v_1$ $\surd$.


**q2.** On suppose désormais que la masse $m_2$ est **immobile** avant le choc ($v_2=0$).


- [(d)] Donner $v_1'$ et $v_2'$.
- [(e)] Que se passe-t-il si $m_1=m_2$ ?
- [(f)] Que deviennent $v_1'$ et $v_2'$ si $m_1\gg m_2$ ? Interpréter. On pourra poser $\epsilon=m_2/m_1\ll1$ et utiliser $(1+\epsilon)^n\approx1+n\epsilon$.
- [(g)] Inversement, si $m_1\ll m_2$ ? Interpréter.
- [(h)] Calculer la fraction de l'énergie cinétique transférée à la bille 2. Pour quelle valeur du rapport $m_1/m_2$ est-elle maximale ? Application à $m_1/m_2=10$ et $m_1/m_2=\tfrac1{10}$.

> [!tip]- 💡 Coup de pouce
> (d) Poser $v_2=0$ dans (c). (f) Mettre $m_1$ en facteur au numérateur et au dénominateur. (h) $\dfrac12m_2v_2'^2/\big(\dfrac12m_1v_1^2\big)$.


> [!success]- ✅ Correction
> (d) $v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1$, $v_2'=\dfrac{2m_1}{m_1+m_2}v_1$ ; (e) $v_1'=0$, $v_2'=v_1$ ; (f) $v_1'\approx v_1$, $v_2'\approx2v_1$ ; (g) $v_1'\approx-v_1$, $v_2'\approx0$ ; (h) $\dfrac{4m_1m_2}{(m_1+m_2)^2}$, maximale ($=1$) pour $m_1=m_2$ ; $0{,}33$ pour $m_1/m_2=10$ ou $\tfrac1{10}$.


> [!example]- 📝 Solution détaillée
> **(d) Cible au repos**
>
> $$\boxed{v_1'=\frac{m_1-m_2}{m_1+m_2}\,v_1},\qquad\boxed{v_2'=\frac{2m_1}{m_1+m_2}\,v_1}.$$
> Vérification de $p$ : $m_1v_1'+m_2v_2'=\dfrac{m_1(m_1-m_2)+2m_1m_2}{m_1+m_2}v_1=m_1v_1$ $\surd$.
>
> **(e) Masses égales**
>
> $m_1=m_2$ : $\boxed{v_1'=0,\ v_2'=v_1}$. Il y a **transfert total de la vitesse** (et de l'énergie) : c'est le « carreau » à la pétanque et le pendule de Newton.
>
> **(f) Bille incidente très lourde**
>
> Avec $\epsilon=m_2/m_1\ll1$ :
> $$v_1'=\frac{1-\epsilon}{1+\epsilon}v_1\approx(1-\epsilon)(1-\epsilon)v_1\approx(1-2\epsilon)v_1\approx v_1,\qquad v_2'=\frac2{1+\epsilon}v_1\approx2(1-\epsilon)v_1\approx2v_1.$$
> La bille lourde est **à peine ralentie** ; la bille légère est éjectée à **vitesse double** : c'est le service au tennis (raquette lourde, balle légère). Interprétation en vitesse relative : la vitesse relative $v_1-0$ est inversée, $v_2'-v_1'=v_1$, donc la bille légère part à $v_1+v_1=2v_1$.
>
> **(g) Bille incidente très légère**
>
> Avec $\epsilon=m_1/m_2\ll1$ : $v_1'=\dfrac{\epsilon-1}{\epsilon+1}v_1\approx-(1-2\epsilon)v_1\approx\boxed{-v_1}$ et $v_2'=\dfrac{2\epsilon}{1+\epsilon}v_1\approx\boxed{2\epsilon v_1\to0}$. La bille **rebondit** avec la vitesse opposée ; la cible lourde reste quasi immobile (balle sur un mur ; la quantité de mouvement transmise $2m_1v_1$ est petite devant $m_2$).
>
> **(h) Fraction d'énergie transférée**
>
> $$\frac{\Delta E_{c,2}}{E_{c,1}}=\frac{\tfrac12m_2v_2'^2}{\tfrac12m_1v_1^2}=\frac{m_2}{m_1}\cdot\frac{4m_1^2}{(m_1+m_2)^2}=\boxed{\frac{4m_1m_2}{(m_1+m_2)^2}}.$$
> Avec $r=m_1/m_2$ : $\dfrac{4r}{(1+r)^2}\le1$ (car $(1-r)^2\ge0$), égal à $1$ pour $r=1$ : **transfert maximal à masses égales**. Pour $r=10$ ou $\tfrac1{10}$ : $\dfrac{40}{121}=0{,}33$ (symétrique $r\leftrightarrow1/r$). Conclusion : un modérateur efficace doit avoir une masse proche de celle de la particule à ralentir (exercice 7).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Sport**
>
> Tennis (raquette lourde, balle légère : $v_{\rm balle}\approx2v_{\rm raquette}$), golf, pétanque (échange de vitesse), billard.
>
> **Physique des gaz**
>
> Collisions élastiques entre molécules : équilibre thermique, distribution de Maxwell, libre parcours moyen.


> [!warning]- 🪤 Écueils classiques
> **Résoudre sans l'astuce : calcul quadratique**
>
> Résoudre le système $p+E_c$ directement conduit à une équation du second degré avec la solution triviale $v_1'=v_1$ (pas de choc). L'identité remarquable évite ce piège.
>
> **Signes des vitesses**
>
> Les composantes sont **algébriques** : si les billes se rapprochent l'une de l'autre, $v_1>0$ et $v_2<0$ (axe orienté vers la droite).
>
> **Confondre « $m_1\gg m_2$ » avec « $m_2/m_1\gg1$ »**
>
> Poser $\epsilon=m_2/m_1$ pour $m_1\gg m_2$, et $\epsilon=m_1/m_2$ pour $m_1\ll m_2$ : le petit paramètre est toujours le rapport masse légère / masse lourde.
>
> **Bille légère qui rebondit « sans perdre de vitesse »**
>
> Pour $m_1\ll m_2$, $v_1'\approx-v_1$ : la vitesse est inversée en norme conservée, mais l'impulsion transmise au mur vaut $2m_1v_1\ne0$.


> [!tip]- 🎙️ Conseils d'animation
> **Pendule de Newton**
>
> Deux billes lancées contre trois : pourquoi deux billes repartent plutôt qu'une bille à vitesse double ? (Il faut **à la fois** $p$ et $E_c$ conservées.)
>
> **Prédire avant de calculer**
>
> Une balle de ping-pong frappe une boule de bowling immobile : que fait-elle ? Une boule de bowling frappe une balle de ping-pong immobile ?


> [!success]- 🏁 Bilan pédagogique
> **Résultats**
>
> $m_2$ au repos : $v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1$, $v_2'=\dfrac{2m_1}{m_1+m_2}v_1$. $m_1=m_2$ : $v_1'=0$, $v_2'=v_1$. $m_1\gg m_2$ : $v_1'\approx v_1$, $v_2'\approx2v_1$. $m_1\ll m_2$ : $v_1'\approx-v_1$, $v_2'\approx0$.


> [!question]- 🔭 Aller plus loin — CPGE : Dans le référentiel du centre de masse
> Calculer $v_G=\dfrac{m_1v_1+m_2v_2}{m_1+m_2}$, les vitesses $v_i^*=v_i-v_G$ avant le choc ; montrer qu'après le choc $v_i^{*\prime}=-v_i^*$ (inversion). Retrouver $v_1'=2v_G-v_1$ et $v_2'=2v_G-v_2$ : méthode la plus rapide.


> [!question]- 🔭 Aller plus loin — Licence : Chocs successifs et transfert maximal
> Montrer que la fraction de l'énergie transmise vaut $\dfrac{4m_1m_2}{(m_1+m_2)^2}$ et qu'elle est maximale pour $m_1=m_2$. Application : pourquoi un neutron est-il le mieux ralenti par un noyau d'hydrogène (exercice 7) ?


> [!question]- 🔭 Aller plus loin — Master : Choc élastique non frontal
> Pour des billes de masses quelconques avec la bille 2 au repos, montrer que l'angle de diffusion maximal de la bille 1 vaut $\arcsin(m_2/m_1)$ si $m_2<m_1$ ; pas de limite si $m_1\le m_2$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex7-moderation-des-neutrons-et-chaine-de-billes|Exercice 7 — (*) Modération des neutrons et chaîne de billes]]

