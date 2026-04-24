#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""Evaluation based on Distance from Average Solution - EDAS.

The EDAS method evaluates alternatives by comparing them to an average solution
benchmark. It calculates two key metrics: Positive Distance from Average (PDA)
for performance exceeding the average, and Negative Distance from Average (NDA)
for performance below average. These measures capture how each alternative
deviates from the mean performance across all criteria.

The final appraisal combines these deviations through a weighted, normalized
scoring process. After computing weighted sums of PDA and NDA for each
alternative, the method normalizes these values and averages them to produce
a comprehensive evaluation score.

"""

# =============================================================================
# IMPORTS
# =============================================================================

from ..utils import hidden

with hidden():
    import numpy as np

    from ._agg_base import RankResult, SKCDecisionMakerABC
    from ..core import Objective
    from ..utils import doc_inherit, rank


# =============================================================================
# EDAS
# =============================================================================


def _any_zeroes(matrix):
    """Aux function to avoid division by zero."""
    pass


def _distance_from_avg(matrix, objectives, avg):
    """Aux function to calculate PDA and NDA."""
    pass


def _normalize_sum_pda_nda(pda, nda):
    """Normalize the sums of PDA and NDA."""
    pass


def edas(matrix, weights, objectives):
    """Execute EDAS without any validation."""
    pass


class EDAS(SKCDecisionMakerABC):
    """Rank alternatives using EDAS method.

    The Evaluation based on Distance from Average Solution (EDAS) method ranks
    alternatives by comparing their performance to the average solution across
    all criteria. For each alternative, it calculates Positive (PDA) and
    Negative (NDA) distances from average values, which are then weighted,
    normalized, and combined into a final appraisal score.

    References
    ----------
    :cite:p:`keshavarz2015multi`

    """

    _skcriteria_parameters = []

    @doc_inherit(SKCDecisionMakerABC._evaluate_data)
    def _evaluate_data(self, matrix, weights, objectives, **kwargs):
        pass

    @doc_inherit(SKCDecisionMakerABC._make_result)
    def _make_result(self, alternatives, values, extra):
        pass
