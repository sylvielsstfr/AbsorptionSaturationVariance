"""Average and variance of an absorption coefficient, and saturation of the absorption.

For an absorber of column ``u`` (``u = airmass * PWV`` for water vapour) with absorption
coefficient ``k(wl)`` per unit column, and a measurement weight ``S(wl)`` (instrumental
throughput, possibly times a source SED), the effective transmission is::

    T(u) = int S exp(-u k) dwl / int S dwl

The transmission-weighted average and variance of ``k`` are::

    <k>_u   = int S k exp(-u k) dwl / int S exp(-u k) dwl
    Var_u(k) = int S (k - <k>_u)**2 exp(-u k) dwl / int S exp(-u k) dwl

They satisfy ``d ln T / du = -<k>_u`` and ``d <k>_u / du = -Var_u(k)``, hence
``d2 ln T / du2 = Var_u(k) >= 0``: the sensitivity of ``ln T`` to the column decreases
with ``u`` as soon as ``k`` varies inside the window.

Approximations (to be kept in mind when using the results):

- all integrals are evaluated with the trapezoidal rule on the wavelength grid given by
  the caller, which must resolve the absorption lines;
- ``k`` estimated from a simulated transmission is a lower limit wherever the transmission
  underflows (see :func:`absorption_coefficient`);
- ``k`` is assumed independent of ``u``. This is not guaranteed for every radiative-transfer
  resolution or absorber, and should be checked with :func:`fit_k_vs_u`.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray

__all__ = [
    "WindowScan",
    "absorption_coefficient",
    "column_u",
    "fit_k_vs_u",
    "scan_windows",
    "transmission_weighted_moments",
]

# np.trapezoid exists from numpy 2.0, np.trapz is its name before
try:
    from numpy import trapezoid as _np_trapezoid
except ImportError:  # numpy < 2.0
    from numpy import trapz as _np_trapezoid  # type: ignore[attr-defined,no-redef]  # noqa: NPY201


def _trapezoid(y: NDArray, x: NDArray | None = None, axis: int = -1) -> NDArray:
    """Trapezoidal integral, always returned as an ndarray (0-d for a full reduction)."""
    return np.asarray(_np_trapezoid(y, x, axis=axis))


def column_u(airmass: ArrayLike, pwv: ArrayLike) -> NDArray:
    """Return the slant column ``u = airmass * PWV``.

    Parameters
    ----------
    airmass : array_like
        Airmass (dimensionless).
    pwv : array_like
        Vertical column (e.g. precipitable water vapour in mm). Broadcast against ``airmass``.

    Returns
    -------
    ndarray
        Product ``airmass * pwv``.

    Examples
    --------
    >>> float(column_u(1.5, 4.0))
    6.0
    """
    return np.asarray(airmass, dtype=float) * np.asarray(pwv, dtype=float)


def absorption_coefficient(transmission: ArrayLike, u: float, tmin: float = 1e-300) -> NDArray:
    """Absorption coefficient per unit column from one absorption-only transmission.

    Computes ``k = -ln(T) / u``. Transmissions below ``tmin`` are clipped to ``tmin``, so
    ``k`` is a lower limit where the transmission underflows to zero.

    Parameters
    ----------
    transmission : array_like
        Transmission of one absorber alone (all other absorbers switched off), in [0, 1].
    u : float
        Column of the absorber used in the simulation (``airmass * PWV``), strictly positive.
    tmin : float, optional
        Floor applied to the transmission before taking the logarithm.

    Returns
    -------
    ndarray
        Absorption coefficient per unit column, same shape as ``transmission``.

    Raises
    ------
    ValueError
        If ``u`` is not strictly positive.

    Examples
    --------
    >>> import numpy as np
    >>> k = absorption_coefficient(np.exp(-2.0 * np.array([0.5, 1.0])), u=2.0)
    >>> k.round(6).tolist()
    [0.5, 1.0]
    """
    if not u > 0:
        raise ValueError(f"u must be strictly positive, got {u}")
    trans = np.clip(np.asarray(transmission, dtype=float), tmin, None)
    return -np.log(trans) / u


def fit_k_vs_u(u: ArrayLike, transmission: ArrayLike, tmin: float = 1e-300) -> tuple[NDArray, NDArray]:
    """Fit ``-ln T = k u`` (through the origin) at each wavelength and return the residuals.

    This tests whether ``k`` is independent of ``u``. Simulations should combine several
    values of the airmass and of the PWV so that ``u = airmass * PWV`` is sampled over a
    wide range, with several (airmass, PWV) pairs sharing similar ``u``.

    Parameters
    ----------
    u : array_like, shape (n_u,)
        Slant columns of the simulations, strictly positive.
    transmission : array_like, shape (n_u, n_wl)
        Absorption-only transmission of each simulation.
    tmin : float, optional
        Floor applied to the transmission before taking the logarithm.

    Returns
    -------
    k_fit : ndarray, shape (n_wl,)
        Least-squares slope of ``-ln T`` versus ``u`` at each wavelength.
    residuals : ndarray, shape (n_u, n_wl)
        ``-ln T - k_fit * u``. Residuals compatible with zero mean that ``k`` does not depend
        on ``u``. Note that the least-squares fit is dominated by the largest ``u``.

    Raises
    ------
    ValueError
        If the shapes are inconsistent or some ``u`` is not strictly positive.

    Examples
    --------
    >>> import numpy as np
    >>> u = np.array([1.0, 2.0, 4.0])
    >>> trans = np.exp(-u[:, None] * np.array([0.5, 2.0])[None, :])
    >>> k_fit, res = fit_k_vs_u(u, trans)
    >>> k_fit.round(6).tolist()
    [0.5, 2.0]
    >>> bool(np.abs(res).max() < 1e-12)
    True
    """
    u = np.asarray(u, dtype=float)
    trans = np.asarray(transmission, dtype=float)
    if u.ndim != 1 or trans.ndim != 2 or trans.shape[0] != u.size:
        raise ValueError("u must have shape (n_u,) and transmission shape (n_u, n_wl)")
    if np.any(u <= 0):
        raise ValueError("all values of u must be strictly positive")
    y = -np.log(np.clip(trans, tmin, None))
    k_fit = (u @ y) / (u @ u)
    residuals = y - u[:, None] * k_fit[None, :]
    return k_fit, residuals


def _check_grid(wl: NDArray, k: NDArray, weight: NDArray) -> None:
    if wl.ndim != 1 or k.shape != wl.shape or weight.shape != wl.shape:
        raise ValueError("wl, k and weight must be 1D arrays of the same length")
    if wl.size < 2 or np.any(np.diff(wl) <= 0):
        raise ValueError("wl must contain at least two points and be strictly increasing")


def transmission_weighted_moments(
    wl: ArrayLike,
    k: ArrayLike,
    weight: ArrayLike,
    u: ArrayLike = 0.0,
) -> tuple[NDArray, NDArray, NDArray]:
    """Average and variance of ``k`` weighted by ``S exp(-u k)``, and the effective transmission.

    Parameters
    ----------
    wl : array_like, shape (n_wl,)
        Wavelengths, strictly increasing.
    k : array_like, shape (n_wl,)
        Absorption coefficient per unit column.
    weight : array_like, shape (n_wl,)
        Measurement weight ``S(wl)`` (non-negative).
    u : array_like, shape (n_u,) or scalar, optional
        Columns at which the moments are evaluated. ``u=0`` gives the moments weighted by
        ``S`` alone.

    Returns
    -------
    mean_k : ndarray, shape (n_u,)
        ``<k>_u``.
    var_k : ndarray, shape (n_u,)
        ``Var_u(k)``, computed as the weighted mean of ``(k - <k>_u)**2`` (non-negative).
    t_eff : ndarray, shape (n_u,)
        ``int S exp(-u k) / int S``.

    Notes
    -----
    Where ``int S exp(-u k)`` is zero the moments are NaN.

    Examples
    --------
    >>> import numpy as np
    >>> wl = np.linspace(0.0, 1.0, 11)
    >>> m, v, t = transmission_weighted_moments(wl, np.full(11, 2.0), np.ones(11), 0.5)
    >>> round(float(m[0]), 6), round(float(v[0]), 6), round(float(t[0]), 6)
    (2.0, 0.0, 0.367879)
    """
    wl = np.asarray(wl, dtype=float)
    k = np.asarray(k, dtype=float)
    weight = np.asarray(weight, dtype=float)
    _check_grid(wl, k, weight)
    u = np.atleast_1d(np.asarray(u, dtype=float))

    w = weight[None, :] * np.exp(-u[:, None] * k[None, :])
    z0 = _trapezoid(w, wl, axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        mean_k = _trapezoid(w * k[None, :], wl, axis=1) / z0
        dk = k[None, :] - mean_k[:, None]
        var_k = _trapezoid(w * dk**2, wl, axis=1) / z0
        t_eff = z0 / _trapezoid(weight, wl)
    return mean_k, var_k, t_eff


@dataclass
class WindowScan:
    """Result of :func:`scan_windows`.

    Attributes
    ----------
    widths : ndarray, shape (n_width,)
        Window widths (same unit as the wavelength).
    centers : ndarray, shape (n_center,)
        Window centres.
    u : ndarray, shape (n_u,)
        Columns at which the moments were evaluated.
    mean_k : ndarray, shape (n_width, n_center, n_u)
        ``<k>_u`` in each window.
    var_k : ndarray, shape (n_width, n_center, n_u)
        ``Var_u(k)`` in each window.
    t_eff : ndarray, shape (n_width, n_center, n_u)
        Effective transmission of each window, ``int S exp(-u k) / int S`` over the window.
    """

    widths: NDArray
    centers: NDArray
    u: NDArray
    mean_k: NDArray
    var_k: NDArray
    t_eff: NDArray


def scan_windows(
    wl: ArrayLike,
    k: ArrayLike,
    weight: ArrayLike,
    centers: ArrayLike,
    widths: ArrayLike,
    u: ArrayLike = 0.0,
) -> WindowScan:
    """Compute :func:`transmission_weighted_moments` in windows of several widths.

    Each window is ``[center - width / 2, center + width / 2]``. A window containing fewer
    than two grid points (e.g. narrower than the grid step, or partly outside the grid)
    gives NaN: windows are never truncated silently.

    Parameters
    ----------
    wl, k, weight : array_like, shape (n_wl,)
        Wavelength grid (strictly increasing), absorption coefficient and measurement weight.
    centers : array_like
        Window centres, same unit as ``wl``.
    widths : array_like
        Window widths, same unit as ``wl``.
    u : array_like, optional
        Columns at which the moments are evaluated.

    Returns
    -------
    WindowScan
        Moments for each (width, centre, u).

    Examples
    --------
    >>> import numpy as np
    >>> wl = np.linspace(900.0, 1000.0, 1001)
    >>> scan = scan_windows(wl, np.ones_like(wl), np.ones_like(wl), [950.0], [1.0, 10.0], [0.0, 1.0])
    >>> scan.mean_k.shape
    (2, 1, 2)
    """
    wl = np.asarray(wl, dtype=float)
    k = np.asarray(k, dtype=float)
    weight = np.asarray(weight, dtype=float)
    _check_grid(wl, k, weight)
    centers = np.atleast_1d(np.asarray(centers, dtype=float))
    widths = np.atleast_1d(np.asarray(widths, dtype=float))
    u = np.atleast_1d(np.asarray(u, dtype=float))

    shape = (widths.size, centers.size, u.size)
    mean_k = np.full(shape, np.nan)
    var_k = np.full(shape, np.nan)
    t_eff = np.full(shape, np.nan)

    for iw, width in enumerate(widths):
        for ic, center in enumerate(centers):
            lo_edge, hi_edge = center - width / 2.0, center + width / 2.0
            if lo_edge < wl[0] or hi_edge > wl[-1]:
                continue
            lo = np.searchsorted(wl, lo_edge, side="left")
            hi = np.searchsorted(wl, hi_edge, side="right")
            if hi - lo < 2:
                continue
            sl = slice(lo, hi)
            mean_k[iw, ic], var_k[iw, ic], t_eff[iw, ic] = transmission_weighted_moments(
                wl[sl], k[sl], weight[sl], u
            )

    return WindowScan(widths=widths, centers=centers, u=u, mean_k=mean_k, var_k=var_k, t_eff=t_eff)
