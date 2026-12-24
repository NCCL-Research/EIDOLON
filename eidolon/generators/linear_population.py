"""Minimal synthetic population generator for EIDOLON-001A.

This is a controlled mathematical test system, not a biological model.
It separates a two-dimensional latent process from the mapping into a
higher-dimensional observed population so geometry and temporal dynamics
can be manipulated independently.
"""

from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class PopulationSimulation:
    """Generated activity and the ground truth used to produce it."""

    activity: FloatArray
    latent_states: FloatArray
    observation_map: FloatArray
    transition_matrix: FloatArray
    theoretical_covariance: FloatArray


def rotation_matrix(angle: float) -> FloatArray:
    """Return a 2-D rotation matrix for the supplied angle in radians."""
    cosine = np.cos(angle)
    sine = np.sin(angle)
    return np.array([[cosine, -sine], [sine, cosine]], dtype=float)


def _make_observation_map(
    n_units: int,
    geometry_scales: tuple[float, float],
    basis_seed: int,
) -> FloatArray:
    """Create an N-by-2 map with controlled singular values."""
    basis_rng = np.random.default_rng(basis_seed)
    random_basis = basis_rng.normal(size=(n_units, 2))
    orthonormal_basis, _ = np.linalg.qr(random_basis, mode="reduced")
    return orthonormal_basis @ np.diag(np.asarray(geometry_scales, dtype=float))


def simulate_population(
    *,
    n_steps: int = 4_000,
    n_units: int = 32,
    rho: float = 0.96,
    angle: float = 0.18,
    geometry_scales: tuple[float, float] = (1.0, 0.5),
    observation_noise: float = 0.0,
    seed: int = 0,
    basis_seed: int = 17,
) -> PopulationSimulation:
    """Simulate a stable latent process mapped into a neural population.

    The latent dynamics are z[t+1] = A @ z[t] + eps[t], where
    A = rho * rotation_matrix(angle) and eps is Gaussian noise with
    covariance (1-rho**2) times the identity. This gives the latent process
    a stationary covariance equal to the 2-D identity matrix.

    Observed activity is x[t] = W @ z[t] + observation_noise[t].
    W has controlled singular values given by geometry_scales. Changing
    angle changes temporal dynamics without changing theoretical stationary
    population covariance. Changing geometry_scales changes the population
    covariance without changing the latent transition matrix.

    This simplified generator is for method validation only. It is not
    intended to reproduce the full complexity of biological neural systems.
    """
    if n_steps < 2:
        raise ValueError("n_steps must be at least 2")
    if n_units < 2:
        raise ValueError("n_units must be at least 2")
    if not math.isfinite(rho) or not 0.0 <= rho < 1.0:
        raise ValueError("rho must be finite and satisfy 0 <= rho < 1 for stability")
    if not math.isfinite(angle):
        raise ValueError("angle must be finite")
    if not math.isfinite(observation_noise) or observation_noise < 0.0:
        raise ValueError("observation_noise must be finite and non-negative")
    if (
        len(geometry_scales) != 2
        or any(not math.isfinite(scale) or scale <= 0 for scale in geometry_scales)
    ):
        raise ValueError("geometry_scales must contain two finite positive values")

    rng = np.random.default_rng(seed)
    observation_map = _make_observation_map(n_units, geometry_scales, basis_seed)
    transition = rho * rotation_matrix(angle)
    process_scale = np.sqrt(1.0 - rho**2)

    latent_states = np.empty((n_steps, 2), dtype=float)
    latent_states[0] = rng.normal(size=2)
    for step in range(1, n_steps):
        innovation = process_scale * rng.normal(size=2)
        latent_states[step] = transition @ latent_states[step - 1] + innovation

    activity = latent_states @ observation_map.T
    if observation_noise:
        activity += observation_noise * rng.normal(size=activity.shape)

    theoretical_covariance = observation_map @ observation_map.T
    if observation_noise:
        theoretical_covariance += observation_noise**2 * np.eye(n_units)

    return PopulationSimulation(
        activity=activity,
        latent_states=latent_states,
        observation_map=observation_map,
        transition_matrix=transition,
        theoretical_covariance=theoretical_covariance,
    )


def _validated_activity(activity: FloatArray) -> FloatArray:
    """Return a finite (time, units) matrix suitable for covariance estimates."""
    values = np.asarray(activity, dtype=float)
    if values.ndim != 2 or values.shape[0] < 2:
        raise ValueError("activity must be a 2-D array with at least two time points")
    if not np.isfinite(values).all():
        raise ValueError("activity must contain only finite values")
    return values


def empirical_covariance(activity: FloatArray) -> FloatArray:
    """Return sample covariance across time for an array shaped (time, units)."""
    values = _validated_activity(activity)
    centered = values - values.mean(axis=0, keepdims=True)
    return centered.T @ centered / (values.shape[0] - 1)


def lag_one_cross_covariance(activity: FloatArray) -> FloatArray:
    """Return Cov(x[t], x[t+1]) using a shared global mean estimate."""
    values = _validated_activity(activity)
    centered = values - values.mean(axis=0, keepdims=True)
    return centered[:-1].T @ centered[1:] / (values.shape[0] - 1)
