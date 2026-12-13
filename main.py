import os
from operator import itemgetter


def mst_weight(graph):
    vertex_count, edge_count = map(int, graph.readline().split())
    if vertex_count == 1:
        return 0

    remaining = vertex_count - 1
    if edge_count < remaining:
        return -1

    edges = []
    for line in graph:
        u, v, weight = map(int, line.split())
        if u != v:
            edges.append((weight, u, v))
    edges.sort(key=itemgetter(0))

    # Roots store the negative component size. Other entries point to a parent.
    parent = [-1] * vertex_count
    total = 0
    for weight, u, v in edges:
        while parent[u] >= 0:
            p = parent[u]
            if parent[p] >= 0:
                parent[u] = parent[p]
            u = p
        while parent[v] >= 0:
            p = parent[v]
            if parent[p] >= 0:
                parent[v] = parent[p]
            v = p
        if u == v:
            continue
        if parent[u] > parent[v]:
            u, v = v, u
        parent[u] += parent[v]
        parent[v] = u
        total += weight
        remaining -= 1
        if remaining == 0:
            return total
    return -1


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(name for name in os.listdir(input_dir) if name.endswith('.in'))
    with open(os.path.join(input_dir, name), 'rb') as graph:
        answer = mst_weight(graph)
    with open(os.path.join(output_dir, name[:-3] + '.out'), 'wb') as output:
        output.write(f'{answer}\n'.encode('ascii'))


if __name__ == '__main__':
    main()
