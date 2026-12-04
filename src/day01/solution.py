from typing import List


def read_input(filename: str) -> List[int]:
    with open(filename, 'r') as file:
        data = [int(num) for num in file.readlines()]
        return data


def main() -> None:
    input_data = read_input('input.txt')
    print(input_data)


if __name__ == '__main__':
    main()
