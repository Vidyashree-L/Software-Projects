# PERSONAL FINANCIAL TRACKER & FINANCIAL GOAL PLANNER
# Concepts used:
# Operators, Data Types, Input and Output Statements only


# --------------------------------------------------
# 1. COLLECT PERSONAL INFORMATION
# --------------------------------------------------

print("==============================================")
print("       PERSONAL FINANCIAL TRACKER")
print("==============================================")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
monthly_salary = float(input("Enter your monthly salary: "))
savings_account = input("Do you have a savings account? (Yes/No): ")
financial_goal = input("Enter your financial goal: ")
goal_amount = float(input("Enter your financial goal amount: "))

print()
print("Personal information collected successfully.")
print()


# --------------------------------------------------
# 2. COLLECT INCOME DETAILS
# --------------------------------------------------

print("==============================================")
print("             INCOME DETAILS")
print("==============================================")

main_salary = float(input("Enter your main job salary: "))
side_income = float(input("Enter your side income: "))
other_income = float(input("Enter your other income: "))

total_income = main_salary + side_income + other_income

print()
print("Total Monthly Income:", total_income)
print()


# --------------------------------------------------
# 3. COLLECT MONTHLY EXPENSES
# --------------------------------------------------

print("==============================================")
print("            MONTHLY EXPENSES")
print("==============================================")

rent = float(input("Enter your rent/mortgage: "))
food = float(input("Enter your food and groceries expense: "))
transportation = float(input("Enter your transportation expense: "))
entertainment = float(input("Enter your entertainment expense: "))
utilities = float(input("Enter your utilities expense: "))
miscellaneous = float(input("Enter your miscellaneous expense: "))

total_expenses = rent + food + transportation + entertainment + utilities + miscellaneous

print()
print("Total Monthly Expenses:", total_expenses)
print()


# --------------------------------------------------
# 4. PERFORM FINANCIAL CALCULATIONS
# --------------------------------------------------

monthly_savings = total_income - total_expenses

annual_income = total_income * 12
annual_expenses = total_expenses * 12
annual_savings = monthly_savings * 12

savings_rate = (monthly_savings / total_income) * 100

expense_ratio = (total_expenses / total_income) * 100

rent_percentage = (rent / total_expenses) * 100
food_percentage = (food / total_expenses) * 100
transportation_percentage = (transportation / total_expenses) * 100
entertainment_percentage = (entertainment / total_expenses) * 100
utilities_percentage = (utilities / total_expenses) * 100
miscellaneous_percentage = (miscellaneous / total_expenses) * 100


# --------------------------------------------------
# 5. FINANCIAL GOAL ANALYSIS
# --------------------------------------------------

goal_months = goal_amount / monthly_savings
goal_years = goal_months / 12

monthly_goal_saving = goal_amount / 12

remaining_after_goal_saving = monthly_savings - monthly_goal_saving


# --------------------------------------------------
# 6. GENERATE FINAL REPORT
# --------------------------------------------------

print()
print("==============================================")
print("             FINANCIAL REPORT")
print("==============================================")

print()
print("--------------- USER PROFILE ----------------")

print("Name:", name)
print("Age:", age)
print("Monthly Salary:", monthly_salary)
print("Savings Account:", savings_account)
print("Financial Goal:", financial_goal)
print("Goal Amount:", goal_amount)

print()
print("--------------- INCOME REPORT ----------------")

print("Main Job Salary:", main_salary)
print("Side Income:", side_income)
print("Other Income:", other_income)
print("Total Monthly Income:", total_income)
print("Annual Income:", annual_income)

print()
print("--------------- EXPENSE REPORT ---------------")

print("Rent/Mortgage:", rent)
print("Food & Groceries:", food)
print("Transportation:", transportation)
print("Entertainment:", entertainment)
print("Utilities:", utilities)
print("Miscellaneous:", miscellaneous)

print("Total Monthly Expenses:", total_expenses)
print("Annual Expenses:", annual_expenses)

print()
print("----------- EXPENSE PERCENTAGES --------------")

print("Rent Percentage:", rent_percentage, "%")
print("Food Percentage:", food_percentage, "%")
print("Transportation Percentage:", transportation_percentage, "%")
print("Entertainment Percentage:", entertainment_percentage, "%")
print("Utilities Percentage:", utilities_percentage, "%")
print("Miscellaneous Percentage:", miscellaneous_percentage, "%")

print()
print("--------------- SAVINGS REPORT ---------------")

print("Monthly Savings:", monthly_savings)
print("Annual Savings:", annual_savings)
print("Savings Rate:", savings_rate, "%")
print("Expense Ratio:", expense_ratio, "%")

print()
print("---------- FINANCIAL GOAL ANALYSIS -----------")

print("Financial Goal:", financial_goal)
print("Goal Amount:", goal_amount)
print("Monthly Savings Available:", monthly_savings)
print("Estimated Months to Reach Goal:", goal_months)
print("Estimated Years to Reach Goal:", goal_years)
print("Suggested Monthly Goal Saving:", monthly_goal_saving)
print("Remaining Monthly Savings:", remaining_after_goal_saving)

print()
print("==============================================")
print("       FINANCIAL TRACKER COMPLETED")
print("==============================================")