
import math

ROOMS = {
    "R101": {
        "capacity": 40,
        "type": "Classroom",
        "projector": True,
        "available": True
    },
    "R102": {
        "capacity": 30,
        "type": "Classroom",
        "projector": True,
        "available": True
    },
    "R103": {
        "capacity": 50,
        "type": "Classroom",
        "projector": False,
        "available": True
    },
    "R201": {
        "capacity": 60,
        "type": "Classroom",
        "projector": True,
        "available": False
    },
    "R202": {
        "capacity": 45,
        "type": "Classroom",
        "projector": True,
        "available": True
    },
    "LAB1": {
        "capacity": 35,
        "type": "Computer Lab",
        "projector": True,
        "available": True
    }
}

NODES = {
    "Entrance": (0, 4),
    "J1": (2, 4),
    "J2": (7, 4),
    "J3": (12, 4),

    "R101": (2, 5),
    "R102": (7, 5),
    "R103": (12, 5),

    "R201": (2, 3),
    "R202": (7, 3),
    "LAB1": (12, 3)
}

EDGES = [
    ("Entrance", "J1"),
    ("J1", "J2"),
    ("J2", "J3"),

    ("J1", "R101"),
    ("J2", "R102"),
    ("J3", "R103"),

    ("J1", "R201"),
    ("J2", "R202"),
    ("J3", "LAB1")
]

def get_distance(first, second):

    x1, y1 = NODES[first]
    x2, y2 = NODES[second]

    return round(
        math.sqrt((x2-x1)**2 + (y2-y1)**2),
        2
    )

print("DUCA AI Campus Updated Successfully!")
print("Total Classrooms:", len(ROOMS))
print("Total Connections:", len(EDGES))
