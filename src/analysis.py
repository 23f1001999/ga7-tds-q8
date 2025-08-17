import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

TARGET = 85.0
EMAIL = "23f1001999@ds.study.iitm.ac.in"  # required for verification

# --- Load data ---
df = pd.read_csv("data/retention_2024.csv")
df["gap_to_target"] = TARGET - df["retention"]
avg_retention = round(df["retention"].mean(), 2)

# --- Sanity checks (assert the required average) ---
assert avg_retention == 70.31, f"Average must be 70.31, got {avg_retention}"

# --- Create output dir ---
Path("visuals").mkdir(parents=True, exist_ok=True)

# --- Plot 1: Quarterly trend with target line ---
plt.figure(figsize=(9, 6))
plt.plot(df["quarter"], df["retention"], marker="o", linewidth=2)
plt.axhline(TARGET, linestyle="--", linewidth=1.5, label=f"Industry Target ({TARGET})")
plt.title("Customer Retention Rate – 2024 Quarterly Trend")
plt.xlabel("Quarter")
plt.ylabel("Retention Rate")
for i, v in enumerate(df["retention"]):
    plt.text(i, v + 0.5, f"{v:.2f}", ha="center", fontsize=9)
plt.legend()
plt.tight_layout()
plt.savefig("visuals/retention_trend.png", dpi=160)
plt.close()

# --- Plot 2: Gap to target (lower is better) ---
plt.figure(figsize=(9, 6))
bars = plt.bar(df["quarter"], df["gap_to_target"])
plt.title("Gap to Industry Target (85)")
plt.xlabel("Quarter")
plt.ylabel("Points Below Target")
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height + 0.5, f"{height:.2f}",
             ha="center", fontsize=9)
plt.tight_layout()
plt.savefig("visuals/retention_gap.png", dpi=160)
plt.close()

# --- Print a small summary for console logs ---
qoq = df["retention"].diff()
print("Email:", EMAIL)
print("Average retention (2024):", avg_retention)
print("QoQ deltas:", list(round(x, 2) if pd.notna(x) else None for x in qoq))
print("Gap to target per quarter:", list(round(x, 2) for x in df["gap_to_target"]))
