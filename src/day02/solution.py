WAYPOINTS = ['r', 'o', 'y', 'g', 'b', 'v']


def read_input(path: str = 'input.txt') -> str:
    with open(path, 'r') as file:
        return file.read().strip()


class WaypointController:
    def __init__(self, waypoints: list[str] = WAYPOINTS):
        self.waypoints: list = waypoints
        self.wp_num: int = len(waypoints)
        self.waypoints_map: dict[str, int] = {}
        self.create_waypoint_map()

    def create_waypoint_map(self) -> None:
        for i, point in enumerate(self.waypoints):
            self.waypoints_map[point] = i + 1

    def calculate_dist(self, curr_wp: str, next_wp: str) -> int:
        curr_idx: int = self.waypoints_map[curr_wp]
        next_idx: int = self.waypoints_map[next_wp]
        if curr_idx == next_idx:
            return self.wp_num
        elif curr_idx < next_idx:
            return next_idx - curr_idx
        else:
            return self.wp_num - (curr_idx - next_idx)

    def total_travel_cost(self, seq: str = 'obbvb') -> int:
        total_cost: int = 0
        curr: str = 'r'
        for wp in seq:
            total_cost += self.calculate_dist(curr, wp)
            curr = wp
        return total_cost


def solution() -> int:
    input_seq = read_input('input.txt')

    wp_contr = WaypointController()

    sol = wp_contr.total_travel_cost(input_seq)

    return sol


if __name__ == '__main__':
    print(solution())
