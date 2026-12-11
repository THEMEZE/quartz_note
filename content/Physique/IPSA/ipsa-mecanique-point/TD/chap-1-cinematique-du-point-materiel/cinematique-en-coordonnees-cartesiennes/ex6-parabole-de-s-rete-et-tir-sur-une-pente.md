---
title: "Exercice 6 — Parabole de sûreté et tir sur une pente"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 6. Parabole de sûreté et tir sur une pente *(facultatif)*

*Difficulté ●●●●○ · ⏱ 50 min · Type : Approfondissement / Exercice non guidé*

Un pompier dispose d'une lance dont le jet sort, au niveau du sol, avec une vitesse de norme fixée $v_0=20~\mathrm{m\,s^{-1}}$ ; il peut
seulement choisir l'angle de tir $\alpha$ du jet avec l'horizontale. On néglige les frottements de l'air et on assimile une particule d'eau à un point matériel en chute libre dans le champ de pesanteur $g=9{,}81~\mathrm{m\,s^{-2}}$.
On choisit un repère $Oxz$ (le mouvement est plan), l'origine $O$ à la sortie de la lance, $Oz$ vertical ascendant. Les équations horaires sont celles de l'exercice « balle de golf » :
$$x(t)=v_0\cos\alpha\;t,\qquad z(t)=-\tfrac12\,g\,t^2+v_0\sin\alpha\;t,$$
d'où l'équation de la trajectoire
$$z(x)=x\tan\alpha-\frac{g\,x^2}{2v_0^2}\,\big(1+\tan^2\alpha\big).$$
Dans tout l'exercice, $v_0$ est fixé et **c'est $\alpha$ qui est l'inconnue**.

> [!question]- 🪝 Accroche
> **Peut-on atteindre cette fenêtre ? Avec quel angle ? Et où est la limite ?**
>
> *Durée de l'introduction : 5 min, avant de lire l'énoncé*
>
> *Un pompier tient une lance dont le jet sort toujours à 20 m/s. Une fenêtre est à 25 m de distance horizontale et à 10 m de hauteur. **Combien d'angles de tir** permettent de l'atteindre ? Et si la fenêtre était à 14 m de hauteur ? Existe-t-il une courbe au-delà de laquelle **aucun** angle ne convient ?*
>
> **Idée clé : retourner le problème.** On connaît le point cible et on cherche l'angle. L'équation de trajectoire est un polynôme du second degré en $u=\tan\alpha$ :
> $$\frac{g x^2}{2v_0^2}\,u^2-x\,u+\Big(z+\frac{g x^2}{2v_0^2}\Big)=0 .$$
> Le **signe du discriminant** dit combien d'angles conviennent (0, 1 ou 2) ; la **frontière** $\Delta=0$ est la parabole de sûreté.


> [!abstract]- 🧠 À savoir avant
> **Équation de trajectoire d'un projectile**
>
> En éliminant le temps entre $x(t)$ et $z(t)$ et en utilisant $\dfrac1{\cos^2\alpha}=1+\tan^2\alpha$, on obtient
> $$z(x)=x\tan\alpha-\frac{g\,x^2}{2v_0^2}\,(1+\tan^2\alpha).$$
> Pour un point $(x,z)$ fixé, cette relation est une équation **d'inconnue $\tan\alpha$**.
>
> **Équation du second degré et signe du discriminant**
>
> $A u^2+B u+C=0$ avec $A\ne0$ a deux solutions réelles si $\Delta=B^2-4AC>0$, une solution double si $\Delta=0$, aucune si $\Delta<0$.


> [!info]- 🎯 Ce que tu sauras faire
> **Changer de point de vue : de la trajectoire à l'ensemble des points atteignables**
>
> Savoir retourner l'équation de trajectoire pour en faire une équation en $\tan\alpha$, interpréter son discriminant comme une **condition d'atteignabilité**, identifier la **parabole de sûreté** comme frontière de la zone accessible, et transposer la méthode au tir sur une pente.


> [!tip]- 📖 Rappel de cours
> **Résultats génériques à connaître**
>
> Pour une vitesse initiale $v_0$ fixée depuis le sol : portée maximale $\dfrac{v_0^2}{g}$ (pour $\alpha=45^\circ$), hauteur maximale $\dfrac{v_0^2}{2g}$ (pour $\alpha=90^\circ$). L'ensemble des points atteignables est la région du plan délimitée par la **parabole de sûreté**
> $$z_s(x)=\frac{v_0^2}{2g}-\frac{g\,x^2}{2v_0^2}.$$
> À l'extérieur de cette parabole, aucun tir (quel que soit $\alpha$) n'atteint le point ; à l'intérieur, il existe deux angles ; sur la parabole, un seul.


