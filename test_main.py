"""Sample + differential fuzz vs Bellman-Ford brute force."""
import random
import subprocess
import sys

sys.path.insert(0, ".")
from main import solve


def brute(n, edges, hubs):
    INF = float("inf")
    dist = [INF] * n
    for h in hubs:
        dist[h] = 0
    for _ in range(n):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    reach = [d for d in dist if d < INF]
    return f"{len(reach)} {sum(reach)}"


def encode(maps):
    lines = [str(len(maps))]
    for n, edges, hubs in maps:
        lines.append(f"{n} {len(edges)} {len(hubs)}")
        lines.append(" ".join(map(str, hubs)))
        lines += [f"{u} {v} {w}" for u, v, w in edges]
    return ("\n".join(lines) + "\n").encode()


def main():
    sample = b"1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n"
    out = subprocess.run([sys.executable, "main.py"], input=sample,
                         capture_output=True, check=True).stdout
    assert out == b"5 11\n", out

    rng = random.Random(20261216)
    trials = 0
    for trial in range(400):
        maps = []
        expected = []
        for _ in range(rng.randint(1, 4)):
            n = rng.choice([1, 2, 3, 5, 10, 30, 80])
            # Regimes: zero weights, tiny weights, huge weights, dense parallel.
            wmax = rng.choice([0, 1, 5, 100, 10**6])
            m = rng.randint(0, min(25000, n * rng.choice([0, 1, 3, 20])))
            edges = [(rng.randrange(n), rng.randrange(n), rng.randint(0, wmax))
                     for _ in range(m)]
            hubs = rng.sample(range(n), rng.randint(1, min(10, n)))
            maps.append((n, edges, hubs))
            expected.append(brute(n, edges, hubs))
        got = solve(encode(maps)).decode().splitlines()
        assert got == expected, (trial, got, expected)
        trials += len(maps)
    print(f"OK sample, fuzz {trials} maps vs Bellman-Ford 0 mismatch")


if __name__ == "__main__":
    main()
