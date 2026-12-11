"""
Advent Of Code 2026 by Wiktor Golimowski (AvadEu)
Complete solution to Part One & Two of Day's 03 problem
"""
from itertools import combinations


def read_input(path: str = 'input.txt') -> list[str]:
    """Reads input from text file, converts this into nested list of chars"""
    with open(path, 'r', encoding='utf-8') as file:
        return [line.strip() for line in file]


class Forest:
    """Main solution container"""
    def __init__(self, forest_map: list[str], tree_char: str = '#') -> None:
        self.data = forest_map
        self.num_rows = len(self.data)
        self.num_cols = len(self.data[0])
        self.tree_char = tree_char

    def get_potential_vertex_set(self) -> set[tuple[int, int]]:
        """Returns set coordinates of all trees in a given forest map"""
        potential_vertex_set: set = set()

        for y in range(self.num_rows):
            for x in range(self.num_rows):
                if self.data[y][x] == self.tree_char:
                    potential_vertex_set.add((x, y))

        return potential_vertex_set

    def get_segment_midpoint(
            self,
            point_a: tuple[int, int],
            point_b: tuple[int, int]) -> tuple[float, float]:
        """Returns midpoint S(x, y) of a segment created of two points A(x, y) and B(x, y)"""
        point_a_x: int
        point_a_y: int
        point_a_x, point_a_y = point_a

        point_b_x: int
        point_b_y: int
        point_b_x, point_b_y = point_b

        point_s_x: float = (point_a_x + point_b_x) / 2
        point_s_y: float = (point_a_y + point_b_y) / 2

        return (point_s_x, point_s_y)

    def get_translation_vector(
            self,
            point_a: tuple[int, int],
            point_b: tuple[int, int]) -> tuple[float, float]:
        """
        Returns vector V[a,b] that enables to translate diagonal
        center in order to calculate remaining square vertex
        """
        point_s_x: float
        point_s_y: float
        point_s_x, point_s_y = self.get_segment_midpoint(point_a, point_b)

        # Translation vector AS + 90deb rot
        vector_a: float = (point_s_y - point_a[1]) * -1
        vector_b: float = point_s_x - point_a[0]

        return (vector_a, vector_b)

    def calculate_vertex(
            self,
            segment_midpoint: tuple[float, float],
            translation_vector: tuple[float, float]
            ) -> tuple[tuple[float, float], tuple[float, float]]:
        """
        Given the center of the diagonal and translation vector return points that represent
        possible remaining vertex of the square C(x,y), D(x,y)
        """

        vector_a: float
        vector_b: float
        vector_a, vector_b = translation_vector

        point_s_x: float
        point_s_y: float
        point_s_x, point_s_y = segment_midpoint

        point_c_x: float = point_s_x + vector_a
        point_c_y: float = point_s_y + vector_b

        point_d_x: float = point_s_x - vector_a
        point_d_y: float = point_s_y - vector_b

        return ((point_c_x, point_c_y), (point_d_x, point_d_y))

    def is_valid_square(self, point_c: tuple[float, float], point_d: tuple[float, float]) -> bool:
        """Returns boolean weather given possible square vertex exist in forest map"""
        is_valid_point_c: bool = point_c[0] % 1 == 0 and point_c[1] % 1 == 0
        is_valid_point_d: bool = point_d[0] % 1 == 0 and point_d[1] % 1 == 0

        if not (is_valid_point_c and is_valid_point_d):
            return False

        point_c_x: int = int(point_c[0])
        point_c_y: int = int(point_c[1])

        point_d_x: int = int(point_d[0])
        point_d_y: int = int(point_d[1])

        any_negatives: bool = any(val < 0 for val in [point_c_x, point_c_y, point_d_x, point_d_y])

        if any_negatives:
            return False

        c_not_in_range: bool = (point_c_x > self.num_cols - 1) or (point_c_y > self.num_rows - 1)
        d_not_in_range: bool = (point_d_x > self.num_cols - 1) or (point_d_y > self.num_rows - 1)

        if c_not_in_range or d_not_in_range:
            return False

        vertex_correct_c: bool = self.data[point_c_y][point_c_x] == self.tree_char
        vertex_correct_d: bool = self.data[point_d_y][point_d_x] == self.tree_char

        return (vertex_correct_c and vertex_correct_d)

    def calculate_squares(self) -> int:
        """Returns number of squares in two-dimensional map"""
        squares_sum: int = 0
        points: set[tuple[int, int]] = self.get_potential_vertex_set()

        for p1, p2 in combinations(points, 2):
            midpoint: tuple[float, float] = self.get_segment_midpoint(p1, p2)
            translation_vector: tuple[float, float] = self.get_translation_vector(p1, p2)
            point_c: tuple[float, float]
            point_d: tuple[float, float]
            point_c, point_d = self.calculate_vertex(midpoint, translation_vector)

            if self.is_valid_square(point_c, point_d):
                squares_sum += 1

        return squares_sum // 2


def solution() -> None:
    """Caller for final solution"""
    data: list[str] = read_input('input.txt')

    forest: Forest = Forest(data)

    res: int = forest.calculate_squares()
    print(res)


if __name__ == '__main__':
    solution()
