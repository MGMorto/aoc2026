from util.point2d import Point2D
from util.timer import get_results
from parser.parser import read_lines, read_line, read_grid, read_list_grid, read_line_blocks
from typing import List


def part1(grid):
    n = len(grid)
    assert len(grid[0]) == n
    numSquares = 0

    for r in range(n):
        inCol = []
        for c in range(n):
            if grid[r][c] == '#':
                for prevInCol in reversed(inCol):
                    sideLength = c - prevInCol
                    if sideLength > r: break
                    if grid[r - sideLength][c] == '#' and grid[r-sideLength][c - sideLength] == '#':
                        numSquares += 1

                inCol.append(c)
    return numSquares


def part2(grid):
    # Algorithm:
    # any square to the upper left of a filled square is considered as the possible upper left
    # then rotate that vector 90 degrees ccw, add it to two positions to obtain other two positions
    # they must be in bounds and filled
    n = len(grid)
    assert len(grid[0]) == n
    numSquares = 0

    prevSquares = []
    for r in range(n):
        for c in range(n):
            if grid[r][c] == '#':
                # for prevR, prevC in prevSquares:
                #     dr, dc = r - prevR, c - prevC
                    # 90 degrees ccw rotation
                    # Not 100% on this
                    # otherDr, otherDc = dc, -dr

                cur = Point2D(r, c)
                for prev in prevSquares:
                    if prev.y >= cur.y: continue
                    upLeftVector = prev - cur
                    downLeftVector = upLeftVector.turn_left()

                    p1 = cur + downLeftVector
                    p2 = prev + downLeftVector
                    if 0 <= p1.x < n and 0 <= p1.y < n and 0 <= p2.x < n and 0 <= p2.y < n and grid[p1.x][p1.y] == '#' and grid[p2.x][p2.y] == '#':
                        numSquares += 1

                # prevSquares.append((r, c))
                prevSquares.append(cur)
    return numSquares


if __name__ == '__main__':
    get_results("P1 Example", part1, read_grid, "example.txt", expected=30)
    get_results("P1 Example 2", part1, read_grid, "example2.txt", expected=1)
    get_results("P1", part1, read_grid, "input.txt")

    get_results("P2 Example 3", part2, read_grid, "example3.txt", expected=5)
    get_results("P2 Example 4", part2, read_grid, "example4.txt", expected=196)
    get_results("P2", part2, read_grid, "input.txt")