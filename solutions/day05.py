import itertools
import sys
from collections.abc import Callable
from functools import partial


def add(num: int, state: int) -> int:
    state *= 10
    state += num
    return state


def mul(num: int, state: int) -> int:
    return state * num


def del_(num: int, state: int) -> int:
    return state // num


def rep(from_: int, to: int, state: int) -> int:
    return int(str(state).replace(str(from_), str(to)))


def oct_(state: int) -> int:
    return int(oct(state)[2:])


def bksp(state) -> None:
    return state // 10


def parse(string: str) -> list[Callable[[int], int]]:
    buttons = []
    for button_str in string.split():
        if button_str == '[oct]':
            buttons.append(oct_)
        elif button_str == '[bksp]':
            buttons.append(bksp)
        elif button_str[1] == '*':
            buttons.append(partial(mul, int(button_str[2:-1])))
        elif button_str[1] == '/':
            buttons.append(partial(del_, int(button_str[2:-1])))
        elif '->' in button_str:
            ll_str, _, rr_str = button_str.partition('->')
            ll = int(ll_str[1:])
            rr = int(rr_str[:-1])
            buttons.append(partial(rep, ll, rr))
        else:
            buttons.append(partial(add, int(button_str[1:-1])))
    return buttons


def solve_part1(input: str) -> int:
    buttons = parse(input)
    buttons.append(lambda x: x)
    seen: set[int] = set()
    for f1, f2, f3 in itertools.product(buttons, repeat=3):
        seen.add(f1(f2(f3(0))))
    return sum(seen)


def solve_part2(input: str) -> int:
    sys.setrecursionlimit(2**16)
    buttons = parse(input)
    seen: set[int] = set()

    def inner(num: int) -> None:
        if num >= 10000 or num in seen:
            return
        seen.add(num)

        for result in [f(num) for f in buttons]:
            inner(result)

    inner(0)
    return sum(seen)
