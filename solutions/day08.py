from utils.solution_base import SolutionBase
import math


class Solution(SolutionBase):
    def part1(self, data):
        seed = data[0].split(": ")[1]
        start = int(data[1].split(": ")[1])
        length = int(data[2].split(": ")[1])

        i = 1
        while len(seed) < start + length:
            x = seed[i - 1 : i * 2 - 1][::-1]
            seed += x
            i += 1

        password = seed[start - 1 : start - 1 + length]
        return password

    def part2(self, data):
        seed = data[0].split(": ")[1]
        start = int(data[1].split(": ")[1]) + 100000000000000
        length = int(data[2].split(": ")[1])
        s = len(seed)

        def get_char(seed, n):
            while n >= s:
                q = n - s

                """
                q = k * (k + 1) // 2
                k^2 + k - 2q == 0
                k = (-1 + (1^2 - 4 * 1 * -2q) ** 0.5) // 2
                """
                k = (math.floor((1 + 8 * q) ** 0.5) - 1) // 2
                k += 1
                offset = q - k * (k - 1) // 2

                """
                k round: get seed[k - 1 : k * 2 - 1][::-1]
                index are 2*k-2 ... k+2, k+1, k, k-1

                source of offset = 0 is 2*k-2
                source of offset = 1 is 2*k-3 (2*k-2 - 1)
                source of offset = 2 is 2*k-4 (2*k-2 - 2)
                ...
                source of offset = k-1 is to k-1 (2*k-2 - (k-1))

                so the source index for a given offset is 2*k-2 - offset
                """
                n = 2 * k - 2 - offset

            return seed[n]

        return "".join(get_char(seed, n) for n in range(start - 1, start - 1 + length))
