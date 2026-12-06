
import streamlit as st

from robot import inspect_classrooms
from floorplan import create_floorplan
from monitor import get_monitor_data

try:
    from streamlit_autorefresh import st_autorefresh
    AUTO_REFRESH = True
except ImportError:
    AUTO_REFRESH = False


st.set_page_config(
    page_title="DUCA AI",
    page_icon="🤖",
    layout="wide"
)


# Dark navy interface
st.markdown("""
<style>
.stApp {
    background-color: #071629;
    color: white;
}
h1, h2, h3 {
    color: #EAF4FF;
}
p, label {
    color: #D5E5F5;
}
section[data-testid="stSidebar"] {
    background-color: #102A43;
}
div[data-testid="stMetric"] {
    background-color: #102A43;
    border: 1px solid #28547A;
    padding: 12px;
    border-radius: 12px;
}
.stButton button {
    background-color: #168AAD;
    color: white;
    border-radius: 9px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# Session state
if "result" not in st.session_state:
    st.session_state.result = None

if "step" not in st.session_state:
    st.session_state.step = 0

if "playing" not in st.session_state:
    st.session_state.playing = False


# Sidebar navigation
st.sidebar.title("🤖 DUCA AI")
st.sidebar.caption("University Classroom Allocation Agent")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Campus Simulation",
        "Algorithms",
        "CSP Constraints",
        "Classroom Allocation",
        "Robot Monitoring"
    ]
)

st.sidebar.divider()
st.sidebar.caption("DUCA AI | Intelligent Campus Simulation")

st.title("🤖 DUCA AI")
st.caption("Dynamic University Classroom Allocation Agent")


# CAMPUS SIMULATION
if page == "Campus Simulation":

    st.header("Campus Robot Simulation")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        students = st.number_input(
            "Number of Students",
            min_value=1,
            max_value=200,
            value=45
        )

    with col2:
        need_projector = st.checkbox(
            "Projector Required",
            value=True
        )

    with col3:
        required_type = st.selectbox(
            "Room Type",
            ["Classroom", "Computer Lab"]
        )

    with col4:
        algorithm = st.selectbox(
            "Navigation Algorithm",
            ["UCS", "A*"]
        )

    if st.button("START INSPECTION", use_container_width=True):

        st.session_state.result = inspect_classrooms(
            students,
            need_projector,
            required_type,
            algorithm
        )

        st.session_state.step = 0
        st.session_state.playing = False

    if st.session_state.result:

        result = st.session_state.result
        steps = result["simulation_steps"]

        st.subheader("Robot Movement Controls")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            if st.button("▶ Play", use_container_width=True):
                st.session_state.playing = True

        with c2:
            if st.button("⏸ Pause", use_container_width=True):
                st.session_state.playing = False

        with c3:
            if st.button("Next Step ➜", use_container_width=True):
                st.session_state.playing = False
                st.session_state.step = min(
                    st.session_state.step + 1,
                    len(steps) - 1
                )

        with c4:
            if st.button("↺ Reset", use_container_width=True):
                st.session_state.playing = False
                st.session_state.step = 0

        # Automatic robot movement
        if st.session_state.playing and AUTO_REFRESH:

            if st.session_state.step < len(steps) - 1:
                st.session_state.step += 1
                st_autorefresh(
                    interval=800,
                    limit=None,
                    key="robot_animation"
                )
            else:
                st.session_state.playing = False

        elif st.session_state.playing and not AUTO_REFRESH:

            st.warning(
                "Automatic animation is unavailable. "
                "Use Next Step to move the robot."
            )

        step_index = st.session_state.step

        data = get_monitor_data(
            result,
            step_index
        )

        st.progress(
            (step_index + 1) / len(steps),
            text=f"Simulation Step {step_index + 1} of {len(steps)}"
        )

        left, right = st.columns([2.2, 1])

        with left:

            st.subheader("Live University Floor Plan")

            fig = create_floorplan(
                robot_position=data["robot_position"],
                route=data["route"],
                room_status=data["room_status"]
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                key=f"campus_map_{step_index}"
            )

        with right:

            st.subheader("Live Robot Monitoring")

            st.metric(
                "Active Algorithm",
                data["algorithm"]
            )

            st.metric(
                "Robot Position",
                str(data["robot_position"])
            )

            st.metric(
                "Selected Classroom",
                data["selected_room"] or "Searching"
            )

            st.metric(
                "Total Distance",
                f"{data['total_distance']} units"
            )

            st.info(data["robot_status"])

            st.write("**Visited Classrooms**")

            for room in data["visited_rooms"]:
                st.write("📍", room)

    else:

        st.info(
            "Choose your requirements and press START INSPECTION."
        )

        fig = create_floorplan(
            robot_position="Entrance"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ALGORITHMS
elif page == "Algorithms":

    st.header("AI Search Algorithms")

    st.subheader("Navigation Algorithms")

    st.write("**A* Search**")
    st.write(
        "Uses path cost and heuristic estimation "
        "to find a route."
    )

    st.divider()

    st.write("**Uniform Cost Search (UCS)**")
    st.write(
        "Explores routes according to their accumulated cost."
    )

    st.divider()

    st.subheader("Other AI Techniques")

    with st.expander("Depth First Search (DFS)"):
        st.write(
            "Explores one branch deeply before backtracking."
        )

    with st.expander("Constraint Satisfaction (CSP)"):
        st.write(
            "Checks whether a classroom satisfies all requirements."
        )

    with st.expander("Utility-Based Agent"):
        st.write(
            "Can rank suitable classroom options according to their utility."
        )

    st.info(
        "The robot currently uses the selected A* or UCS "
        "algorithm for navigation and CSP for validation."
    )


# CSP CONSTRAINTS
elif page == "CSP Constraints":

    st.header("Classroom Constraint System")

    constraints = [
        "Classroom availability",
        "Student capacity",
        "Projector availability",
        "Required room type"
    ]

    for item in constraints:
        st.write("✓", item)

    st.info(
        "A classroom is approved only when all required constraints are satisfied."
    )


# CLASSROOM ALLOCATION
elif page == "Classroom Allocation":

    st.header("Final Classroom Allocation")

    if st.session_state.result:

        result = st.session_state.result

        if result["selected_room"]:
            st.success(
                f"Recommended Classroom: {result['selected_room']}"
            )
        else:
            st.warning("No suitable classroom was found.")

        st.subheader("Inspection Results")

        for item in result["inspection_log"]:

            with st.expander(
                f"{item['room']} — {item['status']}"
            ):
                st.write("Reason:", item["reason"])
                st.write("Distance:", item["distance"])

    else:
        st.info("Start the campus simulation first.")


# ROBOT MONITORING
elif page == "Robot Monitoring":

    st.header("Robot Monitoring")

    if st.session_state.result:

        result = st.session_state.result

        data = get_monitor_data(
            result,
            st.session_state.step
        )

        st.metric("Current Algorithm", data["algorithm"])

        st.metric(
            "Current Step",
            f"{data['current_step']} / {data['total_steps']}"
        )

        st.metric("Robot Status", data["robot_status"])

        st.metric(
            "Travel Distance",
            f"{data['total_distance']} units"
        )

        st.subheader("Inspection Decisions")

        for item in result["inspection_log"]:

            st.write(
                f"**{item['room']} — {item['status']}**"
            )

            st.caption(item["reason"])

    else:
        st.info(
            "Robot monitoring will appear after inspection starts."
        )


st.divider()

st.caption(
    "DUCA AI | Intelligent University Campus Simulation"
)
