"""Documentation about museborg."""

import logging
from importlib.metadata import version

logging.getLogger(__name__).addHandler(logging.NullHandler())

__author__ = "Lourens Veen"
__email__ = "l.veen@esciencecenter.nl"
__version__ = version("museborg")
