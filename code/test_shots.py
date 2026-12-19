from shots import load_shots


def test_load_shots() -> None:
    shots = load_shots("data/shots_2024.csv")
    assert len(shots) > 0
    assert shots['isPlayoffGame'].sum() == 0
    assert shots['shotOnEmptyNet'].sum() == 0
    goal_rate = shots['goal'].mean()
    assert 0 < goal_rate < 1


if __name__ == "__main__":
    test_load_shots()
    print("All tests passed")