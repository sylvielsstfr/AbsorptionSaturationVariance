
> [!question]
>I  am thinking about the figures and the text for my paper on PWV measurements with AuxTel.
> 
> One section should provide the scientific motivation for these measurements and explain the precision requirements. This is particularly important because the paper deals with actual PWV measurements. Our objective is to compare the real measurements with the results obtained using a detailed forward model, which will be presented extensively in the paper. This model is based on AuxTel CCD images of stellar spectra and on PWV inference through a chi-squared fitting procedure.
> 
> There are two telescopes involved in this problem:
> - AuxTel (Auxiliary Telescope) measures PWV through atmospheric transmission spectroscopy, using the spectrum of a star as a reference.
> - LSST (Rubin Observatory) uses the PWV measurements to correct the magnitudes of reference stars used in the photometric calibration of the LSST telescope.
> Since the two telescopes have different instrumental transmission functions, I am considering the following figures.
> 
> For the AuxTel instrumental transmission:
> 1. A plot of (-\ln T_{\mathrm{eff}}(u)) as a function of PWV (u), where (T_{\mathrm{eff}}(u)) is computed over the 900–1000 nm wavelength range. The effective transmission could also be expressed in magnitudes.
> 2. A plot of (-d\ln T_{\mathrm{eff}}(u)/du) as a function of PWV (u), illustrating the sensitivity of AuxTel to PWV variations. This sensitivity could be expressed in mmag/mm.
> For the LSST instrumental transmission:
> 3. A plot of (du/[-d\ln T_{\mathrm{eff}}(u)]) as a function of PWV (u), illustrating the PWV precision required to achieve a given precision in the measured stellar magnitude.
> I should also mention that the weighting function used to calculate (T_{\mathrm{eff}}) will initially be based on a constant (F_\nu) spectrum. However, we could also consider alternative spectral energy distributions, such as (F_\nu \propto 1/\lambda) or (F_\nu \propto \lambda), to investigate the sensitivity to the spectral slope and, consequently, to colour-dependent effects.

Iam thinking about the figures and the text for my paper on PWV measurements with AuxTel.

One section should provide the scientific motivation for these measurements and explain the precision requirements. This is particularly important because the paper deals with actual PWV measurements. Our objective is to compare the real measurements with the results obtained using a detailed forward model, which will be presented extensively in the paper. This model is based on AuxTel CCD images of stellar spectra and on PWV inference through a chi-squared fitting procedure.

There are two telescopes involved in this problem:

- **AuxTel (Auxiliary Telescope)** measures PWV through atmospheric transmission spectroscopy, using the spectrum of a star as a reference.
- **LSST (Rubin Observatory)** uses the PWV measurements to correct the magnitudes of reference stars used in the photometric calibration of the LSST telescope.

Since the two telescopes have different instrumental transmission functions, I am considering the following figures.

**For the AuxTel instrumental transmission:**

1. A plot of $(-\ln T_{\mathrm{eff}}(u))$ as a function of PWV (u), where $T_{\mathrm{eff}}(u)$ is computed over the 900–1000 nm wavelength range. The effective transmission could also be expressed in magnitudes.
2. A plot of $(-d\ln T_{\mathrm{eff}}(u)/du)$ as a function of PWV $u$, illustrating the sensitivity of AuxTel to PWV variations. This sensitivity could be expressed in mmag/mm.

**For the LSST instrumental transmission:**

3. A plot of $du/[-d\ln T_{\mathrm{eff}}(u)]$ as a function of PWV $u$, illustrating the PWV precision required to achieve a given precision in the measured stellar magnitude.


I should also mention that the weighting function used to calculate $T_{\mathrm{eff}}$ will initially be based on a constant $F_\nu$ spectrum. However, we could also consider alternative spectral energy distributions, such as $F_\nu \propto 1/\lambda$ or $F_\nu \propto \lambda$, to investigate the sensitivity to the spectral slope and, consequently, to colour-dependent effects.




---
# **2. Scientific discussion and recommended formalism**

