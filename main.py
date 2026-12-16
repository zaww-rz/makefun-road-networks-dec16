"""Multi-source shortest paths on up to 32 directed weighted maps.

Fast path, chosen by benchmark per regime (dense parallel roads,
zero-length roads, grids, chains, long roads):
  * all integers parsed by C-level map(int, split);
  * adjacency as list of (v, w) tuple lists -- cheapest build + scan;
  * Dijkstra with packed heap entries (dist << 13 | node) pushed through
    the C _heapq module, avoiding the heapq.py compile cost and tuple
    comparisons;
  * settled-node early stop: once every reachable node is settled the
    remaining heap entries are never touched.
Reads /input/<id>.in, writes /output/<id>.out (stdin/stdout locally).
"""
import os
import sys
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    out_lines = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        adj = [[] for _ in range(n)]
        hubs = nums[pos:pos + s]
        pos += s
        # Build adjacency straight from the flat integer stream.
        end = pos + 3 * m
        it = iter(nums[pos:end])
        for u, v, w in zip(it, it, it):
            adj[u].append((v, w))
        pos = end

        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heappush(heap, h)  # packed: dist 0 << 13 | node
        settled = 0
        total = 0
        push = heappush
        pop = heappop
        while heap:
            packed = pop(heap)
            d = packed >> 13
            u = packed & 8191
            if d != dist[u]:
                continue
            settled += 1
            total += d
            if settled == n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out_lines.append(f"{settled} {total}")
    return ("\n".join(out_lines) + "\n").encode()


def main():
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = os.listdir(in_dir)
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "rb") as fh:
                data = fh.read()
            out = solve(data)
            out_name = name.rsplit(".", 1)[0] + ".out"
            with open(os.path.join("/output", out_name), "wb") as fh:
                fh.write(out)
            return
    sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
