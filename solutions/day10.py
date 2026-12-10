from utils.solution_base import SolutionBase
from collections import deque
from heapq import heappush, heappop
import math


class Solution(SolutionBase):
    def part1(self, data):
        sep = data.count("")
        _maps = []
        for i in range(sep):
            idx = data.index("")
            _maps.append(data[:idx])
            data = data[idx + 1 :]
        _maps.append(data)

        count = []
        for m in _maps:
            _map = [list(row) for row in m]
            c = []
            robots = []
            for y, row in enumerate(_map):
                for x, cell in enumerate(row):
                    if cell == "@":
                        robots.append((x, y))
            for r in robots:
                x, y = r
                # use BFS to find the shortest path to S
                queue = deque([(x, y, 0)])
                visited = set()
                while queue:
                    cx, cy, dist = queue.popleft()
                    if (cx, cy) in visited:
                        continue
                    visited.add((cx, cy))
                    if _map[cy][cx] == "S":
                        c.append(dist)
                        break
                    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < len(_map[0]) and 0 <= ny < len(_map) and _map[ny][nx] != "#":
                            queue.append((nx, ny, dist + 1))
            count.append(sum(c))

        return math.prod(count)

    def part2(self, data):
        sep = data.count("")
        _maps = []
        for i in range(sep):
            idx = data.index("")
            _maps.append(data[:idx])
            data = data[idx + 1 :]
        _maps.append(data)

        count = []
        for m in _maps:
            _map = [list(row) for row in m]
            robots = []
            cells = []
            shelters = []

            for y, row in enumerate(_map):
                for x, cell in enumerate(row):
                    if cell != "#":
                        cells.append((x, y))
                    if cell == "@":
                        robots.append((x, y))
                    if cell == "S":
                        shelters.append((x, y))

            # possible moves for every pos
            moves = {}
            for x, y in cells:
                moves[(x, y)] = tuple((x + dx, y + dy) if (x + dx, y + dy) in cells else (x, y) for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)])

            # distance for every pos to shelter
            distance = {p: 0 for p in shelters}
            queue = deque(shelters)
            while queue:
                p = queue.popleft()
                for np in moves[p]:
                    if np not in distance:
                        distance[np] = distance[p] + 1
                        queue.append(np)

            def max_possible_steps(state):
                return max(distance[p] for p in state)

            # A*
            start = tuple(robots)
            heap = [(max_possible_steps(start), 0, start)]
            visited = {start: 0}
            while heap:
                possible_steps, dist, curr_pos = heappop(heap)
                dist *= -1

                if all(p in shelters for p in curr_pos):
                    count.append(dist)
                    # print(dist)
                    break

                for d in range(4):
                    next_pos = tuple(moves[p][d] for p in curr_pos)
                    next_dist = dist + 1

                    if next_dist >= visited.get(next_pos, float("inf")):
                        continue

                    visited[next_pos] = next_dist
                    heappush(heap, (next_dist + max_possible_steps(next_pos), -next_dist, next_pos))

        return math.prod(count)
