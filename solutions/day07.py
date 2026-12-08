from utils.solution_base import SolutionBase
from z3 import Real, Solver, sat


class Solution(SolutionBase):
    def part1(self, data):
        insts = {}
        points = {}
        for line in data:
            a, b = line.split(" ", 1)

            if b.startswith("is at"):
                coord = b.split()[-1]
                coord = coord.split(",")
                points[a] = tuple(map(int, coord))
            else:
                insts[a] = b

        def get_coord(item):
            if item in points:
                return points[item]

            inst = insts[item]
            inst_parts = inst.split()
            if inst_parts[0] == "is" and inst_parts[2] == "from":
                source = inst_parts[3]
                source_coord = get_coord(source)
                dx, dy = map(int, inst_parts[1].split(","))
                points[item] = (source_coord[0] + dx, source_coord[1] + dy)
            elif inst_parts[0] == "is" and inst_parts[1] == "between":
                source1 = inst_parts[2]
                source2 = inst_parts[4]
                coord1 = get_coord(source1)
                coord2 = get_coord(source2)
                points[item] = ((coord1[0] + coord2[0]) // 2, (coord1[1] + coord2[1]) // 2)

            del insts[item]
            return points[item]

        return ",".join(map(str, get_coord("SHOVEL")))

    def part2(self, data):
        points = {}
        solver = Solver()

        def get_coord(item):
            if item not in points:
                points[item] = (Real(f"{item}_x"), Real(f"{item}_y"))
            return points[item]

        for line in data:
            a, b = line.split(" ", 1)
            ax, ay = get_coord(a)

            inst_parts = b.split()
            if b.startswith("is at"):
                coord = inst_parts[-1].split(",")
                solver.add(ax == int(coord[0]))
                solver.add(ay == int(coord[1]))
            elif b.startswith("is between"):
                coord1 = get_coord(inst_parts[2])
                coord2 = get_coord(inst_parts[4])
                solver.add(ax == (coord1[0] + coord2[0]) / 2)
                solver.add(ay == (coord1[1] + coord2[1]) / 2)
            elif "from" in b:
                coord_source = get_coord(inst_parts[3])
                dx, dy = map(int, inst_parts[1].split(","))
                solver.add(ax == coord_source[0] + dx)
                solver.add(ay == coord_source[1] + dy)

        if solver.check() == sat:
            model = solver.model()
            x, y = get_coord("X")
            return f"{model.eval(x)},{model.eval(y)}"
