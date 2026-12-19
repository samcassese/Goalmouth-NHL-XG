# Goalmouth: NHL Goal Probability

Predicting the chance that an NHL shot becomes a goal, and mapping where teams create and allow the most danger.

**Status:** In progress. Data loading and exploration are done. Modeling is next.

## Questions

1. How well can a shot's location and context predict whether it becomes a goal?
2. Where on the ice does each team create and allow more danger than the league average?

## Data

Shot data comes from [MoneyPuck](https://moneypuck.com/data.htm). It includes goals, shots on goal, and missed shots, but not blocked shots.

This project uses regular season shots only and leaves out shots on an empty net. The reasons for these and other choices are in [decisions.md](decisions.md).

| Seasons | Used for |
|---|---|
| 2022-23 and 2023-24 | Training |
| 2024-25 | Tuning |
| 2025-26 | Final test |

## Findings so far

From 111,255 shots in the 2024-25 regular season:

- 6.7% of shots were goals.
- The goal rate drops from 28% within 5 feet of the net to under 2% beyond 50 feet.
- Deflections had the highest goal rate of any shot type (9.9%), and wraparounds had the lowest (4.6%).

## How to run it

1. Install the libraries:

   ```
   pip install pandas matplotlib seaborn
   ```

2. Download the [2024-25 shot data](https://peter-tanner.com/moneypuck/downloads/shots_2024.zip), unzip it, and put `shots_2024.csv` in a folder named `data/`. The data is not stored in this repo.

3. Run the exploration and the tests:

   ```
   python explore.py
   python test_shots.py
   ```

## Files

| File | What it does |
|---|---|
| `shots.py` | Loads and filters the shot data |
| `explore.py` | Prints goal rates by shot type and distance, and plots goal locations |
| `test_shots.py` | Checks that the data was filtered correctly |
| `decisions.md` | Records the main project choices and the reasons for them |

## Next steps

- Flip the coordinates so every shot attacks the same net
- Build a k-nearest neighbors model based on shot location
- Compare it with logistic regression, decision tree, random forest, and boosting models
- Check whether the predicted probabilities match real goal rates
- Map shot danger for all 32 teams

## Credit

All shot data is from [MoneyPuck.com](https://moneypuck.com).
