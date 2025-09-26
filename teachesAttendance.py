import streamlit as st
import pandas as pd
from datetime import date, datetime

# Try to import Plotly with error handling
try:
    import plotly.express as px
    plotly_available = True
except ImportError:
    plotly_available = False
    st.error("Plotly is not installed. Please install it using: pip install plotly")

# Page Configuration
st.set_page_config(
    page_title="Smart Staff Manager",
    page_icon="🏫",
    layout="wide"
)

# Title with better design
st.markdown("""
    <div style="background:linear-gradient(45deg, #1e3c72, #2a5298); padding:20px; border-radius:10px; color:white;">
        <h1 style="margin:0; text-align:center;">🏫 Smart Staff Attendance & Management System</h1>
        <p style="text-align:center; margin:0;">Complete Staff Management Solution</p>
    </div>
""", unsafe_allow_html=True)

# Initialize session state
if "attendance" not in st.session_state:
    st.session_state.attendance = pd.DataFrame(columns=[
        "Date", "StaffID", "Name", "Gender", "Category", "Designation", 
        "Department", "Status", "Time_In", "Remarks"
    ])

# Enhanced Staff Database with 10+ Teaching Staff
staff_database = {
    "Teaching": {
        "Primary": [
            {"id": "T001", "name": "Ali Ahmed", "gender": "Male", "designation": "Senior Teacher", "subject": "General"},
            {"id": "T002", "name": "Ayesha Khan", "gender": "Female", "designation": "Head Teacher", "subject": "English"},
            {"id": "T003", "name": "Sara Riaz", "gender": "Female", "designation": "Teacher", "subject": "Mathematics"},
            {"id": "T004", "name": "Ahmed Malik", "gender": "Male", "designation": "Teacher", "subject": "Science"},
            {"id": "T005", "name": "Fatima Noor", "gender": "Female", "designation": "Teacher", "subject": "Urdu"}
        ],
        "Secondary": [
            {"id": "T006", "name": "Farhan Siddiqui", "gender": "Male", "designation": "HOD Science", "subject": "Physics"},
            {"id": "T007", "name": "Hina Abbas", "gender": "Female", "designation": "HOD Arts", "subject": "English Lit"},
            {"id": "T008", "name": "Imran Hashmi", "gender": "Male", "designation": "Senior Teacher", "subject": "Chemistry"},
            {"id": "T009", "name": "Zainab Ali", "gender": "Female", "designation": "Teacher", "subject": "Biology"},
            {"id": "T010", "name": "Bilal Raza", "gender": "Male", "designation": "Teacher", "subject": "Computer Science"},
            {"id": "T011", "name": "Nadia Shah", "gender": "Female", "designation": "Teacher", "subject": "Mathematics"},
            {"id": "T012", "name": "Usman Ghani", "gender": "Male", "designation": "Teacher", "subject": "Islamiat"}
        ]
    },
    "Non-Teaching": {
        "Administration": [
            {"id": "NT001", "name": "Rizwan Akhtar", "gender": "Male", "designation": "Office Superintendent"},
            {"id": "NT002", "name": "Fatima Javed", "gender": "Female", "designation": "Accountant"}
        ],
        "Support": [
            {"id": "NT003", "name": "Bilal Hassan", "gender": "Male", "designation": "Lab Assistant"},
            {"id": "NT004", "name": "Nadia Rauf", "gender": "Female", "designation": "Librarian"}
        ]
    }
}

# Sidebar - Main Navigation
st.sidebar.title("🎯 Navigation")

menu = st.sidebar.radio("Select Module", 
    ["📊 Dashboard", "✅ Mark Attendance", "👥 Staff Directory", "📈 Analytics", "📋 Reports"])

