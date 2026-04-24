#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""VIKOR method."""

# =============================================================================
# IMPORTS
# =============================================================================

from ..utils import hidden

with hidden():
    import warnings

    import numpy as np

    from ._agg_base import RankResult, SKCDecisionMakerABC
    from ..utils import doc_inherit, rank
    from ..preprocessing.scalers import matrix_scale_by_cenit_distance


# =============================================================================
# VIKOR
# =============================================================================


def _scale(matrix, objectives):
    """Scale columns in matrix to [0,1], indicating distance to Zenith.

    See Also
    --------
    skcriteria.preprocessing.scalers.matrix_scale_by_cenit_distance :
        Underlying scaler, without the meaningful warning.

    Warnings
    --------
    UserWarning:
        Division by zero may occur during scaling if any criterion has
        identical values across all alternatives, or there is identical
        group utility or individual regret across all alternatives.
    """
    pass


class VIKOR(SKCDecisionMakerABC):
    """The VIKOR Method for Multi-Criteria Decision Making.

    VIKOR (VIseKriterijumska Optimizacija I Kompromisno Resenje)
    introduces the concept of a compromise solution, which is a feasible
    solution that is closest to the ideal, and represents a balance
    between the majority rule (group utility) and the individual regret
    of the opponent.

    The method evaluates alternatives by converting an n-criteria
    decision problem into a bi-criteria one using the Manhattan distance
    (:math:`S_k`, or group utility) and the Chebyshev distance
    (:math:`R_k`, or individual regret). These are then combined into
    a single aggregated score (:math:`Q_k`) using a weight factor
    :math:`v` that reflects the decision-making strategy: emphasis on
    group utility (high :math:`v`) or individual regret (low :math:`v`).

    VIKOR allows the identification of a single compromise solution if
    the following two conditions are met:

    - Acceptable advantage:
        The best-ranked alternative is sufficiently better than the
        second.
    - Acceptable stability:
        The best-ranked alternative must also be the best in at least
        one of the original distance metrics.

    Otherwise, it identifies a set of compromise solutions.

    Parameters
    ----------
    v : float, optional, default=0.5
        The strategy weight that reflects the decision-making tendency.
        `v = 0` gives full weight to the Chebyshev distance (individual
        regret), `v = 1` gives full weight to the Manhattan distance
        (group utility), and `v = 0.5` balances both.
        Must satisfy `0 <= v <= 1`.

    use_compromise_set : bool, optional, default=True
        If True, all alternatives within the identified compromise set
        are ranked equally at the top position (rank 1).
        If False, only the best :math:`Q_k` remains at the top rank, and
        it is up to the user to examine the compromise set afterwards.

    Warnings
    --------
    UserWarning:
        Division by zero may occur during scaling if any criterion has
        identical values across all alternatives, or there is identical
        group utility or individual regret across all alternatives.

    References
    ----------
    :cite:p:`opricovic2004compromise`
    """

    _skcriteria_parameters = ["v", "use_compromise_set"]

    def __init__(self, *, v=0.5, use_compromise_set=True):
        self._use_compromise_set = bool(use_compromise_set)
        self._v = float(v)
        if not (self._v >= 0 and self._v <= 1):
            raise ValueError(f"'v' must be 0 <= v <= 1. Found {self._v}")

    @property
    def v(self):
        """The strategy weight for VIKOR."""
        pass

    @property
    def use_compromise_set(self):
        """Whether to use the compromise set in ranking."""
        pass

    @doc_inherit(SKCDecisionMakerABC._make_result)
    def _make_result(self, alternatives, values, extra):
        pass

    @doc_inherit(SKCDecisionMakerABC._evaluate_data)
    def _evaluate_data(self, matrix, objectives, weights, **kwargs):
        # (a): Scale the matrix by distance to zenith
        pass
