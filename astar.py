
import heapq
import math


# Calculate straight-line heuristic distance
def heuristic(positions, first, second):

    x1, y1 = positions[first]
    x2, y2 = positions[second]

    return math.sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2
    )


# A* Search Algorithm
def a_star(graph, positions, start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (0, start)
    )

    came_from = {}
    cost_so_far = {
        start: 0
    }

    while priority_queue:

        current_priority, current = heapq.heappop(
            priority_queue
        )

        if current == goal:

            path = [goal]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            path.reverse()

            return path, round(cost_so_far[goal], 2)

        for neighbor, distance in graph[current]:

            new_cost = cost_so_far[current] + distance

            if (
                neighbor not in cost_so_far
                or new_cost < cost_so_far[neighbor]
            ):

                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current

                estimated_cost = (
                    new_cost
                    + heuristic(positions, neighbor, goal)
                )

                heapq.heappush(
                    priority_queue,
                    (estimated_cost, neighbor)
                )

    return None, float("inf")
