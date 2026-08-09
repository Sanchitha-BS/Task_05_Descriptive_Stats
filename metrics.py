import pandas as pd

df = pd.read_csv("su_wlax_2026_player_stats_exact_headers.csv")
df["gp"] = df["gp-gs"].str.split("-").str[0].astype(int)
df["gs"] = df["gp-gs"].str.split("-").str[1].astype(int)

eligible = df[df["gp"] >= 10].copy()

def minmax(s):
    return (s - s.min()) / (s.max() - s.min()) if s.max() > s.min() else s * 0

# ---- Q1: Game Changer Score ----
eligible["g_rate"] = eligible["g"] / eligible["gp"]
eligible["A_rate"] = eligible["A"] / eligible["gp"]
eligible["GB_rate"] = eligible["GB"] / eligible["gp"]
eligible["ct_rate"] = eligible["ct"] / eligible["gp"]
eligible["dc_rate"] = eligible["dc"] / eligible["gp"]

eligible["g_norm"] = minmax(eligible["g_rate"])
eligible["A_norm"] = minmax(eligible["A_rate"])
eligible["GB_norm"] = minmax(eligible["GB_rate"])
eligible["ct_norm"] = minmax(eligible["ct_rate"])
eligible["dc_norm"] = minmax(eligible["dc_rate"])

eligible["game_changer_score"] = (
    0.30 * eligible["g_norm"] +
    0.20 * eligible["A_norm"] +
    0.20 * eligible["GB_norm"] +
    0.15 * eligible["ct_norm"] +
    0.15 * eligible["dc_norm"]
)

print(f"Q1: GAME CHANGER SCORE (eligible: gp >= 10, n={len(eligible)})")
gc_ranked = eligible.sort_values("game_changer_score", ascending=False)
for _, row in gc_ranked.head(10).iterrows():
    print(f"  {row['Player']:<22} score={row['game_changer_score']:.3f}  "
          f"(g/gp={row['g_rate']:.2f} A/gp={row['A_rate']:.2f} GB/gp={row['GB_rate']:.2f} "
          f"ct/gp={row['ct_rate']:.2f} dc/gp={row['dc_rate']:.2f})")
top_gc = gc_ranked.iloc[0]
print(f"\n  TOP GAME CHANGER: {top_gc['Player']} (score={top_gc['game_changer_score']:.3f})")
print()

# ---- Q2: Offense/Defense Balance ----
eligible["off_rate"] = eligible["pts"] / eligible["gp"]
eligible["def_rate"] = (eligible["GB"] + eligible["ct"] + eligible["dc"]) / eligible["gp"]

eligible["off_norm"] = minmax(eligible["off_rate"])
eligible["def_norm"] = minmax(eligible["def_rate"])

team_off_strength = eligible["off_norm"].mean()
team_def_strength = eligible["def_norm"].mean()

print("Q2: OFFENSE / DEFENSE BALANCE")
print(f"  team avg offense sub-score (normalized): {team_off_strength:.3f}")
print(f"  team avg defense sub-score (normalized): {team_def_strength:.3f}")
weaker = "DEFENSE" if team_def_strength < team_off_strength else "OFFENSE"
print(f"  weaker unit (lower normalized average): {weaker}")
print()
print("  top 5 by offense sub-score:")
for _, row in eligible.sort_values("off_norm", ascending=False).head(5).iterrows():
    print(f"    {row['Player']:<22} off_norm={row['off_norm']:.3f}  pts/gp={row['off_rate']:.2f}")
print("  top 5 by defense sub-score:")
for _, row in eligible.sort_values("def_norm", ascending=False).head(5).iterrows():
    print(f"    {row['Player']:<22} def_norm={row['def_norm']:.3f}  (GB+ct+dc)/gp={row['def_rate']:.2f}")
print()

# ---- Q3: which player's improvement raises TEAM OFFENSE AVERAGE most? ----
print("Q4: SIMULATION - impact of +0.3 pts/gp on TEAM OFFENSE AVERAGE, one player at a time")
baseline_off_avg = eligible["off_norm"].mean()
print(f"  baseline team offense average: {baseline_off_avg:.4f}")

results = []
for _, player in eligible.iterrows():
    sim = eligible.copy()
    sim.loc[sim["Player"] == player["Player"], "off_rate"] += 0.3
    sim["off_norm_sim"] = minmax(sim["off_rate"])
    new_avg = sim["off_norm_sim"].mean()
    results.append((player["Player"], player["off_rate"], new_avg, new_avg - baseline_off_avg))

results.sort(key=lambda x: x[3], reverse=True)
print("  top 5 players by resulting team-average LIFT:")
for name, orig_rate, new_avg, lift in results[:5]:
    print(f"    {name:<22} orig pts/gp={orig_rate:.2f}  new team avg={new_avg:.4f}  lift={lift:+.4f}")

guzik_result = [r for r in results if r[0] == "Guzik, Molly"][0]
muchnick_result = [r for r in results if r[0] == "Muchnick, Emma"][0]
print()
print(f"  Guzik improvement -> lift = {guzik_result[3]:+.4f}")
print(f"  Muchnick improvement -> lift = {muchnick_result[3]:+.4f}")