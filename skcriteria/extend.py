#!/usr/bin/env python
# -*- coding: utf-8 -*-
# License: BSD-3 (https://tldrlegal.com/license/bsd-3-clause-license-(revised))
# Copyright (c) 2016-2021, Cabral, Juan; Luczywo, Nadia
# Copyright (c) 2022-2025 QuatroPe
# All rights reserved.

# =============================================================================
# DOCS
# =============================================================================

"""Functionalities for the user's extension of scikit-criteria.

This module introduces decorators that enable the creation of aggregation and
transformation models using only functions.

It is important to note that models created with these decorators are much less
flexible than those created using inheritance and lack certain properties of
real objects.

"""

# =============================================================================
# IMPORTS
# =============================================================================ç
from .utils import hidden

with hidden():
    import inspect
    import warnings

    from .agg import RankResult, SKCDecisionMakerABC
    from .preprocessing import SKCTransformerABC
    from .utils import doc_inherit

# =============================================================================
# CONSTANTS
# =============================================================================

_MODEL_PARAMETERS = (
    "matrix",
    "objectives",
    "weights",
    "dtypes",
    "alternatives",
    "criteria",
    "hparams",
)


# =============================================================================
# WARNINGS
# =============================================================================


class NonStandardNameWarning(UserWarning):
    """Custom warning class to indicate that a name does not follow a \
    specific standard.

    This warning is raised when a given name does not adhere to the specified
    naming convention.

    """


warnings.simplefilter("always", NonStandardNameWarning)

# =============================================================================
# LOGIC
# =============================================================================


def _create_init_signature(kwargs):
    """Create an initialization signature for a class based on the provided \
    keyword arguments."""
    pass


def _check_model_CapWords_convention_name(model_name):
    """Check if a model name follows the 'CapWords' convention and issue a \
    warning if not."""
    pass


def _check_function_parameters(func):
    """Raise a type error if a function has invalid parameters according to a \
    predefined set."""
    pass


def mkagg(maybe_func=None, **hparams):
    """Decorator factory function for creating aggregation classes.

    Parameters
    ----------
    maybe_func : callable, optional
        Optional aggregation function to be wrapped into a class. If provided,
        the decorator is applied immediately.

        The decorated function should receive the parameters 'matrix',
        'objectives', 'weights', 'dtypes', 'alternatives', 'criteria',
        'hparams', or kwargs.

        Additionally, it should return an array with rankings for each
        alternative and an optional dictionary with calculations that you wish
        to store in the 'extra' attribute of the ranking."

    **hparams : keyword arguments
        Hyperparameters specific to the aggregation function.

    Returns
    -------
    Agg : class or decorator
        Aggregation class decorator or Aggregatio model with added
        functionality.

    Notes
    -----
    This decorator is designed for creating aggregation model from aggregation
    functions. It provides an interface for creating aggregated
    decision-making models.

    Examples
    --------
    >>> @mkagg
    >>> def MyAgg(**kwargs):
    >>>     # Implementation of the aggregation function

    The above example will create an aggregation class with the name 'MyAgg'
    based on the provided aggregation function.

    >>> @mkagg(foo=1)
    >>> def MyAgg(**kwargs):
    >>>     # Implementation of the aggregation function

    The above example will create an aggregation class with the specified
    hyperparameter 'foo' and the name 'MyAgg'.

    """
    pass


def mktransformer(maybe_func=None, **hparams):
    """Decorator factory function for creating transformation classes.

    Parameters
    ----------
    maybe_func : callable, optional
        Optional transformation function to be wrapped into a class. If
        provided, the decorator is applied immediately.

        The decorated function should receive the parameters 'matrix',
        'objectives', 'weights', 'dtypes', 'alternatives', 'criteria',
        'hparams', or kwargs.

        In addition, it must return a dictionary whose keys are some
        as the received parameters (including the keys in 'kwargs').
        These values replace those of the original array.
        If you return 'hparams,' the transformer will ignore it.

        If you want the transformer to infer the types again, return
        `dtypes` with value `None`.

        It is the function's responsibility to maintain compatibility.

    **hparams : keyword arguments
        Hyperparameters specific to the transformation function.

    Returns
    -------
    Trans : class or decorator
        Transformation class decorator or Transformation model with added
        functionality.

    Notes
    -----
    This decorator is designed for creating transformation models from
    transformation functions. It provides an interface for creating transformed
    decision-making models.

    Examples
    --------
    >>> @mktrans
    >>> def MyTrans(**kwargs):
    >>>     # Implementation of the transformation function
    >>>     pass

    The above example will create a transformation class with the name
    'MyTrans' based on the provided transformation function.

    >>> @mktrans(foo=1)
    >>> def MyTrans(**kwargs):
    >>>     # Implementation of the transformation function
    >>>     pass

    The above example will create a transformation class with the specified
    hyperparameter 'foo' and the name 'MyTrans'.
    """
    pass
