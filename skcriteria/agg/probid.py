#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""
Implementation of PROBID and SimplifiedPROBID.

PROBID (Preference Ranking On the Basis of Ideal-Average Distance) and
SimplifiedPROBID (simple variation of PROBID).
"""

# =============================================================================
# IMPORTS
# =============================================================================

from ..utils import hidden

with hidden():
    import warnings

    import numpy as np

    from scipy.spatial import distance

    from ._agg_base import RankResult, SKCDecisionMakerABC
    from ..core import Objective
    from ..utils import doc_inherit, rank


# =============================================================================
# BasePROBID
# =============================================================================


class BasePROBID(SKCDecisionMakerABC):
    """
    Base abstract class for PROBID variants.

    Parameters
    ----------
    metric : str or callable, optional
        The distance metric to use. If a string, the distance function
        can be ``braycurtis``, ``canberra``, ``chebyshev``, ``cityblock``,
        ``correlation``, ``cosine``, ``dice``, ``euclidean``, ``hamming``,
        ``jaccard``, ``jensenshannon``, ``kulsinski``, ``mahalanobis``,
        ``matching``, ``minkowski``, ``rogerstanimoto``, ``russellrao``,
        ``seuclidean``, ``sokalmichener``, ``sokalsneath``,
        ``sqeuclidean``, ``wminkowski``, ``yule``.

    Warnings
    --------
    UserWarning:
        If some objective is to minimize.


    References
    ----------
    :cite:p:`wang2021preference`

    """

    _skcriteria_parameters = ["metric"]

    def __init__(self, *, metric="euclidean"):
        if not callable(metric) and metric not in distance._METRICS_NAMES:
            metrics = ", ".join(f"'{m}'" for m in distance._METRICS_NAMES)
            raise ValueError(
                f"Invalid metric '{metric}'. Plese choose from: {metrics}"
            )
        self._metric = metric

    @property
    def metric(self):
        """Which distance metric will be used."""
        pass

    @doc_inherit(SKCDecisionMakerABC._evaluate_data)
    def _evaluate_data(self, matrix, objectives, weights, **kwargs):
        pass


# =============================================================================
# PROBID
# =============================================================================


def probid(matrix, objectives, weights, metric="euclidean", **kwargs):
    """Execute PROBID without any validation."""
    pass


class PROBID(BasePROBID):
    """
    Executes the PROBID method.

    The PROBID method considers a spectrum of ideal solutions and the
    average solution to determine the performance score of each optimal
    solution.
    """

    _method_func = staticmethod(probid)

    @doc_inherit(SKCDecisionMakerABC._make_result)
    def _make_result(self, alternatives, values, extra):
        pass


# =============================================================================
# SimplifiedPROBID
# =============================================================================


def simplifiedprobid(
    matrix, objectives, weights, metric="euclidean", **kwargs
):
    """Execute SimplifiedPROBID without any validation."""
    pass


class SimplifiedPROBID(BasePROBID):
    """
    Executes the SimplifiedPROBID method.

    The SimplifiedPROBID method simplifies PROBID method by using only
    the top and bottom quartiles of ideal solutions.
    """

    _method_func = staticmethod(simplifiedprobid)

    def _evaluate_data(self, matrix, objectives, weights, **kwargs):
        pass

    @doc_inherit(SKCDecisionMakerABC._make_result)
    def _make_result(self, alternatives, values, extra):
        pass
