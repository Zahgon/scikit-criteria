#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""Implementation of ERVD method."""

# =============================================================================
# IMPORTS
# =============================================================================

from ..utils import hidden

with hidden():
    import functools

    import numpy as np
    from scipy.spatial import distance

    from ._agg_base import RankResult, SKCDecisionMakerABC
    from ..core import Objective
    from ..utils import doc_inherit, rank

# =============================================================================
# ERVD
# =============================================================================


def _value_function(matrix, reference_points, alpha, lambd, objectives):
    """Value function for ERVD."""
    pass


w_minkowski = functools.partial(distance.minkowski, p=1)


def ervd(
    matrix,
    objectives,
    weights,
    reference_points,
    alpha,
    lambd,
    metric,
    w_metric,
    **kwargs,
):
    """Execute ERVD without any validation."""
    pass


class ERVD(SKCDecisionMakerABC):
    """
    Election based on Relative Value Distances (ERVD) decision-making method.

    This method integrates an s-shape value function, departing from the
    traditional expected utility function, to more accurately capture
    risk-averse and risk-seeking behaviors. ERVD builds upon the foundational
    principles of the TOPSIS method, extending its capabilities by
    incorporating concepts from prospect theory to refine the assessment of
    alternatives based on their relative distances from ideal and anti-ideal
    solutions.

    Parameters
    ----------
    lambda_value: float, default=2.25
        Represents the attenuation factor of the losse.

    alpha_value: float, default=0.88
        Diminishing sensitivity parameters.

    metric: str or callable, default='minkowski'
        The distance metric to be used for calculating distances between
        alternatives and ideal/anti-ideal points. It can be a string
        representing a metric name from `scipy.spatial.distance` or a custom
        callable function that computes distances.

    w_metric: bool, default=True
        Whether to use weights in the distance metric calculation. If True,
        the weights will be applied to the alternatives when calculating
        distances. If False, the distances will be calculated without weights.

    References
    ----------
    :cite:p:`shyur2015multiple`
    """

    _skcriteria_parameters = [
        "lambda_value",
        "alpha_value",
        "metric",
        "w_metric",
    ]

    def __init__(
        self,
        *,
        lambda_value=2.25,
        alpha_value=0.88,
        metric=w_minkowski,
        w_metric=True,
    ):
        if not callable(metric) and metric not in distance._METRICS_NAMES:
            metrics = ", ".join(f"'{m}'" for m in distance._METRICS_NAMES)
            raise ValueError(
                f"Invalid metric '{metric}'. Plese choose from: {metrics}"
            )

        self._metric = metric
        self._lambd = lambda_value
        self._alpha = alpha_value
        self._w_metric = w_metric

    @property
    def alpha_value(self):
        """Diminishing sensitivity parameter."""
        pass

    @property
    def lambda_value(self):
        """Attenuation factor of the losses."""
        pass

    @property
    def metric(self):
        """Which distance metric will be used."""
        pass

    @property
    def w_metric(self):
        """Whether to use weights in the metric."""
        pass

    @doc_inherit(SKCDecisionMakerABC._make_result)
    def _make_result(self, alternatives, values, extra):
        pass

    @doc_inherit(SKCDecisionMakerABC._evaluate_data)
    def _evaluate_data(
        self, matrix, objectives, weights, reference_points, **kwargs
    ):
        pass

    def _validate_reference_points(self, reference_points, matrix):
        pass

    def evaluate(self, dm, *, reference_points=None):
        """Validate the dm and calculate and evaluate the alternatives.

        Parameters
        ----------
        dm: :py:class:`skcriteria.data.DecisionMatrix`
            Decision matrix on which the ranking will be calculated.
        reference_points: array-like, optional
            Reference points for each criterion.

        Returns
        -------
        :py:class:`skcriteria.data.RankResult`
            Ranking.
        """
        pass
