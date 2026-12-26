"""Decorators for interfaces.

This module defines the decorators used to identify and configure museborg interfaces.
"""


def interface(cls: type) -> type:
    """Designate a class as a museborg interface."""
    return cls