I think your proposed approach is very well motivated. In fact, I would organize this part of the paper around one central question:

**How does a PWV uncertainty translate into a photometric uncertainty, and how does the answer depend on the instrumental transmission function?**

This provides a direct connection between the AuxTel measurement and its scientific application to LSST photometric calibration.

There is an important distinction between the two telescopes:

- AuxTel is the _PWV measurement instrument_. We want to understand how much information its measured spectrum contains about PWV.
    
- LSST is the _photometric application_. We want to know how accurately PWV must be measured to keep the residual photometric calibration error below a specified tolerance.
    

I would therefore retain your three proposed figures, with a slight refinement of the mathematical definitions.

## **2.1. Definition of the effective atmospheric transmission**

Let \(u\) denote the precipitable water vapour, expressed in mm, and let \(k(\lambda)\) denote the monochromatic water-vapour absorption coefficient, expressed in \(\mathrm{mm}^{-1}\).

Using the Beer–Lambert law, the monochromatic atmospheric transmission is

$T(\lambda,u)=\exp[-u k(\lambda)].$

For a given instrument or photometric band \(b\), the effective transmission must be calculated by integrating over wavelength, taking into account the instrumental throughput and the incident stellar spectrum.

Since we are dealing with photon-counting CCD detectors, the appropriate weighting is important.

If  $F_\nu(\lambda)$ is the spectral energy flux density, the number of incident photons per unit wavelength is proportional to

$\frac{F_\nu(\lambda)}{h\lambda}.$

Let $S_b(\lambda)$ denote the total instrumental transmission, including the relevant optical throughput and detector quantum efficiency (and filter transmission, where applicable).

The effective atmospheric transmission is then

$\boxed{ T_{\mathrm{eff},b}(u)= \frac{ \displaystyle\int_{\lambda_{\min}}^{\lambda_{\max}} S_b(\lambda)\, \frac{F_\nu(\lambda)}{\lambda}\, e^{-u k(\lambda)}\,d\lambda }{ \displaystyle\int_{\lambda_{\min}}^{\lambda_{\max}} S_b(\lambda)\, \frac{F_\nu(\lambda)}{\lambda}\,d\lambda } } \tag{1}$

The factor $1/h$ cancels between numerator and denominator.

This is the expression I recommend using throughout the paper.

It has three advantages:

1. It is physically consistent with photon counting by a CCD.
2. It explicitly incorporates the instrumental transmission.
3. It allows us to investigate the dependence on the stellar spectral energy distribution.

For the initial reference calculation, I would use

$F_\nu(\lambda)=F_0,$

corresponding to a constant $F_\nu$.

For the colour-dependence study (optional), I would introduce a dimensionless spectral parametrization:

$\boxed{ F_\nu(\lambda)=F_0 \left(\frac{\lambda}{\lambda_0}\right)^\alpha } \tag{2}$

with, for example,

$\alpha=0,\quad -1,\quad +1.$

$\lambda_0$ could be the weighted mean in the considered wavelength band.

## **2.2. The effective atmospheric extinction in magnitudes**

It is useful to introduce the effective extinction in magnitudes:

$\boxed{ \Delta m_b(u) = -2.5\log_{10}T_{\mathrm{eff},b}(u) } \tag{3}$

or, equivalently,

$\Delta m_b(u) = \frac{2.5}{\ln 10} \left[-\ln T_{\mathrm{eff},b}(u)\right].$

The numerical conversion factor is

$\frac{2.5}{\ln 10}=1.085736.$

Thus, your first proposed quantity,

$-\ln T_{\mathrm{eff}}(u),$

is perfectly appropriate, but I would actually favour plotting the effective extinction in magnitudes:

$\Delta m_b(u).$

This makes the physical interpretation immediately understandable to astronomers and provides a direct connection to photometric calibration.

The two representations contain exactly the same information.

## **2.3. AuxTel: sensitivity of the effective transmission to PWV**

This is, in my opinion, the most interesting theoretical result for motivating the AuxTel measurement.

