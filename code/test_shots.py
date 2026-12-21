from shots import load_shots, flip_shots
import pandas as pd


def test_load_shots() -> None:
    shots = load_shots("data/shots_2024.csv")
    assert len(shots) > 0
    assert shots['isPlayoffGame'].sum() == 0
    assert shots['shotOnEmptyNet'].sum() == 0
    goal_rate = shots['goal'].mean()
    assert 0 < goal_rate < 1
    assert not ((shots['xCord'] == 0) & (shots['yCord'] == 0)).any()


def test_flip_shots() -> None:
    shots = pd.DataFrame({
        'game_id': [1, 1, 1, 1, 1, 1],
        'period': [1, 1, 1, 1, 1, 1],
        'isHomeTeam': [1, 1, 1, 0, 0, 0],
        'arenaAdjustedXCord': [80, 60, -70, -80, -60, 70],
        'arenaAdjustedYCord': [10, -20, 0, 10, -20, 0]
    })
    flipped = flip_shots(shots)
    assert list(flipped['x']) == [80, 60, -70, 80, 60, -70]
    assert list(flipped['y']) == [10, -20, 0, -10, 20, 0]
    assert flipped['distance'].iloc[2] == 159


if __name__ == "__main__":
    test_load_shots()
    test_flip_shots()
    print("All tests passed")
