from pathlib import Path

def read_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as f:
        return f.read().splitlines()

def find_total_instructions(input_lines: list[str]) -> int:
    total_required_instructions = 0

    for line in input_lines:
        for i in range(1, len(line) + 1):
            pos_dict = {}
            b = True

            for j in range(len(line)):
                if line[j] == "?":
                    continue

                pos = j % i
                if pos in pos_dict and pos_dict[pos] != line[j]:
                    b = False
                    break

                pos_dict[pos] = line[j]

            if b:
                total_required_instructions += i
                break

    return total_required_instructions

def main():
    input_lines = read_input(Path("day_4.txt"))

    min_instructions = find_total_instructions(input_lines)
    print(f"Fewest total number of instructions: {min_instructions}")

    input_lines_no_ws = ["".join(input_lines)]
    min_instructions_part2 = find_total_instructions(input_lines_no_ws)
    print(f"Fewest total number of instructions: {min_instructions_part2}")

if __name__ == "__main__":
    main()