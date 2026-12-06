"""
Input / output helpers shared by the notebooks of ``notebooks/06_simul_withLSST``.

Same layout as ``notebooks/04_calculate_averagevariance``: every notebook writes into its own folders,
named after the notebook (``NB_TAG`` = notebook file name without extension)::

    data_<NB_TAG>/   numerical outputs (csv, npz, ...)
    figs_<NB_TAG>/   every figure, saved as PDF + PNG

Usage, in the first cells of a notebook::

    from librubinlsstphotometriccorrtuto.nbio import setup_io
    NB_TAG = "01_ComputeMagAttenuationPWV_LSSTfilters"
    DATA_DIR, FIG_DIR, savefig = setup_io(NB_TAG)

Figures are then saved automatically, both when ``plt.show()`` is called and at the end of each cell
(before the inline backend closes them). Files are numbered in execution order and named after the
figure title: ``figs_<NB_TAG>/<NB_TAG>_figNN_<title>.pdf|png``. Use "Restart & Run All" for a clean
numbering. ``savefig(fig, "name")`` can still be called explicitly. Paths are relative to the working
directory, i.e. the folder of the notebook.
"""

import re
from pathlib import Path

__all__ = ["setup_io"]

# state shared by the hooks, so that calling setup_io again (new NB_TAG) just redirects them
_STATE = {"save_open": None, "orig_show": None}


def setup_io(nb_tag, autosave=True):
    """
    Create ``data_<nb_tag>/`` and ``figs_<nb_tag>/`` and install the automatic figure saving.

    Parameters
    ----------
    nb_tag : str
        Notebook name without extension, used for the folder and file names.
    autosave : bool
        If True (default) every figure is saved automatically (needs an IPython kernel).

    Returns
    -------
    data_dir, fig_dir : pathlib.Path
        Output folders (already created).
    savefig : callable
        ``savefig(fig, name=None)`` saves one figure as PDF and PNG in ``fig_dir``.
    """
    import matplotlib.pyplot as plt

    data_dir = Path(f"data_{nb_tag}")
    fig_dir = Path(f"figs_{nb_tag}")
    data_dir.mkdir(exist_ok=True)
    fig_dir.mkdir(exist_ok=True)
    counter = [0]

    def savefig(fig, name=None):
        """Save ``fig`` as ``<fig_dir>/<nb_tag>_figNN_<name>.pdf`` and ``.png``."""
        if name is None:  # default name: figure suptitle, else title of the first axes
            name = fig._suptitle.get_text() if fig._suptitle is not None else ""
            if not name and fig.axes:
                name = fig.axes[0].get_title()
        slug = re.sub(r"[^A-Za-z0-9]+", "_", str(name)).strip("_")[:50] or "untitled"
        counter[0] += 1
        for ext in ("pdf", "png"):
            fig.savefig(fig_dir / f"{nb_tag}_fig{counter[0]:02d}_{slug}.{ext}", bbox_inches="tight", dpi=150)
        fig._autosaved = True

    def save_open_figures(*args, **kwargs):
        """Save every open figure that has not been saved yet."""
        for num in plt.get_fignums():
            fig = plt.figure(num)
            if not getattr(fig, "_autosaved", False):
                savefig(fig)

    if autosave:
        _install_autosave(plt, save_open_figures)
    print(f"data -> {data_dir}/    figures -> {fig_dir}/")
    return data_dir, fig_dir, savefig


def _install_autosave(plt, save_open_figures):
    """Hook plt.show() and the end of each cell (rerunning setup_io does not install the hooks twice)."""
    from IPython import get_ipython

    ip = get_ipython()
    if ip is None:  # plain python script: nothing to hook, call savefig(fig) explicitly
        return
    _STATE["save_open"] = save_open_figures

    if not getattr(plt.show, "_nbio", False):
        _STATE["orig_show"] = plt.show

        def _show(*args, **kwargs):
            if _STATE["save_open"] is not None:
                _STATE["save_open"]()
            return _STATE["orig_show"](*args, **kwargs)

        _show._nbio = True
        plt.show = _show

    try:
        from matplotlib_inline.backend_inline import flush_figures

        old = ip.user_ns.get("_nbio_autosave_hook")
        if old is not None:
            ip.events.unregister("post_execute", old)
        ip.events.unregister("post_execute", flush_figures)
        ip.events.register("post_execute", save_open_figures)  # must run before flush_figures closes them
        ip.events.register("post_execute", flush_figures)
        ip.user_ns["_nbio_autosave_hook"] = save_open_figures
    except Exception as err:  # e.g. another backend than inline
        print("figure autosave at the end of a cell not installed:", err)
