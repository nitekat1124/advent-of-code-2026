from utils.solution_base import SolutionBase


class Solution(SolutionBase):
    def part1(self, data):
        insts = data[0].split()

        queue = [(0, 0)]
        results = set()
        visited = set()

        while queue:
            curr, press = queue.pop(0)
            if press == 3:
                results.add(curr)
                continue

            for inst in insts:
                _next = self.process_inst(curr, inst)
                _next_pair = (_next, press + 1)
                if _next_pair not in visited:
                    visited.add(_next_pair)
                    queue.append(_next_pair)

        return sum(results)

    def part2(self, data):
        insts = data[0].split()

        queue = [0]
        results = set()
        visited = set()

        while queue:
            curr = queue.pop(0)
            if curr >= 10000:
                continue
            results.add(curr)

            for inst in insts:
                _next = self.process_inst(curr, inst)
                if _next not in visited:
                    visited.add(_next)
                    queue.append(_next)

        return sum(results)

    def process_inst(self, curr, inst):
        inst = inst[1:-1]
        if inst.startswith("*"):
            curr = curr * int(inst[1:])
        elif inst.startswith("/"):
            curr = curr // int(inst[1:])
        elif "->" in inst:
            a, b = inst.split("->")
            curr = int(str(curr).replace(a, b))
        elif inst == "oct":
            curr = int(oct(curr)[2:])
        elif inst == "bksp":
            curr = curr // 10
        else:
            curr = 10 * curr + int(inst)
        return curr
