from collections import deque


def find_provinces(is_connected: list[list[int]]) -> int:
    n = len(is_connected)
    visited = set()
    provinces = 0

    for start in range(n):
        if start in visited:
            continue
        provinces += 1

        queue = deque([start])
        visited.add(start)
        while queue:
            city = queue.popleft()
            for neighbor in range(n):
                if is_connected[city][neighbor] == 1 and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

    return provinces
