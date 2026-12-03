---
feature: Journal-2026/01-Daily/2026-11-30/pieces-jointes/Capture d’écran 2026-12-01 à 11.26.33.png
thumbnail: thumbnails/resized/89c5a2bf74ca3515fd0c04f88a65c3c8_86cf658e.webp
---
# 2026-12-01-PWVAbsorption


## Travail sur la resolution

> [!success] My old work on Photometric simulation
> https://github.com/sylvielsstfr/mySIT-COM2025/tree/main/notebooks/2025-06-26-AuxtelSpectroscopy/2025-10-14-PhotometricResolution

- article on Correction to the Beer–Lambert–Bouguer law for optical absorption from Haim Abitan
- see my notebook on the model https://github.com/sylvielsstfr/mySIT-COM2025/blob/main/notebooks/2025-06-26-AuxtelSpectroscopy/2025-10-14-PhotometricResolution/SimpleForwardModelForTransmissionMeasurement.ipynb

![[Capture d’écran 2026-12-01 à 11.26.33.png]]


### Phénomène de saturation

Lorsque le PWV augmente, les centres des raies deviennent opaques en premier, puis les ailes sont progressivement affectées.

La bande spectrale perd donc progressivement sa sensibilité à une augmentation de la colonne d'eau.

C'est ce que l'on appelle couramment la saturation des raies ou _line saturation_, à distinguer de la saturation optique par pompage du milieu.

#### **3.2. Pourquoi la transmission intégrée n'est plus exponentielle**

Supposons que le spectre instrumental soit \(S(\lambda)\), incluant la réponse du détecteur et la transmission du filtre.

La transmission effective mesurée est :

$$T_{\mathrm{eff}}(PWV)= \frac{ \int S(\lambda) \exp[-PWV\,k(\lambda)]\,d\lambda }{ \int S(\lambda)\,d\lambda }$$

où $k(\lambda)$ est le coefficient d'absorption par unité de PWV.
Cette équation est fondamentale pour ton problème.
On ne peut généralement pas écrire :

$T_{\mathrm{eff}}=\exp(-a\,PWV)$

avec un coefficient $a$ constant.
En effet, les différentes longueurs d'onde ne contribuent pas de la même façon : certaines sont déjà opaques, tandis que d'autres restent transparentes.
Ce phénomène est bien décrit dans la littérature sur la mesure de la vapeur d'eau par photométrie proche infrarouge. Un document technique de la NASA consacré à la mesure de la vapeur d'eau dans la bande à 940 nm donne explicitement cette formulation de la transmission pondérée par la bande et montre pourquoi elle ne suit plus une exponentielle simple.

