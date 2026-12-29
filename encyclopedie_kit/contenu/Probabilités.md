## 1. Cadre (Kolmogorov)
$(\Omega,\mathcal F,P)$ ; variable aléatoire $X$ mesurable ; $E[X]=\int X\,dP$ (si intégrable) ; $\mathrm{Var}X=E[(X-EX)^2]$.

## 2. Inégalités
>[!tip]+ Markov : $X\ge0$, $a>0$ : $P(X\ge a)\le E X/a$. Tchebychev : $P(|X-EX|\ge\varepsilon)\le\mathrm{Var}X/\varepsilon^2$.
>*Démonstration.* $a\,1_{X\ge a}\le X$, puis espérance. Tchebychev : appliquer à $(X-EX)^2$. $\square$

**Jensen** : $\varphi$ convexe, $\varphi(EX)\le E\varphi(X)$ (la droite d'appui en $EX$ est sous le graphe).

## 3. Grands nombres
Pour des $X_i$ i.i.d. de variance finie, $\mathrm{Var}\bar X_N=\sigma^2/N$ ; Tchebychev donne $P(|\bar X_N-\mu|\ge\varepsilon)\to0$.

## 4. Théorème central limite
$\sqrt N(\bar X_N-\mu)/\sigma\to\mathcal N(0,1)$ en loi ($0<\sigma<\infty$).
>[!tip]+ Idée de preuve
>Avec $\varphi(t)=E\,e^{itY}$, $Y$ réduite : $\varphi(t/\sqrt N)^N=\big(1-\tfrac{t^2}{2N}+o(1/N)\big)^N\to e^{-t^2/2}$. On conclut par le théorème de Lévy (admis). C'est une [[Transformée de Fourier]] et une [[Convolution]].

## 5. Bayes
$P(A|B)=P(B|A)P(A)/P(B)$.
>[!example]- Test de dépistage
>Prévalence 1 %, sensibilité 99 %, spécificité 95 % : un positif est malade avec probabilité $\dfrac{0{,}0099}{0{,}0099+0{,}0495}\approx17\%$.

Suite : [[Méthode de Monte-Carlo]] · [[Entropie]]
