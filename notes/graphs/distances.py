"""Cross-check the offline explorer, layer counts and circular ladder."""
import json
from pathlib import Path
from collections import Counter


def layers(adj, start):
    seen, ring = set(), {start}
    groups = []
    while ring:
        groups.append(ring)
        seen.update(ring)
        ring = set.union(*(adj[v] for v in ring)) - seen
    if len(seen) != len(adj):
        raise ValueError("disconnected")
    return groups


def verify(adj, diameter):
    profiles = Counter()
    for v in range(len(adj)):
        rings = layers(adj, v)
        if len(rings) != diameter + 1:
            raise ValueError(f"incorrect eccentricity at vertex {v}")
        profiles[tuple(map(len, rings))] += 1
    return profiles


root = Path(__file__).resolve().parent
html = (root / 'explore.html').read_text(encoding='utf-8')
data, _ = json.JSONDecoder().raw_decode(html.split('const data=', 1)[1])
cases = [(260, 3, 8, [1,3,6,12,24,46,75,69,24], 5),
         (162, 4, 5, [1,4,12,34,68,43], 1),
         (344, 5, 5, [1,5,20,72,151,95], 4)]
if len(data) != len(cases):
    raise ValueError("missing or extra graph")
for index, (n, degree, diam, sizes, distinct) in enumerate(cases, 1):
    label = f"G{index:03d}"
    edges = [list(map(int, line.split())) for line in
             (root / label / "edges.txt").read_text().splitlines()]
    if data[index-1] != [n, degree, diam, edges]:
        raise ValueError("edge list and explorer disagree")
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    profile = verify(adj, diam)
    if list(map(len, layers(adj, 0))) != sizes or len(profile) != distinct:
        raise ValueError(label)
    if index == 1:
        path = [0,91,211,6,74,15,136,127,11]
        if adj[0] != {91,138,169} or path[-1] not in layers(adj, 0)[8] or any(
                v not in adj[u] for u, v in zip(path, path[1:])):
            raise ValueError("example route")
    print(label, "layers from zero", sizes, "distinct profiles", len(profile))
ladder = [{r*130+(i-1)%130, r*130+(i+1)%130, (1-r)*130+i}
          for r in range(2) for i in range(130)]
verify(ladder, 66)
print("Circular ladder: 260 vertices, diameter 66")
