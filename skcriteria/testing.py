#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""Public testing utility functions.

This module exposes "assert" functions which facilitate the comparison in a
testing environment of objects created in skcriteria.

The functionalities are extensions of those present in "pandas.testing" and
"numpy.testing".

"""

# =============================================================================
# IMPORTS
# =============================================================================

from .utils import hidden

with hidden():
    from .agg import ResultABC
    from .core import DecisionMatrix
    from .cmp import RanksComparator


# =============================================================================
# CONSTANTS
# =============================================================================


def _assert(cond, err_msg):
    """Asserts that a condition is true, otherwise raises an AssertionError \
    with a specified error message.

    This function exists to prevent asserts from being turned off with a
    "python -O."

    Parameters
    ----------
    cond : bool
        The condition to be evaluated.
    err_msg : str
        The error message to be raised if the condition is false.

    """
    pass


def assert_dmatrix_equals(left, right, **diff_kws):
    """Asserts that two DecisionMatrix objects are equal by comparing \
    their attributes with some tolerance.

    Parameters
    ----------
    left : DecisionMatrix
        The first DecisionMatrix object to compare.
    right : DecisionMatrix
        The second DecisionMatrix object to compare.
    **diff_kws : dict
        Additional keyword arguments to pass to the `DecisionMatrix.diff`
        method.

    Raises
    ------
    AssertionError
        If the two DecisionMatrix objects are not equal.

    """
    pass


def assert_result_equals(left, right, **diff_kws):
    """Asserts that two results objects are equal by comparing their \
    attributes with some tolerance.

    Parameters
    ----------
    left : skcriteria.agg.ResultABC
        The left result to compare.
    right : skcriteria.agg.ResultABC
        The right result to compare.
    **diff_kws : dict
        Optional keyword arguments to pass to the result `diff` method.

    Raises
    ------
    AssertionError if the two results are not equal.

    """
    pass


def assert_rcmp_equals(left, right, **diff_kws):
    """Asserts that the left and right RankComparator objects are equal \
    by comparing their attributes with some tolerance.

    Parameters
    ----------
    left : RanksComparator
        The left object to compare.
    right : Any
        The right object to compare.
    **diff_kws : keyword arguments
        Additional keyword arguments to pass to the `diff` method.

    Raises
    ------
    AssertionError
        If the left object is not an instance of RanksComparator.
    AssertionError
        If the right object is not an instance of RanksComparator.
    AssertionError
        If the left and right objects have different lengths.
    AssertionError
        If the ranks at any index of the left and right objects are not
        equal.

    """
    pass
