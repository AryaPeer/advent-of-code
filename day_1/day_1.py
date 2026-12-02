from pathlib import Path

def read_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as f:
        return f.read().splitlines()

def parse_to_ints(lines: list[str]) -> list[int]:
    return [int(line) for line in lines]

def common_nums(numbers: list[int]) -> list[tuple[int, int]]:
    num_dict = {}
    for n in numbers:
        num_dict[n] = num_dict.get(n, 0) + 1

    return sorted(num_dict.items(), key=lambda x: x[1], reverse=True)

def most_common(common_num_list: list[tuple[int, int]]) -> list[int]:
    return [n[0] for n in common_num_list[:3]]

def least_common(common_num_list: list[tuple[int, int]]) -> list[int]:
    return [n[0] for n in common_num_list[-3:]]

def main():
    input_lines = read_input(Path("day_1.txt"))
    numbers = parse_to_ints(input_lines)

    common_num_list = common_nums(numbers)
    most_common_nums = most_common(common_num_list)
    least_common_nums = least_common(common_num_list)

    most_common_nums_product = most_common_nums[0] * most_common_nums[1] * most_common_nums[2]
    least_common_nums_product = least_common_nums[0] * least_common_nums[1] * least_common_nums[2]

    print(f"top 3: {most_common_nums_product}")
    print(f"bottom 3: {least_common_nums_product}")

if __name__ == "__main__":
    main()