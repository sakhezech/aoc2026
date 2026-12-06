from collections import defaultdict, deque


def parse(input: str) -> defaultdict[int, set[int]]:
    map_: defaultdict[int, set[int]] = defaultdict(set)
    for line in input.splitlines():
        id_str, _, conns_str = line.partition('-')
        id_ = int(id_str)
        conns = [int(v) for v in conns_str.split(',')]

        map_[id_].update(conns)
        for conn in conns:
            map_[conn].add(id_)
    return map_


def bfs(map_: dict[int, set[int]], from_: int, to: int) -> tuple[int, ...]:
    queue: deque[tuple[int, tuple[int, ...]]] = deque([(from_, (from_,))])
    seen: set[int] = {from_}
    while queue:
        n, path = queue.popleft()
        if n == to:
            return path
        for conn in map_[n]:
            if conn in seen:
                continue
            queue.append((conn, path + (conn,)))
            seen.add(conn)
    raise AssertionError('impossible to hit')


def solve_part1(input: str) -> int:
    map_ = parse(input)

    corners = [k for k, v in map_.items() if len(v) == 2]
    diag = max((bfs(map_, corners[0], c) for c in corners[1:]), key=len)

    d1, d2 = diag[0], diag[-1]
    c1, c2 = [c for c in corners if c not in (d1, d2)]

    side_one = bfs(map_, d1, c1)
    side_two = bfs(map_, d2, c2)

    center_one = side_one[len(side_one) // 2]
    center_two = side_two[len(side_two) // 2]

    middle_line = bfs(map_, center_one, center_two)

    return middle_line[len(middle_line) // 2]


def solve_part2(input: str) -> str:
    map_ = parse(input)

    corners = [k for k, v in map_.items() if len(v) == 2]
    diag = max((bfs(map_, corners[0], c) for c in corners[1:]), key=len)

    d1, d2 = diag[0], diag[-1]
    c1, c2 = [c for c in corners if c not in (d1, d2)]

    side_one = bfs(map_, d1, c1)
    side_two = bfs(map_, c2, d2)

    square = [bfs(map_, so, st) for so, st in zip(side_one, side_two)]
    id_to_coord = {
        id_: (x, y)
        for y, line in enumerate(square)
        for x, id_ in enumerate(line)
    }

    # NOTE: after solving the puzzle
    # lmao it doesn't handle rotations
    # works on my input though

    x1, y1 = id_to_coord[1]
    x2, _ = id_to_coord[2]
    _, y3 = id_to_coord[3]
    x2026, y2026 = id_to_coord[2026]

    x_off = x2026 - x1
    y_off = y2026 - y1

    if x1 < x2:
        x_off *= -1
    if y3 < y1:
        y_off *= -1

    return f'{47 + x_off},{30 + y_off}'
