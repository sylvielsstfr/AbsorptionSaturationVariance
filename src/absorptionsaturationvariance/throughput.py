"""Interpolation and extrapolation of wavelength-dependent throughput curves.

The AuxTel "empty" throughput (optics transmission x quantum efficiency) and the
first-order transmission of a disperser are tabulated on different wavelength grids
and over different ranges. The helpers below put them on a common grid so that they
can be multiplied.

Approximations (to be kept in mind when using the results):

- inside the tabulated range, curves are interpolated linearly;
- outside the tabulated range, curves are extrapolated either with a straight line
  fitted on the points of an edge window (``mode="linear"``) or by holding the mean
  value of that window (``mode="constant"``);
- extrapolated values are clipped to ``clip`` (by default ``[0, 1]``), since a
  transmission can be neither negative nor larger than one.

The extrapolation is a modelling choice, not a measurement: it should only be trusted
where the product it enters is small (e.g. in the UV and far-red tails of the
detector response).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from numpy.typing import ArrayLike, NDArray

__all__ = ["load_curve", "interp_extrap", "product_on_grid"]

_MODES = ("linear", "constant")


def load_curve(path: str | Path, usecols: tuple[int, ...] = (0, 1)) -> tuple[NDArray, ...]:
    """Load a whitespace-separated text file into one array per column.

    Parameters
    ----------
    path : str or Path
        Text file, one wavelength per row. Column 0 is the wavelength in nm.
    usecols : tuple of int, optional
        Columns to read. The default is the wavelength and the value.

    Returns
    -------
    tuple of ndarray
        One array per requested column, sorted by increasing wavelength.
    """
    data = np.loadtxt(path, usecols=usecols, ndmin=2)
    data = data[np.argsort(data[:, 0])]
    return tuple(data[:, i] for i in range(data.shape[1]))


def interp_extrap(
    wl_data: ArrayLike,
    y_data: ArrayLike,
    wl_new: ArrayLike,
    fit_window_nm: float = 50.0,
    mode: str = "linear",
    clip: tuple[float, float] | None = (0.0, 1.0),
) -> NDArray:
    """Interpolate a curve inside its range and extrapolate it outside.

    Parameters
    ----------
    wl_data : array_like
        Tabulated wavelengths in nm (strictly increasing after sorting).
    y_data : array_like
        Tabulated values (e.g. a transmission).
    wl_new : array_like
        Wavelengths in nm at which the curve is evaluated.
    fit_window_nm : float, optional
        Width in nm of the window at each edge of the data used to extrapolate.
        At least two data points must fall in each window; if fewer do, the two
        points closest to the edge are used.
    mode : {"linear", "constant"}, optional
        ``"linear"``: straight line fitted by least squares on the edge window.
        ``"constant"``: mean value of the edge window.
    clip : tuple of float or None, optional
        ``(low, high)`` bounds applied to the result, or None for no clipping.

    Returns
    -------
    ndarray
        Values of the curve at ``wl_new``.

    Raises
    ------
    ValueError
        If ``mode`` is unknown, or the data has fewer than two points.

    Examples
    --------
    >>> import numpy as np
    >>> wl = np.array([400.0, 500.0, 600.0])
    >>> y = np.array([0.2, 0.4, 0.6])
    >>> interp_extrap(wl, y, [450.0, 700.0, 300.0], fit_window_nm=200.0).round(3).tolist()
    [0.3, 0.8, 0.0]
    >>> interp_extrap(wl, y, [700.0], fit_window_nm=200.0, mode="constant").round(3).tolist()
    [0.4]
    """
    if mode not in _MODES:
        raise ValueError(f"mode must be one of {_MODES}, got {mode!r}")

    wl_data = np.asarray(wl_data, dtype=float)
    y_data = np.asarray(y_data, dtype=float)
    wl_new = np.asarray(wl_new, dtype=float)
    if wl_data.size < 2 or wl_data.shape != y_data.shape:
        raise ValueError("wl_data and y_data must be 1D arrays of the same length >= 2")

    order = np.argsort(wl_data)
    wl_data, y_data = wl_data[order], y_data[order]

    result = np.interp(wl_new, wl_data, y_data)

    for side in ("low", "high"):
        if side == "low":
            outside = wl_new < wl_data[0]
            in_window = wl_data <= wl_data[0] + fit_window_nm
            fallback = slice(0, 2)
        else:
            outside = wl_new > wl_data[-1]
            in_window = wl_data >= wl_data[-1] - fit_window_nm
            fallback = slice(-2, None)
        if not outside.any():
            continue
        if in_window.sum() < 2:
            x_edge, y_edge = wl_data[fallback], y_data[fallback]
        else:
            x_edge, y_edge = wl_data[in_window], y_data[in_window]

        if mode == "linear":
            slope, intercept = np.polyfit(x_edge, y_edge, 1)
            result[outside] = slope * wl_new[outside] + intercept
        else:
            result[outside] = y_edge.mean()

    if clip is not None:
        result = np.clip(result, clip[0], clip[1])
    return result


def product_on_grid(
    curves: list[tuple[ArrayLike, ArrayLike]],
    wl_new: ArrayLike,
    **kwargs,
) -> NDArray:
    """Multiply several curves after putting them on a common wavelength grid.

    Parameters
    ----------
    curves : list of (wl, y) tuples
        Tabulated curves to multiply.
    wl_new : array_like
        Common wavelength grid in nm.
    **kwargs
        Passed to :func:`interp_extrap` (``fit_window_nm``, ``mode``, ``clip``).

    Returns
    -------
    ndarray
        Product of the interpolated/extrapolated curves on ``wl_new``.
    """
    wl_new = np.asarray(wl_new, dtype=float)
    product = np.ones_like(wl_new)
    for wl, y in curves:
        product = product * interp_extrap(wl, y, wl_new, **kwargs)
    return product
