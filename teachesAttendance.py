import streamlit as st
import pandas as pd
from datetime import date, datetime
import os
import json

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

# Data files
ATTENDANCE_FILE = "attendance_data.csv"
STAFF_FILE = "staff_data.json"
USERS_FILE = "users.json"

# Initialize default users (admin/staff)
def init_users():
    if not os.path.exists(USERS_FILE):
        users = {
            "admin": {"password": "admin123", "role": "Admin"},
            "staff": {"password": "staff123", "role": "Staff"}
        }
        with open(USERS_FILE, "w") as f:
            json.dump(users, f)

# Load attendance data from CSV
def load_attendance():
    if os.path.exists(ATTENDANCE_FILE):
        df = pd.read_csv(ATTENDANCE_FILE)
        df['Date'] = pd.to_datetime(df['Date']).dt.date
        return df
    return pd.DataFrame(columns=[
        "Date", "StaffID", "Name", "Gender", "Category", "Designation",
        "Department", "Status", "Time_In", "Remarks"
    ])

# Save attendance data to CSV
def save_attendance(df):
    df.to_csv(ATTENDANCE_FILE, index=False)

# Initialize session state
if "attendance" not in st.session_state:
    st.session_state.attendance = load_attendance()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.username = None

init_users()

# Load or create staff database
def load_staff_database():
    if os.path.exists(STAFF_FILE):
        with open(STAFF_FILE, "r") as f:
            return json.load(f)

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

    with open(STAFF_FILE, "w") as f:
        json.dump(staff_database, f)

    return staff_database

staff_database = load_staff_database()

