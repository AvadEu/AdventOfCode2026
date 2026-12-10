# Solution for AdventOfCode2026 Day 03 Part One
# This is not optimal solution
# Counts only squares that sides are parallel to the horizontal axis

# Algorithm logic
# 1. While there are rows, for every row
# 2. Look at every column from left -> right
# 3. Stop at each #
# 4. Mark it as top left vertex
# 5. Scan for next # in that row
# 6. Mark it top right vertex
# 7. Check if there are matching vertex in rows below to create a square if so add it to sum
# Repeat 5. until there are # in row
# Repeat 3. util there are # in row
def read_input(path: str = 'input.txt') -> list[str]:
    with open(path, 'r') as file:
        return [line.strip() for line in file]


class Forest():
    def __init__(self, forest_map: list[str]) -> None:
        self.data = forest_map
        self.num_rows = len(self.data)
        self.num_cols = len(self.data[0])

    def is_valid_square(self, top_left_idx: int, top_right_idx: int, row_idx: int) -> bool:
        vertex_dist = top_right_idx - top_left_idx
        bottom_row_index = row_idx + vertex_dist

        if bottom_row_index > self.num_rows - 1:
            return False

        if self.data[bottom_row_index][top_left_idx] == self.data[bottom_row_index][top_right_idx] == '#':
            return True
        else:
            return False

    def calculate_squares(self) -> int:
        square_sum = 0

        top_left_idx = -1
        top_right_idx = -1

        for row_idx, row in enumerate(self.data):
            for col_idx, char in enumerate(row):
                if char == '#':
                    top_left_idx = col_idx
                    for i in range(top_left_idx + 1, self.num_cols):
                        if self.data[row_idx][i] == '#':
                            top_right_idx = i
                            if self.is_valid_square(top_left_idx, top_right_idx, row_idx):
                                square_sum += 1
                            else:
                                continue

        return square_sum


def solution() -> None:
    data = read_input('input.txt')

    forest = Forest(data)

    res = forest.calculate_squares()
    print(res)



if __name__ == '__main__':
    solution()
