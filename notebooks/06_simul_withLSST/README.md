# README.md

- author : Sylvie Dagoret-Campagne
- affiliation : IJCLab/IN2P3/CNRS
- creation date 2024/12/05

## origin

imported from my package : [RubinLSSTPhotometricCorrTuto](https://github.com/sylvielsstfr/RubinLSSTPhotometricCorrTuto/tree/main/notebooks/10_resolution)

## notebooks 




### Attenuation in band for  SED-flat extinction
- ComputeMagAttenuationOZ_LSSTfilters.ipynb
- ComputeMagAttenuationPWV_LSSTfilters.ipynb


### imported from getObsAtmo:

Compare extinction at different wavelengths with extinction in bands

- plot_transmvso2xairmass.ipynb
- plot_transmvsozxairmass_chapuis.ipynb
- plot_transmvsozxairmass_huggins.ipynb
- plot_transmvspwvxairmass.ipynb
- plot_transmvsrayleighxairmass.ipynb
- plot_transmvsrayleighxairmass_pyextinction.ipynb


### Evaluate resolution in band for  SED-flat extinction
- ComputeMagResolutionOzone_LSSTfilters.ipynb
- ComputeMagResolutionPWV_LSSTfilters.ipynb


### Saturation exponent alpha of the PWV attenuation (comparison with AuxTel)

`-ln T_eff = K u^alpha`, `u = airmass x PWV`, fit of `ln(-ln T_eff)` versus `ln u` over 1 <= u <= 10 mm, the same range and the same function (`absorptionsaturationvariance.exponent`) as for AuxTel in `../04_calculate_averagevariance/03_PWVAbsorptionExponent.ipynb`.

- 01_ComputeMagAttenuationPWV_LSSTfilters.ipynb: alpha of each band (r, i, z, y) in the legends of the plots versus airmass x PWV, table saved in `data_01_.../*_alpha_pwv_lsstbands.csv`
- 06_plot_transmvspwvxairmass.ipynb: alpha of the bands i, z, y in the legends of the comparison plots
- 15_CompareAlphaAuxtelLSST.ipynb: table alpha(LSST Y) versus alpha(AuxTel windows around 950-1050 nm), sensitivity to the centre of the window and to the fit range

