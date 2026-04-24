#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""SPOTIS method."""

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
# SPOTIS
# =============================================================================


def spotis(matrix, weights, bounds, isp):
    """Execute SPOTIS method."""
    pass


class SPOTIS(SKCDecisionMakerABC):
    r"""The Stable Preference Ordering Towards Ideal Solution (SPOTIS) method.

    The SPOTIS method is a multi-criteria decision analysis method that is
    exempt of rank reversal. The method is rank reversal free because the
    preference ordering established from the score matrix of the MCDM problem
    does not require relative comparisons between the alternatives, but only
    comparisons with respect to the ideal solution (ISP) chosen by the
    MCDM designer.

    References
    ----------
    :cite:p:`dezert2020spotis`
    """

    _skcriteria_parameters = []

    @doc_inherit(SKCDecisionMakerABC._evaluate_data)
    def _evaluate_data(self, matrix, weights, bounds, isp, **kwargs):
        pass

    def evaluate(self, dm, *, bounds=None, isp=None):
        """Validate the decision matrix and calculate a ranking.

        Parameters
        ----------
        dm: :py:class:`skcriteria.data.DecisionMatrix`
            Decision matrix on which the ranking will be calculated.
        bounds: array-like, optional
            The bounds of the problem. If not provided, they will be calculated
            from the matrix.
        isp: array-like, optional
            The ideal solution point (ISP), if not provided, it will be
            calculated from the bounds.

        Raises
        ------
        ValueError:
            - If bounds are provided and the matrix has values out of the
            bounds.
            - If ISP is provided and the ISP has values out of the bounds
            (either given or calculated from the matrix).
            - If bounds or ISP have an invalid shape.

        Returns
        -------
        :py:class:`skcriteria.data.RankResult`
            Ranking.

        """
        pass

    @doc_inherit(SKCDecisionMakerABC._make_result)
    def _make_result(self, alternatives, values, extra):
        pass

    def _bounds_from_matrix(self, matrix):
        """Calculate the bounds of the problem from the matrix."""
        pass

    def _isp_from_bounds(self, bounds, objectives):
        """Calculate the reference or nominal Ideal Solution Point (ISP) \
        from the bounds and objectives."""
        pass

    def _validate_bounds(self, bounds, matrix):
        pass

    def _validate_isp(self, isp, bounds):
        pass
