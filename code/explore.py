import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

from shots import load_shots, flip_shots

shots = load_shots("data/shots_2024.csv")
shots = flip_shots(shots)

### Basic Shot Statistics
print("Number of shots:", len(shots))
print("Overall goal rate:", shots['goal'].mean())

### Goal rate by shot type
print("Goal rate by shot type:")
print(shots.groupby('shotType')['goal'].mean())

### Goal rate by distance (5-foot bins)
# Creates distance bins for shot distances in 5-foot increments
shots['distance_bin'] = pd.cut(shots['distance'], 
                               bins=range(0, 201, 5), labels=[f"{i}-{i+4}" for i in range(0, 200, 5)], 
                               right=False, include_lowest=True)

print("Goal rate by distance (5-foot bins):")
print(shots.groupby('distance_bin')['goal'].mean())
print(shots.groupby('distance_bin')['shotID'].count()) 

### Shots from behind center ice
far_net = shots['x'] < 0
print("Share from behind center ice:", far_net.mean())
print("Goal rate from behind center ice:", shots.loc[far_net, 'goal'].mean())

### Visualize goal locations by distance
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=shots[shots['goal'] == 1],
    x="x",
    y="y",
    alpha=0.3, # Set transparency for better visibility of overlapping points
    s=10 # Set the size of the points
)
plt.xticks(rotation=45)
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")
plt.title("Goal Locations")
plt.show()
