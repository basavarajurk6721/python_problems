class insufficientBalanceError(Exception):
    pass
balance = 5000

try:
    amount = int(input("Enter the amount to withdraw: "))
    if amount > balance:
        raise insufficientBalanceError("Insufficient balance for the withdrawal.")
    balance -= amount
    print(f"Withdrawal successful. Remaining balance: {balance}")
except insufficientBalanceError as e:
    print(f"Error: {e}")
except ValueError:
    print("Error: Invalid input. Please enter a numeric value.")