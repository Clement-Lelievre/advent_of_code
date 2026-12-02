"""here we go again, https://adventofcode.com/2026/day/2"""

KNOWN_SOLUTIONS = (("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("v" * 6, 35))
PROG = """yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb"""
KNOWN_SOLUTIONS_P2 = (
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
)


def solve_p1(prog: str) -> int:
    total_dist = 0
    section = "roygbv"
    curr = "r"
    # print(f"{prog=}")
    for next_ in prog:
        # print(f"{curr=} {next_=} ")
        dist = (
            section.index(next_) - section.index(curr)
            if section.index(next_) - section.index(curr) > 0
            else 5 - section.index(curr) + section.index(next_) + 1
        )
        total_dist += dist
        # print(f"{total_dist=}")
        curr = next_
    print(total_dist, end="\n\n")
    return total_dist


def solve_p2(prog: str) -> int:
    total_dist = 0
    section = "roygbv"
    curr = "r"
    for next_ in "r" + section[1:][::-1]:
        if next_ in prog:
            dist = (
                section.index(next_) - section.index(curr)
                if section.index(next_) - section.index(curr) > 0
                else 5 - section.index(curr) + section.index(next_) + 1
            )
            total_dist += dist  # move to it
            curr = next_
            total_dist += (prog.count(curr) - 1) * 6

    print(total_dist, end="\n\n")
    return total_dist


if __name__ == "__main__":
    for prog, sol in KNOWN_SOLUTIONS:
        assert (s := solve_p1(prog)) == sol, s
    solve_p1(PROG)

    for prog, sol in KNOWN_SOLUTIONS_P2:
        assert (s := solve_p2(prog)) == sol, s
    solve_p2(PROG)
