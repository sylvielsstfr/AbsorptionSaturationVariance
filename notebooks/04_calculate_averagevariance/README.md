# 04 – Average and variance of the absorption coefficient

- author : Sylvie Dagoret-Campagne
- affiliation : IJCLab/IN2P3/CNRS
- creation date : 2026-12-02
- status : helper functions in `src/absorptionsaturationvariance/absorption.py` (with tests); H$_2$O notebooks `01_PWVAbsorptionAverageVariance.ipynb`, `02_PWVBandsAverageVariance.ipynb` (comparison of the 720, 820 and 940 nm bands) and `03_PWVAbsorptionExponent.ipynb` (saturation exponent $\alpha$) and `04_PWVBandsAbsorptionExponent.ipynb` (exponent $\alpha$ of the 720, 820 and 940 nm bands, windows and whole band) written; `05_OzoneAbsorptionAverageVariance.ipynb` (O$_3$ Chappuis band, same study as notebook 01) written, to be run with libRadtran; O$_2$ and the zero-order part to do

This folder contains the study of the **saturation of atmospheric absorption** in the AuxTel spectra and its consequence on the precision of the PWV measurement. The theoretical background is in the working note [`2026-12-01-PWVAbsorption.md`](2026-12-01-PWVAbsorption.md).

## 1. Scientific motivation

### 1.1 Saturation of the integrated transmission

Let $S(\lambda)$ be the weight of the measurement in a wavelength window (instrumental throughput, possibly times the source SED), and $k(\lambda)$ the absorption coefficient of one absorber per unit of column $u$ (PWV for H$_2$O, column in Dobson units for O$_3$, ...). The effective transmission is

$$
T(u)=\frac{\int S(\lambda)\,e^{-u\,k(\lambda)}\,d\lambda}{\int S(\lambda)\,d\lambda}.
$$

When $k(\lambda)$ varies inside the window, $T(u)$ is **not** a pure exponential: line centres become opaque first, then the wings, and the sensitivity to $u$ progressively decreases ("line saturation"). With the transmission-weighted average

$$
\langle k\rangle_u=\frac{\int S\,k\,e^{-uk}\,d\lambda}{\int S\,e^{-uk}\,d\lambda},
\qquad
\mathrm{Var}_u(k)=\langle k^2\rangle_u-\langle k\rangle_u^2 ,
$$

one has

$$
\frac{d\ln T}{du}=-\langle k\rangle_u,\qquad
\frac{d\langle k\rangle_u}{du}=-\mathrm{Var}_u(k),\qquad
\frac{d^2\ln T}{du^2}=\mathrm{Var}_u(k)\ge 0 .
$$

So **$\langle k\rangle_u$ is the sensitivity of $\ln T$ to the column, and $\mathrm{Var}_u(k)$ quantifies how fast this sensitivity is lost**. If $k$ is constant in the window, $\mathrm{Var}_u(k)=0$ and Beer–Lambert is recovered.

### 1.2 Absorbers of interest

| Absorber | Region of interest | Remark |
|---|---|---|
| H$_2$O (PWV) | 900–1000 nm | main target; narrow lines, strong saturation expected |
| O$_3$ | Chappuis band, 450–750 nm (`05_OzoneAbsorptionAverageVariance.ipynb`) | broad and smooth band, small $\mathrm{Var}(k)$ expected; useful as a reference case |
| O$_2$ | to be chosen (e.g. A and B bands) | optional, only if time permits |

### 1.3 Why the window size matters (second step of the study)

For a given SED, the scatter of the AuxTel transmission is believed to be dominated by the uncertainty on the **position of the zero order relative to the first order** in Spectractor. A shift $\delta x_0$ of the zero order changes the wavelength assigned to a pixel, hence the **set of absorption lines falling inside that pixel**, hence the transmission measured in the pixel. This fluctuation then propagates to an error on the PWV estimate.

The wavelength-to-position relation of the disperser (see `../02_auxtelspectro/DrawDispersionHologram.ipynb`) is

$$
x(\lambda)=\frac{D}{a}\,\frac{\lambda}{\sqrt{1-(\lambda/a)^2}},\qquad
\frac{dx}{d\lambda}=\frac{D}{a}\,\frac{1}{\left(1-(\lambda/a)^2\right)^{3/2}},
$$

with $D$ the hologram–CCD distance and $a$ the groove period. For the Holo#4-003 hologram the groove density is 150 lines/mm, i.e. $a=1/(150\ \mathrm{lines/mm})\approx 6.67$ µm (see `../02_auxtelspectro/README.md`). The reference hologram–CCD distance is $D=202.3$ mm (the dispersion notebook uses $D=200$ mm, 1.1 % smaller) and the pixel size is 10 µm. A shift $\delta x_0$ corresponds to $\delta\lambda=\delta x_0/(dx/d\lambda)$, and one pixel spans $\Delta\lambda_{\rm pix}=\Delta x_{\rm pix}/(dx/d\lambda)$, about 0.32 nm around 950 nm ($dx/d\lambda\approx 3.1$ pixel/nm).

The wavelength window over which $\langle k\rangle$ and $\mathrm{Var}(k)$ are computed is therefore the physical quantity that links:

- the pixel bandwidth $\Delta\lambda_{\rm pix}$ and the spectral resolution,
- the scale on which line structure is averaged,
- the scatter of the transmission when the window is shifted by $\delta\lambda$.

To first order, the PWV error induced on one pixel is

$$
\sigma_u \simeq \frac{\sigma_{\ln T}}{\langle k\rangle_u},
$$

where $\sigma_{\ln T}$ is the scatter of $\ln T$ induced by the $\delta x_0$ jitter. This will be derived and tested in a later step; it is not assumed to hold in this README.

