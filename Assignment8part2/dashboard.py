
# Employee Payroll & Labor Analytics

import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path

# Configure dashboard
st.set_page_config(
    page_title="Employee Payroll Analytics",
    layout="wide"
)


# Calculate regular and overtime pay
def calculate_pay(hourly_rate, hours_worked):
    if hours_worked > 40:
        regular_pay = 40 * hourly_rate
        overtime_hours = hours_worked - 40
        overtime_pay = overtime_hours * hourly_rate * 1.5
    else:
        regular_pay = hours_worked * hourly_rate
        overtime_hours = 0
        overtime_pay = 0

    return regular_pay, overtime_hours, overtime_pay


# Load employee dataset
file_path = Path(__file__).parent / "employees.csv"
df = pd.read_csv(file_path)

# Calculate payroll for each employee
for index, employee in df.iterrows():
    regular, overtime_hours, overtime = calculate_pay(
        employee["HourlyRate"],
        employee["HoursWorked"]
    )

    df.loc[index, "RegularPay"] = regular
    df.loc[index, "OvertimeHours"] = overtime_hours
    df.loc[index, "OvertimePay"] = overtime

# Calculate gross pay, deductions and net pay
df["GrossPay"] = df["RegularPay"] + df["OvertimePay"]
df["TaxDeduction"] = df["GrossPay"] * (df["TaxRate"] / 100)
df["NetPay"] = df["GrossPay"] - df["TaxDeduction"]

# Dashboard title
st.title("Employee Payroll & Labor Analytics")
st.write("Analyze weekly employee earnings, labor costs and overtime.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")
st.sidebar.divider()

# Reset filter selections
def reset_filters():
    st.session_state.department = "All Departments"
    st.session_state.employee_type = "All Employees"


department = st.sidebar.selectbox(
    "Department",
    ["All Departments"] + sorted(df["Department"].unique()),
    key="department"
)

employee_type = st.sidebar.radio(
    "Employee Type",
    ["All Employees", "With Overtime", "Without Overtime"],
    key="employee_type"
)

# Filter employee data
filtered_df = df.copy()

if department != "All Departments":
    filtered_df = filtered_df[
        filtered_df["Department"] == department
    ]

if employee_type == "With Overtime":
    filtered_df = filtered_df[
        filtered_df["OvertimeHours"] > 0
    ]

elif employee_type == "Without Overtime":
    filtered_df = filtered_df[
        filtered_df["OvertimeHours"] == 0
    ]

st.sidebar.divider()

st.sidebar.caption(
    f"Showing {len(filtered_df)} of {len(df)} employees"
)

st.sidebar.button(
    "Reset Filters",
    on_click=reset_filters,
    width="stretch"
)

# Check if records are available
if filtered_df.empty:
    st.warning("No employees match the selected filters.")
    st.stop()

# Key performance indicators
st.header("Weekly Payroll Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Employees",
    len(filtered_df),
    border=True
)

col2.metric(
    "Gross Payroll",
    f"${filtered_df['GrossPay'].sum():,.2f}",
    border=True
)

col3.metric(
    "Net Payroll",
    f"${filtered_df['NetPay'].sum():,.2f}",
    border=True
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Average Hourly Rate",
    f"${filtered_df['HourlyRate'].mean():.2f}",
    border=True
)

col5.metric(
    "Total Hours Worked",
    f"{filtered_df['HoursWorked'].sum():.0f}",
    border=True
)

col6.metric(
    "Overtime Hours",
    f"{filtered_df['OvertimeHours'].sum():.0f}",
    border=True
)
st.divider()

department_colors = {
    "IT": "#60A5FA",
    "Management": "#A78BFA",
    "Operations": "#34D399",
    "Sales": "#FBBF24"
}

# Chart 1 - Payroll costs by department
department_payroll = filtered_df.groupby(
    "Department", as_index=False
)["GrossPay"].sum()

bar_chart = px.bar(
    department_payroll,
    x="Department",
    y="GrossPay",
    color="Department",
    title="Payroll Costs by Department",
    labels={"GrossPay": "Gross Payroll ($)"}
)

# Chart 2 - Regular pay vs overtime pay
pay_data = pd.DataFrame({
    "Pay Type": ["Regular Pay", "Overtime Pay"],
    "Amount": [
        filtered_df["RegularPay"].sum(),
        filtered_df["OvertimePay"].sum()
    ]
})

pie_chart = px.pie(
    pay_data,
    names="Pay Type",
    values="Amount",
    hole=0.4,
    title="Regular Pay vs Overtime Pay"
)

# Display charts side by side
chart1, chart2 = st.columns(2)

chart1.plotly_chart(bar_chart, width="stretch")
chart2.plotly_chart(pie_chart, width="stretch")

# Chart 3 - Hours worked vs gross pay
scatter_chart = px.scatter(
    filtered_df,
    color_discrete_map=department_colors,
    x="HoursWorked",
    y="GrossPay",
    color="Department",
    hover_name="Employee",
    title="Hours Worked vs Gross Pay",
    labels={
        "HoursWorked": "Weekly Hours Worked",
        "GrossPay": "Gross Pay ($)"
    }
)

st.plotly_chart(scatter_chart, width="stretch")

# Display employee payroll records
st.header("Employee Payroll Records")

st.dataframe(
    filtered_df.round(2),
    width="stretch",
    hide_index=True,
    column_config={
        "HourlyRate": st.column_config.NumberColumn(
            "Hourly Rate", format="$%.2f"
        ),
        "HoursWorked": "Hours Worked",
        "TaxRate": st.column_config.NumberColumn(
            "Tax Rate", format="%.1f%%"
        ),
        "RegularPay": st.column_config.NumberColumn(
            "Regular Pay", format="$%.2f"
        ),
        "OvertimeHours": "Overtime Hours",
        "OvertimePay": st.column_config.NumberColumn(
            "Overtime Pay", format="$%.2f"
        ),
        "GrossPay": st.column_config.NumberColumn(
            "Gross Pay", format="$%.2f"
        ),
        "TaxDeduction": st.column_config.NumberColumn(
            "Tax Deduction", format="$%.2f"
        ),
        "NetPay": st.column_config.NumberColumn(
            "Net Pay", format="$%.2f"
        )
    }
)

st.caption("All employee records are fictional. Tax deductions are estimates.")
