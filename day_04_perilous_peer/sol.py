from util.timer import get_results
from parser.parser import read_lines, read_line, read_grid, read_list_grid, read_line_blocks
from typing import List


def cost_to_print_line(line):
    n = len(line)
    if line == '?' * n:
        return 1

    for replicatedLength in range(1, n):
        setCharacters = [None] * replicatedLength
        valid = True
        for i, c in enumerate(line):
            if c == '?': continue
            j = i % replicatedLength
            if setCharacters[j] is None:
                setCharacters[j] = c
            else:
                if setCharacters[j] != c:
                    valid = False
                    break
        if valid:
            return replicatedLength
    return n



def part1(lines):
    return sum(cost_to_print_line(line) for line in lines)

def part2(lines):
    return cost_to_print_line("".join(lines))


if __name__ == '__main__':
    get_results("P1 Example", part1, read_lines, "example.txt", expected=16)
    get_results("P1", part1, read_lines, "input.txt", expected=8066)

    get_results("P2 Example", part2, read_lines, "example2.txt", expected=16)
    get_results("P2", part2, read_lines, "input.txt", expected=1959)