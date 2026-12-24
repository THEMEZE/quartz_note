---
title: "Exercice 1 — Mouvement à 2 dimensions"
tags:
  - labo
  - physique
---

[[physique/unified-science-fondamentale/Labo/physique/vulgarisations/index|⬅ Retour]] · <a href="/pdfs/Vulgarisations.pdf" target="_blank" rel="noopener">📄 PDF</a> · <a href="/pdfs/livret_eleve_1.pdf" target="_blank" rel="noopener">📄 Élève V1</a> · <a href="/pdfs/livret_professeur_1.pdf" target="_blank" rel="noopener">📄 Prof V1</a> · <a href="/pdfs/voyage_livret_eleve_2.pdf" target="_blank" rel="noopener">📄 Élève V2</a> · <a href="/pdfs/voyage_guide_enseignant_2.pdf" target="_blank" rel="noopener">📄 Prof V2</a> · <a href="/pdfs/Livret_Arthur_eleve_3.pdf" target="_blank" rel="noopener">📄 Élève V3</a> · <a href="/pdfs/Livret_Arthur_enseignant_3.pdf" target="_blank" rel="noopener">📄 Prof V3</a> · <a href="/pdfs/physique_moderne_v2_livret_eleve_4.pdf" target="_blank" rel="noopener">📄 Élève V4</a> · <a href="/pdfs/physique_moderne_v2_livret_professeur_4.pdf" target="_blank" rel="noopener">📄 Prof V4</a> · <a href="/pdfs/physique_moderne_v3_livret_eleve_5.pdf" target="_blank" rel="noopener">📄 Élève V5</a> · <a href="/pdfs/physique_moderne_v3_livret_professeur_5.pdf" target="_blank" rel="noopener">📄 Prof V5</a>

### Exercice 1. Mouvement à 2 dimensions

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 35 min · Type : Cours actif / Application*

Un point matériel $M$ se déplace dans le plan $xOy$. Son vecteur position $\overrightarrow{OM}$
suit la loi horaire :
$$\overrightarrow{OM}(t) = a\,t\,\vec{u}_x - b\,t^2\,\vec{u}_y \qquad \text{avec } a,\, b \text{ constantes}.$$

> [!question]- 🪝 Accroche
> **Deux mouvements simples, une trajectoire courbe**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Une balle roule hors d'une table : pourquoi sa trajectoire est-elle courbe, alors qu'à l'horizontale rien ne la ralentit ni ne l'accélère, et qu'à la verticale elle tombe tout droit ? Peut-on **prédire la forme de la courbe** sans jamais la dessiner, uniquement à partir de deux formules simples ?*
>
> **Idée clé : principe d'indépendance des mouvements (Galilée).** On repère un point par ses **coordonnées**, et chaque coordonnée évolue comme un mouvement rectiligne indépendant des autres. Dans une base fixe, vitesse et accélération s'obtiennent en **dérivant composante par composante** :
> $$\vec v=\dot x\,\vec u_x+\dot y\,\vec u_y,\qquad \vec a=\ddot x\,\vec u_x+\ddot y\,\vec u_y.$$
> Trois réflexes à installer : (1) $x(t),y(t)$ sont les **équations horaires** (elles contiennent le temps), $y(x)$ est la **trajectoire** (elle ne le contient plus) ; (2) le vecteur vitesse est **toujours tangent à la trajectoire** ; (3) on contrôle un résultat par l'**analyse dimensionnelle**.


> [!abstract]- 🧠 À savoir avant
> **Vecteurs position, vitesse, accélération en coordonnées cartésiennes**
>
> En base cartésienne $(\vec{u}_x,\vec{u}_y)$ fixe, le vecteur position s'écrit $\overrightarrow{OM}(t) = x(t)\,\vec{u}_x + y(t)\,\vec{u}_y$.
> Les vecteurs vitesse et accélération s'obtiennent par dérivation temporelle directe des coordonnées, puisque la base est fixe :
> $$\vec{v}(t) = \frac{\mathrm{d}\overrightarrow{OM}}{\mathrm{d}t} = \dot x\,\vec{u}_x + \dot y\,\vec{u}_y, \qquad \vec{a}(t) = \frac{\mathrm{d}\vec v}{\mathrm{d}t} = \ddot x\,\vec{u}_x + \ddot y\,\vec{u}_y.$$
> Les normes se calculent par $\|\vec v\| = \sqrt{\dot x^2+\dot y^2}$ et $\|\vec a\| = \sqrt{\ddot x^2+\ddot y^2}$.


