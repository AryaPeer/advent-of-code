from pathlib import Path

def read_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as f:
        return f.read().splitlines()

def parse_to_grid(input_lines: list[str]) -> list[list[str]]:
    return [[char for char in line] for line in input_lines]

def count_num_squares_no_rotation(grid: list[list[str]]) -> int:
    num_squares = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):

            if grid[i][j] != '#':
                continue

            curr_length = 1
            while i + curr_length < len(grid) and j + curr_length < len(grid[i]):

                if grid[i + curr_length][j] == '#' and grid[i][j + curr_length] == '#' and grid[i + curr_length][j + curr_length] == '#':
                    num_squares += 1

                curr_length += 1        

    return num_squares

def count_num_squares_with_rotation(grid: list[list[str]]) -> int:
    num_squares = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):

            if grid[i][j] != '#':
                continue

            # not the most efficient solution but it worked lol
            
            for l in range(1, len(grid[i])):
                for t in range(len(grid)):
                    if (
                        (0 <= i + t < len(grid) and 0 <= j + l < len(grid[i])) 
                        and (0 <= i + l + t < len(grid) and 0 <= j + l - t < len(grid[i]))
                        and (0 <= i + l < len(grid) and 0 <= j - t < len(grid[i]))
                        and (grid[i + t][j + l] == '#' and grid[i + l + t][j + l - t] == '#' and grid[i + l][j - t] == '#')
                    ):
                        num_squares += 1
                        
    return num_squares

def main():
    input_lines = read_input(Path("day_3.txt"))
    grid = parse_to_grid(input_lines)
    num_squares_no_rotation = count_num_squares_no_rotation(grid)
    print(f"Number of squares (no rotation): {num_squares_no_rotation}")
    num_squares_with_rotation = count_num_squares_with_rotation(grid)
    print(f"Number of squares (with rotation): {num_squares_with_rotation}")

if __name__ == "__main__":
    main()
    