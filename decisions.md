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

## Using arena-adjusted coordinates
- **Choice:** Using arena-adjusted coordinates in the model
- **Alternative:** Using raw shot coordinates
- **Why:** One arenas scorekeepers may record locations differently from another's
- **Downside:** This metric is an estimate from a third-party data source, rather than a direct NHL measurement

## Flipping shots by each team's typical side
- **Choice:** Flip a shot when its team's median x for that game and period is negative
- **Alternative:** Flip every shot on the left side of the rink
- **Why:** 2.1% of shots (2,328) were aimed at the far net, and they went in only 0.6% of the time, so they were real long shots that our previous location rule sent to the wrong end
- **Downside:** The median may be less reliable when a team has very few shots in a period, like in overtime

## Calculating shot distance myself
- **Choice:** Distance from each shot's flipped (x, y) to the net at (89, 0)
- **Alternative:** Using MoneyPuck's arenaAdjustedShotDistance
- **Why:** MoneyPuck's distance was too short for the far-net shots, so it would underestimate how hard those shots were
- **Downside:** Assumes the net is at exactly (89, 0) in every rink, so it won't match MoneyPuck's numbers exactly

## Removing shots recorded at (0, 0)
- **Choice:** Removed all 78 shots recorded at exactly center ice
- **Alternative:** Keep them, or remove only the 7 goals
- **Why:** They went in 9% of the time, while real shots from near center ice score under 1%, so the location is likely a placeholder of some sort. I removed every shot there, rather than just the goals, because filtering on whether a shot went in would bias the data
- **Downside:** There might be a few real shots taken from center ice removed

## Keeping long shots (90+ feet)
- **Choice:** Kept every shot regardless of distance
- **Alternative:** Remove shots from 90 feet or more
- **Why:** They're real shots the model should be able to score, and they make up only a small share of the data
- **Downside:** There are very few goals from that far, so the model's predictions there will be less accurate