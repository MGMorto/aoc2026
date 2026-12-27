from collections import Counter
from functools import reduce
from operator import mul

from util.timer import get_results
from parser.parser import read_lines, read_line, read_grid, read_list_grid, read_line_blocks
from typing import List


def part1(lines):
    numbers = map(int, lines)
    counts = Counter(numbers)
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    most_common = [id for id, count in sorted_counts[:3]]
    return reduce(mul, most_common)


def part2(lines):
    numbers = map(int, lines)
    counts = Counter(numbers)
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    most_common = [id for id, count in sorted_counts[-3:]]
    return reduce(mul, most_common)


if __name__ == '__main__':
    get_results("P1 Example", part1, read_lines, "example.txt", expected=186276)
    get_results("P1", part1, read_lines, "input.txt")

    get_results("P2 Example", part2, read_lines, "example.txt", expected=193050)
    get_results("P2", part2, read_lines, "input.txt")