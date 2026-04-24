#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""Tie breaker estrategies for eliminating ties in rankings."""

# =============================================================================
# IMPORTS
# =============================================================================

import warnings

import numpy as np

import pandas as pd

from .agg import RankResult
from .core import SKCMethodABC
from .utils.bunch import Bunch

# =============================================================================
# WARNINGS
# =============================================================================


class TieUnresolvedWarning(UserWarning):
    """Warning for when ties remain unresolved after a tie-breaker is \
    applied."""

    pass


# =============================================================================
# CLASS
# =============================================================================


class FallbackTieBreaker(SKCMethodABC):
    """Decision maker that breaks ties in rankings using a fallback \
    decision maker.

    This class takes a primary decision maker that may produce tied rankings
    and uses a fallback decision maker to break those ties. If the fallback
    decision maker also produces ties and force=True, it uses the
    :py:attr:`~skcriteria.agg.RankResult.untied_rank_`
    property to ensure a complete ranking without ties.

    Parameters
    ----------
    dmaker : decision maker
        Primary decision maker that implements the `evaluate()` method.
        This decision maker may produce rankings with ties.

    untier : decision maker
        Fallback decision maker used to break ties. It will be applied only
        to the tied alternatives from the primary decision maker.

    force : bool, default True
        If True, when the fallback decision maker also produces ties, uses
        the :py:attr:`~skcriteria.agg.RankResult.untied_rank_` property to
        force a complete ranking without ties.
        If False, allows the final ranking to have ties if the fallback fails
        to break them completely.

    Examples
    --------
    >>> from skcriteria import mkdm
    >>> from skcriteria.agg import simple
    >>>
    >>> # Create a decision matrix
    >>> dm = mkdm([[1, 2], [3, 4]], [1, 1], ["max", "max"])
    >>>
    >>> # Primary decision maker
    >>> primary = simple.WeightedSum()
    >>>
    >>> # Fallback decision maker for tie breaking
    >>> fallback = simple.WeightedProduct()
    >>>
    >>> # Create fallback tie breaker
    >>> tie_breaker = FallbackTieBreaker(primary, fallback)
    >>>
    >>> # Evaluate
    >>> result = tie_breaker.evaluate(dm)
    """

    _skcriteria_dm_type = "fallback_tie_breaker"
    _skcriteria_parameters = ["dmaker", "untier", "force"]

    def __init__(self, dmaker, untier, *, force=True):
        # Validate that both decision makers implement the evaluate method
        if not (hasattr(dmaker, "evaluate") and callable(dmaker.evaluate)):
            raise TypeError("'dmaker' must implement 'evaluate()' method")
        if not (hasattr(untier, "evaluate") and callable(untier.evaluate)):
            raise TypeError("'untier' must implement 'evaluate()' method")

        self._dmaker = dmaker
        self._untier = untier
        self._force = bool(force)

    def __repr__(self):
        """Return string representation of the FallbackTieBreaker instance.

        Returns
        -------
        str
            String representation showing the primary decision maker,
            fallback decision maker, and force parameter.
        """
        name = self.get_method_name()
        dec_repr = repr(self._dmaker)
        untier_repr = repr(self._untier)
        force = self._force
        return (
            f"<{name} dmaker={dec_repr}, untier={untier_repr}, force={force}>"
        )

    # PROPERTIES ==============================================================

    @property
    def dmaker(self):
        """Primary decision maker.

        Returns
        -------
        decision maker
            The primary decision maker instance used for initial ranking.
        """
        pass

    @property
    def untier(self):
        """Fallback decision maker for breaking ties.

        Returns
        -------
        decision maker
            The fallback decision maker instance used to break ties
            from the primary decision maker.
        """
        pass

    @property
    def force(self):
        """Whether to force complete untying using \
        :py:attr:`~skcriteria.agg.RankResult.untied_rank_`.

        Returns
        -------
        bool
            True if forced untying is enabled, False otherwise.
        """
        pass

    # LOGIC ===================================================================

    def _generate_tied_groups(self, orank):
        """Generate groups of alternatives that share the same rank value.

        This method identifies all alternatives that have tied rankings
        and yields them grouped by their rank value.

        Parameters
        ----------
        orank : RankResult
            Original ranking result from the primary decision maker.

        Yields
        ------
        tuple of (int, list)
            A tuple containing the rank value and a list of alternatives
            that share that rank.
        """
        pass

    def _get_relative_rank_series(self, dm, alts, untier, last_assigned_rank):
        """Calculate relative ranks for a group of tied alternatives.

        For a given group of tied alternatives, this method either assigns
        the next sequential rank (if only one alternative) or uses the
        fallback decision maker to break ties within the group.

        Parameters
        ----------
        dm : DecisionMatrix
            The decision matrix containing all alternatives and criteria.
        alts : list
            List of alternative indices that are tied.
        untier : decision maker
            The fallback decision maker to use for breaking ties.
        last_assigned_rank : int
            The last rank value that was assigned to maintain sequential
            ranking.

        Returns
        -------
        pandas.Series
            Series containing the relative ranks for the tied alternatives,
            indexed by alternative names.
        """
        pass

    def _get_rank_method_name(self, orank, untier):
        """Construct the method name for the tie-broken ranking.

        Creates a descriptive method name that shows both the original
        ranking method and the fallback method used for tie breaking.

        Parameters
        ----------
        orank : RankResult
            Original ranking result containing the method name.
        untier : decision maker
            The fallback decision maker instance.

        Returns
        -------
        str
            Formatted method name showing the combination of methods used.
        """
        pass

    def _patch_extra(self, orank, untier, forced):
        """Create enhanced metadata dictionary for the tie-broken result.

        Combines the original ranking metadata with additional information
        about the tie-breaking process.

        Parameters
        ----------
        orank : RankResult
            Original ranking result containing existing metadata.
        untier : decision maker
            The fallback decision maker instance.
        forced : bool
            Whether forced untying was applied to eliminate remaining ties.

        Returns
        -------
        dict
            Enhanced metadata dictionary containing original information
            plus tie-breaking details.
        """
        pass

    def evaluate(self, dm):
        """Evaluate the decision matrix using the fallback tie-breaking \
        approach.

        This method first applies the primary decision maker to get an initial
        ranking. If ties exist, it systematically applies the fallback decision
        maker to each group of tied alternatives to break the ties.

        Parameters
        ----------
        dm : DecisionMatrix
            Decision matrix to evaluate containing alternatives and criteria.

        Returns
        -------
        result : skcriteria.agg.RankResult
            Ranking result with ties broken using the fallback decision maker.
            If force=True and ties still remain, uses
            :py:attr:`~skcriteria.agg.RankResult.untied_rank_` to ensure
            a complete ranking without any ties.
        """
        pass
