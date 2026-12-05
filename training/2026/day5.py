import sys
from functools import partial

EXAMPLE_INP = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
INP = """[*5] [*6] [1] [oct] [0->8] [bksp] [7] [/3] [1->9]"""

# for lack of time (and due to some lazyness too) I won't write generic code that handles any input
# instead I'll hardcode the necessary functions


def bksp(n):
    return n // 10


def mul(n, k):
    return n * k


def div(n, k):
    return n // k


def replace(n, a, b):
    return int(str(n).replace(str(a), str(b)))


def append(n, k):
    return int(str(n) + str(k))


def oct_(n):
    return int(oct(n)[2:])


def solve(*ops, start: int = 0) -> int:
    vals = set()
    for op1 in ops:
        for op2 in ops:
            for op3 in ops:
                vals.add(op1(op2(op3(start))))
    return sum(vals)


def solve_p2(*ops) -> int:
    sys.setrecursionlimit(
        5000
    )  # the fact I had to do this could be a smell, but ok "good enough" for fun

    vals = set()

    def recurse(cur_val: int, *ops: list):
        if cur_val in vals:
            return
        vals.add(cur_val)
        for op in ops:
            computed = op(cur_val)
            new = computed if computed <= 9999 else cur_val

            recurse(new, *ops)

    recurse(0, *ops)
    return sum(vals)


if __name__ == "__main__":
    assert (
        solve(
            partial(append, k=9),
            partial(mul, k=9),
            partial(div, k=2),
            partial(replace, a=1, b=9),
            oct_,
            bksp,
        )
        == 4268
    )
    print(
        solve(
            partial(append, k=1),
            partial(append, k=7),
            partial(mul, k=5),
            partial(mul, k=6),
            partial(div, k=3),
            partial(replace, a=0, b=8),
            partial(replace, a=1, b=9),
            oct_,
            bksp,
        )
    )
    s = solve_p2(
        partial(append, k=9),
        partial(mul, k=9),
        partial(div, k=2),
        partial(replace, a=1, b=9),
        oct_,
        bksp,
    )
    assert s == 35_332_647, s

    print(
        solve_p2(
            partial(append, k=1),
            partial(append, k=7),
            partial(mul, k=5),
            partial(mul, k=6),
            partial(div, k=3),
            partial(replace, a=0, b=8),
            partial(replace, a=1, b=9),
            oct_,
            bksp,
        )
    )
