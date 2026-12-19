## Splitting the data by season
- **Choice:** Train on 2022-24, tune on 2024-25, test on 2025-26
- **Alternative:** Random 80/20 split
- **Why:** In actual use cases, ideally the model would predict future games
- **Downside:** Scoring trends can change from season to season

## Removed empty net shots
- **Choice:** Filtered empty net shots out of data
- **Alternative:** Keeping empty nets in data
- **Why:** Long empty net shots that go in incorrectly teach the model about distance
- **Downside:** Model can't score empty net shots

## Not using shotWasOnGoal in model
- **Choice:** Not using shotWasOnGoal as a feature in the model
- **Alternative:** Using shotWasOnGoal in the model
- **Why:** You wouldn't know if the shot was on goal until after the shot
- **Downside:** Accuracy scores will look lower without it, but that information is not something we would actually have access to

## Filtering out playoff games
- **Choice:** Not including playoff games in the model
- **Alternative:** Including all regular/post season games
- **Why:** Only 16 teams make the playoffs, and they play extra games against stronger opponents. Playstyles and shot tendencies may also change in the playoffs.
- **Downside:** Model will have less shots to take in and evaluate

## Using arena-adjusted distance
- **Choice:** Using arena-adjusted distance in the model
- **Alternative:** Using raw shot distance
- **Why:** One arenas scorekeepers may record locations differently from another's
- **Downside:** This metric is an estimate from a third-party data source, rather than a direct NHL measurement