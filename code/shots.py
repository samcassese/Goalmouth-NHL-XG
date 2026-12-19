import pandas as pd

def load_shots(path: str) -> pd.DataFrame:
    """
    Takes in a path to a CSV file containing shot data and returns a
    DataFrame containing only non-playoff, non-empty net shots.
    """
    shots = pd.read_csv(path)
    shots = shots[(shots['isPlayoffGame'] == 0) & (shots['shotOnEmptyNet'] == 0)].copy()
    return shots