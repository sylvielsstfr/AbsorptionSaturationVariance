"""
Saturation exponent ``alpha`` of the attenuation, from simulated transmissions or extinctions.

Model: ``T_eff(u) = exp(-K u**alpha)`` with ``u = airmass x PWV`` (mm), i.e.
``ln(-ln T_eff) = ln K + alpha ln u``. ``alpha = 1`` is the Beer-Lambert law (no saturation).

The same least-squares fit is used for the AuxTel windows (``notebooks/04_calculate_averagevariance``)
and for the LSST bands (``notebooks/06_simul_withLSST``), so that the two exponents can be compared.
"""

import numpy as np

__all__ = ["MAG_TO_LNT", "fit_power_law", "alpha_from_extinction", "alpha_for_bands"]

# -ln T = (ln 10 / 2.5) * (-2.5 log10 T) = 0.9210 * dm  (dm: extinction in magnitudes)
MAG_TO_LNT = np.log(10.0) / 2.5


def fit_power_law(t_eff, u, u_min, u_max):
    """
    Least-squares fit of ``ln(-ln T_eff) = ln K + alpha ln u`` for ``u_min <= u <= u_max`` (``u > 0``).

    Same formula as ``fit_power_law`` of ``03_PWVAbsorptionExponent.ipynb``; the points are not weighted.

    Parameters
    ----------
    t_eff : array, shape (..., n_u)
        Effective transmission (between 0 and 1, excluded) at each ``u``.
    u : array, shape (n_u,)
        Columns ``u = airmass x PWV`` (mm).
    u_min, u_max : float
        Range of ``u`` used in the fit.

    Returns
    -------
    alpha, K, rms : arrays, shape (...)
        Exponent, coefficient and rms of the residual of ``ln(-ln T_eff)``. NaN if ``T_eff`` is not
        in (0, 1) for one of the points of the window.
    """
    t_eff = np.asarray(t_eff, dtype=float)
    u = np.asarray(u, dtype=float)
    sel = (u >= u_min) & (u <= u_max) & (u > 0)
    if sel.sum() < 2:
        raise ValueError(f"fewer than 2 points with {u_min} <= u <= {u_max}")
    x = np.log(u[sel])
    with np.errstate(divide="ignore", invalid="ignore"):
        yy = np.log(-np.log(t_eff[..., sel]))
    yy = np.where(np.isfinite(yy), yy, np.nan)  # a NaN propagates to the fit of its window
    xm = x.mean()
    ym = yy.mean(axis=-1)
    alpha = ((yy - ym[..., None]) * (x - xm)).sum(axis=-1) / ((x - xm) ** 2).sum()
    ln_k = ym - alpha * xm
    resid = yy - (ln_k[..., None] + alpha[..., None] * x)
    rms = np.sqrt((resid**2).mean(axis=-1))
    return alpha, np.exp(ln_k), rms


def alpha_from_extinction(u, dmag, u_min, u_max):
    """
    Exponent ``alpha`` of an extinction ``dmag = -2.5 log10(T_eff)`` (mag) measured versus ``u``.

    ``dmag`` must be relative to the same instrument and airmass without water vapour (PWV = 0 mm),
    so that it contains the water absorption only.

    Returns
    -------
    alpha, K, rms : float
        ``K`` is the coefficient of ``-ln T_eff = K u**alpha`` (u in mm).
    """
    u = np.asarray(u, dtype=float)
    dmag = np.asarray(dmag, dtype=float)
    t_eff = np.exp(-MAG_TO_LNT * dmag)
    alpha, k, rms = fit_power_law(t_eff, u, u_min, u_max)
    return float(alpha), float(k), float(rms)


def alpha_for_bands(df, bands, u_range, min_mmag=1.0, column="d_adu_0{band}_mag", u_column="amxpwv"):
    """
    Exponent ``alpha`` of several bands from the table written by ``01_ComputeMagAttenuationPWV_LSSTfilters``.

    Parameters
    ----------
    df : pandas.DataFrame
        Table with the column ``u_column`` and one column ``column.format(band=...)`` per band.
    bands : iterable of str
        Band names, e.g. ``"ugrizy"``.
    u_range : tuple (u_min, u_max)
        Range of ``u`` (mm) of the fit.
    min_mmag : float
        Bands whose largest extinction is below this value (in mmag) have no usable PWV signal
        (``u``, ``g``): their entry is ``None``.
    column : str
        Format string of the extinction column name, with a ``{band}`` placeholder
        (default ``"d_adu_0{band}_mag"``).
    u_column : str
        Name of the column holding ``u = airmass x PWV`` (mm) (default ``"amxpwv"``).

    Returns
    -------
    dict
        ``{band: (alpha, K, rms)}`` or ``{band: None}``.
    """
    out = {}
    u = df[u_column].to_numpy()
    for band in bands:
        dmag = df[column.format(band=band)].to_numpy()
        if np.nanmax(np.abs(dmag)) * 1000.0 < min_mmag:
            out[band] = None
        else:
            out[band] = alpha_from_extinction(u, dmag, *u_range)
    return out
