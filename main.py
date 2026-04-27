# Project 05: Neuro-Finance Tracker
# A simplified engine for personal expense management

def analyze_finances(income, expenses):
    print("\n--- Financial Health Report ---")
    total_spent = sum(expenses.values())
    balance = income - total_spent
    
    # Logic: Calculate savings percentage
    savings_rate = (balance / income) * 100 if income > 0 else 0
    
    print(f"Total Income   : ${income}")
    print(f"Total Expenses : ${total_spent}")
    print(f"Net Balance    : ${balance}")
    print(f"Savings Rate   : {savings_rate:.1f}%")

    # Innovation: Automated Advisory Logic
    if savings_rate < 20:
        print("Status: [!] Warning - Your savings rate is below the recommended 20%.")
    else:
        print("Status: [✓] Healthy - You are maintaining a good financial cushion.")

def main():
    print("--- Neuro-Finance Tracker v1.0 ---")
    try:
        monthly_income = float(input("Enter your total monthly income: "))
        
        # Simple dictionary to store categories
        expenses = {}
        print("Enter expenses (Category: Amount). Type 'done' to finish.")
        
        while True:
            cat = input("Category: ")
            if cat.lower() == 'done': break
            amt = float(input(f"Amount for {cat}: "))
            expenses[cat] = amt
            
        if not expenses:
            print("No expenses recorded.")
        else:
            analyze_finances(monthly_income, expenses)
            
    except ValueError:
        print("Error: Please enter valid numbers for financial data.")

if __name__ == "__main__":
    main()