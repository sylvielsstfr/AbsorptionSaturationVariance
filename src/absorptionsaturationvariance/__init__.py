from ._version import __version__
from .absorption import (
    WindowScan,
    absorption_coefficient,
    column_u,
    fit_k_vs_u,
    scan_windows,
    transmission_weighted_moments,
)
from .example_module import greetings, meaning
from .exponent import alpha_for_bands, alpha_from_extinction, fit_power_law
from .throughput import interp_extrap, load_curve, product_on_grid

__all__ = [
    "WindowScan",
    "__version__",
    "absorption_coefficient",
    "alpha_for_bands",
    "alpha_from_extinction",
    "column_u",
    "fit_k_vs_u",
    "fit_power_law",
    "greetings",
    "interp_extrap",
    "load_curve",
    "meaning",
    "product_on_grid",
    "scan_windows",
    "transmission_weighted_moments",
]
