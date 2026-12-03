"""Print a fully checkable trace of illustrative_example.py for the supplement."""
import sys
sys.path.insert(0, "src")
from illustrative_example import ENROLMENTS, example_graph, example_table
from graph_model import ConflictGraph
from welsh_powell import welsh_powell
from dsatur import dsatur_reference

g = example_graph()
edges = sorted(tuple(sorted(e)) for e in g.edges())
wp = welsh_powell(g)
ds = dsatur_reference(g)
print("ENROLMENTS:", example_table())
print("EDGES:", [(u + 1, v + 1) for u, v in edges], "count=", len(edges))
print("TRIANGLE:", [(v + 1) for v in (4, 5, 6)])
print("WP colors:", [c + 1 for c in wp.colors], "k=", g.colors_used(wp.colors))
print("DS colors:", [c + 1 for c in ds.colors], "k=", g.colors_used(ds.colors))
print("WP valid:", g.check_coloring(wp.colors), "DS valid:", g.check_coloring(ds.colors))
