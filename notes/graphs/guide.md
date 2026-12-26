# 260 vertices, three edges each, and at most eight hops

Suvun · Finite Notes 02

Imagine a transit map with 130 red stations and 130 blue ones. Each station connects to exactly three stations of the opposite color. Every route works in both directions. Can we lay out the connections so that any two stations are at most eight stops apart?

Yes. It takes 390 lines to specify one such map, one edge per line. Checking the eight-hop claim takes a little more care.

## The same budget can buy a 66-hop trip

Arrange the stations in two rings of 130, alternating colors around each ring and reversing the colors on the second one. Connect each station to its two immediate neighbors and its counterpart on the other ring. Every station still has three connections. From position 0 on the outer ring to position 65 on the inner ring, you need 65 steps around a ring and at least one crossing. Every pair is within that bound. This layout has diameter 66.

## Where the branching slows down

Start at station 0. Its neighbors are 91, 138 and 169. Each of these uses one edge to get back to the start, leaving at most two ways forward. For the first four hops the new stations arrive in perfect doubling order. On the fifth hop there are 48 potential forward steps but only 46 new stations. Some routes have met.

| Hops from 0 | Newly reached | Total reached |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 1 | 3 | 4 |
| 2 | 6 | 10 |
| 3 | 12 | 22 |
| 4 | 24 | 46 |
| 5 | 46 | 92 |
| 6 | 75 | 167 |
| 7 | 69 | 236 |
| 8 | 24 | 260 |

## Could there be a shortcut?

Here is an eight-hop route from 0 to 11.

**0 → 91 → 211 → 6 → 74 → 15 → 136 → 127 → 11**

That gives an upper bound on the distance. Perhaps a route through 138 takes only six hops. To rule it out, expand every station in the current layer before moving to the next, skipping all previously visited stations. This is breadth-first search. Station 11 first appears in layer eight, after the search has exhausted every shorter possibility.

What if some other starting station has a longer trip? Run the search from all 260 vertices. Each start has a farthest vertex exactly eight hops away. The maximum of these distances is the graph's diameter.

## Reproduce the layers

Save G001's edges.txt from the [project directory](README.md) beside this script and run it from that directory.

~~~python
from collections import defaultdict
from pathlib import Path

adj = defaultdict(set)
for line in Path("edges.txt").read_text().splitlines():
    a, b = map(int, line.split())
    adj[a].add(b)
    adj[b].add(a)

def layers(start):
    seen, ring = set(), {start}
    while ring:
        yield ring
        seen.update(ring)
        ring = set.union(*(adj[v] for v in ring)) - seen
    assert seen == set(adj)

rings = list(layers(0))
print([len(r) for r in rings])
print(11 in rings[8])
print({len(list(layers(v))) - 1 for v in adj})
~~~

The last two lines print True and {8}. Sets collapse duplicate edges. The full verifier separately checks simplicity, degrees and bipartiteness.

## A second experiment

Download explore.html from the same directory and open it offline. Select G002. Regardless of your starting vertex, the six layers have sizes 1, 4, 12, 34, 68 and 43. Return to G001 and try to find two starts with different layer sizes. The maximum distance stays the same even as the layers change.

G002 has 162 vertices of degree four. G003 has 344 vertices of degree five. Both have diameter five, but the two constructions are different. Those counts alone tell us little about the effect of adding an edge to an existing network.

The three edge lists establish attainable sizes. No claim of optimality, priority or a new record is made. AI tools contributed to construction, writing and verification. No external human review is claimed.
