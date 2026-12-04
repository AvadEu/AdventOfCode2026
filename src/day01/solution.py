from typing import List, Dict
from functools import reduce


def read_input(filename: str = 'input.txt') -> List[int]:
    with open(filename, 'r') as file:
        data = [int(num) for num in file.readlines()]
        return data


def get_cardinality_dict(arr: List[int]) -> Dict[int, int]:
    outcome = {}

    for num in arr:
        if num in outcome.keys():
            outcome[num] += 1
        else:
            outcome[num] = 1

    return outcome


def get_n_most_common(cardinality_dict: Dict[int, int], n: int = 3) -> List[int]:

    desc_cardinality = sorted(
        cardinality_dict.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return [pair[0] for pair in desc_cardinality[:n]]


def get_solution() -> int:
    input_data = read_input('input.txt')

    cardinality_dict = get_cardinality_dict(input_data)

    three_most_common = get_n_most_common(cardinality_dict, 3)

    solution = reduce(lambda res, curr: curr * res, three_most_common)

    return solution


if __name__ == '__main__':
    solution = get_solution()
    print(solution)