> [!info]- 🎯 Ce que tu sauras faire
> **Analyser un mouvement à partir de sa loi horaire**
>
> Savoir extraire équations horaires, équation de trajectoire, vecteurs vitesse et accélération à partir de $\overrightarrow{OM}(t)$, et savoir caractériser qualitativement le mouvement suivant chaque axe (uniforme, uniformément varié).


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Premier contact avec le mouvement à trajectoire courbe**
>
> Cet exercice sert de prise en main : un mouvement composé d'une translation uniforme suivant $Ox$ et d'un mouvement uniformément accéléré suivant $Oy$ engendre une trajectoire parabolique, ce qui préfigure le mouvement du projectile étudié à l'exercice suivant. Le tracé point par point (question 1e) est important pour construire l'intuition géométrique avant de passer au calcul vectoriel.


> [!tip]- 📖 Rappel de cours
> **Dimensions et analyse dimensionnelle**
>
> Pour vérifier l'homogénéité d'une loi horaire, chaque terme doit avoir la dimension d'une longueur. Si $t$ est en secondes, un coefficient multipliant $t$ à la puissance $n$ doit avoir la dimension $\mathrm{L}\cdot\mathrm{T}^{-n}$.


> [!note]- 🧮 Outils mathématiques
> **Dérivée d'une puissance**
>
> $\dfrac{\mathrm d}{\mathrm dt}\,t^n=n\,t^{n-1}$, donc $(at)'=a$ et $(-bt^2)'=-2bt$. Chaque dérivation temporelle « retire » une puissance de $t$ et divise l'unité par une seconde.
>
> **Courbe paramétrée et élimination du paramètre**
>
> Le couple $(x(t),y(t))$ est une **courbe paramétrée** de paramètre $t$. Pour obtenir $y(x)$ : isoler $t=x/a$ dans $x(t)$, puis substituer dans $y(t)$. Le vecteur $(\dot x,\dot y)$ est le **vecteur tangent** à la courbe, et sa pente est $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{\dot y}{\dot x}$ (dérivée d'une fonction composée).
>
> **Norme euclidienne (Pythagore) et analyse dimensionnelle**
>
> $\|\vec v\|=\sqrt{\dot x^2+\dot y^2}$. Pour retrouver l'unité d'un coefficient, on écrit que chaque terme d'une somme a la même dimension : $[at]=\mathrm L\Rightarrow[a]=\mathrm{L\,T^{-1}}$.


**q1.** Équations horaires et trajectoire de $M$.


(a) Quelles sont les dimensions des constantes $a$ et $b$ ?

(b) Donner l'expression des équations horaires $x(t)$ et $y(t)$ de $M$.

(c) Déterminer l'équation de la trajectoire $y(x)$ de $M$. De quelle courbe s'agit-il ?

(d) Représenter graphiquement la trajectoire de $M$, en prenant $a = 4\times10^{-2}$ S.I. et $b = 8\times10^{-2}$ S.I.

(e) Préciser sur le graphique la position de $M$ aux instants $t_0=0$ s, $t_1=0{,}1$ s, $t_2=0{,}2$ s, $t_3=0{,}3$ s, $t_4=0{,}4$ s, $t_5=0{,}5$ s, $t_{10}=1$ s.

(f) Que peut-on dire du mouvement de $M$ suivant $Ox$ ? suivant $Oy$ ?

> [!tip]- 💡 Coup de pouce
> Pour la trajectoire, isolez $t$ dans $x(t)$ et substituez dans $y(t)$. Pour la nature du mouvement sur chaque axe, regardez si la coordonnée est linéaire ou quadratique en $t$.


> [!success]- ✅ Correction
> $y(x) = -\dfrac{b}{a^2}x^2$ : parabole. Suivant $Ox$ : uniforme. Suivant $Oy$ : uniformément accéléré, parti du repos.


> [!example]- 📝 Solution détaillée
> **(a) Analyse dimensionnelle**
>
> $\overrightarrow{OM}$ est une longueur, donc chaque terme du membre de droite doit être une longueur. Puisque $a\,t$ est une longueur et $t$ est un temps, $a$ a la dimension d'une vitesse : $[a] = \mathrm{L}\cdot\mathrm{T}^{-1}$. De même $b\,t^2$ est une longueur, donc $b$ a la dimension d'une accélération : $[b] = \mathrm{L}\cdot\mathrm{T}^{-2}$.
>
> **(b) Équations horaires**
>
> En projetant $\overrightarrow{OM}(t)$ sur $(\vec u_x,\vec u_y)$ :
> $$\boxed{x(t) = a\,t}, \qquad \boxed{y(t) = -b\,t^2}.$$
>
> **(c) Équation de la trajectoire**
>
> De $x(t)=at$ on tire $t = x/a$. En reportant dans $y(t)=-bt^2$ :
> $$y(x) = -b\left(\frac{x}{a}\right)^2 = -\frac{b}{a^2}\,x^2.$$
> C'est l'équation d'une **parabole** passant par l'origine, d'axe de symétrie $Ox$... plus précisément d'axe vertical $Oy$ et de sommet $O$, tournée vers les $y$ négatifs (car $a,b>0$).
>
> **(d)-(e) Tracé et positions successives**
>
> Avec $a=4\times10^{-2}$ m/s et $b=8\times10^{-2}$ m/s$^2$, on a $b/a^2 = 0{,}08/(0{,}04)^2 = 50~\mathrm{m^{-1}}$, soit $y=-50\,x^2$ (en mètres). On calcule le tableau de positions :
>
> $$
> \begin{array}{c|ccccccc}
> t ~(s) &  0 & 0,1 & 0,2 & 0,3 & 0,4 & 0,5 & 1 \\
> \hline 
> x~ (m)  & 0  & 0,004  & 0,008  & 0,012  & 0,016  & 0,020  & 0,040 \\
> y~ (m)  & 0  & -0,0008  & -0,0032  & -0,0072  & -0,0128  & -0,020  & -0,080 
> \end{array}
> $$
>
> %| $t$ (s) | 0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 1 |
> %|---|---|---|---|---|---|---|---|
> %| $x$ (m) | 0 | 0,004 | 0,008 | 0,012 | 0,016 | 0,020 | 0,040 |
> %| $y$ (m) | 0 | -0,0008 | -0,0032 | -0,0072 | -0,0128 | -0,020 | -0,080 |
>
> On reporte ces points sur le graphique $y(x)$ : ils s'accumulent près de l'origine puis s'écartent de plus en plus vite, la vitesse suivant $Oy$ augmentant avec $t$ (voir (f)).
>
> <p style="text-align:center"><a href="/figures/td1_ex1_q1_phv111.svg" target="_blank" rel="noopener"><img src="/figures/td1_ex1_q1_phv111.svg" alt="" loading="lazy" style="background:#fff;padding:10px;border-radius:10px;max-width:100%;height:auto"></a></p>
>
> **(f) Nature du mouvement sur chaque axe**
>
> Suivant $Ox$ : $x(t)=at$ est **linéaire en $t$**, le mouvement est donc **rectiligne uniforme** de vitesse constante $a$.
>
> Suivant $Oy$ : $y(t)=-bt^2$ est **quadratique en $t$**, le mouvement est donc **rectiligne uniformément accéléré**, parti sans vitesse initiale ($\dot y(0)=0$) et d'accélération constante $\ddot y = -2b$.


**q2.** Vitesse et accélération de $M$.


(a) Rappeler l'expression du vecteur vitesse $\vec v$ et de la norme $\|\vec v\|$ en coordonnées cartésiennes, et les appliquer au cas présent.

(b) Rappeler l'expression du vecteur accélération $\vec a$ et de la norme $\|\vec a\|$ en coordonnées cartésiennes, et les appliquer au cas présent.

(c) Représenter sur le graphique la vitesse $\vec v$ et l'accélération $\vec a$ de $M$ à différents instants $t$ (choisir une échelle adéquate).

> [!tip]- 💡 Coup de pouce
> La base cartésienne étant fixe, il suffit de dériver composante par composante.


> [!success]- ✅ Correction
> $\vec v = a\,\vec u_x - 2bt\,\vec u_y$ ; $\vec a = -2b\,\vec u_y$ (constant).


> [!example]- 📝 Solution détaillée
> **(a) Vecteur vitesse**
>
> En base cartésienne fixe, $\vec v = \dot x\,\vec u_x + \dot y\,\vec u_y$, avec $\|\vec v\|=\sqrt{\dot x^2+\dot y^2}$. Ici :
> $$\boxed{\vec v(t) = a\,\vec u_x - 2b\,t\,\vec u_y}, \qquad \|\vec v(t)\| = \sqrt{a^2 + 4b^2t^2}.$$
>
> **(b) Vecteur accélération**
>
> De même $\vec a = \ddot x\,\vec u_x + \ddot y\,\vec u_y$, avec $\|\vec a\|=\sqrt{\ddot x^2+\ddot y^2}$. Ici :
> $$\boxed{\vec a(t) = -2b\,\vec u_y} \quad (\text{constant}), \qquad \|\vec a\| = 2b.$$
>
> **(c) Tracé**
>
> À chaque instant du tableau précédent, on trace en $M(t)$ le vecteur $\vec v(t)$ (composante $Ox$ constante $=a$, composante $Oy$ de plus en plus négative) et le vecteur $\vec a$ (toujours vertical, vers le bas, de norme constante $2b$). On observera que $\vec v$ devient de plus en plus incliné vers le bas au cours du temps, alors que $\vec a$ garde une direction et une norme fixes — cohérent avec un mouvement uniforme suivant $Ox$ et uniformément accéléré suivant $Oy$.
>
> <p style="text-align:center"><a href="/figures/td1_ex1_q2_phv111.svg" target="_blank" rel="noopener"><img src="/figures/td1_ex1_q2_phv111.svg" alt="" loading="lazy" style="background:#fff;padding:10px;border-radius:10px;max-width:100%;height:auto"></a></p>


**q3.** Application : une mouette vole à une hauteur de 20 m au-dessus de la mer, en vol horizontal, à la vitesse de 36 km/h, lorsqu'elle laisse tomber un poisson.


(a) Faire un schéma en définissant un repère adapté.

(b) Calculer le temps nécessaire au poisson pour atteindre la surface de l'eau.

(c) Déterminer l'équation de la trajectoire.

> [!tip]- 💡 Coup de pouce
> Le poisson a, à l'instant où il est lâché, la même vitesse horizontale que la mouette et une vitesse verticale nulle : c'est un cas particulier du mouvement étudié en question 1, avec $a=v_0$ et $2b=g$.


> [!success]- ✅ Correction
> $t_{chute} \approx 2{,}0$ s ; $y(x) = -\dfrac{g}{2v_0^2}x^2$.


> [!example]- 📝 Solution détaillée
> **(a) Choix du repère**
>
> On choisit l'origine $O$ au point où le poisson est lâché, avec $\vec u_x$ horizontal dans le sens du vol, et $\vec u_y$ vertical ascendant. La surface de la mer correspond alors à l'ordonnée $y=-20$ m.
>
> <p style="text-align:center"><a href="/figures/td1_ex1_q3_phv111.svg" target="_blank" rel="noopener"><img src="/figures/td1_ex1_q3_phv111.svg" alt="" loading="lazy" style="background:#fff;padding:10px;border-radius:10px;max-width:100%;height:auto"></a></p>
>
> **(b) Temps de chute**
>
> La vitesse horizontale $v_0 = 36~\text{km/h} = 10~\text{m/s}$ reste constante (pas de force horizontale), et le poisson est en chute libre verticale à partir d'une vitesse verticale nulle. On a donc, comme en question 1 mais avec $a=v_0=10$ m/s et $b=g/2$ :
> $$x(t) = v_0\,t, \qquad y(t) = -\frac{1}{2}g\,t^2.$$
> Le poisson atteint l'eau quand $y(t)=-20$ m, soit :
> $$t_{chute} = \sqrt{\frac{2\times 20}{g}} = \sqrt{\frac{40}{9{,}81}} \approx \boxed{2{,}0~\text{s}}.$$
>
> **(c) Équation de la trajectoire**
>
> Comme à la question 1(c), en éliminant $t = x/v_0$ :
> $$\boxed{y(x) = -\frac{g}{2v_0^2}\,x^2} = -\frac{9{,}81}{2\times 10^2}\,x^2 \approx -0{,}049\,x^2 \quad (\text{en mètres}).$$
> C'est une parabole, identique en nature à celle de la question 1 : la chute du poisson est un cas particulier du mouvement étudié plus haut.


**q4.** (*) Entraînement : refaire l'exercice pour $a=0$ et commenter.

> [!tip]- 💡 Coup de pouce
> Que devient $x(t)$ si $a=0$ ? Quelle est alors la trajectoire géométrique du point ?


> [!success]- ✅ Correction
> Si $a=0$, le mouvement est purement rectiligne le long de $Oy$ (chute libre 1D), la « trajectoire parabolique » dégénère en un segment de droite.


> [!example]- 📝 Solution détaillée
> **Cas limite $a=0$**
>
> Avec $a=0$, on a $x(t)=0$ pour tout $t$ : le point reste sur l'axe $Oy$. La loi horaire devient $\overrightarrow{OM}(t) = -b\,t^2\,\vec u_y$, soit un **mouvement rectiligne** le long de $Oy$, uniformément accéléré, sans vitesse initiale.
>
> On retrouve ce résultat en particularisant la formule de la trajectoire $y(x)=-\frac{b}{a^2}x^2$ : quand $a\to 0$, la parabole devient infiniment "resserrée" autour de l'axe $Oy$, jusqu'à dégénérer en ce segment de droite lorsque $a=0$ exactement (la notion même d'équation $y(x)$ perd alors son sens, puisque $x$ ne varie plus). Physiquement, sans vitesse horizontale initiale, il n'y a plus de mouvement horizontal : on retrouve une simple chute libre verticale 1D, cas particulier (et plus simple) du mouvement à 2 dimensions étudié en question 1.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Mathématiques**
>
> Fonction $y=-kx^2$ (parabole), courbes paramétrées, vecteur tangent : l'exercice est une application directe du cours d'analyse.
>
> **Électricité / électronique**
>
> Un électron dans un champ électrique uniforme (plaques de déviation d'un oscilloscope à tube cathodique) subit exactement le même mouvement : vitesse constante dans une direction, accélération constante dans l'autre.
>
> **Informatique / jeux vidéo**
>
> Le déplacement d'un personnage ou d'un projectile dans un jeu 2D s'écrit en mettant à jour séparément $x$ et $y$ à chaque pas de temps.


> [!warning]- 🪤 Écueils classiques
> **Confondre équation horaire et équation de trajectoire**
>
> Les étudiants confondent souvent $x(t)$, $y(t)$ (paramétrées par le temps) avec $y(x)$ (relation purement géométrique, sans référence au temps). Insister sur la méthode : exprimer $t$ en fonction de $x$ à partir de $x(t)$, puis substituer dans $y(t)$.
>
> **Oublier le signe dans $-b t^2$**
>
> Le signe négatif devant $b t^2$ donne une parabole tournée vers les $y$ négatifs (si $a,b>0$) ; une erreur de signe fréquente conduit à tracer la parabole à l'envers.


> [!tip]- 🎙️ Conseils d'animation
> **Tracé collectif au tableau**
>
> Faire construire le tableau de valeurs de la question 1e collectivement avant de tracer, pour bien faire percevoir que les points ne sont pas régulièrement espacés le long de la trajectoire (accélération suivant $Oy$) alors qu'ils le sont suivant $Ox$ (vitesse constante).


> [!success]- 🏁 Bilan pédagogique
> **Composition de deux mouvements simples**
>
> Une trajectoire courbe (ici parabolique) peut résulter de la superposition de deux mouvements rectilignes simples et indépendants sur les deux axes : uniforme suivant $Ox$, uniformément varié suivant $Oy$. Cette idée de décomposition par projection sur des axes fixes est la clé de toute la cinématique en coordonnées cartésiennes.


> [!question]- 🔭 Aller plus loin — Licence : Mouvement avec frottement fluide
> On pourra reprendre la situation du poisson chutant (question 3) en ajoutant une force de frottement fluide linéaire $-k\vec v$, et discuter qualitativement comment la trajectoire s'écarte de la parabole aux temps longs (vitesse limite).


> [!note] 🔗 Voir aussi
> [[physique/agregation-physique/Annales et sujets des années précédentes/mecanique/2025-physique-physique-du-sang/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/agregation-physique/Annales et sujets des années précédentes/chimie/2025-chimie-les-chimistes-font-leur-cinema/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/agregation-physique/Annales et sujets des années précédentes/physique/2025-probleme-manipulation-de-macromolecules-uniques/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/agregation-physique/Annales et sujets des années précédentes/mecanique/2025-docteur-detecteur-de-photon-de-type-kid-et-autour-du-zinc/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/agregation-physique/Annales et sujets des années précédentes/mecanique/2026-physique-etude-d-ecoulements-tourbillonnaires-en-geophysique/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/agregation-physique/Annales et sujets des années précédentes/chimie/2026-chimie-les-homophones-mathcal-v-varepsilon-r/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/agregation-physique/Annales et sujets des années précédentes/physique/2026-probleme-maree-thermique-atmospherique/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/agregation-physique/Annales et sujets des années précédentes/mecanique/2026-docteur-mesures-avec-des-micro-oscillateurs-mecaniques-et-l-azoture-de-sodium-de-l-airbag-a-la-chimie-click/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/unified-science-fondamentale/Labo/math-physique/beyond-phd/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/unified-science-fondamentale/Labo/computing/computing-and-ai/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/unified-science-fondamentale/Labo/math-physique/math-physique/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex1-coordonnees-cartesiennes-et-polaires|Exercice 1 — Coordonnées cartésiennes et polaires]]

