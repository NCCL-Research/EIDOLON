import numpy as np
import pytest

from eidolon.generators.linear_population import (
    empirical_covariance,
    lag_one_cross_covariance,
    simulate_population,
)


def test_output_shapes_and_reproducibility():
    first = simulate_population(n_steps=250, n_units=12, seed=3)
    second = simulate_population(n_steps=250, n_units=12, seed=3)

    assert first.activity.shape == (250, 12)
    assert first.latent_states.shape == (250, 2)
    np.testing.assert_allclose(first.activity, second.activity)
    np.testing.assert_allclose(first.transition_matrix, second.transition_matrix)


def test_geometry_parameter_changes_theoretical_covariance_only():
    baseline = simulate_population(geometry_scales=(1.0, 0.5), seed=5)
    altered_geometry = simulate_population(geometry_scales=(1.0, 0.9), seed=5)

    np.testing.assert_allclose(baseline.transition_matrix, altered_geometry.transition_matrix)
    assert not np.allclose(
        baseline.theoretical_covariance, altered_geometry.theoretical_covariance
    )


def test_dynamics_parameter_preserves_theoretical_covariance():
    baseline = simulate_population(angle=0.10, seed=5)
    altered_dynamics = simulate_population(angle=0.55, seed=5)

    np.testing.assert_allclose(
        baseline.theoretical_covariance,
        altered_dynamics.theoretical_covariance,
        atol=1e-12,
    )
    assert not np.allclose(baseline.transition_matrix, altered_dynamics.transition_matrix)


def test_observation_noise_adds_isotropic_covariance():
    clean = simulate_population(observation_noise=0.0)
    noisy = simulate_population(observation_noise=0.2)
    expected_difference = 0.2**2 * np.eye(32)
    np.testing.assert_allclose(
        noisy.theoretical_covariance - clean.theoretical_covariance,
        expected_difference,
        atol=1e-12,
    )


def test_empirical_metrics_have_expected_shapes():
    simulation = simulate_population(n_steps=300, n_units=10, seed=11)
    assert empirical_covariance(simulation.activity).shape == (10, 10)
    assert lag_one_cross_covariance(simulation.activity).shape == (10, 10)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"n_steps": 1},
        {"n_units": 1},
        {"rho": 1.0},
        {"rho": -0.1},
        {"rho": float("nan")},
        {"angle": float("nan")},
        {"angle": float("inf")},
        {"observation_noise": -0.1},
        {"observation_noise": float("nan")},
        {"observation_noise": float("inf")},
        {"geometry_scales": (1.0, 0.0)},
        {"geometry_scales": (1.0, float("nan"))},
        {"geometry_scales": (float("inf"), 0.5)},
        {"geometry_scales": (1.0,)},
    ],
)
def test_invalid_parameters_raise(kwargs):
    with pytest.raises(ValueError):
        simulate_population(**kwargs)


@pytest.mark.parametrize("bad_value", [np.nan, np.inf, -np.inf])
@pytest.mark.parametrize("estimator", [empirical_covariance, lag_one_cross_covariance])
def test_covariance_estimators_reject_non_finite_activity(bad_value, estimator):
    activity = np.ones((4, 3), dtype=float)
    activity[2, 1] = bad_value
    with pytest.raises(ValueError, match="finite"):
        estimator(activity)


@pytest.mark.parametrize("bad_shape", [np.ones(3), np.ones((1, 3))])
@pytest.mark.parametrize("estimator", [empirical_covariance, lag_one_cross_covariance])
def test_covariance_estimators_reject_invalid_activity_shapes(bad_shape, estimator):
    with pytest.raises(ValueError, match="2-D array"):
        estimator(bad_shape)
