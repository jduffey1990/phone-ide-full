from collections import deque


def course_order(n: int, prereqs: list[list[int]]) -> list[int]:
    unlocks = [[] for _ in range(n)]
    waiting_on = [0] * n
    for course, needs in prereqs:
        unlocks[needs].append(course)
        waiting_on[course] += 1

    ready = deque(c for c in range(n) if waiting_on[c] == 0)
    order = []
    while ready:
        course = ready.popleft()
        order.append(course)
        for nxt in unlocks[course]:
            waiting_on[nxt] -= 1
            if waiting_on[nxt] == 0:
                ready.append(nxt)
    return order if len(order) == n else []
