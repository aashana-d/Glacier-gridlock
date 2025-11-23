"""
Scientists are on a quest to uncover the hidden secrets within the vast, frozen network of glaciers. A grid of high-tech temperature sensors have been placed across these glaciers, and are silently collected data in degrees Celsius. These scientists have provided you with the data of a few glaciers, and expect you to analyze and interpret these grids of temperature values. It’s time to dig into this data!

The accepted files are added in the folder
"""
def create_grid(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    
    file_final = []
    for line in lines:
        for temperature in line.split():
            file_final.append(temperature)
    
    rows = int(file_final[0])
    columns = int(file_final[1])
    
    values = [int(x) for x in file_final[2:]]
    
    grid = []
    index = 0
    for _ in range(rows):
        row_grid = []
        for _ in range(columns):
            row_grid.append(values[index])
            index += 1
        grid.append(row_grid)
    return grid


def display_grid(grid):
    for row_grid in grid:
        for value in row_grid:
            print(f"{value:3}", end=" ")
        print()


def find_neighbours(grid, row, col):
    rows = len(grid)
    cols = len(grid[0])
    neighbours = []

    for i in range(row - 1, row + 2):
        for j in range(col - 1, col + 2):
            if (i == row and j == col) or i < 0 or i >= rows or j < 0 or j >= cols:
                continue
            neighbours.append(grid[i][j])

    print(f'Neighbours of cell ({row},{col}) are {neighbours}')
    return neighbours


def fill_missing(grid):
    from copy import deepcopy
    original = deepcopy(grid)

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if original[r][c] == 0:
                neighbours = find_neighbours(original, r, c)
                if len(neighbours) == 0:
                    continue
                average = round(sum(neighbours) / len(neighbours))
                grid[r][c] = average


def count_frozen_zones(grid):
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] <= -10:
                count += 1
    return count


def get_frozen(grid):
    low_temp = []
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] <= -10:
                low_temp.append((r, c))
    return low_temp


def main():
    filename = input("Enter the filename: ")
    grid = create_grid(filename)

    print("Original Glacier Temperature Grid:")
    display_grid(grid)

    fill_missing(grid)
    print("\nFilled-in Glacier Temperature Grid:")
    display_grid(grid)

    count = count_frozen_zones(grid)
    print(f'\nFrozen zone count: {count}')

    positions = get_frozen(grid)
    print(f'Frozen zone positions: {positions}')


main()
