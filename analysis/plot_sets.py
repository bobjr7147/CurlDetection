from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Paths relative to this file, so the script works from any folder
DATA = Path(__file__).parent.parent / "data"
SETS = ["clean", "sloppy", "bright"]

# Must match the thresholds in src/repCounter.ts
CURLED_ANGLE = 65
RESTING_ANGLE = 135

fig, axes = plt.subplots(len(SETS), 1, sharex=True, figsize=(10, 8))

for ax, name in zip(axes, SETS):
    df = pd.read_json(DATA / f"{name}.json")
    df["t"] = df["t"] - df["t"].iloc[0]  # start each set at 0 s

    ax.plot(df["t"], df["angle"], linewidth=1, label="elbow angle")
    ax.axhline(CURLED_ANGLE, color="green", linestyle="--", label=f"curled ({CURLED_ANGLE})")
    ax.axhline(RESTING_ANGLE, color="orange", linestyle="--", label=f"resting ({RESTING_ANGLE})")

    hidden = df[~df["visible"]]
    ax.scatter(hidden["t"], hidden["angle"], color="red", s=8, zorder=3, label="arm not visible")

    ax.set_title(name)
    ax.set_ylabel("angle (deg)")
    ax.set_ylim(0, 180)
    ax.set_yticks(range(0, 181, 10))
    ax.grid(axis="y", linestyle="--", alpha=0.5)

axes[0].legend(loc="lower right", fontsize=8)
axes[-1].set_xlabel("time (s)")
fig.tight_layout()
plt.show()