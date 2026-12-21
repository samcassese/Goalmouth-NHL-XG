import pandas as pd
import numpy as np


def load_shots(path: str) -> pd.DataFrame:
    """
    Takes in a path to a CSV file containing shot data and returns a
    DataFrame containing only non-playoff, non-empty net shots.
    """
    shots = pd.read_csv(path)
    shots = shots[(shots['isPlayoffGame'] == 0) &
                  (shots['shotOnEmptyNet'] == 0) &
                  ~((shots['xCord'] == 0) &
                    (shots['yCord'] == 0))].copy()
    return shots


def flip_shots(shots: pd.DataFrame) -> pd.DataFrame:
    """
    Takes in a DataFrame of shots and flips the coordinates for shots
    based on team's typical side to ensure all shots are represented as
    if taken towards the right net. Adds a distance column and returns
    a DataFrame with flipped coordinates.
    """
    flipped_shots = shots.copy()
    typical_x = flipped_shots.groupby(
        ['game_id', 'period', 'isHomeTeam']
    )['arenaAdjustedXCord'].transform('median')
    attacking_left = typical_x < 0
    flipped_shots['x'] = np.where(attacking_left,
                                  -flipped_shots['arenaAdjustedXCord'],
                                  flipped_shots['arenaAdjustedXCord'])
    flipped_shots['y'] = np.where(attacking_left,
                                  -flipped_shots['arenaAdjustedYCord'],
                                  flipped_shots['arenaAdjustedYCord'])
    # Distance from (x, y) to the net at (89, 0)
    flipped_shots['distance'] = np.sqrt(
        (flipped_shots['x'] - 89)**2 + flipped_shots['y']**2
    )
    return flipped_shots
