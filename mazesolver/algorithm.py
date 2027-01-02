from collections import deque
from collections.abc import Generator

Cell = tuple[int, int]
Parents = dict[Cell, Cell | None]
Step = tuple[Cell, str]

DIRECTIONS = [
    (1, -1, 0, "N"),  # bit 0
    (2, 0, 1, "E"),   # bit 1
    (4, 1, 0, "S"),   # bit 2
    (8, 0, -1, "W"),  # bit 3
]

LETTERS = {(-1, 0): "N", (0, 1): "E", (1, 0): "S", (0, -1): "W"}


def build_path(meet: Cell, visited_start: Parents,
               visited_end: Parents) -> list[Cell]:
    cells: list[Cell] = []
    node: Cell | None = meet
    while node is not None:
        cells.append(node)
        node = visited_start[node]
    cells.reverse()

    node = visited_end[meet]
    while node is not None:
        cells.append(node)
        node = visited_end[node]
    return cells


def to_letters(cells: list[Cell]) -> str:
    return "".join(LETTERS[(b[0] - a[0], b[1] - a[1])]
                   for a, b in zip(cells, cells[1:]))


def neighborhood(
    maze: list[str],
    actual: Cell,
    visited: Parents,
    other: Parents,
    waiting_list: deque[Cell],
) -> Generator[Step, None, Cell | None]:
    line, column = actual
    walls = int(maze[line][column], 16)
    for bit, dl, dc, letter in DIRECTIONS:
        if not walls & bit:
            neighbor = (line + dl, column + dc)
            if neighbor not in visited:
                visited[neighbor] = actual
                waiting_list.append(neighbor)
                yield neighbor, letter
                if neighbor in other:
                    return neighbor
    return None


def bidirectional_bfs(
    maze: list[str], start: Cell, end: Cell
) -> Generator[Step, None, str | None]:
    if start == end:
        return ""
    visited_start: Parents = {start: None}
    visited_end: Parents = {end: None}
    waiting_start = deque([start])
    waiting_end = deque([end])
    while waiting_start and waiting_end:
        if len(waiting_start) <= len(waiting_end):
            meet = yield from neighborhood(
                maze, waiting_start.popleft(),
                visited_start, visited_end, waiting_start)
        else:
            meet = yield from neighborhood(
                maze, waiting_end.popleft(),
                visited_end, visited_start, waiting_end)
        if meet is not None:
            return to_letters(build_path(meet, visited_start, visited_end))
    return None