from collections import Counter

from util.timer import get_results
from parser.parser import read_lines, read_line, read_grid, read_list_grid, read_line_blocks
from typing import List

pattern = "roygbv"
PATTERN_LEN = 6

# Well, this is actually just modular arithmetic.
# def distMatrix():
#     n = len(pattern)
#     M = [[0] * n for _ in range(n)]
#     for src in range(n):
#         for dest in range(n):
#             # wrong for 0
#             M[src][dest] = (dest - src) % n

def part1(program):
    CtoI: dict[str, int] = {c: i for i, c in enumerate(pattern)}
    state = 0
    totalDist = 0
    for color in program:
        newState = CtoI[color]
        dist = (newState - state) % PATTERN_LEN
        if dist == 0: dist = PATTERN_LEN
        totalDist += dist
        state = newState
    return totalDist



def part2(program):
    CtoI: dict[str, int] = {c: i for i, c in enumerate(pattern)}
    counts = [0] * PATTERN_LEN
    for c in program:
        counts[CtoI[c]] += 1
    remainingLetters = sum(counts)
    totalDist = 0
    state = 0
    while remainingLetters > 0:
        if counts[state] > 0:
            totalDist += counts[state] * PATTERN_LEN
            remainingLetters -= counts[state]
            counts[state] = 0
        else:
            next_state = None
            for i in range(PATTERN_LEN-1, 0, -1):
                if counts[(state + i) % PATTERN_LEN] > 0:
                    next_state = (state + i) % PATTERN_LEN
                    break
            assert next_state is not None, 'If we have remaining letters, there should be some state with nonzero count'

            totalDist += (next_state - state) % PATTERN_LEN
            counts[next_state] -= 1
            remainingLetters -= 1
            state = next_state

    return totalDist



if __name__ == '__main__':
    get_results("P1 Example", part1, read_line, "example.txt", expected=16)
    get_results("P1", part1, read_line, "input.txt")

    get_results("P2 Example", part2, read_line, "example2.txt", expected=32)
    get_results("P2", part2, read_line, "input.txt")