"""
RPI Calculator - RPI (Ratings Percentage Index) calculation utilities.

This package provides RPI calculation utilities for sports analytics,
built on top of the sports-analytics-core foundation.
"""

__version__ = "0.1.0"

from .calculations import (
    calculate_rpi,
    calculate_wp,
    calculate_owp,
    calculate_oowp,
)

__all__ = [
    "calculate_rpi",
    "calculate_wp", 
    "calculate_owp",
    "calculate_oowp",
] 