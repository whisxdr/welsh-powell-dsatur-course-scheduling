"""Round-3 R05/R06/R27/R28: recompute every reported estimand from frozen rows.

Reads only ``results/frozen/v7`` (read-only).  Prints a table that the report and
the supplementary estimand note can quote directly.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
V7 = ROOT / "results" / "frozen" / "v7"
sys.stdout.reconfigure(encoding="utf-8")

raw = pd.read_csv(V7 / "raw_results.csv")
cert = json.loads((V7 / "bound_certification.json").read_text(encoding="utf-8"))
decomp = json.loads((V7 / "headroom_decomposition.json").read_text(encoding="utf-8"))

wp, ds = raw["wp_colors"].to_numpy(), raw["ds_colors"].to_numpy()

print("== per-graph primitives ==")
print("instances:", len(raw))
print("sum k_WP:", wp.sum(), "sum k_DS:", ds.sum())
print("mean k_WP: %.6f  mean k_DS: %.6f" % (wp.mean(), ds.mean()))

D = wp - ds
R = 100.0 * D / wp
print("\n== reported estimands (Experiment A+B pooled) ==")
print("mean per-graph relative reduction  mean(R_i)      = %.6f %%" % R.mean())
print("reduction of means  100*sum(D)/sum(k_WP)         = %.6f %%" % (100.0 * D.sum() / wp.sum()))
print("ratio of sums  sum(k_WP)/sum(k_DS)               = %.6f" % (wp.sum() / ds.sum()))
print("ratio of means k_WP/k_DS                         = %.6f" % (wp.mean() / ds.mean()))

print("\n== decomposition on proven subset (A / B) ==")
for row in decomp["by_experiment"]:
    print(
        "%-2s n=%3d  true=%.4f  slack=%.4f  total=%.4f  true_share=%.4f"
        % (
            row["experiment"],
            row["instances"],
            row["true_improvement_pct"],
            row["bound_slack_pct"],
            row["total_headroom_pct"],
            row["true_improvement_share"],
        )
    )

print("\n== certification by experiment ==")
for row in cert["by_experiment"]:
    capture = row["pooled_capture_ratio"]
    capture_text = "NA" if capture is None else f"{capture:.4f}"
    print(
        "%-2s instances=%4d certified=%4d rate=%.4f  mean_h=%.4f  mean_ds_gain=%.4f  "
        "capture_ratio=%s"
        % (
            row["experiment"],
            row["instances"],
            row["certified"],
            row["certification_rate"],
            row["mean_relative_headroom_pct"],
            row["mean_ds_relative_gain_pct"],
            capture_text,
        )
    )
print(
    "overall: instances=%d certified=%d rate=%.4f mean_h=%.4f mean_ds_gain=%.4f"
    % (
        cert["overall"]["instances"],
        cert["overall"]["certified"],
        cert["overall"]["certification_rate"],
        cert["overall"]["mean_relative_headroom_pct"],
        cert["overall"]["mean_ds_relative_gain_pct"],
    )
)

print("\n== bootstrap (graph-level, 10,000 resamples, seed 20240517) ==")
rng = np.random.default_rng(20240517)
draws = rng.choice(D, size=(10_000, D.size), replace=True)
means = draws.mean(axis=1)
print(
    "95%% percentile CI for mean colour difference: [%.4f, %.4f]"
    % tuple(np.percentile(means, [2.5, 97.5]))
)
