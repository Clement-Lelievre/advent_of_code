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


if __name__ == "__main__":
    assert solve(EXAMPLE_INP) == "dceacbed"
    solve(INP)
