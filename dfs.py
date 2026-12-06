
# Depth First Search for campus navigation

def dfs_path(graph, start, goal):

    visited = set()
    path = []

    def explore(node):

        visited.add(node)
        path.append(node)

        if node == goal:
            return True

        for neighbor, distance in graph[node]:

            if neighbor not in visited:

                if explore(neighbor):
                    return True

        path.pop()
        return False

    if explore(start):
        return path

    return None


# Explore available classrooms using DFS

def dfs_rooms(graph, start, rooms):

    visited = set()
    result = []

    def explore(node):

        visited.add(node)

        if node in rooms:
            result.append(node)

        for neighbor, distance in graph[node]:

            if neighbor not in visited:
                explore(neighbor)

    explore(start)

    return result
