import streamlit as st

from model import predict_category
from priority import predict_priority


departments = {
    "Network": "IT Department",
    "Classroom": "Administration",
    "Laboratory": "Lab Department",
    "Electricity": "Electrical Department",
    "Transport": "Transport Department",
    "Library": "Library Department",
    "Hostel": "Hostel Department"
}


st.title("🎓 Smart Campus AI")

st.write(
    "AI Campus Complaint Analyzer"
)


name = st.text_input(
    "Student Name"
)


complaint = st.text_area(
    "Enter your complaint"
)


if st.button("Analyze Complaint"):

    if complaint:

        category = predict_category(
            complaint
        )

        priority = predict_priority(
            complaint
        )

        department = departments.get(
            category,
            "Administration"
        )


        st.success(
            "Complaint Analyzed!"
        )

        st.write(
            "👤 Student:",
            name
        )

        st.write(
            "📂 Category:",
            category
        )

        st.write(
            "🚨 Priority:",
            priority
        )

        st.write(
            "🏢 Department:",
            department
        )

    else:

        st.warning(
            "Please enter a complaint."
        )