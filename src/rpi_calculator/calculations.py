"""
RPI (Ratings Percentage Index) calculations.

This module provides comprehensive RPI calculation utilities including
win percentage, opponents' win percentage, and opponents' opponents' win percentage.
"""

import logging
from typing import List, Optional, Dict, Any
from sports_analytics_core.models import Match
from sports_analytics_core.utils import (
    calculate_win_percentage,
    get_opponents,
    get_meeting_count,
)

logger = logging.getLogger(__name__)


class RPICalculationError(Exception):
    """Exception raised when RPI calculation errors occur."""
    
    def __init__(self, message: str, context: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.context = context or {}


def calculate_wp(
    matches: List[Match], 
    target_team: str, 
    skip_team: Optional[str] = None,
    ndigits: int = 2
) -> float:
    """
    Calculate Win Percentage (WP) for a team.
    
    Args:
        matches: List of matches to analyze
        target_team: Name of the team to calculate for
        skip_team: Optional team name to skip in calculations
        ndigits: Number of decimal places to round to
        
    Returns:
        Win percentage as a decimal (0.0 to 1.0)
        
    Raises:
        RPICalculationError: If calculation fails
    """
    try:
        if not target_team or not target_team.strip():
            raise RPICalculationError("Target team name cannot be empty")
        
        target_team = target_team.strip()
        wp = calculate_win_percentage(matches, target_team, skip_team)
        rounded_wp = round(wp, ndigits)
        
        logger.info(f"Team {target_team} WP: {rounded_wp:.{ndigits}f}")
        return rounded_wp
        
    except Exception as e:
        logger.error(f"Error calculating WP for {target_team}: {e}")
        raise RPICalculationError(f"Failed to calculate WP: {e}")


def calculate_owp(
    matches: List[Match], 
    target_team: str,
    ndigits: int = 2
) -> float:
    """
    Calculate Opponents' Win Percentage (OWP) for a team.
    
    Args:
        matches: List of matches to analyze
        target_team: Name of the team to calculate for
        ndigits: Number of decimal places to round to
        
    Returns:
        Opponents' win percentage as a decimal (0.0 to 1.0)
        
    Raises:
        RPICalculationError: If calculation fails
    """
    try:
        if not target_team or not target_team.strip():
            raise RPICalculationError("Target team name cannot be empty")
        
        target_team = target_team.strip()
        opponents = get_opponents(matches, target_team)
        
        if not opponents:
            logger.warning(f"No opponents found for team {target_team}")
            return 0.0
        
        # Calculate win percentage for each opponent
        opponent_wps = []
        for opponent in opponents:
            try:
                # Calculate opponent's WP excluding games against target team
                opponent_wp = calculate_win_percentage(matches, opponent, target_team)
                opponent_wps.append(opponent_wp)
                logger.debug(f"Opponent {opponent} WP: {opponent_wp:.3f}")
            except Exception as e:
                logger.warning(f"Error calculating WP for opponent {opponent}: {e}")
                # Use 0.5 as default for problematic opponents
                opponent_wps.append(0.5)
        
        # Calculate average OWP
        owp = sum(opponent_wps) / len(opponent_wps)
        rounded_owp = round(owp, ndigits)
        
        logger.info(f"Team {target_team} OWP: {rounded_owp:.{ndigits}f} (from {len(opponents)} opponents)")
        return rounded_owp
        
    except Exception as e:
        logger.error(f"Error calculating OWP for {target_team}: {e}")
        raise RPICalculationError(f"Failed to calculate OWP: {e}")


def calculate_oowp(
    matches: List[Match], 
    target_team: str,
    ndigits: int = 2
) -> float:
    """
    Calculate Opponents' Opponents' Win Percentage (OOWP) for a team.
    
    Args:
        matches: List of matches to analyze
        target_team: Name of the team to calculate for
        ndigits: Number of decimal places to round to
        
    Returns:
        Opponents' opponents' win percentage as a decimal (0.0 to 1.0)
        
    Raises:
        RPICalculationError: If calculation fails
    """
    try:
        if not target_team or not target_team.strip():
            raise RPICalculationError("Target team name cannot be empty")
        
        target_team = target_team.strip()
        opponents = get_opponents(matches, target_team)
        
        if not opponents:
            logger.warning(f"No opponents found for team {target_team}")
            return 0.0
        
        # Calculate OWP for each opponent
        opponent_owps = []
        for opponent in opponents:
            try:
                opponent_owp = calculate_owp(matches, opponent, ndigits=3)
                opponent_owps.append(opponent_owp)
                logger.debug(f"Opponent {opponent} OWP: {opponent_owp:.3f}")
            except Exception as e:
                logger.warning(f"Error calculating OWP for opponent {opponent}: {e}")
                # Use 0.5 as default for problematic opponents
                opponent_owps.append(0.5)
        
        # Calculate average OOWP
        oowp = sum(opponent_owps) / len(opponent_owps)
        rounded_oowp = round(oowp, ndigits)
        
        logger.info(f"Team {target_team} OOWP: {rounded_oowp:.{ndigits}f} (from {len(opponents)} opponents)")
        return rounded_oowp
        
    except Exception as e:
        logger.error(f"Error calculating OOWP for {target_team}: {e}")
        raise RPICalculationError(f"Failed to calculate OOWP: {e}")


def calculate_rpi(
    matches: List[Match], 
    target_team: str, 
    skip_team: Optional[str] = None,
    ndigits: int = 2
) -> float:
    """
    Calculate RPI (Ratings Percentage Index) for a team.
    
    The RPI formula is: RPI = (0.25 × WP) + (0.50 × OWP) + (0.25 × OOWP)
    
    Args:
        matches: List of matches to analyze
        target_team: Name of the team to calculate for
        skip_team: Optional team name to skip in calculations
        ndigits: Number of decimal places to round to
        
    Returns:
        RPI value as a decimal (0.0 to 1.0)
        
    Raises:
        RPICalculationError: If calculation fails
    """
    try:
        if not target_team or not target_team.strip():
            raise RPICalculationError("Target team name cannot be empty")
        
        target_team = target_team.strip()
        
        # Calculate the three components
        wp = calculate_wp(matches, target_team, skip_team, ndigits=3)
        owp = calculate_owp(matches, target_team, ndigits=3)
        oowp = calculate_oowp(matches, target_team, ndigits=3)
        
        # Apply RPI formula
        rpi = (0.25 * wp) + (0.50 * owp) + (0.25 * oowp)
        rounded_rpi = round(rpi, ndigits)
        
        logger.info(
            f"Team {target_team} RPI: {rounded_rpi:.{ndigits}f} "
            f"(WP: {wp:.3f}, OWP: {owp:.3f}, OOWP: {oowp:.3f})"
        )
        
        return rounded_rpi
        
    except Exception as e:
        logger.error(f"Error calculating RPI for {target_team}: {e}")
        raise RPICalculationError(f"Failed to calculate RPI: {e}")


def calculate_rpi_for_multiple_teams(
    matches: List[Match],
    teams: List[str],
    skip_team: Optional[str] = None,
    ndigits: int = 2
) -> Dict[str, float]:
    """
    Calculate RPI for multiple teams.
    
    Args:
        matches: List of matches to analyze
        teams: List of team names to calculate RPI for
        skip_team: Optional team name to skip in calculations
        ndigits: Number of decimal places to round to
        
    Returns:
        Dictionary mapping team names to RPI values
        
    Raises:
        RPICalculationError: If calculation fails
    """
    try:
        if not teams:
            raise RPICalculationError("No teams provided for RPI calculation")
        
        results = {}
        
        for team in teams:
            try:
                rpi = calculate_rpi(matches, team, skip_team, ndigits)
                results[team] = rpi
            except Exception as e:
                logger.error(f"Error calculating RPI for {team}: {e}")
                results[team] = 0.0  # Default value for failed calculations
        
        # Sort by RPI value (descending)
        sorted_results = dict(sorted(results.items(), key=lambda x: x[1], reverse=True))
        
        logger.info(f"Calculated RPI for {len(teams)} teams")
        return sorted_results
        
    except Exception as e:
        logger.error(f"Error calculating RPI for multiple teams: {e}")
        raise RPICalculationError(f"Failed to calculate RPI for multiple teams: {e}")


def validate_rpi_components(
    wp: float, 
    owp: float, 
    oowp: float
) -> bool:
    """
    Validate RPI component values.
    
    Args:
        wp: Win percentage
        owp: Opponents' win percentage
        oowp: Opponents' opponents' win percentage
        
    Returns:
        True if all components are valid
        
    Raises:
        RPICalculationError: If components are invalid
    """
    try:
        # Check if values are within valid range [0, 1]
        for name, value in [("WP", wp), ("OWP", owp), ("OOWP", oowp)]:
            if not 0.0 <= value <= 1.0:
                raise RPICalculationError(f"{name} value {value} is outside valid range [0, 1]")
        
        # Check if values are numbers
        for name, value in [("WP", wp), ("OWP", owp), ("OOWP", oowp)]:
            if not isinstance(value, (int, float)):
                raise RPICalculationError(f"{name} value {value} is not a number")
        
        logger.debug("RPI components validation passed")
        return True
        
    except Exception as e:
        logger.error(f"RPI components validation failed: {e}")
        raise RPICalculationError(f"RPI components validation failed: {e}") 