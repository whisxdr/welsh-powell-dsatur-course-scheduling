"""Regenerate publication vector figures directly from frozen v6 artefacts.

Every figure is a clean two-panel PDF sized for a two-column IEEE page
(3.45 in wide).  Data are read from results/frozen/v6; nothing is invented.
All ink is pure black (#000000) on pure white (#FFFFFF): no colour, no grey
fill, no gradient and no transparency.  Welsh--Powell is a solid black line
with a hollow circle; DSATUR is a dashed black line with a filled square.

    python src/plot_figures.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG = Path("paper/figures")
FROZEN = Path("results/frozen/v6")
W = 3.45

# Pure black-and-white house style (no colour, grey, gradient or alpha ink).
plt.rcParams.update(
    {
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.transparent": False,
        "text.color": "black",
        "axes.labelcolor": "black",
        "axes.edgecolor": "black",
        "xtick.color": "black",
        "ytick.color": "black",
        "legend.facecolor": "white",
        "legend.edgecolor": "black",
    }
)

# Explicit black-and-white encodings.  WP = hollow circle / white hatch;
# DS = filled square / crosshatch; both drawn only with black ink.
WP_LINE = dict(color="black", linestyle="-", marker="o", markerfacecolor="white", markeredgecolor="black")
DS_LINE = dict(color="black", linestyle="--", marker="s", markerfacecolor="black", markeredgecolor="black")
WP_BAR = dict(facecolor="white", edgecolor="black", hatch="///", linewidth=0.8)
DS_BAR = dict(facecolor="white", edgecolor="black", hatch="xxx", linewidth=0.8)


def save(fig: plt.Figure, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / name, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", FIG / name)


def fig_headroom() -> None:
    """Two panels with separate linear axes; no broken scale.
    Left: certification rate 0-100.  Right: mean headroom h and mean gain R on a
    common 0-40 percent axis.  All values are graph means from frozen artefacts.
    """
    cert = json.loads((FROZEN / "bound_certification.json").read_text(encoding="utf-8"))
    by_exp = {b["experiment"]: b for b in cert["by_experiment"]}
    a, b = by_exp["A"], by_exp["B"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(W, 2.2))
    x = np.arange(2)
    labels = ["A: acak", "B: daftar"]
    cert_pct = [100 * a["certification_rate"], 100 * b["certification_rate"]]
    ax1.bar(x, cert_pct, 0.55, **WP_BAR)
    for i, v in enumerate(cert_pct):
        ax1.text(i, v + 1.5, f"{v:.1f}%", ha="center", fontsize=6)
    ax1.set_ylim(0, 105)
    ax1.set_xticks(x, labels, fontsize=6)
    ax1.set_ylabel("Proporsi graf tersertifikasi (%)", fontsize=7)
    ax1.set_title("Pensertifikatan", fontsize=8)
    head = [a["mean_relative_headroom_pct"], b["mean_relative_headroom_pct"]]
    gain = [a["mean_ds_relative_gain_pct"], b["mean_ds_relative_gain_pct"]]
    ax2.bar(x - 0.18, head, 0.34, label="Ruang h (%)", **WP_BAR)
    ax2.bar(x + 0.18, gain, 0.34, label="Gain DS (%)", **DS_BAR)
    for i, v in enumerate(head):
        ax2.text(i - 0.18, v + 0.8, f"{v:.2f}", ha="center", fontsize=5.5)
    for i, v in enumerate(gain):
        ax2.text(i + 0.18, v + 0.8, f"{v:.2f}", ha="center", fontsize=5.5)
    ax2.set_ylim(0, 40)
    ax2.set_xticks(x, labels, fontsize=6)
    ax2.set_ylabel("Rata-rata persen per graf", fontsize=7)
    ax2.set_title("Ruang dan perbaikan", fontsize=8)
    ax2.legend(fontsize=5.5, frameon=False, loc="upper right")
    for ax in (ax1, ax2):
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(labelsize=6)
    fig.subplots_adjust(left=0.16, right=0.98, bottom=0.20, top=0.88, wspace=0.55)
    save(fig, "fig_certified_headroom.pdf")


def fig_runtime_growth() -> None:
    runtime = json.loads((FROZEN / "run_manifest.json").read_text(encoding="utf-8"))
    key = json.loads((FROZEN / "key_numbers.json").read_text(encoding="utf-8"))
    timing = key.get("mean_runtime_ms_by_size") or key.get("runtime_by_size")
    if timing is None:
        # Fall back to a direct plot from the frozen raw timings.
        import pandas as pd

        raw = pd.read_csv(FROZEN / "raw_results.csv")
        timing = raw[raw["experiment"] == "A"].groupby("n").agg(
            wp=("wp_time_median_s", "median"), ds=("ds_time_median_s", "median")
        )
        timing = timing * 1000.0
        sizes = list(timing.index)
        wp = list(timing["wp"])
        ds = list(timing["ds"])
    else:
        sizes = sorted(int(k) for k in timing)
        wp = [timing[str(n)]["wp"] for n in sizes]
        ds = [timing[str(n)]["ds"] for n in sizes]
    fig, ax = plt.subplots(figsize=(W, 2.35))
    ax.plot(sizes, wp, label="Welsh--Powell", markersize=4, **WP_LINE)
    ax.plot(sizes, ds, label="DSATUR", markersize=4, **DS_LINE)
    ax.set_xlabel("Jumlah simpul n")
    ax.set_ylabel("Waktu median (ms)")
    ratio = f"{key['overall_runtime_ratio']:.2f}".replace(".", ",")
    ax.set_title(f"Rasio agregat {ratio}x", fontsize=8)
    ax.legend(fontsize=7, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=7)
    fig.tight_layout()
    save(fig, "fig_runtime_growth.pdf")


def fig_optimality() -> None:
    opt = json.loads((FROZEN / "optimality.json").read_text(encoding="utf-8"))
    blocks = opt["by_block"]
    fig, ax = plt.subplots(figsize=(W, 2.35))
    names = [b["block"] for b in blocks]
    x = np.arange(len(names))
    wp = [b["mean_gap_wp"] for b in blocks]
    ds = [b["mean_gap_ds"] for b in blocks]
    ax.plot(x, wp, label="WP", markersize=3, **WP_LINE)
    ax.plot(x, ds, label="DSATUR", markersize=3, **DS_LINE)
    ax.axhline(0, color="black", linewidth=0.6, linestyle=":")
    ax.set_xticks(x[::3], [names[i] for i in range(0, len(names), 3)], rotation=45, ha="right", fontsize=5)
    ax.set_ylabel("Celah rata-rata (%)")
    ax.legend(fontsize=7, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=7)
    fig.tight_layout()
    save(fig, "fig_optimality.pdf")


if __name__ == "__main__":
    fig_headroom()
    fig_runtime_growth()
    fig_optimality()
