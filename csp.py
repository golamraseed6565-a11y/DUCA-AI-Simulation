
# Check whether a classroom satisfies all constraints
def check_classroom(
    room_name,
    room,
    students,
    need_projector,
    required_type
):

    reasons = []

    # Check classroom availability
    if not room["available"]:
        reasons.append("Classroom is not available")

    # Check student capacity
    if room["capacity"] < students:
        reasons.append("Insufficient seating capacity")

    # Check projector requirement
    if need_projector and not room["projector"]:
        reasons.append("Projector is not available")

    # Check required room type
    if room["type"] != required_type:
        reasons.append("Required room type does not match")

    valid = len(reasons) == 0

    return valid, reasons


# Find all classrooms satisfying the constraints
def solve_csp(
    rooms,
    students,
    need_projector,
    required_type
):

    suitable_rooms = []

    for room_name, room in rooms.items():

        valid, reasons = check_classroom(
            room_name,
            room,
            students,
            need_projector,
            required_type
        )

        if valid:
            suitable_rooms.append(room_name)

    return suitable_rooms
