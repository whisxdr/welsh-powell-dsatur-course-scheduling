"""Verify that every headline number in the manuscript matches the frozen results.

This is the final integrity gate.  It reads **only** ``results/frozen/<version>/``
— never freshly generated measurements — so a later benchmark run cannot silently
change what the manuscript is checked against.  The frozen manifest is verified
first; a digest mismatch aborts the check.

    python src/verify_claims.py
    python src/verify_claims.py --version v1
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd

from dsatur import dsatur
from freeze_results import verify as verify_frozen
from illustrative_example import ENROLMENTS, N_COURSES, example_graph
from welsh_powell import welsh_powell

ROOT = Path(__file__).resolve().parents[1]


def fmt_p(value: float) -> str:
    """Same formatting rule as ``make_tables.fmt_p``."""
    if value >= 0.001:
        return f"{value:.3f}"
    exponent = int(f"{value:e}".split("e")[1])
    mantissa = value / 10**exponent
    return f"${mantissa:.1f}\\times10^{{{exponent}}}$"


def collected_test_count() -> int:
    """Number of tests pytest would collect, read from a real collection run."""
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    match = re.search(r"(\d+)\s+tests?\s+collected", proc.stdout)
    if match:
        return int(match.group(1))
    per_file = re.findall(r"^tests[/\\].*:\s*(\d+)\s*$", proc.stdout, flags=re.MULTILINE)
    if per_file:
        return sum(int(count) for count in per_file)
    raise RuntimeError(f"could not parse pytest collection output:\n{proc.stdout[-500:]}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="v8")
    args = parser.parse_args(argv)

    frozen = ROOT / "results" / "frozen" / args.version
    manifest = verify_frozen(ROOT / "results", args.version)

    frame = pd.read_csv(frozen / "raw_results.csv")
    key = json.loads((frozen / "key_numbers.json").read_text(encoding="utf-8"))
    optimality = json.loads((frozen / "optimality.json").read_text(encoding="utf-8"))
    certification = json.loads(
        (frozen / "bound_certification.json").read_text(encoding="utf-8")
    )
    relabel = json.loads((frozen / "relabel_robustness.json").read_text(encoding="utf-8"))
    relabel_cert = json.loads(
        (frozen / "relabel_certification.json").read_text(encoding="utf-8")
    )
    supplement = json.loads((frozen / "stat_supplement.json").read_text(encoding="utf-8"))
    tiebreak = json.loads((frozen / "tiebreak_interventions.json").read_text(encoding="utf-8"))
    decomposition = json.loads(
        (frozen / "headroom_decomposition.json").read_text(encoding="utf-8")
    )
    # Numbers quoted in the paper may legitimately live in the supplementary file
    # after the eight-page trim, so both documents are searched.
    tex = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    tex += (ROOT / "paper" / "supplementary.tex").read_text(encoding="utf-8")
    # Whitespace-insensitive view so a phrase split across source lines still matches.
    tex_flat = re.sub(r"\s+", " ", tex)

    opt_blocks = {(row["experiment"], row["block"]): row for row in optimality["by_block"]}
    cert_by_exp = {row["experiment"]: row for row in certification["by_experiment"]}
    relabel_block = {row["block"]: row for row in relabel_cert["by_block"]}
    tiebreak_small = next(
        row for row in tiebreak["by_scenario"] if row["scenario"] == "small_program"
    )
    decomp = {row["experiment"]: row for row in decomposition["by_experiment"]}
    # The manuscript's 57.2% is the Experiment B rate.  When the analysis is run
    # with --include-a the JSON 'overall' pools A and B, so compute B separately.
    b_rows = [row for row in relabel_cert["by_block"] if row["experiment"] == "B"]
    b_cert_relabelled = (
        sum(row["certified_relabelled_rate"] * row["graphs"] for row in b_rows)
        / sum(row["graphs"] for row in b_rows)
    )
    # Experiment A is only present when the analysis was run with --include-a.
    a_rows = [row for row in relabel_cert["by_block"] if row["experiment"] == "A"]
    a_blocks_base_mean = (
        sum(row["ds_win_share_base"] for row in a_rows) / len(a_rows) if a_rows else float("nan")
    )
    a_blocks_relab_mean = (
        sum(row["ds_win_share_relabelled"] for row in a_rows) / len(a_rows)
        if a_rows
        else float("nan")
    )

    def gap(experiment: str, block: str, field: str) -> str:
        return f"{opt_blocks[(experiment, block)][field]:.2f}"

    experiment_a = frame[frame["experiment"] == "A"]
    corner = experiment_a[(experiment_a["n"] == 100) & (experiment_a["p"] == 0.7)]
    corner_wp_ms = 1000.0 * corner["wp_time_median_s"].median()
    corner_ds_ms = 1000.0 * corner["ds_time_median_s"].median()
    ratios = list(key["runtime_ratio_by_p"].values())

    graph = example_graph()
    wp = welsh_powell(graph)
    ds = dsatur(graph)
    triangle = all(v in graph.adjacency[u] for u, v in ((4, 5), (5, 6), (4, 6)))

    opt = key["optimality"]
    real = key["real_case"]
    audit = key["audit"]

    claims: list[tuple[str, str, str]] = [
        ("instances total", "690", str(key["instances_total"])),
        ("instances experiment A", "600", str(key["instances_experiment_a"])),
        ("instances experiment B", "90", str(key["instances_experiment_b"])),
        ("paired comparisons", "690", str(key["instances_total"])),
        (
            "primary executions",
            "1.380",
            f"{key['algorithm_instance_comparisons']:,}".replace(",", "."),
        ),
        ("mean colors WP", "11.89", f"{key['overall_wp_mean_colors']:.2f}"),
        ("mean colors DSATUR", "11.10", f"{key['overall_ds_mean_colors']:.2f}"),
        ("mean reduction", "7.17", f"{key['overall_mean_reduction_pct']:.2f}"),
        ("DSATUR wins", "390", str(key["overall_dsatur_wins"])),
        ("ties", "285", str(key["overall_ties"])),
        ("WP wins", "15", str(key["overall_wp_wins"])),
        ("runtime ratio", "3,09", f"{key['overall_runtime_ratio']:.2f}".replace(".", ",")),
        ("colors p-value", "4.2\\times10^{-66}", fmt_p(key["overall_colors_p"]).strip("$")),
        ("effect size", "-0.95", f"{key['overall_colors_effect']:.2f}"),
        ("ci low", "-0.86", f"{key['overall_color_ci'][0]:.2f}"),
        ("ci high", "-0.73", f"{key['overall_color_ci'][1]:.2f}"),
        ("runtime p-value", "1.2\\times10^{-114}", fmt_p(key["overall_runtime_p"]).strip("$")),
        ("runtime effect", "r=1.00", f"r={key['overall_runtime_effect']:.2f}"),
        ("experiment B ties", "83", str(key["experiment_b_ties"])),
        ("reduction n=20", "5.23", f"{key['reduction_by_n']['20']:.2f}"),
        ("reduction n=60", "10.34", f"{key['reduction_by_n']['60']:.2f}"),
        ("reduction n=100", "8.61", f"{key['reduction_by_n']['100']:.2f}"),
        ("reduction p=0.1", "11.14", f"{key['reduction_by_p']['0.1']:.2f}"),
        ("reduction p=0.3", "8.19", f"{key['reduction_by_p']['0.3']:.2f}"),
        ("reduction p=0.5", "8.04", f"{key['reduction_by_p']['0.5']:.2f}"),
        ("reduction p=0.7", "5.49", f"{key['reduction_by_p']['0.7']:.2f}"),
        ("reduction small program", "0.00", f"{key['reduction_by_scenario']['small_program']:.2f}"),
        (
            "reduction medium program",
            "0.48",
            f"{key['reduction_by_scenario']['medium_program']:.2f}",
        ),
        ("reduction large program", "0.11", f"{key['reduction_by_scenario']['large_program']:.2f}"),
        ("corner runtime DSATUR", "5.59", f"{corner_ds_ms:.2f}"),
        ("corner runtime WP", "1.83", f"{corner_wp_ms:.2f}"),
        ("min runtime ratio", "2,92", f"{min(ratios):.2f}".replace(".", ",")),
        ("max runtime ratio", "3,13", f"{max(ratios):.2f}".replace(".", ",")),
        ("max colors WP", "30", str(key["max_wp_colors"])),
        ("max colors DSATUR", "29", str(key["max_ds_colors"])),
        ("total conflicts", "nol konflik", "nol konflik" if key["total_conflicts"] == 0 else "X"),
        ("example courses", "tujuh mata kuliah", "tujuh mata kuliah" if N_COURSES == 7 else "X"),
        ("example students", "lima mahasiswa", "lima mahasiswa" if len(ENROLMENTS) == 5 else "X"),
        ("example edges", "sembilan sisi", "sembilan sisi" if graph.m == 9 else "X"),
        ("example WP colors", "empat slot", "empat slot" if wp.num_colors == 4 else "X"),
        ("example DSATUR colors", "DSATUR tiga", "DSATUR tiga" if ds.num_colors == 3 else "X"),
        ("example triangle", "segitiga", "segitiga" if triangle else "X"),
        # Exact optimality study
        ("optimality attempted", "450", str(opt["instances_attempted"])),
        ("optimality proven", "448", str(opt["instances_proven"])),
        ("optimality share", "99.6", f"{100.0 * opt['share_proven']:.1f}"),
        ("optimality benchmark share", "64.9", f"{100.0 * opt['share_of_benchmark']:.1f}"),
        ("optimality unproven", "242", str(opt["instances_without_proof"])),
        ("gap WP", "15.73", f"{opt['mean_gap_wp_pct']:.2f}"),
        ("gap DSATUR", "7.06", f"{opt['mean_gap_ds_pct']:.2f}"),
        ("DS optimal share", "61.2", f"{100.0 * opt['ds_optimal_share']:.1f}"),
        ("WP optimal share", "38.6", f"{100.0 * opt['wp_optimal_share']:.1f}"),
        ("gap n20 DS low", "1.11", gap("A", "n20_p0.1", "mean_gap_ds")),
        ("gap n20 DS high", "4.17", gap("A", "n20_p0.3", "mean_gap_ds")),
        ("gap n40 DS low", "7.50", gap("A", "n40_p0.1", "mean_gap_ds")),
        ("gap n40 DS high", "14.58", gap("A", "n40_p0.5", "mean_gap_ds")),
        ("gap n40 WP low", "17.75", gap("A", "n40_p0.7", "mean_gap_wp")),
        ("gap n40 WP high", "25.19", gap("A", "n40_p0.5", "mean_gap_wp")),
        ("gap n60 DS low", "15.91", gap("A", "n60_p0.5", "mean_gap_ds")),
        ("gap n60 DS high", "17.14", gap("A", "n60_p0.3", "mean_gap_ds")),
        ("gap B low", "0.00", gap("B", "small_program", "mean_gap_wp")),
        ("gap B high", "1.01", gap("B", "medium_program", "mean_gap_wp")),
        # Real-world case study
        ("real courses", "156", str(real["n_courses"])),
        ("real students", "975", str(real["n_students"])),
        ("real edges", "1.029", f"{real['n_edges']:,}".replace(",", ".")),
        ("real density", "0.085", f"{real['density']:.3f}"),
        ("real clustering", "0.649", f"{real['avg_clustering']:.3f}"),
        ("real WP colors", "13", str(real["k_wp"])),
        ("real DSATUR colors", "13", str(real["k_ds"])),
        ("real clique", "13", str(real["clique_lower_bound"])),
        ("real runtime ratio", "3.75", f"{real['runtime_ratio']:.2f}"),
        # Structural audit
        ("clustering experiment A", "0.397", f"{audit['clustering_experiment_a']:.3f}"),
        ("clustering experiment B", "0.776", f"{audit['clustering_experiment_b']:.3f}"),
        # Certified headroom (bound_certification.json)
        # The paper quotes the rate (7.8%), not the raw count, so this entry is
        # checked against the artefact only; ``in_text=False`` skips the search.
        ("certified A count", "47", str(cert_by_exp["A"]["certified"]), False),
        (
            "certified A rate",
            "7.8",
            f"{100.0 * cert_by_exp['A']['certification_rate']:.1f}",
        ),
        (
            "headroom A",
            "33.95",
            f"{cert_by_exp['A']['mean_relative_headroom_pct']:.2f}",
        ),
        (
            "gain A",
            "8.215",
            f"{cert_by_exp['A']['mean_ds_relative_gain_pct']:.3f}",
        ),
        ("certified B count", "78", str(cert_by_exp["B"]["certified"])),
        (
            "certified B rate",
            "86.7",
            f"{100.0 * cert_by_exp['B']['certification_rate']:.1f}",
        ),
        ("headroom B", "0.80", f"{cert_by_exp['B']['mean_relative_headroom_pct']:.2f}"),
        ("gain B", "0.195", f"{cert_by_exp['B']['mean_ds_relative_gain_pct']:.3f}"),
        # Relabelling robustness (relabel_robustness.json)
        (
            "WP varied share",
            "42.2",
            f"{100.0 * relabel['overall']['wp_varied_share']:.1f}",
        ),
        (
            "DS varied share",
            "1.1",
            f"{100.0 * relabel['overall']['ds_varied_share']:.1f}",
        ),
        (
            "winner flip share",
            "43.3",
            f"{100.0 * relabel['overall']['winner_flip_share']:.1f}",
        ),
        ("WP varied graphs", "38", str(round(90 * relabel["overall"]["wp_varied_share"]))),
        ("flip graphs", "39", str(round(90 * relabel["overall"]["winner_flip_share"]))),
        # Certification under relabelling (relabel_certification.json)
        (
            "small cert base",
            "100",
            f"{100.0 * relabel_block['small_program']['certified_base_rate']:.0f}",
        ),
        (
            "small cert relabelled",
            "9.0",
            f"{100.0 * relabel_block['small_program']['certified_relabelled_rate']:.1f}",
        ),
        (
            "small headroom relabelled",
            "15.82",
            f"{relabel_block['small_program']['headroom_relabelled_pct']:.2f}",
        ),
        (
            "small DS win share",
            "91.0",
            f"{100.0 * relabel_block['small_program']['ds_win_share_relabelled']:.1f}",
        ),
        # Controlled tie-breaking interventions (tiebreak_interventions.json)
        (
            "tiebreak small ascending",
            "100.0",
            f"{100.0 * tiebreak_small['ascending']['certified_rate']:.1f}",
        ),
        (
            "tiebreak small descending",
            "96.7",
            f"{100.0 * tiebreak_small['descending']['certified_rate']:.1f}",
        ),
        (
            "tiebreak small within",
            "100.0",
            f"{100.0 * tiebreak_small['shuffle_within_semester']['certified_rate']:.1f}",
        ),
        (
            "tiebreak small blocks",
            "52.3",
            f"{100.0 * tiebreak_small['shuffle_blocks']['certified_rate']:.1f}",
        ),
        (
            "tiebreak small all",
            "8.8",
            f"{100.0 * tiebreak_small['shuffle_all']['certified_rate']:.1f}",
        ),
        # Headroom decomposition (headroom_decomposition.json)
        (
            "decomp A true",
            "15.0652",
            f"{decomp['A']['true_improvement_pct']:.4f}",
        ),
        (
            "decomp A slack",
            "10.9054",
            f"{decomp['A']['bound_slack_pct']:.4f}",
        ),
        (
            "decomp A total",
            "25.9707",
            f"{decomp['A']['total_headroom_pct']:.4f}",
        ),
        (
            "decomp A share",
            "58",
            f"{100.0 * decomp['A']['true_improvement_share']:.0f}",
        ),
        (
            "decomp B true",
            "0.4575",
            f"{decomp['B']['true_improvement_pct']:.4f}",
        ),
        (
            "small tie share",
            "9.0",
            f"{100.0 * relabel_block['small_program']['tie_share_relabelled']:.1f}",
        ),
        (
            "medium tie share",
            "92.7",
            f"{100.0 * relabel_block['medium_program']['tie_share_relabelled']:.1f}",
        ),
        (
            "large tie share",
            "87.7",
            f"{100.0 * relabel_block['large_program']['tie_share_relabelled']:.1f}",
        ),
        (
            "large WP win share",
            "4.5",
            f"{100.0 * relabel_block['large_program']['wp_win_share_relabelled']:.1f}",
        ),
        (
            "small DS win CI low",
            "88.5",
            f"{100.0 * relabel_block['small_program']['ds_win_share_ci'][0]:.1f}",
        ),
        (
            "small DS win CI high",
            "93.3",
            f"{100.0 * relabel_block['small_program']['ds_win_share_ci'][1]:.1f}",
        ),
        (
            "medium cert CI low",
            "68.7",
            f"{100.0 * relabel_block['medium_program']['certified_relabelled_ci'][0]:.1f}",
        ),
        (
            "large cert CI high",
            "92.8",
            f"{100.0 * relabel_block['large_program']['certified_relabelled_ci'][1]:.1f}",
        ),
        (
            "medium cert relabelled",
            "82.5",
            f"{100.0 * relabel_block['medium_program']['certified_relabelled_rate']:.1f}",
        ),
        (
            "large cert relabelled",
            "80.0",
            f"{100.0 * relabel_block['large_program']['certified_relabelled_rate']:.1f}",
        ),
        (
            "B cert relabelled",
            "57.2",
            f"{100.0 * b_cert_relabelled:.1f}",
        ),
        # Absolute reduction and exact sign test (stat_supplement.json)
        ("abs saved p=0.5", "1.153", f"{supplement['by_probability']['0.5']['mean_absolute_colors_saved']:.3f}"),
        ("abs saved p=0.1", "0.573", f"{supplement['by_probability']['0.1']['mean_absolute_colors_saved']:.3f}"),
        ("abs saved p=0.7", "1.087", f"{supplement['by_probability']['0.7']['mean_absolute_colors_saved']:.3f}"),
        ("sign test B", "0.453", f"{supplement['exact_sign_tests']['experiment_b']['p_value']:.3f}"),
        # Experiment A relabelling (relabel_certification.json, --include-a)
        (
            "A DS win share base",
            "64.2",
            f"{100.0 * a_blocks_base_mean:.1f}",
        ),
        (
            "A DS win share relabelled",
            "64.3",
            f"{100.0 * a_blocks_relab_mean:.1f}",
        ),
    ]

    failures: list[str] = []
    for claim in claims:
        label, needle, computed = claim[0], claim[1], claim[2]
        # A fourth element of False means the number is asserted against the
        # frozen artefact only, without requiring it to appear in the prose.
        in_text = claim[3] if len(claim) > 3 else True
        if needle != computed:
            failures.append(f"{label}: manuscript says {needle!r}, frozen data gives {computed!r}")
        elif in_text and needle not in tex_flat:
            failures.append(f"{label}: {needle!r} not found in paper/main.tex")

    tests = collected_test_count()
    match = re.search(r"(\d+)\s+uji otomatis", tex)
    if not match:
        failures.append("test count: sentence about the automated tests not found")
    elif int(match.group(1)) != tests:
        failures.append(f"test count: manuscript says {match.group(1)}, pytest collects {tests}")

    print(
        f"frozen snapshot {args.version}: {len(manifest['files'])} artefacts, "
        f"checked {len(claims) + 1} claims"
    )
    if failures:
        print("\nFAILURES:")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print("all claims match the frozen benchmark dataset")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
