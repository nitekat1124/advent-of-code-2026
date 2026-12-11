from utils.solution_base import SolutionBase


class Solution(SolutionBase):
    def part1(self, data):
        acc = 2026
        for line in data:
            _, inst = line.split(" = ")
            cond = None
            if " if " in inst:
                inst, cond = inst.split(" if ")
            go = True
            if cond:
                _, cmp, val = cond.split()
                val = int(val)
                if cmp == ">" and acc <= val:
                    go = False
                elif cmp == "<" and acc >= val:
                    go = False
            if go:
                a, op, b = inst.split()
                if op == "+":
                    a = acc
                    b = int(b)
                else:
                    b = acc
                    a = int(a)
                if op == "+":
                    acc = a + b
                elif op == "-":
                    acc = a - b

        return acc

    def part2(self, data):
        _ranges = [(2026, 2026)]

        for line in reversed(data):
            _, inst = line.split(" = ")
            cond = None
            if " if " in inst:
                inst, cond = inst.split(" if ")
            a, op, b = inst.split()

            if cond:
                _, cmp, val = cond.split()
                val = int(val)

            temp = []

            for lo, hi in _ranges:
                if op == "+":
                    x, y = lo - int(b), hi - int(b)
                else:
                    x, y = int(a) - hi, int(a) - lo

                if not cond:
                    temp.append((x, y))
                    continue

                """
                acc = acc + 9 if acc < 12

                (lo, hi) = (10, 26)
                acc = acc + 9
                (x, y) = (1, 17)

                check if acc < 12:
                (x, y)   = (1, 17)  -> (1, 11)  => (10, 20)
                                    -> (12, 17) => X
                (lo, hi) = (10, 26) -> (10, 11) => X
                                    -> (12, 26) => (12, 26)
                --------------------------------------------
                valid ranges are (1, 11) and (12, 26)


                             | val
                        lo ----------------- hi
                x ----------------- y

                x ----------- val-1
                         val --------------- hi

                *********************************************

                acc = acc + 9 if acc > 12

                (lo, hi) = (10, 26)
                acc = acc + 9
                (x, y) = (1, 17)

                check if acc > 12:
                (x, y)   = (1, 17)  -> (1, 12)  => X
                                    -> (13, 17) => (22, 26)
                (lo, hi) = (10, 26) -> (10, 12) => (10, 12)
                                    -> (13, 26) => X
                --------------------------------------------
                valid ranges are (10, 12) and (13, 17)


                             | val
                        lo ----------------- hi
                x ----------------- y

                        val+1 ----- y
                        lo --- val

                """

                if cmp == "<":
                    y = min(y, val - 1)
                    lo = max(lo, val)
                else:
                    x = max(x, val + 1)
                    hi = min(hi, val)

                if x <= y:
                    temp.append((x, y))

                if lo <= hi:
                    temp.append((lo, hi))

            # merge all ranges
            _ranges = []

            for lo, hi in sorted(temp):
                if _ranges and lo <= _ranges[-1][1] + 1:
                    _ranges[-1] = (_ranges[-1][0], max(hi, _ranges[-1][1]))
                else:
                    _ranges.append((lo, hi))

        return sum(hi - lo + 1 for lo, hi in _ranges)
