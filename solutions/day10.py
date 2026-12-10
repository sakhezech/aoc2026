from collections import deque


def bfs(map_: list[list[str]], from_: tuple[int, int]) -> int:
    seen: set[tuple[int, int]] = set()
    queue: deque[tuple[int, int]] = deque((from_,))
    parent: dict[tuple[int, int], tuple[int, int]] = {}
    while queue:
        xy = queue.popleft()
        if xy in seen:
            continue
        seen.add(xy)

        x, y = xy
        if map_[y][x] == 'S':
            c = 0
            while xy := parent.get(xy):
                c += 1
            return c
        if map_[y][x] == '#':
            continue

        for new_xy in [
            (x + 1, y),
            (x - 1, y),
            (x, y + 1),
            (x, y - 1),
        ]:
            if new_xy not in seen:
                parent[new_xy] = xy
                queue.append(new_xy)

    raise AssertionError('something went wrong')


def solve_part1(input: str) -> int:
    total = 1
    for region in input.split('\n\n'):
        local_sum = 0
        map_ = [list(line) for line in region.splitlines()]
        for y, line in enumerate(map_):
            for x, char in enumerate(line):
                if char == '@':
                    local_sum += bfs(map_, (x, y))
        total *= local_sum
    return total
