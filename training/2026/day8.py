EXAMPLE_INP = """Seed: abcde
Password start: 60
Password length: 8"""

INP = """Seed: nrjgmfpv
Password start: 1492
Password length: 16
"""


def solve(inp: str) -> str:
    seed, start, length = [elem.split(": ")[1] for elem in inp.splitlines()]
    start, length = int(start), int(length)
    print(f"{start=} {length=}")
    # extend the seed
    # On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, and copy those letters in the reverse order to the end of the string. So, step 1 would use just the first letter of the string, step 2 would use the 2 letters starting with the 2nd letter in the string
    n = 1
    while len(seed) < start + length - 1:
        seed += seed[n - 1 : n + n - 1][::-1]
        # print(f"{n=}: {seed}")
        n += 1

    # get the password
    ans = seed[start - 1 : start + length - 1]
    assert len(ans) == length
    print(ans)
    return ans


# Step 1:
# abcde
# ^    v
# abcdea

# Step 2:
# abcdea
#  ^^   vv
# abcdeacb

# Step 3:
# abcdeacb
#   ^^^   vvv
# abcdeacbedc

# Step 4:
# abcdeacbedc
#    ^^^^    vvvv
# abcdeacbedccaed


def solve_p2(inp: str) -> str:
    # ofc my p1 slutoin does not scale. 1st idea that comes to mind: get rid of the unneeded leading part of the word
    seed, start, length = [elem.split(": ")[1] for elem in inp.splitlines()]
    start, length = int(start), int(length)
    start += 100000000000000
    print(f"{start=} {length=}")
    # On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, and copy those letters in the reverse order to the end of the string. So, step 1 would use just the first letter of the string, step 2 would use the 2 letters starting with the 2nd letter in the string
    n = 1
    seed_len = len(seed)
    seen = set()
    while seed_len < start + length - 1:
        seed_len += n
        seed = seed[1:] + seed[:n][::-1]
        if seed in seen:
            print("seen", n)
            break
        seen.add(seed)
        # print(f"{n=}: {seed}")
        if n < 5:
            print(f"seed after truncating: {seed} ({n=})")
        n += 1

    start -= n * (n - 1) // 2
    # get the password
    ans = seed[start - 1 : start + length - 1]
    # assert len(ans) == length
    print(f"{ans=}", len(ans))
    return ans


if __name__ == "__main__":
    assert solve(EXAMPLE_INP) == "dceacbed"
    solve(INP)
    assert solve_p2(EXAMPLE_INP) == "edebcaac"
    solve_p2(INP)
