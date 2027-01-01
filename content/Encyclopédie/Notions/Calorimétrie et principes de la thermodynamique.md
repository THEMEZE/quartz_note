---
title: "Calorimétrie et principes de la thermodynamique"
type: notion
domaine: "Agrégation de physique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Thermodynamique]]"
related:
  - "[[Gaz réels, machines et bilans thermiques]]"
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 12 - T1 - Premier principe de la thermodynamique|L.P. 12 - T1 - Premier principe de la thermodynamique]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 13 - T0 - Évolution et condition d’équilibre d’un système thermodynamique fermé|L.P. 13 - T0 - Évolution et condition d’équilibre d’un ]]"
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Calorimétrie et principes de la thermodynamique

> [!abstract] Vos 12 exercices corrigés, montage calorimétrie, leçon
> **Agrégation de physique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Thermodynamique]] (n1)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 12 - T1 - Premier principe de la thermodynamique|L.P. 12 - T1 - Premier principe de la thermodynamique]]
- [[Aggregation Physique-Chimie/LP/L.P. 13 - T0 - Évolution et condition d’équilibre d’un système thermodynamique fermé|L.P. 13 - T0 - Évolution et condition d’équilibre d’un ]]

**Origine :** cette fiche intègre et complète votre document *Semaine 1 — Thermodynamique et calorimétrie* (fiche de cours, 12 exercices corrigés, montage « Mesures calorimétriques », leçon et questions-pièges). Tous les résultats numériques ont été recalculés. **Concours :** leçons « Premier principe », « Évolution et condition d'équilibre d'un système fermé », « Machines thermiques réelles », « Transitions de phase » (L.P. 12–15) ; montage de calorimétrie. Théorie : [[Thermodynamique]], [[Entropie]].

## 1. Cours
$\mathrm dU=\delta W+\delta Q$ ; $H=U+PV$, $\Delta H=Q_P$ (monobare, travail des seules forces de pression). $\mathrm dS=\delta S_e+\delta S_c$ avec $\delta S_e=\delta Q/T_{\rm ext}$, $\delta S_c\ge0$. Gaz parfait : $C_V=nR/(\gamma-1)$, $\Delta S=nC_V\ln\frac{T_2}{T_1}+nR\ln\frac{V_2}{V_1}$ ; adiabatique réversible : $PV^\gamma$, $TV^{\gamma-1}$ constants. Moteur ditherme $\eta\le1-T_f/T_c$ ; réfrigérateur $e\le T_f/(T_c-T_f)$ ; pompe à chaleur $e\le T_c/(T_c-T_f)$ ; Otto $\eta=1-a^{1-\gamma}$. Clapeyron $\mathrm dP/\mathrm dT=L/(T\Delta v)$. **Calorimétrie** : $Q=mc\Delta T$, valeur en eau $\mu$, méthode des mélanges $\sum Q_i=0$ en système isolé.
**Valeurs à connaître** : $c_{\rm eau}=4{,}18$ J g$^{-1}$K$^{-1}$, $c_{\rm glace}=2{,}1$, $L_f=334$ J/g, $L_v(100\,^\circ\mathrm C)=2\,257$ J/g, $c_{\rm Cu}=385$, $c_{\rm Al}=900$, $c_{\rm Fe}=450$ J kg$^{-1}$K$^{-1}$, $\gamma_{\rm air}=1{,}40$.

## 2. Exercices (vos 12 exercices, ordonnés par difficulté)
>[!question]+ **Ex. 1 — ★ classique : détente de Joule–Gay-Lussac**
>$n$ moles de gaz parfait, enceinte adiabatique, $V\to2V$ dans le vide. $\Delta T$, $\Delta S$, entropie créée.

>[!success]- Solution
>$W=Q=0$ donc $\Delta U=0$ et $\Delta T=0$. Chemin réversible isotherme : $\Delta S=nR\ln2=5{,}76$ J/K pour $n=1$. Adiabatique : $S_e=0$, donc $S_c=\Delta S>0$ : irréversible.

>[!question]+ **Ex. 2 — ★ classique : compression de l'air**
>$1$ mol d'air ($\gamma=1{,}4$), $293$ K, $1$ bar, comprimée adiabatiquement réversiblement à $V/10$.

>[!success]- Solution
>$T_2=293\times10^{0{,}4}=736$ K ; $P_2=10^{1{,}4}=25{,}1$ bar ; $W=\Delta U=\tfrac52R(736-293)=9{,}2$ kJ. La température dépasse l'auto-inflammation du gazole : principe du moteur Diesel.

>[!question]+ **Ex. 3 — ★ classique : Carnot et Otto**
>(a) Moteur de Carnot entre $600$ K et $300$ K recevant $1\,000$ J. (b) Otto de taux $10$ pour l'air, à comparer à Carnot entre $300$ K et $2\,000$ K.

