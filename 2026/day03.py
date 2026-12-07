def part01(grid):
    m, n = len(grid), len(grid[0])
    squares = 0

    for i in range(0, m):
        for j in range(0, n):
            if (grid[i][j] == '#'):
                for size in range(1, min(max(m - i, 0), max(n - j, 0))):
                    if grid[i+size][j] == '#' and grid[i][j+size] == '#' and grid[i+size][j+size] == '#':
                        squares += 1

    return squares

def main():
    lines = open("day3.txt").readlines()
    grid = [[i for i in line.strip()] for line in lines]
    

    part_01 = part01(grid)
    # part_02 = part02(grid)

    print(f"Part 01 : {part_01}")
    # print(f"Part 02 : {part_02}")

main()