# Login Page
def login_page():
    st.markdown("""
        <div style="background:linear-gradient(45deg, #1e3c72, #2a5298); padding:40px; border-radius:10px; color:white; text-align:center;">
            <h1 style="margin:0;">🏫 Smart Staff Manager</h1>
            <p style="margin:10px 0 0 0;">School Attendance System</p>
        </div>
    """, unsafe_allow_html=True)

    st.write("")
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.subheader("🔐 Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True, type="primary"):
            with open(USERS_FILE, "r") as f:
                users = json.load(f)

            if username in users and users[username]["password"] == password:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.user_role = users[username]["role"]
                st.success(f"Welcome {username}!")
                st.rerun()
            else:
                st.error("Invalid username or password")

        st.info("Demo Credentials:\n- Admin: admin / admin123\n- Staff: staff / staff123")

# Check if user is logged in
if not st.session_state.logged_in:
    login_page()
    st.stop()

# Title with better design
st.markdown("""
    <div style="background:linear-gradient(45deg, #1e3c72, #2a5298); padding:20px; border-radius:10px; color:white;">
        <h1 style="margin:0; text-align:center;">🏫 Smart Staff Attendance & Management System</h1>
        <p style="text-align:center; margin:0;">Complete Staff Management Solution</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar - Main Navigation
st.sidebar.title("🎯 Navigation")
st.sidebar.write(f"**User:** {st.session_state.username} ({st.session_state.user_role})")

if st.session_state.user_role == "Admin":
    menu = st.sidebar.radio("Select Module",
        ["📊 Dashboard", "✅ Mark Attendance", "👥 Staff Directory", "📈 Analytics", "📋 Reports", "⚙️ Admin Panel"])
else:
    menu = st.sidebar.radio("Select Module",
        ["📊 Dashboard", "✅ Mark Attendance", "👥 Staff Directory", "📈 Analytics"])

if st.sidebar.button("🚪 Logout", use_container_width=True):
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.user_role = None
    st.rerun()

# Check if attendance already marked for staff on given date
def check_duplicate_attendance(staff_id, check_date):
    existing = st.session_state.attendance[
        (st.session_state.attendance['StaffID'] == staff_id) &
        (st.session_state.attendance['Date'] == check_date)
    ]
    return not existing.empty

# Get attendance record index
def get_attendance_index(staff_id, check_date):
    matching = st.session_state.attendance[
        (st.session_state.attendance['StaffID'] == staff_id) &
        (st.session_state.attendance['Date'] == check_date)
    ]
    if not matching.empty:
        return matching.index[0]
    return None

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
            all_staff = []
            for category_type in staff_database.values():
                for dept_staff in category_type.values():
                    all_staff.extend(dept_staff)

            marked_count = 0
            for staff in all_staff:
                if not check_duplicate_attendance(staff['id'], date.today()):
                    new_record = {
                        "Date": date.today(),
                        "StaffID": staff['id'],
                        "Name": staff['name'],
                        "Gender": staff['gender'],
                        "Category": "Teaching" if staff['id'].startswith('T') else "Non-Teaching",
                        "Designation": staff['designation'],
                        "Department": "Primary" if staff['id'] in [s['id'] for s in staff_database["Teaching"]["Primary"]] else "Secondary" if staff['id'].startswith('T') else "Administration" if staff['id'] in [s['id'] for s in staff_database["Non-Teaching"]["Administration"]] else "Support",
                        "Status": "Present 🟢",
                        "Time_In": datetime.now().strftime("%H:%M"),
                        "Remarks": "Bulk marked"
                    }
                    st.session_state.attendance = pd.concat([
                        st.session_state.attendance,
                        pd.DataFrame([new_record])
                    ], ignore_index=True)
                    marked_count += 1

            save_attendance(st.session_state.attendance)
            st.success(f"✅ Marked {marked_count} staff as Present!")
            st.rerun()

    with col2:
        if st.button("📋 View Today's Sheet", use_container_width=True):
            today_data = st.session_state.attendance[
                st.session_state.attendance['Date'] == date.today()
            ]
            if not today_data.empty:
                st.dataframe(today_data, use_container_width=True)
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
            staff_options = [f"{staff['id']} - {staff['name']} ({staff['designation']})" for staff in staff_list]
            selected_staff = st.selectbox("Select Staff", staff_options)

            staff_id = selected_staff.split(" - ")[0]
            staff_details = next(staff for staff in staff_list if staff['id'] == staff_id)

            st.info(f"""
            **Selected Staff:** {staff_details['name']}
            **Designation:** {staff_details['designation']}
            **Gender:** {staff_details['gender']}
            """)
        else:
            st.warning("No staff available in this department")
            staff_details = None

    # Check if already marked
    if staff_details:
        is_duplicate = check_duplicate_attendance(staff_details['id'], date.today())
        if is_duplicate:
            st.warning(f"⚠️ Attendance already marked for {staff_details['name']} today!")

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
    col1, col2 = st.columns(2)

    with col1:
        if st.button("✅ Mark Attendance", type="primary", use_container_width=True) and staff_details:
            if check_duplicate_attendance(staff_details['id'], date.today()):
                st.error("❌ Attendance already marked for this staff today!")
            else:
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

                save_attendance(st.session_state.attendance)
                st.success(f"✅ Attendance marked for {staff_details['name']}!")
                st.rerun()

    with col2:
        if st.button("✏️ Edit Today's Attendance", use_container_width=True) and staff_details:
            idx = get_attendance_index(staff_details['id'], date.today())
            if idx is not None:
                st.session_state.edit_index = idx
                st.session_state.show_edit = True

    # Edit form
    if st.session_state.get("show_edit", False) and st.session_state.get("edit_index") is not None:
        st.subheader("✏️ Edit Attendance Record")
        idx = st.session_state.edit_index
        record = st.session_state.attendance.iloc[idx]

        col1, col2, col3 = st.columns(3)

        with col1:
            new_status = st.selectbox("Status",
                ["Present 🟢", "Late 🟡", "Half-Day 🟠", "Absent 🔴", "Leave 📄"],
                index=["Present 🟢", "Late 🟡", "Half-Day 🟠", "Absent 🔴", "Leave 📄"].index(record['Status']))

        with col2:
            new_time = st.time_input("Time In", value=datetime.strptime(record['Time_In'], "%H:%M").time())

        with col3:
            new_remarks = st.text_input("Remarks", value=record['Remarks'])

        col1, col2 = st.columns(2)

        with col1:
            if st.button("💾 Save Changes", type="primary", use_container_width=True):
                st.session_state.attendance.at[idx, 'Status'] = new_status
                st.session_state.attendance.at[idx, 'Time_In'] = new_time.strftime("%H:%M")
                st.session_state.attendance.at[idx, 'Remarks'] = new_remarks
                save_attendance(st.session_state.attendance)
                st.session_state.show_edit = False
                st.success("✅ Record updated!")
                st.rerun()

        with col2:
            if st.button("❌ Cancel", use_container_width=True):
                st.session_state.show_edit = False
                st.rerun()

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

                csv = daily_report.to_csv(index=False)
                st.download_button("📥 Download Daily Report", csv,
                                 f"daily_report_{report_date}.csv", "text/csv")
            else:
                st.warning("No data available for selected date.")

    elif report_type == "Monthly Summary":
        col1, col2 = st.columns(2)

        with col1:
            month = st.selectbox("Select Month", range(1, 13), format_func=lambda x: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][x-1])

        with col2:
            year = st.number_input("Select Year", value=date.today().year, min_value=2020)

        if st.button("Generate Monthly Report"):
            monthly_data = st.session_state.attendance[
                (st.session_state.attendance['Date'].dt.month == month) &
                (st.session_state.attendance['Date'].dt.year == year)
            ]

            if not monthly_data.empty:
                st.success(f"Monthly Report - {['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][month-1]} {year}")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Total Records", len(monthly_data))

                with col2:
                    present_count = len(monthly_data[monthly_data['Status'] == 'Present 🟢'])
                    st.metric("Present", present_count)

                with col3:
                    absent_count = len(monthly_data[monthly_data['Status'] == 'Absent 🔴'])
                    st.metric("Absent", absent_count)

                st.subheader("Detailed Monthly Data")
                st.dataframe(monthly_data, use_container_width=True)

                csv = monthly_data.to_csv(index=False)
                st.download_button("📥 Download Monthly Report", csv,
                                 f"monthly_report_{month}_{year}.csv", "text/csv")
            else:
                st.warning("No data available for selected month.")

    elif report_type == "Staff Performance":
        if not st.session_state.attendance.empty:
            col1, col2 = st.columns(2)

            with col1:
                start_date = st.date_input("Start Date", date.today() - pd.Timedelta(days=30))

            with col2:
                end_date = st.date_input("End Date", date.today())

            if st.button("Generate Performance Report"):
                filtered_data = st.session_state.attendance[
                    (st.session_state.attendance['Date'] >= start_date) &
                    (st.session_state.attendance['Date'] <= end_date)
                ]

                if not filtered_data.empty:
                    st.success(f"Staff Performance Report ({start_date} to {end_date})")

                    performance = []
                    for staff_id in filtered_data['StaffID'].unique():
                        staff_records = filtered_data[filtered_data['StaffID'] == staff_id]
                        total_days = len(staff_records)
                        present = len(staff_records[staff_records['Status'] == 'Present 🟢'])
                        late = len(staff_records[staff_records['Status'] == 'Late 🟡'])
                        half_day = len(staff_records[staff_records['Status'] == 'Half-Day 🟠'])
                        absent = len(staff_records[staff_records['Status'] == 'Absent 🔴'])
                        leave = len(staff_records[staff_records['Status'] == 'Leave 📄'])

                        attendance_pct = (present / total_days * 100) if total_days > 0 else 0

                        performance.append({
                            "Staff ID": staff_id,
                            "Name": staff_records.iloc[0]['Name'],
                            "Total Days": total_days,
                            "Present": present,
                            "Late": late,
                            "Half-Day": half_day,
                            "Absent": absent,
                            "Leave": leave,
                            "Attendance %": f"{attendance_pct:.1f}%"
                        })

                    perf_df = pd.DataFrame(performance)
                    st.dataframe(perf_df, use_container_width=True)

                    csv = perf_df.to_csv(index=False)
                    st.download_button("📥 Download Performance Report", csv,
                                     f"performance_report_{start_date}_{end_date}.csv", "text/csv")

                    if plotly_available:
                        fig = px.bar(perf_df, x='Name', y='Attendance %',
                                   title="Staff Attendance Percentage")
                        st.plotly_chart(fig)
                else:
                    st.warning("No data available for selected period.")
        else:
            st.info("No attendance data available.")

# Admin Panel Module
elif menu == "⚙️ Admin Panel":
    st.header("⚙️ Admin Panel")

    admin_tab1, admin_tab2, admin_tab3, admin_tab4 = st.tabs(["Staff Management", "Attendance History", "User Management", "System Settings"])

    with admin_tab1:
        st.subheader("👥 Staff Management")

        action = st.radio("Select Action", ["View All Staff", "Add New Staff", "Edit Staff", "Delete Staff"])

        if action == "View All Staff":
            st.write("**All Staff Members**")
            all_staff = []
            for category, depts in staff_database.items():
                for dept, staff_list in depts.items():
                    for staff in staff_list:
                        all_staff.append({
                            "ID": staff['id'],
                            "Name": staff['name'],
                            "Category": category,
                            "Department": dept,
                            "Designation": staff['designation'],
                            "Gender": staff['gender']
                        })

            staff_df = pd.DataFrame(all_staff)
            st.dataframe(staff_df, use_container_width=True)
            st.write(f"**Total Staff:** {len(all_staff)}")

        elif action == "Add New Staff":
            st.write("**Add New Staff Member**")

            col1, col2 = st.columns(2)

            with col1:
                new_category = st.selectbox("Category", ["Teaching", "Non-Teaching"])
                if new_category == "Teaching":
                    new_dept = st.selectbox("Department", ["Primary", "Secondary"])
                else:
                    new_dept = st.selectbox("Department", ["Administration", "Support"])

            with col2:
                new_id = st.text_input("Staff ID (e.g., T013)")
                new_name = st.text_input("Full Name")

            col1, col2 = st.columns(2)

            with col1:
                new_gender = st.selectbox("Gender", ["Male", "Female"])
                new_designation = st.text_input("Designation")

            with col2:
                new_subject = st.text_input("Subject/Role")

            if st.button("➕ Add Staff", type="primary", use_container_width=True):
                if new_id and new_name and new_designation:
                    new_staff = {
                        "id": new_id,
                        "name": new_name,
                        "gender": new_gender,
                        "designation": new_designation,
                        "subject": new_subject
                    }

                    staff_database[new_category][new_dept].append(new_staff)

                    with open(STAFF_FILE, "w") as f:
                        json.dump(staff_database, f)

                    st.success(f"✅ Staff member {new_name} added successfully!")
                    st.rerun()
                else:
                    st.error("Please fill all required fields")

        elif action == "Edit Staff":
            st.write("**Edit Staff Member**")

            all_staff = []
            for category, depts in staff_database.items():
                for dept, staff_list in depts.items():
                    for staff in staff_list:
                        all_staff.append((f"{staff['id']} - {staff['name']}", staff, category, dept))

            if all_staff:
                selected = st.selectbox("Select Staff", [s[0] for s in all_staff])
                staff_to_edit, category, dept = next((s[1:] for s in all_staff if s[0] == selected), (None, None, None))

                if staff_to_edit:
                    col1, col2 = st.columns(2)

                    with col1:
                        edit_name = st.text_input("Name", value=staff_to_edit['name'])
                        edit_gender = st.selectbox("Gender", ["Male", "Female"], index=0 if staff_to_edit['gender'] == "Male" else 1)

                    with col2:
                        edit_designation = st.text_input("Designation", value=staff_to_edit['designation'])
                        edit_subject = st.text_input("Subject", value=staff_to_edit.get('subject', ''))

                    if st.button("💾 Update Staff", type="primary", use_container_width=True):
                        staff_to_edit['name'] = edit_name
                        staff_to_edit['gender'] = edit_gender
                        staff_to_edit['designation'] = edit_designation
                        staff_to_edit['subject'] = edit_subject

                        with open(STAFF_FILE, "w") as f:
                            json.dump(staff_database, f)

                        st.success("✅ Staff member updated!")
                        st.rerun()

        elif action == "Delete Staff":
            st.write("**Delete Staff Member**")

            all_staff = []
            for category, depts in staff_database.items():
                for dept, staff_list in depts.items():
                    for staff in staff_list:
                        all_staff.append((f"{staff['id']} - {staff['name']}", staff, category, dept))

            if all_staff:
                selected = st.selectbox("Select Staff to Delete", [s[0] for s in all_staff])
                staff_to_delete, category, dept = next((s[1:] for s in all_staff if s[0] == selected), (None, None, None))

                if staff_to_delete:
                    st.warning(f"⚠️ Are you sure you want to delete {staff_to_delete['name']}?")

                    if st.button("🗑️ Delete Staff", type="secondary", use_container_width=True):
                        staff_database[category][dept].remove(staff_to_delete)

                        with open(STAFF_FILE, "w") as f:
                            json.dump(staff_database, f)

                        st.success("✅ Staff member deleted!")
                        st.rerun()

    with admin_tab2:
        st.subheader("📊 Attendance History")

        search_staff = st.text_input("Search by Staff Name or ID")

        if search_staff:
            search_results = st.session_state.attendance[
                (st.session_state.attendance['Name'].str.contains(search_staff, case=False)) |
                (st.session_state.attendance['StaffID'].str.contains(search_staff, case=False))
            ]

            if not search_results.empty:
                st.dataframe(search_results, use_container_width=True)
                st.write(f"**Found {len(search_results)} records**")
            else:
                st.info("No records found")
        else:
            st.info("Enter staff name or ID to search")

    with admin_tab3:
        st.subheader("👤 User Management")

        with open(USERS_FILE, "r") as f:
            users = json.load(f)

        st.write("**Current Users**")
        for username, user_info in users.items():
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                st.write(f"**{username}**")
            with col2:
                st.write(f"Role: {user_info['role']}")
            with col3:
                if username != "admin":
                    if st.button("🗑️", key=f"del_{username}"):
                        del users[username]
                        with open(USERS_FILE, "w") as f:
                            json.dump(users, f)
                        st.success("User deleted!")
                        st.rerun()

        st.subheader("Add New User")
        col1, col2, col3 = st.columns(3)

        with col1:
            new_username = st.text_input("Username")

        with col2:
            new_password = st.text_input("Password", type="password")

        with col3:
            new_role = st.selectbox("Role", ["Admin", "Staff"])

        if st.button("➕ Add User", type="primary", use_container_width=True):
            if new_username and new_password:
                if new_username in users:
                    st.error("User already exists!")
                else:
                    users[new_username] = {"password": new_password, "role": new_role}
                    with open(USERS_FILE, "w") as f:
                        json.dump(users, f)
                    st.success(f"✅ User {new_username} added!")
                    st.rerun()
            else:
                st.error("Please fill all fields")

    with admin_tab4:
        st.subheader("⚙️ System Settings")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Attendance Records", len(st.session_state.attendance))
            st.metric("Total Staff", sum(len(staff) for dept in staff_database.values() for staff in dept.values()))

        with col2:
            st.metric("Data File Size", f"{os.path.getsize(ATTENDANCE_FILE) / 1024:.2f} KB" if os.path.exists(ATTENDANCE_FILE) else "0 KB")
            st.metric("Total Users", len(users))

        st.subheader("Data Management")

        if st.button("🔄 Reload Data from Files", use_container_width=True):
            st.session_state.attendance = load_attendance()
            st.success("✅ Data reloaded!")
            st.rerun()

        if st.button("📥 Export All Data", use_container_width=True):
            csv = st.session_state.attendance.to_csv(index=False)
            st.download_button("Download All Data", csv, "attendance_backup.csv", "text/csv")

# Footer
st.markdown("---")
st.markdown("**🏫 Smart Staff Manager v3.0** | *Professional School Management System*")