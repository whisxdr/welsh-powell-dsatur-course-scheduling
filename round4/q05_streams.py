"""Q05: are the two relabelling modules the same estimator on the same draws?"""
from __future__ import annotations

import random
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from graph_generator import instance_seed  # noqa: E402
from relabel_robustness import random_permutation  # noqa: E402

RELABEL_SEED = 20240517
DRAW_SEED = 20240517
PROTOCOL_STREAM = {"shuffle_within_semester": 1, "shuffle_blocks": 2, "shuffle_all": 3}


def stream(seed_value: int, r: int) -> list[int]:
    rng = random.Random(seed_value)
    out = []
    for _ in range(r):
        out.append(tuple(random_permutation(24, rng)))
    return out


def main() -> None:
    graph_seed = instance_seed(7_000_000 + 0, 24, 0)
    a = stream(instance_seed(RELABEL_SEED, graph_seed), 20)
    b = stream(instance_seed(DRAW_SEED, graph_seed, PROTOCOL_STREAM["shuffle_all"]), 20)
    print("graph_seed            =", graph_seed)
    print("seed relabel_cert     =", instance_seed(RELABEL_SEED, graph_seed))
    print("seed tiebreak shuffle =", instance_seed(DRAW_SEED, graph_seed, 3))
    print("first permutation A   =", a[0])
    print("first permutation B   =", b[0])
    print("streams identical     =", a == b)
    print("overlap of permutation sets =", len(set(a) & set(b)), "of 20")


if __name__ == "__main__":
    main()
