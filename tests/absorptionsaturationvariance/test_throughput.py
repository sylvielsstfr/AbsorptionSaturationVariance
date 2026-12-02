import numpy as np
import pytest

from absorptionsaturationvariance.throughput import interp_extrap, load_curve, product_on_grid


def test_interp_inside_is_linear():
    wl = np.array([400.0, 500.0, 600.0])
    y = np.array([0.2, 0.4, 0.6])
    assert interp_extrap(wl, y, [450.0, 550.0]) == pytest.approx([0.3, 0.5])


def test_data_points_are_reproduced():
    wl = np.linspace(400.0, 1000.0, 13)
    y = 0.3 + 0.1 * np.sin(wl / 100.0)
    assert interp_extrap(wl, y, wl) == pytest.approx(y)


def test_linear_extrapolation_follows_edge_slope():
    wl = np.array([400.0, 500.0, 600.0])
    y = np.array([0.2, 0.3, 0.4])
    out = interp_extrap(wl, y, [700.0, 350.0], fit_window_nm=200.0)
    assert out == pytest.approx([0.5, 0.15])


def test_constant_extrapolation_holds_edge_mean():
    wl = np.arange(400.0, 460.0, 10.0)
    y = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    out = interp_extrap(wl, y, [300.0], fit_window_nm=20.0, mode="constant")
    assert out == pytest.approx([0.2])


def test_extrapolation_is_clipped():
    wl = np.array([400.0, 500.0, 600.0])
    y = np.array([0.2, 0.4, 0.6])
    out = interp_extrap(wl, y, [100.0, 1000.0], fit_window_nm=200.0)
    assert out == pytest.approx([0.0, 1.0])


def test_unsorted_input_is_handled():
    wl = np.array([600.0, 400.0, 500.0])
    y = np.array([0.6, 0.2, 0.4])
    assert interp_extrap(wl, y, [450.0]) == pytest.approx([0.3])


def test_bad_mode_raises():
    with pytest.raises(ValueError):
        interp_extrap([400.0, 500.0], [0.1, 0.2], [450.0], mode="cubic")


def test_product_on_grid():
    wl = np.array([400.0, 500.0, 600.0])
    grid = np.array([450.0, 550.0])
    prod = product_on_grid([(wl, [0.2, 0.4, 0.6]), (wl, [1.0, 1.0, 1.0])], grid)
    assert prod == pytest.approx([0.3, 0.5])


def test_load_curve_sorts_and_selects_columns(tmp_path):
    path = tmp_path / "curve.txt"
    path.write_text("500 0.4 0.01\n400 0.2 0.02\n")
    wl, y = load_curve(path)
    assert wl.tolist() == [400.0, 500.0]
    assert y.tolist() == [0.2, 0.4]
    _, _, err = load_curve(path, usecols=(0, 1, 2))
    assert err.tolist() == [0.02, 0.01]
