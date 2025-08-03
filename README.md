# RPI Calculator

RPI (Ratings Percentage Index) calculation utilities for sports analytics.

## Features

- **RPI Calculations**: Complete RPI formula implementation
- **Win Percentage**: Team win percentage calculations
- **Opponent Strength**: Opponents' win percentage calculations
- **CLI Interface**: Command-line interface for RPI calculations
- **Type Safety**: Full type hints and validation
- **Extensible**: Built on sports-analytics-core foundation
- **Comprehensive Testing**: Full test coverage with pytest-bdd

## Installation

```bash
pip install rpi-calculator
```

## Quick Start

### Python API

```python
from rpi_calculator.calculations import calculate_rpi
from sports_analytics_core.models import Match, GameState

# Create sample matches
matches = [
    Match(
        home_team="Team A",
        away_team="Team B",
        home_score=2,
        away_score=1,
        start_date="2024-01-15",
        start_time="19:00",
        game_state=GameState.FINAL
    ),
    Match(
        home_team="Team A",
        away_team="Team C",
        home_score=1,
        away_score=1,
        start_date="2024-01-16",
        start_time="20:00",
        game_state=GameState.FINAL
    ),
    Match(
        home_team="Team B",
        away_team="Team C",
        home_score=0,
        away_score=2,
        start_date="2024-01-17",
        start_time="21:00",
        game_state=GameState.FINAL
    )
]

# Calculate RPI for a team
rpi_value = calculate_rpi(matches, "Team A")
print(f"Team A RPI: {rpi_value:.3f}")

# Calculate RPI components
from rpi_calculator.calculations import calculate_wp, calculate_owp, calculate_oowp

wp = calculate_wp(matches, "Team A")
owp = calculate_owp(matches, "Team A")
oowp = calculate_oowp(matches, "Team A")

print(f"Team A - WP: {wp:.3f}, OWP: {owp:.3f}, OOWP: {oowp:.3f}")
```

### Command Line Interface

```bash
# Calculate RPI from CSV file
rpi-calc calculate --team "Team A" --input matches.csv --output rpi_results.csv

# Calculate RPI with custom parameters
rpi-calc calculate --team "Team A" --input matches.csv --skip-team "Team B" --digits 4

# Calculate RPI for multiple teams
rpi-calc calculate --teams "Team A,Team B,Team C" --input matches.csv --output rankings.csv

# Show RPI formula explanation
rpi-calc explain
```

## RPI Formula

The RPI formula consists of three components:

