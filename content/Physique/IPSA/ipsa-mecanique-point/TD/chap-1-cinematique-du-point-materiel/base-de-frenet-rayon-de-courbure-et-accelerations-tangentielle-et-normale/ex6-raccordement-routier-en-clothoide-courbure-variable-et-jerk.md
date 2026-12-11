---
title: "Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 6. Raccordement routier en clothoïde (courbure variable et « jerk ») *(facultatif)*

*Difficulté ●●●●● · ⏱ 50 min · Type : Approfondissement / Problème technique*

Sur une route (ou une voie ferrée), le passage d'un alignement droit à un virage circulaire de rayon $R_f$ ne se
fait jamais brutalement : si le rayon passait instantanément de $\infty$ à $R_f$, l'accélération normale
$a_N=v^2/R$ ferait un **saut** (le conducteur serait « jeté » de côté) et le volant devrait être tourné
instantanément. On intercale donc un **raccordement progressif** dont la courbure croît **linéairement avec
l'abscisse curviligne** :
$$\frac1{R(s)}=\frac s{A^2},\qquad A>0\ \text{constante (en mètres)},$$
courbe appelée **clothoïde** (ou spirale d'Euler, spirale de Cornu). L'abscisse curviligne $s$ est comptée depuis
le début du raccordement, où la route est rectiligne et tangente à $Ox$. Un véhicule la parcourt à vitesse de norme
$v$ constante.

> [!question]- 🪝 Accroche
> **Pourquoi une route droite ne se raccorde jamais directement à un cercle ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Imaginez rouler à $90$ km/h sur une ligne droite qui se raccorde brusquement à un virage circulaire. Que ressentez-vous au point de raccord ? Et que doit faire le conducteur de ses mains ? Comment une route peut-elle « préparer » le conducteur à un virage ?*
>
> **Idée clé : la courbure est la donnée, la trajectoire en est la conséquence.** À vitesse constante, l'accélération latérale ressentie est $a_N=v^2\kappa(s)$. Pour qu'elle croisse **progressivement**, la courbure doit croître progressivement. Le choix le plus simple est $\kappa$ linéaire en $s$ : c'est la clothoïde.


> [!abstract]- 🧠 À savoir avant
> **Base de Frenet**
>
> $\vec a=\dot v\,\vec\tau+\dfrac{v^2}R\,\vec n$ ; $\dfrac1R=\left|\dfrac{\mathrm d\alpha}{\mathrm ds}\right|$ où $\alpha$ est l'angle de la tangente avec $Ox$ ; $\mathrm d\overrightarrow{OM}=\mathrm ds\,\vec\tau=\mathrm ds\,(\cos\alpha,\sin\alpha)$.
>
> **Développements limités**
>
> $\cos u=1-\dfrac{u^2}2+\cdots$ et $\sin u=u-\dfrac{u^3}6+\cdots$ pour $u\to0$.
>
> **Dérivée de l'accélération (jerk)**
>
> Le **jerk** (à-coup) est $\vec j=\dfrac{\mathrm d\vec a}{\mathrm dt}$ ; en mouvement rectiligne, $j=\ddot v$. Un jerk élevé est ressenti comme un choc ; les normes de confort sont de l'ordre de $0{,}3$ à $0{,}6\ \mathrm{m\,s^{-3}}$ (route, rail).


> [!info]- 🎯 Ce que tu sauras faire
> **Reconstruire une trajectoire à partir de sa courbure**
>
> Savoir qu'une courbe plane est déterminée par sa courbure $\kappa(s)=1/R(s)$ : $\alpha(s)=\int\kappa\,\mathrm ds$, puis $x=\int\cos\alpha\,\mathrm ds$, $y=\int\sin\alpha\,\mathrm ds$. Relier la courbure au confort via $a_N=v^2\kappa$ et au jerk, et dimensionner un raccordement avec des données réalistes.


> [!tip]- 📖 Rappel de cours
> **Courbure et construction d'une courbe plane**
>
> Pour une courbe paramétrée par l'abscisse curviligne : $\dfrac{\mathrm d\alpha}{\mathrm ds}=\kappa(s)$ (courbure algébrique), $\dfrac{\mathrm dx}{\mathrm ds}=\cos\alpha$, $\dfrac{\mathrm dy}{\mathrm ds}=\sin\alpha$. À vitesse constante : $a_N=v^2\kappa(s)$ et le « jerk latéral » est $j_N=\dfrac{\mathrm da_N}{\mathrm dt}=v^3\dfrac{\mathrm d\kappa}{\mathrm ds}$.


> [!note]- 🧮 Outils mathématiques
> **Reconstruction d'une courbe plane à partir de sa courbure**
>
> $\alpha(s)=\alpha_0+\int_0^s\kappa(\sigma)\,\mathrm d\sigma$ ; $x(s)=x_0+\int_0^s\cos\alpha\,\mathrm d\sigma$ ; $y(s)=y_0+\int_0^s\sin\alpha\,\mathrm d\sigma$.
>
> **Développements limités sous l'intégrale**
>
> Pour $\alpha=\dfrac{s^2}{2A^2}\ll1$ : $\cos\alpha\simeq1-\dfrac{s^4}{8A^4}$ et $\sin\alpha\simeq\dfrac{s^2}{2A^2}-\dfrac{s^6}{48A^6}$ ; en intégrant : $x\simeq s-\dfrac{s^5}{40A^4}$, $y\simeq\dfrac{s^3}{6A^2}-\dfrac{s^7}{336A^6}$.
>
> **Fonctions de Fresnel**
>
> $C(z)=\displaystyle\int_0^z\cos\left(\tfrac{\pi t^2}2\right)\mathrm dt$ et $S(z)=\int_0^z\sin\left(\tfrac{\pi t^2}2\right)\mathrm dt$ ; $C(\infty)=S(\infty)=\tfrac12$. Disponibles dans \texttt{scipy.special.fresnel} (qui renvoie $(S,C)$).
>
> **Conversion $v^3$**
>
> $v^3=(25)^3=15\,625\ \mathrm{m^3\,s^{-3}}$ pour $90\ \mathrm{km/h}$ ; à $130\ \mathrm{km/h}$ ($36{,}1\ \mathrm{m/s}$) : $47\,000$. Le cube explique pourquoi la longueur de raccordement augmente très vite avec la vitesse.


**q1.** **1/ La courbe.**


(a) Montrer que l'angle de la tangente avec $Ox$ est $\alpha(s)=\dfrac{s^2}{2A^2}$ et que $R(s)=\dfrac{A^2}s$. Que valent $\alpha$ et $R$ en $s=0$ et en $s=L$ ?

(b) Écrire $x(s)$ et $y(s)$ sous forme intégrale. Pour $\alpha\ll1$, montrer que $x\simeq s$ et $y\simeq\dfrac{s^3}{6A^2}$ : la clothoïde se confond avec une **parabole cubique**.

> [!tip]- 💡 Coup de pouce
> $\dfrac1R=\left|\dfrac{\mathrm d\alpha}{\mathrm ds}\right|$ avec $\alpha(0)=0$ (la route est d'abord tangente à $Ox$). Pour (b), $\dfrac{\mathrm dx}{\mathrm ds}=\cos\alpha$ et $\dfrac{\mathrm dy}{\mathrm ds}=\sin\alpha$.


**q2.** **2/ Cinématique et confort.** Le véhicule parcourt la clothoïde à vitesse $v$ constante, avec $s=vt$.


(a) Calculer $a_T$, $a_N$ en fonction de $t$ et le vecteur accélération dans la base de Frenet. Montrer que le jerk latéral $j=\dfrac{\mathrm da_N}{\mathrm dt}$ est constant et vaut $\dfrac{v^3}{A^2}$.

(b) Comparer à un raccordement brutal droite $\to$ cercle de rayon $R_f$ : quelle est la valeur de $a_N$ juste après le raccord ? Quel est le jerk ?

> [!tip]- 💡 Coup de pouce
> $v=$ cte donc $a_T=0$ et $a_N=v^2/R=v^2s/A^2$ avec $s=vt$.


**q3.** **3/ Dimensionnement.** Une route est conçue pour $v=90\ \mathrm{km/h}$, avec un virage de rayon $R_f=300\ \mathrm m$ et un jerk latéral maximal admissible $j_{\max}=0{,}6\ \mathrm{m\,s^{-3}}$.


(a) Calculer le paramètre $A$ de la clothoïde, la longueur $L$ de raccordement, sa durée de parcours, l'accélération normale finale et l'angle total dont la route a tourné à la fin du raccordement.

(b) Calculer le décalage latéral $y(L)$ de la route par rapport à la tangente initiale.

(c) Mêmes questions pour $130\ \mathrm{km/h}$ avec le même $j_{\max}$ et le même $R_f$ (autoroute). Commenter.

> [!tip]- 💡 Coup de pouce
> $j=v^3/A^2$ donc $A^2=v^3/j$ ; $L=A^2/R_f$ ; $a_{N,f}=v^2/R_f$ ; $\alpha_f=\dfrac L{2R_f}$ ; $y(L)\simeq\dfrac{L^2}{6R_f}$.


**q4.** **4/ (*) Python.** Tracer la clothoïde avec \texttt{scipy.special.fresnel} pour $A=161\ \mathrm m$ et $s\in[0,L]$. Superposer, aux points $s=L/4,\ L/2,\ L$ : $\vec\tau$, $\vec n$ et le cercle osculateur. Vérifier numériquement $y(L)$ et le comparer à $L^2/(6R_f)$.

> [!tip]- 💡 Coup de pouce
> Avec $u=\dfrac s{A\sqrt\pi}$ : $x=A\sqrt\pi\,C(u)$, $y=A\sqrt\pi\,S(u)$ ; \texttt{S,C=fresnel(u)}. Centre du cercle : $M+R\,\vec n$ avec $\vec n=(-\sin\alpha,\cos\alpha)$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

