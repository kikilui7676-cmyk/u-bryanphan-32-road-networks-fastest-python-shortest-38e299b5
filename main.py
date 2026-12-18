import os
import sys
from _heapq import heappop, heappush, heapify
from _json import make_scanner

INF = 1 << 62
_TABLE = bytes.maketrans(b" \n", b",,")


class _Ctx:
    object_hook = None
    object_pairs_hook = None
    parse_float = float
    parse_int = int
    parse_constant = float
    strict = True
    memo = {}


_scan = make_scanner(_Ctx())


def solve(data):
    if not data:
        return ""
    text = data.translate(_TABLE).decode()
    # Input lines end with LF, so text ends with a comma; a trailing 0
    # closes the list and is never read (maps are counted, not scanned).
    nums = _scan("[" + text + "0]" if text.endswith(",") else "[" + text + "]", 0)[0]
    if not nums:
        return ""
    pos = 1
    out = []
    append_out = out.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        seglist = nums[pos:end]
        seg = iter(seglist)
        pos = end
        for u, v, w in zip(seg, seg, seg):
            adj[u].append((w << 13) | v)
        dist = [INF] * n
        count = 0
        total = 0
        maxw = max(seglist[2::3]) if m else 0
        if maxw <= 12 and n * maxw <= 80000:
            width = maxw + 1
            buckets = [[] for _ in range(width)]
            pending = 0
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
                    pending += 1
            cur = 0
            while pending and count < n:
                bucket = buckets[cur % width]
                while bucket and count < n:
                    u = bucket.pop()
                    pending -= 1
                    if dist[u] != cur:
                        continue
                    count += 1
                    total += cur
                    for e in adj[u]:
                        v = e & 8191
                        nd = cur + (e >> 13)
                        if nd < dist[v]:
                            dist[v] = nd
                            buckets[nd % width].append(v)
                            pending += 1
                cur += 1
        else:
            heap = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    heap.append(h)
            heapify(heap)
            push = heappush
            pop = heappop
            while heap:
                x = pop(heap)
                d = x >> 13
                u = x & 8191
                if d != dist[u]:
                    continue
                count += 1
                total += d
                if count == n:
                    break
                for e in adj[u]:
                    v = e & 8191
                    nd = d + (e >> 13)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        append_out("%d %d" % (count, total))
    return "\n".join(out) + "\n"


def main():
    indir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    outdir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    for name in os.listdir(indir):
        if name.endswith(".in"):
            with open(os.path.join(indir, name), "rb") as f:
                data = f.read()
            with open(os.path.join(outdir, name[:-3] + ".out"), "w") as f:
                f.write(solve(data))


if __name__ == "__main__":
    main()
