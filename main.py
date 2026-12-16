"""Shortest paths from the nearest hub, for up to 32 road networks.

Input (stdin, or /input/<id>.in when stdin is empty/a terminal):
    T
    per network: N M S / S hub ids / M lines "u v w" (directed, w >= 0)
Output per network: "<reachable count> <sum of shortest distances>".

One multi-source Dijkstra per network: every hub starts in the heap at
distance 0, so each node is settled once with its nearest-hub distance.
"""

import glob
import sys
from heapq import heappop, heappush


def read_input():
    if sys.stdin.isatty():
        data = b""
    else:
        data = sys.stdin.buffer.read()
    if not data.strip():
        files = sorted(glob.glob("/input/*.in"))
        if files:
            with open(files[0], "rb") as fh:
                data = fh.read()
    return data


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    lines = []
    # Max real distance is bounded by 4999 edges of at most 10^6.
    inf = 10 ** 18
    for _ in range(t):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        # One C-made slice, then zip(it, it, it) hands out (u, v, w)
        # triples without per-edge index arithmetic in Python.
        it = iter(nums[pos:pos + 3 * m])
        pos += 3 * m
        for u, v, w in zip(it, it, it):
            if u != v:  # a self-loop can never shorten a distance
                adj[u].append((v, w))
        dist = [inf] * n
        heap = []
        for h in hubs:
            if dist[h] > 0:
                dist[h] = 0
                heappush(heap, (0, h))
        reachable = 0
        total = 0
        pop = heappop
        push = heappush
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            reachable += 1
            total += d
            if reachable == n:
                break  # every node settled; stale heap entries remain
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        lines.append(f"{reachable} {total}")
    return "\n".join(lines)


def main():
    out = solve(read_input())
    if out:
        sys.stdout.write(out + "\n")


if __name__ == "__main__":
    main()
