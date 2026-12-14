
import pandas as pd
import random
import os

random.seed(42)

players = [
    "Virat Kohli", "Rohit Sharma", "Shubman Gill",
    "KL Rahul", "Hardik Pandya", "Jasprit Bumrah",
    "Ravindra Jadeja", "MS Dhoni", "Suryakumar Yadav",
    "Rishabh Pant", "Babar Azam", "Shaheen Afridi",
    "Kane Williamson", "Trent Boult", "Jos Buttler",
    "Ben Stokes", "Joe Root", "Pat Cummins",
    "Steve Smith", "David Warner", "Glenn Maxwell",
    "Mitchell Starc", "AB de Villiers", "Chris Gayle",
    "Andre Russell", "Rashid Khan", "David Miller",
    "Quinton de Kock", "Shakib Al Hasan", "Litton Das"
]

teams = [
    "India", "Pakistan", "New Zealand",
    "England", "Australia", "South Africa",
    "West Indies", "Afghanistan", "Bangladesh"
]

formats = ["T20", "ODI", "Test"]

data = []

for i in range(150):
    player = players[i % len(players)]
    team = teams[i % len(teams)]
    format_type = formats[i % len(formats)]

    matches = random.randint(10, 150)
    runs = random.randint(100, 8000)
    strike_rate = round(random.uniform(60, 180), 2)
    wickets = random.randint(0, 200)
    economy = round(random.uniform(3, 12), 2)

    data.append({
        "player": player,
        "team": team,
        "format": format_type,
        "matches": matches,
        "runs": runs,
        "strike_rate": strike_rate,
        "wickets": wickets,
        "economy": economy
    })

df = pd.DataFrame(data)

os.makedirs("data", exist_ok=True)

df.to_csv("data/player_stats.csv", index=False)

print("DATASET CREATED SUCCESSFULLY!")
print("Total records:", len(df))
print("\nPreview:")
print(df.head(10))
print("\nFormat distribution:")
print(df["format"].value_counts())
