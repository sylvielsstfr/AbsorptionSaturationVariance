# README.md

## **Technical Specifications of AuxTel, the Hologram, CCD and Filters**

### **1. Instrumental characteristics**

| Component                        | Parameter                                  | Value / Description                                                        |
| -------------------------------- | ------------------------------------------ | -------------------------------------------------------------------------- |
| **AuxTel**                       | Telescope type                             | Vera C. Rubin Observatory Auxiliary Telescope                              |
|                                  | Primary mirror diameter                    | 1.2 m                                                                      |
|                                  | Focal ratio                                | f/18                                                                       |
|                                  | Plate scale at focal plane                 | 105 µm/arcsec                                                              |
|                                  | Main purpose                               | Imaging and slitless spectrophotometry                                     |
|                                  | Spectral wavelength range                  | 345–1050 nm                                                                |
| **Hologram**                     | Installed hologram                         | Holo#4-003                                                                 |
|                                  | Type                                       | Thin transmission phase hologram                                           |
|                                  | Substrate material                         | BK7 optical glass                                                          |
|                                  | Emulsion thickness                         | 5 µm                                                                       |
|                                  | Photosensitive material                    | Silver-halide emulsion, 4 nm grains                                        |
|                                  | Recording wavelength                       | 639 nm                                                                     |
|                                  | Effective groove density                   | ≈ 150 lines/mm                                                             |
|                                  | Groove period                              | ≈ 6.67 µm                                                                  |
|                                  | Maximum refractive index modulation        | ≈ 0.1                                                                      |
|                                  | Fitted optical path modulation             | 550 nm at 639 nm                                                           |
|                                  | Maximum first-order diffraction efficiency | ≈ 32%                                                                      |
|                                  | Theoretical maximum efficiency             | 33.9%                                                                      |
|                                  | Anti-reflection coating                    | Reflectance below 1.8% per surface between 370 and 1050 nm                 |
|                                  | Installation tilt                          | ≈ 1°                                                                       |
|                                  | Reference hologram-to-CCD distance         | 202.3 mm                                                                   |
|                                  | Spectral resolution                        | Better than 1 nm at 577 nm                                                 |
|                                  | Operating wavelength range                 | 345–1050 nm                                                                |
| **CCD (characterization bench)** | Technology                                 | Fully depleted STA/ITL CCD                                                 |
|                                  | Substrate material                         | High-resistivity silicon                                                   |
|                                  | Silicon thickness                          | 100 µm                                                                     |
|                                  | Detector dimensions                        | 4096 × 4004 pixels                                                         |
|                                  | Pixel size                                 | 10 × 10 µm²                                                                |
|                                  | Number of segments                         | 16                                                                         |
|                                  | Segment dimensions                         | 512 × 2002 pixels                                                          |
|                                  | Operating temperature                      | −100.00 ± 0.01 °C                                                          |
|                                  | Dewar pressure                             | Below 7 × 10⁻⁷ mbar                                                        |
|                                  | Readout electronics                        | LSST electronic readout chain                                              |
| **Filters**                      | BG40                                       | Red-blocking filter, used to separate diffraction orders                   |
|                                  | SDSS g                                     | Narrower filter, used in particular to isolate the third diffraction order |
|                                  | General purpose                            | Separation of spectral orders and measurement of transmission ratios       |

### **2. Important remarks**

**CCD:** The STA/ITL CCD specifications above refer to the detector used on the optical characterization bench. They should not be confused with the detector installed on AuxTel.

**Hologram:** Three parameters are particularly important for spectrophotometric calibration:

- Groove density (≈ 150 lines/mm), which determines the spectral dispersion.
- Emulsion thickness (5 µm) and refractive index modulation (≈ 0.1), which determine diffraction efficiency.
- First-order diffraction efficiency (up to 32%), close to the theoretical maximum.

**Filters:** BG40 and SDSS g are explicitly documented in the article for measurements of diffraction-order transmission ratios. This is not intended to be a complete inventory of the operational AuxTel filter wheel.

*Source: S. Dagoret-Campagne et al., A transmission hologram for slitless spectrophotometry on a convergent telescope beam. 2. Optimization and characterization.*&#x20;

HoloSpec2-10mai26.pdf

### **3. `01_DispersionHologram_simple.ipynb`**

This notebook draws the dispersion relation of the first diffraction order of the hologram: the position x(λ) of the first-order spectrum on the CCD with respect to the zero order, and the dispersion rate dx/dλ, in mm and in pixels.

**Model.** Grating equation for the first order, at normal incidence, with the hologram plane parallel to the CCD plane:

- sin θ = λ / a
- x(λ) = D · tan θ = (D / a) · λ / √(1 − (λ/a)²)
- dx/dλ = (D / a) / (1 − (λ/a)²)^(3/2)

with a the groove period (inverse of the groove density) and D the hologram-to-CCD distance.

**What it does.**