>[!success]- Solution
>(a) $\eta=0{,}5$, $W=500$ J, $Q_f=-500$ J, $\sum Q/T=1{,}667-1{,}667=0$ : $S_c=0$. (b) $\eta_{\rm Otto}=1-10^{-0{,}4}=0{,}60$ ; Carnot $1-300/2000=0{,}85$ ; réel $\sim0{,}3$ (frottements, pertes, combustion).

>[!question]+ **Ex. 4 — ★ classique : pompe à chaleur**
>Source à $273$ K, maison à $313$ K. Efficacité maximale ; énergie thermique par kWh électrique si le rendement vaut la moitié de l'idéal.

>[!success]- Solution
>$e_{\max}=313/40=7{,}8$ ; demi-idéal : $3{,}9$ kWh de chaleur par kWh électrique. L'efficacité décroît quand l'écart de température croît.

>[!question]+ **Ex. 5 — ★★ astucieux : mélange d'eaux et entropie créée**
>$200$ g à $80\,^\circ$C et $300$ g à $20\,^\circ$C, calorimètre parfait.

>[!success]- Solution
>$T_f=(200\times80+300\times20)/500=44\,^\circ$C $=317{,}15$ K. $S_c=c[m_1\ln(T_f/T_1)+m_2\ln(T_f/T_2)]=4{,}18[200\times(-0{,}1075)+300\times0{,}0787]=8{,}8$ J/K $>0$. Elle ne s'annule que si $T_1=T_2$ : tout mélange de corps à températures différentes est irréversible.

>[!question]+ **Ex. 6 — ★★ astucieux : valeur en eau et chaleur latente**
>(a) Calorimètre avec $250$ g d'eau à $20{,}0\,^\circ$C, ajout de $100$ g à $80{,}0\,^\circ$C, $T_f=35{,}8\,^\circ$C : $\mu$. (b) Avec $\mu=30$ g et $300$ g d'eau à $25\,^\circ$C, on ajoute $50$ g de glace à $0\,^\circ$C : $T_f$ ?

>[!success]- Solution
>(a) $(250+\mu)(15{,}8)=100\times44{,}2$, $250+\mu=279{,}7$, $\mu\approx30$ g. Avec $u(T)=0{,}1$ K, $u(T_f-T_i)/(T_f-T_i)\approx1\%$ : $u(\mu)\approx3$ g, peu critique devant $250$ g. (b) Vérification : $330\times4{,}18\times25=34{,}5$ kJ $>50\times334=16{,}7$ kJ, la glace fond entièrement. Bilan : $330\times4{,}18(25-T_f)=50\times334+50\times4{,}18\,T_f$, soit $T_f=17\,785/1\,588{,}4=11{,}2\,^\circ$C. Essuyer la glace avant pesée pour ne pas ajouter d'eau à $0\,^\circ$C.

>[!question]+ **Ex. 7 — ★★ astucieux : Clapeyron**
>(a) $\mathrm dP/\mathrm dT$ pour la vaporisation de l'eau à $100\,^\circ$C ($L_v=2{,}257\times10^6$ J/kg, $v_{\rm vap}=1{,}673$ m³/kg). (b) Pourquoi la pente de fusion de l'eau est-elle négative ?

