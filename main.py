import os
import sys


def solve_batch(data):
    if not data:
        return b""
    it = iter(data.split())
    t = int(next(it))
    out = []
    for _ in range(t):
        r = int(next(it)); c = int(next(it))
        w = c + 2
        open_mask = 0; start = 0; goal = 0
        for row in range(r):
            s = next(it)
            rb = 0
            for ch in reversed(s):
                rb = (rb << 1) | (ch != 35)  # 35 = '#'
            base = (row + 1) * w + 1
            open_mask |= rb << base
            si = s.find(83)  # 'S'
            if si >= 0:
                start = 1 << (base + si)
            ei = s.find(69)  # 'E'
            if ei >= 0:
                goal = 1 << (base + ei)
        if not goal or not start:
            out.append("-1"); continue
        frontier = start; visited = start; dist = 0; ans = -1
        while frontier:
            nxt = ((frontier << 1) | (frontier >> 1) |
                   (frontier << w) | (frontier >> w)) & open_mask & ~visited
            dist += 1
            if nxt & goal:
                ans = dist; break
            if not nxt:
                break
            visited |= nxt; frontier = nxt
        out.append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    # File mode per the brief (/input/<id>.in -> /output/<id>.out);
    # otherwise stdin -> stdout, as in the public sample.
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for n in names:
            with open("/input/" + n, "rb") as f:
                result = solve_batch(f.read())
            with open("/output/" + n[:-3] + ".out", "wb") as f:
                f.write(result)
    else:
        sys.stdout.buffer.write(solve_batch(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
