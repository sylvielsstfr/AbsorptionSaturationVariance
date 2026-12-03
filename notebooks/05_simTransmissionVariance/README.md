# 05_simTransmissionVariance

Dispersion of the AuxTel pixel flux caused by the limited accuracy of the wavelength calibration, and the resulting sensitivity on PWV.

- Author: Sylvie Dagoret-Campagne (IJCLab/IN2P3/CNRS)
- Creation date: 2026-12-03
- Kernel: `conda_py313`

## Content

| Notebook | Purpose |
|---|---|
| `01_simTransmissionVariance_sigmapixel.ipynb` | Dispersion of the pixel magnitude versus wavelength for several calibration accuracies `sigma_pix`, and dispersion of the PWV deduced from the spectrum |

## Context (previous steps of the project)

- `../01_example_libradtranpy/03_SimuRT_PWV_Bands.ipynb`: libRadtran transmission of the air versus PWV, band by band.
- `../02_auxtelspectro/DrawDispersionHologram.ipynb`: dispersion of the hologram; about 3 pixels/nm near 900 nm, i.e. about 0.3 nm per pixel, each pixel containing several absorption lines.
- `../03_AuxtelThroughput/02_ThroughputTimesDisperser.ipynb`: instrumental throughput (telescope x hologram). Used here only as a weight inside the pixel (optional).
- `../04_calculate_averagevariance/01_PWVAbsorptionAverageVariance.ipynb`: mean and variance of the absorption coefficient.

## Problem

The source has a constant F_nu, so the structure of the measured spectrum comes from the atmospheric transmission only. The flux is measured in pixels of about 0.3 nm. The wavelength calibration is known only up to `sigma_pix` (0.05 to 1 pixel, depending on the number of stellar absorption lines used for the calibration). The measured spectrum is therefore a histogram whose bin edges are known only up to `sigma_pix`. From one measurement to the next, the set of lines falling in a given pixel changes, which gives a dispersion of the flux in each pixel. This dispersion is converted into a dispersion on the PWV that is fitted from the spectrum.

## Model

1. True transmission: fine-resolution libRadtran, H2O alone (ratio of the simulation with water vapour to the one with `pwv=0`), airmass 1, PWV = 1, 5, 15 mm.
2. Pixel value: weighted mean of the transmission over a window of width `PIXEL_NM` (1/3 nm), centred on the nominal wavelength of the pixel, with weight W = S(lambda) / lambda (constant F_nu).
3. Calibration error: rigid shift of the pixel grid, drawn from a Gaussian of rms `sigma_pix` x `PIXEL_NM` (`sigma_pix` = 1, 0.5, 0.1, 0.05 pixel), Monte Carlo with common random numbers for all the cases (`N_MC` = 2000 by default).
4. Dispersion in magnitude: rms over the realisations of m(shift) - m(0), with m = -2.5 log10(pixel value), for each nominal pixel wavelength.
5. Sensitivity on PWV:
   - g = dm/dPWV for each pixel (central difference with PWV x (1 +/- `REL_STEP`));
   - single pixel: sigma_PWV = sigma_m / g;
   - band fit: linearised weighted least squares on the magnitudes, perfect model, true PWV = simulated PWV, for the bands 720 nm, 820 nm, 900-1100 nm and 690-1100 nm;
   - two estimates of the dispersion of the fitted PWV: *global shift* (Monte Carlo, physical case with correlated pixels) and *independent pixels* (analytic, optimistic case).

## Main parameters (cell "Parameters")

| Name | Default | Meaning |
|---|---|---|
| `TARGET_PWVS` | 1, 5, 15 mm | PWV values studied |
| `AIRMASS` | 1.0 | airmass |
| `SIGMA_PIX` | 1, 0.5, 0.1, 0.05 | rms of the calibration error (pixels) |
| `PIXEL_NM` | 1/3 | pixel width in nm, taken constant |
| `LSF_FWHM_NM` | 0 | optional Gaussian line-spread function (FWHM, nm); 0 = pure pixel integration |
| `H2O_ONLY` | True | H2O transmission alone, or total absorption |
| `FIT_BANDS` | 4 bands | bands used for the PWV fit; the last one is the main band |
| `T_MIN_FIT` | 0.01 | pixels with a lower nominal transmission are excluded from the fit |
| `FIT_WEIGHTING` | `inv_var` | weights of the fit: inverse variance per pixel, or unit |
| `N_MC` | 2000 | number of Monte Carlo realisations |
| `REDO_SIM` | False | recompute the libRadtran simulations instead of reading the cache |

## Outputs

Written next to the notebook, in `data_01_simTransmissionVariance_sigmapixel/` and `figs_01_simTransmissionVariance_sigmapixel/` (figures saved as PDF and PNG):

- `..._simulations.npz`: cached libRadtran simulations (delete or set `REDO_SIM = True` if `TARGET_PWVS`, `REL_STEP` or `AIRMASS` change);
- `..._sigma_pwv_table.csv`: table with, for each `sigma_pix`, PWV and band, the rms magnitude dispersion, the median sensitivity, sigma_PWV (mm and %, global shift, robust version, bias) and sigma_PWV for independent pixels;
- `..._results.npz`: all the arrays (nominal pixel spectrum, g, sigma_m, sigma_PWV per pixel and per band);
- figures: sigma(m) in mmag versus wavelength (overview 690-1100 nm and zoom 900-1000 nm, same vertical scale in all the panels), single-pixel sigma(PWV)/PWV and sigma(PWV) in mm versus wavelength, sigma(PWV) of the band fit (relative and in mm) versus `sigma_pix`, distribution of the fitted PWV.

## Requirements

- [libRadtran](https://www.libradtran.org/doku.php?id=start) and the [libradtranpy](https://github.com/LSSTDESC/libradtranpy/tree/36-fine-grained-simulation-for-transmission-variance-study) wrapper (branch 36), with `LIBRADTRANDIR` defined;
- `numpy`, `scipy`, `pandas`, `matplotlib`;
- optional: the output file of `../03_AuxtelThroughput/02_ThroughputTimesDisperser.ipynb` (run it first to use the instrumental weight; otherwise the weight is 1/lambda).

## Limitations

- The native step of the libRadtran output must be well below the smallest shift (0.05 pixel is about 0.017 nm). The notebook prints this comparison and warns if it is not satisfied; the results for the smallest `sigma_pix` are then limited by the simulation resolution.
- The pixel is a pure integral of the transmission. The real line-spread function, wider than a pixel, would reduce all the dispersions (use `LSF_FWHM_NM`).
- The calibration error is a rigid shift. A change of dispersion (stretch) is not included.
- The PWV fit is linearised and has no photon noise: the numbers are the contribution of the wavelength calibration alone, to be added in quadrature to the statistical error. A warning is printed if sigma_PWV / PWV exceeds 30 %.
- The pixel width is constant over the wavelength range.
