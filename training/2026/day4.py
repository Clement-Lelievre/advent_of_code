from itertools import product

a = """rgbrgbrgbr"""
b = "?rv"
c = "o??v???y"
d = "??bg?v??"
e = "??b?????"
f = "???"

INP = "..."


def solve(barcode: str) -> int:
    unique = set(barcode)
    if unique == {"?"} or len(unique) == 2 and "?" in unique:
        return 1
    unique -= {"?"}
    # let's go for a bruteforce solution and then i'll think abt a cleverer solution
    for instruction_len in range(len(unique), len(barcode) + 1):
        # build each possible instruction: it must contain at least once each unique char
        for inst in product(unique, repeat=instruction_len):
            # build the barcode, by repeating the instruction until it has the len of the original barcode
            a, b = divmod(len(barcode), len(inst))
            reconstructed = inst * a + inst[:b]
            assert len(reconstructed) == len(barcode)
            # print(reconstructed)
            # if it matches the barcode, return
            if all(
                barcode_letter == reconstructed_letter
                for barcode_letter, reconstructed_letter in zip(barcode, reconstructed)
                if barcode_letter != "?"
            ):
                return len(inst)
    raise ValueError("unreachable")


if __name__ == "__main__":
    for inp, gt in ((a, 3), (b, 2), (c, 5), (d, 4), (e, 1), (f, 1)):
        assert (n := solve(inp)) == gt, f"expected {gt}, found {n}"
    print(sum(solve(row) for row in INP.strip().splitlines()))
