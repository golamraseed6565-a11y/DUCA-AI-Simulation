
import plotly.graph_objects as go

ROOM_LAYOUT = {
    "R101": (0, 5, 4, 3),
    "R102": (5, 5, 4, 3),
    "R103": (10, 5, 4, 3),
    "R201": (0, 0, 4, 3),
    "R202": (5, 0, 4, 3),
    "LAB1": (10, 0, 4, 3)
}


def create_floorplan(robot_position=None, route=None, room_status=None):

    fig = go.Figure()

    room_status = room_status or {}

    # Draw main corridor
    fig.add_shape(
        type="rect",
        x0=-1, y0=3.2,
        x1=15, y1=4.8,
        fillcolor="#DCE6F1",
        line=dict(color="#8AA4BF", width=2)
    )

    fig.add_annotation(
        x=7, y=4,
        text="<b>MAIN CAMPUS CORRIDOR</b>",
        showarrow=False,
        font=dict(size=14, color="#183B63")
    )

    # Draw classrooms
    for room, (x, y, width, height) in ROOM_LAYOUT.items():

        status = room_status.get(room, "Not Visited")

        if status == "Approved":
            fill = "#B7E4C7"
        elif status == "Rejected":
            fill = "#F7C6C7"
        elif status == "Inspecting":
            fill = "#FFE8A3"
        else:
            fill = "#E8F1FA"

        fig.add_shape(
            type="rect",
            x0=x, y0=y,
            x1=x+width, y1=y+height,
            fillcolor=fill,
            line=dict(color="#183B63", width=3)
        )

        # Room label
        fig.add_annotation(
            x=x+width/2,
            y=y+height-0.4,
            text=f"<b>{room}</b>",
            showarrow=False,
            font=dict(size=15, color="#102A43")
        )

        # Front board
        fig.add_shape(
            type="rect",
            x0=x+0.6, y0=y+height-1,
            x1=x+width-0.6, y1=y+height-0.7,
            fillcolor="#183B63",
            line=dict(color="#183B63")
        )

        # Classroom desks
        for dx in [1, 2.5]:
            for dy in [0.7, 1.5]:

                fig.add_shape(
                    type="rect",
                    x0=x+dx, y0=y+dy,
                    x1=x+dx+0.7, y1=y+dy+0.35,
                    fillcolor="#A8C8E8",
                    line=dict(color="#527DA5")
                )

        # Classroom door
        fig.add_shape(
            type="rect",
            x0=x+width/2-0.35,
            y0=y-0.08,
            x1=x+width/2+0.35,
            y1=y+0.08,
            fillcolor="#F59E0B",
            line=dict(color="#F59E0B")
        )

        fig.add_annotation(
            x=x+width/2,
            y=y+0.25,
            text=status,
            showarrow=False,
            font=dict(size=9, color="#183B63")
        )

    # Draw robot route
    if route:

        route_x = [point[0] for point in route]
        route_y = [point[1] for point in route]

        fig.add_trace(
            go.Scatter(
                x=route_x,
                y=route_y,
                mode="lines+markers",
                line=dict(color="red", width=4),
                marker=dict(size=7),
                name="Robot Route"
            )
        )

    # Draw robot at current coordinates
    if robot_position:

        fig.add_trace(
            go.Scatter(
                x=[robot_position[0]],
                y=[robot_position[1]],
                mode="markers+text",
                marker=dict(
                    size=25,
                    color="#F59E0B",
                    line=dict(color="#183B63", width=3)
                ),
                text=["🤖"],
                textposition="top center",
                name="DUCA Robot"
            )
        )

    fig.update_layout(
        title="DUCA AI - Live Robotic Campus",
        plot_bgcolor="#F4F7FB",
        paper_bgcolor="#F4F7FB",
        height=650,
        xaxis=dict(visible=False, range=[-1.5, 15.5]),
        yaxis=dict(visible=False, range=[-0.5, 8.5]),
        margin=dict(l=10, r=10, t=60, b=10)
    )

    return fig
