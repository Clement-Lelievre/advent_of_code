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


def solve_p2(
    connections: str,
    one_coord=(11, 20),
    two_coord=(10, 22),
    target="7",
) -> tuple[int, int]:
    conn = defaultdict(set)
    for row in connections.splitlines():
        start, end = row.split("-")
        ends = end.split(",")
        conn[start] |= set(ends)
        for s in ends:
            conn[s].add(start)
    assert target in conn and len([v for v in conn.values() if target in v]) >= 2
    square_side = int(len(conn) ** 0.5)
    grid = [
        [""] * square_side for _ in range(square_side)
    ]  # beware here, it's easy to copy the same row ref at each row ind and so then values get overriden everyhwre
    corner = next(k for k, v in conn.items() if len(v) == 2)
    values_placed = set()
    grid[0][0] = corner
    values_placed.add(corner)
    # build the square (do not mind its orientation just yet); start from one corner
    # build row by row: all values have exactly 3 neighbors except both corners

    # build first row
    for col in range(1, square_side - 1):
        grid[0][col] = next(
            k
            for k, v in conn.items()
            if grid[0][col - 1] in v and len(v) == 3 and k not in values_placed
        )
        values_placed.add(grid[0][col])
    # place the corner
    grid[0][col + 1] = next(
        k
        for k, v in conn.items()
        if grid[0][col] in v and len(v) == 2 and k not in values_placed
    )
    values_placed.add(grid[0][col + 1])

    # build subsequent rows, topdown
    for row in range(1, square_side):
        for col in range(square_side):
            grid[row][col] = next(
                k
                for k, v in conn.items()
                if (
                    grid[row][col - 1] in v if col else True
                )  # handle leftmost column edge case
                and grid[row - 1][col] in v
                and k not in values_placed
            )
            values_placed.add(grid[row][col])

    assert len(values_placed) == len(conn), len(values_placed)
    # correct the square's orientation: I need to figure out the offset in the grid I just built rt the one we need with correct orientation

    # find 1,2,3 coords
    coords = {}
    for r in range(square_side):
        for c in range(square_side):
            if grid[r][c] in ("1", "2", "3"):
                coords[grid[r][c]] = (r, c)

    print(f"{coords=}")
    # find the offset between 1 and 2
    actual_offset_row, actual_offset_col = (
        coords["1"][0] - coords["2"][0],
        coords["1"][1] - coords["2"][1],
    )
    target_offset_row, target_offset_col = (
        one_coord[0] - two_coord[0],
        one_coord[1] - two_coord[1],
    )
    print(
        f"{actual_offset_row=} {target_offset_row=} {actual_offset_col=} {target_offset_col=}"
    )
    if actual_offset_row != target_offset_row:
        print("Performing a vertical flip")
        grid = grid[::-1]

    if actual_offset_col != target_offset_col:
        print("Performing a horizontal flip")
        grid = [row[::-1] for row in grid]

    # for row in grid:
    #     print(*row)

    # update the coords dict
    coords = {}
    for r in range(square_side):
        for c in range(square_side):
            if grid[r][c] in ("1", "2", "3"):
                coords[grid[r][c]] = (r, c)
    # lookup and return the coords of val `target`
    for r in range(square_side):
        for c in range(square_side):
            if grid[r][c] == target:
                delta_row = -coords["1"][0] + one_coord[0]
                delta_col = -coords["1"][1] + one_coord[1]
                ans = (
                    r + delta_row,
                    c + delta_col,
                )
                print(f"{ans=}")
                return ans
    raise ValueError("Unreachable")


if __name__ == "__main__":
    assert solve(EXAMPLE_INP) == "6"
    solve(INP)
    assert solve_p2(EXAMPLE_INP) == (12, 22)
    solve_p2(INP, one_coord=(47, 30), two_coord=(29, 59), target="2026")
