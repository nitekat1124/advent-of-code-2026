from utils.solution_base import SolutionBase
from collections import Counter
import math


class Solution(SolutionBase):
    def part1(self, data):
        id_list = list(map(int, data))
        counter = Counter(id_list)
        most_common = counter.most_common(3)
        return math.prod(item[0] for item in most_common)

    def part2(self, data):
        id_list = list(map(int, data))
        counter = Counter(id_list)
        least_common = counter.most_common()[:-4:-1]
        return math.prod(item[0] for item in least_common)
