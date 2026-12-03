import itertools


def solve_part1(input: str) -> int:
    # NOTE: after solving the puzzle
    # at first i had a defaultdict here without y2 in map check
    # it gave me 'dictionary changed size during iteration'
    # then i changed it to a simple dict with setdefault
    # it game me KeyError as expected
    # then i added y2 in map check
    # i should have kept defaultdict and added the check
    # but oh well
    map: dict[int, set[int]] = {}
    total = 0
    for y, line in enumerate(input.splitlines()):
        for x, char in enumerate(line):
            if char == '#':
                map.setdefault(y, set())
                map[y].add(x)
    for y1, xs in map.items():
        if len(xs) < 2:
            continue
        # NOTE: after solving the puzzle
        # diff = abs(x2 - x1) is way prettier than sorted(xs)
        for x1, x2 in itertools.combinations(sorted(xs), r=2):
            diff = x2 - x1
            y2 = y1 + diff
            if y2 in map and x1 in map[y2] and x2 in map[y2]:
                total += 1
    return total


def solve_part2(input: str) -> int:
    points = set()
    seen = set()
    total = 0
    for y, line in enumerate(input.splitlines()):
        for x, char in enumerate(line):
            if char == '#':
                points.add((x, y))

    for p1, p2 in itertools.combinations(points, r=2):
        x1, y1 = p1
        x2, y2 = p2

        x_diff = x2 - x1
        y_diff = y2 - y1

        x3 = x2 - y_diff
        y3 = y2 + x_diff

        x4 = x1 - y_diff
        y4 = y1 + x_diff

        p3 = (x3, y3)
        p4 = (x4, y4)

        square = tuple(sorted([p1, p2, p3, p4]))
        if square not in seen and p3 in points and p4 in points:
            total += 1
            seen.add(square)

    # NOTE: after solving the puzzle
    # just return len(seen) no need to track total
    return total


# NOTE: added after solving the puzzle
# no seen tracking (and faster) verison
def extra_part2_0(input: str) -> int:
    total = 0
    points = {
        (x, y)
        for y, line in enumerate(input.splitlines())
        for x, char in enumerate(line)
        if char == '#'
    }

    for p1, p2 in itertools.combinations(sorted(points), r=2):
        x1, y1 = p1
        x2, y2 = p2

        if x1 > x2 or y1 >= y2:
            continue

        x_diff = x2 - x1
        y_diff = y2 - y1

        x3 = x2 - y_diff
        y3 = y2 + x_diff

        x4 = x1 - y_diff
        y4 = y1 + x_diff

        p3 = (x3, y3)
        p4 = (x4, y4)

        if p3 in points and p4 in points:
            total += 1

    return total
