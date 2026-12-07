def solve_part1(input: str) -> str:
    map_ = {}
    not_done = {}
    for line in input.splitlines():
        if 'is at' in line:
            name, _, _, coords_str = line.split()
            map_[name] = tuple(map(int, coords_str.split(',')))
        if ' from ' in line:
            name, _, coords_str, _, from_ = line.split()
            x_off, y_off = map(int, coords_str.split(','))
            not_done[name] = ('offset', (x_off, y_off), from_)
        if ' between ' in line:
            name, _, _, n1, _, n2 = line.split()
            not_done[name] = ('between', n1, n2)

    i = 0
    while not_done:
        for name, (type_, a, b) in not_done.items():
            if type_ == 'offset':
                if b not in map_:
                    continue
                x_off, y_off = a
                x, y = map_[b]
                map_[name] = (x + x_off, y + y_off)
                not_done.pop(name)
                break
            elif type_ == 'between':
                if a not in map_ or b not in map_:
                    continue
                x1, y1 = map_[a]
                x2, y2 = map_[b]
                map_[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
                not_done.pop(name)
                break
        i += 1
        if i >= 10000:
            break

    return ','.join(str(v) for v in map_['SHOVEL'])
