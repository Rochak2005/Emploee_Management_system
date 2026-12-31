import streamlit as st

with open("style/style.css") as f:
     css = f.read()

st.markdown(f"<style>{css}</style>",unsafe_allow_html = True)

st.set_page_config( page_title="Employee Management System")

st.title("Employee Management System")

st.header("Employee Dashboard")

if "employees" not in st.session_state:
    st.session_state.employees = []
    
tab1 , tab2 , tab3 , tab4, tab5 = st.tabs(["Add Employee", "View Employee", "Salary Employee", "Update Employee", "Delete Employee"])

 
with tab1:
    st.subheader("Add Employee Details")
    with st.form("employee_form",clear_on_submit = True):
            name = st.text_input("Enter Employee Name")
            age = st.number_input("Enter Employee Age", min_value=18)
            department = st.selectbox("Select Department:", ["HR", "Finance", "IT","Sales"])
            salary = st.number_input("Enter Employee Salary", min_value=0)
            submitted = st.form_submit_button("Save Employee")
    if submitted:
            if name.strip() == "":
                st.error("Employee Name is Required ...!")
            elif not name.replace(" ", "").isalpha():
                st.error("Employee Name must be Alphabetic ...!")         
            elif salary <= 0:
                 st.error("Employee Salary must be Greater than 0...!")     
            else:
                employees = {
                "name": name,
                "age": age,
                "department": department,
                "salary": salary 
                }
                st.session_state.employees.append(employees)
                st.success("Employee Details Saved Done ...!")


with tab2:
    st.subheader("View Employee Details")

    st.dataframe(st.session_state.employees)


with tab3:
    st.subheader("Salary Employee Details")

    salary_rows = []

    for emp in st.session_state.employees:
        salary_rows.append({
            "name": emp["name"],
            "salary": emp["salary"]
        })
    st.dataframe(salary_rows)
    

with tab4:
    st.subheader("Update Employee")

    if len(st.session_state.employees) == 0:
        st.info("No Employee Details Found ...!")
    else :
        names = []
        for i , emp in enumerate(st.session_state.employees):
            names.append (f"{i} - {emp['name']}")

        choice = st.selectbox("Select Employee to Update", names)

        idx = names.index(choice)

        emp = st.session_state.employees[idx]

        new_name = st.text_input("new naam", value=emp["name"])
        
        new_salary = st.number_input("new salary", min_value=0, value=emp["salary"])
    if "update_message" in st.session_state:
        st.success(st.session_state.update_message)
        del st.session_state.update_message

    if st.button("Update Employee Details"):
            st.session_state.employees[idx]["name"] = new_name
            st.session_state.employees[idx]["salary"] = new_salary
            st.session_state.update_message = "Employee Details Updated Successfully ...!"
            st.rerun()

with tab5:
    st.subheader("Delete Employee Details")
    with tab5:
        st.subheader("Delete Employee")
        if len(st.session_state.employees) == 0:
            st.info("No Employee Found!")
        else:
            names = []
            for i, emp in enumerate(st.session_state.employees):
                names.append(f"{i} - {emp['name']}")
            choice = st.selectbox("Select Employee to Delete", names)
            if st.button("Delete Employee"):
                idx = names.index(choice)
                st.session_state.employees.pop(idx)
                st.success("Employee Deleted Successfully!")
                st.rerun()
     
