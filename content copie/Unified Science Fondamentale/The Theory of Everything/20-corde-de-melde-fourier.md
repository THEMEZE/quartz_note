---
title: "Corde de Melde : étude mathématique complète"
tags:
  - EDP
  - théorie-spectrale
  - Fourier
  - oscillateur-forcé
---

# Corde de Melde : de d'Alembert aux oscillateurs forcés

> [!abstract] Ce que ce document démontre
> 1. **Pourquoi** on cherche des solutions $g(t)f(x)$, ce que cette méthode garantit vraiment, et pourquoi elle est incomplète si on la prend telle quelle.
> 2. **Théorème spectral** : l'opérateur $B=-\partial_x^2$ à bords fixes est auto-adjoint, à inverse compact, et ses fonctions propres $e_n(x)=\sqrt{2/L}\sin(n\pi x/L)$ forment une base hilbertienne. Toute solution est alors une somme de modes, sans hypothèse sur sa forme.
> 3. **Corde forcée** : relèvement des conditions aux limites, puis projection. L'EDP devient une suite d'oscillateurs amortis forcés indépendants
> $$q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t).$$
> 4. **Toutes les solutions de $q_n$** : solutions homogènes (trois régimes), solution particulière $q_n=\Re\big(\underline H_n(\Omega_0)\,\underline F_n(t)\big)$ démontrée de trois façons (substitution, système réel $2\times2$, Fourier), puis conditions initiales.
> 5. **Pourquoi passer par les complexes**, de façon progressive : une algèbre $2\times2$ qui est un corps, des vecteurs propres des translations, la commutation $[\mathcal L_n,\Re]=0$, et le critère « opérateur réel $\iff$ symbole hermitien ».
> 6. **La transformée de Fourier** $\mathcal F_{\alpha,\sigma}$ avec toutes ses propriétés (version corrigée), puis son usage pour résoudre l'équation modale : $\mathcal F^{-1}\tilde{\mathcal H}_n\mathcal F$, convolution avec la fonction de Green, unicité de la solution tempérée.

> [!tip]- Légende des encadrés (tous repliables)
> - `info` : démonstration ou détail technique.
> - `question` : **tes pistes et réflexions**, conservées telles quelles puis commentées.
> - `warning` : piège, ou **correction** d'une erreur trouvée dans les notes ou dans les réponses de ChatGPT.
> - `example` : calcul concret.
> - `success` : résultat à retenir.
>
> La liste complète des corrections est à la fin (annexe A). Tous les résultats numériques ont été recoupés par calcul (intégration numérique des EDO, série modale contre solution exacte à $\gamma=0$, convolution contre régime permanent).

> [!info]- Notations et conventions
> - $u(t,x)$ : écart transverse de la corde, $x\in[0,L]$. $c=\sqrt{T/\mu}$ : célérité ($T$ tension, $\mu$ masse linéique). $\gamma\ge0$ : coefficient d'amortissement ($\mathrm{s}^{-1}$). $\Omega_0>0$ : pulsation du vibreur, $a$ : amplitude du vibreur.
> - Produit scalaire hermitien de $\mathcal H=\mathcal L^2(]0,L[)$, linéaire à droite : $\langle f,g\rangle=\int_0^L\overline{f(x)}\,g(x)\,dx$.
> - $B=-\partial_x^2$ avec conditions de Dirichlet. Valeurs propres $\lambda_n=k_n^2$, avec $k_n=n\pi/L$. Pulsations propres $\omega_n=ck_n=n\pi c/L$.
> - $e_n(x)=\sqrt{2/L}\,\sin(k_nx)$.
> - $C$ : conjugaison complexe, $Cf=\overline f$ (antilinéaire). $\Re f=\frac{f+\overline f}2$ et $\Im f=\frac{f-\overline f}{2i}$ sont **réelles**, donc $C=\Re-i\Im$ et $f=\Re f+i\Im f$.
> - $\Pi f(x)=f(-x)$ : réflexion. $\tau_af=f(\cdot-a)$.
> - $L_n=\dfrac{d^2}{dt^2}+2\gamma\dfrac d{dt}+\omega_n^2$ : opérateur de l'oscillateur modal. (Dans les notes il y avait un « $2n\gamma$ » : c'est une coquille, c'est bien $2\gamma$.)

---

## 1. Le modèle

