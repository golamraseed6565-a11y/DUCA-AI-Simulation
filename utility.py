
# Calculate utility score for a classroom
def calculate_utility(room, students, need_projector):

    score = 0

    # Reward suitable capacity
    if room["capacity"] >= students:
        score += 40

    # Reward projector availability
    if need_projector and room["projector"]:
        score += 30
    elif not need_projector:
        score += 30

    # Reward available classrooms
    if room["available"]:
        score += 30

    return score


# Rank classrooms from highest to lowest utility
def rank_classrooms(rooms, students, need_projector):

    rankings = []

    for room_name, room in rooms.items():

        score = calculate_utility(
            room,
            students,
            need_projector
        )

        rankings.append({
            "room": room_name,
            "utility": score
        })

    rankings.sort(
        key=lambda item: item["utility"],
        reverse=True
    )

    return rankings