1. **WP (Win Percentage)**: 25% weight
2. **OWP (Opponents' Win Percentage)**: 50% weight  
3. **OOWP (Opponents' Opponents' Win Percentage)**: 25% weight

```
RPI = (0.25 × WP) + (0.50 × OWP) + (0.25 × OOWP)
```

### Component Calculations

#### Win Percentage (WP)
- Calculates the team's win percentage
- Formula: `Wins / (Wins + Losses + Draws)`
- Weight: 25%

#### Opponents' Win Percentage (OWP)
- Calculates the average win percentage of all opponents
- Excludes games against the target team
- Weight: 50%

#### Opponents' Opponents' Win Percentage (OOWP)
- Calculates the average OWP of all opponents
- Provides strength of schedule measure
- Weight: 25%

## Advanced Usage

### Multiple Team Calculations

```python
from rpi_calculator.calculations import calculate_rpi_for_multiple_teams

# Calculate RPI for multiple teams
teams = ["Team A", "Team B", "Team C"]
results = calculate_rpi_for_multiple_teams(matches, teams)

# Results are sorted by RPI (descending)
for team, rpi in results.items():
    print(f"{team}: {rpi:.3f}")
```

### Custom Precision

```python
# Calculate with custom decimal places
rpi = calculate_rpi(matches, "Team A", ndigits=4)
print(f"RPI: {rpi:.4f}")
```

### Skip Team Calculations

```python
# Calculate RPI excluding games against a specific team
rpi = calculate_rpi(matches, "Team A", skip_team="Team B")
print(f"RPI (excluding Team B): {rpi:.3f}")
```

## CLI Reference

### `rpi-calc calculate`

Calculate RPI for one or more teams.

**Options:**
- `--team`: Single team name
- `--teams`: Comma-separated list of team names
- `--input`: Input CSV file path
- `--output`: Output CSV file path
- `--skip-team`: Team to skip in calculations
- `--digits`: Number of decimal places (default: 2)

**Examples:**
```bash
# Single team
rpi-calc calculate --team "Team A" --input matches.csv

# Multiple teams
rpi-calc calculate --teams "Team A,Team B,Team C" --input matches.csv --output rankings.csv

# With custom parameters
rpi-calc calculate --team "Team A" --input matches.csv --skip-team "Team B" --digits 4
```

### `rpi-calc explain`

Show detailed explanation of RPI formula and components.

```bash
rpi-calc explain
```

### `rpi-calc validate`

Validate RPI components and calculations.

```bash
rpi-calc validate --team "Team A" --input matches.csv
```

## CSV Format

The CLI expects CSV files with the following columns:

```csv
home_team,away_team,home_score,away_score,start_date,start_time,game_state
Team A,Team B,2,1,2024-01-15,19:00,final
Team A,Team C,1,1,2024-01-16,20:00,final
Team B,Team C,0,2,2024-01-17,21:00,final
```

**Required Columns:**
- `home_team`: Home team name
- `away_team`: Away team name
- `home_score`: Home team score
- `away_score`: Away team score
- `start_date`: Match date (YYYY-MM-DD)
- `start_time`: Match time (HH:MM)
- `game_state`: Game state (pre, live, final)

## API Reference

### Core Functions

#### `calculate_rpi(matches, target_team, skip_team=None, ndigits=2)`

Calculate RPI for a team.

**Parameters:**
- `matches`: List of Match objects
- `target_team`: Team name to calculate for
- `skip_team`: Optional team to skip in calculations
- `ndigits`: Number of decimal places

**Returns:**
- `float`: RPI value (0.0 to 1.0)

#### `calculate_wp(matches, target_team, skip_team=None, ndigits=2)`

Calculate Win Percentage for a team.

**Parameters:**
- `matches`: List of Match objects
- `target_team`: Team name to calculate for
- `skip_team`: Optional team to skip in calculations
- `ndigits`: Number of decimal places

**Returns:**
- `float`: Win percentage (0.0 to 1.0)

#### `calculate_owp(matches, target_team, ndigits=2)`

Calculate Opponents' Win Percentage for a team.

**Parameters:**
- `matches`: List of Match objects
- `target_team`: Team name to calculate for
- `ndigits`: Number of decimal places

**Returns:**
- `float`: Opponents' win percentage (0.0 to 1.0)

#### `calculate_oowp(matches, target_team, ndigits=2)`

Calculate Opponents' Opponents' Win Percentage for a team.

**Parameters:**
- `matches`: List of Match objects
- `target_team`: Team name to calculate for
- `ndigits`: Number of decimal places

**Returns:**
- `float`: Opponents' opponents' win percentage (0.0 to 1.0)

#### `calculate_rpi_for_multiple_teams(matches, teams, skip_team=None, ndigits=2)`

Calculate RPI for multiple teams.

**Parameters:**
- `matches`: List of Match objects
- `teams`: List of team names
- `skip_team`: Optional team to skip in calculations
- `ndigits`: Number of decimal places

**Returns:**
- `Dict[str, float]`: Dictionary mapping team names to RPI values

#### `validate_rpi_components(wp, owp, oowp)`

Validate RPI component values.

**Parameters:**
- `wp`: Win percentage
- `owp`: Opponents' win percentage
- `oowp`: Opponents' opponents' win percentage

**Returns:**
- `bool`: True if components are valid

**Raises:**
- `RPICalculationError`: If components are invalid

## Error Handling

The package provides comprehensive error handling:

### `RPICalculationError`

Raised when RPI calculation errors occur.

```python
from rpi_calculator.calculations import calculate_rpi, RPICalculationError

try:
    rpi = calculate_rpi(matches, "Team A")
except RPICalculationError as e:
    print(f"RPI calculation failed: {e}")
    print(f"Context: {e.context}")
```

## Examples

### Complete RPI Analysis

```python
from rpi_calculator.calculations import (
    calculate_rpi, calculate_wp, calculate_owp, calculate_oowp
)
from sports_analytics_core.models import Match, GameState

# Create comprehensive match data
matches = [
    # Team A games
    Match("Team A", "Team B", 2, 1, "2024-01-15", "19:00", GameState.FINAL),
    Match("Team A", "Team C", 1, 1, "2024-01-16", "20:00", GameState.FINAL),
    Match("Team A", "Team D", 3, 0, "2024-01-17", "21:00", GameState.FINAL),
    
    # Team B games
    Match("Team B", "Team C", 0, 2, "2024-01-18", "19:00", GameState.FINAL),
    Match("Team B", "Team D", 1, 1, "2024-01-19", "20:00", GameState.FINAL),
    
    # Team C games
    Match("Team C", "Team D", 2, 0, "2024-01-20", "21:00", GameState.FINAL),
]

# Calculate RPI for Team A
rpi = calculate_rpi(matches, "Team A")
wp = calculate_wp(matches, "Team A")
owp = calculate_owp(matches, "Team A")
oowp = calculate_oowp(matches, "Team A")

print(f"Team A RPI Analysis:")
print(f"  RPI: {rpi:.3f}")
print(f"  WP: {wp:.3f}")
print(f"  OWP: {owp:.3f}")
print(f"  OOWP: {oowp:.3f}")
```

## Development

### Setup

```bash
git clone <repository>
cd rpi-calculator
pip install -e ".[dev]"
```

### Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=rpi_calculator

# Run specific test file
pytest tests/test_calculations/
```

### Code Quality

```bash
# Format code
black src tests

# Type checking
mypy src

# Linting
flake8 src
```

### Building

```bash
# Build package
python -m build

# Install in development mode
pip install -e .
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Changelog

### 0.1.0
- Initial release
- Complete RPI formula implementation
- Win percentage calculations
- Opponents' win percentage calculations
- CLI interface
- Full type hints and validation
- Comprehensive test coverage 