# Dashboard Module
if menu == "📊 Dashboard":
    st.header("📊 Live Dashboard")
    
    # Quick Stats
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_staff = sum(len(staff) for dept in staff_database.values() for staff in dept.values())
        st.metric("Total Staff", total_staff)
    
    with col2:
        today_attendance = len(st.session_state.attendance[
            st.session_state.attendance['Date'] == date.today()
        ])
        st.metric("Today's Attendance", today_attendance)
    
    with col3:
        teaching_staff = len(staff_database["Teaching"]["Primary"]) + len(staff_database["Teaching"]["Secondary"])
        st.metric("Teaching Staff", teaching_staff)
    
    with col4:
        non_teaching_staff = len(staff_database["Non-Teaching"]["Administration"]) + len(staff_database["Non-Teaching"]["Support"])
        st.metric("Non-Teaching Staff", non_teaching_staff)
    
    # Today's Attendance Overview
    st.subheader("📅 Today's Attendance Overview")
    
    if not st.session_state.attendance.empty:
        today_data = st.session_state.attendance[
            st.session_state.attendance['Date'] == date.today()
        ]
        
        if not today_data.empty:
            col1, col2 = st.columns(2)
            
            with col1:
                if plotly_available:
                    # Pie chart for attendance status
                    status_count = today_data['Status'].value_counts()
                    fig = px.pie(values=status_count.values, names=status_count.index, 
                               title="Today's Attendance Status")
                    st.plotly_chart(fig)
                else:
                    st.warning("Plotly not available for charts")
            
            with col2:
                if plotly_available:
                    # Bar chart by department
                    dept_count = today_data['Department'].value_counts()
                    fig2 = px.bar(x=dept_count.index, y=dept_count.values,
                                title="Attendance by Department")
                    st.plotly_chart(fig2)
                else:
                    # Fallback: show data as table
                    st.write("Department-wise Attendance:")
                    st.dataframe(dept_count)
        else:
            st.info("No attendance marked for today.")
    else:
        st.info("No attendance records available.")

# Rest of your code remains the same...
# [Include the rest of your code here for Mark Attendance, Staff Directory, Analytics, and Reports modules]