Starting from Equation (1), we can differentiate the effective transmission with respect to PWV.

We obtain

$\frac{d\ln T_{\mathrm{eff},b}}{du} = -\frac{ \displaystyle\int W_b(\lambda) k(\lambda) e^{-u k(\lambda)}d\lambda }{ \displaystyle\int W_b(\lambda)e^{-u k(\lambda)}d\lambda },$

where, for compactness,

$W_b(\lambda)=S_b(\lambda)\frac{F_\nu(\lambda)}{\lambda}.$

It is useful to introduce the transmission-weighted average of the absorption coefficient:

$\langle k\rangle_{b,u} = \frac{ \displaystyle\int W_b(\lambda) k(\lambda) e^{-u k(\lambda)}d\lambda }{ \displaystyle\int W_b(\lambda)e^{-u k(\lambda)}d\lambda }.$

We therefore have the particularly simple result:

$\boxed{ -\frac{d\ln T_{\mathrm{eff},b}}{du} = \langle k\rangle_{b,u} } \tag{4}$

This quantity has units of $\mathrm{mm}^{-1}$

It represents the instantaneous PWV sensitivity of the effective transmission.

An important physical point is that this is not simply the average monochromatic absorption coefficient weighted by the instrumental response. The weighting itself changes with PWV because the more strongly absorbed wavelengths progressively contribute less to the detected signal.

### **The corresponding sensitivity in magnitudes**

From Equation (3), we obtain

$\boxed{ \frac{d\Delta m_b}{du} = \frac{2.5}{\ln 10} \left\langle k\right\rangle_{b,u} } \tag{5}$

This is the quantity I would use for the second AuxTel figure.

In practical units:

$\boxed{ \mathcal{S}_b(u) = \frac{d\Delta m_b}{du} = 1085.736 \left\langle k\right\rangle_{b,u} \quad [\mathrm{mmag/mm}] } \tag{6}$

where the numerical factor assumes that $k$ is expressed in $\mathrm{mm}^{-1}$.

I would plot this quantity against PWV.

It tells us directly how many millimagnitudes the measured stellar flux changes for a 1 mm change in PWV.

### **An interesting theoretical consequence: saturation**

There is another result that I think deserves mentioning in the paper.
Differentiating Equation (4) once more gives

$\boxed{ \frac{d^2\ln T_{\mathrm{eff},b}}{du^2} = \mathrm{Var}_{b,u}(k) \geq 0 } \tag{7}$

where

$\mathrm{Var}_{b,u}(k) = \langle k^2\rangle_{b,u} - \langle k\rangle_{b,u}^2.$

Consequently,

$\frac{d}{du} \left(-\frac{d\ln T_{\mathrm{eff},b}}{du}\right) = -\mathrm{Var}_{b,u}(k) \leq 0.$

**This means that the sensitivity to PWV decreases as PWV increases.**

The physical interpretation is straightforward:

- At low PWV, a relatively large fraction of the molecular absorption structure contributes to the measured signal.
- As PWV increases, the most strongly absorbed wavelengths become progressively suppressed.
- The remaining transmitted photons are increasingly dominated by wavelengths with weaker absorption.
- Consequently, the incremental effect of adding more water vapour decreases.

This is precisely the saturation effect that is relevant to your AuxTel measurement.

It also provides a theoretical justification for examining the sensitivity as a function of PWV rather than quoting a single sensitivity value.

# **3. LSST: translating PWV precision into photometric precision**

For LSST, the objective is different.

We are not trying to measure PWV directly from the LSST stellar photometry. Instead, we want to use an independent PWV measurement to correct the atmospheric transmission and therefore the measured stellar magnitudes.

The relevant quantity is again the effective transmission, but now calculated using the LSST instrumental throughput:

$T_{\mathrm{eff,LSST},b}(u).$

For a given band \(b\), the corresponding atmospheric extinction is

$\Delta m_{\mathrm{LSST},b}(u) = -2.5\log_{10}T_{\mathrm{eff,LSST},b}(u).$

Suppose that the PWV measurement has an uncertainty $\sigma_u$.

