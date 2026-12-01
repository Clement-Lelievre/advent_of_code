"""First time this year I write code, it feels weird and rusty!
let's do it without assistance for the fun"""

from collections import Counter, defaultdict

EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

ACT = """..."""


def sol(inp: str) -> int:
    mc = Counter(inp.split())
    a, b, c = map(int, [nb for nb, *_ in mc.most_common(3)])
    ans = a * b * c
    return ans


def sol2(inp: str) -> int:
    d = defaultdict(int)
    for nb in map(int, inp.split()):
        d[nb] += 1
    ans = 1
    for _ in range(3):
        m = min(d, key=d.get)
        ans *= m
        d.pop(m)
    return ans


if __name__ == "__main__":
    assert sol(EXAMPLE) == 186276
    print(sol(ACT))
    assert (a := sol2(EXAMPLE)) == 193050, f"found {a}"
    print(sol2(ACT))
