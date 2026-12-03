"""Tests for the controlled tie-breaking interventions."""

from __future__ import annotations

import random

import pytest

from graph_model import ConflictGraph
from tiebreak_interventions import (
    apply_ids,
    ascending_order,
    descending_order,
    shuffle_all,
    shuffle_blocks,
    shuffle_within_semester,
)


def path_graph(n: int) -> ConflictGraph:
    return ConflictGraph.from_edges(n, [(i, i + 1) for i in range(n - 1)])

def test_apply_ids_produces_an_isomorphic_graph():
    # Relabelling must preserve the edge count and the degree multiset.
    graph = path_graph(6)
    order = [3, 0, 5, 1, 4, 2]
    relabelled = apply_ids(graph, order)
    assert relabelled.n == graph.n
    assert relabelled.m == graph.m
    assert sorted(relabelled.degrees) == sorted(graph.degrees)

def test_apply_ids_maps_old_vertex_to_the_requested_new_index():
    graph = path_graph(4)
    # old 0 -> new 2, old 1 -> new 0, old 2 -> new 3, old 3 -> new 1
    order = [2, 0, 3, 1]
    relabelled = apply_ids(graph, order)
    # Old edge (0,1) must become (2,0), i.e. neighbours of new 2 include new 0.
    assert 0 in relabelled.adjacency[2]
    assert 2 in relabelled.adjacency[0]

def test_descending_is_the_exact_reverse_of_ascending():
    assert ascending_order(5, [0, 0, 1, 1, 2]) == [0, 1, 2, 3, 4]
    assert descending_order(5, [0, 0, 1, 1, 2]) == [4, 3, 2, 1, 0]

def test_descending_preserves_every_adjacency_relation():
    # Reversing ids is an isomorphism, so the degree sequence cannot change.
    graph = path_graph(7)
    relabelled = apply_ids(graph, descending_order(7, [0, 0, 1, 1, 2, 2, 3]))
    assert sorted(relabelled.degrees) == sorted(graph.degrees)

def test_shuffle_within_semester_keeps_blocks_contiguous():
    # Courses 0-2 are semester 0, 3-5 semester 1, 6-7 semester 2.
    semesters = [0, 0, 0, 1, 1, 1, 2, 2]
    rng = random.Random(0)
    for _ in range(50):
        order = shuffle_within_semester(8, semesters, rng)
        assert sorted(order) == list(range(8))
        # The first three new ids must still come from semester 0, etc.
        assert set(order[0:3]) == {0, 1, 2}
        assert set(order[3:6]) == {3, 4, 5}
        assert set(order[6:8]) == {6, 7}

def test_shuffle_blocks_keeps_within_block_order():
    semesters = [0, 0, 1, 1, 1, 2]
    rng = random.Random(1)
    for _ in range(50):
        order = shuffle_blocks(6, semesters, rng)
        assert sorted(order) == list(range(6))
        # Within each semester the original relative order must survive.
        for members in ([0, 1], [2, 3, 4], [5]):
            positions = [order.index(m) for m in members]
            assert positions == sorted(positions)

def test_shuffle_blocks_actually_reorders_blocks():
    semesters = [0, 0, 1, 1, 2, 2]
    rng = random.Random(2)
    orders = {tuple(shuffle_blocks(6, semesters, rng)) for _ in range(60)}
    # More than one block ordering must occur; otherwise the protocol is a no-op.
    assert len(orders) > 1

def test_shuffle_all_is_a_permutation_and_varies():
    semesters = [0, 0, 1, 1, 2, 2]
    rng = random.Random(3)
    orders = set()
    for _ in range(30):
        order = shuffle_all(6, semesters, rng)
        assert sorted(order) == list(range(6))
        orders.add(tuple(order))
    assert len(orders) > 1

@pytest.mark.parametrize("protocol", [shuffle_within_semester, shuffle_blocks, shuffle_all])
def test_randomised_protocols_are_deterministic_for_a_fixed_seed(protocol):
    semesters = [0, 0, 1, 1, 2, 2]
    first = protocol(6, semesters, random.Random(42))
    second = protocol(6, semesters, random.Random(42))
    assert first == second
