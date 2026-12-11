def solve_part1(input: str) -> int:
    acc = 2026
    for line in input.splitlines():
        _, _, left, operation, right, *condition = line.split()
        if condition:
            _, _, gtlt, comp = condition
            if (gtlt == '<' and not acc < int(comp)) or (
                gtlt == '>' and not acc > int(comp)
            ):
                continue
        if operation == '+':
            acc += int(right)
        elif operation == '-':
            acc = int(left) - acc
        else:
            assert False

    return acc
