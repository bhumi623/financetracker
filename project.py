import csv
import os
from datetime import datetime

def add_transaction(transactions, date, amount, category, description=""):
    transaction = {
        'date': date,
        'amount': float(amount),
        'category': category.lower().strip(),
        'description': description
    }
    transactions.append(transaction)
    return transactions

def calculate_summary(transactions):
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        amount = transaction['amount']
        if amount > 0:
            total_income += amount
        else:
            total_expenses += abs(amount)

    net_balance = total_income - total_expenses

    return {
        'total_income': round(total_income, 2),
        'total_expenses': round(total_expenses, 2),
        'net_balance': round(net_balance, 2),
        'transaction_count': len(transactions)
    }

def spending_by_category(transactions):
    category_spending = {}

    for transaction in transactions:
        amount = transaction['amount']
        category = transaction['category']
        if amount < 0:
            if category in category_spending:
                category_spending[category] += abs(amount)
            else:
                category_spending[category] = abs(amount)

    for category in category_spending:
        category_spending[category] = round(category_spending[category], 2)

    return category_spending

def save_to_csv(transactions, filename="transactions.csv"):
    try:
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['date', 'amount', 'category', 'description']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for transaction in transactions:
                writer.writerow(transaction)

        return True
    except Exception as e:
        print(f"Error saving to CSV: {e}")
        return False

def load_from_csv(filename="transactions.csv"):
    transactions = []

    if not os.path.exists(filename):
        return transactions

    try:
        with open(filename, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                row['amount'] = float(row['amount'])
                transactions.append(row)
    except Exception as e:
        print(f"Error loading from CSV: {e}")

    return transactions

def display_summary(summary):
    print("\n=== FINANCIAL SUMMARY ===")
    print(f"Total Income: Rs{summary['total_income']:,.2f}")
    print(f"Total Expenses: Rs{summary['total_expenses']:,.2f}")
    print(f"Net Balance: Rs{summary['net_balance']:,.2f}")
    print(f"Number of Transactions: {summary['transaction_count']}")

    if summary['net_balance'] > 0:
        print("Status: In surplus")
    elif summary['net_balance'] < 0:
        print("Status: In deficit")
    else:
        print("Status: Break-even")

def display_category_analysis(category_spending):
    if not category_spending:
        print("\nNo expense data available for category analysis.")
        return

    print("\n=== SPENDING BY CATEGORY ===")
    total_spending = sum(category_spending.values())

    for category, amount in sorted(category_spending.items(),
                                 key=lambda x: x[1], reverse=True):
        percentage = (amount / total_spending) * 100
        print(f"{category:15} Rs{amount:8,.2f} ({percentage:.1f}%)")

    print(f"{'Total':15} Rs{total_spending:8,.2f} (100.0%)")

def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount (positive for income, negative for expense): "))
            return amount
        except ValueError:
            print("Please enter a valid number.")

def get_valid_date():
    while True:
        date_str = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
        if not date_str:
            return datetime.now().strftime("%Y-%m-%d")

        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("Please enter date in YYYY-MM-DD format.")

def clear_csv(filename="transactions.csv"):
    try:
        with open(filename, 'w') as file:
            file.write('')
        print(f"Successfully cleared all data from '{filename}'")
        return True
    except Exception as e:
        print(f"Error clearing file: {e}")
        return False
def main():
    print("Personal Finance Tracker")
    print("=" * 45)
    transactions = load_from_csv()
    print(f"Loaded {len(transactions)} existing transactions.")

    while True:
        print("\n=== MAIN MENU ===")
        print("1. Add Transaction")
        print("2. View Financial Summary")
        print("3. View Spending by Category")
        print("4. View All Transactions")
        print("5. Delete existing history")
        print("6. Save and Exit")

        choice = input("\nChoose an option (1-6): ").strip()

        if choice == '1':
            print("\n--- Add New Transaction ---")
            date = get_valid_date()
            amount = get_valid_amount()
            category = input("Enter category: ").strip()
            description = input("Enter description (optional): ").strip()

            transactions = add_transaction(transactions, date, amount, category, description)
            print("Transaction added successfully!")

        elif choice == '2':
            if not transactions:
                print("No transactions available. Please add some transactions first.")
            else:
                summary = calculate_summary(transactions)
                display_summary(summary)

        elif choice == '3':
            if not transactions:
                print("No transactions available. Please add some transactions first.")
            else:
                category_spending = spending_by_category(transactions)
                display_category_analysis(category_spending)

        elif choice == '4':
            if not transactions:
                print("No transactions available.")
            else:
                print("\n=== ALL TRANSACTIONS ===")
                print(f"{'Date':11} | {'Income':>14} | {'Expense':>14} | {'Category':15} | {'Description'}")
                print("-" * 60)
                for trans in sorted(transactions, key=lambda x: x['date'], reverse=True):
                    if trans['amount']>0:
                        income_str = f"Rs{trans['amount']:+,.2f}"
                        expense_str = "-"
                    else:
                        expense_str = f"Rs{trans['amount']:+,.2f}"
                        income_str = "-"
                    print(f"{trans['date']:11} | {income_str:>14} | {expense_str:>14} | {trans['category']:15} | {trans['description']}")
        elif choice == '5':
            while True:
                val = input("Are you sure you want to delete transaction history [enter y for YES and n for NO?]").lower().strip()
                if val == 'y':
                    clear_csv()
                    break
                elif val == 'n':
                    break
                else:
                    print("Please enter a valid response")
            break

        elif choice == '6':
            if save_to_csv(transactions):
                print("Transactions saved successfully!")
            else:
                print("Error saving transactions.")
            print("Thank you for using Personal Finance Tracker!")
            break

        else:
            print("Invalid choice. Please enter a number between 1-6.")

if __name__ == "__main__":
    main()