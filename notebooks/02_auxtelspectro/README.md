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

