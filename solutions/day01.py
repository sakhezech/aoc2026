import collections
import math


def solve_part1(input: str) -> int:
    counter = collections.Counter([int(v) for v in input.splitlines()])
    return math.prod([v[0] for v in counter.most_common(3)])


def solve_part2(input: str) -> int:
    counter = collections.Counter([int(v) for v in input.splitlines()])
    return math.prod([v[0] for v in counter.most_common()[-3:]])
