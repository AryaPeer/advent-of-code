from pathlib import Path
from collections import Counter

def read_input(file_path: Path) -> str:
    with open(file_path, "r") as f:
        return f.read().strip()

def parse_to_arr(input_str: str) -> list[str]:
    return list(input_str)

def find_total_dist(arr: list[str]) -> int:
    pos_dict = {}
    for i, c in enumerate("roygbv"):
        pos_dict[c] = i

    curr_pos = 0
    total_dist = 0

    for c in arr:
        if pos_dict[c] == curr_pos:
            total_dist += 6
        else:
            total_dist += (pos_dict[c] - curr_pos) % 6

        curr_pos = pos_dict[c]

    return total_dist

def max_dist_arr(arr: list[str]) -> list[str]:
    letter_counts = Counter(arr)
    order = ["r", "v", "b", "g", "y", "o"]

    best_arr = []
    for letter in order:
        for _ in range(letter_counts[letter]):
            best_arr.append(letter)

    return best_arr

def main():
    input_lines = read_input(Path("day_2.txt"))
    arr = parse_to_arr(input_lines)
    total_dist = find_total_dist(arr)
    print(f"total distance: {total_dist}")

    best_arr = max_dist_arr(arr)
    best_total_dist = find_total_dist(best_arr)
    print(f"best total distance: {best_total_dist}")

if __name__ == "__main__":
    main()
