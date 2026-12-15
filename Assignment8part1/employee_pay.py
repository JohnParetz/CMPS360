
# Employee Pay Calculator

# Validate numeric input
def get_number(message, minimum, maximum):
    while True:
        try:
            value = float(input(message))

            if minimum <= value <= maximum:
                return value
            else:
                print(f"Enter a value between {minimum} and {maximum}.")

        except ValueError:
            print("Invalid input. Please enter a number.")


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


# Main application
running = True

while running:
    print("\n================================")
    print("    Employee Pay Calculator")
    print("================================")

    employee_name = input("Employee Name: ").strip()

    while not employee_name:
        print("Employee name cannot be empty.")
        employee_name = input("Employee Name: ").strip()

    hourly_rate = get_number("Hourly Pay Rate: $", 0.01, 10000)
    hours_worked = get_number("Weekly Hours Worked: ", 0, 168)
    tax_rate = get_number("Estimated Tax Rate (%): ", 0, 100)

    # Calculate employee pay
    regular_pay, overtime_hours, overtime_pay = calculate_pay(
        hourly_rate, hours_worked
    )

    gross_pay = regular_pay + overtime_pay
    tax_deduction = gross_pay * (tax_rate / 100)
    net_pay = gross_pay - tax_deduction

    # Display payroll report
    print("\n================================")
    print("         Payroll Report")
    print("================================")
    print(f"Employee: {employee_name}")
    print(f"Hourly Rate: ${hourly_rate:.2f}")
    print(f"Total Hours: {hours_worked:.2f}")
    print(f"Overtime Hours: {overtime_hours:.2f}")
    print("--------------------------------")
    print(f"Regular Pay: ${regular_pay:.2f}")
    print(f"Overtime Pay: ${overtime_pay:.2f}")
    print(f"Gross Pay: ${gross_pay:.2f}")
    print(f"Tax Deduction: ${tax_deduction:.2f}")
    print(f"Net Pay: ${net_pay:.2f}")
    print("================================")

    # Ask if the user wants to continue
    choice = input("Calculate another employee? (y/n): ").lower().strip()

    while choice not in ["y", "n"]:
        print("Please enter y or n.")
        choice = input("Calculate another employee? (y/n): ").lower().strip()

    if choice == "n":
        running = False

print("\nThank you for using the Employee Pay Calculator!")