# Mark Attendance Module
elif menu == "✅ Mark Attendance":
    st.header("✅ Smart Attendance System")
    
    # Quick Attendance Options
    st.subheader("Quick Actions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🎯 Mark All Present", use_container_width=True):
            st.info("Bulk attendance feature would be implemented here")
    
    with col2:
        if st.button("📋 View Today's Sheet", use_container_width=True):
            today_data = st.session_state.attendance[
                st.session_state.attendance['Date'] == date.today()
            ]
            if not today_data.empty:
                st.dataframe(today_data)
            else:
                st.info("No attendance marked for today")
    
    with col3:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    
    # Main Attendance Form
    st.subheader("Individual Attendance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        category = st.selectbox("Staff Category", ["Teaching", "Non-Teaching"])
        
        if category == "Teaching":
            department = st.selectbox("Department", ["Primary", "Secondary"])
            staff_list = staff_database["Teaching"][department]
        else:
            department = st.selectbox("Department", ["Administration", "Support"])
            staff_list = staff_database["Non-Teaching"][department]
    
    with col2:
        if staff_list:
            # Staff selection with search
            staff_options = [f"{staff['id']} - {staff['name']} ({staff['designation']})" for staff in staff_list]
            selected_staff = st.selectbox("Select Staff", staff_options)
            
            # Extract staff ID
            staff_id = selected_staff.split(" - ")[0]
            staff_details = next(staff for staff in staff_list if staff['id'] == staff_id)
            
            # Display staff details
            st.info(f"""
            **Selected Staff:** {staff_details['name']}
            **Designation:** {staff_details['designation']}
            **Gender:** {staff_details['gender']}
            """)
        else:
            st.warning("No staff available in this department")
            staff_details = None
    
    # Attendance Details
    col1, col2, col3 = st.columns(3)
    
    with col1:
        status = st.selectbox("Status", 
            ["Present 🟢", "Late 🟡", "Half-Day 🟠", "Absent 🔴", "Leave 📄"])
    
    with col2:
        time_in = st.time_input("Time In", value=datetime.now().time())
    
    with col3:
        remarks = st.text_input("Remarks (Optional)")
    
    # Submit Attendance
    if st.button("✅ Mark Attendance", type="primary", use_container_width=True) and staff_details:
        new_record = {
            "Date": date.today(),
            "StaffID": staff_details['id'],
            "Name": staff_details['name'],
            "Gender": staff_details['gender'],
            "Category": category,
            "Designation": staff_details['designation'],
            "Department": department,
            "Status": status,
            "Time_In": time_in.strftime("%H:%M"),
            "Remarks": remarks
        }
        
        st.session_state.attendance = pd.concat([
            st.session_state.attendance, 
            pd.DataFrame([new_record])
        ], ignore_index=True)
        
        st.success(f"✅ Attendance marked for {staff_details['name']}!")

# Staff Directory Module
elif menu == "👥 Staff Directory":
    st.header("👥 Complete Staff Directory")
    
    tab1, tab2 = st.tabs(["Teaching Staff", "Non-Teaching Staff"])
    
    with tab1:
        st.subheader("📚 Teaching Staff")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Primary Section Teachers**")
            for staff in staff_database["Teaching"]["Primary"]:
                with st.expander(f"👨‍🏫 {staff['name']} - {staff['designation']}"):
                    st.write(f"**Staff ID:** {staff['id']}")
                    st.write(f"**Subject:** {staff.get('subject', 'N/A')}")
                    st.write(f"**Gender:** {staff['gender']}")
        
        with col2:
            st.write("**Secondary Section Teachers**")
            for staff in staff_database["Teaching"]["Secondary"]:
                with st.expander(f"👩‍🏫 {staff['name']} - {staff['designation']}"):
                    st.write(f"**Staff ID:** {staff['id']}")
                    st.write(f"**Subject:** {staff.get('subject', 'N/A')}")
                    st.write(f"**Gender:** {staff['gender']}")
    
    with tab2:
        st.subheader("💼 Non-Teaching Staff")
        
        for dept, staff_list in staff_database["Non-Teaching"].items():
            st.write(f"**{dept} Staff**")
            for staff in staff_list:
                st.write(f"- {staff['name']} ({staff['designation']})")

# Analytics Module
elif menu == "📈 Analytics":
    st.header("📈 Advanced Analytics")
    
    if not st.session_state.attendance.empty:
        # Date range selector
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Start Date", date.today() - pd.Timedelta(days=30))
        with col2:
            end_date = st.date_input("End Date", date.today())
        
        # Filter data
        filtered_data = st.session_state.attendance[
            (st.session_state.attendance['Date'] >= start_date) & 
            (st.session_state.attendance['Date'] <= end_date)
        ]
        
        if not filtered_data.empty:
            if plotly_available:
                # Monthly attendance trend
                monthly_trend = filtered_data.groupby('Date').size()
                fig = px.line(x=monthly_trend.index, y=monthly_trend.values, 
                             title="Monthly Attendance Trend")
                st.plotly_chart(fig)
                
                # Department-wise analysis
                dept_analysis = filtered_data.groupby('Department').size()
                fig2 = px.bar(x=dept_analysis.index, y=dept_analysis.values,
                             title="Department-wise Attendance")
                st.plotly_chart(fig2)
            else:
                st.warning("Analytics charts require Plotly. Please install plotly.")
                st.write("Filtered Data Summary:")
                st.dataframe(filtered_data)
        else:
            st.info("No data available for selected period.")
    else:
        st.info("No attendance data available for analytics.")

# Reports Module
elif menu == "📋 Reports":
    st.header("📋 Generate Reports")
    
    report_type = st.selectbox("Select Report Type", 
        ["Daily Attendance Report", "Monthly Summary", "Staff Performance"])
    
    if report_type == "Daily Attendance Report":
        report_date = st.date_input("Select Date", date.today())
        
        if st.button("Generate Daily Report"):
            daily_report = st.session_state.attendance[
                st.session_state.attendance['Date'] == report_date
            ]
            
            if not daily_report.empty:
                st.success(f"Daily Report for {report_date}")
                st.dataframe(daily_report, use_container_width=True)
                
                # Download option
                csv = daily_report.to_csv(index=False)
                st.download_button("📥 Download Daily Report", csv, 
                                 f"daily_report_{report_date}.csv", "text/csv")
            else:
                st.warning("No data available for selected date.")

# Footer
st.markdown("---")
st.markdown("**🏫 Smart Staff Manager v2.0** | *Professional School Management System*")