>[!success]- Solution
>(a) $\dfrac{2{,}257\times10^6}{373{,}15\times1{,}673}=3{,}6$ kPa/K (de $101{,}3$ à $\approx105$ kPa entre $100$ et $101\,^\circ$C). (b) Fusion : $L_f=334$ kJ/kg, $\Delta v=(1{,}000-1{,}091)\times10^{-3}=-9{,}1\times10^{-5}$ m³/kg (la glace est moins dense), donc $\mathrm dP/\mathrm dT=334\times10^3/(273{,}15\times(-9{,}1\times10^{-5}))=-13{,}4$ MPa/K : comprimer abaisse la température de fusion (patinage, mouvement des glaciers, mais l'effet est minime : $-0{,}0075$ K/bar).

>[!question]+ **Ex. 8 — ★★ astucieux : Maxwell et mélange de gaz**
>(a) Montrer $(\partial S/\partial V)_T=(\partial P/\partial T)_V$ ; $\Delta S$ et $\Delta G$ d'une détente isotherme réversible de gaz parfait. (b) Entropie et enthalpie libre de mélange de $1$ mol de $\mathrm{N_2}$ et $1$ mol de $\mathrm{O_2}$.

>[!success]- Solution
>(a) De $\mathrm dF=-S\,\mathrm dT-P\,\mathrm dV$ et de l'égalité des dérivées croisées. Gaz parfait : $(\partial P/\partial T)_V=nR/V$, $\Delta S=nR\ln(V_2/V_1)$ ; $\Delta G=nRT\ln(P_2/P_1)=-T\Delta S$ car $\Delta H=0$. (b) $\Delta S=-n_{\rm tot}R\sum x_i\ln x_i=2R\ln2=11{,}5$ J/K ; $\Delta G=-T\Delta S=-3{,}4$ kJ à $298$ K. Identique pour tout couple de gaz **discernables** ; nul pour deux échantillons d'un même gaz (paradoxe de Gibbs, levé par l'indiscernabilité, voir [[Ensembles statistiques]]).

>[!question]+ **Ex. 9 — ★★★ problème : travail perdu**
>Un transfert $Q=1\,000$ J de $400$ K à $300$ K (thermostats). Entropie créée ; travail récupérable avec une machine de Carnot.

>[!success]- Solution
>$S_c=Q(1/300-1/400)=0{,}83$ J/K. Une machine de Carnot entre $400$ K et $300$ K fournirait $W=Q(1-300/400)=250$ J $=T_0S_c$ avec $T_0=300$ K : **théorème de Gouy–Stodola**, le travail perdu est $T_0S_c$.

>[!question]+ **Ex. 10 — ★★★ docteur : correction des pertes calorimétriques**
>Lors d'une mesure de $L_f$, la température dérive de $0{,}02$ K/min avant et après le mélange (loi de Newton). Comment corriger $\Delta T$ ?

>[!success]- Solution
>On enregistre $T(t)$ avant et après l'événement, on extrapole les **deux** droites de dérive à l'instant $t^*$ où l'aire sous la courbe avant $t^*$ égale l'aire au-dessus après $t^*$ (méthode de Regnault–Pfaundler) : $\Delta T_{\rm corr}$ est l'écart entre les droites extrapolées à $t^*$. Si $|\dot T|=0{,}02$ K/min et le mélange dure $5$ min, la correction est $\le0{,}1$ K, soit $\sim1\%$ de $\Delta T=10$ K, du même ordre que l'incertitude de lecture : elle doit figurer dans le budget d'incertitudes ([[Dosages, incertitudes et métrologie]]). Conseil : choisir une température initiale de l'eau **inférieure** à l'ambiante de la moitié de l'écart final pour équilibrer les pertes.

## 3. Montage « Mesures calorimétriques » (4 manipulations)
1. **Valeur en eau** : méthode des mélanges (Ex. 6a) et méthode électrique $UIt=(m_{\rm eau}+\mu)c\,\Delta T$ ; comparer. 2. **Capacité thermique d'un métal** : cylindre de Cu chauffé à $100\,^\circ$C puis plongé : attendu $385$ J kg$^{-1}$K$^{-1}$, soit $24{,}5$ J mol$^{-1}$K$^{-1}$, comparé à Dulong–Petit ($3R=24{,}9$), voir [[Phonons et capacités thermiques]]. 3. **Chaleur latente de fusion** : attendu $334$ J/g ; erreurs usuelles $5$ à $10\%$ ; la masse de glace et $\Delta T$ dominent. 4. **Rapport $\gamma$ de Clément–Désormes** : $\gamma=\ln(P_1/P_0)/\ln(P_1/P_2)\approx h_1/(h_1-h_2)$ ; attendu $1{,}40$ ; pièges : durée d'ouverture, fuites. **Incertitudes** : type B de lecture $u=r/\sqrt{12}$ ($0{,}1$ K donne $0{,}03$ K) ; propagation des produits de puissances ; compatibilité par $E_n<2$.

## 4. Leçon « Premier et deuxième principes » (40 min) et questions-pièges
I. Premier principe (10 min) : $U$, $W$, $Q$, $H$, expérience $UIt=mc\Delta T$. II. Deuxième principe (12 min) : entropie créée, Joule, mélange, transfert. III. Applications (13 min) : machines, Otto, pompe à chaleur. Conclusion (3 min) : potentiels, équilibres chimiques, physique statistique. **Questions** : pourquoi $\Delta S\ne\int\delta Q/T$ si irréversible ? une adiabatique est-elle isentropique (seulement si réversible) ? que vaut $C_P-C_V$ pour un liquide (très faible) ? que devient $\eta_{\rm Carnot}$ si $T_f\to0$ (troisième principe) ? **Erreurs** : confondre chaleur et température ; oublier le signe ; utiliser $\gamma$ sans préciser gaz parfait, réversible, adiabatique.

Liens : [[Gaz réels, machines et bilans thermiques]] · [[Thermodynamique chimique et équilibres]] · [[Transitions de phase]] · [[Agrégation de physique, épreuves et méthode]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Gaz réels, machines et bilans thermiques]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
