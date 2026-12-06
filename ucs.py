
import heapq


# Uniform Cost Search Algorithm
def uniform_cost_search(graph, start, goal):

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

        current_cost, current = heapq.heappop(
            priority_queue
        )

        # Goal reached
        if current == goal:

            path = [goal]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            path.reverse()

            return path, round(cost_so_far[goal], 2)

        # Explore connected nodes
        for neighbor, distance in graph[current]:

            new_cost = current_cost + distance

            if (
                neighbor not in cost_so_far
                or new_cost < cost_so_far[neighbor]
            ):

                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    return None, float("inf")