To first order, the resulting uncertainty in the atmospheric magnitude correction is

$\sigma_{m,b} \simeq \left| \frac{d\Delta m_{\mathrm{LSST},b}}{du} \right|\sigma_u.$

Using Equation (5):

$\boxed{ \sigma_{m,b} \simeq \frac{2.5}{\ln 10} \left| \frac{d\ln T_{\mathrm{eff,LSST},b}}{du} \right| \sigma_u } \tag{8}$

This is the central equation connecting PWV measurement precision to LSST photometric precision.

Rearranging:

$\boxed{ \sigma_u \simeq \frac{\ln 10}{2.5} \frac{\sigma_{m,b}} {\left|d\ln T_{\mathrm{eff,LSST},b}/du\right|} } \tag{9}$

This gives the PWV precision required to achieve a specified photometric precision.

### **My recommendation for your third figure**

Your proposed quantity

$\frac{du}{-d\ln T_{\mathrm{eff}}(u)}$

is dimensionally and mathematically meaningful, but I would use a slightly more explicit definition:

$\boxed{ \mathcal{R}_b(u) = \left[ -\frac{d\ln T_{\mathrm{eff,LSST},b}}{du} \right]^{-1} } \tag{10}$

Its units are mm.

It represents the PWV variation corresponding locally to a unit variation in logarithmic transmission.

The actual PWV precision requirement is then

$\boxed{ \sigma_u = \frac{\ln 10}{2.5} \,\sigma_{m,b}\,\mathcal{R}_b(u) } \tag{11}$

where $\sigma_{m,b}$ is expressed in magnitudes.

For example, if the desired photometric precision is 1 mmag, then

$\sigma_u = 9.2103\times10^{-4} \,\mathcal{R}_b(u)$

with $\mathcal{R}_b$ expressed in mm.

This is an especially useful way of presenting the LSST requirement because the reader can directly understand the relationship between the PWV measurement and the photometric error budget.

**One important recommendation:** I would plot the required PWV precision directly, rather than only its inverse sensitivity. For example, choose a reference photometric requirement of 1 mmag and plot

$\sigma_{u,\mathrm{required}}(u)$

for each LSST photometric band.
You could additionally show 5 mmag or another relevant tolerance as a second reference curve.
That would make the scientific motivation considerably more concrete.



# **4. Spectral energy distribution and colour dependence**

I would definitely include the comparison between different spectral slopes. It is scientifically relevant because the effective atmospheric transmission is not an intrinsic property of the atmosphere alone: it also depends on the source spectrum and the instrumental response.

Using Equation (2), we can calculate

$T_{\mathrm{eff},b}(u;\alpha) = \frac{ \int S_b(\lambda) (\lambda/\lambda_0)^\alpha \lambda^{-1}e^{-uk(\lambda)}d\lambda }{ \int S_b(\lambda) (\lambda/\lambda_0)^\alpha \lambda^{-1}d\lambda }.$

I suggest considering three cases:

| Spectral slope | Physical interpretation            |
| -------------- | ---------------------------------- |
| $\alpha=0$     | Constant $F_\nu$                   |
| $\alpha=-1$    | Decreasing $F_\nu$ with wavelength |
| $\alpha=+1$    | Increasing $F_\nu$ with wavelength |

You can then compare the resulting sensitivity:

$\mathcal{S}_b(u;\alpha) = \frac{d\Delta m_b(u;\alpha)}{du}.$

A useful diagnostic is the relative difference with respect to the reference spectrum:

$\boxed{ \delta_{\mathrm{SED}}(u;\alpha) = \Delta m_b(u;\alpha) - \Delta m_b(u;0) } \tag{12}$

This directly quantifies the colour-dependent effect of PWV on photometry.
For LSST, this is particularly interesting because stars used for photometric calibration have different spectral energy distributions. A PWV correction derived assuming one reference SED is not necessarily identical for all stars.

I would therefore present the SED dependence as a secondary study, rather than mixing it into the main precision-requirement figures.


