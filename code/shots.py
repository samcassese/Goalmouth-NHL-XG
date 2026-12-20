import pandas as pd
import numpy as np

def load_shots(path: str) -> pd.DataFrame:
    """
    Takes in a path to a CSV file containing shot data and returns a
    DataFrame containing only non-playoff, non-empty net shots.
    """
    shots = pd.read_csv(path)
    shots = shots[(shots['isPlayoffGame'] == 0) & (shots['shotOnEmptyNet'] == 0)].copy()
    return shots

def flip_shots(shots: pd.DataFrame) -> pd.DataFrame:
    """
    Takes in a DataFrame of shots and flips the coordinates for shots
    taken on the left net to ensure all shots are represented as if taken towards 
    the right net. Returns a DataFrame with flipped coordinates.
    """
    flipped_shots = shots.copy()

    left_side = flipped_shots['arenaAdjustedXCord'] < 0
    flipped_shots['x'] = np.where(left_side, -flipped_shots['arenaAdjustedXCord'], flipped_shots['arenaAdjustedXCord'])
    flipped_shots['y'] = np.where(left_side, -flipped_shots['arenaAdjustedYCord'], flipped_shots['arenaAdjustedYCord'])
    return flipped_shots