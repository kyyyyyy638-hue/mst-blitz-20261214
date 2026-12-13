import heapq
import io
import random
import unittest

from main import mst_weight


MAX_WEIGHT = (1 << 62) - 1


def prim(vertex_count, edges):
    neighbors = [[] for _ in range(vertex_count)]
    for u, v, weight in edges:
        neighbors[u].append((weight, v))
        neighbors[v].append((weight, u))

    seen = set()
    pending = [(0, 0)]
    total = 0
    while pending:
        weight, vertex = heapq.heappop(pending)
        if vertex in seen:
            continue
        seen.add(vertex)
        total += weight
        if len(seen) == vertex_count:
            return total
        for edge in neighbors[vertex]:
            if edge[1] not in seen:
                heapq.heappush(pending, edge)
    return -1


class MinimumSpanningTreeTests(unittest.TestCase):
    def check_graph(self, vertex_count, edges, expected=None):
        lines = [f'{vertex_count} {len(edges)}\n']
        lines.extend(f'{u} {v} {weight}\n' for u, v, weight in edges)
        graph = io.BytesIO(''.join(lines).encode('ascii'))
        reference = prim(vertex_count, edges)
        if expected is not None:
            self.assertEqual(reference, expected)
        self.assertEqual(mst_weight(graph), reference)

    def test_edge_cases(self):
        cases = [
            (1, [(0, 0, MAX_WEIGHT)], 0),
            (4, [(0, 1, 0), (1, 0, 0), (2, 3, 0), (2, 2, 0)], -1),
            (3, [(0, 1, MAX_WEIGHT), (1, 0, MAX_WEIGHT - 1),
                 (1, 2, MAX_WEIGHT), (0, 0, 0)], 2 * MAX_WEIGHT - 1),
            (3, [(0, 1, 0), (1, 2, 0), (2, 0, 0)], 0),
            (6, [(u, u + 1, MAX_WEIGHT) for u in range(5)], 5 * MAX_WEIGHT),
        ]
        for vertex_count, edges, expected in cases:
            with self.subTest(vertex_count=vertex_count, expected=expected):
                self.check_graph(vertex_count, edges, expected)

    def test_random_graphs(self):
        rng = random.Random(20261214)
        weights = [0, 0, 1, 1, 2, MAX_WEIGHT - 2, MAX_WEIGHT - 1, MAX_WEIGHT]
        for trial in range(1500):
            vertex_count = rng.randint(1, 16)
            weights[-1] = rng.randrange(MAX_WEIGHT + 1)
            edges = []
            # Seed half the graphs with a tree, then add arbitrary edges.
            if trial % 2 == 0:
                edges.extend((v, rng.randrange(v), rng.choice(weights))
                             for v in range(1, vertex_count))
            for _ in range(rng.randrange(4 * vertex_count + 1)):
                u, v = rng.randrange(vertex_count), rng.randrange(vertex_count)
                edges.append((u, v, rng.choice(weights)))
            rng.shuffle(edges)
            with self.subTest(trial=trial):
                self.check_graph(vertex_count, edges)


if __name__ == '__main__':
    unittest.main()
