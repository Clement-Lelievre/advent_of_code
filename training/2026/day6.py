from collections import defaultdict

EXAMPLE_INP = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

# 4--9--2
# |  |  |
# 1--6--5
# |  |  |
# 3--8--7

INP = """..."""
# the grid is a square
# I can easily identify the four corners as they're the only points having excatly 2 connectoins
# just like when doing a puzzle
# then I'll try moving down thourhg the grid in a diagonal fashion, for square_side//2 times, leading to the middle point


def solve(connections: str) -> str:
    conn = defaultdict(set)
    for row in connections.splitlines():
        start, end = row.split("-")
        ends = end.split(",")
        conn[start] |= set(ends)
        for s in ends:
            conn[s].add(start)
    corners = [v for v in conn.values() if len(v) == 2]
    # a few checks on the graph-like data structure
    assert len(corners) == 4
    outer_edge_not_corners = [v for v in conn.values() if len(v) == 3]
    assert len(outer_edge_not_corners) == len(conn) - (len(conn) ** 0.5 - 2) ** 2 - len(
        corners
    )
    square_side = len(conn) ** 0.5
    print(
        f"Square side: {square_side} => middle is at pos ({square_side // 2},{square_side // 2} (0-indexed))"
    )
    curr_val = next(k for k, v in conn.items() if len(v) == 2)
    print(f"Starting descent from corner with {curr_val=}")
    seen = {curr_val}
    old_neighs = set()
    assert len(conn[curr_val]) == 2
    for _ in range(int(square_side // 2)):
        # locate both neighbours
        neighs = conn[curr_val]
        # now locate the one val that neighbors these two and that we didn't yet cross
        curr_val = next(
            k
            for k, v in conn.items()
            if len(neighs & v) == 2 and k not in seen and not v & old_neighs
        )

        seen.add(curr_val)
        old_neighs = neighs
    print(f"Middle: {curr_val}")
    return curr_val


if __name__ == "__main__":
    assert solve(EXAMPLE_INP) == "6"
    solve(INP)
