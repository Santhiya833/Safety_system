import streamlit as st

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="Industrial Knowledge Assistant",
    page_icon="🏭",
    layout="wide"
)

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("📂 Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Ask AI",
        "Incident Search",
        "Knowledge Base",
        "Reports"
    ]
)

# -------------------------
# Dashboard
# -------------------------
if page == "Dashboard":

    st.title("🏭 Industrial Knowledge Assistant")
    st.write("AI-powered Organizational Knowledge System")

    col1, col2, col3 = st.columns(3)

    col1.metric("Reports Indexed", "12,458")
    col2.metric("Past Incidents", "2,137")
    col3.metric("Safety SOPs", "341")

    st.divider()

    st.subheader("Recent Incidents")

    st.table([
        {
            "Date":"12-04-2024",
            "Equipment":"Conveyor Belt",
            "Severity":"Medium"
        },
        {
            "Date":"19-08-2023",
            "Equipment":"Boiler",
            "Severity":"High"
        },
        {
            "Date":"02-11-2022",
            "Equipment":"Crusher",
            "Severity":"Low"
        }
    ])

# -------------------------
# Ask AI
# -------------------------
elif page == "Ask AI":

    st.title("🤖 AI Safety Assistant")

    question = st.text_input(
        "Ask a question",
        placeholder="Example: Has a conveyor belt fire happened before?"
    )

    if st.button("Search"):

        st.success("Relevant Reports Found")

        st.write("### Retrieved Documents")

        st.info("""
Report #184

Incident:
Conveyor motor overheated due to lubrication failure.

Root Cause:
Bearing wear.

Corrective Action:
Lubrication schedule updated.
""")

        st.write("### AI Summary")

        st.write("""
A similar incident occurred in 2024.

The primary cause was insufficient lubrication,
which increased bearing temperature and eventually
caused motor overheating.

Recommended inspection:
• Bearing condition
• Lubrication
• Motor vibration
""")

# -------------------------
# Incident Search
# -------------------------
elif page == "Incident Search":

    st.title("🔍 Incident Search")

    keyword = st.text_input("Enter Keyword")

    if keyword:

        st.write("Matching Reports")

        st.table([
            {
                "Report ID":184,
                "Incident":"Conveyor Fire",
                "Year":2024
            },
            {
                "Report ID":152,
                "Incident":"Motor Overheating",
                "Year":2023
            }
        ])

# -------------------------
# Knowledge Base
# -------------------------
elif page == "Knowledge Base":

    st.title("📚 Organizational Knowledge")

    st.write("""
✔ SOP Documents

✔ Maintenance Manuals

✔ Safety Bulletins

✔ Accident Reports

✔ Inspection Reports

✔ Electrical Guidelines

✔ Root Cause Analysis Reports
""")

# -------------------------
# Reports
# -------------------------
elif page == "Reports":

    st.title("📄 Uploaded Reports")

    st.table([
        {
            "File":"Boiler_Incident_2023.pdf",
            "Status":"Indexed"
        },
        {
            "File":"Crusher_Failure.pdf",
            "Status":"Indexed"
        },
        {
            "File":"Conveyor_Inspection.pdf",
            "Status":"Indexed"
        }
    ])