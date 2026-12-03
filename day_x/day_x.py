from pathlib import Path

def read_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as f:
        return f.read().splitlines()

def main():
    input_lines = read_input(Path("day_x.txt"))

if __name__ == "__main__":
    main()