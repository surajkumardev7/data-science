import pandas as pd
import matplotlib.pyplot as plt

# Sample IPL Data
data = {
    "season": [2018, 2018, 2019, 2019, 2020, 2020],
    "team": ["CSK", "MI", "CSK", "MI", "CSK", "MI"],
    "runs": [220, 240, 210, 230, 250, 260],
    "toss_decision": ["bat", "field", "bat", "field", "field", "bat"],
    "player_runs": [85, 72, 90, 60, 110, 95]
}

df = pd.DataFrame(data)

# Create single page with 4 graphs
plt.figure(figsize=(12,8))

# 1️⃣ Team-wise Runs
plt.subplot(2,2,1)
team_runs = df.groupby("team")["runs"].sum()
plt.bar(team_runs.index, team_runs.values)
plt.title("Team-wise Total Runs")

# 2️⃣ Season-wise Runs
plt.subplot(2,2,2)
season_runs = df.groupby("season")["runs"].sum()
plt.plot(season_runs.index, season_runs.values, marker='o')
plt.title("Season-wise Total Runs")

# 3️⃣ Toss Decision
plt.subplot(2,2,3)
toss_count = df["toss_decision"].value_counts()
plt.pie(toss_count.values, labels=toss_count.index, autopct='%1.1f%%')
plt.title("Toss Decision")

# 4️⃣ Player Runs Distribution
plt.subplot(2,2,4)
plt.hist(df["player_runs"], bins=5)
plt.title("Player Runs Distribution")

plt.tight_layout()
plt.show()
