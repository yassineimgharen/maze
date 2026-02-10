#!/usr/bin/env python3

class ConfigError(Exception):
    """
    Exception raised when configuration is invalid or incomplete.

    Parameters
    ----------
    message : str
        Explanation of the configuration error.
    config :  Config, optional
        The configuration object that caused the error.

    Attributes
    ----------
    message : str
        Explanation of the error.
    config : Config or None
        The problematic configuration object.

    Examples
    --------
    >>> raise ConfigError("Invalid maze dimensions")
    ConfigError: Invalid maze dimensions
    """
    pass
