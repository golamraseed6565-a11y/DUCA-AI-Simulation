
# Prepare robot monitoring information
def get_monitor_data(result, step_index=0):

    steps = result["simulation_steps"]

    step_index = max(
        0,
        min(step_index, len(steps) - 1)
    )

    current_step = steps[step_index]

    return {
        "algorithm": current_step["algorithm"],
        "robot_position": current_step["position"],
        "robot_status": current_step["message"],
        "visited_rooms": result["visited_rooms"],
        "selected_room": result["selected_room"],
        "total_distance": result["total_distance"],
        "room_status": current_step["room_status"],
        "inspection_log": result["inspection_log"],
        "current_step": step_index + 1,
        "total_steps": len(steps),
        "route": current_step["route"]
    }


# Display classroom inspection decisions
def display_decisions(data):

    for item in data["inspection_log"]:

        print("\nClassroom:", item["room"])
        print("Status:", item["status"])
        print("Reason:", item["reason"])
        print("Distance:", item["distance"])
