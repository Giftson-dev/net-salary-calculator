def calculate_net_salary():
    
    print("=== ENTER EMPLOYEE DETAILS ===")
    payroll_number = input("Payroll Number: ").strip()
    name = input("Employee Name: ").strip()
    gender = input("Gender: ").strip()
    department = input("Department: ").strip()

    while True:
        try:
            basic_salary = float(input("Basic Salary (Ksh): "))
            if basic_salary < 0:
                print("Basic salary cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a numeric value for basic salary.")

    
    house_allowance = 6500.0
    medical_allowance = 5500.0
    gross_pay = basic_salary + house_allowance + medical_allowance

    # c. Calculate PAYE based on gross pay bracket (0%, 4%, 5%, 6%) 
    if gross_pay <= 24000:
        paye_rate = 0.00
    elif gross_pay <= 40000:
        paye_rate = 0.04
    elif gross_pay <= 60000:
        paye_rate = 0.05
    else:
        paye_rate = 0.06

    paye = gross_pay * paye_rate

    # d. Calculate NHIF (2% of gross pay) and NSSF (3% of basic salary)
    nhif = gross_pay * 0.02
    nssf = basic_salary * 0.03

    # e. Compute total deductions and net pay
    total_deductions = paye + nhif + nssf
    net_pay = gross_pay - total_deductions

    print("\n" + "=" * 48)
    print("           EMPLOYEE PAYSLIP / SALARY SUMMARY")
    print("=" * 48)
    print(f"Payroll Number    : {payroll_number}")
    print(f"Name              : {name}")
    print(f"Gender            : {gender}")
    print(f"Department        : {department}")
    print("-" * 48)
    print("EARNINGS")
    print(f"  Basic Salary      : Ksh {basic_salary:,.2f}")
    print(f"  House Allowance : Ksh {house_allowance:,.2f}")
    print(f"  Medical Allow.  : Ksh {medical_allowance:,.2f}")
    print(f"  Gross Pay       : Ksh {gross_pay:,.2f}")
    print("-" * 48)
    print("DEDUCTIONS")
    print(f"  PAYE ({paye_rate * 100:.0f}%)        : Ksh {paye:,.2f}")
    print(f"  NHIF (2%)         : Ksh {nhif:,.2f}")
    print(f"  NSSF (3%)         : Ksh {nssf:,.2f}")
    print(f"  Total Deductions: Ksh {total_deductions:,.2f}")
    print("-" * 48)
    print(f"NET PAY           : Ksh {net_pay:,.2f}")
    print("=" * 48)


if __name__ == "__main__":
    calculate_net_salary()