> [!note]- 🧮 Outils mathématiques
> **Changement d'inconnue $u=\tan\alpha$**
>
> Identité $\dfrac1{\cos^2\alpha}=1+\tan^2\alpha$ : elle élimine $\cos\alpha$ au profit de $\tan\alpha$, seule inconnue. On revient à l'angle par $\alpha=\arctan(u)$ (valable pour $\alpha\in]-\pi/2,\pi/2[$, ce qui couvre tous les tirs vers l'avant).
>
> **Discriminant d'un trinôme**
>
> $Au^2+Bu+C$ avec $A>0$ : $\Delta=B^2-4AC$. Ici $\Delta=x^2-4\dfrac{gx^2}{2v_0^2}\Big(z+\dfrac{gx^2}{2v_0^2}\Big)$. Le signe de $\Delta$ se lit directement sur $z$ : $\Delta\ge0\iff z\le z_s(x)$.
>
> **Sinus d'une différence et linéarisation**
>
> $\sin(a-b)=\sin a\cos b-\cos a\sin b$ et $2\cos a\sin b=\sin(a+b)-\sin(a-b)$. Pour la pente : $2\cos\alpha\sin(\alpha-\beta)=\sin(2\alpha-\beta)-\sin\beta$, dont le maximum est atteint quand $2\alpha-\beta=\pi/2$.
>
> **Pente d'une courbe et tangence**
>
> Deux courbes sont tangentes en un point si elles se coupent et ont la même dérivée $\mathrm dz/\mathrm dx$ en ce point. Pour la trajectoire : $\dfrac{\mathrm dz}{\mathrm dx}=\tan\alpha-\dfrac{g x}{v_0^2}(1+\tan^2\alpha)$.
>
> **Bissectrice de deux directions**
>
> La bissectrice de deux directions faisant les angles $\theta_1$ et $\theta_2$ avec l'horizontale a pour angle $\dfrac{\theta_1+\theta_2}2$. Pour la pente et la verticale : $\dfrac{\beta+\pi/2}2=\dfrac\pi4+\dfrac\beta2$.


**q1.** - [(a)] Montrer que, pour atteindre le point $(x,z)$, l'angle de tir doit vérifier une équation du second degré dont l'inconnue est $u=\tan\alpha$.
- [(b)] À quelle condition sur $z$ (à $x$ fixé) cette équation a-t-elle des solutions réelles ? En déduire l'expression de la parabole de sûreté $z_s(x)$.
- [(c)] Une fenêtre est située à $x=25$ m et $z=10$ m. Peut-on l'atteindre ? Calculer les angles de tir possibles et les durées de vol correspondantes. Comparer les vitesses d'arrivée.

> [!tip]- 💡 Coup de pouce
> Pour (a), partez de $z=x\tan\alpha-\dfrac{g x^2}{2v_0^2}(1+\tan^2\alpha)$ et regroupez les termes en puissances de $u$. Pour (b), calculez $\Delta=B^2-4AC$ et résolvez $\Delta\ge0$ en $z$. Pour la vitesse d'arrivée, pensez à la conservation de l'énergie mécanique.


**q2.** - [(d)] Déterminer les points d'intersection de la parabole de sûreté avec le sol et avec l'axe $Oz$, et leur signification physique.
- [(e)] Pour un point $P(x,z_s(x))$ de la parabole de sûreté, déterminer l'unique angle de tir. Vérifier que la trajectoire correspondante est **tangente** à la parabole de sûreté en $P$.

> [!tip]- 💡 Coup de pouce
> Pour (e), à $\Delta=0$ la racine double est $u=-B/(2A)$. Pour la tangence, comparez la pente $\mathrm dz/\mathrm dx$ de la trajectoire en $P$ avec celle de $z_s$.


**q3.** Le jet est maintenant dirigé vers un talus plan, montant, faisant l'angle $\beta=30^\circ$ avec l'horizontale (le plan du talus contient l'axe $Ox$ et la direction de plus grande pente). On note $d$ la distance, mesurée le long du talus, entre $O$ et le point d'impact.


- [(f)] Exprimer $d$ en fonction de $v_0$, $g$, $\alpha$ et $\beta$.
- [(g)] Déterminer l'angle $\alpha^\star$ qui maximise $d$ et la portée maximale $d_{\max}$ ; application numérique. Que devient le résultat sur un talus **descendant** de même angle ?
- [(h)] Retrouver $d_{\max}$ en utilisant la parabole de sûreté, et interpréter géométriquement $\alpha^\star$.

> [!tip]- 💡 Coup de pouce
> Le point d'impact est sur le talus : $(x,z)=(d\cos\beta,\,d\sin\beta)$. Reportez dans l'équation de trajectoire et simplifiez par $d\ne0$. Utilisez ensuite $2\cos\alpha\sin(\alpha-\beta)=\sin(2\alpha-\beta)-\sin\beta$. Pour (h), cherchez l'intersection de la droite $z=x\tan\beta$ avec $z_s(x)$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex7-balle-rebondissante-et-paradoxe-de-zenon|Exercice 7 — Balle rebondissante et paradoxe de Zénon]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex1-coordonnees-cartesiennes-et-polaires|Exercice 1 — Coordonnées cartésiennes et polaires]]

