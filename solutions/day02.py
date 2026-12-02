def solve_part1(input: str) -> int:
    roygbv = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    pos = 0
    total = 0
    for char in input.strip():
        idx = roygbv[char]
        if idx <= pos:
            move = 6 - pos + idx
        else:
            move = idx - pos
        total += move
        pos = idx
    return total


def solve_part2(input: str) -> int:
    roygbv = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    pos = 0
    total = 0
    for char in sorted(
        input.strip(), key=lambda x: roygbv[x] or 6, reverse=True
    ):
        idx = roygbv[char]
        if idx <= pos:
            move = 6 - pos + idx
        else:
            move = idx - pos
        total += move
        pos = idx
    return total
