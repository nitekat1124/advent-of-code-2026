from utils.solution_base import SolutionBase
import networkx as nx


class Solution(SolutionBase):
    def get_possibles(self, _dir, is_connectable):
        # if _dir == (-1, 0):
        #     if is_connectable:
        #         return set(["L", "J", "|"])
        #     else:
        #         return set(["F", "7", "-"])
        # elif _dir == (1, 0):
        #     if is_connectable:
        #         return set(["F", "7", "|"])
        #     else:
        #         return set(["L", "J", "-"])
        # elif _dir == (0, -1):
        #     if is_connectable:
        #         return set(["J", "7", "-"])
        #     else:
        #         return set(["L", "F", "|"])
        # elif _dir == (0, 1):
        #     if is_connectable:
        #         return set(["L", "F", "-"])
        #     else:
        #         return set(["J", "7", "|"])
        directions = {
            "|": {(-1, 0), (1, 0)},
            "-": {(0, -1), (0, 1)},
            "F": {(1, 0), (0, 1)},
            "7": {(1, 0), (0, -1)},
            "L": {(-1, 0), (0, 1)},
            "J": {(-1, 0), (0, -1)},
        }
        if is_connectable:
            return set(k for k, v in directions.items() if _dir in v)
        else:
            return set(k for k, v in directions.items() if _dir not in v)

    def found_guessable(self, _map):
        guessable = set()
        w = len(_map[0])
        h = len(_map)

        for y in range(h):
            for x in range(w):
                if _map[y][x] != ".":
                    continue
                impossible = 0
                confirmed = 0
                dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for dy, dx in dirs:
                    _ny, _nx = y + dy, x + dx
                    _ndir = (-dy, -dx)
                    if not (0 <= _ny < h) or not (0 <= _nx < w) or _map[_ny][_nx] == "#" or _map[_ny][_nx] in self.get_possibles(_ndir, False):
                        impossible += 1
                        continue
                    if _map[_ny][_nx] in self.get_possibles(_ndir, True):
                        confirmed += 1
                        continue

                if impossible == 2 or confirmed == 2:
                    guessable.add((y, x))
        return guessable

    def update_map(self, _map, found):
        for y, x in found:
            dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            possibles = []
            for dy, dx in dirs:
                _ny, _nx = y + dy, x + dx
                _dir = (dy, dx)
                _ndir = (-dy, -dx)
                if 0 <= _ny < len(_map) and 0 <= _nx < len(_map[0]):
                    if _map[_ny][_nx] == ".":
                        continue
                    is_connect = _map[_ny][_nx] in self.get_possibles(_ndir, True)
                    possibles.append(self.get_possibles(_dir, is_connect))
                else:
                    possibles.append(self.get_possibles(_dir, False))

            guess = possibles.pop(0)
            while possibles:
                guess &= possibles.pop(0)

            if len(guess) == 1:
                _map[y][x] = guess.pop()

        return _map

    def calc_time(self, _map, print_time):
        time = 0

        w = len(_map[0])
        h = len(_map)
        for y in range(h):
            for x in range(w):
                cell = _map[y][x]
                if cell in print_time:
                    time += print_time[cell] * (1 + y + x * 1000)
        return time

    def part1(self, data):
        _map = [list(row) for row in data]
        print_time = {
            "|": 2,
            "-": 3,
            "F": 5,
            "7": 7,
            "L": 11,
            "J": 13,
        }

        while found := self.found_guessable(_map):
            _map = self.update_map(_map, found)

        _time = self.calc_time(_map, print_time)
        return _time

    def repair_map(self, _map):
        directions = {
            "|": {(-1, 0), (1, 0)},
            "-": {(0, -1), (0, 1)},
            "F": {(1, 0), (0, 1)},
            "7": {(1, 0), (0, -1)},
            "L": {(-1, 0), (0, 1)},
            "J": {(-1, 0), (0, -1)},
        }

        cells = {(y, x): c for y, row in enumerate(_map) for x, c in enumerate(row) if c != "#"}

        possible = nx.Graph()
        possible.add_nodes_from(cells)

        confirmed = nx.Graph()
        confirmed.add_nodes_from(cells)

        for (y, x), c in cells.items():
            for dy, dx in [(1, 0), (0, 1)]:
                if c != "." and (dy, dx) not in directions[c]:
                    continue

                a = (y, x)
                b = (y + dy, x + dx)

                if b not in cells:
                    continue

                nc = cells[b]
                if nc != "." and (-dy, -dx) not in directions[nc]:
                    continue

                possible.add_edge(a, b)

                if c != "." or nc != ".":
                    confirmed.add_edge(a, b)

        while True:
            if possible.number_of_edges() == confirmed.number_of_edges():
                break

            for a in cells:
                poss = set(possible[a])
                conf = set(confirmed[a])

                if len(conf) == 2:
                    for b in poss - conf:
                        possible.remove_edge(a, b)
                elif len(poss) == 2:
                    for b in poss - conf:
                        confirmed.add_edge(a, b)

            # remove possible smaller cycle
            for group in nx.connected_components(confirmed):
                if len(group) == len(cells):
                    break

                for a in group:
                    for b in list(possible[a]):
                        if b in group and not confirmed.has_edge(a, b):
                            possible.remove_edge(a, b)

        for c in confirmed:
            y, x = c
            tmp = set([(_ny - y, _nx - x) for _ny, _nx in confirmed[c]])
            _map[y][x] = [k for k, v in directions.items() if tmp == v][0]

        return _map

    def part2(self, data):
        _map = [list(row) for row in data]
        print_time = {
            "|": 2,
            "-": 3,
            "F": 5,
            "7": 7,
            "L": 11,
            "J": 13,
        }

        while found := self.found_guessable(_map):
            _map = self.update_map(_map, found)

        _map = self.repair_map(_map)

        _time = self.calc_time(_map, print_time)
        return _time
