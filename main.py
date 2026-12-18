import os
from heapq import heappush, heappop

def solve_bytes(data: bytes) -> bytes:
    a = list(map(int, data.split()))
    if not a:
        return b""
    i = 1
    out = []
    INF = 10**18
    push = heappush
    pop = heappop
    for _ in range(a[0]):
        n, m, s = a[i], a[i+1], a[i+2]
        i += 3
        hubs = a[i:i+s]
        i += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            adj[a[i]].append(a[i+1] << 20 | a[i+2])
            i += 3
        dist = [INF] * n
        pq = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                pq.append(h)
        count = 0
        total = 0
        while pq:
            x = pop(pq)
            u = x & 8191
            d = x >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(pq, nd << 13 | v)
        out.append(str(count) + " " + str(total))
    return ("\n".join(out) + "\n").encode()

def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            with open(os.path.join(in_dir, name), "rb") as f:
                result = solve_bytes(f.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
                f.write(result)

if __name__ == "__main__":
    main()
