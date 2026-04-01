# Program to calculate the due amount after paying a bill

# Get the total bill amount from the user
bill_amount = float(input("Enter the total bill amount: "))

# Get the payment amount from the user
payment_amount = float(input("Enter the payment amount: "))

# Calculate the due amount
due_amount = bill_amount - payment_amount

# Display the result
if due_amount > 0:
    print(f"The remaining due amount is: {due_amount:.}")
elif due_amount == 0:
    print("The bill is fully paid.")
else:
    print(f"Change to be returned: {-due_amount:.2f}.")