[NASA Technical Reports Server+1](https://ntrs.nasa.gov/api/citations/20010074719/downloads/20010074719.pdf?utm_source=chatgpt.com#page=8)

Il faut cependant distinguer deux choses :

- Les raies situées dans les régions fortement absorbantes, dont les centres peuvent être complètement opaques.
- Les régions de transmission intermédiaire, qui restent sensibles à la quantité de vapeur d'eau.

Pour ton projet, je ne chercherais donc pas à déterminer un coefficient d'absorption moyen constant sur toute la bande Y.

Je chercherais plutôt à déterminer la fonction :

$T_Y(PWV)$

en utilisant un calcul spectroscopique détaillé.

#### **Une propriété mathématique intéressante**

On peut même montrer que la pente de la transmission effective diminue lorsque le PWV augmente.

En posant :

$T(u)=\langle e^{-uk(\lambda)}\rangle$

où $u$ représente le PWV, on obtient :

$\frac{d\ln T}{du} =-\langle k\rangle_u$

et :

$\boxed{ \frac{d^2\ln T}{du^2} =\mathrm{Var}_u(k)\geq 0 }$

La moyenne est ici pondérée par la transmission.
Cela signifie que le logarithme de la transmission devient progressivement moins pentu avec le PWV. 
C'est une propriété générale de l'intégration sur une bande présentant des coefficients d'absorption différents.

C'est une démonstration mathématique très directe de la non-linéarité que tu recherches.

La moyenne $\langle k\rangle_u$ est prise sur la longueur d'onde $\lambda$, mais avec une **pondération qui dépend du PWV** $u$.

Partons de :

$T(u)=\frac{\int S(\lambda)e^{-uk(\lambda)}d\lambda} {\int S(\lambda)d\lambda}$

On définit la moyenne pondérée par :

$\boxed{ \langle k\rangle_u = \frac{\int S(\lambda)k(\lambda)e^{-uk(\lambda)}d\lambda} {\int S(\lambda)e^{-uk(\lambda)}d\lambda} }$

On obtient alors :

$\boxed{ \frac{d\ln T}{du}=-\langle k\rangle_u }$

**Interprétation physique :**

- Pour $u=0$, toutes les longueurs d'onde contribuent selon leur poids instrumental $S(\lambda)$.
- Lorsque \(u\) augmente, les longueurs d'onde fortement absorbées contribuent de moins en moins au flux transmis.
- La moyenne \(\langle k\rangle_u\) diminue donc progressivement.
C'est précisément l'origine de la saturation apparente de la transmission intégrée.
On peut également montrer que :

$\boxed{ \frac{d\langle k\rangle_u}{du} =-\mathrm{Var}_u(k)\leq 0 }$

C'est-à-dire que la diminution de la sensibilité de la transmission au PWV est directement gouvernée par la variance spectrale du coefficient d'absorption $k(\lambda)$.

**Conséquence intéressante pour AuxTel :** plus les coefficients d'absorption varient fortement à l'intérieur de la bande spectrale, plus la non-linéarité de la transmission intégrée est importante. C'est une raison supplémentaire de conserver l'information spectrale plutôt que de travailler uniquement avec une photométrie intégrée dans Y.


> [!question]
> Maintenant quel est le formalisme equivalent pour le telescope principal LSST qui fonctionne en photométrie : dans une bande spectrale b de LSST, centrée en lambda_b, S(lambda) est S_nu(lambda) se développe à l'ordre 1 et comprend un terme S_nu(lambda_b) et un terme dS_nu/d lambda (lambda_b) x (lambda-lambda_b).


Oui. Pour le télescope principal Rubin-LSST, qui mesure le flux intégré dans une bande photométrique \(b\), on peut construire exactement le même formalisme, en introduisant explicitement la dépendance spectrale du flux de l'étoile.

Il y a toutefois une subtilité importante : **LSST est un détecteur photonique (CCD)**. Il faut donc tenir compte de la conversion du flux énergétique en nombre de photons, qui introduit un facteur $1/\lambda$ lorsque l'on exprime le flux en $S_\nu$ et que l'on intègre sur $d\lambda$.

#### **1. Signal photométrique dans une bande LSST**

Notons :

- $S_\nu(\lambda)$ : flux spectral de l'étoile ;
- $R_b(\lambda)$ : réponse instrumentale de la bande $b$, incluant filtre, optique et rendement quantique du CCD ;
- $k(\lambda)$ : coefficient d'absorption de la vapeur d'eau par unité de PWV ;
- $u=PWV$.
    

Le nombre de photons détectés est proportionnel à :

$C_b(u)= \int R_b(\lambda) \frac{S_\nu(\lambda)}{h\lambda} e^{-uk(\lambda)}d\lambda.$


$\boxed{ C_b(u)= \frac{1}{h} \int S_\nu(\lambda)R_b(\lambda) \frac{1}{\lambda} e^{-uk(\lambda)}d\lambda }$

Les constantes de proportionnalité sans importance pour notre discussion sont omises.
On peut donc définir :

$W_b(\lambda)=\frac{R_b(\lambda)}{h\lambda}.$

Et écrire plus simplement :

$\boxed{ C_b(u)= \int W_b(\lambda)S_\nu(\lambda) e^{-uk(\lambda)}d\lambda }$

C'est l'équivalent de ton expression spectroscopique précédente, mais intégré sur la bande photométrique.

#### **2. Développement du spectre stellaire à l'ordre 1**

On développe maintenant $S_\nu(\lambda)$ au premier ordre autour de la longueur d'onde centrale $\lambda_b$ :

$S_\nu(\lambda)\simeq S_{\nu,b}+ \left.\frac{dS_\nu}{d\lambda}\right|_{\lambda_b} (\lambda-\lambda_b).$

Pour alléger les expressions, posons :

$a_b=S_{\nu,b}$

et

$s_b=\left.\frac{dS_\nu}{d\lambda}\right|_{\lambda_b}.$

On obtient :

$C_b(u)= a_b\int W_b(\lambda)e^{-uk(\lambda)}d\lambda + s_b\int W_b(\lambda)(\lambda-\lambda_b) e^{-uk(\lambda)}d\lambda.$

Introduisons deux intégrales :

$I_{b,0}(u)= \int W_b(\lambda)e^{-uk(\lambda)}d\lambda$

et

$I_{b,1}(u)= \int W_b(\lambda)(\lambda-\lambda_b) e^{-uk(\lambda)}d\lambda.$

Le signal photométrique devient :

$\boxed{ C_b(u)=a_b I_{b,0}(u)+s_b I_{b,1}(u) }$

C'est une première expression intéressante : le signal dépend de deux contributions, l'une liée au niveau du spectre stellaire au centre de la bande, l'autre à sa pente spectrale.

#### **3. Transmission effective dans la bande b**

On définit la transmission photométrique effective par :

$T_b(u)=\frac{C_b(u)}{C_b(0)}.$

Ainsi :

$\boxed{ T_b(u)= \frac{ a_b I_{b,0}(u)+s_b I_{b,1}(u) }{ a_b I_{b,0}(0)+s_b I_{b,1}(0) } }$

Cette expression est l'équivalent photométrique de la transmission intégrée que nous avions écrite pour AuxTel.

#### **4. Dérivée logarithmique : le résultat important**

En dérivant par rapport au PWV :

$\frac{d\ln T_b}{du} = \frac{1}{C_b(u)} \frac{dC_b(u)}{du}.$

Or :

$\frac{dC_b}{du} = -\int W_b(\lambda)S_\nu(\lambda) k(\lambda)e^{-uk(\lambda)}d\lambda.$

On retrouve donc :

$\boxed{ \frac{d\ln T_b}{du} =-\langle k\rangle_{b,u} }$

avec :

$\boxed{ \langle k\rangle_{b,u} = \frac{ \int W_b(\lambda)S_\nu(\lambda) k(\lambda)e^{-uk(\lambda)}d\lambda }{ \int W_b(\lambda)S_\nu(\lambda) e^{-uk(\lambda)}d\lambda } }$

En utilisant ton développement à l'ordre 1 :

$\boxed{ \langle k\rangle_{b,u} = \frac{ a_b J_{b,0}(u)+s_b J_{b,1}(u) }{ a_b I_{b,0}(u)+s_b I_{b,1}(u) } }$

où :

$J_{b,0}(u)= \int W_b(\lambda)k(\lambda)e^{-uk(\lambda)}d\lambda$

et

$J_{b,1}(u)= \int W_b(\lambda)(\lambda-\lambda_b) k(\lambda)e^{-uk(\lambda)}d\lambda.$

On retrouve donc exactement la même structure mathématique que précédemment, mais avec une pondération qui dépend maintenant du spectre de l'étoile et de la réponse instrumentale de LSST.

#### **5. Conséquence pour la photométrie LSST : dépendance en couleur**

C'est ici que le développement à l'ordre 1 devient particulièrement intéressant.

La pente spectrale :

$\frac{s_b}{a_b} = \left. \frac{d\ln S_\nu}{d\lambda} \right|_{\lambda_b}$

dépend de la couleur de l'étoile.

Par conséquent :

$\boxed{ T_b(u)=T_b(u,\mathrm{couleur\ de\ l'étoile}) }$

Deux étoiles observées dans la même bande LSST, avec le même PWV, peuvent donc présenter des atténuations photométriques légèrement différentes si leurs spectres ont des pentes différentes dans la bande.

C'est une forme de dépendance chromatique de l'extinction atmosphérique.

Elle est particulièrement intéressante pour Rubin, car elle peut intervenir dans les corrections photométriques de précision.

#### **6. Une propriété mathématique reste valable**

On retrouve également :

$\boxed{ \frac{d^2\ln T_b}{du^2} = \mathrm{Var}_{b,u}(k)\geq 0 }$

La variance est maintenant calculée avec la pondération :

$W_b(\lambda)S_\nu(\lambda)e^{-uk(\lambda)}.$

Cela signifie que la transmission photométrique intégrée présente elle aussi une non-linéarité intrinsèque avec le PWV.

#### **7. Une remarque importante pour ton analyse Rubin**

Je distinguerais trois niveaux de modélisation :

| Modèle          | Spectre stellaire                      | Utilisation                        |
| --------------- | -------------------------------------- | ---------------------------------- |
| Ordre 0         | $S_\nu(\lambda)=S_{\nu,b}$             | Première approximation             |
| Ordre 1         | $S_{\nu,b}+s_b(\lambda-\lambda_b)$     | Dépendance en couleur              |
| Spectre complet | $S_\nu(\lambda)$ mesuré ou synthétique | Modélisation photométrique précise |

Pour ton travail, je pense que l'ordre 1 constitue un très bon point de départ analytique.

Il permet notamment de séparer :

- l'effet de la forme spectrale de l'absorption H₂O ;
- l'effet de la largeur de la bande LSST ;
- l'effet de la couleur de la source.

**Une dernière précaution :** $\lambda_b$, longueur d'onde centrale nominale du filtre, n'est pas nécessairement le barycentre de la réponse pondérée. 
Si l'on choisit un développement autour du barycentre de $W_b(\lambda)$, alors $I_{b,1}(0)=0$, ce qui simplifie certaines expressions. Mais ce choix ne garantit pas que $I_{b,1}(u)=0$, car l'absorption de l'eau modifie la pondération spectrale.

C'est justement cette différence qui peut être intéressante à étudier pour quantifier les effets chromatiques du PWV sur les mesures photométriques de Rubin.


> [!question]
> Peux tu me donner $\lambda_b$ pour avoir $I_{b,1}(0)=0$,


Pour avoir :

$I_{b,1}(0)=0$

il suffit de choisir $\lambda_b$ comme le barycentre spectral de la réponse photonique de la bande LSST.

Repartons de la définition :

$I_{b,1}(u)= \int W_b(\lambda)(\lambda-\lambda_b) e^{-uk(\lambda)}d\lambda$

À $u=0$ :

$I_{b,1}(0)= \int W_b(\lambda)(\lambda-\lambda_b)d\lambda=0.$

En développant :

$\int W_b(\lambda)\lambda\,d\lambda - \lambda_b\int W_b(\lambda)d\lambda=0.$

On obtient donc :

$\boxed{ \lambda_b= \frac{\displaystyle\int \lambda W_b(\lambda)d\lambda} {\displaystyle\int W_b(\lambda)d\lambda} }$

Or, pour LSST, nous avons défini :

$W_b(\lambda)=\frac{R_b(\lambda)}{\lambda}.$

Finalement :

$\boxed{ \lambda_b= \frac{\displaystyle\int R_b(\lambda)d\lambda} {\displaystyle\int \frac{R_b(\lambda)}{\lambda}d\lambda} }$

#### **Interprétation**

C'est la longueur d'onde moyenne pondérée par la réponse photonique du système.

Elle correspond précisément au premier moment de la réponse normalisée :

$\phi_b(\lambda)= \frac{R_b(\lambda)/\lambda} {\displaystyle\int R_b(\lambda)/\lambda\,d\lambda}.$

Ainsi :

$\boxed{\lambda_b=\int\lambda\phi_b(\lambda)d\lambda}$

Cette définition est cohérente avec le formalisme photométrique décrit dans le _LSST Science Book_, équations 2.1 à 2.4.

lsst.org+1

#### **Une conséquence intéressante pour ton développement**

Avec ce choix de $\lambda_b$, on a :

$I_{b,1}(0)=0$

et donc :

$C_b(0)=\frac{1}{h}S_{\nu,b}I_{b,0}(0).$

La transmission devient :

$\boxed{ T_b(u)= \frac{ I_{b,0}(u)+ \alpha_b I_{b,1}(u) }{ I_{b,0}(0) } }$

avec :

$\alpha_b= \frac{1}{S_{\nu,b}} \left.\frac{dS_\nu}{d\lambda}\right|_{\lambda_b}.$

C'est particulièrement intéressant : **la dépendance en couleur de l'étoile intervient uniquement dans le terme** $I_{b,1}(u)$, puisque le terme correspondant s'annule à PWV nul.
Attention toutefois : $I_{b,1}(u)$ n'est généralement plus nul lorsque $u>0$. C'est précisément ce qui traduit le couplage entre la pente spectrale de l'étoile et l'absorption de l'eau.
C'est une propriété utile pour construire un modèle analytique des corrections chromatiques du PWV dans les bandes photométriques Rubin.




> [!question]
> Peux tu expliquer :
> 
> La moyenne est ici pondérée par la transmission.
> Cela signifie que le logarithme de la transmission devient progressivement moins pentu avec le PWV. 
> C'est une propriété générale de l'intégration sur une bande présentant des coefficients d'absorption différents.



On peut donc écrire :

$\langle k\rangle_u= \frac{ \int W(\lambda)k(\lambda)e^{-uk(\lambda)}d\lambda }{ \int W(\lambda)e^{-uk(\lambda)}d\lambda }.$

C'est ce que signifie _moyenne pondérée par la transmission_.

**Interprétation physique :**

Les longueurs d'onde fortement absorbées ont un grand $k(\lambda)$, mais leur transmission $e^{-uk(\lambda)}$ devient rapidement faible.
Elles contribuent donc de moins en moins au signal détecté.
À l'inverse, les longueurs d'onde faiblement absorbées continuent à transmettre une grande partie de leur flux et prennent progressivement davantage de poids dans le signal mesuré.

Autrement dit, lorsque le PWV augmente, le détecteur voit de plus en plus préférentiellement les longueurs d'onde qui sont les moins absorbées.

**3. Pourquoi le logarithme de la transmission devient-il moins pentu ?**

C'est une conséquence mathématique directe de ce mécanisme.

Nous avons :

$\frac{d\ln T}{du}=-\langle k\rangle_u.$

Calculons maintenant la dérivée de cette moyenne :

$\frac{d\langle k\rangle_u}{du} = -\langle k^2\rangle_u+\langle k\rangle_u^2.$

Or :

$\mathrm{Var}_u(k) = \langle k^2\rangle_u-\langle k\rangle_u^2.$

Donc :

$\boxed{ \frac{d\langle k\rangle_u}{du} = -\mathrm{Var}_u(k)\leq 0 }$

Et par conséquent :

$\boxed{ \frac{d^2\ln T}{du^2} = \mathrm{Var}_u(k)\geq 0 }$

C'est le résultat essentiel.

- La dérivée première de $\ln T$ est négative, mais sa dérivée seconde est positive.
- Cela signifie que $\ln T$ est une fonction convexe : sa pente négative devient progressivement moins importante en valeur absolue.

#### **4. Illustration avec deux longueurs d'onde**

Prenons un modèle volontairement simple avec deux longueurs d'onde qui contribuent initialement de manière égale au signal.

- Première longueur d'onde : $k_1=1$.
- Deuxième longueur d'onde : $k_2=5$.

La transmission intégrée est :

$T(u)=\frac{1}{2} \left(e^{-u}+e^{-5u}\right).$

Transmission intégrée

Deux contributions spectrales avec k₁ = 1 et k₂ = 5, de poids initiaux égaux.

![[Capture d’écran 2026-12-01 à 14.38.21.png]]


- On voit que la composante fortement absorbée ($k=5$) disparaît rapidement du signal.

- Logarithme de la transmission:
- La pente négative devient progressivement moins forte.


![[Capture d’écran 2026-12-01 à 14.39.20.png]]





À mesure que $u$  augmente, la composante $k=5$  devient négligeable et le signal est essentiellement constitué de la composante $k=1$.

- La pente de $\ln T$ tend donc vers :

$\lim_{u\rightarrow\infty} \frac{d\ln T}{du}=-1.$

Elle ne tend plus vers la moyenne initiale des deux coefficients, qui était 3.

#### **5. Une conséquence particulièrement intéressante pour Rubin-LSST**

Il y a deux situations à distinguer.

**Cas 1 : coefficient d'absorption constant dans la bande**

Si :

$k(\lambda)=k_0$

alors :

$T(u)=e^{-uk_0}$

et :

$\frac{d^2\ln T}{du^2}=0.$

La loi de Beer-Lambert reste valable même après intégration photométrique.

**Cas 2 : coefficient d'absorption variable dans la bande**

Si $k(\lambda)$ varie fortement, alors :

$\mathrm{Var}_u(k)>0$

et la transmission intégrée n'est plus exponentielle.

C'est précisément la situation des bandes photométriques qui contiennent des raies d'absorption de H₂O.

#### **6. Ce que cela signifie pour ton analyse AuxTel / LSST**

Je retiendrais une conséquence importante : la sensibilité photométrique au PWV est donnée par :

$\boxed{ \frac{d\ln T_b}{dPWV} = -\langle k\rangle_{b,PWV} }$

et cette sensibilité dépend elle-même du PWV.

On peut donc définir une sensibilité différentielle :

$\mathcal{S}_b(PWV)= -\frac{d\ln T_b}{dPWV}.$

- Elle diminue avec le PWV, dès lors que le coefficient d'absorption présente une dispersion spectrale dans la bande.
- Cela donne une manière quantitative de caractériser la saturation apparente d'une bande photométrique.

**Une nuance importante :** il ne s'agit pas d'une saturation absolue de l'absorption. Si toutes les longueurs d'onde de la bande ont un coefficient strictement positif, la transmission continue à tendre vers zéro lorsque le PWV tend vers l'infini. La pente logarithmique tend vers le plus petit coefficient d'absorption accessible dans la bande (ou vers sa borne inférieure).

C'est donc une perte progressive de sensibilité, et non un plateau nécessairement non nul de la transmission.

Pour Rubin, cette distinction est importante : elle permet de quantifier à partir de quel PWV une bande donnée devient moins performante pour mesurer la vapeur d'eau atmosphérique.



> [!question]
> Le probleme n'est pas tant de mesurer PWV avec LSST, mais de corriger la photométrie des étoiles de LSST  quand on connait PWV mesuré par Auxtel.

Oui, et cela change sensiblement la formulation du problème. **L'objectif n'est pas d'estimer le PWV à partir des données photométriques de LSST, mais de construire une correction photométrique dépendant du PWV mesuré indépendamment par AuxTel.**

Il faut donc considérer le PWV comme une donnée d'entrée connue, et calculer son effet sur le flux mesuré de chaque étoile LSST.

#### **1. Le problème physique**

Pour une étoile \(i\), observée dans une bande \(b\), le nombre de photons détectés est :

$C_{i,b}(u)= \int W_b(\lambda)\,S_{\nu,i}(\lambda)\, e^{-u k(\lambda)}\,d\lambda,$

où :

- $u$ est le PWV mesuré par AuxTel, éventuellement corrigé de la masse d'air ;
- $k(\lambda)$ est le coefficient d'absorption de la vapeur d'eau par unité de PWV ;
- $S_{\nu,i}(\lambda)$ est le spectre de l'étoile ;
- $W_b(\lambda)$ comprend la réponse instrumentale et le facteur de conversion en photons (proportionnel à $R_b(\lambda)/\lambda$, selon la convention de throughput).
    

La quantité importante est le rapport entre le flux observé avec vapeur d'eau et le flux de référence sans absorption de vapeur d'eau :

$T_{i,b}(u)= \frac{C_{i,b}(u)}{C_{i,b}(0)}.$

La correction en magnitude est alors :

$\boxed{ \Delta m_{i,b}(u) =-2.5\log_{10}T_{i,b}(u) }$

On ajoute cette correction à la magnitude observée pour retrouver la magnitude corrigée de l'absorption atmosphérique due à la vapeur d'eau.

#### **2. Pourquoi la correction dépend de l'étoile**

C'est ici que se trouve, à mon avis, le point essentiel pour LSST.

Même à $PWV$ identique, deux étoiles peuvent avoir des transmissions différentes dans une même bande, parce que leurs distributions spectrales $S_{\nu,i}(\lambda)$ diffèrent.

En effet, les raies d'absorption de H₂O ne sont pas réparties uniformément dans la bande. Une étoile dont le spectre est relativement plus intense dans les régions de forte absorption sera davantage affectée qu'une étoile dont le spectre est concentré dans les fenêtres de transmission.

On a donc :

$T_{i,b}(u)\neq T_{j,b}(u)$

pour deux étoiles de couleurs différentes.

C'est une correction chromatique, qui dépend à la fois du $PWV$ et de la couleur — plus généralement du spectre — de l'étoile.

#### **3. Une stratégie de correction pour LSST**

Je proposerais de séparer le problème en trois étapes.

**Étape 1 — Construire une bibliothèque de transmissions**

À partir d'un modèle de transmission atmosphérique (par exemple MODTRAN ou un calcul utilisant HITRAN/LBLRTM), calculer :

$T_b(u,c)$

sur une grille de $PWV$ et pour une série de spectres stellaires représentatifs. Le paramètre $c$ peut être un indice de couleur, par exemple $g-i$, ou un paramétrage plus complet du SED.

Il faut intégrer ces transmissions avec les courbes de réponse effectives des six bandes LSST.

**Étape 2 — Associer à chaque observation son PWV**

Pour chaque visite LSST, utiliser la mesure AuxTel correspondante, en prenant soin de tenir compte :

- de la différence éventuelle entre les lignes de visée AuxTel et LSST ;
- de la masse d'air ;
- de l'évolution temporelle du PWV ;
- de la différence entre le PWV mesuré par AuxTel et le profil de vapeur d'eau réellement rencontré sur la ligne de visée LSST.
    

**Étape 3 — Appliquer la correction étoile par étoile**

Pour chaque étoile et chaque visite :

$m_{i,b}^{\mathrm{corr}} = m_{i,b}^{\mathrm{obs}} + \Delta m_b(u,c_i),$

où $c_i$ est une information de couleur ou, idéalement, un SED estimé de l'étoile.

Il faudra ensuite examiner les résidus en fonction du PWV, de la couleur, de la masse d'air et du temps pour vérifier que la correction retire bien la composante systématique liée à H₂O.

## **4. Le point que je voudrais souligner**

Il ne faut pas chercher à ajuster une simple loi du type :

$\Delta m_b = a_b\,PWV.$

Cette approximation peut être utile à faible PWV, mais elle ne tient pas compte de deux effets :

1. La non-linéarité de la transmission intégrée dans la bande, liée à la structure en raies de l'absorption de H₂O.
2. La dépendance chromatique de cette transmission, liée au SED de l'étoile.

Une représentation plus physique serait :

$\boxed{ \Delta m_b=f_b(PWV,\mathrm{SED}) }$

C'est cette fonction qu'il faudrait calculer en amont, puis interpoler pour chaque étoile et chaque visite LSST.

**Une question importante pour la suite :** souhaites-tu construire cette correction à partir des spectres stellaires de référence (par exemple Pickles, BOSZ ou PHOENIX), ou plutôt à partir des couleurs photométriques LSST disponibles pour chaque étoile ? La première approche est plus physique ; la seconde est probablement plus directement exploitable dans une chaîne de calibration photométrique.






> [!question]
> A partir de cette equation, 
> $\boxed{ \frac{d^2\ln T_b}{du^2} = \mathrm{Var}_{b,u}(k)\geq 0 }$
> je me demandais si on pouvait expliquer l'erreur irréductible sur la mesure de PWV à partir d'un spectre avec Auxtel ?



Oui, et il y a une idée intéressante à développer. Mais je ferais une distinction importante : **la variance** $\mathrm{Var}_{b,u}(k)$ **caractérise la non-linéarité de la réponse photométrique au PWV ; elle ne constitue pas directement une limite fondamentale à la précision de mesure du PWV.** En revanche, elle permet de comprendre certains aspects de cette limite.

Je distinguerais trois niveaux.

#### **1. Ce que nous apprend la variance de** $k$

On part de la transmission intégrée dans une bande :

$T_b(u)= \frac{\int W_b(\lambda)e^{-u k(\lambda)}d\lambda} {\int W_b(\lambda)d\lambda}.$

On a :

$\frac{d\ln T_b}{du}=-\langle k\rangle_{b,u}$

et

$\frac{d^2\ln T_b}{du^2} =\mathrm{Var}_{b,u}(k)\geq 0.$

Cela signifie que la sensibilité de la transmission intégrée au PWV évolue avec le PWV lui-même :

$\left|\frac{d\ln T_b}{du}\right| =\langle k\rangle_{b,u}.$

Lorsque $u$ augmente, les régions de forte absorption contribuent de moins en moins au flux transmis. La sensibilité moyenne $\langle k\rangle_{b,u}$ diminue donc.

Autrement dit, **plus le PWV est élevé, moins une augmentation supplémentaire de PWV produit une variation importante du flux intégré**.

C'est une perte progressive de sensibilité, qui peut dégrader la précision de l'estimation du PWV à partir d'une mesure photométrique.

#### **2. Mais pour AuxTel, on dispose d'un spectre**

C'est une situation différente de celle d'une mesure photométrique intégrée.

À chaque longueur d'onde, on peut écrire :

$F_{\mathrm{obs}}(\lambda) = F_{\mathrm{ref}}(\lambda) \,e^{-u k(\lambda)}.$

En prenant le logarithme :

$\ln F_{\mathrm{obs}}(\lambda) = \ln F_{\mathrm{ref}}(\lambda)-u k(\lambda).$

La sensibilité locale au PWV est alors :

$\frac{\partial \ln F_{\mathrm{obs}}(\lambda)} {\partial u}=-k(\lambda).$

Si le spectre intrinsèque de la source et la réponse instrumentale étaient parfaitement connus, on pourrait en principe déterminer \(u\) avec une grande précision en exploitant l'ensemble des structures spectrales d'absorption de H₂O.

Mais, en pratique, le spectre de référence n'est pas parfaitement connu. Il faut notamment tenir compte :

- de la forme spectrale intrinsèque de l'étoile ;
- de la calibration en réponse spectrale d'AuxTel ;
- de la résolution spectrale et de la fonction d'étalement instrumentale ;
- du bruit photonique et du bruit de lecture ;
- des incertitudes sur les paramètres atmosphériques autres que le PWV (pression, température, aérosols, etc.).

C'est ici qu'apparaît une limite plus fondamentale : la dégénérescence entre la variation spectrale produite par l'atmosphère et celle produite par la source ou l'instrument.

#### **3. Une expression quantitative de la précision accessible**

On peut formaliser cette question avec l'information de Fisher.

Supposons que le spectre mesuré soit décrit par un modèle $F(\lambda,u)$, avec un bruit gaussien de variance $\sigma^2(\lambda)$. Si tous les paramètres autres que $u$ sont connus, l'information de Fisher sur le PWV est :

$\mathcal I_{uu} = \int \frac{1}{\sigma^2(\lambda)} \left( \frac{\partial F(\lambda,u)}{\partial u} \right)^2d\lambda.$

La borne de Cramér-Rao donne alors :

$\boxed{ \sigma_u \geq \frac{1}{\sqrt{\mathcal I_{uu}}} }$

Cette relation donne la meilleure précision statistique théoriquement accessible pour une mesure donnée.

Mais si le spectre intrinsèque de l'étoile est imparfaitement connu, il faut introduire des paramètres supplémentaires, par exemple une normalisation et une pente spectrale :

$\ln F_{\mathrm{ref}}(\lambda) = a_0+a_1(\lambda-\lambda_0).$

On doit alors marginaliser l'information de Fisher sur ces paramètres nuisibles. L'information réellement disponible sur \(u\) diminue, et l'incertitude sur le PWV augmente.

**C'est précisément la dégénérescence entre la signature spectrale de H₂O et la pente du continuum qui peut produire une limite à la précision de PWV mesurée par AuxTel.**

#### **4. Le lien avec la variance de** $k$

Il existe un lien conceptuel intéressant entre les deux problèmes.

Dans le cas photométrique, on intègre sur la bande : les différentes valeurs de $k(\lambda)$ sont mélangées. La variance de $k$ quantifie la manière dont cette intégration modifie la sensibilité au PWV.

Dans le cas spectroscopique, on conserve l'information en longueur d'onde. On ne mélange donc pas directement les régions de forte et de faible absorption. La structure spectrale des raies de H₂O fournit une information supplémentaire pour séparer l'absorption atmosphérique de la pente du continuum.

Cependant, si la résolution spectrale est insuffisante ou si les raies sont très profondes, cette information peut être partiellement perdue.

#### **5. Ce que je proposerais pour ton étude AuxTel**

Je pense qu'il serait particulièrement intéressant de faire une simulation simple, en partant d'un spectre synthétique :

1. Générer des spectres de transmission atmosphérique pour une grille de PWV.
2. Les convoluer avec la résolution spectrale réelle de Spectractor/AuxTel.
3. Simuler le spectre d'une étoile avec un bruit réaliste.
4. Ajuster simultanément le PWV, la normalisation et la pente du continuum.
5. Comparer l'incertitude obtenue avec celle d'un ajustement où le continuum est supposé parfaitement connu.

On obtiendrait ainsi deux résultats très intéressants :

- la précision statistique intrinsèque sur le PWV, limitée par le bruit et la sensibilité spectrale aux raies d'eau ;
- la dégradation de cette précision due à la dégénérescence avec la forme spectrale de la source.

**Mon point de vue :** pour ton article sur AuxTel et FGCM, cette analyse pourrait donner un argument supplémentaire très solide. Elle permettrait de quantifier non seulement la précision des mesures de PWV d'AuxTel, mais aussi la qualité de la contrainte atmosphérique indépendante que ces mesures apportent à FGCM.

Il faudrait simplement éviter de qualifier la borne de Cramér-Rao d'« erreur irréductible » au sens absolu : elle représente une limite statistique conditionnelle au modèle, au bruit et aux paramètres considérés. Les erreurs systématiques de modèle peuvent encore la dépasser.



> [!question]
> Peux tu m'introduire l'information de Fisher.


Bien sûr. L'information de Fisher est un outil fondamental de la théorie statistique qui permet de répondre à une question très concrète dans ton étude AuxTel :

**Compte tenu d'un spectre mesuré avec un certain bruit et d'un modèle physique de transmission atmosphérique, quelle est la meilleure précision que l'on puisse espérer atteindre sur la mesure du PWV ?**

Elle permet donc de quantifier la quantité d'information contenue dans un spectre sur un paramètre physique, ici le PWV.

Je vais introduire cette notion progressivement, puis l'appliquer à ton problème.

#### **1. Le principe : mesurer un paramètre à partir de données bruitées**

Supposons que l'on mesure une grandeur \(y\), décrite par un modèle qui dépend d'un paramètre \(u\) :

$y=f(u)+\epsilon,$

où :

- $u$ est le paramètre que l'on cherche à déterminer (ici le PWV) ;
- $f(u)$ est la prédiction du modèle ;
- $\epsilon$ est le bruit de mesure.

Prenons un exemple simple : on mesure une intensité qui dépend du PWV selon

$F(u)=F_0 e^{-ku}.$

Si le PWV varie légèrement de $\delta u$, le flux varie de :

$\delta F \simeq \frac{dF}{du}\delta u =-kF(u)\delta u.$

On voit immédiatement deux choses :

- si $k$ est grand, le flux est très sensible au PWV ;
- si le bruit de mesure est important, il devient difficile de détecter une petite variation de PWV.

La précision sur $u$ dépend donc du rapport entre la sensibilité du signal au paramètre et le bruit de mesure.


#### **2. Définition de l'information de Fisher**

Pour une mesure $y$, dont la probabilité de réalisation dépend du paramètre $u$, on définit la fonction de vraisemblance :

$\mathcal L(u)=p(y|u).$

Elle représente la probabilité d'obtenir la mesure $y$ si la valeur réelle du paramètre est $u$.

L'information de Fisher est définie par :

$\boxed{ \mathcal I(u)= -\mathbb E\left[ \frac{\partial^2 \ln\mathcal L(u)} {\partial u^2} \right] }$

où $\mathbb E$ désigne la moyenne sur les réalisations possibles du bruit.

Une autre expression équivalente, sous des conditions régulières, est :

$\mathcal I(u)= \mathbb E\left[ \left(\frac{\partial\ln\mathcal L(u)} {\partial u}\right)^2 \right].$

L'idée est la suivante :

- une vraisemblance très étroite autour de sa valeur maximale signifie que les données déterminent précisément $u$ ;
- une vraisemblance large signifie que plusieurs valeurs de $u$ sont compatibles avec les données.

L'information de Fisher mesure la courbure moyenne de cette vraisemblance en espace logarithmique. Plus elle est grande, plus le paramètre est précisément contraint.

#### **3. Cas d'un bruit gaussien**

C'est le cas le plus utile pour commencer à modéliser les spectres AuxTel.

Supposons que l'on mesure un flux $F_{\mathrm{obs}}$, avec une incertitude gaussienne $\sigma_F$, et que le modèle prévoie $F(u)$.

La vraisemblance s'écrit :

$\mathcal L(u)= \frac{1}{\sqrt{2\pi}\sigma_F} \exp\left[ -\frac{(F_{\mathrm{obs}}-F(u))^2} {2\sigma_F^2} \right].$

En injectant cette expression dans la définition de Fisher, on obtient :

$\boxed{ \mathcal I(u)= \frac{1}{\sigma_F^2} \left(\frac{dF}{du}\right)^2 }$

C'est une expression particulièrement intuitive :

$\mathcal I(u)= \left( \frac{\text{sensibilité du flux au PWV}} {\text{bruit sur le flux}} \right)^2.$

Une mesure apporte beaucoup d'information si le flux varie fortement avec le PWV et si le bruit est faible.

## **4. Application à un spectre AuxTel**

Un spectre contient de nombreux éléments de mesure : les pixels spectraux, ou plus précisément les éléments de résolution indépendants.

Pour chaque longueur d'onde $\lambda_j$, on mesure un flux :

$F_j^{\mathrm{obs}}.$

On suppose que le modèle atmosphérique prédit :

$F_j(u)=F_{\mathrm{ref}}(\lambda_j) e^{-u k(\lambda_j)}.$

Si les bruits des différents éléments spectraux sont indépendants et gaussiens, les informations de Fisher s'additionnent :

$\boxed{ \mathcal I_{uu} = \sum_j \frac{1}{\sigma_j^2} \left( \frac{\partial F_j}{\partial u} \right)^2 }$

Or :

$\frac{\partial F_j}{\partial u} =-k(\lambda_j)F_j(u).$

D'où :

$\boxed{ \mathcal I_{uu} = \sum_j \frac{k(\lambda_j)^2F_j(u)^2} {\sigma_j^2} }$

Cette équation est très intéressante pour AuxTel.

Elle montre que les éléments spectraux contribuent d'autant plus à la mesure du PWV que :

- le coefficient d'absorption $k(\lambda)$ est élevé ;
- le flux transmis reste suffisamment important ;
- le rapport signal/bruit est élevé.

Attention cependant : une raie très profonde n'apporte pas nécessairement beaucoup d'information. Si le flux transmis devient presque nul, son bruit relatif devient important et elle contribue peu à l'information totale.

## **5. La borne de Cramér-Rao : la précision minimale**

L'information de Fisher conduit à une inégalité fondamentale, appelée borne de Cramér-Rao :

$\boxed{ \mathrm{Var}(\hat u)\geq \frac{1}{\mathcal I_{uu}} }$

ou, en termes d'écart-type :

$\boxed{ \sigma_u\geq \frac{1}{\sqrt{\mathcal I_{uu}}} }$

Cette relation donne la meilleure précision statistique théoriquement accessible pour un estimateur non biaisé, dans les conditions du modèle.

Par exemple, si le calcul donne :

$\mathcal I_{uu}=100\ \mathrm{mm}^{-2},$

alors :

$\sigma_u\geq 0.1\ \mathrm{mm}.$

Cela signifie qu'aucune méthode d'ajustement ne peut, dans les conditions statistiques considérées, atteindre une incertitude inférieure à 0,1 mm de PWV avec un estimateur non biaisé.

Il ne s'agit pas d'une garantie que l'on atteindra cette précision : un algorithme réel peut faire moins bien.

#### **6. Le point crucial : la pente du spectre est-elle connue ?**

C'est probablement le point le plus important pour ton étude.

Jusqu'ici, nous avons supposé que $F_{\mathrm{ref}}(\lambda)$  était parfaitement connu.

Mais si le spectre intrinsèque de l'étoile est imparfaitement connu, il faut introduire des paramètres supplémentaires.

Par exemple :

$F_{\mathrm{ref}}(\lambda) =A\exp\left[a_1(\lambda-\lambda_0)\right].$

Le modèle devient :

$F(\lambda)= A\exp\left[ a_1(\lambda-\lambda_0)-u k(\lambda) \right].$

Les paramètres à ajuster sont maintenant :

$\boldsymbol{\theta}=(u,A,a_1).$

On ne calcule plus une seule information de Fisher, mais une matrice :

$\boxed{ \mathcal I_{\alpha\beta} = \sum_j \frac{1}{\sigma_j^2} \frac{\partial F_j}{\partial\theta_\alpha} \frac{\partial F_j}{\partial\theta_\beta} }$

Cette matrice contient :

- l'information sur le PWV ;
- l'information sur la normalisation du spectre ;
- l'information sur sa pente ;
- les corrélations entre ces paramètres.

La covariance minimale théorique est alors donnée par :

$\boxed{ \mathrm{Cov}(\boldsymbol{\theta}) \succeq \mathcal I^{-1} }$

Le symbole $\succeq$ signifie que la différence entre la covariance réelle et cette borne est une matrice semi-définie positive.

En particulier, l'incertitude sur le PWV dépend maintenant de l'inverse de la matrice entière, et pas simplement de $1/\mathcal I_{uu}$.

C'est là que la dégénérescence intervient : si la variation spectrale produite par le PWV ressemble beaucoup à celle produite par une modification de la pente du continuum, les deux paramètres sont difficiles à distinguer. L'incertitude sur le PWV augmente.

#### **7. Le lien avec ta question initiale sur la variance de** $k$

Il faut maintenant distinguer deux situations.

| Spectre intégré (photométrie)                                                         | Spectre résolu (AuxTel)                                                     |
| ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| Les différentes longueurs d'onde sont intégrées ensemble.                             | L'information spectrale est conservée.                                      |
| La dispersion de $k(\lambda)$ entraîne une non-linéarité de la transmission intégrée. | Chaque région spectrale apporte une information différente sur le PWV.      |
| La variance de $k$ décrit la courbure de $\ln T_b(u)$.                                | L'information de Fisher décrit la précision statistique accessible sur $u$. |
| La couleur de l'étoile influence la transmission intégrée.                            | La pente du continuum peut être ajustée comme paramètre nuisance.           |


La variance de $k$ et l'information de Fisher sont donc deux outils complémentaires, mais ils ne mesurent pas la même chose.

#### **8. Ce que je ferais concrètement pour AuxTel**

Je construirais un calcul de Fisher avec les caractéristiques réelles de Spectractor :

1. Utiliser un spectre atmosphérique de référence calculé pour plusieurs valeurs de PWV.
2. Appliquer la résolution spectrale réelle d'AuxTel.
3. Utiliser le spectre d'une étoile et son rapport signal/bruit mesuré.
4. Ajuster simultanément $PWV$, la normalisation et la pente du continuum.
5. Calculer la matrice de Fisher et en déduire $\sigma_{PWV}$.

On pourrait ensuite tracer :

- $\sigma_{PWV}$ en fonction du PWV réel ;
- $\sigma_{PWV}$ en fonction du rapport signal/bruit ;
- $\sigma_{PWV}$ en fonction de la résolution spectrale ;
- l'effet de la liberté laissée à la pente du continuum.

Cela permettrait de répondre quantitativement à une question très précise :

**Quelle est la précision intrinsèque avec laquelle AuxTel peut mesurer le PWV, compte tenu de son spectre, de son bruit et de la dégénérescence entre absorption atmosphérique et pente spectrale de la source ?**

C'est une étude qui pourrait être directement utile pour caractériser la qualité des mesures de PWV transmises à FGCM.


> [!question]
> Quelle est la largeur intrinseque des raies d'absorption de l'eau precipitable dans la bande des 900nm-1000nm ?


Dans la bande **900–1000 nm**, les raies d'absorption de la vapeur d'eau (H₂O) ont des largeurs intrinsèques très petites devant la résolution spectrale habituelle d'un spectrographe astronomique comme Spectractor sur AuxTel.

Il faut cependant distinguer trois contributions physiques à leur largeur :

1. **Élargissement Doppler** : dû à l'agitation thermique des molécules.
2. **Élargissement collisionnel (Lorentz)** : dû aux collisions avec les molécules de l'air, principalement N₂ et O₂.
3. **Élargissement naturel** : dû à la durée de vie finie des états excités, généralement négligeable dans l'atmosphère.

Le profil résultant est un profil de Voigt, convolution d'un profil gaussien et d'un profil lorentzien.

#### **1. Ordres de grandeur numériques**

Prenons une température atmosphérique de 280 K et une longueur d'onde de 950 nm.

##### **Élargissement Doppler**

La largeur à mi-hauteur (FWHM) du profil gaussien vaut :

$\Delta\tilde{\nu}_{D}= 2\frac{\tilde{\nu}_0}{c} \sqrt{\frac{2N_A k_B T\ln 2}{M_{\mathrm{H_2O}}}}.$

On obtient à 950 nm, approximativement :

$\boxed{\Delta\lambda_D \simeq 0.0027\ {\rm nm}}$

C'est la largeur minimale associée à l'agitation thermique des molécules.

##### **Élargissement collisionnel**

Dans la troposphère, c'est généralement l'élargissement dominant.

Le profil lorentzien est caractérisé par :

$\gamma_L(p,T)= \gamma_{\rm air}(p_{\rm ref}) \frac{p}{p_{\rm ref}} \left(\frac{T_{\rm ref}}{T}\right)^n$

où $\gamma_L$ est la largeur à mi-hauteur (HWHM).

Les coefficients d'élargissement air des raies H₂O sont typiquement de l'ordre de 0,05 à 0,1 cm$^{-1}$/atm.

À 950 nm, cela correspond à une largeur FWHM :

$\boxed{\Delta\lambda_L \simeq 0.009-0.018\ {\rm nm}}$

à pression atmosphérique proche de 1 atm.

Au Cerro Pachón, où AuxTel est installé, la pression atmosphérique est plus faible : la contribution collisionnelle est donc réduite.

Ces ordres de grandeur sont cohérents avec les paramètres spectroscopiques HITRAN, qui tabulent les coefficients d'élargissement et leur dépendance en température.

Documentation: Units and definitions+1

## **2. Ce que voit réellement AuxTel**

Il faut distinguer la largeur intrinsèque d'une raie et sa largeur observée.

Pour une observation depuis le sol :

- Les couches basses de l'atmosphère contribuent avec des raies fortement élargies par pression.
- Les couches hautes contribuent avec des raies plus étroites.
- Le spectre mesuré intègre toutes ces contributions le long de la ligne de visée.

Le profil résultant n'est donc pas rigoureusement un Voigt unique : c'est une superposition de profils de Voigt correspondant à différentes pressions et températures.

## **3. Conséquence pour la mesure du PWV**

C'est un point intéressant pour ton problème d'information de Fisher.

À titre indicatif :

|Grandeur|Largeur à 950 nm|
|---|---|
|Doppler FWHM|0,0027 nm|
|Lorentz FWHM à 1 atm|0,009–0,018 nm|
|Résolution de 1 nm|1 nm|

La résolution instrumentale peut donc être très supérieure à la largeur intrinsèque des raies.
Cela signifie que plusieurs raies moléculaires peuvent être mélangées dans un même élément de résolution spectrale.

**Mais attention :** cela ne signifie pas que l'information sur le PWV est perdue. Elle est encodée dans la variation de la transmission spectrale intégrée :

$T_b(u)= \frac{\int R_b(\lambda) \exp[-u\,k(\lambda)]\,d\lambda} {\int R_b(\lambda)\,d\lambda}.$

C'est précisément cette intégration qui peut créer une limite fondamentale sur la précision de la mesure du PWV.

Pour aller plus loin, je pense qu'il serait particulièrement intéressant de comparer, à l'aide de HITRAN :

1. Le spectre H₂O à très haute résolution (par exemple 0,001 nm).
2. Ce même spectre convolué par la résolution spectrale de Spectractor.    
3. L'information de Fisher sur le PWV dans les deux cas.

On pourrait ainsi quantifier directement la perte d'information due à la résolution spectrale instrumentale.

