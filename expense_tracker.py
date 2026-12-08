print("============================")
print("  PERSONAL EXPENSE TRACKER")
print("============================")

budget = float(input("Enter your monthly budget (AED): "))

food = float(input("Enter food expenses: "))
transport = float(input("Enter transport expenses: "))
shopping = float(input("Enter shopping expenses: "))
bills = float(input("Enter utility bills: "))
other = float(input("Enter other expenses: "))

total = food + transport + shopping + bills + other
balance = budget - total

print("\n====== EXPENSE REPORT ======")
print("Monthly Budget : AED", budget)
print("Total Expenses : AED", total)
print("Balance        : AED", balance)

if total > budget:
    print("Status: You have exceeded your budget!")
elif total == budget:
    print("Status: You have used your entire budget.")
else:
    print("Status: You are within your budget!")

print("============================")