Pour de petites perturbations, la corde obéit à l'**équation de d'Alembert** (ce que les notes appellent, avec une coquille, la corde de « Merde » : il s'agit bien de **Melde**) :

$$(c^{-2}\partial_t^2-\partial_x^2)\,y=0\qquad\text{ou}\qquad\square y=0,\qquad \square\doteq\partial_\mu\partial^\mu .$$

Pour tenir compte des pertes (frottement de l'air, dissipation interne) on ajoute un terme de frottement visqueux $2\gamma\partial_tu$. Le problème de l'expérience de Melde est :

$$\boxed{\;\partial_t^2u+2\gamma\,\partial_tu-c^2\partial_x^2u=0,\qquad u(t,0)=a\cos\Omega_0t,\quad u(t,L)=0,\qquad u(0,\cdot)=u_0,\ \partial_tu(0,\cdot)=u_1\; \quad }\tag{M}$$

> [!info]- D'où vient l'équation ?
> On isole un élément $[x,x+dx]$ de corde de masse $\mu\,dx$. Pour de petits angles, la composante verticale de la tension est $T\,\partial_xu$, et la force résultante sur l'élément est $T\,\partial_x^2u\,dx$. Newton donne $\mu\,\partial_t^2u=T\,\partial_x^2u$, soit $c^{-2}\partial_t^2u=\partial_x^2u$ avec $c=\sqrt{T/\mu}$. Un frottement proportionnel à la vitesse ajoute $-2\gamma\mu\,\partial_tu$ : c'est le terme en $2\gamma$ (le facteur 2 est une convention qui donne directement la forme usuelle $\ddot q+2\gamma\dot q+\omega_0^2q$ de l'oscillateur amorti).

> [!warning]- Vibreur perpendiculaire ou parallèle ?
> Le modèle (M) suppose que le vibreur agite l'extrémité **perpendiculairement** à la corde : on impose alors le déplacement transverse $u(t,0)$. Si le vibreur est **parallèle** à la corde, c'est la tension $T(t)$ qui oscille : l'équation devient $\mu\,\partial_t^2u=T(t)\,\partial_x^2u$, à coefficient dépendant du temps. L'excitation est **paramétrique** (la corde vibre alors à la moitié de la fréquence du vibreur) et tout ce qui suit ne s'applique pas.

---

## 2. Pourquoi cherche-t-on des solutions $g(t)f(x)$ ?

En cours de physique on dit : « si $y(t,0)=y(t,L)=0$, cherchons $y(t,x)=g(t)f(x)$ ». Ce document répond à trois questions : pourquoi cela marche, en quoi c'est incomplet, et ce qu'il faut de plus pour une compréhension complète.

### 2.1 L'énoncé, tel quel, est faux

> [!warning] Les solutions de $\square u=0$ ne sont pas toutes séparées
> La fonction $u=(x-ct)^3$ vérifie $\square u=0$ : on a $\partial_t^2u=6c^2(x-ct)$ et $\partial_x^2u=6(x-ct)$.
> Elle n'est **pas** de la forme $g(t)f(x)$. En effet, pour une fonction séparable non nulle, $\ln|u|=\ln|g|+\ln|f|$ donne $\partial_t\partial_x\ln|u|=0$, soit $u\,u_{tx}=u_tu_x$. Ici $u_t=-3c(x-ct)^2$, $u_x=3(x-ct)^2$, $u_{tx}=-6c(x-ct)$, d'où $u\,u_{tx}=-6c(x-ct)^4\neq-9c(x-ct)^4=u_tu_x$.

Ce qu'on peut démontrer est plus faible, et c'est l'objet des sections 3 et 4 :

> [!success] Théorème 1 (ce qu'on sait vraiment démontrer)
> Si $u\in\mathcal C^2([0,\infty[\times[0,L])$ vérifie $\partial_t^2u=c^2\partial_x^2u$ et $u(t,0)=u(t,L)=0$, alors, pour tout $t$, $u(t,\cdot)=\sum_{n\ge1}q_n(t)\,e_n$ dans $\mathcal L^2(]0,L[)$, avec $q_n''+\omega_n^2q_n=0$. Autrement dit **toute solution est une somme de fonctions séparées** $\big(A_n\cos\omega_nt+B_n\sin\omega_nt\big)\,e_n(x)$, sans rien supposer sur sa forme.

La séparation de variables ne dit donc pas « toute solution est un produit », mais « les produits qui conviennent engendrent toutes les solutions ». C'est le **théorème spectral** qui le garantit.

### 2.2 Ma piste : la commutation

> [!question]- Ma réflexion de départ : $[\square,\partial_\mu]=0$
> *« Quand je vois $\square\doteq\partial_\mu\partial^\mu$ j'ai envie de commencer par dire que $[\square,\partial_\mu]=0$, et même pour tous polynômes $P$ et $Q$, $[P(\partial),Q(\partial)]=0$. On cherche le noyau $\operatorname{Ker}\square$. De la commutation on peut juste déduire que $\partial_\mu(\operatorname{Ker}\square)\subseteq\operatorname{Ker}\square$, et que chaque espace propre de $\partial_\mu$ est stable par $\square$. Mauvaise piste ? »*
>
> **Ce qui est exact.** Les dérivées partielles commutent (Schwarz), donc $[P(\partial),Q(\partial)]=0$. Si $\square u=0$ alors $\square(\partial_\mu u)=\partial_\mu\square u=0$ : le noyau est stable par $\partial_\mu$. Et si $\partial_\mu u=\lambda u$ alors $\partial_\mu(\square u)=\square\partial_\mu u=\lambda\square u$ : les espaces propres de $\partial_\mu$ sont stables par $\square$.
>
> **Pourquoi ça ne suffit pas, et pourquoi ce n'est pourtant pas une mauvaise piste.**
> 1. **Stable n'est pas décomposé.** Une stabilité ne donne que des sous-espaces invariants. Pour décomposer une solution quelconque il faut une famille **complète** de vecteurs propres communs, c'est-à-dire un cadre où la diagonalisation a un sens.
> 2. **Sans bords, ma piste est exactement la bonne.** Sur $\mathbb R^{1+1}$, $\partial_t$ et $\partial_x$ sont les générateurs des translations, ils commutent, leurs vecteurs propres communs sont les ondes planes $e^{i(kx-\omega t)}$, et $\square e^{i(kx-\omega t)}=(k^2-\omega^2/c^2)\,e^{i(kx-\omega t)}$. La transformée de Fourier réalise cette diagonalisation (section 8) : $\operatorname{Ker}\square$ est engendré par les ondes planes du cône $\omega=\pm ck$.
> 3. **Avec des bords, la symétrie par translation est brisée.** Les fonctions propres de $\partial_x$ sont les $e^{\lambda x}$, qui ne s'annulent jamais : aucune ne vérifie $u(0)=u(L)=0$. Plus généralement $\partial_x$ n'envoie pas les fonctions qui s'annulent aux deux bords dans elles-mêmes (il transforme $\sin$ en $\cos$). L'opérateur à utiliser est $B=-\partial_x^2$ **muni de son domaine de Dirichlet** : il respecte les conditions aux limites et commute avec $\partial_t^2$.

### 2.3 Pourquoi $\partial_x^2$ et pas $\partial_x$ : parité

> [!info]- Le rôle de la réflexion $\Pi$ et le prolongement impair
> On a $\Pi\partial_x=-\partial_x\Pi$ (la dérivée change la parité) mais $\Pi\partial_x^2=\partial_x^2\Pi$.
> Une fonction $f$ sur $[0,L]$ avec $f(0)=f(L)=0$ se prolonge de manière unique en une fonction **impaire et $2L$-périodique**. Réciproquement, une fonction impaire et $2L$-périodique continue s'annule en $0$ et en $L$. Les conditions de Dirichlet reviennent donc à travailler dans l'espace des fonctions **impaires $2L$-périodiques**. Cet espace est stable par $\partial_x^2$ (qui commute avec $\Pi$ et avec la translation de $2L$) mais **pas** par $\partial_x$ (qui envoie impair sur pair).
> Le développement en sinus est alors le développement en série de Fourier du prolongement impair, et c'est la partie « sinus » (impaire) de la décomposition $\mathcal S\oplus\mathcal A$ introduite à la section 7.3.

---

## 3. L'opérateur $B=-\partial_x^2$ à bords fixes : théorie spectrale

### 3.1 Le cadre fonctionnel

On travaille dans l'espace de Hilbert $\mathcal H=\mathcal L^2(]0,L[)$, et $B$ est défini par
$$Bf=-f'',\qquad D(B)=\mathcal H^2(]0,L[)\cap\mathcal H^1_0(]0,L[).$$

> [!info]- Où travailler ? Espaces de Sobolev et domaine de $B$
> - $\mathcal H^k(]0,L[)\doteq\{f\in\mathcal L^2\mid f',\dots,f^{(k)}\in\mathcal L^2\}$ (dérivées **faibles**).
> - $\mathcal H^1_0(]0,L[)\doteq\overline{\mathcal C_c^\infty(]0,L[)}^{\,\mathcal H^1}=\{f\in\mathcal H^1\mid f(0)=f(L)=0\}$ (au sens des traces ; en dimension 1, $\mathcal H^1\subset\mathcal C^0([0,L])$, donc la valeur en $0$ et en $L$ a un sens classique).
>
> Donc $f\in D(B)$ si et seulement si : (1) $f$ a deux dérivées faibles dans $\mathcal L^2$ ; (2) $f$ et $f'$ ont les régularités de Sobolev correspondantes ; (3) $f(0)=f(L)=0$.
> On prend un domaine de Hilbert (et pas $\mathcal C^2$) parce que c'est là que la théorie spectrale s'applique et que l'inverse devient compact.

### 3.2 Symétrie, puis auto-adjonction

> [!success] Proposition 1
> $B$ est **symétrique**, **positif**, **défini** (donc injectif), et **auto-adjoint** : $B^*=B$, $D(B^*)=D(B)$.

**Symétrie.** Pour $f,g\in D(B)$, une intégration par parties donne
$$\langle f,Bg\rangle=-\int_0^L\overline f\,g''=-\underbrace{[\overline f\,g']_0^L}_{=0}+\int_0^L\overline{f'}\,g'=\langle f',g'\rangle,$$
et la même chose en échangeant les rôles : $\langle f,Bg\rangle=\langle f',g'\rangle=\langle Bf,g\rangle$.

**Positivité et caractère défini.** $\langle f,Bf\rangle=\|f'\|^2\ge0$. Si $\|f'\|=0$, $f$ est constante, donc nulle car $f(0)=0$. Ainsi $\langle f,Bf\rangle>0$ pour $f\neq0$, et $B$ est injectif.

> [!warning]- Symétrique ne veut pas dire auto-adjoint (point manquant dans les notes [notes Corde de Melde](<sources/Unified Science Fondamentale/Corde de Melde.md>))
> L'intégration par parties seule démontre que $B$ est **symétrique** : $D(B)\subseteq D(B^*)$ et $B^*|_{D(B)}=B$. L'auto-adjonction exige en plus $D(B^*)=D(B)$. Le théorème spectral s'applique aux opérateurs auto-adjoints, pas simplement symétriques (un opérateur symétrique peut avoir des spectres pathologiques ou plusieurs extensions auto-adjointes). Voici la preuve complète.

> [!info]- Preuve de $D(B^*)=D(B)$
> Par définition, $g\in D(B^*)$ ssi il existe $h\in\mathcal L^2$ tel que
> $$\forall f\in D(B),\qquad \langle g,Bf\rangle=\langle h,f\rangle,\quad\text{soit}\quad-\int_0^L\overline g\,f''=\int_0^L\overline h\,f.\tag{$*$}$$
> 
> **Étape 1 : régularité.** Prenons $f\in\mathcal C_c^\infty(]0,L[)\subset D(B)$. Alors $(*)$ dit que $-g''=h$ **au sens des distributions**, donc $g''=-h\in\mathcal L^2$. En intégrant deux fois, $g'=-\int h+\text{cste}\in\mathcal H^1$, donc $g\in\mathcal H^2(]0,L[)$.
> **Étape 2 : conditions aux limites.** Maintenant $g\in\mathcal H^2$, et pour $f\in D(B)$ (avec $f(0)=f(L)=0$) deux intégrations par parties donnent
> $$-\int_0^L\overline g\,f''=-[\overline g\,f']_0^L+[\overline{g'}f]_0^L-\int_0^L\overline{g''}f=-[\overline g\,f']_0^L+\int_0^L\overline h\,f .$$
> 
> En comparant avec $(*)$, on doit avoir $[\overline g\,f']_0^L=0$, soit $\overline{g(L)}f'(L)-\overline{g(0)}f'(0)=0$ pour toute $f\in D(B)$.
> **Point décisif** : on peut choisir $f\in D(B)$ avec $f'(0)$ et $f'(L)$ arbitraires et indépendants (par exemple $f=x(L-x)(p+qx)$, avec $f'(0)=pL$ et $f'(L)=-L(p+qL)$). Donc $g(0)=g(L)=0$.
> Ainsi $g\in\mathcal H^2\cap\mathcal H^1_0=D(B)$ et $B^*g=h=-g''=Bg$. L'inclusion $D(B)\subseteq D(B^*)$ étant celle de la symétrie : $D(B^*)=D(B)$. $\blacksquare$
> C'est la seconde étape (le choix de $f$ à dérivées de bord indépendantes) qui est omise quand on dit seulement « par intégration par parties, $B$ est auto-adjoint ».

### 3.3 L'inverse de $B$ : noyau de Green et compacité

Comme $B$ est injectif, résolvons $-f''=g$ avec $f(0)=f(L)=0$ :
$$f'(x)=-\int_0^xg+C\ \Rightarrow\ f(x)=-\int_0^x(x-s)g(s)\,ds+Cx+D.$$
$f(0)=0$ donne $D=0$ ; $f(L)=0$ donne $C=\frac1L\int_0^L(L-s)g(s)\,ds$. Finalement
$$\big(B^{-1}g\big)(x)=\int_0^LG(x,s)\,g(s)\,ds,\qquad G(x,s)=\begin{cases}\dfrac{x(L-s)}L&x\le s\\[2mm]\dfrac{s(L-x)}L&x\ge s\end{cases}\quad\text{(noyau de Green).}$$

> [!success] Proposition 2
> $B^{-1}:\mathcal H\to\mathcal H$ est **compact**, auto-adjoint, positif et injectif.

*Preuve.* $G$ est continu sur le compact $[0,L]^2$, donc $G\in\mathcal L^2(]0,L[^2)$ : $B^{-1}$ est un opérateur de **Hilbert–Schmidt**, donc compact. $G(x,s)=G(s,x)$ réel : auto-adjoint. $\langle g,B^{-1}g\rangle=\langle Bf,f\rangle>0$ avec $f=B^{-1}g$ : positif défini. $\blacksquare$

> [!info]- Compacité : sens exact et autre démonstration
> Un opérateur linéaire $T$ est **compact** si toute suite bornée $(f_n)$ a une sous-suite $(f_{n_k})$ telle que $Tf_{n_k}$ converge. Attention : ce n'est pas « simplement envoyer sur des fonctions régulières ». C'est une propriété de concentration : l'image de toute boule bornée est relativement compacte. En dimension finie tout opérateur linéaire est compact ; en dimension infinie non (l'identité ne l'est pas).
> *Intuition physique* : résoudre $-f''=g$ revient à intégrer deux fois, ce qui atténue fortement les oscillations rapides de $g$.
> *Autre preuve* : $B^{-1}:\mathcal L^2\to\mathcal H^2$ est continu, et l'injection $\mathcal H^2(]0,L[)\hookrightarrow\mathcal L^2(]0,L[)$ est compacte (Rellich–Kondrachov).

### 3.4 Théorème spectral et fonctions propres

Le théorème spectral pour les opérateurs compacts auto-adjoints donne une base hilbertienne $(e_n)_{n\ge1}$ de vecteurs propres de $B^{-1}$, avec des valeurs propres $\mu_n>0$ ($\mu_n\to0$, $\mu_n\neq0$ car $B^{-1}$ est injectif). Comme $B^{-1}e_n=\mu_ne_n$ avec $e_n\in D(B)$, on a $Be_n=\lambda_ne_n$ avec $\lambda_n=1/\mu_n>0$ et $\lambda_n\to+\infty$.

Résolvons $-e''=\lambda e$, $e(0)=e(L)=0$, avec $\lambda>0$ : $e(x)=\kappa\sin(\sqrt\lambda x)$, et $e(L)=0$ impose $\sqrt\lambda\,L=n\pi$. Chaque valeur propre est **simple** (l'EDO est du second ordre avec $e(0)=0$ : l'espace des solutions est de dimension $1$). Normalisation : $\int_0^L\sin^2(k_nx)dx=L/2$.
$$\boxed{\lambda_n=k_n^2=\Big(\frac{n\pi}L\Big)^2,\qquad e_n(x)=\sqrt{\frac2L}\,\sin\Big(\frac{n\pi x}L\Big),\qquad \mathcal L^2(]0,L[)=\overline{\operatorname{Vect}(e_1,e_2,\dots)}.}$$

> [!warning]- Notation : deux « $k_n$ » dans les notes [notes Corde de Melde](<sources/Unified Science Fondamentale/Corde de Melde.md>)
> Dans les notes, $k_n$ désigne tantôt la valeur propre ($k_n=1/\mu_n$), tantôt le nombre d'onde $n\pi/L$. Ici : **valeur propre $\lambda_n$**, **nombre d'onde $k_n=n\pi/L$**, donc $\lambda_n=k_n^2$. De même, c'est $B=-\partial_x^2$ qui est positif, pas $\partial_x^2$ (qui est négatif).

> [!info]- Le lien avec la mécanique quantique
> Pour une particule dans une boîte infinie de longueur $L$, $\widehat H=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}=\frac{\hbar^2}{2m}B$ avec $\psi(0)=\psi(L)=0$ : mêmes fonctions propres $\psi_n=e_n$, énergies $E_n=\frac{\hbar^2\pi^2n^2}{2mL^2}$. C'est le **même problème spectral** que celui des modes de la corde ; la différence est physique : pour la corde les valeurs propres fixent les fréquences de vibration, pour la particule les niveaux d'énergie.
>
> | Propriété | Ce qu'elle garantit |
> |---|---|
> | Symétrie | valeurs propres réelles |
> | Auto-adjonction | théorie spectrale complète |
> | Compacité de l'inverse | spectre discret, multiplicités finies, seule accumulation possible à $+\infty$ |
> | Positivité | valeurs propres $>0$ |
>
> La combinaison explique mathématiquement pourquoi une corde fixée de longueur finie possède une suite **discrète** de modes propres qui forme une base complète de ses déformations admissibles.

> [!info]- Résumé : toute la chaîne logique
> 1. Définition de $B=-\partial_x^2$ avec conditions de Dirichlet, domaine $\mathcal H^2\cap\mathcal H^1_0$.
> 2. Intégration par parties : $B$ symétrique ; étude de $D(B^*)$ : $B$ auto-adjoint.
> 3. Construction de l'inverse par le noyau de Green $G$ (continu, donc de carré intégrable).
> 4. Compacité : $B^{-1}$ est Hilbert–Schmidt.
> 5. Théorème spectral : base hilbertienne $(e_n)$, $\lambda_n=(n\pi/L)^2$.

---

## 4. La corde libre : toute solution est une somme de modes

On étudie d'abord $\partial_t^2u=c^2\partial_x^2u$ avec $u(t,0)=u(t,L)=0$ et $u\in\mathcal C^2$.

### 4.1 Démonstration du théorème 1

Soit $q_n(t)=\langle e_n,u(t,\cdot)\rangle=\int_0^Lu(t,x)\,e_n(x)\,dx$ ($e_n$ est réelle). Ce n'est **pas** une hypothèse : ce sont les coordonnées de $u(t,\cdot)$ dans la base hilbertienne $(e_n)$. Donc
$$u(t,\cdot)=\sum_{n\ge1}q_n(t)\,e_n\quad\text{dans }\mathcal L^2(]0,L[),\qquad\|u(t,\cdot)\|^2=\sum_n|q_n(t)|^2 .$$

**L'équation de $q_n$.** Comme $u\in\mathcal C^2$ sur un compact, on dérive sous l'intégrale, puis on intègre deux fois par parties :
$$q_n''=\int_0^L\partial_t^2u\,e_n=c^2\int_0^L\partial_x^2u\,e_n=c^2\big[\partial_xu\,e_n-u\,e_n'\big]_0^L+c^2\int_0^Lu\,e_n''.$$
Le crochet est nul car $u$ et $e_n$ s'annulent aux bords. Comme $e_n''=-k_n^2e_n$ :
$$\boxed{q_n''+\omega_n^2q_n=0,\qquad\omega_n=ck_n=\frac{n\pi c}L.}\qquad\blacksquare$$

> [!info]- Où est la commutation ?
> Soit $P_nu=\langle e_n,u\rangle e_n$ le projecteur spectral de $B$. Le calcul ci-dessus se lit : $P_n$ commute avec $A=\partial_t^2+c^2B$, car $\langle e_n,Bu\rangle=\langle Be_n,u\rangle=\lambda_n\langle e_n,u\rangle$ (c'est exactement l'auto-adjonction). Donc $Au=0\iff A(P_nu)=0$ pour tout $n$ : l'EDP se **découple** en une infinité d'EDO.
> C'est la bonne version de ma piste : ce n'est pas $\partial_x$ qui commute **et** respecte les bords, c'est $B=-\partial_x^2$ avec son domaine ; et ce sont ses projecteurs spectraux qui diagonalisent le problème.

> [!info]- Conditions initiales : elles fixent les coefficients, pas la base
> La solution générale de $q_n''+\omega_n^2q_n=0$ est $q_n(t)=A_n\cos\omega_nt+B_n\sin\omega_nt$ ($A_n,B_n\in\mathbb C$). Avec $u(0,\cdot)=u_0$ et $\partial_tu(0,\cdot)=u_1$ :
> - $q_n(0)=\langle e_n,u_0\rangle$, donc $A_n=\langle e_n,u_0\rangle$ ;
> - $q_n'(0)=\langle e_n,u_1\rangle=B_n\omega_n$, donc $B_n=\langle e_n,u_1\rangle/\omega_n$.
>
> $$q_n(t)=\underbrace{\langle e_n,u_0\rangle}_{\text{position initiale}}\cos\omega_nt+\underbrace{\frac{\langle e_n,u_1\rangle}{\omega_n}}_{\text{vitesse initiale}}\sin\omega_nt.$$

> [!example]- Exemple : on écarte la corde suivant une parabole et on la lâche
> $u_0(x)=h\,\frac{4x(L-x)}{L^2}$, $u_1=0$. Alors $a_n=\langle e_n,u_0\rangle=\sqrt{\tfrac2L}\int_0^Lh\frac{4x(L-x)}{L^2}\sin\frac{n\pi x}L\,dx$. Avec $\int_0^Lx(L-x)\sin\frac{n\pi x}L\,dx=\frac{2L^3\,(1-(-1)^n)}{(n\pi)^3}$ :
> $$a_n=\frac{8\sqrt{2L}\,h}{n^3\pi^3}\big(1-(-1)^n\big),\qquad u(t,x)=\sum_{n\ge1}a_n\cos\Big(\frac{n\pi c}Lt\Big)\sqrt{\frac2L}\sin\Big(\frac{n\pi x}L\Big).$$
> 
> Les modes pairs ne sont pas excités (la parabole est symétrique par rapport au milieu de la corde, comme les modes impairs). Les coefficients décroissent en $1/n^3$ : la série converge très vite. *(Vérifié numériquement pour $n=1,2,3$.)*

### 4.2 Ce que « $g(t)f(x)$ » fait vraiment

> [!info]- Retour à la question initiale
> Si $u=g(t)f(x)$ vérifie $\partial_t^2u=c^2\partial_x^2u$, alors $\dfrac{g''}{c^2g}=\dfrac{f''}f$ ne peut dépendre ni de $t$ ni de $x$ : c'est une constante $-\lambda$. Donc $-f''=\lambda f$ avec $f(0)=f(L)=0$ : **$f$ est une fonction propre de $B$**, et $g''+c^2\lambda g=0$. La séparation de variables n'est donc pas un « tour de passe-passe » : c'est la recherche des vecteurs propres de $B$.
> Ce que la méthode seule ne montre pas : (i) que ces solutions séparées sont **toutes** les solutions de base (complétude : théorème spectral) ; (ii) que la solution générale est une **somme** et non un produit ; (iii) comment traiter des bords non homogènes ou un second membre (sections 5 et 6).

> [!info]- Lien avec les ondes progressives
> $\sin(k_nx)\cos(\omega_nt)=\tfrac12\big[\sin(k_n(x-ct))+\sin(k_n(x+ct))\big]$ : un mode propre est la superposition de deux ondes progressives de sens opposés (onde stationnaire). La solution de d'Alembert $\varphi(x-ct)+\psi(x+ct)$ redonne les mêmes solutions, mais il faut que les conditions aux bords imposent $\varphi,\psi$ impaires et $2L$-périodiques (prolongement impair de la section 2.3). Voilà pourquoi $(x-ct)^3$, qui est bien solution de $\square u=0$ mais ne vérifie pas les bords, n'est pas dans l'espace étudié.

---

## 5. La corde de Melde forcée : relèvement puis projection

Dans l'expérience, un vibreur agite l'extrémité $x=0$ : $u(t,0)=a\cos\Omega_0t$, $u(t,L)=0$. Les conditions aux limites ne sont plus **homogènes** : on ne peut pas développer $u$ sur la base $(e_n)$ terme à terme, car chaque $e_n$ s'annule aux bords et ce n'est pas le cas de $u$.

### 5.1 Le relèvement

> [!question]- Pourquoi poser $v=u-a\cos(\Omega_0t)\,(1-x/L)$ ?
> C'est une astuce essentielle : **transformer des conditions aux limites non homogènes en conditions homogènes.** Pour utiliser la base des sinus, la fonction développée doit s'annuler aux deux extrémités. On construit donc une fonction auxiliaire (un *relèvement*)
> $$w(t,x)=a\cos(\Omega_0t)\Big(1-\frac xL\Big),\qquad w(t,0)=a\cos\Omega_0t\ (=u(t,0)),\quad w(t,L)=0\ (=u(t,L)).$$
> 
> On pose $v=u-w$ ; alors $v(t,0)=v(t,L)=0$.
> 
> **Pourquoi affine en $x$ ?** C'est le choix le plus simple (une droite qui relie les deux déplacements imposés) et il a l'avantage $\partial_x^2w=0$. Le choix **n'est pas unique** : toute $w$ vérifiant les mêmes bords convient ; la solution $u=v+w$ est la même, seule la décomposition change.
> **À retenir :** la transformation $u\mapsto v$ ne sert pas à séparer les variables $t$ et $x$. Elle sert à **homogénéiser** les conditions aux limites. C'est ensuite le théorème spectral qui découple l'EDP.

### 5.2 L'équation de $v$

On remplace $u=v+w$ dans $u_{tt}+2\gamma u_t-c^2u_{xx}=0$ :
$$v_{tt}+2\gamma v_t-c^2v_{xx}=-w_{tt}-2\gamma w_t+c^2w_{xx}.$$
Avec $w_t=-a\Omega_0\sin(\Omega_0t)(1-\frac xL)$, $w_{tt}=-a\Omega_0^2\cos(\Omega_0t)(1-\frac xL)$, $w_{xx}=0$ :
$$\boxed{v_{tt}+2\gamma v_t-c^2v_{xx}=a\big(\Omega_0^2\cos\Omega_0t+2\gamma\Omega_0\sin\Omega_0t\big)\Big(1-\frac xL\Big),\qquad v(t,0)=v(t,L)=0.}$$

> [!warning]- Remarque sur le second membre
> Le terme en $\sin$ provient **de l'amortissement** : si $\gamma=0$ il disparaît. C'est le relèvement qui produit un second membre : la corde « voit » le vibreur comme une force répartie sur toute sa longueur.

### 5.3 La projection (sans dériver la série terme à terme)

Soit $q_n(t)=\langle e_n,v(t,\cdot)\rangle$. En projetant l'équation sur $e_n$, le terme $\langle e_n,v_{xx}\rangle$ se traite par deux intégrations par parties (les crochets sont nuls car $v$ et $e_n$ s'annulent aux bords) :
$$\langle e_n,v_{xx}\rangle=\big[e_n\,v_x-e_n'\,v\big]_0^L+\langle e_n'',v\rangle=-k_n^2q_n.$$
On obtient, **sans** avoir besoin de dériver une série terme à terme,
$$\boxed{q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t),\qquad F_n(t)=a\,\big(\Omega_0^2\cos\Omega_0t+2\gamma\Omega_0\sin\Omega_0t\big)\,I_n,\quad I_n=\Big\langle e_n,\,1-\frac xL\Big\rangle.}$$

> [!info]- Calcul détaillé de $I_n$
> $$I_n=\sqrt{\frac2L}\Big[\int_0^L\sin(k_nx)\,dx-\frac1L\int_0^Lx\sin(k_nx)\,dx\Big].$$
> 
> Première intégrale : $\int_0^L\sin(k_nx)dx=\dfrac{1-\cos(k_nL)}{k_n}$.
> Seconde (par parties) : $\int_0^Lx\sin(k_nx)dx=\Big[-\dfrac{x\cos k_nx}{k_n}\Big]_0^L+\dfrac1{k_n}\int_0^L\cos(k_nx)dx=-\dfrac{L\cos(k_nL)}{k_n}+\dfrac{\sin(k_nL)}{k_n^2}$.
> Or $k_nL=n\pi$, donc $\cos(k_nL)=(-1)^n$ et $\sin(k_nL)=0$ :
> $$I_n=\sqrt{\frac2L}\Big[\frac{1-(-1)^n}{k_n}+\frac{(-1)^n}{k_n}\Big]=\sqrt{\frac2L}\,\frac1{k_n}=\frac{\sqrt{2L}}{n\pi}.$$

On pose donc
$$F_n^0\doteq a\,\frac{\sqrt{2L}}{n\pi},\qquad \boxed{F_n(t)=F_n^0\big(\Omega_0^2\cos\Omega_0t+2\gamma\Omega_0\sin\Omega_0t\big).}$$

> [!success] Ce qu'on a obtenu
> Une EDP forcée est devenue une suite d'**oscillateurs amortis forcés indépendants**, de pulsation propre $\omega_n=n\pi c/L$, de même amortissement $\gamma$, et de forçage $F_n\propto1/n$. Ils sont indépendants parce que $B$ est diagonal dans la base $(e_n)$.

> [!info]- Conditions initiales de $v$ et convergence de la série
> - $v(0,x)=u_0(x)-a(1-x/L)$ et $\partial_tv(0,x)=u_1(x)$ (car $\partial_tw(0,x)=0$). Donc $q_n(0)=\langle e_n,u_0\rangle-aI_n$ et $q_n'(0)=\langle e_n,u_1\rangle$.
> - Pour qu'une solution $\mathcal C^2$ existe, les données doivent vérifier des **conditions de compatibilité** (par exemple $u_0(0)=a$, $u_0(L)=0$, $u_1(0)=0$) : un vibreur qui démarre en $a$ sur une corde plate est incompatible.
> - Convergence : on verra que $q_n=O(1/n^3)$ (car $F_n^0\sim1/n$ et $|\underline H_n|\sim1/\omega_n^2\sim1/n^2$). Donc $\sum q_ne_n$ converge normalement. La série dérivée deux fois en $x$ converge en revanche seulement dans $\mathcal L^2$ (et pas uniformément), car $v_{xx}(t,0)=u_{xx}(t,0)=\big(\partial_t^2u+2\gamma\partial_tu\big)/c^2=-a\big(\Omega_0^2\cos\Omega_0t+2\gamma\Omega_0\sin\Omega_0t\big)/c^2\neq0$ en général, alors que chaque $e_n''$ s'annule en $0$ : c'est pourquoi la méthode par **projection** est plus sûre que la dérivation terme à terme.

---

## 6. Résoudre l'oscillateur modal $q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t)$

Dans cette section $n$ est fixé. On écrit $L_n=\dfrac{d^2}{dt^2}+2\gamma\dfrac d{dt}+\omega_n^2$ (opérateur **linéaire à coefficients réels**) et on cherche **toutes** les solutions réelles de
$$L_nq=F_n,\qquad F_n(t)=F_n^0\big(\Omega_0^2\cos\Omega_0t+2\gamma\Omega_0\sin\Omega_0t\big).\tag{E}$$
Le polynôme caractéristique est $p(r)=r^2+2\gamma r+\omega_n^2$. Le fait clé, utilisé partout ensuite :
$$\boxed{L_n\,e^{rt}=p(r)\,e^{rt}\qquad(r\in\mathbb C).}$$
Autrement dit **les exponentielles sont des vecteurs propres de $L_n$**.

### 6.1 Structure de l'ensemble des solutions

> [!success] Proposition 3
> L'ensemble des solutions de (E) est un espace affine de dimension $2$ : $\ q=q_p+q_h$, où $q_p$ est une solution **quelconque** et $q_h$ décrit $\ker L_n$, qui est de dimension $2$.

*Preuve.* $L_n$ est linéaire, donc la différence de deux solutions est dans $\ker L_n$. Par Cauchy–Lipschitz (EDO linéaire à coefficients continus), pour tout $(q_0,v_0)$ il existe une unique solution globale de $L_nq=0$ avec $q(0)=q_0$, $q'(0)=v_0$ : l'application $q\mapsto(q(0),q'(0))$ est un isomorphisme de $\ker L_n$ sur $\mathbb R^2$. $\blacksquare$

**Solutions homogènes.** $e^{rt}$ est solution ssi $p(r)=0$. Le discriminant réduit est $\gamma^2-\omega_n^2$.

| Régime | Racines | Solution réelle générale de $L_nq=0$ ($A,B\in\mathbb R$) |
|---|---|---|
| sous-amorti $\gamma<\omega_n$ | $r_\pm=-\gamma\pm i\Omega_{n,d}$, $\ \Omega_{n,d}=\sqrt{\omega_n^2-\gamma^2}$ | $e^{-\gamma t}\big[A\cos(\Omega_{n,d}t)+B\sin(\Omega_{n,d}t)\big]$ |
| critique $\gamma=\omega_n$ | $r=-\gamma$ (double) | $(A+Bt)\,e^{-\gamma t}$ |
| sur-amorti $\gamma>\omega_n$ | $r_\pm=-\gamma\pm\sqrt{\gamma^2-\omega_n^2}<0$ | $A\,e^{r_+t}+B\,e^{r_-t}$ |
| non amorti $\gamma=0$ | $r=\pm i\omega_n$ | $A\cos\omega_nt+B\sin\omega_nt$ |

> [!info]- Justification des trois régimes
> - Racines distinctes : $e^{r_+t}$, $e^{r_-t}$ sont indépendantes, donc forment une base de $\ker L_n$ (dimension 2).
> - Racine double : $L_n(te^{rt})=\big(p(r)\,t+p'(r)\big)e^{rt}=0$ car $p(r)=p'(r)=0$.
> - Racines complexes conjuguées : les solutions complexes $e^{r_\pm t}$ ont pour parties réelle et imaginaire $e^{-\gamma t}\cos\Omega_{n,d}t$ et $\pm e^{-\gamma t}\sin\Omega_{n,d}t$ (c'est exactement le principe « $L_n$ réel donc $L_n\Re=\Re L_n$ », section 6.3). Et $e^{-\gamma t}(C_1\cos+C_2\sin)=e^{-\gamma t}\big[\tfrac{C_1-iC_2}2e^{i\Omega t}+\tfrac{C_1+iC_2}2e^{-i\Omega t}\big]$.
> - Comme $\omega_n=n\pi c/L\to\infty$, **seuls un nombre fini de modes** ne sont pas sous-amortis : pour tout $n>\gamma L/(\pi c)$, on est dans le régime sous-amorti.

> [!question]- Ma piste : les fonctions propres de $L_n$ (corrigée)
> *« On cherche les fonctions propres de $L_n$ : $L_nf=\lambda f$, soit $f''+2\gamma f'+(\omega_n^2-\lambda)f=0$... »* L'équation caractéristique est $r^2+2\gamma r+(\omega_n^2-\lambda)=0$, de discriminant $\Delta=4\big(\gamma^2-\omega_n^2+\lambda\big)=4\gamma^2\big(1-\frac{\omega_n^2}{\gamma^2}+\frac\lambda{\gamma^2}\big)$. On retrouve les trois cas selon le signe de $\Delta$ (avec $\omega^2:=\omega_n^2-\lambda-\gamma^2$ pour $\Delta<0$) : c'est le tableau ci-dessus avec $\omega_n^2$ remplacé par $\omega_n^2-\lambda$. Pour $\lambda=0$ on retrouve exactement l'équation homogène $L_nf=0$.
> **Ce qu'il faut en retenir.** $L_n$ n'est pas auto-adjoint (à cause du terme en $\gamma\frac d{dt}$), et sur $\mathbb R$ ses « vecteurs propres » sont **toutes** les exponentielles $e^{rt}$ avec la valeur propre $p(r)$, ce qui est la propriété de tout opérateur commutant avec les translations. Une solution de $L_nq=F_n$ s'obtient alors par un **translaté** de $\ker L_n$ par une solution particulière : $q=q_p+q_h$.
> *(Dans ma version brouillonne [notes Corde de Melde](<sources/Unified Science Fondamentale/Corde de Melde.md>) il y avait deux coquilles : `lambda` sans barre oblique, et `e{i\omega t}` sans `^`.)*

### 6.2 Première approche : chercher $q_p$ sans nombres complexes

Le second membre $F_n$ est dans le plan $\mathcal P_{\Omega_0}=\operatorname{Vect}(\cos\Omega_0t,\sin\Omega_0t)$, qui est **stable** par $\frac d{dt}$ (car $\frac d{dt}\cos=-\Omega_0\sin$, $\frac d{dt}\sin=\Omega_0\cos$), donc stable par $L_n$. On cherche $q_p=A\cos\Omega_0t+B\sin\Omega_0t$. Comme $q_p''=-\Omega_0^2q_p$ :
$$L_nq_p=\big[(\omega_n^2-\Omega_0^2)A+2\gamma\Omega_0B\big]\cos\Omega_0t+\big[(\omega_n^2-\Omega_0^2)B-2\gamma\Omega_0A\big]\sin\Omega_0t .$$
On identifie avec $F_n=F_c\cos+F_s\sin$, $F_c=F_n^0\Omega_0^2$, $F_s=2\gamma\Omega_0F_n^0$ :
$$\begin{pmatrix}\omega_n^2-\Omega_0^2&2\gamma\Omega_0\\-2\gamma\Omega_0&\omega_n^2-\Omega_0^2\end{pmatrix}\begin{pmatrix}A\\B\end{pmatrix}=\begin{pmatrix}F_c\\F_s\end{pmatrix}.$$
Son déterminant est $\Delta_n=(\omega_n^2-\Omega_0^2)^2+4\gamma^2\Omega_0^2$ (non nul dès que $\gamma>0$), d'où
$$A=\frac{(\omega_n^2-\Omega_0^2)F_c-2\gamma\Omega_0F_s}{\Delta_n},\qquad B=\frac{2\gamma\Omega_0F_c+(\omega_n^2-\Omega_0^2)F_s}{\Delta_n}.$$
Ça marche, mais les formules sont opaques : on ne voit ni l'amplitude, ni la phase, ni la structure. La section suivante explique **pourquoi** et **comment** les nombres complexes rendent ce calcul transparent.

### 6.3 Pourquoi passer par le monde complexe : en quatre temps

**Temps 1 : la matrice ci-dessus est un nombre complexe déguisé.** Elle s'écrit $M=(\omega_n^2-\Omega_0^2)\,I+2\gamma\Omega_0\,J$ avec $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $J^2=-I$. L'ensemble $\{aI+bJ\}$ est **commutatif**, stable par produit, et tout élément non nul y est inversible : c'est un **corps isomorphe à $\mathbb C$** (avec $J\leftrightarrow i$ ou $-i$). Résoudre $M\binom AB=\binom{F_c}{F_s}$ revient donc à **diviser** dans $\mathbb C$. Concrètement, on associe à $q=A\cos\Omega_0t+B\sin\Omega_0t$ le nombre complexe $z=A-iB$, de sorte que
$$q=\Re\big(z\,e^{i\Omega_0t}\big).$$

> [!info]- Preuve que $\frac d{dt}$ devient la multiplication par $i\Omega_0$
> $\frac d{dt}q=-A\Omega_0\sin+B\Omega_0\cos$. D'autre part $i\Omega_0z=i\Omega_0(A-iB)=\Omega_0B+i\Omega_0A$ et $\Re\big((\Omega_0B+i\Omega_0A)(\cos+i\sin)\big)=\Omega_0B\cos-\Omega_0A\sin$. Les deux coïncident. Donc sur le plan $\mathcal P_{\Omega_0}\simeq\mathbb C$, $\frac d{dt}\equiv i\Omega_0$ et $L_n\equiv p(i\Omega_0)=\omega_n^2-\Omega_0^2+2i\gamma\Omega_0$. De même $F_n=F_c\cos+F_s\sin$ correspond à $\underline F=F_c-iF_s=F_n^0(\Omega_0^2-2i\gamma\Omega_0)$.

**Temps 2 : les exponentielles sont les vecteurs propres, le cosinus ne l'est pas.** Dans la base $(\cos,\sin)$, la dérivation est la matrice de rotation-homothétie $\begin{pmatrix}0&\Omega_0\\-\Omega_0&0\end{pmatrix}$ (agissant sur les coordonnées $(A,B)$) : elle n'a **aucune valeur propre réelle**, donc aucun vecteur propre réel. Sur $\mathbb C$ elle se diagonalise, avec vecteurs propres $e^{\pm i\Omega_0t}$ et valeurs propres $\pm i\Omega_0$. C'est pour cela que **le cosinus n'est pas vecteur propre de $\partial_t$ mais l'exponentielle complexe l'est**. Cela vaut pour tout opérateur qui commute avec les translations $\tau_a$ : on a $\tau_ae^{i\Omega t}=e^{-i\Omega a}e^{i\Omega t}$, et c'est la raison profonde de la transformée de Fourier (section 8).

> [!info]- L'illustration classique : le couplage réel disparaît
> Dans le monde réel : $\frac d{dx}\cos x=-\sin x$ et $\frac d{dx}\sin x=\cos x$ ; la dérivation **couple** les deux fonctions :
> $$\frac d{dx}\begin{pmatrix}\cos x\\\sin x\end{pmatrix}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}\cos x\\\sin x\end{pmatrix}.$$
> 
> Dans le monde complexe, avec $e^{ix}=\cos x+i\sin x$ : $\frac d{dx}e^{ix}=i\,e^{ix}$, un simple facteur. De même, la transformée de Fourier envoie $f^{(q)}$ sur $(i\sigma\xi)^q\tilde f$ : un opérateur différentiel devient une multiplication.
>
> | Monde réel | Monde complexe |
> |:---:|:---:|
> | $\cos,\ \sin$ | $e^{ix}$ |
> | Les opérations couplent les fonctions | Les opérations deviennent algébriques |

**Temps 3 : le retour au réel est légitime parce que $L_n$ est réel.** $L_n$ est à coefficients réels, donc $L_nC=CL_n$ (le conjugué d'une dérivée est la dérivée du conjugué), d'où, avec $\Re=\frac{\mathrm{id}+C}2$ :
$$\boxed{L_n\Re=\Re L_n,\qquad L_n\Im=\Im L_n.}$$

> [!info]- Conséquence : si $L_n\underline q=\underline F$ alors $L_n(\Re\underline q)=\Re\underline F$
> $L_n(\Re\underline q)=\Re(L_n\underline q)=\Re\underline F$ et de même pour $\Im$. Donc si le second membre réel est $F_n=\Re\underline F_n$, il suffit de résoudre dans $\mathbb C$ avec $\underline F_n$ puis de prendre la partie réelle. Le problème complexe n'est qu'un **outil** : la solution physique reste $\Re\underline q_n$.
> De même $L_n^{-1}$, quand il existe, commute avec $C$ : $L_n^{-1}C=CL_n^{-1}$ (si $g=L_nf$ alors $Cg=L_n(Cf)$, donc $L_n^{-1}(Cg)=Cf=CL_n^{-1}g$). Sur la transformée de Fourier cela se traduit par la symétrie hermitienne du symbole (théorème 6) : $\tilde H(-\xi)=\overline{\tilde H(\xi)}$.
> **Interprétation :** l'opérateur différentiel et son inverse agissent indépendamment sur les parties réelle et imaginaire ; ils ne les mélangent pas dans le domaine temporel, même si la représentation fréquentielle $\tilde H$ a une partie imaginaire non nulle.

**Temps 4 : la complexification ne change pas le problème physique.** On remplace un espace réel où l'opération « dériver » est une rotation non diagonalisable, par un espace complexe où elle est diagonale. On « choisit simplement un espace mathématique dans lequel les opérateurs sont plus faciles à manipuler ».

### 6.4 La solution particulière

> [!success] Théorème 4 (solution particulière en régime forcé)
> Soit $\gamma>0$ (ou $\gamma=0$ et $\Omega_0\neq\omega_n$). Posons
> $$\underline H_n(\Omega_0)=\frac1{\omega_n^2-\Omega_0^2+2i\gamma\Omega_0}=\frac1{p(i\Omega_0)},\qquad \underline F_n(t)=\underline F_{n,\Omega_0}\,e^{i\Omega_0t},\quad\underline F_{n,\Omega_0}=F_n^0\,(\Omega_0^2-2i\gamma\Omega_0).$$
> 
> Alors $F_n=\Re\,\underline F_n$ et $\ \boxed{q_{n,p}(t)=\Re\big(\underline H_n(\Omega_0)\,\underline F_n(t)\big)}$ est une solution de $L_nq=F_n$.

*Preuve.* $\Re\big[(\Omega_0^2-2i\gamma\Omega_0)(\cos+i\sin)\big]=\Omega_0^2\cos+2\gamma\Omega_0\sin$, donc $F_n=\Re\underline F_n$. Puis $L_n\big(\underline H_n\underline F_n\big)=\underline H_n\,p(i\Omega_0)\,\underline F_n=\underline F_n$ (propriété des exponentielles), et on prend la partie réelle grâce à $L_n\Re=\Re L_n$ : $L_nq_{n,p}=\Re\underline F_n=F_n$. $\blacksquare$

**Module, phase, forme réelle.** Avec $\Delta_n=(\omega_n^2-\Omega_0^2)^2+4\gamma^2\Omega_0^2$ :
$$|\underline H_n|=\frac1{\sqrt{\Delta_n}},\quad\arg\underline H_n=-\operatorname{atan2}\big(2\gamma\Omega_0,\ \omega_n^2-\Omega_0^2\big),\qquad|\underline F_{n,\Omega_0}|=F_n^0\,\Omega_0\sqrt{\Omega_0^2+4\gamma^2},\quad\arg\underline F_{n,\Omega_0}=-\arctan\frac{2\gamma}{\Omega_0}.$$
Donc
$$\boxed{q_{n,p}(t)=Q_n\cos(\Omega_0t+\varphi_n),\qquad Q_n=a\frac{\sqrt{2L}}{n\pi}\;\frac{\Omega_0\sqrt{\Omega_0^2+4\gamma^2}}{\sqrt{(\omega_n^2-\Omega_0^2)^2+4\gamma^2\Omega_0^2}},\quad\varphi_n=-\operatorname{atan2}\big(2\gamma\Omega_0,\omega_n^2-\Omega_0^2\big)-\arctan\frac{2\gamma}{\Omega_0}.}$$

> [!warning]- Correction importante : le facteur $\Omega_0$ dans $|\underline F_{n,\Omega_0}|$
> Les notes donnaient $|\underline F_{n,\Omega_0}|=F_n^0\sqrt{\Omega_0^2+4\gamma^2}$ et donc une amplitude en $\sqrt{(\Omega_0^2+4\gamma^2)/\Delta_n}$. C'est faux : $\Omega_0^2-2i\gamma\Omega_0=\Omega_0(\Omega_0-2i\gamma)$ a pour module $\Omega_0\sqrt{\Omega_0^2+4\gamma^2}$. **Test de cohérence** : pour $\gamma=0$ on doit retrouver $q_{n,p}=\frac{F_n^0\Omega_0^2}{\omega_n^2-\Omega_0^2}\cos\Omega_0t$ (substituer $q=\kappa\cos\Omega_0t$ dans $q''+\omega_n^2q=F_n^0\Omega_0^2\cos\Omega_0t$) ; la formule des notes donnerait $F_n^0\Omega_0/|\omega_n^2-\Omega_0^2|$, qui n'est même pas homogène. De plus le « $\operatorname{sgn}(n)$ » dans $\arg\underline F$ est inutile ($n>0$) et les cas $\Omega_0<0$ ne servent pas ($\Omega_0>0$).
> *Vérification numérique :* intégration de l'EDO et comparaison avec la formule ; et, pour $\gamma=0$, la série modale $\sum q_n e_n+w$ coïncide avec la solution exacte $u=a\cos(\Omega_0t)\,\dfrac{\sin(k(L-x))}{\sin(kL)}$, $k=\Omega_0/c$ (écart $<10^{-11}$).

> [!info]- Les parties réelle et imaginaire (forme développée des notes, vérifiée)
> $$\Re\underline H_n=\frac{\omega_n^2-\Omega_0^2}{\Delta_n},\qquad\Im\underline H_n=\frac{-2\gamma\Omega_0}{\Delta_n}.$$
> 
> Pour $\underline F_n(t)=\underline F_{n,\Omega_0}e^{i\Omega_0t}$ : $\Re\underline F_n(t)=F_n^0(\Omega_0^2\cos\Omega_0t+2\gamma\Omega_0\sin\Omega_0t)=F_n(t)$ et $\Im\underline F_n(t)=F_n^0(\Omega_0^2\sin\Omega_0t-2\gamma\Omega_0\cos\Omega_0t)$. Alors
> $$\Re\underline q_n=\Re\underline H_n\,\Re\underline F_n-\Im\underline H_n\,\Im\underline F_n,\qquad\Im\underline q_n=\Re\underline H_n\,\Im\underline F_n+\Im\underline H_n\,\Re\underline F_n,$$
> 
> et $q_{n,p}=\Re\underline q_n$. On retrouve les coefficients $A,B$ du système réel $2\times2$ (section 6.2) : le calcul complexe ne fait que redonner, de façon structurée, ce système. *(Vérifié : écart $\sim10^{-15}$.)*

> [!warning]- Correction de vocabulaire : « filtre passe-bas qui garde les modes proches de $\Omega_0$ »
> Les notes disaient que $\underline H_n(\Omega_0)$ « est un filtre passe-bas, c'est-à-dire qu'il garde les modes proches de la fréquence d'oscillation de l'extrémité ». Ce sont **deux** phénomènes distincts :
> - **Passe-bas** (en fonction de $\Omega_0$, à $n$ fixé) : $|\underline H_n|\to1/\omega_n^2$ quand $\Omega_0\to0$ et $|\underline H_n|\sim1/\Omega_0^2$ quand $\Omega_0\to\infty$. Une excitation rapide est peu transmise.
> - **Résonance** (en fonction de $n$, à $\Omega_0$ fixé) : $\Delta_n$ est minimal pour $\omega_n\approx\Omega_0$. Quand $\gamma\ll\omega_n$, $|\underline H_n|$ présente un pic de largeur $\sim\gamma$ autour de $\omega_n$ : **le mode $n$ le plus proche de $\Omega_0$ domine**, ce qui est la sélection « on voit $n$ fuseaux » de l'expérience. L'amortissement borne la hauteur du pic : à la résonance $\Omega_0=\omega_n$, $Q_n=F_n^0\sqrt{\omega_n^2+4\gamma^2}/(2\gamma)\approx F_n^0\omega_n/(2\gamma)$.

> [!info]- Résonance sans amortissement ($\gamma=0$, $\Omega_0=\omega_n$)
> Si $p(i\Omega_0)=0$ le calcul précédent est impossible. Alors $L_n\big(te^{rt}\big)=\big(p(r)t+p'(r)\big)e^{rt}$ avec $p(r)=0$ donne $L_n(te^{i\Omega_0t})=p'(i\Omega_0)e^{i\Omega_0t}=2i\Omega_0e^{i\Omega_0t}$. Pour $F_n=F_n^0\Omega_0^2\cos\Omega_0t=\Re(F_n^0\Omega_0^2e^{i\Omega_0t})$ :
> $$q_{n,p}(t)=\Re\Big(\frac{F_n^0\Omega_0^2}{2i\Omega_0}\,t\,e^{i\Omega_0t}\Big)=\frac{F_n^0\,\Omega_0}2\,t\sin\Omega_0t,$$
> 
> amplitude qui croît linéairement : le modèle sans frottement ne décrit plus la réalité, et $\gamma>0$ devient indispensable. (On vérifie : $q=\kappa t\sin\Omega_0t$ donne $q''+\Omega_0^2q=2\kappa\Omega_0\cos\Omega_0t$.)

### 6.5 Toutes les solutions, et les conditions initiales

Par la proposition 3, $q_n=q_{n,p}+q_{n,h}$. Pour $\gamma<\omega_n$ :
$$\boxed{q_n(t)=\underbrace{Q_n\cos(\Omega_0t+\varphi_n)}_{\text{régime forcé permanent}}+\underbrace{e^{-\gamma t}\big[A_n\cos(\Omega_{n,d}t)+B_n\sin(\Omega_{n,d}t)\big]}_{\text{régime transitoire}}}$$
Avec $q_n(0)=q_{n,0}$ et $q_n'(0)=v_{n,0}$ (pour Melde : $q_{n,0}=\langle e_n,u_0\rangle-aI_n$ et $v_{n,0}=\langle e_n,u_1\rangle$, voir 5.3) :
$$A_n=q_{n,0}-Q_n\cos\varphi_n,\qquad B_n=\frac{v_{n,0}+\Omega_0Q_n\sin\varphi_n+\gamma A_n}{\Omega_{n,d}}.$$

> [!info]- Démonstration des constantes
> En $t=0$ : $q_{n,0}=Q_n\cos\varphi_n+A_n$. En dérivant, $q_n'(t)=-\Omega_0Q_n\sin(\Omega_0t+\varphi_n)+e^{-\gamma t}\big[-\gamma A_n\cos-\gamma B_n\sin-A_n\Omega_{n,d}\sin+B_n\Omega_{n,d}\cos\big]$, donc $v_{n,0}=-\Omega_0Q_n\sin\varphi_n-\gamma A_n+\Omega_{n,d}B_n$, d'où $B_n$. Le tout est la solution **unique** du problème de Cauchy (Cauchy–Lipschitz). *(Vérifié en comparant à une intégration numérique : écart $\sim10^{-12}$.)*

> [!info]- Ce que la méthode complexe donne et ne donne pas
> La méthode complexe fournit le **régime permanent** $q_{n,p}$ ; la solution complète ajoute le régime libre, fixé par les conditions initiales et amorti en $e^{-\gamma t}$. Donc
> $$\lim_{t\to+\infty}\big[q_n(t)-Q_n\cos(\Omega_0t+\varphi_n)\big]=0\qquad(\gamma>0).$$
> 
> À long terme il ne reste que le régime forcé. La formule ci-dessus suppose $0<\gamma<\omega_n$ ; pour $\gamma=0$ le transitoire ne décroît pas, et pour $\gamma\ge\omega_n$ sa forme est celle du tableau 6.1 (au plus un nombre fini de modes).

> [!success] Reconstruction de la corde
> $$u(t,x)=\underbrace{a\cos(\Omega_0t)\Big(1-\frac xL\Big)}_{\text{mouvement imposé aux bords}}+\underbrace{\sum_{n\ge1}q_n(t)\,e_n(x)}_{\text{déformation à bords fixes}}.$$
> Le mouvement est séparé en une partie imposée par le vibreur et une partie développée sur les modes propres.

### 6.6 Le point de vue temporel : fonction de Green et convolution

L'équation $L_nG=\delta$ (réponse impulsionnelle) a pour solution causale, dans le cas sous-amorti,
$$G(t)=\theta(t)\,e^{-\gamma t}\,\frac{\sin(\Omega_{n,d}t)}{\Omega_{n,d}}.$$
(En effet $G(0)=0$ et $G'(0^+)=1$ : le saut de $G'$ en $0$ vaut $1$, ce qui donne $\delta$ dans $G''$.) La réponse à un forçage $F$ coupé avant $0$ et à état initial nul est $q=G\star F$.

> [!info]- Retrouver le régime permanent par convolution
> Pour $F(s)=\Re\big(\underline F e^{i\Omega_0s}\big)$ allumé à $s=0$ :
> $$q(t)=\int_0^tG(t-s)F(s)\,ds=\Re\Big[\underline Fe^{i\Omega_0t}\int_0^tG(\tau)e^{-i\Omega_0\tau}d\tau\Big]=\Re\Big[\underline Fe^{i\Omega_0t}\Big(\hat G(\Omega_0)-\int_t^\infty G(\tau)e^{-i\Omega_0\tau}d\tau\Big)\Big].$$
> 
> Or $\hat G(\Omega_0)=\int_0^\infty G(\tau)e^{-i\Omega_0\tau}d\tau=\dfrac1{2i\Omega_{n,d}}\Big[\dfrac1{\gamma+i\Omega_0-i\Omega_{n,d}}-\dfrac1{\gamma+i\Omega_0+i\Omega_{n,d}}\Big]=\dfrac1{(\gamma+i\Omega_0)^2+\Omega_{n,d}^2}=\dfrac1{\omega_n^2-\Omega_0^2+2i\gamma\Omega_0}=\underline H_n(\Omega_0).$
> **La fonction de transfert $\underline H_n$ est la transformée de Fourier de la réponse impulsionnelle.** Le premier terme redonne $\Re(\underline H_n\underline F_n)$ (régime permanent), et le second, en $O(e^{-\gamma t})$, est une solution de l'équation homogène : c'est le transitoire. *(Vérifié numériquement : $\hat G(\Omega_0)=\underline H_n(\Omega_0)$ et $G\star F$ = régime permanent à $10^{-10}$.)*

---

## 7. La transformée de Fourier $\mathcal F_{\alpha,\sigma}$ et toutes ses propriétés

Pourquoi la transformée de Fourier ici ? Parce qu'elle fait **rigoureusement** ce que la section 6.3 a fait à la main : elle diagonalise les opérateurs qui commutent avec les translations (dérivation, $L_n$, convolutions), et ses vecteurs propres sont les exponentielles complexes. Ce passage au monde complexe n'est pas un changement de problème physique mais de représentation : il transforme dérivation, translation et dilatation en opérations algébriques simples.

### 7.1 Définition

> [!success] Définition (transformation de Fourier $\mathcal F_{\alpha,\sigma}$)
> Soient $\sigma>0$, $\alpha\in\mathbb C^*$ et $\beta$ tel que $\sigma=2\pi\alpha\beta$. Pour tout $f\in\mathcal L^1(\mathbb R)$ :
> $$\mathcal F[f](x)=\tilde f(x)=\alpha\int_{\mathbb R}f(s)\,e^{-i\sigma xs}\,ds\qquad\text{et}\qquad\mathcal F^{-1}[f](x)=\beta\int_{\mathbb R}f(s)\,e^{+i\sigma xs}\,ds.$$

> [!info]- Pourquoi $\sigma=2\pi\alpha\beta$ ? Conventions usuelles, inversion, et $\mathcal F^2$
> - **Inversion.** Formellement $\mathcal F^{-1}\mathcal F f(x)=\alpha\beta\int\!\!\int f(t)e^{-i\sigma yt}e^{i\sigma xy}\,dt\,dy=\alpha\beta\int f(t)\frac{2\pi}\sigma\,\delta(x-t)\,dt=\frac{2\pi\alpha\beta}\sigma f(x)=f(x)$, en utilisant $\int e^{i\sigma y(x-t)}dy=\frac{2\pi}\sigma\delta(x-t)$. C'est exactement la condition $\sigma=2\pi\alpha\beta$ (rigoureusement : théorème d'inversion sur $\mathcal S$, puis sur $\mathcal L^1$ si $\tilde f\in\mathcal L^1$).
> - **Conventions courantes.** $(\alpha,\sigma)=(1,1)$ : $\beta=\frac1{2\pi}$ ; $(\alpha,\sigma)=(1,2\pi)$ : $\beta=1$ (fréquence ordinaire $\nu$) ; $\alpha=\beta=\sqrt{\sigma/2\pi}$ : convention **unitaire** (Plancherel).
> - **Carré de $\mathcal F$.** On a (voir 7.3) $\alpha\mathcal F^{-1}=\beta\Pi\mathcal F$, donc $\mathcal F^2=\frac\alpha\beta\,\Pi$. L'égalité $\mathcal F^2=\Pi$ **n'est vraie que si $\alpha=\beta$** (cas unitaire) : elle ne fait pas partie de la définition générale.

### 7.2 Comment $\mathcal F$ agit sur les transformations usuelles

Dans le monde réel les fonctions usuelles subissent des transformations (translation, symétrie, dilatation...). On regarde donc d'abord ce que $\mathcal F_{\alpha,\sigma}$ fait à une transformation. Soit $a\in\mathbb R$ et $\lambda\in\mathbb R^*$.

> [!info]- Démonstrations (changements de variable)
> **Translation.** $\alpha\int f(s-a)e^{-i\sigma xs}ds=\alpha\int f(u)e^{-i\sigma x(u+a)}du=e^{-i\sigma ax}\tilde f(x)$, donc $\mathcal F[f(\cdot-a)](x)=e^{-i\sigma ax}\tilde f(x)$.
> **Modulation.** $\alpha\int f(s)e^{i\sigma sa}e^{-i\sigma xs}ds=\alpha\int f(s)e^{-i\sigma(x-a)s}ds=\tilde f(x-a)$.
> **Dilatation.** Avec $s=\lambda u$, $ds=\lambda\,du$, et **attention au changement de bornes si $\lambda<0$** (les bornes $\pm\infty$ s'échangent, ce qui introduit le signe) : $\alpha\int f(s/\lambda)e^{-i\sigma xs}ds=\alpha\operatorname{sgn}(\lambda)\lambda\int f(u)e^{-i\sigma\lambda xu}du=|\lambda|\,\tilde f(\lambda x)$.
> **Réflexion** (le cas $\lambda=-1$ ; dans les notes il y avait « $\lambda=1$ », coquille) : $\mathcal F[f(-\cdot)](x)=\tilde f(-x)$.
> **Conjugaison.** $\overline\alpha\,\alpha\int\overline f(s)e^{-i\sigma xs}ds=\alpha\,\overline{\alpha\int f(s)e^{-i\sigma(-x)s}ds}$, donc $\overline\alpha\,\mathcal F[\overline f](x)=\alpha\,\overline{\tilde f(-x)}$, soit $\mathcal F[\overline f](x)=\frac\alpha{\overline\alpha}\,\overline{\tilde f}(-x)$.

$$\begin{array}{rclcrcl}\mathcal F[f(\cdot-a)](x)&=&e^{-i\sigma ax}\tilde f(x)&\qquad&\mathcal F[e^{i\sigma a\,\cdot}f](x)&=&\tilde f(x-a)\\[1mm]\mathcal F[f(\cdot/\lambda)](x)&=&|\lambda|\,\tilde f(\lambda x)&&\mathcal F[f(-\cdot)](x)&=&\tilde f(-x)\\[1mm]\mathcal F[\overline f](x)&=&\dfrac\alpha{\overline\alpha}\,\overline{\tilde f}(-x)\end{array}$$

### 7.3 Version opératorielle

On définit $(\tau_af)(x)=f(x-a)$, $(m_af)(x)=e^{i\sigma ax}f(x)$, $(\mathrm D_\lambda f)(x)=f(x/\lambda)$, $(\Pi f)(x)=f(-x)$ et $C f=\overline f$. Alors
$$\mathcal F\tau_a=m_{-a}\mathcal F,\qquad\mathcal Fm_a=\tau_a\mathcal F,\qquad\mathcal F\mathrm D_\lambda=|\lambda|\,\mathrm D_{1/\lambda}\mathcal F,\qquad\mathcal F\Pi=\Pi\mathcal F,\qquad\overline\alpha\,\mathcal FC=\alpha\,\Pi C\mathcal F.$$
Et la relation entre directe et inverse :
$$\boxed{\alpha\,\mathcal F^{-1}=\beta\,\Pi\,\mathcal F=\beta\,\mathcal F\,\Pi,\qquad\text{donc}\qquad\beta\mathcal F=\alpha\Pi\mathcal F^{-1}.}$$

> [!info]- Preuve de $\alpha\mathcal F^{-1}=\beta\mathcal F\Pi$
> $\alpha\beta\int f(s)e^{+i\sigma xs}ds=\beta\alpha\int f(-u)e^{-i\sigma xu}du$ (poser $s=-u$). Le membre de gauche est $\alpha\mathcal F^{-1}f(x)$, celui de droite $\beta\mathcal F[f(-\cdot)](x)=\beta\mathcal F[f](-x)$. $\blacksquare$ Note : c'est cette relation qui donne $\mathcal F^{-1}=\frac\beta\alpha\Pi\mathcal F$ et donc $\mathcal F^2=\frac\alpha\beta\Pi$.

**Parité.** Avec $\Pi$ on définit les opérateurs partie symétrique $\mathcal S=\frac{\mathrm{id}+\Pi}2$ et antisymétrique $\mathcal A=\frac{\mathrm{id}-\Pi}2$. Comme $\mathcal F(\mathrm{id}\pm\Pi)=(\mathrm{id}\pm\Pi)\mathcal F$, ils commutent avec $\mathcal F$ (et $\mathcal F^{-1}$, etc.) :
$$\mathcal F\mathcal S=\mathcal S\mathcal F,\qquad\mathcal F\mathcal A=\mathcal A\mathcal F\quad\Longrightarrow\quad f\text{ paire (impaire)}\Rightarrow\mathcal F[f]\text{ paire (impaire)}.$$
On notera aussi $P_\pm=\mathcal S,\mathcal A$ dans la suite.

### 7.4 Conjugaison, parties réelle et imaginaire, hermiticité

> [!warning]- Trois conjugaisons à ne pas confondre (source d'erreurs dans les échanges avec ChatGPT)
> - $C$ : conjugaison de l'**entrée**, $Cf=\overline f$ ($C$ est antilinéaire).
> - $\overline{\mathcal F}:=C\mathcal F$ : conjugaison de la **sortie**, $\overline{\mathcal F}f=\overline{\mathcal F[f]}$. **C'est la convention des formules de ces notes.**
> - $C\mathcal FC$ : conjugaison de l'opérateur lui-même. On calcule $C\mathcal FC=\frac{\overline\alpha}\alpha\,\Pi\mathcal F$, qui est **$\mathbb C$-linéaire**, contrairement à $C\mathcal F$ (antilinéaire).
> Ces trois objets ne sont pas interchangeables. Avec ces notations : $\overline\alpha\mathcal FC=\alpha\Pi\overline{\mathcal F}$, soit $\alpha\overline{\mathcal F}=\overline\alpha\,\Pi\mathcal FC$.

Les opérateurs partie réelle et imaginaire sont, **à valeurs réelles** :
$$\boxed{2\Re=\mathrm{id}+C,\qquad2i\,\Im=\mathrm{id}-C}$$
> [!warning]- Correction : le facteur $i$
> Les notes écrivaient « $2\Im=\mathrm{id}-\overline{\mathrm{id}}$ » puis plus bas « $2i\overline\alpha\mathcal F\Im=\dots$ ». Il y a incohérence : $\Im f=\frac{f-\overline f}{2i}$ est réel, donc c'est bien $2i\Im=\mathrm{id}-C$. (Et ligne « $2\overline\alpha\mathcal F\Im=\dots$ » il faut aussi $2i$.)

Alors $\overline\alpha\mathcal F[f\pm\overline f]=\overline\alpha\mathcal F[f]\pm\overline\alpha\mathcal F[\overline f]=\overline\alpha\mathcal F[f]\pm\alpha\Pi\overline{\mathcal F}[f]$, d'où
$$\boxed{2\overline\alpha\,\mathcal F\Re=\overline\alpha\,\mathcal F+\alpha\,\Pi\overline{\mathcal F},\qquad2i\,\overline\alpha\,\mathcal F\Im=\overline\alpha\,\mathcal F-\alpha\,\Pi\overline{\mathcal F}.}$$

**Hermiticité** (pour $\alpha\in\mathbb R$, donc $\beta=\sigma/(2\pi\alpha)\in\mathbb R$). Un résultat très utile : si $h$ est **réelle**, $\mathcal F[h](-x)=\overline{\mathcal F[h](x)}$ ($\mathcal F[h]$ **hermitienne**) ; si $h$ est **imaginaire pure**, $\mathcal F[h](-x)=-\overline{\mathcal F[h](x)}$ (**anti-hermitienne**). En effet, pour $h$ réelle et $\alpha$ réel : $\overline{\mathcal F[h](x)}=\alpha\int h(s)e^{i\sigma xs}ds=\mathcal F[h](-x)$.

> [!warning]- Correction : c'est $\mathcal F[i\Im f]$, pas $\mathcal F[\Im f]$, qui est anti-hermitienne
> Les notes affirmaient que $g=\mathcal F[\Im f]$ est anti-hermitienne. Mais $\Im f$ est **réelle**, donc $\mathcal F[\Im f]$ est **hermitienne**. C'est la fonction imaginaire pure $i\,\Im f=\frac{f-\overline f}2$ dont la transformée est anti-hermitienne. (Le calcul des notes $\overline\alpha\Pi\mathcal F[f\pm\overline f]=\pm\alpha\overline{\mathcal F}[f\pm\overline f]$ est correct : le signe $-$ correspond à $f-\overline f=2i\Im f$.)
> Exemple : $\sin$ est réelle impaire ; $\mathcal F[\sin]=\frac1{2i\beta}(\delta_{1/\sigma}-\delta_{-1/\sigma})$ est imaginaire pure et impaire, donc hermitienne comme il se doit ($\overline{g(x)}=g(-x)$ pour $g=\frac{-i}{2\beta}(\delta_{1/\sigma}-\delta_{-1/\sigma})$).

### 7.5 Les identités de commutation avec $\mathcal F$ (version corrigée)

En posant $\overline{\mathcal F}=C\mathcal F$ et $\overline{\mathcal F^{-1}}=C\mathcal F^{-1}$, on dispose de quatre briques :
$$\alpha\overline{\mathcal F}=\overline\alpha\,\Pi\mathcal FC,\qquad\beta\overline{\mathcal F}=\overline\alpha\,\mathcal F^{-1}C,\qquad\alpha\overline{\mathcal F^{-1}}=\overline\beta\,\mathcal FC,\qquad\beta\overline{\mathcal F^{-1}}=\overline\beta\,\Pi\mathcal F^{-1}C.$$

> [!info]- Preuve des quatre briques
> (1) C'est $\overline\alpha\mathcal FC=\alpha\Pi C\mathcal F$ après multiplication par $\Pi$.
> (2) On a $\mathcal F=\frac\alpha\beta\Pi\mathcal F^{-1}$ ; donc $\beta C\mathcal F=\frac\beta\alpha\,\alpha C\mathcal F=\frac\beta\alpha\overline\alpha\Pi\mathcal FC=\overline\alpha\,\mathcal F^{-1}C$ (car $\mathcal F^{-1}=\frac\beta\alpha\Pi\mathcal F$).
> (3) Directement : $\overline{\mathcal F^{-1}f}(x)=\overline\beta\int\overline f(s)e^{-i\sigma xs}ds=\frac{\overline\beta}\alpha\mathcal F[\overline f](x)$.
> (4) Directement : $\overline{\mathcal F^{-1}f}(x)=\overline\beta\int\overline f(s)e^{-i\sigma xs}ds=\frac{\overline\beta}{\beta}\,\mathcal F^{-1}[\overline f](-x)$.

On écrit alors $C=\Re-i\Im$ ($\Re$, $\Im$ réels, $C$ antilinéaire : attention au signe) :

$$\boxed{\begin{aligned}\alpha(\mathcal F\pm\overline{\mathcal F})&=(\alpha\pm\overline\alpha\Pi)\,\mathcal F\Re+i\,(\alpha\mp\overline\alpha\Pi)\,\mathcal F\Im\\\beta(\mathcal F\pm\overline{\mathcal F})&=(\alpha\Pi\pm\overline\alpha)\,\mathcal F^{-1}\Re+i\,(\alpha\Pi\mp\overline\alpha)\,\mathcal F^{-1}\Im\\\alpha(\mathcal F^{-1}\pm\overline{\mathcal F^{-1}})&=(\beta\Pi\pm\overline\beta)\,\mathcal F\Re+i\,(\beta\Pi\mp\overline\beta)\,\mathcal F\Im\\\beta(\mathcal F^{-1}\pm\overline{\mathcal F^{-1}})&=(\beta\pm\overline\beta\Pi)\,\mathcal F^{-1}\Re+i\,(\beta\mp\overline\beta\Pi)\,\mathcal F^{-1}\Im\end{aligned}}$$

> [!warning]- Corrections sur ces quatre identités
> - Les deux premières (directe) des notes étaient **correctes** ; seule l'étape intermédiaire « $\overline{\mathcal F}\Re+i\overline{\mathcal F}\Im$ » doit lire « $\overline{\mathcal F}\Re-i\overline{\mathcal F}\Im$ », car $C$ est antilinéaire.
> - Les deux dernières (inverse) des notes étaient **fausses** : signe « $-$ » en trop devant le terme en $\Re$, et le terme en $\Im$ doit porter $\mp$ et non $\pm$. Ci-dessus : les versions corrigées.
> - Dans l'analyse de ChatGPT, la relation « $\alpha\overline{\mathcal F^{-1}}=\overline\beta\mathcal F$ » **oubliait le $C$** (le calcul correct est $\alpha\overline{\mathcal F^{-1}}=\overline\beta\mathcal FC$), la relation « $\beta\mathcal F^{-1}=\alpha\Pi\mathcal F$ » est **fausse** (la bonne est $\beta\mathcal F=\alpha\Pi\mathcal F^{-1}$) et ses formules « corrigées » avaient perdu le signe $\mp$ du terme en $\Im$.
> *(Les quatre identités du cadre ont été vérifiées numériquement pour $\alpha\in\mathbb C$ quelconque.)*

### 7.6 Commutation de $\Re$ et $\Im$ avec $\mathcal F$ (cas $\alpha$ réel)

Pour $\alpha\in\mathbb R$ ($\eta=\overline\alpha/\alpha=1$), la première identité donne $2\Re\mathcal F=(I+\Pi)\mathcal F\Re+i(I-\Pi)\mathcal F\Im$ et $2i\Im\mathcal F=(I-\Pi)\mathcal F\Re+i(I+\Pi)\mathcal F\Im$, soit, avec $P_\pm=\frac{I\pm\Pi}2$ et $\mathcal F\Pi=\Pi\mathcal F$ :

> [!success] Théorème 5 (parties réelle et imaginaire de $\mathcal Ff$, $\alpha\in\mathbb R$)
> $$\Re\mathcal F[f]=\mathcal F[P_+\Re f]+i\,\mathcal F[P_-\Im f],\qquad\Im\mathcal F[f]=\mathcal F[P_+\Im f]-i\,\mathcal F[P_-\Re f].$$
> Conséquences :
> - $f$ **paire** : $\ \Re\mathcal Ff=\mathcal F[\Re f]$ et $\Im\mathcal Ff=\mathcal F[\Im f]$ (**ils commutent**).
> - $f$ **impaire** : $\ \Re\mathcal Ff=i\,\mathcal F[\Im f]$ et $\Im\mathcal Ff=-i\,\mathcal F[\Re f]$ (**ils sont échangés**, avec un facteur $\pm i$).
> - En général, avec $f_o=P_-f$ la partie impaire : $[\Re,\mathcal F]f=-\mathcal F[\overline{f_o}]$ et $[\Im,\mathcal F]f=-i\,\mathcal F[\overline{f_o}]$. Donc, $\mathcal F$ étant injective sur $\mathcal L^1$, **$\Re$ et $\Im$ commutent avec $\mathcal F$ en $f$ si et seulement si $f$ est paire.**
> - Si $\Re f$ est paire et $\Im f$ impaire, alors $\mathcal Ff$ est **réelle**.

> [!warning]- Mises au point sur les « conditions de parité » (réponses de ChatGPT à corriger)
> - « Si $\Re f$ est paire alors $\Re\mathcal Ff=\mathcal F[\Re f]$ » est **faux** : on oublie le second terme $i\mathcal F[P_-\Im f]$. Il faut $f$ paire (donc $\Re f$ **et** $\Im f$ paires). De même « si $\Im f$ est impaire alors $\Re\mathcal Ff=i\mathcal F[\Im f]$ » exige $f$ impaire.
> - « $\Re\circ\mathcal F=\mathcal F\circ\Re$ sur tout $\mathcal L^1$ pour $\alpha$ réel » est **faux** : prendre $f$ réelle impaire non nulle, $\mathcal Ff=-i\mathcal S f$ est imaginaire pure donc $\Re\mathcal Ff=0\neq\mathcal F[\Re f]=\mathcal Ff$.
> - Les relations avec $\pm i$ dans le cas impair sont **les tiennes**, et elles sont correctes.
> - L'identité $C\mathcal F=\Pi\mathcal FC$ (valable pour $\alpha\in\mathbb R$) exprime l'**hermiticité**, pas la commutation.

> [!info]- Que dire de $\Re\circ\mathcal F$ et $\Im\circ\mathcal F$ « quand ils commutent » ? (ma question de départ)
> Posons $A=\Re\circ\mathcal F$, $B=\Im\circ\mathcal F$ (applications $\mathbb R$-linéaires à valeurs **réelles**, mais pas $\mathbb C$-linéaires). On a $\mathcal Ff=Af+iBf$, et en appliquant deux fois, comme $Af$, $Bf$ sont réelles :
> $\mathcal F^2f=(A^2-B^2)f+i(AB+BA)f$. Avec $\mathcal F^2=a\Pi$, $a=\alpha/\beta\in\mathbb R$ :
> $$A^2-B^2=a\,\Pi\Re,\qquad AB+BA=a\,\Pi\Im .$$
> 
> (Donc **pas** « $A^2-B^2=\Pi$ et $AB=0$ » : cette conclusion supposait à tort $A,B$ $\mathbb C$-linéaires.) Plus précisément, avec $f=u+iv$ ($u,v$ réelles) et les transformées en cosinus et sinus $Cu=\alpha\int u\cos(\sigma xs)ds$, $Su=\alpha\int u\sin(\sigma xs)ds$ (réelles pour $u$ réelle), $\mathcal Fu=Cu-iSu$, $C$ ne voit que la partie paire, $S$ que la partie impaire, d'où $CS=SC=0$, $C^2=aP_+$, $S^2=aP_-$ ; alors $Af=Cu+Sv$, $Bf=-Su+Cv$ et
> $$AB f=a\,P_+v,\qquad BAf=-a\,P_-v,\qquad[A,B]f=a\,\Im f .$$
> 
> **Conclusion** : $A$ et $B$ commutent en $f$ si et seulement si **$f$ est réelle**, et alors $ABf=BAf=0$.
> *(Vérifié numériquement.)*

### 7.7 Dualité dérivation–multiplication

> [!success] Théorème (dualité)
> Soit $q\in\mathbb N$.
> (i) Si $f\in\mathcal C^{q-1}(\mathbb R)$, $f^{(q-1)}$ est absolument continue et $f,f',\dots,f^{(q)}\in\mathcal L^1$, alors $\mathcal F[f^{(q)}](x)=(i\sigma x)^q\tilde f(x)$.
> (ii) Si $x^jf\in\mathcal L^1$ pour $0\le j\le q$, alors $\tilde f\in\mathcal C^q$ et $\partial^q\tilde f=\mathcal F\big[x\mapsto(-i\sigma x)^qf(x)\big]$.

*Preuve.* (i) Intégration par parties : $\alpha\int f'(s)e^{-i\sigma xs}ds=\alpha[fe^{-i\sigma xs}]_{-\infty}^{+\infty}+i\sigma x\,\alpha\int f(s)e^{-i\sigma xs}ds$, le crochet est nul car $f\in\mathcal L^1$ et $f'\in\mathcal L^1$ (donc $f(\pm\infty)=0$). On itère. (ii) On dérive sous l'intégrale (domination par $|s|^j|f|\in\mathcal L^1$) : $\partial_x e^{-i\sigma xs}=-i\sigma s\,e^{-i\sigma xs}$. $\blacksquare$

> [!info]- (Dans les notes) coquille : « Si $x\in x^jf\in\mathcal L^1$ » doit se lire « Si $x^jf\in\mathcal L^1$ ».

### 7.8 Convolution et produit

> [!success] Propriété (échange produit/convolution)
> Pour $f,g\in\mathcal L^1$ : $\ \alpha\,\mathcal F[f\star g]=\mathcal F[f]\cdot\mathcal F[g]$. Pour $f,g\in\mathcal S$ (ou $f,g\in\mathcal L^2$ avec $\tilde f,\tilde g\in\mathcal L^1$) : $\ \mathcal F[f\cdot g]=\beta\,\mathcal F[f]\star\mathcal F[g]$. Symétriquement : $\ \beta\mathcal F^{-1}[f\star g]=\mathcal F^{-1}[f]\cdot\mathcal F^{-1}[g]$ et $\mathcal F^{-1}[f\cdot g]=\alpha\,\mathcal F^{-1}[f]\star\mathcal F^{-1}[g]$.

> [!info]- Preuves
> $\mathcal F[f\star g](x)=\alpha\int\!\!\int f(y)g(s-y)e^{-i\sigma xs}ds\,dy=\alpha\int f(y)e^{-i\sigma xy}dy\int g(u)e^{-i\sigma xu}du=\frac1\alpha\mathcal F[f]\mathcal F[g]$ (Fubini).
> Pour le produit, on écrit $f=\beta\int\tilde f(y)e^{i\sigma\,\cdot\,y}dy$ : $\mathcal F[fg](x)=\alpha\beta\int\tilde f(y)\int g(s)e^{-i\sigma(x-y)s}ds\,dy=\beta\int\tilde f(y)\tilde g(x-y)dy$. Les deux autres s'obtiennent en échangeant les rôles de $\alpha$ et $\beta$.

> [!warning]- Correction : « $\mathcal F^{-1}[H]\star f=H\cdot f$ » et la version filtrage
> L'égalité $\mathcal F^{-1}[H]\star f=H\cdot f$ est fausse en général. La bonne relation est le **filtrage** : de $\alpha\mathcal F[\varphi\star\psi]=\mathcal F\varphi\,\mathcal F\psi$ avec $\varphi=\mathcal F^{-1}H$ on tire
> $$\boxed{\alpha\,\mathcal F^{-1}[H]\star f=\mathcal F^{-1}\big[H\cdot\mathcal F[f]\big]}\qquad(\text{multiplier par }H\text{ côté Fourier}\iff\text{convoluer par }\alpha\mathcal F^{-1}[H]\text{ côté direct}).$$
> 
> La réponse de ChatGPT omettait le facteur $\alpha$ (valable seulement pour $\alpha=1$). **C'est ce facteur qui fait que la fonction de Green est $G=\alpha\mathcal F^{-1}[\tilde H]$** (section 8).

### 7.9 Transformées usuelles (au sens des distributions)

> [!example]- Table et calculs
> $$\mathcal F\delta=\alpha\,\mathbf 1,\quad\mathcal F\mathbf 1=\beta^{-1}\delta,\quad\mathcal F[e^{i\sigma a\,\cdot}]=\beta^{-1}\delta(\cdot-a),\quad\mathcal F[e^{-a|x|}](x)=\frac{2\alpha a}{a^2+\sigma^2x^2},\quad\mathcal F[\operatorname{sgn}](x)=-\frac{2i\alpha}\sigma\operatorname{PV}\frac1x.$$
> 
> Justifications : $\int e^{-iyx}dx=2\pi\delta(y)$ et $\delta(ax)=\delta(x)/|a|$ donnent $\mathcal F\mathbf 1=\alpha\frac{2\pi}\sigma\delta=\beta^{-1}\delta$ (car $\frac{2\pi\alpha}{\sigma}=\frac1\beta$). La modulation donne le troisième. Pour $\mathcal F[e^{-a|x|}]$ : $\int e^{-a|s|}e^{-i\sigma xs}ds=\frac{2a}{a^2+\sigma^2x^2}$. Pour sgn : $\int\operatorname{sgn}(s)e^{-i\sigma xs}ds=-2i\int_0^\infty\sin(\sigma xs)ds=-\frac{2i}{\sigma}\operatorname{PV}\frac1x$.
>
> **L'exponentielle $x\mapsto e^{i\Omega x}$.** Directement : $\mathcal F[e^{i\Omega\,\cdot}]=\alpha\int e^{i\Omega s-i\sigma xs}ds=\beta^{-1}\delta\big(x-\Omega/\sigma\big)=\beta^{-1}\tau_{\Omega/\sigma}\delta$.
> *Version opératorielle (ma méthode, conservée) :* $x\mapsto e^{ix}=\mathrm D_{\sigma a}m_a\mathbf 1$ pour tout $a\neq0$ (car $m_a\mathbf1=e^{i\sigma ax}$ et $\mathrm D_\lambda$ remplace $x$ par $x/\lambda$). Alors $\mathcal F[\mathrm D_{\sigma a}m_a\mathbf1]=|\sigma a|\,\mathrm D_{1/(\sigma a)}\tau_a\mathcal F[\mathbf1]=\frac{|\sigma a|}\beta\mathrm D_{1/(\sigma a)}\tau_a\delta$, et comme $\mathrm D_\lambda\delta_a=|\lambda|\delta_{a\lambda}$, on a $\mathrm D_{1/(\sigma a)}\tau_a\delta=\frac1{|\sigma a|}\tau_{1/\sigma}\delta$, d'où $\mathcal F[e^{i\,\cdot}]=\beta^{-1}\tau_{1/\sigma}\delta$ (indépendant de $a$ : cohérent). De même $\mathcal F[e^{-i\,\cdot}]=\beta^{-1}\tau_{-1/\sigma}\delta=\beta^{-1}\Pi\tau_{1/\sigma}\delta$.
>
> **Cosinus et sinus.** Par Euler :
> $$2\beta\,\mathcal F[\cos]=(\tau_{1/\sigma}+\tau_{-1/\sigma})\delta,\qquad2i\beta\,\mathcal F[\sin]=(\tau_{1/\sigma}-\tau_{-1/\sigma})\delta,$$
> 
> puis, par dilatation ($\cos(\Omega_0\,\cdot)=\mathrm D_{1/\Omega_0}\cos$, $\mathrm D_{\Omega_0}\tau_a\delta=\Omega_0\tau_{\Omega_0a}\delta$ pour $\Omega_0>0$) :
> $$2\beta\,\mathcal F[\cos(\Omega_0\cdot)]=(\tau_{\Omega_0/\sigma}+\tau_{-\Omega_0/\sigma})\delta,\qquad2i\beta\,\mathcal F[\sin(\Omega_0\cdot)]=(\tau_{\Omega_0/\sigma}-\tau_{-\Omega_0/\sigma})\delta.$$
> 
> **Cohérence avec l'identité $2\overline\alpha\mathcal F\Re$ :** avec $\alpha$ réel, $\mathcal F[\cos]=\frac12\big(\mathcal F[e^{i\cdot}]+\Pi\overline{\mathcal F[e^{i\cdot}]}\big)=\frac1{2\beta}(\delta_{1/\sigma}+\delta_{-1/\sigma})$ car $\beta$ est réel. (Dans les notes, le calcul de $2\overline\alpha\beta\mathcal F[\Re\exp(ix)]$ contenait une étape confuse « $\overline\alpha\frac{\alpha\beta}{\overline\alpha\overline\beta}$ » et une coquille $2\pi\alpha\beta=\gamma$ qui doit être $\sigma$ ; le calcul direct ci-dessus est plus sûr et n'exige pas que $\alpha$ soit réel pour les exponentielles.)

### 7.10 Quand un opérateur de Fourier est-il « réel » ?

C'est ici que la question « *les commutations sont pour les opérateurs de type $\mathcal F^{-1}\tilde{\mathcal H}\mathcal F$* » trouve sa réponse précise.

> [!success] Théorème 6 (opérateur réel $\iff$ symbole hermitien)
> Soit $\alpha\in\mathbb R$ et $m$ une fonction de classe $\mathcal C^\infty$ à croissance polynomiale (ainsi que ses dérivées). Posons $T_m=\mathcal F^{-1}\,m\,\mathcal F$ (multiplication par $m$ côté Fourier). Alors
> $$C\,T_m=T_{m^*}\,C,\qquad m^*(\xi)\doteq\overline{m(-\xi)}.$$
> 
> En particulier **$T_m$ commute avec $C$ (donc avec $\Re$ et $\Im$, donc envoie les fonctions réelles sur des fonctions réelles) si et seulement si $m(-\xi)=\overline{m(\xi)}$**, c'est-à-dire si $m$ est **hermitien** au sens $m(-\xi)=\overline{m(\xi)}$.

> [!info]- Preuve (avec les identités de la section 7.3)
> Pour $\alpha\in\mathbb R$ : $C\mathcal F=\Pi\mathcal FC$ et $C\mathcal F^{-1}=\Pi\mathcal F^{-1}C$ (la seconde découle de $\mathcal F^{-1}=\frac\beta\alpha\Pi\mathcal F$ avec $\beta/\alpha$ réel). Alors
> $$CT_m=C\mathcal F^{-1}m\mathcal F=\Pi\mathcal F^{-1}\,C\,m\,\mathcal F=\Pi\mathcal F^{-1}\,\overline m\,C\mathcal F=\Pi\mathcal F^{-1}\,\overline m\,\Pi\mathcal F\,C=\mathcal F^{-1}\,(\Pi\overline m\,\Pi)\,\mathcal F\,C=T_{m^*}C,$$
> 
> car $\Pi$ commute avec $\mathcal F^{-1}$ et $\Pi\overline m\Pi$ est la multiplication par $\overline{m(-\xi)}$. $\blacksquare$

---

## 8. Résolution de l'oscillateur par transformée de Fourier

On résout maintenant $L_nq=F_n$ **sur $\mathbb R$ tout entier** (en $t$, avec $\xi$ la variable duale) en utilisant la machinerie de la section 7. Posons, pour la pulsation $\omega\in\mathbb R$,
$$\hat H_n(\omega)=\frac1{\omega_n^2-\omega^2+2i\gamma\omega},\qquad\tilde H_n(\xi)=\hat H_n(\sigma\xi)=\frac1{\omega_n^2-\sigma^2\xi^2+2i\gamma\sigma\xi}=\frac1{\omega_n^2}\frac1{1+2i\frac\gamma{\omega_n}\frac{\sigma\xi}{\omega_n}-\big(\frac{\sigma\xi}{\omega_n}\big)^2}.$$
On a donc $\underline H_n(\Omega_0)=\hat H_n(\Omega_0)=\tilde H_n(\Omega_0/\sigma)$.

### 8.1 L'équation devient algébrique

On étend $\mathcal F$ aux **distributions tempérées** $\mathcal S'$ par transposition ($\langle\mathcal FT,\varphi\rangle=\langle T,\mathcal F\varphi\rangle$ ; compatible avec $\mathcal L^1$ car le noyau est symétrique). La dualité 7.7 reste vraie. Alors
$$\mathcal F\big[q''\big]=-\sigma^2\xi^2\tilde q,\quad\mathcal F[q']=i\sigma\xi\,\tilde q\quad\Longrightarrow\quad\boxed{\mathcal FL_n=\tilde H_n^{-1}\,\mathcal F},$$
c'est-à-dire que $L_nq=F_n$ équivaut à $\big(\omega_n^2-\sigma^2\xi^2+2i\gamma\sigma\xi\big)\tilde q_n(\xi)=\tilde F_n(\xi)$.

> [!success] Théorème 7 (inversibilité sur $\mathcal S'$ et solution unique)
> Si $\gamma>0$, $L_n:\mathcal S'(\mathbb R)\to\mathcal S'(\mathbb R)$ est **bijectif** et
> $$L_n^{-1}=\mathcal F^{-1}\,\tilde H_n\,\mathcal F,\qquad\text{avec}\quad L_n^{-1}f=G\star f,\quad G=\alpha\,\mathcal F^{-1}[\tilde H_n]=\theta(t)\,e^{-\gamma t}\frac{\sin\Omega_{n,d}t}{\Omega_{n,d}}.$$
> 
> En particulier l'équation $L_nq=F_n$ a **une unique solution tempérée**.

> [!info]- Preuve
> Le polynôme $\omega_n^2-\sigma^2\xi^2+2i\gamma\sigma\xi$ **ne s'annule pas sur $\mathbb R$** quand $\gamma>0$ : sa partie imaginaire $2\gamma\sigma\xi$ impose $\xi=0$, et alors la partie réelle vaut $\omega_n^2\neq0$. Donc $\tilde H_n$ est de classe $\mathcal C^\infty$, bornée, et ses dérivées sont à croissance polynomiale (c'est un multiplicateur de $\mathcal S'$). De $\mathcal FL_n=\tilde H_n^{-1}\mathcal F$ on tire $L_n\mathcal F^{-1}\tilde H_n\mathcal F=\mathrm{id}=\mathcal F^{-1}\tilde H_n\mathcal FL_n$ : $L_n$ est inversible d'inverse $\mathcal F^{-1}\tilde H_n\mathcal F$. D'après 7.8, c'est la convolution par $\alpha\mathcal F^{-1}[\tilde H_n]$, que l'on calcule par la méthode des résidus : on retrouve la fonction de Green causale de la section 6.6.
> **Interprétation.** Les solutions de l'équation homogène $e^{-\gamma t}(\dots)$ **ne sont pas tempérées** : elles explosent quand $t\to-\infty$. La contrainte « être dans $\mathcal S'$ » sélectionne donc **l'unique solution qui reste bornée dans le passé**, c'est-à-dire le **régime permanent**. Pour $\gamma=0$, le symbole s'annule en $\xi=\pm\omega_n/\sigma$ : on perd l'unicité (et l'inversibilité), ce qui est la **résonance**.

> [!info]- L'opérateur de ton cadre : $\mathcal L_n^{-1}=\mathcal F^{-1}\tilde{\mathcal H}_n\mathcal F$ commute avec $\Re$ et $\Im$
> Avec ma notation $\tilde{\mathcal H}_n[f](\xi)=\tilde H_n(\xi)f(\xi)$ : $\mathcal F\mathcal L_n=\tilde{\mathcal H}_n^{-1}\mathcal F$, donc $\mathcal L_n^{-1}=\mathcal F^{-1}\tilde{\mathcal H}_n\mathcal F$. Comme $L_n$ est à coefficients réels, $L_nC=CL_n$ et donc $L_n^{-1}C=CL_n^{-1}$, d'où $\Re L_n^{\pm1}=L_n^{\pm1}\Re$ et $\Im L_n^{\pm1}=L_n^{\pm1}\Im$. Côté Fourier, c'est exactement le **théorème 6** : $\tilde H_n(-\xi)=\overline{\tilde H_n(\xi)}$ car $\omega_n^2-\sigma^2\xi^2-2i\gamma\sigma\xi$ est le conjugué de $\omega_n^2-\sigma^2\xi^2+2i\gamma\sigma\xi$. La symétrie hermitienne du symbole $\iff$ l'opérateur $L_n^{-1}$ préserve la réalité.

### 8.2 Transformée du second membre

Avec $F_n=\Re\underline F_n=\frac12(\underline F_n+\overline{\underline F_n})$ et $\mathcal F[e^{\pm i\Omega_0t}]=\beta^{-1}\delta_{\pm\Omega_0/\sigma}$ (section 7.9) :
$$\beta\,\mathcal F[\underline F_n]=\underline F_{n,\Omega_0}\,\tau_{\Omega_0/\sigma}\delta,\qquad2\beta\,\mathcal F[F_n]=\Big(\underline F_{n,\Omega_0}\,\tau_{\Omega_0/\sigma}+\overline{\underline F_{n,\Omega_0}}\,\tau_{-\Omega_0/\sigma}\Big)\delta,$$
soit, avec $\underline F_{n,\Omega_0}=F_n^0\Omega_0(\Omega_0-2i\gamma)$ :
$$2\beta\,\tilde F_n(\xi)=F_n^0\,\Omega_0\Big\{(\Omega_0-2i\gamma)\,\delta\Big(\xi-\frac{\Omega_0}\sigma\Big)+(\Omega_0+2i\gamma)\,\delta\Big(\xi+\frac{\Omega_0}\sigma\Big)\Big\}.$$

### 8.3 Inversion : la solution, avec les deltas

Alors $\tilde q_n=\tilde H_n\tilde F_n$ et
$$q_n(t)=\mathcal F^{-1}[\tilde H_n\tilde F_n](t)=\beta\int\tilde H_n(\xi)\tilde F_n(\xi)e^{i\sigma t\xi}d\xi=\frac{F_n^0\Omega_0}2\Big\{\frac{(\Omega_0-2i\gamma)\,e^{+i\Omega_0t}}{\omega_n^2-\Omega_0^2+2i\gamma\Omega_0}+\frac{(\Omega_0+2i\gamma)\,e^{-i\Omega_0t}}{\omega_n^2-\Omega_0^2-2i\gamma\Omega_0}\Big\}.$$
Le second terme est le conjugué du premier : la somme vaut $2\Re(\cdot)$, donc
$$\boxed{q_n(t)=\Re\Big(\underline H_n(\Omega_0)\,\underline F_{n,\Omega_0}\,e^{i\Omega_0t}\Big)=\Re\big(\underline H_n(\Omega_0)\,\underline F_n(t)\big).}$$
On retrouve **exactement** le théorème 4, et $\beta$ disparaît (c'est le rôle de $\sigma=2\pi\alpha\beta$).

> [!warning]- Correction : les signes des exponentielles
> Dans les notes la même ligne s'écrivait avec $(\Omega_0-2i\gamma)\,e^{-i\Omega_0x}$ au-dessus de $\omega_n^2+2i\gamma\Omega_0-\Omega_0^2$, et $(\Omega_0+2i\gamma)\,e^{+i\Omega_0x}$ au-dessus de $\omega_n^2-2i\gamma\Omega_0-\Omega_0^2$. Les signes des exponentielles étaient **échangés** : le delta en $\xi=+\Omega_0/\sigma$ est affecté de $(\Omega_0-2i\gamma)$ **et** donne $e^{+i\sigma t\xi}=e^{+i\Omega_0t}$, avec le dénominateur évalué en $\sigma\xi=+\Omega_0$ soit $+2i\gamma\Omega_0$. (Et la variable de la solution est $t$, non $x$.)

> [!info]- Deux autres lectures du même résultat
> **Convolution (ma remarque).** $q_n=\mathcal F^{-1}[\tilde H_n\tilde F_n]=\alpha\,\mathcal F^{-1}[\tilde H_n]\star\mathcal F^{-1}[\tilde F_n]=G\star F_n$. Calculer $\mathcal F^{-1}[\tilde H_n]$ puis convoluer est possible mais compliqué ; calculer directement $\mathcal F^{-1}[\tilde H_n\tilde F_n]$ est **trivial** car $\tilde F_n$ est une somme de deltas : $\tilde H_n$ n'est évalué qu'en deux points.
> **Exponentielle propre.** Pour tout multiplicateur $m$ : $T_me^{i\Omega t}=\mathcal F^{-1}\big[m\,\beta^{-1}\delta_{\Omega/\sigma}\big]=m(\Omega/\sigma)\,e^{i\Omega t}$. **Les exponentielles complexes sont les fonctions propres de tous les opérateurs de convolution**, de valeur propre le symbole évalué en la fréquence. Avec $m=\tilde H_n$ :
> $$\mathcal F^{-1}\tilde H_n\mathcal F\big[\underline F_{n,\Omega_0}e^{i\Omega_0t}\big]=\tilde H_n(\Omega_0/\sigma)\,\underline F_{n,\Omega_0}e^{i\Omega_0t}.$$
> 
> Comme $\mathcal F^{-1}\tilde H_n\mathcal F$ commute avec $\Re$ (théorème 6) :
> $$\boxed{\mathcal F^{-1}\tilde H_n\mathcal F\big[\Re\,\underline F_n\big]=\Re\Big(\tilde H_n(\Omega_0/\sigma)\,\underline F_n\Big)}$$
> 
> C'est l'identité annoncée : **passer par les complexes, c'est exploiter que l'opérateur $L_n^{-1}$ est une convolution** (diagonale sur les exponentielles) **et qu'il est réel** (il commute avec $\Re$).

### 8.4 Fourier pour un oscillateur seul (rappel avec $\hat x(\omega)=\int x(t)e^{-i\omega t}dt$)

Dans la convention $\alpha=1$, $\sigma=1$ : $\widehat{x'}=i\omega\hat x$, et l'équation $x''+2\gamma x'+\omega_0^2x=F_0\cos\Omega t$ devient algébrique, $\hat x(\omega)=H(\omega)\hat F(\omega)$ avec $H(\omega)=\dfrac1{\omega_0^2-\omega^2+2i\gamma\omega}$. Au sens des distributions $\hat F=\pi F_0[\delta(\omega-\Omega)+\delta(\omega+\Omega)]$. Comme $H(-\Omega)=\overline{H(\Omega)}$, la transformée inverse donne $x(t)=\frac{F_0}2\big[H(\Omega)e^{i\Omega t}+\overline{H(\Omega)}e^{-i\Omega t}\big]=\Re\big[H(\Omega)F_0e^{i\Omega t}\big]$.

---

## 9. Récapitulatif, cas sans bords et limites de la méthode

### 9.1 Trois démonstrations d'un même résultat

> [!success] Synthèse : $q_{n,p}=\Re\big(\underline H_n(\Omega_0)\underline F_n\big)$ vient de trois façons
> | Méthode | Idée | Où |
> |---|---|---|
> | Substitution | $L_ne^{i\Omega_0t}=p(i\Omega_0)e^{i\Omega_0t}$, puis $L_n\Re=\Re L_n$ | 6.4 |
> | Système réel $2\times2$ | la matrice est un nombre complexe ; résolution dans $\mathbb C\simeq\{aI+bJ\}$ | 6.2, 6.3 |
> | Fourier / convolution | $L_n^{-1}=\mathcal F^{-1}\tilde H_n\mathcal F=G\star$ ; exponentielles propres ; symbole hermitien | 8 |
>
> Le régime transitoire (solutions de l'équation homogène) s'ajoute pour respecter les conditions initiales ; il n'est pas tempéré sur $\mathbb R$, donc invisible par la méthode de Fourier sur tout $\mathbb R$.

### 9.2 Et sans bords ?

Sur tout l'espace, une transformée de Fourier en $(t,\vec x)$ change $\square u=0$ en
$$\big(|\vec k|^2-\omega^2/c^2\big)\hat u=0,$$
donc $\hat u$ est portée par le cône $\omega=\pm c|\vec k|$ : la solution est une **superposition continue d'ondes planes**. La somme discrète de la corde devient une intégrale. C'est le cadre de ma piste initiale (section 2.2) : ici les vecteurs propres communs de $\partial_t,\partial_x$ existent et forment un « continu ».

### 9.3 Quand « chercher des solutions séparées » fonctionne-t-il ?

On cherche des solutions séparées **pour construire la base** dans laquelle on décomposera ensuite la solution. Cela marche quand ces quatre conditions sont réunies :
1. **L'équation est linéaire**, pour pouvoir additionner les solutions.
2. **L'opérateur se sépare** : $A_tu+B_xu=0$ où $A_t$ n'agit que sur $t$ et $B_x$ que sur $x$ (éventuellement après multiplication ou division par une fonction).
3. **Le domaine est un produit**, par exemple $t>0$ et $0<x<L$. Pour un disque, c'est le cas en coordonnées polaires $(r,\theta)$, pas en cartésiennes.
4. **Les conditions aux limites sont homogènes** et portent séparément sur chaque variable : $u=0$ en $x=0$ et $x=L$.

Il faut ensuite que les fonctions propres de $B_x$ forment une **base** : c'est garanti dans le cas classique de **Sturm–Liouville** (opérateur auto-adjoint sur un intervalle borné, coefficients réguliers, conditions convenables).

| Situation | Séparable ? | Que faire |
|---|---|---|
| Corde fixée, homogène | Oui | $u=\sum q_n(t)e_n(x)$ |
| Masse linéique $\mu(x)$ : $\mu(x)\partial_t^2u=T\partial_x^2u$ | Oui | résoudre $-Te''=\omega^2\mu(x)e$ ; les $e_n$ ne sont plus des sinus |
| Force $F(t,x)$ | Pas la solution en général | garder les $e_n$ du problème sans force et projeter $F$ |
| Extrémité agitée (Melde) | Pas directement | soustraire un relèvement, puis projeter |
| Vitesse $c(t,x)$ dépendant des deux variables | En général non | autre méthode, souvent numérique |
| Droite infinie | Oui, mais spectre continu | transformée de Fourier |

> [!success] À retenir
> - **En pratique** : on écrit d'abord le problème sans force avec des bords nuls, on y pose $u=g(t)f(x)$ pour trouver les $f_n$ ; on prouve par le théorème spectral qu'ils forment une base ; puis on écrit la solution du problème complet sous la forme $\sum q_n(t)f_n(x)$.
> - La commutation utile n'est pas $[\square,\partial_\mu]=0$ mais celle de $\partial_t^2$ avec $B=-\partial_x^2$ **à domaine de Dirichlet**, via ses projecteurs spectraux.
> - Pour chaque mode : oscillateur amorti forcé. Solution $=$ **régime permanent** $\Re(\underline H_n\underline F_n)$ $+$ **transitoire** (solution homogène).
> - On passe par les complexes parce que (i) les exponentielles sont les vecteurs propres des opérateurs commutant avec les translations, (ii) $L_n$ est réel donc commute avec $\Re$, (iii) la matrice réelle $2\times2$ est un nombre complexe.

---

## Annexe A. Journal des corrections

> [!warning]- Dans les notes d'origine
> 1. *« Corde de Merde »* : lire **Melde** (titre et texte).
> 2. $\partial_x^2$ est dit « positif » et $k_n$ désigne à la fois une valeur propre et $n\pi/L$ : l'opérateur positif est $B=-\partial_x^2$, valeur propre $\lambda_n=k_n^2$.
> 3. L'**auto-adjonction** n'est pas démontrée par l'intégration par parties seule : il faut $D(B^*)=D(B)$ (section 3.2).
> 4. **Amplitude du forçage complexe** : $|\underline F_{n,\Omega_0}|=F_n^0\,\Omega_0\sqrt{\Omega_0^2+4\gamma^2}$ (facteur $\Omega_0$ manquant) ; $Q_n$ corrigée en conséquence. Le $\operatorname{sgn}(n)$ dans $\arg\underline F$ est superflu.
> 5. **Signes des exponentielles** échangés dans l'inversion de Fourier de $\tilde H_n\tilde F_n$ ; la variable est $t$ et non $x$.
> 6. « **Filtre passe-bas** qui garde les modes proches de $\Omega_0$ » : confond passe-bas (dépendance en $\Omega_0$) et résonance (dépendance en $n$).
> 7. $2\Im=\mathrm{id}-\overline{\mathrm{id}}$ : manque le facteur $i$ ; idem « $2\overline\alpha\mathcal F\Im$ ».
> 8. $\mathcal F[\Im f]$ « anti-hermitienne » : c'est $\mathcal F[i\Im f]$ ; $\mathcal F[\Im f]$ est hermitienne.
> 9. Dilatation : le cas de la réflexion est $\lambda=-1$ (pas $\lambda=1$).
> 10. Les deux identités de $\alpha(\mathcal F^{-1}\pm\overline{\mathcal F^{-1}})$ et $\beta(\mathcal F^{-1}\pm\overline{\mathcal F^{-1}})$ : signes à corriger (section 7.5). Étape intermédiaire $\overline{\mathcal F}\Re+i\overline{\mathcal F}\Im$ $\to$ $\overline{\mathcal F}\Re-i\overline{\mathcal F}\Im$.
> 11. $L_n$ avec « $2n\gamma$ » : c'est $2\gamma$ ; `lambda` et `e{i\omega t}` : coquilles LaTeX ; $2\pi\alpha\beta=\gamma$ : c'est $\sigma$ ; « Si $x\in x^jf\in\mathcal L^1$ ».

> [!warning]- Dans les réponses de ChatGPT
> 1. Première réponse : $A=\Re\mathcal F$, $B=\Im\mathcal F$ traités comme $\mathbb C$-linéaires, d'où « $A^2-B^2=\Pi$, $AB=0$ » : faux. Correct (section 7.6) : $A^2-B^2=a\Pi\Re$, $AB+BA=a\Pi\Im$, $[A,B]=a\Im$ ; ils commutent ssi $f$ est réelle. De plus $\mathcal F^2=\Pi$ suppose $\alpha=\beta$ ; en général $\mathcal F^2=\frac\alpha\beta\Pi$.
> 2. « $C\Im=-i\Im$ » : faux ($\Im f$ est réelle). On utilise $C=\Re-i\Im$.
> 3. Conditions de parité : « si $\Re f$ paire alors $\Re\mathcal Ff=\mathcal F\Re f$ » et « $[\Re,\mathcal F]=[\Im,\mathcal F]=0$ sur tout $\mathcal L^1$ » sont faux. Correct : commutation $\iff$ $f$ paire (théorème 5).
> 4. « $\mathcal F^{-1}[H]\star f=\mathcal F^{-1}[H\mathcal F f]$ » : il manque le facteur $\alpha$ ; correct : $\alpha\mathcal F^{-1}[H]\star f=\mathcal F^{-1}[H\mathcal Ff]$.
> 5. Analyse de la dernière partie du document de Fourier : $\alpha\overline{\mathcal F^{-1}}=\overline\beta\mathcal F$ (oubli de $C$), $\beta\mathcal F^{-1}=\alpha\Pi\mathcal F$ (fausse), et identités « corrigées » fausses (section 7.5).
> 6. Hermiticité d'une fonction imaginaire pure : la condition $\alpha\in\mathbb R$ doit être précisée.
> 7. Le document d'analyse spectrale proposé par ChatGPT (domaine de l'adjoint) et le calcul de $q_n$ avec régime transitoire sont **corrects** et intégrés (sections 3.2 et 6.5).

*Vérifications numériques effectuées :* identités de la section 7.5 (DFT, $\alpha$ complexe), $[A,B]=a\Im$, théorème 5, coefficients $a_n$ de l'exemple de la parabole, forme de $Q_n,\varphi_n$ et des constantes $A_n,B_n$ contre une intégration de l'EDO, série modale à $\gamma=0$ contre la solution exacte, $\hat G(\Omega_0)=\underline H_n(\Omega_0)$ et $G\star F$ contre le régime permanent.
