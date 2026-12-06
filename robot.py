
from campus import ROOMS, NODES, EDGES, get_distance
from csp import check_classroom
from ucs import uniform_cost_search
from astar import a_star


# Build campus navigation graph
def build_graph():

    graph = {node: [] for node in NODES}

    for first, second in EDGES:
        distance = get_distance(first, second)
        graph[first].append((second, distance))
        graph[second].append((first, distance))

    return graph


# Select the navigation algorithm
def find_path(graph, start, goal, algorithm):

    if algorithm == "A*":
        return a_star(graph, NODES, start, goal)

    return uniform_cost_search(graph, start, goal)


# Find classroom center on the floor plan
def get_room_center(room_name):

    x, y = NODES[room_name]

    if y > 4:
        return (x, 6.5)

    return (x, 1.5)


# Run classroom inspection
def inspect_classrooms(
    students,
    need_projector,
    required_type,
    algorithm="UCS"
):

    graph = build_graph()

    current_node = "Entrance"

    visited_rooms = []
    inspection_log = []
    simulation_steps = []

    selected_room = None
    total_distance = 0
    complete_route = []

    room_status = {
        room: "Not Visited"
        for room in ROOMS
    }

    # Initial robot position
    simulation_steps.append({
        "position": NODES["Entrance"],
        "route": [],
        "room_status": room_status.copy(),
        "message": "Robot started at campus entrance",
        "algorithm": algorithm
    })

    # Inspect classrooms one by one
    for room_name, room in ROOMS.items():

        path, distance = find_path(
            graph,
            current_node,
            room_name,
            algorithm
        )

        if path is None:
            continue

        total_distance += distance

        # Follow the corridor route
        for node in path[1:]:

            position = NODES[node]
            complete_route.append(position)

            simulation_steps.append({
                "position": position,
                "route": complete_route.copy(),
                "room_status": room_status.copy(),
                "message": f"Robot moving towards {room_name}",
                "algorithm": algorithm
            })

        current_node = room_name

        # Enter classroom
        center = get_room_center(room_name)
        total_distance += 1.5
        complete_route.append(center)

        room_status[room_name] = "Inspecting"

        simulation_steps.append({
            "position": center,
            "route": complete_route.copy(),
            "room_status": room_status.copy(),
            "message": f"Robot inspecting {room_name}",
            "algorithm": "CSP Validation"
        })

        visited_rooms.append(room_name)

        # Validate classroom constraints
        valid, reasons = check_classroom(
            room_name,
            room,
            students,
            need_projector,
            required_type
        )

        if valid:

            room_status[room_name] = "Approved"
            selected_room = room_name

            inspection_log.append({
                "room": room_name,
                "status": "Approved",
                "reason": "All requirements satisfied",
                "route": path,
                "distance": distance
            })

            simulation_steps.append({
                "position": center,
                "route": complete_route.copy(),
                "room_status": room_status.copy(),
                "message": f"{room_name} approved! Allocation successful.",
                "algorithm": "CSP Validation"
            })

            break

        else:

            room_status[room_name] = "Rejected"

            inspection_log.append({
                "room": room_name,
                "status": "Rejected",
                "reason": ", ".join(reasons),
                "route": path,
                "distance": distance
            })

            simulation_steps.append({
                "position": center,
                "route": complete_route.copy(),
                "room_status": room_status.copy(),
                "message": f"{room_name} rejected. Returning to corridor.",
                "algorithm": "CSP Validation"
            })

            # Return to the corridor junction
            junction = path[-2]
            return_position = NODES[junction]

            complete_route.append(return_position)
            total_distance += 1.5

            return_distance = get_distance(
                room_name,
                junction
            )

            total_distance += return_distance

            simulation_steps.append({
                "position": return_position,
                "route": complete_route.copy(),
                "room_status": room_status.copy(),
                "message": f"Robot returned to {junction}",
                "algorithm": algorithm
            })

            current_node = junction

    return {
        "selected_room": selected_room,
        "visited_rooms": visited_rooms,
        "inspection_log": inspection_log,
        "total_distance": round(total_distance, 2),
        "final_position": current_node,
        "simulation_steps": simulation_steps,
        "room_status": room_status,
        "active_algorithm": algorithm
    }