# **5. Proposed figures for the paper**



> [!question]
> Je precise juste que je suis limitee en nombre de figure. Il ne s'agit pas de faire une analyse tres poussee du modele atmospherique ni de la mesure avec LSST basee sur FGCM, ni une etude sur les effets de couleur. Ce qui m'interesse c'est une fourchette sur les incertitudes liees à la couleur.

Cela change effectivement la stratégie. Je pense qu'il faut viser **une seule figure synthétique, éventuellement composée de trois panneaux**, plutôt que quatre figures indépendantes.

L'objectif n'est pas de développer une étude atmosphérique ou photométrique supplémentaire, mais de donner au lecteur les ordres de grandeur nécessaires pour comprendre :

- pourquoi AuxTel peut mesurer le PWV ;
- quelle précision sur le PWV est souhaitable pour LSST ;
- quelle incertitude supplémentaire peut être introduite par le choix du spectre stellaire de référence.
    

Je simplifierais donc nettement l'approche.

## **1. Une figure à trois panneaux**

**Panel (a) — AuxTel: effective atmospheric extinction**

$\Delta m_{\rm AuxTel}(u) =-2.5\log_{10}T_{\rm eff}(u)$

Pour la bande 900–1000 nm.

**Panel (b) — AuxTel: PWV sensitivity**

$\mathcal S_{\rm AuxTel}(u) =\frac{d\Delta m_{\rm AuxTel}}{du}$

En mmag/mm.

**Panel (c) — LSST: required PWV precision**

$\sigma_{u,\rm req}(u) = \frac{\sigma_{m,\rm req}} {\left|d\Delta m_{\rm LSST}/du\right|}$

Pour une précision photométrique de référence, par exemple 1 mmag.

Les deux premiers panneaux caractérisent AuxTel, le troisième donne la motivation scientifique liée à LSST.

## **2. Comment intégrer les incertitudes de couleur ?**

C'est ici que je ferais une distinction importante.

Tu ne souhaites pas étudier les effets de couleur en détail, mais simplement estimer leur amplitude. Je propose donc de calculer les transmissions effectives pour trois spectres :

$F_\nu(\lambda)=F_0 \left(\frac{\lambda}{\lambda_0}\right)^\alpha$

avec :

$\alpha=-1,\quad 0,\quad +1.$

Le cas $\alpha=0$ est la référence.

Pour chaque valeur de PWV, on calcule :

$\Delta m(u,\alpha) = -2.5\log_{10}T_{\rm eff}(u,\alpha).$

Puis on définit l'écart à la référence :

$\boxed{ \delta m_{\rm color}(u,\alpha) = \Delta m(u,\alpha)-\Delta m(u,0) }$

Cela donne directement l'amplitude de l'effet de couleur.

Je recommande de calculer également l'effet sur la sensibilité :

$\delta\mathcal S(u,\alpha) = \mathcal S(u,\alpha)-\mathcal S(u,0).$

Mais je ne pense pas qu'il soit nécessaire de le montrer dans une figure supplémentaire.

### **Une estimation simple de l'incertitude couleur**

Tu peux définir une enveloppe :

$\boxed{ \sigma_{\rm color}(u) = \max_{\alpha=-1,+1} \left|\delta m_{\rm color}(u,\alpha)\right| }$

C'est une borne conservative sur l'effet de la pente spectrale dans la gamme considérée, et non une incertitude statistique.

Si tu souhaites plutôt donner une fourchette symétrique, tu peux présenter :

$\left[ \min_{\alpha=-1,+1}\delta m_{\rm color}, \; \max_{\alpha=-1,+1}\delta m_{\rm color} \right].$

Je préfère cette deuxième présentation si les deux pentes produisent des effets asymétriques.

## **3. Où montrer cette dépendance en couleur ?**

Je ne créerais pas de quatrième panneau.

Je suggère deux possibilités :

