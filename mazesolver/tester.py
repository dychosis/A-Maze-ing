"""Rode: python3 tester.py   (algorithm.py na mesma pasta)"""
import os
import time
from collections import deque

from algorithm import bidirectional_bfs
MAZE = [
    "9555553",
    "AF953FA",
    "856FC52",
    "A9393FA",
    "C6C6C56",
]
START = (2, 0)
END = (2, 6)
DELAY = 0.1
MOVES = {"N": (1, -1, 0), "E": (2, 0, 1), "S": (4, 1, 0), "W": (8, 0, -1)}
GREEN, YELLOW, BLUE, RESET = "\033[42m", "\033[43m", "\033[44m", "\033[0m"


def draw(explored, path=()):
    os.system("cls" if os.name == "nt" else "clear")
    for l, row in enumerate(MAZE):
        top, middle = "", ""
        for c, digit in enumerate(row):
            walls, cell = int(digit, 16), (l, c)
            if cell in (START, END):
                body = GREEN + (" S " if cell == START else " F ") + RESET
            elif cell in path:
                body = YELLOW + "   " + RESET
            elif cell in explored:
                body = BLUE + "   " + RESET
            else:
                body = "   "
            top += "+" + ("---" if walls & 1 else "   ")
            middle += ("|" if walls & 8 else " ") + body
        print(top + "+")
        print(middle + ("|" if int(row[-1], 16) & 2 else " "))
    print("+" + "".join("---+" if int(d, 16) & 4 else "   +"
                        for d in MAZE[-1]))


def shortest_path():
    """BFS simples, usado só como gabarito."""
    queue, paths = deque([START]), {START: [START]}
    while queue:
        l, c = queue.popleft()
        for bit, dl, dc in MOVES.values():
            n = (l + dl, c + dc)
            if (not int(MAZE[l][c], 16) & bit and n not in paths
                    and 0 <= n[0] < len(MAZE) and 0 <= n[1] < len(MAZE[0])):
                paths[n] = paths[(l, c)] + [n]
                queue.append(n)
    return paths.get(END, [])


def to_cells(result):
    """Aceita "SSE...", ["S", "S", ...] ou [(l, c), ...]."""
    if all(isinstance(item, str) for item in result):
        cells = [START]
        for letter in result:
            _, dl, dc = MOVES[letter]
            cells.append((cells[-1][0] + dl, cells[-1][1] + dc))
        return cells
    return list(result)


def main():
    explored, result = set(), None
    draw(explored)
    input("Analise o labirinto e aperte Enter para começar...")
    steps = bidirectional_bfs(MAZE, START, END)
    while True:
        try:
            cell, letter = next(steps)
        except StopIteration as stop:
            result = stop.value  # valor do `return`, se houver
            break
        explored.add(cell)
        draw(explored)
        print(f"Explorando {cell} via {letter}")
        time.sleep(DELAY)

    answer = shortest_path()
    draw(explored, answer)
    print(f"Células descobertas: {len(explored)}")
    print(f"Gabarito (amarelo): {len(answer) - 1} passos")
    if result is None:
        print("Sua função não retornou um caminho com `return`.")
    elif to_cells(result) == answer:
        print("OK: seu caminho está certo!")
    else:
        print("ERRO: seu caminho é diferente:", result)


if __name__ == "__main__":
    main()