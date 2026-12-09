def solve_part1(input: str) -> int:
    matrix = [list(line) for line in input.splitlines()]

    changed = True

    def get_char(x: int, y: int) -> str:
        if 0 <= x < len(matrix[0]) and 0 <= y < len(matrix):
            return matrix[y][x]
        return '#'

    def set_char(x: int, y: int, char: str) -> None:
        assert 0 <= x < len(matrix[0]) and 0 <= y < len(matrix)
        matrix[y][x] = char

        nonlocal changed
        changed = True

    conn_to_below = ('|', 'F', '7')
    conn_to_above = ('|', 'L', 'J')
    conn_to_left = ('-', '7', 'J')
    conn_to_right = ('-', 'F', 'L')
    conn_to_belowd = conn_to_below + ('.',)
    conn_to_aboved = conn_to_above + ('.',)
    conn_to_leftd = conn_to_left + ('.',)
    conn_to_rightd = conn_to_right + ('.',)

    while changed:
        changed = False
        for y, line in enumerate(matrix):
            for x, char in enumerate(line):
                if get_char(x, y) != '.':
                    continue
                left = get_char(x - 1, y)
                right = get_char(x + 1, y)
                up = get_char(x, y - 1)
                down = get_char(x, y + 1)

                if left in conn_to_right and right in conn_to_left:
                    set_char(x, y, '-')
                elif up in conn_to_below and down in conn_to_above:
                    set_char(x, y, '|')

                elif left in conn_to_right and up in conn_to_below:
                    set_char(x, y, 'J')
                elif down in conn_to_above and right in conn_to_left:
                    set_char(x, y, 'F')
                elif left in conn_to_right and down in conn_to_above:
                    set_char(x, y, '7')
                elif up in conn_to_below and right in conn_to_left:
                    set_char(x, y, 'L')

                if left not in conn_to_rightd and right not in conn_to_leftd:
                    set_char(x, y, '|')
                elif up not in conn_to_belowd and down not in conn_to_aboved:
                    set_char(x, y, '-')

                elif left not in conn_to_rightd and up not in conn_to_belowd:
                    set_char(x, y, 'F')
                elif down not in conn_to_aboved and right not in conn_to_leftd:
                    set_char(x, y, 'J')
                elif left not in conn_to_rightd and down not in conn_to_aboved:
                    set_char(x, y, 'L')
                elif up not in conn_to_belowd and right not in conn_to_leftd:
                    set_char(x, y, '7')

    total = 0
    score_table = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    for y, line in enumerate(matrix):
        for x, char in enumerate(line):
            total += score_table.get(char, 0) * (1 + y + 1000 * x)
    return total
