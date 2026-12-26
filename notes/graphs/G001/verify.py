"""Verify a single undirected graph using only Python's standard library."""
from collections import deque
from pathlib import Path
import sys

N, DEGREE, DIAMETER = (260, 3, 8)


def check(path):
    graph = [set() for _ in range(N)]
    for line_no, line in enumerate(path.read_text(encoding="ascii").splitlines(), 1):
        u, v = map(int, line.split())
        if not (0 <= u < N and 0 <= v < N) or u == v or v in graph[u]:
            raise ValueError(f"invalid or repeated edge on line {line_no}")
        graph[u].add(v)
        graph[v].add(u)
    if any(len(neighbors) != DEGREE for neighbors in graph):
        raise ValueError("wrong degree")
    diameter = 0
    for source in range(N):
        distance = {source: 0}
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in distance:
                    distance[v] = distance[u] + 1
                    queue.append(v)
                elif distance[u] % 2 == distance[v] % 2:
                    raise ValueError("not bipartite")
        if len(distance) != N:
            raise ValueError("disconnected")
        diameter = max(diameter, max(distance.values()))
    if diameter != DIAMETER:
        raise ValueError(f"unexpected diameter {diameter}")
    print(f"vertices={N} edges={sum(map(len, graph)) // 2} degree={DEGREE}")
    print(f"connected=yes bipartite=yes diameter={diameter}")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("Usage: python3 verify.py [edges.txt]")
    try:
        check(Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("edges.txt"))
    except (ValueError, OSError) as error:
        sys.exit(f"FAIL: {error}")
