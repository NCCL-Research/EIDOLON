"""Synthetic generators used for controlled EIDOLON experiments."""

from .linear_population import (
    PopulationSimulation,
    empirical_covariance,
    lag_one_cross_covariance,
    rotation_matrix,
    simulate_population,
)

__all__ = [
    "PopulationSimulation",
    "empirical_covariance",
    "lag_one_cross_covariance",
    "rotation_matrix",
    "simulate_population",
]
