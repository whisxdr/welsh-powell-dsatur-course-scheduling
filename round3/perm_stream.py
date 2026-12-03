"""Round-3 R13: are the two relabelling modules drawing the same permutations?

relabel_robustness.py:244   rng = random.Random(instance_seed(relabel_seed, seed))
relabel_certification.py:106 rng = random.Random(instance_seed(relabel_seed, instance_seed_value))

Both call the same ``random_permutation``.  If the instance seed values are the
same, the two modules see byte-identical permutation streams and the matching
57.2% aggregate is a consequence of that, not a coincidence.
"""

import sys
from pathlib import Path

ROOT = Path(r"D:\.1Kuliah\Semester 3\MTK. Diskrit\project")
sys.path.insert(0, str(ROOT / "src"))

from graph_generator import instance_seed  # noqa: E402
from relabel_robustness import random_permutation  # noqa: E402
import random  # noqa: E402

RELABEL_SEED = 20240517

# Experiment B instance seeds, as relabel_certification.py:249 derives them.
seeds = [instance_seed(7_000_000 + index, 24, rep) for index in range(3) for rep in range(2)]

print("instance seeds:", seeds)
for s in seeds[:2]:
    a = random.Random(instance_seed(RELABEL_SEED, s))
    b = random.Random(instance_seed(RELABEL_SEED, s))
    pa = [random_permutation(24, a) for _ in range(3)]
    pb = [random_permutation(24, b) for _ in range(3)]
    print(s, "identical streams:", pa == pb, "first perm head:", pa[0][:6])

# Do two different instance seeds give different streams?
a = random.Random(instance_seed(RELABEL_SEED, seeds[0]))
b = random.Random(instance_seed(RELABEL_SEED, seeds[1]))
print(
    "different instance seeds differ:",
    [random_permutation(24, a) for _ in range(2)] != [random_permutation(24, b) for _ in range(2)],
)
