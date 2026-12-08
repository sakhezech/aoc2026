import math


def solve_part1(input: str) -> str:
    lines = input.splitlines()
    passwd = list(lines[0].split()[-1])
    start = int(lines[1].split()[-1])
    pwd_len = int(lines[2].split()[-1])

    i = 1
    while len(passwd) <= start + pwd_len:
        slic = passwd[i - 1 : 2 * i - 1]
        passwd.extend(reversed(slic))
        i += 1
    return ''.join(passwd[start - 1 : start + pwd_len - 1])


def solve_part2(input: str) -> str:
    lines = input.splitlines()
    passwd = list(lines[0].split()[-1])
    start = int(lines[1].split()[-1]) + 100000000000000
    pwd_len = int(lines[2].split()[-1])

    # x**2 + x - 2*(start+pwd_len-len(passwd)) = 0
    a = 1
    b = 1
    c = -2 * (start + pwd_len - len(passwd))
    x = math.ceil((-b + math.sqrt(b**2 - 4 * a * c)) / (2 * a))

    prev_len = len(passwd) + ((x - 1) ** 2 + (x - 1)) // 2

    i = 1
    while len(passwd) <= x * 2:
        slic = passwd[i - 1 : 2 * i - 1]
        passwd.extend(reversed(slic))
        i += 1

    offset = start - prev_len
    new_segment = passwd[x + x - 1 : x - 1 : -1]
    return ''.join(new_segment[offset : offset + pwd_len])