- **Option A (ma préférence)** : représenter les trois spectres \(\alpha=-1,0,+1\) par trois courbes dans le panneau (a), et conserver la courbe de référence seule dans les autres panneaux.
- **Option B** : ajouter une petite bande d'incertitude autour de la courbe de référence dans le panneau (a), correspondant à l'enveloppe des deux spectres extrêmes.
    

La deuxième option est plus compacte, mais la première est plus transparente scientifiquement.

## **4. Une précaution importante sur l'interprétation**

Il faut distinguer deux effets :

1. L'effet de couleur sur l'extinction elle-même, \(\delta m_{\rm color}\).
2. L'effet de couleur sur la conversion entre erreur de PWV et erreur photométrique.

Le deuxième est donné par :

$\delta\mathcal S(u,\alpha).$

Pour ton papier, je pense que le premier suffit pour quantifier l'ordre de grandeur de la dépendance au spectre stellaire. Le deuxième peut être mentionné brièvement dans le texte si son amplitude est significative.

Attention également : les spectres $F_\nu\propto\lambda^{\pm 1}$ sont des spectres tests, pas nécessairement représentatifs de toute la population d'étoiles de calibration LSST. Il faudra donc parler de _sensitivity to the assumed stellar SED_ plutôt que d'une dispersion statistique réelle des couleurs stellaires.



# **7. My recommendation for the scientific narrative**

I would structure the motivation section as follows:

1. **Scientific motivation:** PWV is an important source of wavelength-dependent atmospheric extinction and must be accurately characterized for LSST photometric calibration.
2. **Two-instrument approach:** AuxTel provides spectroscopic PWV measurements, while LSST requires sufficiently accurate PWV information to correct stellar photometry.
3. **AuxTel sensitivity:** Quantify the response of the 900–1000 nm effective transmission to PWV, including the saturation effect.
4. **LSST requirements:** Translate the required photometric precision into a maximum acceptable PWV uncertainty.
5. **SED dependence:** Evaluate how stellar colour affects the effective transmission and the associated PWV correction.
6. **Measurement methodology:** Introduce the detailed AuxTel forward model and the chi-squared inference procedure.

The distinction between the theoretical sensitivity and the actual measurement precision should be explicit.

**One final scientific suggestion:** I would consider adding a direct comparison between the AuxTel and LSST sensitivity curves. It could be a particularly compelling result: it would show how the spectral region used by AuxTel to measure PWV translates into the photometric consequences in the LSST bands.

The main message of this section could be summarized by:

_AuxTel spectroscopy provides an independent measurement of atmospheric water vapour, while the LSST instrumental response determines the accuracy with which this measurement must be performed to satisfy photometric calibration requirements._

That gives the paper a clear scientific rationale: the AuxTel measurement is not an end in itself; it is designed to meet a quantitative requirement imposed by LSST cosmological photometry.




### Motivation and photometric requirements

The primary objective of AuxTel PWV measurements is to provide an independent characterization of atmospheric water vapour absorption, with the ultimate goal of supporting accurate atmospheric corrections for Rubin/LSST photometric calibration.

The required PWV measurement precision is therefore determined by the sensitivity of the LSST instrumental response to atmospheric water vapour variations. To illustrate this connection, we calculate the effective atmospheric transmission for both AuxTel, over the 900–1000 nm spectral range used for PWV measurements, and the LSST photometric system.

The effective transmission is computed by integrating the atmospheric transmission over wavelength, weighted by the instrumental throughput and the incident stellar photon spectrum. A constant (F_\nu) spectrum is adopted as the reference spectral energy distribution.

To estimate the potential impact of stellar colour on the results, we additionally consider two alternative spectral slopes, (F_\nu\propto\lambda^{-1}) and (F_\nu\propto\lambda). The resulting differences relative to the reference spectrum provide an estimate of the range of colour-dependent effects, without attempting a detailed characterization of the stellar population.

These calculations provide the motivation for the AuxTel PWV measurements and establish the photometric precision requirements against which the performance of the spectroscopic inference method can be assessed.


---
# Notebooks of this folder

