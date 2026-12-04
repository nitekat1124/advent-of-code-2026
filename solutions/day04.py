from utils.solution_base import SolutionBase


class Solution(SolutionBase):
    def part1(self, data):
        total = 0

        """
        for line in data:
            for i in range(1, len(line) + 1):
                parts = [line[j : j + i] for j in range(0, len(line), i)]
                groups = [set() for _ in range(i)]
                for idx in range(i):
                    groups[idx].update([part[idx] for part in parts if idx < len(part) and part[idx] != "?"])
                    if len(groups[idx]) > 1:
                        break

                if all(len(group) <= 1 for group in groups):
                    total += i
                    break
        """

        for line in data:
            for i in range(1, len(line) + 1):
                if all(len(set(line[idx::i]) - {"?"}) <= 1 for idx in range(i)):
                    total += i
                    break
        return total

    def part2(self, data):
        return self.part1(["".join(data)])
