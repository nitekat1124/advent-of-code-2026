from utils.solution_base import SolutionBase
import networkx as nx
from itertools import product


class Solution(SolutionBase):
    def part1(self, data):
        G = nx.Graph()

        for line in data:
            a, bs = line.split("-")
            for b in bs.split(","):
                G.add_edge(a, b)

        return nx.center(G)[0]

    def part2(self, data):
        if len(data) == 7:
            target = "7"
            anchors = {
                "1": (11, 20),
                "2": (10, 22),
                "3": (12, 20),
            }
        else:
            target = "2026"
            anchors = {
                "1": (47, 30),
                "2": (29, 59),
                "3": (56, 35),
            }

        G = nx.Graph()

        for line in data:
            a, bs = line.split("-")
            for b in bs.split(","):
                G.add_edge(a, b)

        corners = [n for n, d in G.degree() if d == 2]

        a = corners[0]
        da = nx.single_source_shortest_path_length(G, a)

        # next corner closest to a, cannot be a itself or the opposite corner
        b = min(corners[1:], key=lambda n: da[n])
        db = nx.single_source_shortest_path_length(G, b)

        L = da[b]

        """
        da = x + y
        db = L - x + y

        x = (da[n] - db[n] + L) // 2
        y = (da[n] + db[n] - L) // 2
        """

        # 8 possible transformations
        for swap, sx, sy in product([False, True], [-1, 1], [-1, 1]):

            def get_related_pos(n):
                x = (da[n] - db[n] + L) // 2
                y = (da[n] + db[n] - L) // 2
                if swap:
                    x, y = y, x
                return x * sx, y * sy

            x, y = get_related_pos("1")
            dx = anchors["1"][0] - x
            dy = anchors["1"][1] - y

            def final_pos(n):
                x, y = get_related_pos(n)
                return x + dx, y + dy

            if all(final_pos(n) == p for n, p in anchors.items()):
                return ",".join(map(str, final_pos(target)))
