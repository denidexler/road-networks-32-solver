# Road Networks solver v3: _json scanner parse, packed Dijkstra, Dial small weights.
import gc
gc.disable()
from os import environ, listdir, makedirs
from _heapq import heappush, heappop, heapify
from itertools import islice

try:
    from _json import make_scanner
    class _Ctx:
        object_hook = None
        object_pairs_hook = None
        parse_int = int
        parse_float = float
        parse_constant = None
        strict = True
        memo = {}
    _scan = make_scanner(_Ctx())
    _TR = bytes.maketrans(b' \n', b',,')
    def _parse(data):
        return _scan((b'[' + data[:-1].translate(_TR) + b']').decode(), 0)[0]
except Exception:
    def _parse(data):
        return list(map(int, data.split()))

def solve_bytes(data):
    push = heappush
    pop = heappop
    a = _parse(data)
    if not a:
        return b""
    it = iter(a)
    out = []
    INF = 1 << 62
    idx = 1
    for _ in range(next(it)):
        n = next(it); m = next(it); s = next(it); idx += 3
        hubs = [next(it) for _ in range(s)]; idx += s
        if n <= 128 and m >= 150 * n:
            mat = [INF] * (n * n)
            for u, v, w in islice(zip(it, it, it), m):
                k = u * n + v
                if w < mat[k]:
                    mat[k] = w
            idx += 3 * m
            dist = [INF] * n
            for h in hubs:
                dist[h] = 0
            done = bytearray(n)
            count = 0
            total = 0
            for _ in range(n):
                u = -1
                best = INF
                for i in range(n):
                    if not done[i] and dist[i] < best:
                        best = dist[i]
                        u = i
                if u < 0:
                    break
                done[u] = 1
                count += 1
                total += best
                base = u * n
                for v in range(n):
                    nd = best + mat[base + v]
                    if nd < dist[v]:
                        dist[v] = nd
            out.append(f"{count} {total}")
            continue
        C = None
        if m and max(a[idx + 2:idx + 98:3], default=0) <= 10:
            C = max(a[idx + 2:idx + 3 * m:3])
            if C > 10:
                C = None
        adj = [[] for _ in range(n)]
        for u, v, w in islice(zip(it, it, it), m):
            adj[u].append(w << 13 | v)
        idx += 3 * m
        if C is None:
            dist = [INF] * n
            pq = []
            for h in hubs:
                if dist[h]:
                    dist[h] = h
                    pq.append(h)
            heapify(pq)
            count = 0
            total = 0
            while pq:
                x = pop(pq)
                u = x & 8191
                if dist[u] < 0:
                    continue
                dist[u] = -1
                count += 1
                total += x >> 13
                if count == n:
                    break
                base = x - u
                for e in adj[u]:
                    v = e & 8191
                    ne = base + e
                    if ne < dist[v]:
                        dist[v] = ne
                        push(pq, ne)
        else:
            dist = [INF] * n
            width = C + 1
            buckets = [[] for _ in range(width)]
            pending = 0
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
                    pending += 1
            count = 0
            total = 0
            cur = 0
            while pending:
                bi = cur % width
                b = buckets[bi]
                if not b:
                    for off in range(1, width):
                        if buckets[(bi + off) % width]:
                            cur += off
                            break
                    continue
                while b:
                    u = b.pop()
                    pending -= 1
                    if dist[u] != cur:
                        continue
                    dist[u] = -1
                    count += 1
                    total += cur
                    if count == n:
                        pending = 0
                        break
                    for e in adj[u]:
                        v = e & 8191
                        w = e >> 13
                        nd = cur + w
                        if nd < dist[v]:
                            dist[v] = nd
                            j = bi + w
                            if j >= width:
                                j -= width
                            buckets[j].append(v)
                            pending += 1
        out.append(f"{count} {total}")
    return ("\n".join(out) + "\n").encode()

def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(out_dir, exist_ok=True)
    for name in listdir(in_dir):
        if name.endswith(".in"):
            with open(f"{in_dir}/{name}", "rb") as f:
                result = solve_bytes(f.read())
            with open(f"{out_dir}/{name[:-3]}.out", "wb") as f:
                f.write(result)

if __name__ == "__main__":
    main()
