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


def get_frequency_extremes(
        cardinality_dict: Dict[int, int],
        n: int = 3,
        highest: bool = True
        ) -> List[int]:

    sorted_cardinality = sorted(
        cardinality_dict.items(),
        key=lambda x: x[1],
        reverse=highest
    )

    return [pair[0] for pair in sorted_cardinality[:n]]


def get_solutions() -> Dict[str, int]:
    input_data = read_input('input.txt')

    cardinality_dict = get_cardinality_dict(input_data)

    three_most_common = get_frequency_extremes(cardinality_dict, 3, True)
    three_least_common = get_frequency_extremes(cardinality_dict, 3, False)

    solution_p1 = reduce(lambda res, curr: curr * res, three_most_common)
    solution_p2 = reduce(lambda res, curr: curr * res, three_least_common)

    return {
        "PartOne": solution_p1,
        "PartTwo": solution_p2
    }


if __name__ == '__main__':
    solution = get_solutions()
    print(solution)
