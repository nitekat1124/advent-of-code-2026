from utils.solution_base import SolutionBase


class Solution(SolutionBase):
    def part1(self, data):
        _map = [list(line) for line in data]
        count = 0
        w = len(_map[0])
        h = len(_map)
        for y in range(h):
            for x in range(w):
                if _map[y][x] == "#":
                    dw = w - x - 1
                    dh = h - y - 1
                    line = min(dw, dh)
                    for i in range(1, line + 1):
                        if _map[y + i][x + i] == "#" and _map[y + i][x] == "#" and _map[y][x + i] == "#":
                            count += 1
        return count

    def part2(self, data):
        _map = [list(line) for line in data]
        count = 0
        w = len(_map[0])
        h = len(_map)
        for y in range(h):
            for x in range(w):
                if _map[y][x] == "#":
                    dw = w - x - 1
                    dh = h - y - 1
                    """
                    line = min(dw, dh)
                    for i in range(1, line + 1):
                        if _map[y + i][x + i] == "#" and _map[y + i][x] == "#" and _map[y][x + i] == "#":
                            count += 1

                    for i2 in range(1, dw + 1):
                        for j2 in range(1, dh + 1):
                            # try:
                            points = [(y + j2, x + i2), (y + j2 + i2, x + i2 - j2), (y + i2, x - j2)]
                            # if len(set(points)) == 3 and all(0 <= py < h and 0 <= px < w and _map[py][px] == "#" for py, px in points):
                            if all(0 <= py < h and 0 <= px < w and _map[py][px] == "#" for py, px in points):
                                count += 1
                            # except IndexError:
                            #     pass
                    """
                    for i2 in range(1, min(dw, dh) + 1):
                        for j2 in range(0, min(x, dh - i2) + 1):
                            if _map[y + j2][x + i2] == "#" and _map[y + i2][x - j2] == "#" and _map[y + i2 + j2][x + i2 - j2] == "#":
                                count += 1
        return count
