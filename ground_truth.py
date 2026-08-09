import pandas as pd
import statistics

df = pd.read_csv("su_wlax_2026_player_stats_exact_headers.csv")

df["gp"] = df["gp-gs"].str.split("-").str[0].astype(int)
df["gs"] = df["gp-gs"].str.split("-").str[1].astype(int)
df["rc"] = df["RC-YC-GC"].str.split("-").str[0].astype(int)
df["yc"] = df["RC-YC-GC"].str.split("-").str[1].astype(int)
df["gc"] = df["RC-YC-GC"].str.split("-").str[2].astype(int)

numeric_cols = ["gp", "gs", "g", "A", "pts", "sh", "sh%", "sog", "sog%",
                 "gwg", "FPG", "FPS", "GB", "to", "ct", "dc", "fouls",
                 "rc", "yc", "gc"]

print("ROWS:", len(df))
print("PLAYERS:", df["Player"].nunique())
print("TEAM GAMES PLAYED (max gp):", df["gp"].max())
print()

print("TEAM TOTALS")
for col in ["g", "A", "pts", "sh", "sog", "gwg", "GB", "to", "ct", "dc", "fouls"]:
    print(f"  {col}: {df[col].sum()}")
print()

print("PER-COLUMN STATS (mean, median, std, min, max)")
for col in numeric_cols:
    vals = df[col].tolist()
    mean = statistics.mean(vals)
    median = statistics.median(vals)
    std = statistics.stdev(vals) if len(vals) > 1 else 0.0
    print(f"  {col}: mean={mean:.3f} median={median:.3f} std={std:.3f} min={min(vals)} max={max(vals)}")
print()

print("LEADERS")
print("  most goals:", df.loc[df["g"].idxmax(), "Player"], df["g"].max())
print("  most assists:", df.loc[df["A"].idxmax(), "Player"], df["A"].max())
print("  most points:", df.loc[df["pts"].idxmax(), "Player"], df["pts"].max())
print("  most ground balls:", df.loc[df["GB"].idxmax(), "Player"], df["GB"].max())
print("  most caused turnovers:", df.loc[df["ct"].idxmax(), "Player"], df["ct"].max())
print("  most draw controls:", df.loc[df["dc"].idxmax(), "Player"], df["dc"].max())
print("  most game-winning goals:", df.loc[df["gwg"].idxmax(), "Player"], df["gwg"].max())
print("  most turnovers:", df.loc[df["to"].idxmax(), "Player"], df["to"].max())
print()

print("INDIVIDUAL LOOKUP: Guzik, Molly")
guzik = df[df["Player"] == "Guzik, Molly"].iloc[0]
print(f"  games played: {guzik['gp']}, games started: {guzik['gs']}")
print()

print("PLAYERS WHO STARTED ALL 20 GAMES")
starters = df[df["gs"] == 20]["Player"].tolist()
print(f"  count: {len(starters)}")
print(f"  players: {starters}")
print()

print("POINTS PER GAME (min 10 games played)")
qual_ppg = df[df["gp"] >= 10].copy()
qual_ppg["ppg"] = qual_ppg["pts"] / qual_ppg["gp"]
top_ppg = qual_ppg.loc[qual_ppg["ppg"].idxmax()]
print(f"  qualified players: {len(qual_ppg)}")
print(f"  highest PPG: {top_ppg['Player']} ({top_ppg['ppg']:.3f}, {top_ppg['pts']} pts / {top_ppg['gp']} gp)")
print()

print("TOTAL CARDS (RC + YC + GC)")
print(f"  red: {df['rc'].sum()}, yellow: {df['yc'].sum()}, green: {df['gc'].sum()}")
print(f"  combined total: {df['rc'].sum() + df['yc'].sum() + df['gc'].sum()}")
print()

print("TIE CHECK (players sharing the max value)")
for col in ["g", "A", "pts", "GB", "ct", "dc"]:
    max_val = df[col].max()
    tied = df.loc[df[col] == max_val, "Player"].tolist()
    if len(tied) > 1:
        print(f"  {col} tie at {max_val}: {tied}")
print()

print("SHOOTING PERCENTAGE (min 20 shots, to avoid tiny-sample skew)")
qualified = df[df["sh"] >= 20]
top_shooter = qualified.loc[qualified["sh%"].idxmax()]
print(f"  best sh% among {len(qualified)} qualified players: {top_shooter['Player']} ({top_shooter['sh%']})")