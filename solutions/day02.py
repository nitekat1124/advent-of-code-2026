from utils.solution_base import SolutionBase


class Solution(SolutionBase):
    def part1(self, data):
        program = data[0]
        waypoints = "roygbv"
        idx = 0
        dist = 0

        for cmd in program:
            tmp = waypoints[idx + 1 :].find(cmd)
            if tmp != -1:
                dist += tmp + 1
                idx += tmp + 1
            else:
                idx2 = waypoints.find(cmd)
                dist += len(waypoints[idx + 1 :]) + idx2 + 1
                idx = idx2

        return dist

    def part2(self, data):
        program = list(data[0])
        waypoints = "roygbv"
        new_program = ""
        curr = "r"

        while program:
            if curr in program:
                new_program += curr
                program.remove(curr)
            else:
                next_idx = (waypoints.find(curr) + 5) % 6
                curr = waypoints[next_idx]

        return self.part1([new_program])
