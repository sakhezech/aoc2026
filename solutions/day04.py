def check_pattern(pattern: str, string: str) -> bool:
    for p, s in zip(pattern, string):
        if p == '?' or s == '?' or s is None:
            continue
        if p != s:
            return False
    return True


def merge(pattern: str, string: str) -> str:
    # HACK: prevent truncating pattern on last iteration
    string = string + ('????????????????' * 100)
    return ''.join(p if s == '?' else s for p, s in zip(pattern, string))


def check_barcode(barcode: str, step: int) -> str | None:
    batches = [barcode[i : i + step] for i in range(0, len(barcode), step)]
    pattern = batches[0]
    for part in batches[1:]:
        if not check_pattern(pattern, part):
            return None
        pattern = merge(pattern, part)
    return pattern


def solve_part1(input: str) -> int:
    total = 0
    for barcode in input.splitlines():
        for i in range(len(barcode)):
            pattern = check_barcode(barcode, i + 1)
            if pattern is None:
                continue
            total += len(pattern)
            break
    return total


def solve_part2(input: str) -> int:
    total = 0
    barcode = input.replace('\n', '')
    for i in range(len(barcode)):
        pattern = check_barcode(barcode, i + 1)
        if pattern is None:
            continue
        total += len(pattern)
        break
    return total
