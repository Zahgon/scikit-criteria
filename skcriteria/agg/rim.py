#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""RIM reference ideal method."""

# =============================================================================
# IMPORTS
# =============================================================================

from ..utils import hidden

with hidden():

    import numpy as np
    import warnings

    from ._agg_base import RankResult, SKCDecisionMakerABC
    from ..core import Objective
    from ..utils import doc_inherit, rank


# =============================================================================
# RIM
# =============================================================================


def _rim_normalize(value, value_range, ref_ideal):
    """
    Normalize a value based on the ideal reference interval and valid range.

    Based on the paper's normalization direction.
    The normalization returns 1.0 if the value is inside
    the reference interval, and decays toward 0.0 when it
    deviates from the ideal, according to its relative distance
    to the boundaries of the valid range.
    """
    range_min, range_max = value_range
    ideal_min, ideal_max = ref_ideal

    if ideal_min <= value <= ideal_max:
        return 1.0
    elif range_min != ideal_min and range_min <= value < ideal_min:
        return 1 - min(abs(value - ideal_min), abs(value - ideal_max)) / abs(
            range_min - ideal_min
        )
    elif ideal_max != range_max and ideal_max < value <= range_max:
        return 1 - min(abs(value - ideal_min), abs(value - ideal_max)) / abs(
            ideal_max - range_max
        )
    raise ValueError(
        f"Value {value} outside normalization range ({range_min}, {range_max})"
    )


def _rim(matrix, weights, ref_ideals, ranges):

    # Normalize the valuation matrix X
    # using the reference ideal and ranges
    # in the sense of the papers RIM
    pass


class RIM(SKCDecisionMakerABC):
    """
    Reference Ideal Method (RIM) for multi-criteria decision analysis.

    RIM ranks alternatives based on their similarity to a user-defined
    *reference ideal region* instead of relying on classical ideal and
    anti-ideal points. This method considers intervals as ideals, allowing
    more flexible and realistic preference modeling.

    The method normalizes the decision matrix values with respect to
    the ideal intervals and the valid ranges of each criterion. Alternatives
    closer to the ideal intervals receive higher scores.

    Parameters
    ----------
    ref_ideals : list of tuple
        Specifies the ideal reference intervals for each criterion.
        Each tuple should be of the form (ideal_min, ideal_max).
        If not provided, the default ideal value for the criteria depends on
        the desired objectives; if it is to be maximized, the highest value
        within the matrix of that criterion will be set as the ideal value,
        and for the criteria to be minimized, the minimum value will be used
        (which generates intervals of length zero).

    ranges : list of tuple
        List of tuples specifying the min and max bounds of each criterion
        Each tuple should be of the form (range_min, range_max).
        If not provided, they are calculated from the maximum
        and minimum values of the decision matrix per criterion.

    References
    ----------
    :cite:p:`cables2016rim`

    """

    _skcriteria_parameters = []

    @doc_inherit(SKCDecisionMakerABC._evaluate_data)
    def _evaluate_data(self, matrix, weights, ref_ideals, ranges, **kwargs):

        pass

    @doc_inherit(SKCDecisionMakerABC._make_result)
    def _make_result(self, alternatives, values, extra):
        pass

    def _validate_ranges(self, matrix, ref_ideals, ranges):
        """Validates the consistency and format of ref_ideals and ranges."""
        pass

    def evaluate(self, dm, *, ref_ideals=None, ranges=None):
        """Validate the decision matrix and calculate a ranking.

        If `ref_ideals` or `ranges` are not provided, default values will be
        automatically inferred:

        - If `ref_ideals` is None, an interval of length zero is created using
          the column-wise maximum (for MAX objectives) or minimum (for MIN
          objectives) from the decision matrix.

        - If `ranges` is None, the valid range for each criterion is set to
          the minimum and maximum values of the corresponding column.

        Parameters
        ----------
        dm : DecisionMatrix
            Decision matrix to evaluate.
        ref_ideals : array-like of tuple, optional
            Reference ideal intervals (per criterion), where each tuple
            defines (ideal_min, ideal_max). If None, a degenerate interval
            is used based on the objectives.
        ranges : array-like of tuple, optional
            Ranges (min, max) for each criterion. If None, calculated
            from column-wise min and max values.

        Warnings
        --------
        UserWarning
            If `ref_ideals` or `ranges` are not provided, default values are
            inferred from the decision matrix.

        Returns
        -------
        :py:class:`skcriteria.data.RankResult`
            Ranking.
        """
        pass