1. Defines conversion constants, the telescope (focal length 21.6 m and diameter 1.2 m, hence f/18), the CCD (10 µm pixels, 4096 pixels along one side) and the diffraction-limited FWHM (wavelength × f-number).
2. Defines `Dispersion(wl, a, D)` (position x) and `Dispersion_Rate(wl, a, D)` (dx/dλ); all arguments are in microns.
3. Plots x(λ) and dx/dλ over 300–1000 nm, in mm and in pixels, for a = 1/(150 lines/mm) = 6.67 µm and D = 200 mm. A third figure compares the hologram with a Ronchi 150 grating; both use 150 lines/mm, so the two curves are identical.
4. Section 4 compares the values used in the code with the table of this README (see below).

The figures are saved as PDF and PNG in `figs_01_HologramDispersion_Simple/`.

**Not modelled:** the installation tilt of the hologram (about 1°), optical aberrations and the full PSF.

#### Compatibility of the code with the table

| Quantity | README | Code | Status |
| --- | --- | --- | --- |
| Focal ratio | f/18 | 21.6 m / 1.2 m = 18 | compatible |
| Plate scale | 105 µm/arcsec | 104.7 µm/arcsec | compatible (0.3 %) |
| Groove density / period | ≈ 150 lines/mm, ≈ 6.67 µm | a = 1/150 mm = 6.67 µm | compatible |
| Hologram-to-CCD distance | 202.3 mm (reference) | 200 mm | 1.1 % lower; scales x and dx/dλ by the same factor |
| Pixel size | 10 µm | 10 µm | compatible |
| CCD dimensions | 4096 × 4004 pixels | 4096 pixels along one side (not used further) | compatible |
| Wavelength range | 345–1050 nm | plots drawn over 300–1000 nm | plots do not cover 1000–1050 nm; the check of section 4 uses 345–1050 nm |
| Installation tilt | ≈ 1° | not modelled | neglected |
| Spectral resolution | better than 1 nm at 577 nm | diffraction-limited FWHM ≈ 0.34 nm, pixel ≈ 0.33 nm | compatible (sampling of about 3 pixels per nm) |

Orders of magnitude given by the formulas (a = 6.67 µm, D = 202.3 mm): the first order spans about 1050 pixels (345 nm) to 3230 pixels (1050 nm) from the zero order, so the zero order must lie within the first 870 pixels or so of a 4096-pixel side for the whole range to be recorded. Around 950 nm, dx/dλ ≈ 3.1 pixel/nm, i.e. about 0.32 nm per pixel. These numbers are computed by hand from the formulas; the notebook prints them in section 4.

### **4. `02_DispersionHologram_Spectractor.ipynb`**

This notebook computes the dispersion relation of the first order of the hologram with the calibration model of [Spectractor](https://github.com/LSSTDESC/Spectractor), without rebinning (`REBIN = 1`, native 10 µm pixels).

**What it does.**

1. Loads the AuxTel configuration file and the `holo4_003` hologram of a local clone of Spectractor, and checks that the pixel size seen by Spectractor is the native one.
2. Computes the wavelength λ as a function of the distance ΔX (in pixels) from the zero order, and the local dispersion dλ/dX, for one value per pixel between 0 and 4000.
3. Checks the consistency of the inverse relation (pixel → wavelength → pixel).
4. Saves the results for notebook 03.

**Outputs.** Figures (PDF and PNG) in `figs_02_HologramDispersion_Spectractor/`; in `data_02_HologramDispersion_Spectractor/`, the table λ(ΔX), dλ/dX (CSV) and the parameters used (JSON: distance D, groove density N(x0) and orientation θ(x0) at the zero order, x0, pixel size, rebinning).

**Caveat.** The position x0 of the zero order is a placeholder (`[2048, 0]`) to be replaced by a value measured on an AuxTel image: the Spectractor calibration depends on it.

### **5. `03_compareDispersionRelation.ipynb`**

This notebook compares the analytical model of notebook 01 with the Spectractor calibration of notebook 02, without rebinning. It only reads the files written by notebook 02 (Spectractor is not needed), so notebook 02 must be run first.

**What it does.**

1. Reads the Spectractor table and parameters, and stops if notebook 02 was not run with `REBIN = 1`.
2. Inverts λ(ΔX) by interpolation to get x(λ) and dx/dλ (in pixel and pixel/nm) on a 1 nm grid over 345-1050 nm.
3. Evaluates the analytical model of notebook 01 for three sets of parameters: the values of notebook 01 (D = 200 mm, 150 lines/mm), then the Spectractor distance D, then the Spectractor distance D and groove density N(x0).
4. Plots x(λ) and dx/dλ with the residuals (model - Spectractor), prints a summary table and the maximum differences.

**Outputs.** Figures (PDF and PNG) in `figs_03_CompareDispersionRelation/`; the full comparison table (CSV) in `data_03_CompareDispersionRelation/`.