Kernel `conda_py313`. Requirements: libRadtran + `libradtranpy`, `rubinsimphot` (throughputs in `rubin_sim_data`), and `librubinlsstphotometriccorrtuto` (`pip install -e .` from the root of the repository). Each notebook writes its own `data_<NB_TAG>/` and `figs_<NB_TAG>/` folders (PDF + PNG for the figures).

| Notebook | Content | Main outputs |
| --- | --- | --- |
| `01_PlotFineAbsorptionAndThroughputs.ipynb` | Fine-resolution H$_2$O transmission (libRadtran, ~0.1 nm, airmass 1, PWV = 2 and 10 mm) on the left axis; AuxTel throughput (with its uncertainty) and LSST Y throughput on the right axis. | `fine_absorption_and_throughputs` |
| `02_PlotTeffAndSensitivityVsU.ipynb` | $-2.5\log_{10}T_{\rm eff}(u)$ and sensitivity $d\Delta m/du$ (mmag/mm) for AuxTel and LSST Y, for the three SEDs $\alpha=+1,0,-1$; AuxTel throughput uncertainty shown as a band; colour effect $\Delta m(\alpha)-\Delta m(0)$. | twin-axis, stacked and colour-effect figures, `*_curves.csv` |
| `03_PlotCombineFineAbsorptionThruandTeffSensitivity.ipynb` | Combination of the two previous ones: figure 1 (lines + throughputs), figure 2 (extinction, sensitivity and LSST PWV resolution $du/d\Delta m$ in mm/mmag), stacked in two panels or with figure 1 as an inset of figure 2. | `combined_*` figures |

## Conventions (common to the notebooks)

- $u=\mathrm{airmass}\times\mathrm{PWV}$ (mm). The simulations are done at airmass 1, so $u=$ PWV. $T_{\rm eff}$ is computed **directly** from the simulated transmissions $T_{\rm H_2O}(\lambda,u)$ (ratio to the simulation with `pwv=0`, which removes the other absorbers), not from a fit of $k(\lambda)$.
- Weight: $W=S(\lambda)\,F_\nu/\lambda$ with $F_\nu=(\lambda/\lambda_0)^\alpha$ and $\lambda_0=\int\lambda S\,d\lambda/\int S\,d\lambda$, computed per instrument in its own window.
- Extinction $\Delta m=\frac{2.5}{\ln 10}[-\ln T_{\rm eff}]$; sensitivity $d\Delta m/du$ obtained by differentiating a monotone (PCHIP) interpolation of $\ln T_{\rm eff}(u)$, with $T_{\rm eff}(0)=1$.
- Instruments: AuxTel = telescope $\times$ hologram order 1 from Spectractor (`../03_AuxtelThroughput/data_04_ThroughputTimesDisperser_Spectractor/`); LSST Y = `hardware_y.dat` (no atmosphere).
- Integration windows: **notebook 02** uses 900-1000 nm (AuxTel) and 880-1100 nm (LSST Y); **notebook 03** uses 880-1000 nm (AuxTel, also the shaded band of figure 1) and 900-1100 nm (LSST Y), with libRadtran simulated on 850-1100 nm. The windows are parameters at the top of each notebook; the results of 02 and 03 are therefore not strictly identical.
- AuxTel throughput uncertainty: in 02 it is propagated by recomputing everything with $S\pm\delta S$ (coherent shift, conservative) and shown as a band. In figure 2 of 03 the band around the curves is the envelope over the SED slopes $\alpha=\pm1$ instead.
- Required PWV precision for LSST: $\sigma_u=\sigma_m\,[\mathrm{mmag}]\times du/d\Delta m\,[\mathrm{mm/mmag}]$ (the third axis of figure 2 of 03).

## Caches

The libRadtran simulations are slow and are cached as `.npz` in the `data_*` folders (about 3 runs for 01, 27 for 02, and 3 + 27 for 03). A cache is reused if the PWV grid is unchanged; set `REDO_SIM = True` after changing `AIRMASS`, `PWV_PLOT`, `PWVS` or the wavelength range. Changing `NB_TAG` creates new folders and therefore triggers the simulations again.

