"""
Photometric-correction helpers imported from the ``RubinLSSTPhotometricCorrTuto`` package.

Content
-------
``libPhotometricCorrections``
    :class:`PhotometricCorrections` for the **Rubin-LSST** instrument (``ugrizy`` baseline
    throughputs) with the getObsAtmo atmospheric emulator (1 nm "COARSE" libRadtran sampling).
``libPhotometricCorrections_auxtel``
    The same class for **AuxTel** (SDSS-prime filters).
``libAtmosphericFit``
    Least-squares fits of grey term, PWV, ozone and aerosols on transmission or flux data.

Usage in a notebook (LSST is the default instrument)::

    from librubinlsstphotometriccorrtuto import PhotometricCorrections, filter_tagnames, filter_color, FILTERWL

    # AuxTel version, explicitly namespaced so that it never shadows the LSST names
    from librubinlsstphotometriccorrtuto import auxtel
    pc_auxtel = auxtel.PhotometricCorrections()

Nothing heavy is imported at ``import librubinlsstphotometriccorrtuto`` time: the submodules (which
need ``getObsAtmo`` and ``rubinsimphot`` and load the emulator grids) are imported lazily, the first
time one of their names is requested.
"""

from importlib import import_module
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("absorptionsaturationvariance")  # this package ships in the same distribution
except PackageNotFoundError:  # not installed (e.g. PYTHONPATH=src)
    __version__ = "0+unknown"

# short alias -> submodule
_SUBMODULES = {
    "lsst": ".libPhotometricCorrections",
    "auxtel": ".libPhotometricCorrections_auxtel",
    "atmfit": ".libAtmosphericFit",
}

# public name -> submodule defining it (LSST instrument by default)
_LSST_NAMES = (
    "PhotometricCorrections",
    "filter_tagnames",
    "Filter_tagnames",
    "filtercolor_tagnames",
    "Filtercolor_tagnames",
    "filter_color",
    "FILTERWL",
    "NFILT",
    "WL",
    "ZPT",
    "ZPTconst",
    "photoparams",
    "set_photometric_parameters",
)
_ATTRIBUTES = {name: ".libPhotometricCorrections" for name in _LSST_NAMES}
_ATTRIBUTES["FitAtmosphericParams"] = ".libAtmosphericFit"

__all__ = ["__version__", *_SUBMODULES, *_ATTRIBUTES]


def __getattr__(name):
    """Import the submodules lazily (PEP 562)."""
    if name in _SUBMODULES:
        return import_module(_SUBMODULES[name], __name__)
    if name in _ATTRIBUTES:
        return getattr(import_module(_ATTRIBUTES[name], __name__), name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__():
    return sorted([*globals(), *_SUBMODULES, *_ATTRIBUTES])
