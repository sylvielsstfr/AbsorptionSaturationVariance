import numpy as np
import pytest

from absorptionsaturationvariance.absorption import (
    absorption_coefficient,
    column_u,
    fit_k_vs_u,
    scan_windows,
    transmission_weighted_moments,
)


def test_column_u_is_airmass_times_pwv():
    assert column_u([1.0, 2.0], 3.0) == pytest.approx([3.0, 6.0])


def test_absorption_coefficient_recovers_k():
    k_true = np.array([0.1, 1.0, 3.0])
    assert absorption_coefficient(np.exp(-1.7 * k_true), u=1.7) == pytest.approx(k_true)


def test_absorption_coefficient_floors_underflow():
    k = absorption_coefficient([0.0], u=1.0, tmin=1e-10)
    assert k == pytest.approx([-np.log(1e-10)])


def test_absorption_coefficient_rejects_non_positive_u():
    with pytest.raises(ValueError):
        absorption_coefficient([0.5], u=0.0)


def test_fit_k_vs_u_exact_exponential():
    airmass = np.array([1.0, 1.5, 2.0])
    pwv = np.array([1.0, 2.0, 4.0])
    u = column_u(airmass[:, None], pwv[None, :]).ravel()
    k_true = np.array([0.1, 1.0, 3.0])
    trans = np.exp(-u[:, None] * k_true[None, :])
    k_fit, residuals = fit_k_vs_u(u, trans)
    assert k_fit == pytest.approx(k_true)
    assert np.abs(residuals).max() < 1e-10


def test_fit_k_vs_u_detects_dependence_on_u():
    u = np.array([1.0, 2.0, 4.0, 8.0])
    k_true = np.array([0.1, 1.0, 3.0])
    trans = np.exp(-np.sqrt(u)[:, None] * k_true[None, :])
    _, residuals = fit_k_vs_u(u, trans)
    assert np.abs(residuals).max() > 1e-2


def test_fit_k_vs_u_bad_shapes():
    with pytest.raises(ValueError):
        fit_k_vs_u([1.0, 2.0], np.ones((3, 4)))


def test_constant_k_has_no_variance_and_is_exponential():
    wl = np.linspace(900.0, 1000.0, 101)
    weight = 1.0 + 0.5 * np.sin(wl / 10.0) ** 2
    mean_k, var_k, t_eff = transmission_weighted_moments(wl, np.full(wl.size, 2.0), weight, [0.0, 0.7])
    assert mean_k == pytest.approx([2.0, 2.0])
    assert var_k == pytest.approx([0.0, 0.0], abs=1e-12)
    assert t_eff == pytest.approx([1.0, np.exp(-1.4)])


def test_two_plateaus_at_u0():
    # half of the window with k=1, half with k=5, equal weights: <k>=3, Var=4
    wl = np.linspace(0.0, 1.0, 2001)
    k = np.where(wl < 0.5, 1.0, 5.0)
    mean_k, var_k, _ = transmission_weighted_moments(wl, k, np.ones_like(wl), 0.0)
    assert mean_k[0] == pytest.approx(3.0, abs=1e-2)
    assert var_k[0] == pytest.approx(4.0, abs=5e-2)


def test_two_plateaus_slope_tends_to_smallest_k():
    wl = np.linspace(0.0, 1.0, 2001)
    k = np.where(wl < 0.5, 1.0, 5.0)
    mean_k, _, _ = transmission_weighted_moments(wl, k, np.ones_like(wl), [0.0, 1.0, 5.0, 20.0])
    assert np.all(np.diff(mean_k) < 0)
    assert mean_k[-1] == pytest.approx(1.0, abs=1e-2)


def test_derivative_identities():
    # d ln T / du = -<k>  and  d<k>/du = -Var(k), checked by central finite differences
    wl = np.linspace(900.0, 1000.0, 4001)
    k = 0.5 + 4.0 * np.abs(np.sin(wl / 3.0)) ** 3
    weight = 1.0 + 0.3 * np.cos(wl / 20.0)
    u0, du = 0.8, 1e-3
    mean_k, var_k, _ = transmission_weighted_moments(wl, k, weight, u0)
    mean_p, _, t_p = transmission_weighted_moments(wl, k, weight, u0 + du)
    mean_m, _, t_m = transmission_weighted_moments(wl, k, weight, u0 - du)
    dlnt = (np.log(t_p) - np.log(t_m)) / (2 * du)
    dmean = (mean_p - mean_m) / (2 * du)
    assert dlnt == pytest.approx(-mean_k, rel=1e-5)
    assert dmean == pytest.approx(-var_k, rel=1e-4)


def test_variance_is_non_negative():
    wl = np.linspace(900.0, 1000.0, 2001)
    k = np.abs(np.sin(wl)) * 10.0
    _, var_k, _ = transmission_weighted_moments(wl, k, np.ones_like(wl), np.linspace(0.0, 50.0, 11))
    assert np.all(var_k >= 0.0)


def test_bad_grid_raises():
    with pytest.raises(ValueError):
        transmission_weighted_moments([2.0, 1.0], [1.0, 1.0], [1.0, 1.0])
    with pytest.raises(ValueError):
        transmission_weighted_moments([1.0, 2.0], [1.0], [1.0, 1.0])


def test_scan_windows_matches_direct_call_and_marks_empty_windows():
    wl = np.linspace(900.0, 1000.0, 10001)
    k = 1.0 + np.sin(wl) ** 2
    weight = np.ones_like(wl)
    u = [0.0, 1.0]
    scan = scan_windows(wl, k, weight, centers=[925.0, 950.0, 975.0], widths=[0.001, 10.0], u=u)

    assert scan.mean_k.shape == (2, 3, 2)
    # window narrower than the grid step (0.01): not computed
    assert np.all(np.isnan(scan.mean_k[0]))

    mask = (wl >= 945.0) & (wl <= 955.0)
    mean_k, var_k, t_eff = transmission_weighted_moments(wl[mask], k[mask], weight[mask], u)
    assert scan.mean_k[1, 1] == pytest.approx(mean_k)
    assert scan.var_k[1, 1] == pytest.approx(var_k)
    assert scan.t_eff[1, 1] == pytest.approx(t_eff)


def test_scan_windows_outside_grid_is_nan():
    wl = np.linspace(900.0, 1000.0, 1001)
    scan = scan_windows(wl, np.ones_like(wl), np.ones_like(wl), centers=[2000.0], widths=[10.0])
    assert np.all(np.isnan(scan.mean_k))


def test_scan_windows_partly_outside_grid_is_nan():
    wl = np.linspace(900.0, 1000.0, 1001)
    ones = np.ones_like(wl)
    scan = scan_windows(wl, ones, ones, centers=[902.0, 950.0, 998.0], widths=[10.0])
    assert np.isnan(scan.mean_k[0, 0, 0])
    assert np.isnan(scan.mean_k[0, 2, 0])
    assert scan.mean_k[0, 1, 0] == pytest.approx(1.0)