## 2. Inputs

1. **Absorption profiles**: simulations in [`../01_example_libradtranpy`](../01_example_libradtranpy) with `libradtranpy` (branch 36, `libsimulateVisible.ProcessSimulation`, `FLAG_RESOL="FINE"`, absorption only, `prof_str='us'`, `altitude='LSST'`). They provide the transmission of the absorbers versus wavelength and airmass. $k(\lambda)$ is derived from them, one absorber at a time (others switched off):

   $$
   k(\lambda)=-\frac{\ln T_{\rm abs}(\lambda;u)}{u}
   $$

   with $u=\text{airmass}\times\text{PWV}$, PWV being the vertical column.

2. **Instrumental weight $S(\lambda)$**: product of the AuxTel "empty" throughput and the first-order transmission of the disperser, computed in [`../03_AuxtelThroughput/02_ThroughputTimesDisperser.ipynb`](../03_AuxtelThroughput/02_ThroughputTimesDisperser.ipynb) (300–1200 nm, 1 nm step, linear interpolation inside the measured range and extrapolation outside). Optionally multiplied by a stellar SED. In notebooks 01 to 03 the weight is $S=R\times$ the photon-counting factor of the assumed source, with $R$ the product above, chosen with the parameter `SED_MODE`: `'fnu_const'` ($F_\nu$ constant, $S=R/\lambda$, default), `'flambda_const'` ($F_\lambda$ constant, $S=R\,\lambda$) or `'none'` ($S=R$).

## 3. Objectives and planned work

1. **Build $k(\lambda)$** for H$_2$O (then O$_3$, optionally O$_2$) from the libRadtran profiles, on the fine libRadtran wavelength grid, and put $S(\lambda)$ on the same grid.
2. **Check the linearity** of $-\ln T_{\rm abs}$ with the column $u$ (a constant $k(\lambda)$ per unit column is assumed; this has to be verified for the chosen libRadtran resolution and absorber). Simulations combine several airmasses and PWV values so that $u$ is sampled over a wide range and different (airmass, PWV) pairs give similar $u$.
3. **Compute $\langle k\rangle$ and $\mathrm{Var}(k)$** in wavelength windows of several widths $\Delta\lambda$ (from the pixel scale up to ~100 nm), scanning the window centre over the region of interest, both for $u=0$ (weight $S$) and as a function of $u$ (weight $S\,e^{-uk}$). Results are written to a notebook-specific `data_*` directory, with figures in `figs_*`.
4. **Quantify saturation**: $\langle k\rangle_u$ and $\mathrm{Var}_u(k)$ versus PWV, and the PWV above which the sensitivity $-d\ln T/du$ drops significantly, for each window size. The relative importance of the spread of $k$ is shown by the ratio $\sqrt{\mathrm{Var}_0(k)}/\langle k\rangle_0$ versus the window centre for several widths (notebooks 01, 02 and 05): the departure from the Beer–Lambert law is $\tfrac12\,(u\langle k\rangle_0)\times(\sqrt{\mathrm{Var}_0(k)}/\langle k\rangle_0)^2$ at second order in $u$.
5. **Second step**: use the dispersion relation above to translate the uncertainty on the zero-order position into a wavelength shift per pixel, estimate the resulting transmission scatter for a given SED, and propagate it to an error on PWV.

## 4. Code organisation

- Reusable functions are in `src/absorptionsaturationvariance/absorption.py` (`column_u`, `absorption_coefficient`, `fit_k_vs_u`, `transmission_weighted_moments`, `scan_windows`), with tests in `tests/absorptionsaturationvariance/test_absorption.py`.
- The fit of the saturation exponent $\alpha$ ($-\ln T_{\rm eff}=K\,u^{\alpha}$) is in `src/absorptionsaturationvariance/exponent.py` (`fit_power_law`, `alpha_from_extinction`, `alpha_for_bands`); the same function is used in notebook 04 and for the LSST bands in `../06_simul_withLSST` (notebooks 01, 06 and 15); it has the same formula as the local `fit_power_law` of notebook 03, so that the exponents are comparable.
- Notebooks only drive the computation and the plots, following the conventions of the other notebooks of the package (`NB_TAG`, `DATA_DIR`, `FIG_DIR`, `savefig`).

## 5. Open points

- Photon-counting convention: the notebooks now include the photon-counting factor through `SED_MODE` (default `'fnu_const'`, i.e. $S=R/\lambda$ for a source with constant $F_\nu$, since $N\propto\int F_\nu R\,d\lambda/\lambda$). The choice of the source SED (and so of the factor) still has to be confirmed against the LSST discussion in the note, and its effect on the results quantified by comparing the three modes.
- Hologram–CCD distance: the dispersion notebook uses 200 mm whereas the reference value is 202.3 mm (a 1.1 % difference on $x$ and $dx/d\lambda$); the value used in a given analysis has to be set explicitly.
- Choice of the O$_2$ regions of interest. The O$_3$ Chappuis band is treated in notebook 05 (window centres over 450–750 nm, ozone column in DU).

## References

- [`2026-12-01-PWVAbsorption.md`](2026-12-01-PWVAbsorption.md): derivation of $\langle k\rangle_u$, $\mathrm{Var}_u(k)$ and discussion.
- H. Abitan et al., correction to the Beer–Lambert–Bouguer law for optical absorption.
- Earlier work: `mySIT-COM2025/notebooks/2025-06-26-AuxtelSpectroscopy/2025-10-14-PhotometricResolution` (`SimpleForwardModelForTransmissionMeasurement.ipynb`).
